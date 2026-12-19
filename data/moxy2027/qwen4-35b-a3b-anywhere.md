# MOXY2027/Qwen4-35b-a3b-Anywhere

## Resumen

Qwen4-35b-a3b-Anywhere es un paquete de inferencia multimodal en C puro con aceleracion AVX2, publicado por TheAiCollective.art bajo el namespace MOXY2027, que permite ejecutar el modelo base Qwen/Qwen4-35B-A3B (56,823 mil millones de parametros totales, 105,84 GiB en BF16) en hardware de consumo, incluido un MacBook Pro de 2017 con 8 GiB de RAM. No es un modelo nuevo, sino un motor de inferencia y un pack de pesos cuantizados que preserva las 40 capas y los 256 expertos por capa del modelo original.

La propuesta tecnica combina cuantizacion VQ4/Q4_256 con transformada de Walsh-Hadamard (FWHT), decodificacion especulativa mediante MTP nativo y un verificador exacto de 248.320 filas, junto con una torre de vision ViT de 27 capas que se carga de forma perezosa y se libera antes de la fase de LLM. El resultado declarado es un footprint en disco de 29,60 GiB para el nucleo multimodal y una velocidad de decodificacion de 3,968 tokens por segundo en el equipo de referencia, frente a 0,416 tokens por segundo de la linea base.

Su relevancia actual radica en que demuestra que un MoE multimodal de gran tamano puede ejecutarse en CPU sin GPU dedicada, con tasas de decodificacion utilizables en entornos de borde, macOS y Linux x86-64, y con licencia Apache 2.0.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer MoE multimodal (backbone de 40 capas, 256 expertos por capa, torre de vision ViT de 27 capas con M-RoPE 3D) |
| Parametros totales | 56,823 mil millones (modelo base Qwen4-35B-A3B) |
| Parametros activos | No disponible (el modelo base es MoE, pero la model card no indica el numero de expertos activos por token) |
| Longitud de contexto | No disponible |
| Tipos de cuantizacion | VQ4_256 (u4/u5/u7), Q4_256, Q8_row (vision), Q8_0 (embeddings), INT16 DeltaNet |
| Idiomas soportados | Ingles, chino, multilingue |
| Licencia | Apache 2.0 |
| Formato de pesos | Pack propietario del motor qmxy-avx2 (29,60 GiB nucleo multimodal; 44,83 GiB con expertos Q4_256 opcionales) |

## Arquitectura y entrenamiento

El modelo base es un transformer MoE multimodal con 40 capas y 256 expertos por capa (10.240 expertos en total), mas 128 tablas Engram. La torre de vision es un ViT de 27 capas con M-RoPE 3D (dimensiones [11, 11, 10]) y cuantizacion Q8_row de 441 MiB, con una SNR declarada de 39,92 dB. El backbone usa Q4_256_FWHT (1,07 GiB) e INT16 DeltaNet, y los expertos se almacenan en VQ4_256 (7,73 GiB) o en Q4_256 exacto opcional (15,23 GiB).

El motor incorpora decodificacion especulativa con MTP nativo y un borrador BHDR-256 (K=8) verificado por un comprobador exacto de 248.320 filas (main-bhdr-k=0). La cache LRU de expertos se dimensiona automaticamente segun la RAM disponible, con QD=8 sobre NVMe. La model card no proporciona datos sobre el entrenamiento del modelo base (tokens, composicion del dataset, RLHF/DPO), por lo que esos datos no estan disponibles.

## Capacidades

- Generacion de texto y razonamiento, con modo think activable y desactivable (`/think on` y `/think off`).
- Comprension de imagenes en formato PNG, JPG, HEIC y WebP mediante la torre ViT de 27 capas.
- Respuestas sobre imagenes con preguntas en lenguaje natural (lectura de texto en imagenes, identificacion de regiones, etc.).
- Soporte multilingue limitado a ingles, chino y otros idiomas multilingues segun la model card.
- Decodificacion especulativa nativa con MTP para acelerar la generacion.
- Inferencia en CPU x86-64 con AVX2, FMA y F16C, sin GPU dedicada.
- Estadisticas en tiempo real por turno: tokens por segundo, porcentaje de aceptacion de MTP, tasa de acierto de la cache LRU y RSS.
- No se menciona soporte de tool calling, function calling ni agentes multi-paso en la informacion disponible.

## Casos de uso

- Inferencia local en portatiles sin GPU: el motor esta disenado para ejecutar el modelo completo en equipos con 8 GiB de RAM, como un MacBook Pro de 2017, lo que permite usar un MoE multimodal de 56,8B en entornos sin acelerador grafico.
- Analisis de imagenes en el borde: la torre ViT se carga de forma perezosa, codifica la imagen en 5,41 segundos y libera la memoria antes de la fase de LLM, lo que hace viable el procesamiento de imagenes en dispositivos con RAM limitada.
- Asistentes de chat interactivos con streaming: el script `chat_qwen4.py` ofrece chat multi-turno con comandos para alternar el modo think, consultar estadisticas y reiniciar el historial, adecuado para prototipos de asistente local.
- Procesamiento por lotes en CLI: el modo `--once` permite integrar el modelo en scripts y pipelines para generar respuestas de texto o descripciones de imagenes sin interfaz interactiva.
- Evaluacion y verificacion de fidelidad de cuantizacion: el verificador exacto de 248.320 filas y las metricas de SNR permiten auditar la calidad de la cuantizacion en proyectos de investigacion sobre compresion de modelos.
- Despliegue en macOS y Linux x86-64: el script `build_and_run.sh` compila con clang o gcc, descarga los pesos de forma reanudable y autoconfigura los flags de ejecucion segun la CPU y la RAM disponibles.
- Experimentacion con decodificacion especulativa: el MTP nativo con borrador BHDR-256 y el verificador exacto sirven como banco de pruebas para estudiar tecnicas de speculative decoding en CPU.

