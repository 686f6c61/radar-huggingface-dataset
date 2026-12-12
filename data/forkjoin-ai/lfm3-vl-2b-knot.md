# forkjoin-ai/lfm3-vl-2b-knot

## Resumen

`forkjoin-ai/lfm3-vl-2b-knot` es una redistribucion empaquetada del modelo multimodal `LiquidAI/LFM3-VL-2B`, publicado por el usuario forkjoin-ai en formato `.knot`. El artefacto combina en un unico fichero el decodificador de texto LFM3 de 24 capas (extraido del GGUF `LFM3-VL-2B-Q4_K_M.gguf`) con el codificador de vision de 14 capas y el proyector de 25M de parametros del `mmproj-LFM3-VL-2B-BF16.gguf`. El modelo base pertenece a la familia LFM3 de Liquid AI, orientada a vision-lenguaje, y este paquete se limita a recomponer sus pesos en un contenedor propietario del ecosistema forkjoin.

La relevancia de esta ficha es acotada: no se trata de un modelo nuevo ni de un fine-tuning con datos adicionales, sino de una redistribucion con una cuantizacion concreta (texto en Q4_K_M, vision en F32 tras ensanchar los tensores BF16). El autor documenta un proceso de verificacion de admision (`monster-guard qspec verify`) con pruebas sobre imagenes sinteticas de color solido, y una comparacion de paridad numerica del kernel de vision frente a una referencia independiente en NumPy. No hay informacion sobre el entrenamiento, el dataset ni evaluaciones de capacidades generales.

El paquete esta pensado para ejecutarse con el runtime propio de forkjoin (`model_lfm3vl_vit.rs` y `lfm3vl-serve.rs`), no con las herramientas estandar del ecosistema. Para cualquier uso en produccion conviene partir del modelo original de Liquid AI y de su licencia LFM Open License v1.0, que se aplica tambien a esta redistribucion.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Vision-lenguaje: decodificador de texto LFM3 (24 capas) + codificador de vision (14 capas) + proyector de 25M de parametros |
| Parametros totales | no disponible (el nombre comercial indica 2B; no se detalla el desglose) |
| Parametros activos | no aplica (no se describe como MoE) |
| Longitud de contexto | no disponible |
| Tipos de cuantizacion | Texto en Q4_K_M; vision en F32 (ensanchado desde BF16); empaquetado en `.knot` |
| Idiomas soportados | no disponible |
| Licencia | LFM Open License v1.0 (lfm1.0), heredada del modelo base |
| Formato de pesos | `.knot` (contenedor propio de forkjoin); los GGUF de origen son `LFM3-VL-2B-Q4_K_M.gguf` y `mmproj-LFM3-VL-2B-BF16.gguf` |

## Arquitectura y entrenamiento

El modelo es un vision-lenguaje de dos torres: un decodificador de texto LFM3 de 24 capas y un codificador de vision tipo ViT de 14 capas, unidos por un proyector de 25M de parametros. El procesamiento de imagen descrito en la model card usa parches de 16x16 sobre una imagen redimensionada a 256x256, lo que produce 64 tokens de imagen por entrada. No se detalla el tipo de atencion, la posicion de las capas de vision ni la estrategia de fusion multimodal mas alla de la existencia del proyector.

No hay informacion sobre el entrenamiento del modelo base: ni numero de tokens, ni composicion del dataset, ni si hubo RLHF, DPO o ajuste por instrucciones. Tampoco se documenta ninguna innovacion de decodificacion o atencion. Lo unico verificable en esta publicacion es el proceso de empaquetado: los tensores de vision en BF16 se ensanchan a F32 y el decodificador de texto se mantiene en Q4_K_M. El autor reporta una verificacion de paridad del kernel de vision frente a una referencia NumPy con diferencia absoluta maxima de 4.98e-6 y media de 1.19e-7, y confirma que `llama-mtmd-cli` de llama.cpp responde correctamente sobre el mismo par GGUF+mmproj.

## Capacidades

- Generacion de texto y respuesta multimodal a partir de imagenes, segun la naturaleza vision-lenguaje del modelo base.
- Procesamiento de imagenes en parches de 16x16 con 64 tokens de imagen por entrada a 256x256.
- Clasificacion visual simple verificada: el autor demuestra que una imagen roja solida produce `Red` como argmax y una azul produce `Blue`.
- Capacidades de razonamiento, codigo, matematicas y tool calling: no documentadas en la informacion disponible.
- Soporte de agentes y razonamiento multi-paso: no documentado.
- Capacidades multilingues: no documentadas.
- Modo thinking, audio u otras modalidades: no documentado.

## Casos de uso

