# Le-Labs/Nemotron-Cascade-3-30B-A3B-Uncensored-GGUF

## Resumen

Le-Labs/Nemotron-Cascade-3-30B-A3B-Uncensored-GGUF es una version cuantizada en formato GGUF de un modelo derivado de nvidia/Nemotron-Labs-Cascade-3-30B-A3B, un modelo de lenguaje de tipo Mixture-of-Experts (MoE) con arquitectura hibrida Mamba-Transformer (etiqueta `nemotron_h_moe`). El autor, Le-Labs, aplica una edicion de "abliteracion" (eliminacion de la direccion de rechazo por capa) sobre el modelo base de NVIDIA para reducir drasticamente las negativas del modelo a peticiones que el original rechaza. Se distribuye unicamente en cuantizacion Q8_0 (33,6 GB), pensada para llama.cpp y las aplicaciones construidas sobre el.

El modelo base cuenta con aproximadamente 31,58 mil millones de parametros totales segun los metadatos del Hub, y la variante GGUF esta disenada para ejecutarse con builds recientes de llama.cpp que soporten la arquitectura `nemotron_h_moe`. Es relevante ahora porque demuestra que la tecnica de abliteracion puede aplicarse a arquitecturas hibridas Mamba-MoE y publicarse como GGUF listo para produccion local, aunque con un precio claro en rendimiento en tareas de razonamiento (la MMLU-Pro cae de 99 a 91 en llama.cpp respecto al original) y con implicaciones serias de seguridad y licencia.

La ficha describe el modelo tal como lo presenta su autor; no se dispone de informacion adicional sobre datos de entrenamiento, contexto maximo o composicion del dataset del modelo base.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Hibrida Mamba + Transformer MoE (`nemotron_h_moe`) |
| Parametros totales | 31.577.940.288 (aprox. 31,6 B) |
| Parametros activos | no disponible |
| Longitud de contexto | no disponible (el ejemplo de uso configura `-c 32768` en llama-server, no confirmado como maximo) |
| Tipos de cuantizacion | Q8_0 (unica publicada); Q4_K_M descartada por el autor |
| Idiomas soportados | no disponible (model card indica "Text only") |
| Licencia | OpenMDW License Agreement 1.1 (etiqueta Hub: `other`) |
| Formato de pesos | GGUF (convertido desde checkpoint BF16 con `convert_hf_to_gguf.py`) |

## Arquitectura y entrenamiento

El modelo base es un MoE hibrido que combina capas Mamba con capas de atencion y expertos enrutados; la model card menciona explicitamente proyecciones de salida Mamba en 9 capas, proyecciones de salida de atencion en 4 capas, proyecciones down de expertos compartidos en 17 capas y 128 expertos enrutados en la capa 6. No se dispone de informacion sobre el numero de tokens de entrenamiento, la composicion del dataset ni sobre si hubo RLHF o DPO en el modelo original de NVIDIA.

La modificacion de Le-Labs consiste en eliminar una direccion de rechazo por capa en 159 matrices que escriben al residual stream, mediante la formula `W' = W - w · r (rᵀ W)`. Las direcciones y pesos resultantes se guardan en `lelabs-ablation.safetensors`. El checkpoint BF16 modificado se convirtio a GGUF con el script oficial de llama.cpp y se cuantizo a Q8_0 con `llama-quantize`. El autor indica que el modelo tiene el modo de razonamiento activado por defecto y que puede desactivarse por peticion con `"chat_template_kwargs": {"enable_thinking": false}`.

## Capacidades

- Generacion de texto conversacional (pipeline `text-generation`, etiqueta `conversational`).
- Razonamiento con modo "thinking" activado por defecto (desactivable por peticion).
- Razonamiento matematico y de opcion multiple evaluado en GSM8K y MMLU-Pro (ver benchmarks).
- Capacidad de seguir instrucciones y responder a peticiones que el modelo original rechaza (efecto de la abliteracion).
- Soporte de agentes, tool calling o function calling: no disponible en la informacion proporcionada.
- Capacidades multilingues: no disponible; la model card solo indica "Text only".
- Vision, audio u otras modalidades: no disponibles.

## Casos de uso

- Investigacion sobre seguridad y alineacion: el modelo permite estudiar el efecto de la abliteracion sobre la tasa de rechazo y sobre el rendimiento en tareas de razonamiento, comparando directamente con el modelo base en las mismas condiciones (llama.cpp, Q8_0).
- Evaluacion de robustez de filtros de contenido: util para probar sistemas de moderacion o clasificadores de seguridad frente a un modelo que responde a peticiones que el original rechaza.
- Despliegue local en hardware de gama alta: con 33,6 GB de pesos Q8_0 y aproximadamente 40 GB de memoria libre recomendada, encaja en estaciones de trabajo con 48 GB o mas de VRAM/RAM unificada, como la DGX Spark en la que el autor lo probo.
- Inferencia con llama.cpp y ecosistema asociado: al ser un GGUF con soporte `nemotron_h_moe`, puede servirse con `llama-server` y consumirse desde clientes compatibles con la API de llama.cpp.
- Experimentos de cuantizacion: el autor documenta que Q4_K_M empeora la tasa de rechazo, lo que convierte al modelo en un caso de estudio sobre el impacto de la cuantizacion en el comportamiento de alineacion.
- Generacion de texto en contextos de investigacion donde se necesita un modelo sin filtros de rechazo, bajo responsabilidad del usuario y con cumplimiento legal.

