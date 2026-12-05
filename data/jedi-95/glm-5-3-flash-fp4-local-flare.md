# jedi-95/GLM-5.3-Flash-FP4-Local-FLARE

## Resumen

GLM-5.3-Flash-FP4-Local-FLARE es un artefacto de despliegue publicado por el usuario jedi-95 sobre el modelo base nvidia/GLM-5.3-Flash-FP4-Local. No se trata de un entrenamiento nuevo, sino de una preparación de pesos y configuración de servicio orientada a ejecutar el modelo en un clúster de 2× NVIDIA DGX Spark (GB10, SM121) con paralelismo tensorial TP=2 y DCP=2 sobre ConnectX-7 RoCEv2. El autor lo describe como un "Hyperflare native core" que combina un decodificador híbrido NVFP4/MXFP8/FP8 con una torre de visión en BF16.

La relevancia del artefacto está en su enfoque de despliegue: decodificación especulativa con MTP de profundidad 3, cuantización NVFP4 sin pérdida en las cabezas de draft, chunk de prefill de 8192 tokens y una caché KV configurada para 4.599.296 tokens (8.983 páginas × 512 tokens), con una longitud de contexto declarada de 1.048.576 tokens. Incluye además la torre de visión intacta en BF16, lo que permite inferencia multimodal.

El repositorio ocupa 181,8 GB y los safetensors declaran 25.332.494 parámetros totales, un dato que resulta inconsistente con el tamaño del repositorio y con la naturaleza del modelo base, por lo que debe interpretarse con cautela. La licencia y los idiomas no están declarados en la información disponible.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Decodificador híbrido NVFP4/MXFP8/FP8 con torre de visión BF16; transformer con decodificación especulativa MTP (profundidad 3) |
| Parametros totales | 25.332.494 (según safetensors; inconsistente con el tamaño del repo de 181,8 GB) |
| Parametros activos | no disponible |
| Longitud de contexto | 1.048.576 tokens |
| Tipos de cuantizacion | NVFP4, MXFP8, FP8 (decodificador); BF16 (torre de visión); NVFP4 en cabezas y proyecciones de draft |
| Idiomas soportados | no disponible |
| Licencia | no disponible |
| Formato de pesos | safetensors (tags: safetensors, nvfp4, mxfp8, 8-bit) |

## Arquitectura y entrenamiento

El modelo base es nvidia/GLM-5.3-Flash-FP4-Local, sobre el que jedi-95 aplica una preparación de despliegue. La arquitectura descrita es un decodificador híbrido que combina capas en NVFP4, MXFP8 y FP8, acompañado de una torre de visión en BF16 preservada intacta. El artefacto incorpora decodificación especulativa mediante MTP (multi-token prediction) con profundidad 3, activada con los flags `--mtp-draft-tokens 3 --mtp-only --speculative-token-capacity 32`, y cuantización NVFP4 en las cabezas y proyecciones de draft (`--nvfp4-draft-head --nvfp4-draft-proj`) que el autor califica de sin pérdida al ser solo para draft.

La configuración de servicio está optimizada para 2× GB10 con TP=2 y DCP=2, `--max-concurrency 8`, `--prefill-chunk-size 8192` y `--row-shard-prefill --row-shard-attention`. La torre de visión se sirve con `--image-concurrency 4`. No se dispone de información sobre el número de tokens de entrenamiento, la composición del dataset ni si hubo RLHF o DPO en el modelo base; esta ficha no puede confirmar esos datos.

## Capacidades

- Generación de texto y razonamiento de propósito general, heredados del modelo base GLM-5.3-Flash.
- Procesamiento de imágenes: la torre de visión en BF16 se mantiene operativa, con concurrencia de imágenes configurada a 4.
- Decodificación especulativa con MTP de profundidad 3, pensada para aumentar el throughput en decodificación.
- Ventana de contexto muy larga: 1.048.576 tokens declarados, con caché KV dimensionada para 4.599.296 tokens.
- Servicio multi-request: concurrencia máxima de 8 peticiones simultáneas.
- Soporte de tool calling y function calling: no disponible en la información proporcionada.
- Soporte de agentes y razonamiento multi-paso: no disponible en la información proporcionada.
- Capacidades multilingües: no disponible en la información proporcionada.
- Modo thinking: no disponible en la información proporcionada.

## Casos de uso

- Análisis de documentos extensos: con 1.048.576 tokens de contexto, el modelo puede ingerir libros técnicos, expedientes completos o bases de código de gran tamaño en una sola pasada, evitando estrategias de chunking y recuperación fragmentada.
- Procesamiento de imágenes en pipelines documentales: la torre de visión BF16 permite extraer información de capturas, diagramas o documentos escaneados junto con el texto, con hasta 4 imágenes concurrentes.
- Despliegue en clústeres de borde con DGX Spark: el artefacto está calibrado para 2× GB10 con TP=2 sobre RoCEv2, lo que facilita montar un nodo de inferencia de altas prestaciones en entornos con espacio y consumo limitados.
- Servicio de chat multi-turno con concurrencia moderada: con `--max-concurrency 8` y una caché KV de 4,6 millones de tokens, puede atender varias sesiones largas simultáneas manteniendo el historial completo.
- Evaluación de modelos GLM en formato FP4: útil para investigadores que quieran medir el impacto de la cuantización NVFP4/MXFP8 frente a BF16 en tareas de razonamiento y visión.
- Generación asistida con decodificación especulativa: el MTP de profundidad 3 permite acelerar la decodificación en cargas interactivas, adecuado para asistentes de escritura o autocompletado.
- Investigación sobre serving distribuido: la configuración TP=2/DCP=2 con `--row-shard-prefill` y `--row-shard-attention` sirve como referencia para estudiar paralelismo tensorial en hardware GB10.

