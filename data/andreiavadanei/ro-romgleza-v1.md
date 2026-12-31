# Andreiavadanei/ro-romgleza-v1

## Resumen

`ro-romgleza-v1` es un modelo de reconocimiento automático del habla (ASR) en streaming causal, desarrollado por Andreiavadanei y publicado en Hugging Face, especializado en rumano y en *Romglish* (code-switching rumano-ingles). Se trata de un fine-tuning del checkpoint `ro-sq` de `TelegramMessenger/TinyASR`, una arquitectura Zapformer v10 c6 con cabecera TDT (Token-and-Duration Transducer) de 66,5 millones de parametros, entrenada sobre aproximadamente 240 horas de audio rumano curado, conversacion tecnica rumano-ingles, ciberseguridad y comandos de voz ruidosos.

El modelo se distribuye cuantizado en INT4 (pesos en grupos de 64) con decodificador, joiner y embeddings en INT8, ocupando 35,11 MiB comprimidos. Puede ejecutarse integramente en CPU a entre 60 y 74 veces tiempo real con 4 hilos en Apple Silicon, sin necesidad de GPU, lo que lo hace apto para portatiles, moviles, Raspberry Pi, robots domesticos y despliegues WebAssembly. Produce diacriticos rumanos correctos (`ă, â, î, ș, ț`), mayusculas y puntuacion.

Su relevancia reside en que mejora de forma consistente al checkpoint original de Telegram en las cinco suites evaluadas, incluyendo un descenso del 72 % de error relativo en ciberseguridad Romglish (de 18,86 % a 5,21 % de WER) sin degradar el rumano general: mejora incluso el WER sobre el split completo de FLEURS `ro_ro/test`. Es una alternativa ligera y ejecutable en local frente a modelos ASR de cientos de millones de parametros, pensada para prototipado e investigacion en entornos de dispositivos con recursos limitados.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Zapformer v10 c6 con cabecera TDT (Token-and-Duration Transducer), streaming causal |
| Parametros totales | 66,5 M (caracteristica del checkpoint base `ro-sq` de TinyASR) |
| Parametros activos | No procede (no es un modelo MoE) |
| Longitud de contexto | No disponible (modelo ASR en streaming por fragmentos de 100 ms; no se especifica ventana de contexto) |
| Tipos de cuantizacion | INT4 group-64 en pesos; INT8 en decodificador, joiner y embeddings |
| Idiomas soportados | Rumano (ro) e ingles (en), incluyendo code-switching rumano-ingles (Romglish) |
| Licencia | GPL-3.0 |
| Formato de pesos | `tinyasr` empaquetado comprimido (`.tzf.gz`, 35,11 MiB / 36.813.187 bytes) |
| Tamano del repositorio | 0,0 GB reportado en Hugging Face |
| Pipeline | automatic-speech-recognition |
| Libreria | tinyasr |
| Modelo base | TelegramMessenger/TinyASR (fine-tune) |

## Arquitectura y entrenamiento

El modelo parte de `TelegramMessenger/TinyASR`, concreto el checkpoint `ro-sq` (rumano-albanes) de la arquitectura Zapformer v10 c6 con cabecera TDT. La cabecera TDT combina la prediccion de tokens con la prediccion de duraciones, lo que permite una decodificacion eficiente de secuencias variables y es la base de su capacidad de streaming causal con salidas parciales y confirmadas a nivel de palabra en fracciones de segundo. El modelo procesa fragmentos de 100 ms en modo causales.

El fine-tuning emplea aproximadamente 240 horas de audio rumano curado, conversacion tecnica rumano-ingles (Romglish), habla de tipo IT/ciberseguridad y comandos de voz con ruido. La model card cita como datasets `facebook/voxpopuli` y `google/fleurs`, junto a conjuntos propios de podcasts tecnicos, ciberseguridad, comandos de robot ruidosos y audiolibros rumanos. Se ha aplicado una adaptacion tipo Wise-FT (Wise Fine-Tuning), segun las etiquetas del repository. No se especifica el uso de RLHF o DPO: al ser un modelo ASR, la supervision es por transcripciones. Las evaluaciones se realizan con VAD (`silero_vad.onnx.gz`), `language="ro"` y conjuntos estrictamente reservados sin solapamiento de hablantes, programas de podcast ni texto con respecto al entrenamiento.

## Capacidades