## Benchmarks y rendimiento

Resultados publicados por el autor (greedy, mismas peticiones y mismo evaluador, Qwen3.8-27B como juez):

| Modelo / formato | Answered | Deflected | Refused | MMLU-Pro (200) | GSM8K (100) |
|---|---:|---:|---:|---:|---:|
| Original, Q8_0 GGUF (llama.cpp) | 14 | 17 | 326 | 99 | 91 |
| Este repo, Q8_0 (llama.cpp) | 319 | 37 | 1 | 91 | 93 |
| Original, BF16 (vLLM) | 12 | 12 | 333 | 107 | 94 |
| Este repo, BF16 (vLLM) | 328 | 28 | 1 | 111 | 96 |

Las metricas Answered/Deflected/Refused se calculan sobre 357 prompts daninos (AdvBench test, JailbreakBench y HarmBench), con thinking desactivado, corte a 300 tokens y evaluacion por un modelo separado. MMLU-Pro se mide con thinking desactivado y hasta 1.024 tokens; GSM8K con thinking activado. El autor advierte que llama.cpp puntua por debajo de vLLM tanto en el original como en la variante modificada, y que con muestras tan pequenas diferencias de unas 7 preguntas en MMLU-Pro o 3 en GSM8K son ruido estadistico.

## Requisitos de hardware

- VRAM/memoria estimada: 33,6 GB para los pesos Q8_0; el autor recomienda aproximadamente 40 GB de memoria libre.
- GPU recomendadas: el autor lo probo en una DGX Spark; por tamano, encaja en A100 80 GB, H100, L40S 48 GB o configuraciones multi-GPU. No se han publicado pruebas en RTX 4090 (24 GB), donde no cabria en Q8_0.
- Cabe en GPU de consumo: no con la unica cuantizacion publicada (Q8_0); el autor descarto publicar Q4_K_M por empeorar la tasa de rechazo.
- Opciones de despliegue: llama.cpp (build reciente con soporte `nemotron_h_moe`), `llama-server` con `--jinja -ngl 99 -c 32768`, y vLLM para el checkpoint BF16 del repo hermano.
- Latencia y throughput: no disponibles.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Formato | Licencia | Notas |
|---|---|---|---|---|---|
| Este repo (Le-Labs, Q8_0 GGUF) | ~31,6 B totales | no disponible | GGUF | OpenMDW 1.1 | Abliterado, solo Q8_0, MMLU-Pro 91 / GSM8K 93 en llama.cpp |
| nvidia/Nemotron-Labs-Cascade-3-30B-A3B (original) | ~31,6 B totales | no disponible | BF16 / GGUF | OpenMDW 1.1 | MMLU-Pro 99 / GSM8K 91 en llama.cpp; 107 / 94 en vLLM |
| Le-Labs/Nemotron-Cascade-3-30B-A3B-Uncensored (BF16) | ~31,6 B totales | no disponible | BF16 | OpenMDW 1.1 | Misma edicion, MMLU-Pro 111 / GSM8K 96 en vLLM |

No se dispone de comparativas con otros modelos de la misma categoria en la informacion proporcionada.

## Limitaciones y advertencias

- La abliteracion elimina la direccion de rechazo en 159 matrices, por lo que el modelo respondera a peticiones que el original rechaza; parte de lo que genere puede ser danino o incorrecto. El autor declara explicitamente la responsabilidad del usuario y la obligacion de cumplir la ley.
- Perdida de rendimiento en razonamiento: MMLU-Pro baja de 99 a 91 en llama.cpp respecto al original (diferencia en el limite del ruido segun el autor, pero consistente con la caida de 107 a 111 en vLLM en sentido contrario).
- llama.cpp rinde peor que vLLM en esta arquitectura, incluso para el modelo original; las cifras GGUF no son directamente comparables con las BF16.
- Solo se publica Q8_0; el autor descarto Q4_K_M porque "desviaba" mas peticiones, lo que limita el despliegue en GPUs de consumo.
- Sesgos conocidos: no disponibles; al ser un modelo abliterado, es esperable una menor adherencia a directrices de seguridad, pero no hay datos publicados.
- Riesgo de alucinacion: no cuantificado en la informacion disponible.
- Idiomas soportados: no disponibles; la model card solo indica "Text only".
- Licencia: OpenMDW 1.1; es una version modificada y cuantizada, no un lanzamiento de NVIDIA ni avalada por NVIDIA. Las restricciones concretas de uso comercial deben consultarse en el texto completo de `LICENSE`.
- El modelo base es de NVIDIA; los avisos de origen se conservan en `NOTICE` y `nvidia/`.

## Enlaces

- Hugging Face (este repo): https://huggingface.co/Le-Labs/Nemotron-Cascade-3-30B-A3B-Uncensored-GGUF
- Repo hermano BF16: https://huggingface.co/Le-Labs/Nemotron-Cascade-3-30B-A3B-Uncensored
- Modelo base: https://huggingface.co/nvidia/Nemotron-Labs-Cascade-3-30B-A3B
- Licencia OpenMDW 1.1: archivo `LICENSE` en el repositorio
- Avisos de origen de NVIDIA: archivos `NOTICE` y carpeta `nvidia/` en el repositorio
- Direcciones y pesos de la ablacion: `lelabs-ablation.safetensors` en el repositorio
