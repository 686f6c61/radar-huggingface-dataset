# Muoniolalusta/DeepSeek-V4.1-Flash-UNCENSORED-affinity-2.875bpw

## Resumen

DeepSeek-V4.1-Flash-UNCENSORED-affinity-2.875bpw es un contenedor cuantizado del checkpoint comunitario `dealignai/DeepSeek-V4.1-Flash-UNCENSORED-FP8`, que a su vez deriva del modelo base `deepseek-ai/DeepSeek-V4.1-Flash`. Lo publica el usuario Muoniolalusta (no es una release oficial de DeepSeek ni del motor affinity) y está pensado exclusivamente para ejecutarse en el motor de inferencia affinity, escrito en C++/HIP por Yoshi Exeler, sobre dos GPU AMD Radeon AI PRO R9700 (gfx1201). No carga en llama.cpp, vLLM ni SGLang.

La arquitectura subyacente es un transformer MoE de 40 capas con 384 expertos enrutados (top-6), dimensión oculta 5120 y vocabulario de 129280 tokens, al que se añaden un indexador de atención dispersa de dos niveles, capas engram de n-gramas y una torre de visión (DeepSeek ViT). La cuantización afecta solo a los expertos enrutados, codificados a 2.875 bits por peso mediante un codebook de dos variantes con 1024 entradas cada una y ponderación por imatrix; los pesos densos permanecen en FP8 y embedding/cabeza en bf16.

El interés de esta ficha es doble: por un lado documenta un caso real de cuantización agresiva por debajo de 3 bpw de un MoE de gran tamaño, y por otro ilustra un ecosistema de inferencia alternativo (affinity + ROCm sobre RDNA4) que compite con las pilas CUDA habituales. El checkpoint está "abliterado" (sin censura, vía DPO/ablación de rechazos) y se distribuye bajo licencia DeepSeek, con las implicaciones legales y de seguridad que eso conlleva.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer MoE con atención dispersa de dos niveles, capas engram y torre de visión (DeepSeek ViT); 40 capas |
| Parametros totales | no disponible (el repositorio ocupa 211.0 GB; los expertos enrutados pesan ~93 GiB de los 191.32 GiB del contenedor) |
| Parametros activos | top-6 de 384 expertos enrutados (porcentaje exacto de parámetros activos no disponible) |
| Longitud de contexto | no disponible como cifra oficial; el motor se lanza con `--kv-size 524288` y `--kv-commit 262144`, y hay mediciones a `l64k` (64k tokens) |
| Tipos de cuantizacion | Expertos enrutados a 2.875 bpw (codebook de 2×1024 entradas, ponderación imatrix); pesos densos en FP8; embedding y cabeza en bf16 |
| Idiomas soportados | no disponibles |
| Licencia | deepseek-license (etiquetada como `other` en el Hub) |
| Formato de pesos | Contenedor propietario `.aff` (5 partes `model-uc.aff.part-00` a `part-04`), más `model-uc.dspark.aff` (cabeza de decodificación especulativa), `model-uc.engram` (sidecar n-gram) y `uc-v41cb.raw` (codebook) |

## Arquitectura y entrenamiento

El modelo base es un MoE disperso de 40 capas con 384 expertos enrutados y activación top-6, dimensión oculta 5120 y vocabulario de 129280 tokens. Incorpora un indexador de atención dispersa de dos niveles (sparse-attention indexer) que reduce el coste de atención sobre contextos largos, capas engram que almacenan n-gramas en los niveles 1 y 14, y una torre de visión basada en DeepSeek ViT conectada al prefill y al endpoint de chat. El checkpoint original se distribuye en FP8.

El proceso de cuantización de este contenedor es selectivo: solo los expertos enrutados (unos 93 GiB del total de 191.32 GiB) se codifican a 2.875 bpw mediante un codebook de cuantización de affinity con dos variantes de 1024 entradas, ponderado por una matriz de importancia (imatrix) que el propio motor puede generar a partir de las activaciones del modelo ("on-GPU imatrix calibration"). Los pesos densos se mantienen en FP8 (6.2 GiB) y el embedding y la cabeza en bf16. La variante "uncensored" procede de `dealignai/DeepSeek-V4.1-Flash-UNCENSORED-FP8`, un ajuste con DPO y ablación de rechazos; el autor menciona una alternativa construida desde `pqhaz/DeepSeek-V4.1-Flash-heretic` con ablación direccional y menor KL (0.210 frente a 0.333), que no es la que se distribuye aquí.

El motor affinity añade varias optimizaciones relevantes: decodificación especulativa con una cabeza DSpark (5.22 GiB) que incluye una cabeza de confianza y knobs opcionales de backoff y ancho adaptativo; KV comprimido dimensionado por fuente kv (de 1016 a 100 MiB por tarjeta); tiling de la máscara del indexador (arena de prefill de 2068 a 1426 MiB por tarjeta); recuperación de tool calls DSML sin marcador ("bare") con parada al cierre de bloque; persistencia del plano de calor de colocación de expertos entre reinicios; y la variable `AFF_NOBUDGET_MAX_TOKENS` para acotar la salida cuando el cliente no envía `max_tokens`.

