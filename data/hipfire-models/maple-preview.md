# hipfire-models/maple-preview

## Resumen

Maple-Preview es un modelo de razonamiento de tipo Mixture-of-Experts (MoE) con 20.000 millones de parametros totales y 1.000 millones activos por token (20B-A1B), desarrollado originalmente por DeepGrove y distribuido en este repositorio por hipfire-models como una build optimizada para GPUs AMD RDNA mediante el runtime hipfire. Su rasgo definitorio es que los pesos lineales son nativamente ternarios: cada peso toma exactamente uno de tres valores ({-s, 0, +s}) con una escala bf16 por fila de salida, lo que permite empaquetarlos sin perdida en lugar de cuantizarlos de forma aproximada.

Esta build concreta emplea el carrier `MQ2G256LloydU` (qt=51) a 2,250 bits por peso, con un fichero de 6,05 GiB que contiene 18.528 tensores ternarios (19.579.011.072 pesos) y una cabeza `lm_head` en Q8. El contexto declarado es de 131.072 tokens y la licencia es MIT, lo que facilita su uso comercial. La relevancia actual radica en dos factores: la eficiencia extrema del formato ternario en hardware consumer y la verificacion bit a bit contra los safetensors originales, que situa la perdida de precision en el runtime y no en los pesos.

El modelo esta orientado a generacion de texto y razonamiento en ingles, con soporte de tool calling y etiquetas think para modos de razonamiento explicito. Su ecosistema de despliegue es especifico del runtime hipfire sobre ROCm, no de llama.cpp generico ni de vLLM.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer Mixture-of-Experts (MoE), pesos lineales nativamente ternarios |
| Parametros totales | 20B (19.579.011.072 pesos en 18.528 tensores ternarios) |
| Parametros activos | 1B (20B-A1B) |
| Longitud de contexto | 131.072 tokens |
| Tipos de cuantizacion | Cuerpo: MQ2G256LloydU (qt=51), 2,250 bpw, sin rotacion; cabeza: Q8 por defecto, overlays Q4_K y BF16 |
| Idiomas soportados | Ingles (en) |
| Licencia | MIT |
| Formato de pesos | `.mq2lloydu` (formato HFQ de hipfire, arch_id 15); overlays `.hfq`; original en safetensors |
| Tamano del fichero base | 6.499.340.288 bytes (6,05 GiB) |
| sha256 | `7fb52fe72c1a0a4455d0fe3a8109b0df66fa53782f41d8b257140d3e966645db` |
| Tokenizer | Compartido con la familia Qwen (samplers no heredados) |

## Arquitectura y entrenamiento

La arquitectura es un transformer MoE con 256 expertos y enrutamiento top-8, segun se deduce de la nota sobre sensibilidad al ruido de seleccion de expertos. La innovacion central es que los pesos lineales no se cuantizan a posteriori: el modelo se entreno ya en ternario, de modo que cada matriz lineal contiene unicamente los niveles {-s, 0, +s} con una escala bf16 por fila de salida. El carrier MQ2G256LloydU almacena esos tres niveles de forma exacta y sin rotacion, y el conversor rechaza cualquier fila no ternaria en lugar de degradar a cuantizacion con perdida; un convert limpio es, por tanto, evidencia de que la propiedad se cumple en los 18.528 tensores.

La verificacion se realizo contra los safetensors originales de `deepgrove/maple-preview`, comparando tensores como `layers.0.mlp.experts.0.gate_proj`, `down_proj`, `self_attn.q_proj` y `o_proj`, con `max|err| = 0` en todos los casos; las unicas diferencias bit a bit son ceros con signo (-0.0 frente a +0.0). No se dispone de informacion sobre el volumen de tokens de entrenamiento, la composicion del dataset ni las etapas de RLHF o DPO en la informacion proporcionada.

## Capacidades

- Generacion de texto y razonamiento multi-paso, con modo de razonamiento explicito mediante etiquetas think.
- Razonamiento matematico y demostraciones formales (el ejemplo canonico de la model card es una prueba de irracionalidad de la raiz de 2).
- Generacion de codigo, con soporte de tool calling y function calling segun los tags del repositorio.
- Uso en agentes y flujos de razonamiento encadenado, favorecido por la ventana de 131.072 tokens.
- Capacidades multilingues limitadas al ingles.
- Sin soporte declarado de vision ni audio.
- Samplers recomendados por el fabricante: temperatura 1,0 y top_p 0,95.

## Casos de uso

- Razonamiento matematico asistido: el modelo puede resolver demostraciones y problemas de varios pasos con la ventana de 131.072 tokens para mantener el contexto de un enunciado largo y sus pasos intermedios.
- Agentes de codigo en local: con tool calling y 1B de parametros activos, puede integrarse en un bucle de agente sobre una GPU RDNA consumer para editar ficheros, ejecutar tests y corregir errores sin coste de API.
- Asistente de analisis de documentos largos: la ventana de 131.072 tokens permite cargar informes completos o bases de codigo extensas y hacer preguntas sobre ellos en una sola pasada.
- Despliegue en estaciones de trabajo AMD: al ocupar 6,05 GiB en el formato HFQ, cabe en iGPUs y GPUs de gama media RDNA, lo que habilita prototipos de razonamiento en hardware sin aceleradores NVIDIA.
- Generacion de codigo en pipelines de CI/CD: el soporte de function calling permite conectarlo a herramientas de revision automatica y generacion de parches en entornos con ROCm.
- Experimentacion en investigacion sobre cuantizacion ternaria: al ser una build verificada bit a bit contra el original, sirve como referencia para estudiar el impacto de la precision de activaciones en modelos ternarios.
- Servicio de chat tecnico en ingles: con temperatura 1,0 y top_p 0,95 produce respuestas variadas y razonadas para dominios tecnicos, aunque limitado a ese idioma.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks estandar (MMLU, HumanEval, GSM8K) en la informacion disponible. La model card si incluye metricas de fidelidad frente a una referencia BF16 en 2.048 tokens de wikitext con teacher forcing:

