# AXERA-TECH/Qwen3-Omni-30B-A3B-AX8860-llama.cpp

## Resumen
AXERA-TECH/Qwen3-Omni-30B-A3B-AX8860-llama.cpp es un paquete de despliegue listo para ejecutar el modelo multimodal Qwen3-Omni-30B-A3B-Instruct de Qwen sobre el acelerador NPU AX8860/AX8860P de AXERA. Incluye pesos convertidos en formato GGUF, 34 grafos de computo NPU, un runtime llama.cpp para Linux AArch64 y un pipeline completo de generacion de voz, todo empaquetado para placas con SDK V0.13.1 y driver 2.0.0-rearch.

El modelo base es un MoE de 30.532.665.537 parametros totales con aproximadamente 3.000 millones de parametros activos (denominacion A3B), capaz de procesar texto, audio e imagen en una misma peticion y de responder con texto o con texto mas voz sintetizada a 24 kHz. El repositorio ocupa 27,2 GB y expone un contexto fijo de 4.096 posiciones con un unico slot de inferencia (una peticion a la vez).

Su relevancia actual reside en que demuestra inferencia multimodal completa, incluyendo text-to-speech, sobre hardware NPU de borde en lugar de GPU de centro de datos, con metricas publicadas de 57,77-60,38 tok/s en decodificacion de texto y un TTFT de 439,33-925,81 ms sobre una unica AX8860P de cuatro nucleos.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | MoE multimodal (Thinker + Talker + Code Predictor + Code2Wav) sobre runtime llama.cpp; 34 grafos NPU |
| Parametros totales | 30.532.665.537 |
| Parametros activos | ~3.000 millones (variante A3B) |
| Longitud de contexto | 4.096 posiciones (fijo; el script rechaza otros valores de CTX) |
| Tipos de cuantizacion | No disponible (pesos GGUF convertidos, sin detalle de niveles en la informacion) |
| Idiomas soportados | No disponible |
| Licencia | Apache-2.0 (metadatos Hub: license other, license_name apache-2.0) |
| Formato de pesos | GGUF con runtime llama.cpp y grafos NPU propietarios |
| Modelo base | Qwen/Qwen3-Omni-30B-A3B-Instruct |
| Tamano del repositorio | 27,2 GB |
| Pipeline | text-to-speech |
| Hardware objetivo | AX8860 / AX8860P (NPU de 4 nucleos, Linux AArch64) |
| Concurrencia | 1 (unica ranura de inferencia) |
| Audio de salida | PCM 24 kHz mono, 16 bits con signo little-endian |

## Arquitectura y entrenamiento
El paquete no documenta el entrenamiento del modelo base, solo su despliegue. La arquitectura de inferencia se organiza en cuatro componentes: un Thinker (modelo MoE que procesa las entradas multimodales y genera el texto), un modulo conjunto de proyeccion audio-vision que comparte el Thinker, un Talker con Code Predictor que convierte la representacion textual en tokens acusticos y un Code2Wav que sintetiza la onda de audio. En modo por defecto, Talker y Code Predictor se ejecutan en la NPU y Code2Wav en CPU; el modo `--accelerated` (preview) mueve tambien Code2Wav a la NPU y hace procesamiento por lotes del prompt del Talker, aunque la comparacion estricta de enrutado en FP32 no se ha completado.

El Thinker usa una ventana unica de 4.096 posiciones compartida por texto de entrada, medios, marcas de control de conversacion y tokens generados. Las imagenes se fusionan y se limitan a 384 posiciones. El Talker dispone de una capacidad de contexto de 2.048 filas, con un prefijo que ocupa las filas del prompt empaquetado mas 6. La generacion de voz se detiene por EOS acustico, agotamiento de contexto o limite de frames (1-600, por defecto 600). El paquete incluye 34 grafos NPU y un runtime llama.cpp especifico para AArch64; no se proporcionan datos sobre tokens de entrenamiento, composicion del dataset ni si hubo RLHF o DPO.

