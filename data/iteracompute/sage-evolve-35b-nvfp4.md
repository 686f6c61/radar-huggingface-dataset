# IteraCompute/Sage-Evolve-35B-NVFP4

## Resumen

Sage-Evolve-35B-NVFP4 es una cuantizacion en formato NVFP4 del modelo internlm/Sage-Evolve-35B, un transformer MoE de 35B parametros desarrollado originalmente por Shanghai AI Laboratory. La version aqui descrita la publica IteraCompute, que aplica cuantizacion mixta de precision sobre los expertos enrutados del modelo manteniendo el resto de subsistemas en BF16 nativo. El objetivo es reducir el peso en VRAM de 66,97 GiB a 23,84 GiB (un 64,4% menos), permitiendo ejecutar un MoE de 35B en una unica GPU de 32 GB como la RTX 5090.

La arquitectura subyacente es Qwen3_5MoeForConditionalGeneration, con 40 capas y 256 expertos enrutados por capa (8 activos por token), e incorpora 30 capas de Gated DeltaNet (atencion lineal) y 10 capas de atencion completa, ademas de un codificador de vision y cabezas de decodificacion especulativa (mtp). El contexto alcanza los 262.144 tokens. La cuantizacion solo afecta a las pilas FusedMoE de los expertos, preservando integra la atencion, los expertos compartidos, los routers y el modulo de vision.

El modelo resulta relevante porque demuestra que es posible servir un MoE de 35B con contexto largo en hardware de consumo de gama alta (Blackwell), manteniendo una fidelidad de cuantizacion medida de 20,459 dB de SQNR medio en los expertos. La licencia MIT del modelo base facilita su uso comercial.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer MoE hibrido (Qwen3_5MoeForConditionalGeneration) con capas Gated DeltaNet y atencion completa |
| Parametros totales | 35B (segun nombre del modelo; recuento no verificado) |
| Parametros activos | 8 expertos enrutados por token sobre 256 por capa (parametros activos totales no disponibles) |
| Longitud de contexto | 262.144 tokens (262K) |
| Tipos de cuantizacion | NVFP4 E2M1 con group_size=16 sobre expertos FusedMoE (W4A16); escalas FP8-E4M3 por bloque; resto en BF16 nativo |
| Idiomas soportados | Ingles (en) y chino (zh) |
| Licencia | MIT |
| Formato de pesos | safetensors (compressed-tensors), 25,6 GB de repositorio |

## Arquitectura y entrenamiento

El modelo base es un MoE de 40 capas con 256 expertos enrutados por capa y 8 activos por token, combinando 30 capas de Gated DeltaNet (atencion lineal recurrente) con 10 capas de atencion completa. Incluye 40 expertos compartidos y routers top-8, un codificador de vision (333 tensores) y 781 tensores de decodificacion especulativa multi-token (mtp). El vocabulario es de 248.320 tokens. No se dispone de informacion sobre el volumen de tokens de entrenamiento, la composicion del dataset ni si se aplicaron fases de RLHF o DPO.

La aportacion de IteraCompute es exclusivamente de cuantizacion: parte del commit `c411848dbe0badadb89ba2107dbf560996252d28` del modelo original y aplica NVFP4 solo a las 80 pilas 3D FusedMoE (40 x 256 gate_up_proj y 40 x 256 down_proj, 20.480 porciones de experto), con escalas globales FP32 independientes por experto para gate y up. Todos los demas subsistemas (atencion, expertos compartidos, routers, vision, embeddings, lm_head y mtp) se mantienen en BF16/F32 sin tocar. El artefacto incluye validacion estructural previa, sumas SHA256 y un fichero de trazabilidad de la ejecucion de cuantizacion.

## Capacidades

- Generacion de texto y conversacion multi-turno en ingles y chino.
- Razonamiento y resolucion de problemas con cadenas de pensamiento (el modelo base esta orientado a auto-mejora).
- Procesamiento de imagenes mediante el codificador de vision integrado.
- Recuperacion en contexto largo gracias a la ventana de 262K tokens y a las capas Gated DeltaNet.
- Decodificacion especulativa multi-token (tensores mtp) para acelerar la generacion.
- Enrutamiento MoE con 8 expertos activos por token, lo que reduce el coste de computo frente a un modelo denso equivalente.
- Capacidades de codigo y matematicas: no confirmadas de forma explicita en la informacion disponible.
- Soporte de tool calling y function calling: no confirmado en la informacion disponible.
- Modo thinking con etiquetas think: no confirmado en la informacion disponible.

## Casos de uso

