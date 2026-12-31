# dtthanh/tinyasr-iris

## Resumen

TinyASR Iris es un repositorio de conveniencia que redistribuye, byte a byte, el paquete de runtime INT4 vietnamita del modelo de reconocimiento automatico del habla TinyASR (arquitectura Zapformer) y lo documenta junto a un backend de inferencia independiente escrito en Rust sobre Vulkan, desarrollado por Dao Trung Thanh (Uncle Dao). No es un checkpoint nuevo: el autor no ha entrenado, ajustado, fusionado ni recuantizado el modelo, y la optimizacion se limita a la ejecucion del encoder y a la representacion de pesos ya existentes en memoria de GPU.

El objetivo es concreto: ejecutar el encoder Zapformer vietnamita en GPU integrada Intel Iris Xe de un portatil Windows 11 estandar, sin GPU dedicada ni inferencia en la nube. Sobre el split completo FLEURS `vi_vn/test` (857 grabaciones, 10.813,68 s de audio) en un Core i5-1135G7, el backend Iris reduce el tiempo total de reconocimiento un 31,8 % (920,05 s frente a 627,38 s) y el tiempo de encoder un 41,3 %, con un aumento de WER de 0,0346 puntos porcentuales y de CER de 0,0279 puntos respecto a la ruta CPU de dos hilos.

La relevancia es acotada: sirve como evidencia reproducible de una ruta GPU Vulkan para ASR en hardware Intel integrado, no como un modelo mejor. El formato de pesos propietario `vi.tzf.gz`, la dependencia de un runtime concreto y la ausencia de reproduccion independiente del benchmark completo son limitaciones importantes para cualquier adopcion en produccion.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Zapformer (encoder de reconocimiento automatico del habla); detalles de capas no disponibles |
| Parametros totales | no disponible |
| Parametros activos | no aplica (no se indica que sea MoE) |
| Longitud de contexto | no disponible (modelo de audio; ventana de contexto no especificada) |
| Tipos de cuantizacion | INT4 (paquete de runtime `vi.tzf.gz`); otras no disponibles |
| Idiomas soportados | vietnamita (`vi`) |
| Licencia | Apache-2.0 |
| Formato de pesos | `vi.tzf` / `vi.tzf.gz` (formato propietario de TinyASR; no es un checkpoint de Transformers) |

## Arquitectura y entrenamiento

La arquitectura declarada es Zapformer, un encoder de reconocimiento automatico del habla del proyecto TinyASR de TelegramMessenger, con el mantenimiento upstream a cargo de dkaraush. El repositorio no publica configuracion de capas, dimensiones ocultas, numero de parametros, ni el numero de tokens o composicion del dataset de entrenamiento; toda esa informacion remite a la model card upstream de TinyASR. Los pesos se distribuyen en cuantizacion INT4 dentro del paquete de runtime `vi.tzf`, que el autor decodifica y traslada a memoria de GPU.

No se ha realizado ningun entrenamiento adicional, ajuste fino, fusion ni recuantizacion: el archivo `vi.tzf.gz` (36.794.068 bytes, SHA-256 `57435cb0ccc03aabd571b15fe550dcb5474f7abc75d4e7f541aaa7d5cf6d25fe`) es identico byte a byte al que publica el upstream en la revision `0b8ad96c026b90e3d47e20fa2b3d7b0c87a68239`. La contribucion tecnica es el backend Rust/Vulkan, que cambia el modo en que el encoder accede y procesa los pesos en GPU integrada Intel Iris Xe bajo Vulkan 1.3, manteniendo el mismo decodificador por lotes y la misma deteccion de actividad de voz (Silero VAD, asset separado no redistribuido, licencia MIT).

## Capacidades

- Reconocimiento automatico del habla en vietnamita, en modo offline, sobre audio de entrada, con deteccion de actividad de voz delegada en Silero VAD.
- Ejecucion batch completa de un corpus de evaluacion: 857/857 grabaciones procesadas con exito en el split FLEURS `vi_vn/test`.
- Inferencia en GPU integrada Intel Iris Xe mediante Vulkan 1.3 en Windows 11, con dos hilos de CPU como configuracion de referencia.
- Ruta alternativa en CPU de dos hilos, que el autor usa como linea base de comparacion.
- No se documenta tool calling, uso como agente, razonamiento multi-paso, vision, audio generativo ni capacidades multilingues distintas del vietnamita.
- No es un checkpoint de Transformers y no expone endpoint de inferencia alojado; la ejecucion debe hacerse en local con el runtime fijado del upstream y el backend Iris.

