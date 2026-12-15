# Enochxyn/Mage-VL-GGUF

## Resumen

Mage-VL-GGUF es la distribucion cuantizada en formato GGUF de microsoft/Mage-VL, un modelo vision-lenguaje (VLM) codec-nativo orientado a comprension de video e imagen. Lo publica el usuario Enochxyn en Hugging Face y esta pensado para ejecutarse en llama.cpp, lo que permite inferencia local en hardware de consumo. El modelo base combina un vision tower propio (Mage-ViT) con el backbone de texto Qwen3-4B-Instruct-2507 congelado, sumando unos 4.411 millones de parametros totales.

La relevancia de esta ficha reside en que reproduce, en formato GGUF, el camino de entrada codec-nativo descrito en el paper: seleccion de bloques del bitstream de video, empaquetado en canvas y coordenadas espacio-temporales por patch, en lugar del muestreo de frames convencional. Se distribuye con licencia Apache 2.0 y varios niveles de cuantizacion (BF16, Q8_0, Q4_K_M) tanto para el backbone como para el proyector multimodal.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Vision-language model: vision tower Mage-ViT (ViT-Large/16) + backbone de texto Qwen3-4B-Instruct-2507 congelado |
| Parametros totales | 4.411.424.256 (pesos completos segun metadatos del Hub) |
| Parametros activos | No aplica (no es MoE) |
| Longitud de contexto | No disponible en la informacion proporcionada |
| Tipos de cuantizacion | BF16, Q8_0, Q4_K_M (backbone); BF16 y Q8_0 (mmproj) |
| Idiomas soportados | No disponible en la informacion proporcionada |
| Licencia | Apache 2.0 |
| Formato de pesos | GGUF (llama.cpp) |

Detalle de ficheros publicados:

| Fichero | Tamano | BPW | Tensores | Notas |
|---|---|---|---|---|
| Mage-VL-BF16.gguf | 8.22 GiB | 16.05 | 399 | backbone de texto, precision completa |
| Mage-VL-Q8_0.gguf | 4.37 GiB | 8.50 | 399 | casi sin perdida |
| Mage-VL-Q4_K_M.gguf | 2.53 GiB | 4.91 | 399 | opcion recomendada por defecto |
| mmproj-Mage-VL-BF16.gguf | 0.62 GiB | 16.05 | 298 | vision tower + proyector |
| mmproj-Mage-VL-Q8_0.gguf | 0.33 GiB | 8.58 | 298 | vision tower cuantizado |

## Arquitectura y entrenamiento

El modelo base sigue un diseno de dos torres. El vision tower, Mage-ViT, es un ViT-Large/16 con 1024 dimensiones ocultas, 24 capas, 16 cabezas, patch de 16 y RoPE tridimensional con reparto 4:6:6 en t:h:w y fusion espacial 2x2. Se construye sobre la arquitectura OneVision Encoder pero se entrena desde cero con aproximadamente 560 millones de imagenes sin etiquetar y 100 millones de frames de video sin etiquetar, una veinteava parte de los pares imagen-texto de SigLIP2. El paper reporta paridad en representacion de imagen con SigLIP2 (ImageNet 85,69 frente a 85,92 en sonda lineal) y mejores resultados en video (HMDB-51 85,13 frente a 84,61; K400 84,83 frente a 83,93).

El backbone de texto es Qwen3-4B-Instruct-2507 sin modificar: 36 capas, 2560 dimensiones ocultas, 32 cabezas de atencion y 8 cabezas KV, vocabulario de 151936. Segun el paper, el modelo de lenguaje permanece congelado durante el entrenamiento del streaming gate, de modo que las contribuciones se concentran en el camino de entrada codec-nativo, la receta de entrenamiento del vision tower (desde cero, resolucion variable, imagen y video conjuntos) y el diseno de sistema (System 1 event gate mas decodificador System 2 congelado). No se dispone de informacion sobre RLHF, DPO ni numero total de tokens de entrenamiento del backbone.