## Benchmarks y rendimiento

Datos medidos por el autor en un MacBookPro14,2 (i5-7267U de 2 nucleos y 4 hilos, 8 GiB de RAM):

| Metrica | Linea base | Motor ajustado | Mejora |
|---|---:|---:|---:|
| Velocidad pico de decodificacion | 0,416 tok/s | 3,968 tok/s | 9,54x |
| Decodificacion pico sin swap | +1.513 MiB de swap | 3,778 tok/s (Stage H) / 3,792 tok/s (JSON_EXTRACT, 0,0 MiB de swap) | Sin thrashing |
| Velocidad pico de prefill | 0,31 tok/s | 4,36 tok/s (Stage E) / 5,48 tok/s (JSON_EXTRACT) | 14,1-17,7x |
| RAM en regimen estable de vision | No disponible | 0,0 MiB (codifica en 5,41 s y libera) | Sin coste de RAM |
| Huella en disco | 105,84 GiB BF16 | 29,60 GiB nucleo multimodal (44,83 GiB con Q4_256) | 3,58x menor |
| Fidelidad | BF16 completo | Verificador exacto main-bhdr-k=0 (248.320 filas), SNR de vision de 39,92 dB | Sin perdida de capas |

No se han publicado resultados de benchmarks estandar (MMLU, HumanEval, GSM8K) en la informacion disponible.

## Requisitos de hardware

- RAM minima: 8 GiB para el modo con cache LRU de expertos sobre NVMe (probado en un i5-7267U con 8 GiB LPDDR3).
- RAM recomendada: 16-32 GiB o mas para el modo completo en RAM sin NVMe.
- GPU: no requiere GPU; el motor es de CPU pura con AVX2, FMA y F16C.
- CPU: x86-64 con AVX2; el script de compilacion usa `-O3 -march=native -mavx2 -mfma -mf16c -pthread`.
- Almacenamiento: 29,60 GiB para el nucleo multimodal; 44,83 GiB si se anaden los expertos Q4_256 exactos; se recomienda NVMe por el acceso a expertos via QD=8.
- Sistemas operativos: macOS y Linux x86-64.
- Opciones de despliegue: motor propio `qmxy_qwen4_256` (C puro) con `engine/build_and_run.sh`, `make -C engine` y el cliente `engine/chat_qwen4.py`. No se mencionan vLLM, llama.cpp, Ollama ni TGI.
- Latencia y throughput: 3,968 tok/s de decodificacion pico y 4,36-5,48 tok/s de prefill en el equipo de referencia; 252 ms por token en el pico de decodificacion.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Licencia | Despliegue en CPU | Notas |
|---|---|---|---|---|---|
| Qwen4-35b-a3b-Anywhere (este) | 56,823B totales (MoE) | No disponible | Apache 2.0 | Si, motor C/AVX2 propio | Pack cuantizado de Qwen4-35B-A3B; 3,968 tok/s en i5-7267U |
| Qwen/Qwen4-35B-A3B (base) | 56,823B totales (MoE) | No disponible | Apache 2.0 | No disponible | Modelo original en BF16 (105,84 GiB) |
| Alternativas comparables | No disponible | No disponible | No disponible | No disponible | No se dispone de datos de otros modelos en la informacion proporcionada |

## Limitaciones y advertencias

- La model card no documenta sesgos conocidos del modelo base; al tratarse de un derivado de Qwen4-35B-A3B, hereda los sesgos del modelo original, que no se detallan.
- Riesgo de alucinacion no cuantificado: no hay benchmarks de fidelidad factual en la informacion disponible.
- La longitud de contexto no esta especificada; no se puede garantizar el rendimiento en conversaciones largas.
- El soporte multilingue se limita a ingles, chino y multilingue generico; no hay evaluacion por idioma.
- La licencia Apache 2.0 permite uso comercial, pero el motor y el pack de pesos son un desarrollo de terceros (TheAiCollective.art) y no cuentan con soporte oficial de Qwen.
- El motor depende de AVX2, FMA y F16C; no funciona en CPUs sin estas extensiones ni en ARM.
- El rendimiento declarado (3,968 tok/s) se midio en un unico equipo de referencia con 8 GiB de RAM; en configuraciones distintas puede variar.
- El formato de pesos es propietario del motor qmxy-avx2 y no es compatible con ecosistemas estandar como llama.cpp o vLLM.
- El repositorio tiene 0 descargas y 0 likes en el momento de la consulta, lo que indica una validacion comunitaria limitada.

## Enlaces

- Hugging Face: https://huggingface.co/MOXY2027/Qwen4-35b-a3b-Anywhere
- Modelo base: https://huggingface.co/Qwen/Qwen4-35B-A3B
- Repositorio del autor: https://github.com/DannyB-bit
- Web del autor: https://theaicollective.art