## Casos de uso

- Transcripcion offline en portatiles Windows sin GPU dedicada: el modelo procesa audio en lotes a 17,24× tiempo real en un i5-1135G7 con Iris Xe, lo que permite transcribir horas de grabacion en minutos sin salida a la nube.
- Evaluacion reproducible de backends de inferencia: el repositorio incluye informe de benchmark y guia de reproduccion, util para quien quiera verificar el paso de CPU a Vulkan en un encoder de ASR real.
- Integracion en aplicaciones de dictado o notas de voz en vietnamita: el paquete INT4 de 36,8 MB comprimido reduce el peso de distribucion y permite embarcar el modelo en aplicaciones de escritorio con un runtime nativo.
- Procesamiento de corpus de investigacion lingueistica en vietnamita: con 6,9252 % de WER y 4,6966 % de CER en FLEURS `vi_vn/test` y 17,24× de throughput, es utilizable para transcribir y normalizar colecciones medianas de audio en un solo equipo.
- Pruebas de latencia y consumo en hardware integrado: el benchmark mide huella de memoria pico (244,3 MiB en Iris frente a 128,3 MiB en CPU) y latencia mediana hasta el primer transcript finalizado (1.490,1 ms frente a 1.324,1 ms), datos utiles para planificar requisitos de memoria en apps de escritorio.
- Base para desarrollo de extensiones del backend Rust/Vulkan: el codigo fuente y los 7 tests unitarios y 12 pruebas de paridad de salida sirven como punto de partida para portar la ejecucion a otras arquitecturas o para extender el soporte a otros idiomas.

## Benchmarks y rendimiento

Evaluacion del autor sobre Google FLEURS `vi_vn/test`, split completo de 857 grabaciones (10.813,68 s de audio, unas 3 horas), en Intel Core i5-1135G7 / Iris Xe, Windows 11, Vulkan 1.3, con pesos identicos, mismo VAD y decodificador por lotes y dos hilos de CPU:

| Metrica | TinyASR CPU (2 hilos) | TinyASR Iris |
|---|---:|---:|
| Grabaciones procesadas | 857/857 | 857/857 |
| Tiempo total de reconocimiento | 920,05 s | 627,38 s |
| Throughput en tiempo real | 11,75× | 17,24× |
| WER | 6,8906 % | 6,9252 % |
| CER | 4,6687 % | 4,6966 % |
| Memoria pico del proceso | 128,3 MiB | 244,3 MiB |
| Latencia mediana hasta primer transcript | 1.324,1 ms | 1.490,1 ms |

El backend Iris reduce el tiempo de reconocimiento en lote un 31,8 % (1,47× de throughput) y el tiempo de encoder un 41,3 %, a cambio de 0,0346 puntos de WER, 0,0279 puntos de CER, 116,0 MiB mas de memoria pico y 166,0 ms mas de latencia hasta el primer resultado. Son mediciones en un solo sistema, no una garantia general de aceleracion. No hay comparativa frente a otros modelos ASR en la informacion disponible.

## Requisitos de hardware

- GPU: Intel Iris Xe integrada con drivers compatibles; Vulkan 1.3 obligatorio. El autor no ha evaluado otras arquitecturas de GPU.
- Sistema operativo: Windows 11, segun la configuracion validada; el codigo es Rust/Vulkan y el repositorio no documenta soporte en Linux ni macOS.
- CPU: la linea base medida es un Intel Core i5-1135G7 con dos hilos asignados.
- Memoria: pico de proceso de 244,3 MiB en la ruta Iris y 128,3 MiB en la ruta CPU, mas el espacio del runtime y del asset Silero VAD obtenido por separado.
- Almacenamiento: `vi.tzf.gz` ocupa 36.794.068 bytes y `vi.tzf` descomprimido 41.179.177 bytes.
- Opciones de despliegue: runtime TinyASR fijado en la revision `0b8ad96c026b90e3d47e20fa2b3d7b0c87a68239` mas backend Vulkan del proyecto `thanh-abaii/tinyasr-iris`. No se documenta soporte de vLLM, llama.cpp, Ollama, TGI ni OpenVINO.
- Latencia y throughput: 17,24× tiempo real en lote sobre el equipo de referencia y 1.490,1 ms hasta el primer transcript finalizado; no se han medido latencias en vivo con microfono.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto / ambito | Rendimiento | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| TinyASR Iris (esta ficha) | no disponible | ASR vietnamita, offline, INT4 | WER 6,9252 % en FLEURS `vi_vn/test` (17,24× tiempo real, i5-1135G7 / Iris Xe) | Apache-2.0 | Hugging Face, formato `vi.tzf.gz`, backend Rust/Vulkan independiente |
| TinyASR upstream (mismos pesos) | no disponible | ASR vietnamita y otros idiomas segun upstream | WER 6,8906 % en FLEURS `vi_vn/test` en CPU de 2 hilos (11,75× tiempo real) | Apache-2.0 | Hugging Face `TelegramMessenger/TinyASR`, runtime original |
| Alternativas ASR vietnamitas (Whisper, MMS, wav2vec2) | no disponible en la informacion | no disponible | no disponible en la informacion | no disponible en la informacion | no disponible en la informacion |