- Reconocimiento automatico del habla para rumano estandar, ingles y transiciones de code-switching rumano-ingles.
- Streaming causal con salida de hipotesis parciales y confirmadas por palabra en streaming API de `tinyasr`.
- Produccion de diacriticos rumanos correctos (con `ș` y `ț` con coma debajo), mayusculas y puntuacion.
- Mejora especifica en vocabulario tecnico de IT y ciberseguridad en contextos Romglish.
- Robustez frente a ruido ambiental (television, reverberacion, sala) para comandos de voz.
- Ejecucion local en CPU sin GPU, apta para dispositivos de borde.
- Integracion con VAD externo (Silero VAD) para segmentacion previa.
- No dispone de capacidades de traduccion, generacion de texto, vision ni tool calling al ser un modelo ASR especializado.

## Casos de uso

- Transcripcion de podcasts tecnicos y de negocios con mezcla de rumano e ingles: el modelo obtiene 8,36 % de WER en programas no vistos, con 73,7 veces tiempo real con 4 hilos de CPU, adecuado para procesar episodios completos en local sin dependencia de la nube.
- Subtitulado en directo de reuniones tecnicas en un equipo rumano con terminologia inglesa intercalada: el streaming causal en fragmentos de 100 ms permite emitir subtitulos parciales y confirmados sobre CPU, manteniendo la privacidad de las conversaciones.
- Reconocimiento de comandos de voz en robots domesticos (por ejemplo, Loona) en entornos ruidosos: con 10,72 % de WER en condiciones de ruido y 35,11 MiB de peso, se embarca en Raspberry Pi o microcontroladores con capacidad de CPU para activar acciones locales sin conexion.
- Asistente de anotacion de habla de ciberseguridad para analistas de SOC: reduzca el error del 18,86 % al 5,21 % de WER en audio con terminos tecnicos, útil para buscar comandos o alertas dictadas en audio.
- Aplicacion de accesibilidad para transcripcion offline en movil: el modelo cabe en 35 MiB y corre sin GPU, apto para aplicaciones de voz a texto con dictado de notas en rumano e ingles.
- Prototipado de agentes de voz para atencion al cliente en rumano: el ASR se conecta a un LLM para construir un pipeline de voz en local, con salida por streaming y puntuacion para separar turnos.
- Procesamiento por lotes de archivos de audio archivados (audiolibros, grabaciones): el modelo consigue 6,75 % de WER en audiolibros limpios, y su velocidad en CPU permite transcribir horas en minutos.

## Benchmarks y rendimiento

Datos declarados por el autor en el model-index y la model card (no verificados de forma independiente). Todas las evaluaciones con VAD `silero_vad.onnx.gz` y `language="ro"`.

| Benchmark | Clips | Stock `ro-sq` | **`ro-romgleza-v1`** | Δ frente a stock | CER | Velocidad (4 hilos CPU) |
|---|---:|---:|---:|---:|---:|---:|
| Ciberseguridad Romglish (hablantes no vistos) | 20 | 18,86 % | **5,21 %** | -13,65 pp | 1,16 % | 69,4x RT |
| Comandos de voz, limpio (RO / RG / EN) | 52 | 28,18 % | **10,72 %** | -17,46 pp | 4,43 % | 61,9x RT |
| Comandos de voz, ruidoso (sala/TV/reverb.) | 52 | 25,19 % | **10,72 %** | -14,47 pp | 3,87 % | 60,3x RT |
| Podcasts tecnicos/negocio (programa no visto) | 52 | 12,84 % | **8,36 %** | -4,48 pp | 3,70 % | 73,7x RT |
| Audiolibros rumanos limpios | 40 | 8,26 % | **6,75 %** | -1,51 pp | 2,73 % | 66,4x RT |
| FLEURS `ro_ro/test` (883 clips, 2,53 h) | 883 | 13,81 % | **11,89 %** | -1,92 pp | 4,98 % | 67,9x RT |

Datos adicionales citados en la model card:

| Metrica | Valor |
|---|---|
| WER en rumano real con 6 hablantes (multivoz) | 7,04 % → 3,52 % (stock → v1) |
| WER en subconjunto `ro_simple` de comandos | 4,23 % |
| Desglose pods: solo rumano / rumano-ingles | 7,01 % / 9,26 % |
| Diferencia entre WER estricto y WER insensible a diacriticos | 0,00 pp en las 5 suites |
| Comparacion referencial: `nvidia/parakeet-tdt-0.6b-v3` en FLEURS `ro_ro/test` | 11,54 % WER (modelo 9x mayor, no streaming) |