## Benchmarks y rendimiento

El autor publica métricas de rendimiento medidas en un clúster aislado de 2× DGX Spark con TP=2:

| Metrica | Valor |
|---|---|
| Prefill (server tok/s) a 8k | 2.897 |
| Prefill (server tok/s) a 16k | 3.052 |
| Prefill (server tok/s) a 64k | 2.951 |
| Prefill (server tok/s) a 128k | 2.998 |
| Decode C=1 (0 / 16k / 128k) | 42,2 / 44,9 / 45,3 tok/s |
| Decode C=2 (0 / 16k / 128k) | 72,7 / 63,2 / 61,0 tok/s |
| Decode C=4 (0 / 16k / 128k) | 127,0 / 120,0 / 119,6 tok/s |
| Decode C=8 (0 / 16k / 128k) | 120,7 / 142,0 / 137,9 tok/s |
| Prompts diversos sin solapamiento (C=1/2/4/6/8) | 41,6 / 55,8 / 75,5 / 89,6 / 98,9 tok/s (105,7 tok/s en GPU) |

No se han publicado resultados de benchmarks de calidad (MMLU, HumanEval, GSM8K u otros) en la información disponible.

## Requisitos de hardware

- Hardware objetivo: 2× NVIDIA DGX Spark con GB10 (SM 12.1), TP=2 y DCP=2, interconectados por ConnectX-7 RoCEv2.
- El repositorio ocupa 181,8 GB, por lo que la inferencia requiere almacenamiento y memoria agregada del orden de esa cifra; no cabe en una GPU de consumo individual.
- VRAM estimada: no disponible de forma desagregada; la configuración está pensada para la memoria unificada de los GB10.
- GPU recomendadas: GB10 (DGX Spark) en par; otras GPU no están documentadas por el autor.
- Cabe en GPU de consumo: no, según el tamaño del repositorio y el hardware objetivo declarado.
- Opciones de despliegue: el runtime propietario `flare` del proyecto Hyperflare, con comandos `flare run <CORE_DIR> --rank 0 --rendezvous <RANK0_CX7_IP>:29800 --host 0.0.0.0 --port 8000 --no-advertise` para el rango 0 y `flare run --rank 1 --rendezvous <RANK0_CX7_IP>:29800` para el rango 1. No se documenta compatibilidad con vLLM, llama.cpp, Ollama o TGI.
- Latencia y throughput: ver la tabla de benchmarks; el decode se mantiene entre 42 y 45 tok/s con C=1 y escala hasta 142 tok/s con C=8.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Licencia | Disponibilidad | Notas |
|---|---|---|---|---|---|
| GLM-5.3-Flash-FP4-Local-FLARE (este) | 25.332.494 declarados (inconsistente) | 1.048.576 | no disponible | Hugging Face, 0 descargas | Preparación de despliegue para 2× GB10 |
| nvidia/GLM-5.3-Flash-FP4-Local | no disponible | no disponible | no disponible | Hugging Face (modelo base) | Referencia directa; sin datos de rendimiento en esta ficha |
| Otros modelos GLM de la familia Flash | no disponible | no disponible | no disponible | no disponible | No se dispone de datos verificados en la información proporcionada |

No se dispone de información suficiente para comparar con alternativas de la misma categoría en parámetros, contexto o rendimiento.

## Limitaciones y advertencias

- Los 25.332.494 parámetros declarados en safetensors son incompatibles con un repositorio de 181,8 GB y con la naturaleza del modelo base; el dato debe tratarse como no fiable.
- La licencia no está declarada, lo que impide confirmar si se permite uso comercial. Es imprescindible verificar la licencia del modelo base nvidia/GLM-5.3-Flash-FP4-Local antes de cualquier despliegue en producción.
- Los idiomas soportados no están documentados; no se puede garantizar calidad en castellano ni en otros idiomas.
- El artefacto está acoplado al runtime `flare` y al hardware GB10; no hay evidencia de compatibilidad con vLLM, llama.cpp, Ollama o TGI.
- El repositorio registra 0 descargas y 0 likes, por lo que no existe validación comunitaria del funcionamiento ni de las métricas publicadas.
- Las métricas de rendimiento provienen exclusivamente del autor y no han sido replicadas de forma independiente.
- No se han publicado evaluaciones de sesgos, alucinación o robustez para este artefacto concreto.
- La cuantización NVFP4/MXFP8 puede degradar la calidad en tareas sensibles frente a BF16; el autor solo garantiza ausencia de pérdida en las cabezas de draft, no en el decodificador principal.
- El uso de decodificación especulativa MTP con `--mtp-only` puede alterar la distribución de salida respecto a la decodificación estándar; conviene validar en la tarea concreta.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/jedi-95/GLM-5.3-Flash-FP4-Local-FLARE
- Modelo base: https://huggingface.co/nvidia/GLM-5.3-Flash-FP4-Local
- Paper, blog, repositorio o demo del proyecto Hyperflare: no disponible en la información proporcionada.