- Verificacion de pipelines de vision: el paquete incluye pruebas de admision reproducibles (imagen roja y azul solidas) que sirven para validar que un despliegue del runtime forkjoin carga correctamente los tensores de vision y texto.
- Despliegue en el runtime propio de forkjoin: el autor referencia `lfm3vl-serve.rs` y una "serving lane" probada en el edge de forkjoin-ai, por lo que el caso natural es servir el modelo dentro de esa infraestructura.
- Pruebas de paridad numerica: la comparacion contra una referencia NumPy con error maximo de 4.98e-6 permite usar el artefacto como banco de pruebas para kernels de vision personalizados.
- Evaluacion de cuantizacion Q4_K_M en multimodal: util para medir como afecta mantener el texto en 4 bits mientras la vision va en F32, en terminos de calidad y consumo de memoria.
- Integracion con llama.cpp como referencia cruzada: dado que `llama-mtmd-cli` responde correctamente sobre los GGUF de origen, se puede usar el par GGUF+mmproj para comparar resultados frente al empaquetado `.knot`.
- Archivado y redistribucion controlada: al ser un unico fichero de 1,8 GB con sha256 documentado, facilita la distribucion interna de pesos verificables en entornos con requisitos de integridad.
- Prototipado de tareas de descripcion de imagenes: si se confirma el comportamiento del modelo base, el paquete puede servir para experimentos iniciales de captioning y VQA, aunque sin garantias documentadas en esta publicacion.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible. La unica metrica objetiva es la verificacion de admision: imagen roja solida con argmax `Red` (token 15684) a logit 20.563, imagen azul solida con argmax `Blue` (token 30965) a logit 20.634, y paridad del kernel de vision con diferencia absoluta maxima de 4.98e-6 y media de 1.19e-7 frente a una referencia NumPy.

## Requisitos de hardware

- VRAM estimada para inferencia: el fichero `.knot` ocupa 1.848.945.345 bytes (aproximadamente 1,72 GiB), por lo que se necesita al menos esa cantidad de memoria mas el overhead del runtime.
- GPU recomendadas: no disponible. El autor no especifica hardware de referencia.
- Compatibilidad con GPU de consumo: no confirmada. El tamano del artefacto es compatible con GPUs de consumo con 4 GB o mas de VRAM, pero no hay validacion publicada.
- Opciones de despliegue: runtime propio de forkjoin (`model_lfm3vl_vit.rs`, `lfm3vl-serve.rs`); los GGUF de origen son compatibles con `llama.cpp` mediante `llama-mtmd-cli`, segun la verificacion del autor.
- Latencia y throughput: no disponibles.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Formato | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| forkjoin-ai/lfm3-vl-2b-knot | no disponible (2B nominal) | no disponible | `.knot` | LFM Open License v1.0 | Hugging Face, 0 descargas |
| LiquidAI/LFM3-VL-2B | no disponible (2B nominal) | no disponible | safetensors/GGUF (no confirmado) | LFM Open License v1.0 | Hugging Face, modelo base |
| Otros vision-lenguaje de ~2B | no disponible | no disponible | no disponible | no disponible | no disponible |

La unica comparacion documentada es con el modelo base `LiquidAI/LFM3-VL-2B`, del que este paquete es una redistribucion con cuantizacion fija. No se aportan datos para comparar con alternativas de la misma categoria.

## Limitaciones y advertencias

- No es un modelo nuevo ni un fine-tuning: es una redistribucion de pesos del modelo base con una cuantizacion concreta, sin datos de entrenamiento adicionales.
- La cuantizacion del texto en Q4_K_M puede degradar la calidad respecto al modelo original en precision completa; no se han publicado evaluaciones que cuantifiquen esa perdida.
- La vision se ensancha de BF16 a F32, lo que aumenta el tamano del artefacto sin anadir informacion.
- El formato `.knot` es propietario del ecosistema forkjoin y no es compatible con herramientas estandar como vLLM, TGI, Ollama o llama.cpp; para usar estas ultimas hay que recurrir a los GGUF de origen.
- Las unicas pruebas publicadas son sobre imagenes sinteticas de color solido, un test de humo que no demuestra capacidades reales de VQA, captioning u OCR.
- No hay informacion sobre sesgos, riesgo de alucinacion, idiomas soportados ni comportamiento en contextos largos.
- La licencia LFM Open License v1.0 impone condiciones de uso que deben revisarse antes de cualquier explotacion comercial; el autor remite al fichero LICENSE del modelo base.
- El repositorio registra 0 descargas y 0 likes, sin senales de validacion por parte de la comunidad.
- El identificador de fecha de creacion (2026-12-12) es anomalo y conviene tratarlo con cautela.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/forkjoin-ai/lfm3-vl-2b-knot
- Modelo base: https://huggingface.co/LiquidAI/LFM3-VL-2B
- Licencia LFM Open License v1.0: https://huggingface.co/LiquidAI/LFM3-VL-2B/blob/main/LICENSE
