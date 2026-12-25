# koelony/Qwen3-ASR-1.7B-Cantonese-HK-FP8

## Resumen

Qwen3-ASR-1.7B-Cantonese-HK-FP8 es la version cuantizada en FP8 (W8A8) de un ajuste fino del modelo de reconocimiento automatico del habla Qwen3-ASR de 1.700 millones de parametros, especializado en cantonés coloquial de Hong Kong con alternancia de codigo con ingles. Lo publica el usuario `koelony` (autor @joe2643) bajo licencia Apache 2.0 y esta pensado para transcripcion de voz a texto con salida en chino tradicional de Hong Kong.

El modelo resuelve un nicho concreto mal cubierto por los ASR genericos: el cantonés hablado informal de Hong Kong, con mezcla frecuente de terminos en ingles y jerga local. Frente a los pesos originales en BF16, esta version reduce el tamano de los pesos de 4,08 GB a 2,67 GB manteniendo una precision practicamente identica (diferencia de +0,09 puntos de CER en FLEURS `yue_hant_hk` y de -0,17 puntos en un conjunto conversacional propio).

Es relevante porque ofrece pesos abiertos listos para vLLM mediante el paquete `qwen-asr[vllm]`, con cuantizacion generada por `llm-compressor` 0.11.0 y el formato `compressed-tensors`, y porque el propio autor advierte de que en una RTX 4090 esta version es mas lenta que BF16, por lo que su ventaja real es el ahorro de memoria y no la velocidad en GPUs consumer Ada.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Qwen3-ASR: encoder de audio (`thinker.audio_tower`) mas decodificador de texto tipo transformer (`thinker.model.layers`) |
| Parametros totales | 2.038.052.480 segun metadatos del Hub (denominacion comercial: 1,7B) |
| Parametros activos | no disponible (no es MoE) |
| Longitud de contexto | no disponible en la model card; el ejemplo de uso fija `max_model_len=4096` |
| Tipos de cuantizacion | FP8 W8A8 (`FP8_DYNAMIC`: pesos FP8 E4M3 por canal, activaciones FP8 por token en dinamico); el autor publica tambien BF16 y GGUF, y cita una version NVFP4A16 de terceros |
| Idiomas soportados | yue (cantonés, yue-HK), zh, en |
| Licencia | Apache 2.0 |
| Formato de pesos | safetensors con `compressed-tensors`; existe repo GGUF separado para llama.cpp y Munia |

## Arquitectura y entrenamiento

El modelo parte de Qwen3-ASR-1.7B y es un ajuste fino orientado a cantonés de Hong Kong con alternancia de codigo con ingles, cuya salida se normaliza a chino tradicional de Hong Kong. La arquitectura combina un encoder de audio con un decodificador de texto; en esta cuantizacion solo se convirtieron a FP8 las capas `Linear` del decodificador de texto (`thinker.model.layers.*`), mientras que el encoder de audio (`thinker.audio_tower.*`), los embeddings y `lm_head` se mantienen en BF16. El proceso de cuantizacion se hizo con `llm-compressor` 0.11.0 (`compressed-tensors` 0.16.0) en modo data-free, con el mismo alcance que otras cuantizaciones publicadas del modelo base (`vrfai/Qwen3-ASR-1.7B-fp8`, `UrocyonF/Qwen3-ASR-1.7B-NVFP4`), y el repositorio incluye el `recipe.yaml`.

No se detallan en la informacion disponible el numero de tokens de entrenamiento, la composicion del dataset de ajuste ni si se aplicaron tecnicas de RLHF o DPO. El autor atribuye el ajuste fino, la cuantizacion y la exportacion GGUF a @joe2643, y la estrategia de ajuste y la direccion de recogida de datos a @sennett-lau.

## Capacidades