La conversion a GGUF se realizo con `convert_hf_to_gguf.py` de llama.cpp b12977, con tokenizer gpt2, pre-tokenizer qwen2 y eos 151645. El vision tower y el backbone tienen la misma forma que en Mage-VL-Cowork, por lo que el camino `magevl` existente en llama.cpp carga estos ficheros directamente.

## Capacidades

- Comprension de imagen: descripcion, analisis y respuesta a preguntas sobre imagenes (pipeline image-text-to-text).
- Comprension de video: resumen y analisis de clips mediante muestreo de frames con ffmpeg o mediante el camino codec-nativo con preprocesado.
- Camino codec-nativo: seleccion de bloques del bitstream, empaquetado en canvas y coordenadas espacio-temporales por patch con texto de timestamp entre los runs de tokens.
- Conversacion multi-turno: tags `conversational` y soporte de chat template (`--jinja` en llama-server).
- Servidor compatible con OpenAI: se puede exponer mediante `llama-server` en endpoints compatibles.
- Capacidades de tool calling, function calling, agentes y razonamiento multi-paso: no documentadas en la informacion proporcionada.
- Capacidades multilingues: no documentadas en la informacion proporcionada.
- Capacidades de audio: no disponibles.

## Casos de uso

- Resumen de video local: con `llama-mtmd-cli --video clip.mp4 --video-fps 0.1` se puede resumir un clip en un portatil o estacion de trabajo sin GPU de datacenter, usando Q4_K_M (2,53 GiB) mas el mmproj Q8_0 (0,33 GiB).
- Analisis de video codec-nativo: para aplicaciones donde el muestreo de frames pierde informacion relevante (escenas con cambios rapidos o contenido de alto movimiento), el camino codec-nativo con `magevl-prep` y `magevl-export` conserva los bloques seleccionados del bitstream y sus coordenadas espacio-temporales.
- Servidor de inferencia multimodal compatible con OpenAI: `llama-server -m Mage-VL-Q4_K_M.gguf --mmproj mmproj-Mage-VL-BF16.gguf -c 8192 --jinja` permite integrar el modelo en aplicaciones existentes que hablan la API de OpenAI sin cambiar el cliente.
- Descripcion automatica de imagenes en pipelines de accesibilidad o catalogacion: el modelo acepta imagenes sueltas con `--image` y genera descripciones detalladas, adecuado para etiquetado masivo en local.
- Prototipado de investigacion en vision-lenguaje: al ser Apache 2.0 y ejecutable en llama.cpp, sirve para experimentar con el camino codec-nativo (posiciones 2x2, partes con timestamps) sin depender de infraestructura de GPU.
- Evaluacion de cuantizacion en tareas multimodales: la disponibilidad de BF16, Q8_0 y Q4_K_M del backbone y de BF16 y Q8_0 del proyector permite medir el impacto de la cuantizacion en calidad de descripcion de imagen y video.

## Benchmarks y rendimiento

El paper del modelo base reporta los siguientes resultados del vision tower (no del modelo completo en tareas de VQA):

| Benchmark | Mage-ViT | SigLIP2 |
|---|---|---|
| ImageNet (sonda lineal) | 85,69 | 85,92 |
| HMDB-51 | 85,13 | 84,61 |
| K400 | 84,83 | 83,93 |

No se han publicado resultados de benchmarks del modelo completo (MMLU, HumanEval, GSM8K, VideoMME, etc.) en la informacion disponible. Tampoco hay mediciones de latencia o throughput para las cuantizaciones GGUF.

## Requisitos de hardware

