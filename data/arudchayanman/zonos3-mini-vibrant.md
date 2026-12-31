# ArudchayanMAN/ZONOS3-Mini-Vibrant

## Resumen

ZONOS3-Mini-Vibrant (v1.5.3) es un fine-tune comunitario, no oficial, del modelo de síntesis de voz Zyphra/ZONOS3-Mini para inglés. Lo publica el usuario ArudchayanMAN bajo licencia Apache-2.0 y está orientado a TTS expresivo con control de estilo mediante "steering" en la capa 9 del backbone, lo que permite introducir susurros, suspiros y otras indicaciones de entrega. El modelo se distribuye principalmente en formato GGUF mezclado q4_0/q8_0 (632,71 MiB) y como checkpoint BF16 safetensors (1.690,26 MiB).

El punto diferencial es la destilación sobre tokens ZAC-1 crudos generados por Zyphra/ZONOS3-Small (61B totales / 3,9B activos como profesor), combinados con un 12,0 % de habla humana real bajo licencia CC-BY-4.0. El resultado es un modelo de 886M parámetros totales y unos 100M activos, según declara el autor, pensado para ejecutarse localmente en GPUs de consumo y para integrarse en agentes de voz.

Es relevante ahora porque demuestra que un fine-tune comunitario puede ofrecer control fino de prosodia y estilo (steering) en un modelo pequeño, con latencias muy bajas (0,22–0,26× RTF y 128–143 ms de TTFA en una RTX 3050 Laptop de 4 GB), aunque el propio autor documenta fallos de fiabilidad en sus pruebas automatizadas.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Backbone tipo transformer para TTS con codec ZAC-1 y encoder de hablante; mezcla GGUF q4_0/q8_0 y checkpoint BF16 |
| Parametros totales | 886M (según el autor) |
| Parametros activos | ~100M (según el autor) |
| Longitud de contexto | no disponible |
| Tipos de cuantizacion | GGUF q4_0/q8_0 (mezcla), GGUF q8_0; BF16 en safetensors |
| Idiomas soportados | inglés (en) |
| Licencia | Apache-2.0 (runtime Zyphra/ZONOS3 bajo MIT) |
| Formato de pesos | safetensors (BF16), GGUF, adaptadores de steering (GGUF + JSON de calibración) |

## Arquitectura y entrenamiento

El modelo parte de Zyphra/ZONOS3-Mini y se ha afinado sobre tokens ZAC-1 crudos procedentes del profesor Zyphra/ZONOS3-Small (61B totales, 3,9B activos) junto con un 12,0 % de habla humana real con licencia CC-BY-4.0. El autor describe el proceso como destilación de un profesor grande a un modelo pequeño, manteniendo el codec ZAC-1 y el encoder de hablante del upstream. El backbone mezclado ocupa 632,71 MiB y, junto con los archivos obligatorios del upstream (zac-keep2.gguf y spk-encoder.gguf), suma 1.107,4 MiB antes del binario servidor y de los archivos de voces.

La innovación principal es el control de estilo por steering en la capa 9 (L9), aplicado mediante un adaptador (`tag_steer_adapter.py`) y un fichero de calibración (`steer_v15_wave3_cal.json`). El ejemplo documentado es `[whisper]` con dosis 0.75 sobre `L7.attn` en una variante experimental (steer_v15_L7.gguf). El autor advierte que el whisper steering reduce la similitud de hablante. La inferencia no usa llama.cpp genérico: requiere el servidor GGML de Zyphra/ZONOS3 (verificado con el commit 77a3baf).

## Capacidades

- Síntesis de voz en inglés con control de estilo y entrega mediante steering (susurros, suspiros y otras indicaciones).
- Etiquetas de estilo en el texto de entrada, como `[whisper]`, procesadas por `tag_steer_adapter.py`.
- Gestión de hablantes mediante embeddings (`speaker_embedding_id`, `speaker_mode: embedding`) y endpoint `/v2/speakers`.
- Salida en WAV y streaming opcional (`stream`: true/false).
- Parámetros de control de muestreo: `temperature`, `seed`, `format`.
- Selección de idioma explícita (`en_us` en los ejemplos).
- Integración con agentes de voz (etiqueta de modelo: voice-agent).

## Casos de uso