- Reconocimiento automatico del habla (speech-to-text) en cantonés de Hong Kong, con soporte de alternancia de codigo cantonés-ingles.
- Transcripcion a chino tradicional de Hong Kong.
- Soporte multilingue limitado a yue, zh y en, con seleccion explicita de idioma en la interfaz (`language="Cantonese"`).
- Integracion con vLLM a traves de `qwen-asr[vllm]` (version 0.0.6 citada por el autor), con API `Qwen3ASRModel.LLM` y metodo `transcribe`.
- Compatible con endpoints (tag `endpoints_compatible`).
- Uso previsto en aplicaciones de teclado por voz, como Munia, el teclado de voz de codigo abierto para macOS y Windows del propio autor.
- No se declaran capacidades de tool calling, agentes, vision ni razonamiento multi-paso; el modelo es estrictamente de transcripcion.

## Casos de uso

- Transcripcion de contenido de YouTube en cantonés de Hong Kong: el autor evalua el modelo sobre un conjunto propio de 279 clips conversacionales (1,75 horas), lo que indica que el modelo esta calibrado para audio espontaneo y no solo para lectura de texto.
- Teclados por voz y dictado en escritorio: es la funcion que le da Munia, la aplicacion de voz para macOS y Windows que lo usa, donde se necesita transcripcion de segmentos cortos y salida en chino tradicional de HK.
- Atencion al cliente en cantonés: transcripcion de llamadas y grabaciones de soporte para generar registros y analitica, aprovechando la tolerancia a la mezcla de ingles frecuente en entornos laborales de Hong Kong.
- Subtitulado de video y generacion de actas para medios locales: con lotes de audio procesados en vLLM y `max_new_tokens=256` por segmento, el modelo permite pasar horas de audio a texto sin infraestructura de gran escala.
- Sistemas de busqueda y archivado de audio: indexar grabaciones en cantonés para recuperar contenido por palabra clave, algo que los modelos genericos en mandarin fallan al cubrir la variante local.
- Evaluacion y prototipado de ASR de bajo coste en GPU consumer: con un repositorio de 2,7 GB y cuantizacion data-free, es una opcion para experimentar con vLLM en una unica tarjeta antes de escalar a BF16 o a hardware Hopper.
- Integracion en aplicaciones de accesibilidad: dictado en tiempo real para usuarios con movilidad reducida en Hong Kong, usando la version GGUF en CPU o la FP8 en GPU segun el dispositivo.

## Benchmarks y rendimiento

Resultados publicados por el autor, ejecutados en RTX 4090 con vLLM 0.14.0 a traves de `qwen-asr[vllm]` 0.0.6, decodificacion greedy, idioma forzado a cantonés. CER medido tras OpenCC t2s, normalizacion de numeros y eliminacion de espacios.

| Modelo | FLEURS `yue_hant_hk` (819 clips) | Test conversacional YouTube HK (279 clips, 1,75 h) | Tiempo por lotes FLEURS (2,65 h de audio) | p50 por clip |
|---|---:|---:|---:|---:|
| BF16 | 3,96 % | 11,40 % | 11,6 s | 0,22 s |
| FP8 (este repo) | 4,05 % | 11,23 % | 41,8 s | 0,50 s |
| NVFP4A16 | 4,49 % | 12,52 % | 8,4 s | 0,13 s |

No se han publicado resultados de benchmarks en la informacion disponible para comparaciones con modelos externos como Whisper o modelos Qwen de proposito general.

## Requisitos de hardware