## Capacidades

- Generación de texto y razonamiento multi-turno sobre contextos largos, con mediciones a 64k tokens.
- Procesamiento de imágenes mediante la torre DeepSeek ViT integrada en el prefill y el endpoint de chat (el autor reporta imágenes de 546×546 y 1024×1024).
- Tool calling / function calling en formato DSML, con recuperación de llamadas sin marcador y parada al cierre de bloque para evitar desbocamiento agéntico en contextos largos.
- Razonamiento agéntico multi-paso, con mitigación del bucle de razonamiento mediante `AFF_NOBUDGET_MAX_TOKENS`.
- Decodificación especulativa con cabeza DSpark y control de confianza.
- Capacidades multilingües: no disponibles en la información proporcionada (los idiomas no se listan en la model card).
- Modo "uncensored": el checkpoint fuente ha sido sometido a DPO y ablación de rechazos, por lo que reduce las negativas a responder; no se documenta un modo "thinking" explícito ni etiquetas think en la información disponible.

## Casos de uso

- Despliegue de inferencia local de un MoE grande sobre hardware AMD: el contenedor está diseñado para dos Radeon AI PRO R9700 con ROCm, lo que permite ejecutar un modelo de escala frontier en un servidor de gama alta sin GPU NVIDIA, usando el motor affinity vía Docker (`ghcr.io/drwolfen/deepseek-v4.1-flash-r9700-affinity:v6.10.0`).
- Agentes autónomos con tool calling: la recuperación de llamadas DSML sin marcador y la parada al cierre de bloque evitan que el modelo confabule tool calls en contextos largos (el autor cita una repetición de 117k tokens que pasa de 4360 a 195 tokens de finalización), lo que lo hace adecuado para pipelines agénticos con muchas herramientas.
- Análisis de documentos extensos: con KV configurable hasta 524288 y mediciones estables a 64k tokens, sirve para resumir o extraer información de contratos, informes o expedientes largos en una sola pasada.
- Procesamiento de imágenes en flujo de chat: la torre ViT integrada permite consultas sobre capturas, diagramas o documentos escaneados sin un pipeline de visión separado, con latencias de 3.25 s para 546×546 y 38 s para 1024×1024 según el autor.
- Investigación sobre cuantización extrema: el contenedor es un caso de estudio de cuantización selectiva a 2.875 bpw con codebook e imatrix sobre un MoE, útil para medir la degradación de calidad frente a FP8 y para reproducir la metodología con otros checkpoints.
- Evaluación de pilas de inferencia alternativas: permite comparar affinity + ROCm frente a vLLM/SGLang + CUDA en términos de throughput (hasta 48–56 tok/s en caliente con dos R9700) y latencia de prefill (2656 tok/s en frío, 5437 tok/s con pp2).
- Experimentación con modelos sin censura: para investigación sobre alineación, ablación de rechazos y comportamiento del modelo ante prompts que los checkpoints alineados rechazan, siempre dentro de los límites legales aplicables.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks de calidad (MMLU, HumanEval, GSM8K, etc.) en la información disponible. Los únicos datos numéricos son de rendimiento del motor sobre dos Radeon AI PRO R9700 con la versión v6.10.0:

| Metrica | Valor |
|---|---|
| Decodificacion (DSpark suite_c) | 24.99 tok/s agregado, 25.40 tok/s en streaming (73.03% de acierto) |
| Decodificacion p4k tg2 | 22.88 tok/s |
| Decodificacion l64k tg1 | 48.91 tok/s |
| Decodificacion en caliente tg2 | 48–56 tok/s |
| Prefill l64k | 2656.0 tok/s en frio, 5437.4 tok/s con pp2 |
| Arranque en frio | 77.7 s (-16.3%, 1.77 s en slabs SDMA) |
| Medicion original v1.0.0 (0925) | 18–19.6 tok/s decode (24–25 en rafaga), ~1000 tok/s prefill en frio |
| ViT 546×546 | 13.2 s → 3.25 s |
| ViT 1024×1024 | de minutos a 38 s |

## Requisitos de hardware

