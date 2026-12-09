# emagodev/faro-nwp-es

## Resumen

Faro NWP ES es un modelo neuronal de prediccion de la siguiente palabra disenado especificamente para teclados de smartphones en espanol. Lo desarrolla emagodev y se distribuye como un unico fichero binario de 11,36 MiB que un motor C++17 lee sin necesidad de runtime de machine learning (ni PyTorch, ni ONNX, ni tokenizador externo): vocabulario y pesos viven dentro del propio `.bin`. Dado un contexto de hasta 20 palabras, devuelve una probabilidad para cada una de sus 50.003 entradas de vocabulario, de modo que el teclado puede mostrar las tres palabras mas probables en su franja de sugerencias.

Arquitectonicamente es una LSTM residual de dos capas con RMSNorm, con `V = 50.003` (50.000 palabras mas `UNK`, `BOS` y `EOS`), dimension de embedding `D = 160` y dimension oculta `H = 1.024`, lo que suma 11.016.467 parametros en pesos `int8` con escalas `fp32` por fila. El estado recurrente ocupa solo 9,2 KiB para un contexto de 20 palabras y la salida esta atada a la matriz de embedding, sin matriz de salida separada.

Su relevancia practica esta en el despliegue: es un modelo pensado para inferencia en dispositivo, con latencias medidas por debajo de 3 ms en un movil Android de gama media y de 2 ms en un Apple M5, y un consumo de memoria residente de 12,6 MiB. No es un modelo conversacional ni genera frases completas: su tarea es acotada y la ejecuta con un coste computacional minimo.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | LSTM residual de 2 capas con RMSNorm (formato `SWKBNWP2`) |
| Parametros totales | 11.016.467 |
| Parametros activos | no aplica (no es MoE) |
| Longitud de contexto | hasta 20 palabras |
| Tipos de cuantizacion | `int8` con escalas `fp32` por fila (unico formato publicado) |
| Idiomas soportados | espanol (variante de Espana) |
| Licencia | ODC-BY 1.0 |
| Formato de pesos | binario propietario `SWKBNWP2` (`es.nwp.bin`), sin safetensors ni GGUF |

## Arquitectura y entrenamiento

El modelo es una LSTM residual de dos capas con normalizacion RMSNorm, con vocabulario de 50.003 entradas, embedding de 160 dimensiones y capa oculta de 1.024. La matriz de salida esta atada a la de embedding, lo que reduce el numero de parametros y el tamano del fichero. Los pesos se almacenan en `int8` con escalas `fp32` por fila, y el estado recurrente necesario para un contexto de 20 palabras ocupa 9,2 KiB. El formato `SWKBNWP2` esta documentado en el repositorio de entrenamiento (`docs/ARCHITECTURE.md`) y se lee mediante un motor C++17 de referencia (`nwp_model.cpp` / `bench/nwp_v2.hpp`).

El entrenamiento se hizo desde cero (no deriva de los pesos de `youcoded/next-word-spanish`) en dos etapas: primero 350 millones de tokens limpios (120M de FineWeb-2, 225M de OpenSubtitles2024 y 10M de Tatoeba) durante dos epocas completas; despues un cooldown conversacional de 60 millones de tokens (54M de OpenSubtitles2024 y 10M de Tatoeba) durante una epoca con `lr=3e-4`. El corpus se limpia de forma agresiva: HTML, anotaciones SDH, duplicados, digitos, fragmentos aislados y palabras inexistentes; el vocabulario se limita a 50.000 palabras reales del espanol y la evaluacion excluye los textos de test y los 8-gramas.

## Capacidades

- Prediccion de la siguiente palabra con distribucion de probabilidad completa sobre 50.003 entradas de vocabulario.
- Sugerencia de las tres palabras mas probables para la franja de un teclado.
- Completado de prefijo con 1 a 4 letras iniciales (63,09% de acierto en Tatoeba).
- Manejo de contexto conversacional de hasta 20 palabras, con estado recurrente incremental por pulsacion.
- Modelo de lenguaje pequeno: puede usarse para puntuar secuencias o detectar transiciones improbables.
- No soporta tool calling ni function calling.
- No soporta agentes ni razonamiento multi-paso.
- No dispone de modo thinking, vision ni audio.
- Capacidad multilingue limitada al espanol.

## Casos de uso

- Teclados moviles en dispositivo: el modelo cabe en 12,6 MiB de memoria residente y responde en ~1,45 ms por pulsacion en un Redmi 23090RA98G, por lo que puede ejecutarse en cada tecla sin afectar a la fluidez de escritura.
- Prediccion de siguiente palabra en aplicaciones de mensajeria: con contexto de hasta 20 palabras mantiene coherencia en conversaciones multi-turno y su cooldown sobre subtitulos lo orienta a registro coloquial.
- Completado de prefijo en campos de busqueda o formularios: con 1 a 4 letras iniciales alcanza un 63,09% de acierto en Tatoeba, util para autocompletar consultas en apps sin conexion.
- Correccion ortografica asistida: la distribucion de probabilidad permite puntuar candidatos y descartar secuencias improbables antes de ofrecer una correccion.
- Sistemas empotrados y dispositivos sin acelerador: al no requerir PyTorch ni ONNX, se integra en un motor C++17 en plataformas `arm64-v8a` con recursos muy limitados.
- Procesamiento por lotes de bajo coste: para puntuar grandes volumenes de texto espanol en CPU, el modelo ofrece un throughput alto con un footprint minimo comparado con transformers de mayor tamano.
- Filtrado previo en pipelines de generacion: puede usarse como modelo de rescoring rapido para descartar continuaciones improbables antes de invocar un modelo mayor.