| Tier de KV | lm_head | KL medio | Acuerdo top-1 |
|---|---|---|---|
| bf16 (por defecto) | Q8 | 0,0511 | 91,9% |
| q8 | Q8 | 0,0842 | 90,8% |

Rendimiento medido en gfx1151 (Radeon 8060S / Strix Halo), KV bf16, greedy, 1.500 tokens, tres repeticiones intercaladas:

| lm_head | bpw | KL medio | Top-1 | Decode |
|---|---|---|---|---|
| q8 (incluido en la base) | 8,5 | 0,0511 | 91,9% | ~145 tok/s |
| q4k (overlay) | 4,5 | 0,0640 | 90,1% | ~168 tok/s |
| bf16 (overlay) | 16 | 0,0511 | 91,7% | ~118 tok/s |

El prefill se situa en torno a 800 tok/s en prompts cortos. En posicion 0, donde la atencion no tiene historial, el KL es de 1,2e-4. La referencia BF16 esta limitada por el redondeo de activaciones a bf16 en llama.cpp (epsilon = 2^-8); una referencia F16 construida con los mismos pesos difiere de la BF16 en KL medio 0,0357, y esta build queda mas cerca de la referencia F16 (0,0477) que de la BF16 (0,0511).

## Requisitos de hardware

- VRAM estimada: unos 6,5 GB para el fichero base con cabeza Q8; 6,17 GB si se usa el overlay Q4_K (188 MB) y 6,5 GB con el overlay BF16 (635 MB).
- GPU objetivo: arquitecturas AMD RDNA mediante ROCm; las mediciones se hicieron en gfx1151 (Radeon 8060S / Strix Halo).
- Cabe en GPU consumer AMD de gama media y en iGPUs RDNA con memoria unificada; no hay soporte documentado para CUDA ni para GPUs NVIDIA en esta build.
- Despliegue: runtime hipfire (`hipfire run maple-preview "..."`), con seleccion de cabeza mediante `--head q4k` o `--head <fichero.hfq>`. No se documenta soporte en vLLM, TGI, Ollama ni llama.cpp generico para este formato HFQ.
- Throughput estimado: ~145 tok/s de decodificacion con cabeza Q8 y ~168 tok/s con Q4_K en gfx1151; ~800 tok/s de prefill en prompts cortos.
- Herramienta de conversion: `hipfire-quantize --format maple --input <dir safetensors> --output <salida.hfq> --head-quant q4k --head-only`.

## Comparativa con modelos similares

No disponible. La informacion proporcionada no incluye datos de modelos comparables de la misma categoria (MoE ternarios de 20B-A1B) ni sus especificaciones, por lo que no es posible establecer una comparacion con cifras verificables.

## Limitaciones y advertencias

- Solo soporta ingles; no hay capacidades multilingues declaradas.
- Riesgo de alucinacion inherente a los modelos generativos, agravado en tareas de razonamiento largo sin verificacion externa.
- Alta sensibilidad a la precision de activaciones: el propio autor atribuye el KL de 0,0511 al redondeo bf16 del runtime, plausiblemente porque los pesos ternarios y el enrutamiento top-8 sobre 256 expertos hacen facil perturbar la seleccion de expertos.
- La perdida de calidad depende del runtime y no de los pesos; ejecutar el modelo en un runtime distinto de hipfire invalida las metricas de fidelidad publicadas.
- El ecosistema de despliegue esta limitado a hipfire sobre ROCm; no hay soporte documentado en vLLM, TGI, Ollama o llama.cpp estandar.
- Los samplers recomendados (temperatura 1,0, top_p 0,95) provienen del fork de llama.cpp de DeepGrove, no de un `generation_config.json` upstream; usar los valores por defecto de Qwen puede degradar la calidad.
- El overlay Q4_K aumenta el decode un 16% a costa de un 25% mas de KL medio y 1,8 puntos de top-1; no se recomienda como opcion por defecto.
- Licencia MIT: permite uso comercial, pero conviene verificar las condiciones del modelo base `deepgrove/maple-preview` en su repositorio original.
- El repositorio tiene un volumen de descargas muy bajo (60) y cero likes, lo que reduce la validacion comunitaria disponible.

## Enlaces

- Repositorio Hugging Face: https://huggingface.co/hipfire-models/maple-preview
- Modelo base: https://huggingface.co/deepgrove/maple-preview
- Runtime hipfire: https://github.com/warpfront/hipfire
- Fork de llama.cpp de DeepGrove: https://github.com/deepgrove-ai/llama.cpp
- GGUF oficial del modelo base: https://huggingface.co/deepgrove/maple-preview-GGUF