- VRAM: el contenedor completo ocupa 191.32 GiB, más 5.22 GiB de la cabeza DSpark y 506 KiB del sidecar engram; se distribuye entre dos GPU de 32 GiB (64 GiB totales) con colocación de expertos gestionada por el motor.
- GPU recomendadas: 2 × AMD Radeon AI PRO R9700 (gfx1201, 32 GiB) con ROCm 10.1.0-full; el autor no reporta soporte para otras GPU.
- Cabe en GPU de consumo: no, requiere dos GPU profesionales de 32 GiB y un servidor con dos ranuras PCIe 3.0 x16 saturadas a 28.7 GT/s full-duplex.
- CPU y RAM: dual Xeon Platinum 8160 con 754 GiB de RAM; el autor recomienda más de 200 GiB de RAM.
- Despliegue: exclusivamente mediante el motor affinity (Docker `ghcr.io/drwolfen/deepseek-v4.1-flash-r9700-affinity:v6.10.0`); no es compatible con llama.cpp, vLLM, Ollama, TGI ni SGLang.
- Latencia y throughput: ver la tabla de benchmarks; el cuello de botella actual es PCIe 3.0 x16, y el autor indica que futuras mejoras requieren PCIe 4.0 o 5.0.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Licencia | Disponibilidad | Notas |
|---|---|---|---|---|---|
| DeepSeek-V4.1-Flash-UNCENSORED-affinity-2.875bpw | MoE, top-6 de 384 expertos (totales no disponibles) | KV hasta 524288 configurable; mediciones a 64k | deepseek-license | Hub, contenedor `.aff` de 5 partes | Solo motor affinity, ROCm, 2×R9700 |
| deepseek-ai/DeepSeek-V4.1-Flash | Misma arquitectura base | no disponible | deepseek-license | Hub (modelo oficial) | Pesos originales, presumiblemente FP8; requiere pila compatible |
| dealignai/DeepSeek-V4.1-Flash-UNCENSORED-FP8 | Misma arquitectura base | no disponible | no disponible en la informacion | Hub | Checkpoint fuente de este contenedor, sin cuantizar a 2.875 bpw |
| pqhaz/DeepSeek-V4.1-Flash-heretic | Misma arquitectura base | no disponible | no disponible en la informacion | Hub | Ablacion direccional con KL 0.210 frente a 0.333 del checkpoint usado aqui |

No se dispone de datos de benchmarks de calidad para establecer una comparación de rendimiento entre estas variantes.

## Limitaciones y advertencias

- No es una release oficial: el autor indica explícitamente que "nothing here is an official DeepSeek or affinity release; it is a personal quantisation of an abliterated community checkpoint".
- El contenedor solo carga en el motor affinity con el port V4.1; no funciona en llama.cpp, vLLM, SGLang, Ollama ni TGI, lo que limita su portabilidad y el soporte disponible.
- La cuantización a 2.875 bpw de los expertos enrutados puede degradar la calidad frente al FP8 original; no se han publicado evaluaciones de calidad que cuantifiquen esa pérdida.
- El checkpoint está "uncensored" (DPO/ablación de rechazos): puede generar contenido dañino, ilegal o inexacto sin las salvaguardas habituales, y su uso comercial está sujeto a la deepseek-license, cuyos términos deben revisarse antes de cualquier despliegue en producción.
- Riesgo de alucinación y de desbocamiento agéntico: el autor documenta problemas de confabulación en tool calls con contextos largos, mitigados parcialmente por la recuperación DSML sin marcador y `AFF_NOBUDGET_MAX_TOKENS`, pero no eliminados.
- Idiomas soportados no documentados; el comportamiento multilingüe no está garantizado ni evaluado.
- Estado de mantenimiento: el propio contenedor se marca como "0925 Legacy Checkpoint" y remite a checkpoints más recientes (`1017`) con correcciones en el tool calling DSML; usar esta versión implica asumir que está superada.
- Rendimiento limitado por PCIe 3.0 x16 (28.7 GT/s full-duplex); mejoras futuras requieren hardware con PCIe 4.0 o 5.0.
- Requiere hardware específico (2×R9700, ROCm 10.1.0-full, más de 200 GiB de RAM) y un proceso manual de reensamblado (`cat model-uc.aff.part-* > model-uc.aff`) y verificación de checksums.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/Muoniolalusta/DeepSeek-V4.1-Flash-UNCENSORED-affinity-2.875bpw
- Checkpoint alternativo (1017, MoonMath): https://huggingface.co/Muoniolalusta/DeepSeek-V4.1-Flash-1017-MoonMath-aff
- Checkpoint alternativo (1017, uncensored): https://huggingface.co/Muoniolalusta/DeepSeek-V4.1-Flash-1017-UNCENSORED-affinity-2.875bpw
- Repositorio del autor con despliegue y mediciones: https://github.com/drwolfen/deepseek-v4.1-flash-r9700-affinity
- Motor affinity: https://codeberg.org/StillDeadcode/affinity
- Modelo base oficial: https://huggingface.co/deepseek-ai/DeepSeek-V4.1-Flash
- Checkpoint fuente uncensored: https://huggingface.co/dealignai/DeepSeek-V4.1-Flash-UNCENSORED-FP8
- Checkpoint heretic alternativo: https://huggingface.co/pqhaz/DeepSeek-V4.1-Flash-heretic