No hay datos en la informacion disponible para comparar rigurosamente con otros modelos de la misma categoria mas alla de la propia linea base CPU del upstream, de la que este repositorio redistribuye exactamente los mismos pesos.

## Limitaciones y advertencias

- No es un modelo nuevo: los pesos son una redistribucion identica de TinyASR; no debe citarse como ajuste fino ni como nueva cuantizacion.
- Formato propietario: `vi.tzf` solo se usa con el runtime TinyASR, no con Transformers; cualquier ampliacion requiere adaptacion de codigo.
- Dependencia externa no incluida: Silero VAD debe descargarse por separado del repositorio upstream fijado (SHA-256 del archivo descomprimido `f6f4407b41e05e277e7f5cfd9b9ae957b1dfe763c6076a934734c0b448e09b31`).
- Reproduccion independiente pendiente: el benchmark de 857 clips solo lo ha ejecutado el autor; existe evidencia de build limpio, 7 tests unitarios y 12 pruebas de paridad de salida, pero no una replicacion completa por terceros.
- Cobertura limitada: solo vietnamita; no se evaluaron ingles, Android, microfono en vivo, otras arquitecturas ni consumo energetico de bateria.
- Rendimiento de plataforma: las cifras corresponden a un unico sistema (i5-1135G7, Windows 11, Vulkan 1.3) y no constituyen una garantia de aceleracion universal; el autor no comparo con OpenVINO ni con otros frameworks de Intel.
- Mayor huella de memoria y latencia inicial en la ruta Iris que en la ruta CPU de dos hilos, segun la propia tabla de medicion.
- Riesgo de alucinacion y sesgos: el repositorio no publica analisis de errores por dominio, acento o ruido mas alla del WER y CER agregados de FLEURS.
- Licencias: pesos y runtime upstream Apache-2.0; Silero VAD MIT; datos FLEURS CC BY 4.0 (Conneau et al., 2022). El proyecto es independiente y no tiene afiliacion con Telegram, Intel ni los autores originales de TinyASR.
- No hay endpoint alojado ni ejecucion demostrada en navegador: el despliegue debe hacerse en local sobre hardware compatible.

## Enlaces

- Repositorio en Hugging Face: https://huggingface.co/dtthanh/tinyasr-iris
- Modelo upstream TinyASR: https://huggingface.co/TelegramMessenger/TinyASR
- Revision fijada del upstream: https://huggingface.co/TelegramMessenger/TinyASR/tree/0b8ad96c026b90e3d47e20fa2b3d7b0c87a68239/models
- Motor TinyASR upstream (GitHub): https://github.com/dkaraush/tinyasr
- Aclaracion de licencia del upstream: https://github.com/dkaraush/tinyasr/issues/80
- Backend Rust/Vulkan TinyASR Iris: https://github.com/thanh-abaii/tinyasr-iris
- Guia de reproduccion del benchmark: https://github.com/thanh-abaii/tinyasr-iris/blob/main/REPRODUCE.md
- Informe de benchmark: `benchmark-public-en-20261231.md` (incluido en el repositorio)
- Metricas agregadas: `benchmark-public-aggregate-20261231.json` (incluido en el repositorio)
- Silero VAD: https://github.com/snakers4/silero-vad
- Dataset Google FLEURS: https://huggingface.co/datasets/google/fleurs
- Paper FLEURS (Conneau et al., 2022): https://arxiv.org/abs/2205.12446