- Peso de los pesos: 2,67 GB en FP8, frente a 4,08 GB en BF16. El repositorio completo ocupa 2,7 GB.
- VRAM estimada: no disponible de forma explicita; el ejemplo de la model card usa `gpu_memory_utilization=0.5` con `max_model_len=4096` y `max_new_tokens=256`, lo que deja holgura de KV-cache para peticiones concurrentes.
- GPU recomendadas: para FP8 se requieren nucleos tensores FP8, es decir, compute capability 8,9 o superior (Ada, Hopper o Blackwell). Mediciones del autor en RTX 4090 con vLLM 0.14.0; no hay mediciones publicadas en Hopper ni Blackwell.
- Consumo en GPU consumer: cabe en una RTX 4090, pero el autor informa de que en esa tarjeta la version FP8 fue unas 3,6 veces mas lenta que BF16 en tiempo por lotes (41,8 s frente a 11,6 s) y con mayor latencia p50 (0,50 s frente a 0,22 s). Recomienda BF16 o NVFP4 si solo importa la velocidad en 4090.
- Opciones de despliegue: vLLM mediante `qwen-asr[vllm]`; llama.cpp y Munia mediante el repo GGUF `koelony/Qwen3-ASR-1.7B-Cantonese-HK-GGUF`; Transformers para los pesos BF16 originales.
- Throughput y latencia: segun la tabla de benchmarks, el modelo FP8 procesa 2,65 h de audio FLEURS en 41,8 s por lotes, mientras que NVFP4A16 lo hace en 8,4 s y BF16 en 11,6 s, en el mismo entorno.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Rendimiento en el mismo test | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| Qwen3-ASR-1.7B-Cantonese-HK-FP8 | 2,04B | no disponible | CER 4,05 % FLEURS, 11,23 % test conversacional; 41,8 s por lotes | Apache 2.0 | Hub, vLLM |
| Qwen3-ASR-1.7B-Cantonese-HK (BF16) | 2,04B | no disponible | CER 3,96 % FLEURS, 11,40 % test conversacional; 11,6 s por lotes | Apache 2.0 | Hub, Transformers |
| Qwen3-ASR-1.7B-NVFP4A16 (UrocyonF) | no disponible | no disponible | CER 4,49 % FLEURS, 12,52 % test conversacional; 8,4 s por lotes | no disponible | Hub |
| Qwen3-ASR-1.7B-fp8 (vrfai) | no disponible | no disponible | no disponible | no disponible | Hub |

## Limitaciones y advertencias

- Advertencia de velocidad del propio autor: en RTX 4090 con vLLM 0.14.0 esta version fue aproximadamente 3,6 veces mas lenta que BF16; la ventaja de FP8 solo se materializa en Hopper, Blackwell o versiones futuras de vLLM, algo que el autor no ha medido.
- El alcance de la cuantizacion solo cubre el decodificador de texto; el encoder de audio sigue en BF16, por lo que el ahorro de memoria es parcial.
- El CER en habla conversacional (11,23 %) es bastante peor que en lectura de texto (4,05 %), lo que refleja la dificultad del audio espontaneo de YouTube.
- El dominio linguistico es estrecho: cantonés de Hong Kong con mezcla de ingles. No hay datos publicados de rendimiento en mandarin, otros dialectos yue o audio con ruido o acentos no nativos.
- La salida se normaliza a chino tradicional de Hong Kong; aplicaciones que necesiten chino simplificado requieren conversion posterior.
- No se detalla el dataset de ajuste ni la composicion del entrenamiento, por lo que no se pueden evaluar sesgos de dominio ni de hablante.
- La licencia Apache 2.0 permite uso comercial, pero el modelo base y las recetas de cuantizacion de terceros citadas tienen licencias no verificadas en esta ficha.
- El repo tiene 88 descargas y 0 likes en el momento de la consulta; el soporte comunitario es minimo y no hay garantias de mantenimiento.
- La etiqueta `region:us` y la compatibilidad con endpoints implican disponibilidad en la infraestructura del Hub, no un servicio gestionado con SLA.

## Enlaces

- Hugging Face: https://huggingface.co/koelony/Qwen3-ASR-1.7B-Cantonese-HK-FP8
- Modelo base BF16: https://huggingface.co/koelony/Qwen3-ASR-1.7B-Cantonese-HK
- Version GGUF: https://huggingface.co/koelony/Qwen3-ASR-1.7B-Cantonese-HK-GGUF
- Cuantizacion FP8 del modelo base (terceros): https://huggingface.co/vrfai/Qwen3-ASR-1.7B-fp8
- Cuantizacion NVFP4 del modelo base (terceros): https://huggingface.co/UrocyonF/Qwen3-ASR-1.7B-NVFP4
- Proyecto: https://koelony.com/asr/
- Demo: https://demo.koelony.com
- GitHub: https://github.com/koelony/qwen3-asr-cantonese-hk
- Munia (teclado por voz): https://koelony.com/munia/
- Perfil del autor en el Hub: https://huggingface.co/joe2643
- Perfil del autor en GitHub: https://github.com/joe2643
- Colaborador del ajuste y de los datos: https://github.com/sennett-lau
- Apoyo al proyecto: https://buymeacoffee.com/joe2643