- Despliegue en una unica RTX 5090 de 32 GB: al ocupar los pesos 23,84 GiB, deja margen para cache KV con contexto largo, lo que permite servir el modelo en estaciones de trabajo de consumo sin multi-GPU.
- Analisis de documentos extensos: la ventana de 262K tokens permite procesar informes, expedientes o bases de codigo completas en una sola pasada, apoyandose en las capas de atencion lineal para mantener la estabilidad del recall.
- Asistentes conversacionales de dominio: el modelo puede mantener dialogos multi-turno con memoria de contexto amplia, adecuado para atencion al cliente o soporte tecnico en ingles y chino.
- Procesamiento de imagenes y texto combinados: el codificador de vision en BF16 permite tareas de descripcion, extraccion de informacion o respuesta a preguntas sobre documentos escaneados.
- Investigacion sobre cuantizacion: sirve como referencia reproducible (MIT, con SHA256 y scripts de validacion) para estudiar el impacto de NVFP4 W4A16 en MoE de gran tamano.
- Generacion asistida con baja latencia: los tensores mtp habilitan decodificacion especulativa, util en entornos interactivos donde prima el tiempo por token.
- Prototipado en A100 de 40 GB o RTX PRO 6000: permite validar flujos de agentes y razonamiento multi-paso antes de escalar a despliegues mayores.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks de calidad (MMLU, HumanEval, GSM8K, etc.) en la informacion disponible. Los unicos datos de rendimiento publicados son de fidelidad de cuantizacion y de memoria:

| Metrica | BF16 (base) | NVFP4 (este repo) | MXFP4 (hermano) |
|---|---:|---:|---:|
| Tamano de safetensors | 66,97 GiB | 23,84 GiB | 22,90 GiB |
| Reduccion de VRAM vs BF16 | referencia | -64,4% | -65,8% |
| SQNR medio de expertos | referencia | 20,459 dB | 18,987 dB |
| SQNR minimo de expertos | referencia | 20,41 dB | no disponible |
| GPU unica objetivo | 80 GB o 2x48 GB | 32 GB RTX 5090 / 40-48 GB A100-L40S | 24-32 GB+ Blackwell / ROCm |

## Requisitos de hardware

- VRAM de pesos: 23,84 GiB en NVFP4; el modelo base en BF16 requiere 66,97 GiB.
- GPU recomendadas: una RTX 5090 de 32 GB, una A100 de 40 GB, una L40S de 40-48 GB o una RTX PRO 6000 de 96 GB. Para BF16 se necesitan 80 GB o dos GPU de 48 GB.
- Cabe en GPU de consumo: si, en RTX 5090 (Blackwell) gracias al soporte nativo de NVFP4; no se garantiza en generaciones anteriores sin soporte de este formato.
- Despliegue: vLLM (libreria declarada), con pesos en formato compressed-tensors. Otros motores (llama.cpp, Ollama, TGI) no estan confirmados para este artefacto.
- Latencia y throughput: no disponibles en la informacion proporcionada. La decodificacion especulativa (mtp) deberia reducir la latencia por token, pero no se aportan cifras.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Formato / VRAM | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| IteraCompute/Sage-Evolve-35B-NVFP4 | 35B MoE (8 activos) | 262K | NVFP4 W4A16, 23,84 GiB | MIT | Hugging Face |
| internlm/Sage-Evolve-35B (base) | 35B MoE (8 activos) | 262K | BF16, 66,97 GiB | MIT | Hugging Face |
| IteraCompute/Sage-Evolve-35B-MXFP4 | 35B MoE (8 activos) | 262K | MXFP4 W4A4, 22,90 GiB | MIT | Hugging Face |

La comparativa con modelos de otras familias (por ejemplo, otros MoE de 30-40B) no esta disponible en la informacion proporcionada.

## Limitaciones y advertencias

- La cuantizacion NVFP4 introduce perdida de precision en los expertos enrutados (SQNR medio de 20,459 dB); puede degradar tareas sensibles a matices finos frente al BF16 original.
- El formato NVFP4 requiere hardware Blackwell o GPUs con soporte de este tipo de dato; en GPUs anteriores puede no ejecutarse o requerir conversion.
- Idiomas limitados a ingles y chino; el rendimiento en castellano no esta documentado.
- Riesgo de alucinacion inherente a los modelos generativos; no se aportan evaluaciones de fiabilidad.
- No hay datos publicados de benchmarks de calidad, por lo que la comparacion con el modelo base en tareas reales queda pendiente de validacion propia.
- El recuento de parametros (35B) procede del nombre del modelo y no esta verificado; no debe inferirse VRAM adicional a partir de el.
- Aunque la licencia es MIT, conviene revisar las condiciones del modelo base y de los datos de entrenamiento originales antes de un uso comercial a gran escala.
- El soporte de tool calling y de modo thinking no esta confirmado; verificar antes de integrarlo en pipelines de agentes.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/IteraCompute/Sage-Evolve-35B-NVFP4
- Modelo base: https://huggingface.co/internlm/Sage-Evolve-35B
- Version MXFP4 hermana: https://huggingface.co/IteraCompute/Sage-Evolve-35B-MXFP4
- Coleccion de cuantizaciones FP4 de IteraCompute: https://huggingface.co/collections/IteraCompute/nvfp4-and-mxfp4-open-weight-quantizations-6b17b7402d966c3919ccd775
- Repositorio de cuantizacion (GitHub): https://github.com/IteraCompute/qwen4-35b-a3b-quant
- Pagina de modelos de IteraCompute: https://iteracompute.com/models/
- Herramienta IteraBot Desktop: https://iteracompute.com/harness/