- Atención al cliente automatizada: el modelo permite generar respuestas habladas con control de tono y entrega mediante steering (susurro, suspiro, énfasis) y se sirve desde un endpoint HTTP (`/v2/speakers`) apto para integrarse en un pipeline de voz multi-turno.
- Agentes de voz en tiempo real: con 128–143 ms de TTFA y 0,22–0,26× RTF en una RTX 3050 Laptop de 4 GB, es adecuado para asistentes conversacionales que requieren baja latencia local.
- Narración expresiva de contenido: la segmentación por etiquetas de estilo permite marcar pasajes susurrados o con matices concretos en audiolibros y guiones, aunque el autor señala que el whisper steering degrada la similitud con el hablante.
- Prototipado de voces sintéticas: con 886M totales y ~100M activos según el autor, el modelo cabe en GPUs de gama media y permite experimentar con calibraciones y estilos sin infraestructura pesada.
- Integración en entornos sin conexión: al ser Apache-2.0 y ejecutarse localmente con GGUF, es viable en dispositivos con poca VRAM, siempre que se use el servidor GGML de Zyphra/ZONOS3 y no llama.cpp genérico.
- Evaluación de investigación en destilación y steering: el repositorio incluye el dataset de entrenamiento, el informe técnico y la documentación de calibración, lo que facilita replicar experimentos de destilación con tokens ZAC-1.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks de calidad en la información disponible. El autor sí documenta métricas operativas:

| Métrica (RTX 3050 Laptop, 4 GB VRAM, build zonos3-lean, batch 1) | Resultado |
|---|---|
| RTF mediano (3 ejecuciones) | 0,22–0,26× |
| TTFA crudo | 128–143 ms |
| Ejecuciones que superan todos los objetivos de fiabilidad automatizados | 0/3 |

## Requisitos de hardware

- VRAM estimada: no disponible como cifra exacta; el autor reporta ejecución sin derrame de VRAM compartida en una RTX 3050 Laptop de 4 GB con el build compacto `zonos3-lean` y `--batch 1`.
- Tamaño de descarga principal: backbone mezclado de 632,71 MiB más 474,65 MiB de ficheros obligatorios del upstream (zac-keep2.gguf y spk-encoder.gguf), es decir, 1.107,4 MiB (1,08 GiB) antes del binario servidor y de las voces.
- GPU recomendadas: no hay lista publicada; el punto de referencia verificado es una RTX 3050 Laptop de 4 GB. Una GPU de consumo con 4 GB o más debería poder ejecutar el modelo, aunque no se aportan evidencias más allá de esa configuración.
- Opciones de despliegue: servidor GGML de Zyphra/ZONOS3 (commit 77a3baf), con `zonos3-server`; el autor advierte que llama.cpp genérico no carga los GGUF de ZONOS3-Mini. El checkpoint BF16 safetensors permite continuar el entrenamiento con PyTorch y Muon.
- Latencia y throughput: RTF mediano 0,22–0,26× y TTFA crudo de 128–143 ms en la configuración citada, con `--batch 1`.

## Comparativa con modelos similares

No disponible. La información disponible no incluye datos de benchmarks ni comparativas con otros modelos de TTS de parámetros y contexto equivalentes.

## Limitaciones y advertencias

- Es un fine-tune comunitario no oficial, sin afiliación, patrocinio ni respaldo de Zyphra, Inc.
- El propio autor reporta 0/3 ejecuciones que cumplen todos los objetivos de fiabilidad automatizados; los fallos documentados incluyen los del "Seed 1 showcase" antes de los arreglos de URL y exclamación.
- El steering de susurro reduce la similitud con el hablante; su uso intensivo puede degradar la coherencia de la voz.
- Solo se distribuye para inglés (en), con `en_us` en los ejemplos de código; no hay evidencia de soporte multilingüe.
- La demostración de la Space reproduce clips pregrabados, no síntesis en vivo, y el propio autor advierte de ello.
- Requiere el servidor GGML de Zyphra/ZONOS3; llama.cpp genérico no puede cargar los GGUF del modelo.
- La licencia Apache-2.0 es permisiva para uso comercial, pero el runtime upstream está bajo MIT y el dataset incluye habla humana CC-BY-4.0, cuyos términos de atribución deben verificarse.
- No se documenta la longitud de contexto soportada ni un esquema de evaluación de calidad objetivo (MOS o similares).

## Enlaces

- Hugging Face: https://huggingface.co/ArudchayanMAN/ZONOS3-Mini-Vibrant
- Modelo base: https://huggingface.co/Zyphra/ZONOS3-Mini
- Profesor: https://huggingface.co/Zyphra/ZONOS3-Small
- Space de comparativas: https://huggingface.co/spaces/ArudchayanMAN/zonos3-vibrant-podium
- Repositorio de reproducibilidad: https://github.com/Arudchayan/zonos3-mini-vibrant
- Checksums: https://github.com/Arudchayan/zonos3-mini-vibrant/blob/main/repro/HF_SNAPSHOT_SHA256SUMS.txt
- Runtime de inferencia: https://github.com/Zyphra/ZONOS3
- Dataset: https://huggingface.co/datasets/ArudchayanMAN/zonos3-vibrant-zac1