## Benchmarks y rendimiento

Resultados publicados por el autor sobre frases no vistas durante el entrenamiento:

| Benchmark | Resultado |
|---|---:|
| Tatoeba held-out (11.301 posiciones), Top-1 | 23,87% |
| Tatoeba held-out, Top-3 | 39,13% |
| Chat (120 frases), Top-1 / Top-3 | 24,38% / 43,07% |
| Chat-v2 (500 frases), Top-1 / Top-3 | 20,30% / 34,65% |
| Completado de prefijo (1-4 letras, Tatoeba) | 63,09% |
| Acentos, frase completa | 42/45 |
| Fuera de vocabulario (Tatoeba) | 2,12% |

El autor advierte que el 43,07% de chat procede de un conjunto de solo 120 frases; el conjunto de 500 frases (34,65% Top-3) es mas representativo.

Ejemplo real con el contexto `me apetece un`:

| Palabra | Probabilidad |
|---|---:|
| poco | 23,5% |
| trago | 9,3% |
| cafe | 8,6% |

Rendimiento y latencia medidos:

| Metrica | Valor |
|---|---:|
| Tamano del fichero | 11,36 MiB (11.906.620 bytes) |
| Memoria residente | 12,6 MiB |
| Apple M5, kernel `sdot`, `ctx20+logProbs` p99 | 1,86 ms |
| Redmi 23090RA98G, prediccion completa p50 / p99 | 2,53 / 2,81 ms |
| Redmi, por pulsacion (contexto incremental) | ~1,45 ms |

## Requisitos de hardware

- VRAM: no aplica; el modelo corre en CPU. Memoria residente de 12,6 MiB.
- GPU recomendadas: ninguna; no esta pensado para aceleracion por GPU.
- Cabe en cualquier dispositivo consumer: moviles Android `arm64-v8a`, Apple Silicon (medido en M5) y CPUs de escritorio.
- Despliegue: motor C++17 de referencia del repositorio de entrenamiento (`nwp_model.cpp` / `bench/nwp_v2.hpp`). No hay soporte de vLLM, llama.cpp, Ollama ni TGI, ya que el formato `SWKBNWP2` es propio.
- Latencia: ~1,45 ms por pulsacion en Redmi 23090RA98G; 1,86 ms p99 en Apple M5 con contexto de 20 palabras y log-probabilidades.
- Throughput: no disponible de forma agregada; el dato por inferencia permite estimar cientos de predicciones por segundo en movil y mas en escritorio.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Enfoque | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| Faro NWP ES | 11,0M | 20 palabras | LSTM `int8`, on-device | ODC-BY 1.0 | Hugging Face (binario) |
| youcoded/next-word-spanish | no disponible | no disponible | Prediccion de siguiente palabra en espanol | no disponible | Hugging Face |
| Modelos de teclado comerciales (Gboard, SwiftKey) | no disponible | no disponible | Propietarios, integrados en app | propietaria | solo como producto |

No se dispone de datos publicos de benchmarks de los modelos comparables en la informacion proporcionada, por lo que no es posible establecer una comparacion cuantitativa de rendimiento.

## Limitaciones y advertencias

- Esta enfocado al espanol de Espana; no es un modelo de chat y no genera frases completas, solo predice la siguiente palabra.
- El vocabulario de 50.000 palabras puede no cubrir algunos coloquialismos.
- Los pesos `int8` introducen una degradacion pequena frente a `fp32` (0,03-0,14 puntos de Top-3).
- El corpus incluye subtitulos de peliculas y texto web, por lo que puede reflejar sus sesgos.
- Las latencias y el consumo de memoria se midieron en los dispositivos indicados; otros dispositivos pueden diferir.
- La licencia ODC-BY cubre la base de datos, pero los derechos del texto original de los subtitulos siguen siendo de sus autores; conviene revisar la licencia para cada caso de uso comercial.
- El formato `SWKBNWP2` es propietario: no hay conversion a safetensors ni GGUF, lo que limita la integracion con ecosistemas estandar.
- Riesgo de alucinacion: no aplica en el sentido habitual, pero el modelo puede proponer palabras gramaticalmente validas y semanticamente incoherentes en contextos atipicos.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/emagodev/faro-nwp-es
- Dataset FineWeb-2: https://huggingface.co/datasets/HuggingFaceFW/fineweb-2
- Dataset OpenSubtitles2024: https://huggingface.co/datasets/Helsinki-NLP/OpenSubtitles2024
- Dataset Tatoeba: https://tatoeba.org/
- Paper OpenSubtitles2024 (LREC 2026): https://aclanthology.org/ (referencia bibliografica en la model card; URL directa no disponible)
- Paper OpenSubtitles2016 (LREC 2016): https://aclanthology.org/L16-1052/
- Repositorio de entrenamiento y motor C++17: no disponible como URL publica en la informacion proporcionada