## Capacidades
- Generacion de texto y razonamiento conversacional con modo de pensamiento desactivable (el servicio OpenAI-compatible lo carga desactivado).
- Entrada multimodal: texto, un archivo de audio, una imagen estatica o combinaciones de los tres en la misma peticion (7 combinaciones no vacias soportadas).
- Salida de voz sintetizada a 24 kHz mono con la voz Chelsie, ademas del texto, mediante la opcion `--speech`.
- Procesamiento de audio de hasta 30 segundos en los ejemplos publicados (resumen de grabaciones).
- Descripcion y analisis de imagenes de hasta 1080p (ejemplo `frame1080.jpg`).
- Modo de dialogo conjunto audio + imagen + pregunta (`dialog`), con respuestas de hasta 10,06 segundos de audio en el ejemplo.
- Servidor OpenAI-compatible en `127.0.0.1:8080` mediante `sh run.sh -s`, con una sola ranura y salida solo de texto.
- Modo interactivo de chat (`sh run.sh -c`) y modo de prompt crudo con archivo (`-f`).
- Generacion de codigo, matematicas o tool calling: no disponible en la informacion proporcionada.

## Casos de uso
- Asistente de voz en dispositivo de borde: el paquete permite entrada de audio y salida de voz a 24 kHz sobre una unica NPU AX8860P, lo que encaja en asistentes de kiosco, robotica o automocion donde no hay GPU y la privacidad exige procesamiento local.
- Resumen de grabaciones: el ejemplo `voice` resume un audio de 30 segundos generando un WAV de 6,14 segundos; sirve para actas de reunion, notas de voz o transcripcion resumida en campo.
- Descripcion de imagenes para accesibilidad: el ejemplo `vision` procesa una imagen 1080p y genera una descripcion hablada de 6,06 segundos, util en lectores de pantalla o terminales de atencion.
- Analisis conjunto de audio y video congelado: el caso `dialog` combina una grabacion y un fotograma para responder sobre ambos, aplicable a inspeccion industrial o vigilancia donde se captura audio y una imagen fija.
- Servicio local OpenAI-compatible: `sh run.sh -s` expone un endpoint en loopback que permite integrar el modelo en aplicaciones existentes que hablan la API de OpenAI, con la restriccion de un unico slot y sin autenticacion.
- Generacion de respuestas habladas en puntos de informacion: con `--speech` y un limite de 2 a 512 tokens de texto, se pueden pregenerar avisos o respuestas breves en WAV para reproduccion posterior.
- Evaluacion de pipeline multimodal en placa: los scripts `bench_warm.sh` y `bench.sh` permiten reproducir y verificar resultados con SHA256SUMS, util para validar integraciones antes de produccion.

## Benchmarks y rendimiento

Mediciones publicadas sobre una unica AX8860P (4 nucleos NPU, Linux AArch64, SDK V0.13.1_20261218190822, driver 2.0.0-rearch), mediana de 8 peticiones en caliente por tipo de entrada:

| Metrica | Resultado |
|---|---|
| Decodificacion de texto | 57,77-60,38 tok/s |
| TTFT | 439,33-925,81 ms |
| Prefill | 428,18-469,35 ms |
| Tiempo total para 64 tokens (T64) | 1,53-1,99 s |
| Memoria CMM pico | 22,23 GiB |
| Contexto | 4.096 posiciones (fijo) |
| Concurrencia | 1 secuencia |

Ejemplos de voz publicados (duracion del audio de respuesta, no latencia):

| Caso | Entrada | Duracion WAV |
|---|---|---|
| short | Instruccion de texto | 2,38 s |
| voice | Audio de 30 s + pregunta | 6,14 s |
| vision | Imagen 1080p + pregunta | 6,06 s |
| dialog | Audio + imagen + pregunta | 10,06 s |

No se han publicado resultados de benchmarks academicos (MMLU, HumanEval, GSM8K) en la informacion disponible.