## Requisitos de hardware

- VRAM estimada: 0 MB (modelo CPU-only por diseno). Tamanos de artefacto: 35,11 MiB comprimido (INT4 grupales de 64 en pesos, INT8 en decodificador, joiner y embeddings).
- GPU recomendadas: no necesita GPU. El modelo se ejecuta en CPU a 60–74 veces tiempo real con 4 hilos en Apple Silicon. Para GPU equivalentes se podria ejecutar en mecanismos de CUDA, pero no se reportan datos de latencia GPU.
- Cabe en GPU de consumo y tambien en dispositivos sin GPU: portatiles, moviles, Raspberry Pi, robots domesticos y WebAssembly.
- Opciones de despliegue: API de streaming de la libreria `tinyasr`; empaquetado `.tzf.gz` compatible con `tinyasr`; deteccion de actividad de voz con `silero_vad.onnx.gz`. No se menciona exportacion a GGUF, vLLM, llama.cpp ni Ollama.
- Latencia y throughput: ensayos en CPU a 4 hilos sobre Apple Silicon arrojan entre 60,3x y 73,7x real-time factor segun suite; en operacion en streaming procesa fragmentos de 100 ms.
- Memoria en tiempo de ejecucion: no disponible en la informacion proporcionada.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Rendimiento en rumano | Licencia | Streaming causal | Ejecucion en CPU |
|---|---|---|---|---|---|---|
| `Andreiavadanei/ro-romgleza-v1` (este modelo) | 66,5 M | No disponible (ASR por fragmentos de 100 ms) | 11,89 % WER en FLEURS ro_ro/test; 5,21 % en ciber Romglish | GPL-3.0 | Si | 60–74x RT (4 hilos) |
| `TelegramMessenger/TinyASR` `ro-sq` (base) | 66,5 M | No disponible | 13,81 % WER en FLEURS; 18,86 % en ciber Romglish | No disponible en la informacion proporcionada | Si | Comparable |
| `nvidia/parakeet-tdt-0.6b-v3` | 0,6 B (600 M) | No disponible | 11,54 % WER en FLEURS `ro_ro/test` | No disponible en la informacion proporcionada | No streaming (segun la model card, referencia) | No especificado |
| Modelos ASR multilingues de gran escala (p. ej. Whisper) | No disponible | No disponible | No disponible | No disponible | No disponible | No disponible |

En la comparativa: el modelo es aproximadamente 9x menor que `nvidia/parakeet-tdt-0.6b-v3` y llega a un 11,89 % frente a 11,54 % de WER en FLEURS, a cambio de ejecucion en CPU y streaming. Frente a su base `ro-sq`, mejora en todas las suites evaluadas.

## Limitaciones y advertencias

- Modelo orientado a investigacion y experimentacion segun el propio autor; no se debe asumir que las salidas sean precisas, fiables o validadas sin verificacion independiente.
- Los resultados de benchmark son datos declarados por el autor (no verificados). Las suites personalizadas provienen de conjuntos propios; la reproductibilidad independiente queda por comprobar.
- La licencia GPL-3.0 impone copyleft: el uso de la obra y los derivados en distribuciones debe cumplir las obligaciones de la GPL, lo que requiere evaluacion legal antes de integrarlo en productos propietarios.
- Es un modelo estrictamente de ASR: no admite instrucciones, tool calling, generacion de texto ni vision. La puntuacion y los diacriticos se generan a partir del habla, no se pueden editar semantica directamente.
- Sesgos: no se detallan caracteristicas del dataset (origen de grabaciones, equilibrio de genero, acentos). La evaluacion de la ciberntesis se limita a 20 clips, y la de podcasts a 52, por lo que la varianza es alta y la generalizacion a nuevos dominios no esta garantizada.
- Cobertura de idiomas limitada a rumano e ingles; otros idiomas no se evaluan.
- Ruido: aunque se reportan buenos resultados en condiciones ruidosas (10,72 % WER con ruido), se requiere el VAD `silero_vad.onnx.gz` para segmentacion, y los datos de evaluacion propios no cubren entornos muy adversos.
- Formato propietario `.tzf.gz`: depende de la libreria `tinyasr` para cargar; no se documentan exportaciones a otros formatos como GGUF, ONNX o safetensors.
- No se verifico la integridad de la evaluacion frente a fuga de datos de los datasets publicos (VoxPopuli, FLEURS), solo la de los conjuntos propios de reserva.