- VRAM estimada para inferencia: Q4_K_M + mmproj Q8_0 ocupa unos 2,86 GiB de pesos; BF16 + mmproj BF16 ocupa unos 8,84 GiB. Hay que sumar el coste de la cache KV, que depende de la longitud de contexto configurada (no disponible).
- GPU recomendadas: cualquier GPU con al menos 6-8 GB de VRAM para Q4_K_M con contexto moderado; para BF16 se recomienda 12 GB o mas. No hay datos especificos de rendimiento en A100, H100 o RTX 4090 en la informacion proporcionada.
- Cabe en GPU de consumo: si, con Q4_K_M y mmproj Q8_0 en tarjetas de 6-8 GB (por ejemplo, RTX 3060, RTX 4060, RTX 4070). El backbone BF16 solo cabe en tarjetas de 12 GB o mas.
- Opciones de despliegue: llama.cpp (build b12192 o posterior, probado con b12977), `llama-mtmd-cli`, `llama-server` con `--jinja`, y `llama-mtmd-positions` para el camino codec-nativo (requiere el fork `mtmd-positions-clean`).
- Latencia y throughput estimados: no disponibles en la informacion proporcionada.
- Requisito de build: es imprescindible una version de llama.cpp con soporte del proyector multimodal `magevl` (PR #31819, desde b12192). El parche de conversion solo es necesario para crear los GGUF, no para cargarlos.

## Comparativa con modelos similares

No se dispone de datos comparativos publicados en la informacion proporcionada para modelos de la misma categoria (VLM de ~4B en GGUF). Como referencia estructural, el propio modelo base se compara en el paper con SigLIP2 en representacion visual, pero no hay comparativa de rendimiento end-to-end con alternativas como Qwen2.5-VL-3B o InternVL2.5-4B en el material disponible.

| Modelo | Parametros | Contexto | Licencia | Formato GGUF |
|---|---|---|---|---|
| Mage-VL (base) | 4,41B | no disponible | Apache 2.0 | si (esta ficha) |
| Qwen2.5-VL-3B | no disponible en la informacion | no disponible | no disponible | no disponible |
| InternVL2.5-4B | no disponible en la informacion | no disponible | no disponible | no disponible |

## Limitaciones y advertencias

- El camino codec-nativo no esta incluido en los ficheros GGUF: requiere preprocesado con `codec-video-prep` y `mage-vl-gguf-win`, y un fork de llama.cpp (`mtmd-positions-clean`). Sin ese preprocesado, el modelo funciona con muestreo de frames convencional.
- El fichero `mmproj-*` es obligatorio: el backbone solo no puede procesar imagenes ni video.
- Las posiciones deben estar en el orden de bloques 2x2 que consume el grafo de vision; una tabla en orden raster produce descripciones distorsionadas de forma silenciosa.
- En el preprocesado hay que fijar `--thread-type frame`: los modos frame y slice no decodifican de forma identica y solo frame es byte-identico al paquete de preprocesado publicado.
- El backbone de texto es Qwen3-4B-Instruct-2507 congelado, por lo que las capacidades de razonamiento y codigo del modelo completo estan acotadas por las de ese LLM de 4B.
- No hay informacion sobre sesgos, idiomas soportados ni riesgo de alucinacion especifico en la documentacion disponible.
- Licencia Apache 2.0: permite uso comercial, pero conviene revisar las condiciones del modelo base microsoft/Mage-VL.
- El repositorio tiene 1099 descargas y 1 like en el momento de la consulta, por lo que la validacion comunitaria es limitada.
- La cuantizacion Q4_K_M es la recomendada por el autor, pero no hay mediciones publicadas de la perdida de calidad frente a BF16.

## Enlaces

- Repositorio GGUF: https://huggingface.co/Enochxyn/Mage-VL-GGUF
- Modelo base: https://huggingface.co/microsoft/Mage-VL
- Preprocesado codec-nativo: https://github.com/EnochxynL/codec-video-prep/tree/windows
- Fork de llama.cpp con posiciones: https://github.com/EnochxynL/llama.cpp/tree/mtmd-positions-clean
- Bootstrap y orquestacion en Windows: https://github.com/EnochxynL/mage-vl-gguf-win
- Parche de conversion: https://github.com/EnochxynL/llama.cpp/compare/master...EnochxynL:llama.cpp:pr-magevl-base?expand=1
- PR de soporte Mage-VL en llama.cpp: https://github.com/ggml-org/llama.cpp/pull/31819