## Requisitos de hardware
- Hardware objetivo: placa con AX8860P de cuatro nucleos NPU, Linux AArch64, SDK V0.13.1_20261218190822, driver 2.0.0-rearch y librerias AX en `/opt/lib`.
- Memoria NPU: se exige al menos 32 GiB de CMM libre; el pico medido es de 22,23 GiB.
- Memoria de sistema: al menos 4 GiB de RAM Linux disponible; el repositorio ocupa 27,2 GB en disco y el directorio debe ser escribible.
- GPU consumer: no aplica; el paquete esta orientado a NPU AX8860/AX8860P y no se documenta ejecucion en GPU NVIDIA o AMD.
- Software adicional: Python 3.10 o superior, GNU coreutils, `fuser` y `ldd`; los scripts deben invocarse con `sh`.
- Despliegue: runtime llama.cpp incluido en el paquete, con scripts `run.sh`, `bench.sh`, `bench_warm.sh` y `check.sh`; servidor OpenAI-compatible en loopback.
- Latencia y throughput: 57,77-60,38 tok/s de decodificacion, TTFT 439,33-925,81 ms y prefill 428,18-469,35 ms; la generacion de voz anade latencia y memoria no cuantificadas en la informacion.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Multimodalidad | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| AXERA-TECH/Qwen3-Omni-30B-A3B-AX8860-llama.cpp | 30,5 B totales, ~3 B activos | 4.096 | Texto, audio, imagen, voz | Apache-2.0 | Paquete GGUF + NPU AX8860 |
| Qwen/Qwen3-Omni-30B-A3B-Instruct | 30,5 B totales, ~3 B activos | No disponible en la informacion | Texto, audio, imagen, voz | Apache-2.0 | Checkpoint original para Transformers |
| Alternativas de la misma categoria | No disponible | No disponible | No disponible | No disponible | No disponible |

La unica comparacion documentada es frente al checkpoint original de Qwen: el paquete de AXERA anade pesos convertidos, grafos NPU y pipeline de voz, a cambio de fijar el contexto en 4.096 posiciones y limitar la ejecucion a hardware AX8860.

## Limitaciones y advertencias
- Concurrencia limitada a una sola secuencia: no es adecuado para cargas con multiples usuarios simultaneos sin replicar hardware.
- Contexto fijo de 4.096 posiciones; `run.sh` rechaza cualquier otro valor de CTX y las imagenes consumen hasta 384 posiciones.
- Cada peticion admite como maximo una imagen y un archivo de audio.
- El servidor OpenAI-compatible no tiene autenticacion y solo debe escucharse en loopback; ademas solo devuelve texto, no audio.
- El modo `--accelerated` es de vista previa: solo se probo en los casos `short`, `voice` y `joint` y falta la comparacion estricta de enrutado en FP32.
- La reproduccion de audio no esta garantizada en tiempo real y la CLI no reproduce el WAV automaticamente.
- El modelo puede contener errores factuales; la propia documentacion advierte de alucinaciones.
- Los casos de solo media sin pregunta pueden alcanzar el limite de generacion y producir respuestas incompletas.
- La licencia aparece como Apache-2.0 en los metadatos del Hub y como `other` con `license_name: apache-2.0` en la model card; conviene revisar `NOTICES.md` antes de uso comercial.
- Sesgos conocidos e idiomas soportados: no disponible en la informacion.
- Requiere hardware y BSP especificos de AXERA; no se documenta portabilidad a GPU u otras NPU.

## Enlaces
- Repositorio Hugging Face: https://huggingface.co/AXERA-TECH/Qwen3-Omni-30B-A3B-AX8860-llama.cpp
- Modelo base: https://huggingface.co/Qwen/Qwen3-Omni-30B-A3B-Instruct
- Pagina de prueba offline de voz: examples/speech/index.html (dentro del repositorio)
- Benchmarks de texto e informe offline: benchmarks/index.html (dentro del repositorio)
- CSV resumen: benchmarks/summary.csv (dentro del repositorio)
- CSV por peticion: benchmarks/requests.csv (dentro del repositorio)
- Informacion de compilacion: BUILD_INFO (dentro del repositorio)
- Licencias y avisos: NOTICES.md (dentro del repositorio)
- Casos de voz: speech/cases.json (dentro del repositorio)
