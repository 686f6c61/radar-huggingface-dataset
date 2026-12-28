# Andreiavadanei/ro-romgleza-v1

## Resumen

`ro-romgleza-v1` es un modelo de reconocimiento automático del habla (ASR) en streaming causal, desarrollado por el usuario Andreiavadanei y publicado en Hugging Face, obtenido mediante ajuste fino del checkpoint base `TelegramMessenger/TinyASR` (variante `ro-sq`, arquitectura Zapformer v10 c6 con TDT, 66,5M de parámetros). Está especializado en rumano, inglés y habla con cambio de código rumano-inglés (*Romglish*), con atención particular a discursos técnicos de TI, ciberseguridad, pódcasts tecnológicos y comandos de voz ruidosos.

Su relevancia actual radica en la combinación de tamaño extremadamente reducido y capacidades: el artefacto cuantizado `ro-romgleza-v1.tzf.gz` ocupa 35,11 MiB con pesos INT4 de grupo 64 y decoder/joiner/embeddings en INT8, y funciona completamente en CPU a entre 60 y 74 veces tiempo real con 4 hilos, sin GPU. Conserva diacríticos rumanos (`ă, â, î, ș, ț`), mayúsculas y puntuación, y el autor declara mejoras frente al checkpoint original en las cinco pruebas evaluadas, incluidas regresiones de rumano general como FLEURS `ro_ro/test`.

El modelo se presenta explícitamente como destinado a investigación y uso experimental, con licencia GPL-3.0.

## Especificaciones técnicas

| Parámetro | Valor |
|---|---|
| Arquitectura | Zapformer v10 c6 con TDT (token-and-duration transducer), ASR causal en streaming; ajuste fino Wise-FT |
| Parámetros totales | 66,5M (heredados de `TelegramMessenger/TinyASR`, variante `ro-sq`) |
| Parámetros activos | no disponible (no es un modelo MoE) |
| Longitud de contexto | no disponible (modelo de audio en streaming con salidas parciales subsegundo) |
| Tipos de cuantización | INT4 con grupo 64 en pesos; decoder, joiner y embeddings en INT8; artefacto comprimido en `.tzf.gz` |
| Idiomas soportados | rumano (`ro`), inglés (`en`), y cambio de código rumano-inglés (*Romglish*) |
| Licencia | GPL-3.0 |
| Formato de pesos | artefacto propietario de la librería `tinyasr` (`.tzf.gz`), no disponible en safetensors ni GGUF |
| Tamaño del artefacto | 35,11 MiB (36.813.187 bytes) cuantizado INT4/INT8 |
| Tarea (pipeline) | automatic-speech-recognition |
| Modelo base | TelegramMessenger/TinyASR (`ro-sq`) |

## Arquitectura y entrenamiento

El modelo parte de `TelegramMessenger/TinyASR`, un ASR causal en streaming de arquitectura Zapformer (variante v10 c6) con decodificación TDT y aproximadamente 66,5M de parámetros. Sobre ese punto de partida se ha aplicado un ajuste fino de tipo Wise-FT (weight-space ensemble fine-tuning) orientado a preservar las capacidades generales en rumano mientras se especializa en dominios concretos, lo que en la model card se traduce en ganancias simultáneas en dominios especializados y en las comprobaciones de regresión de rumano general.

El entrenamiento se realizó con aproximadamente 240 horas curadas de audio que combinan rumano estándar, cambio de código rumano-inglés, discursos de TI y ciberseguridad, y comandos de voz en entornos ruidosos. Se citan como conjuntos de datos asociados `facebook/voxpopuli` y `google/fleurs`. La model card no detalla el número exacto de tokens, la composición porcentual del corpus ni si hubo fases de RLHF o DPO (probablemente no aplicables a una tarea de transcripción supervisada). Para evaluación se usa `language="ro"` y un VAD `silero_vad.onnx.gz` oficial, con conjuntos de test estrictamente apartados (sin solapamiento de hablantes, programas de pódcast ni texto con el entrenamiento).

## Capacidades

- Reconocimiento automático del habla en streaming causal, con salidas parciales y palabras confirmadas en menos de un segundo.
- Transcripción de rumano con diacríticos correctos (`ă, â, î, ș, ț`), mayúsculas y puntuación; según el autor, la brecha entre WER estricto y WER insensible a diacríticos es de 0,00 puntos porcentuales en las cinco suites evaluadas.
- Reconocimiento de cambio de código rumano-inglés (*Romglish*), incluida terminología técnica y de ciberseguridad.
- Reconocimiento de comandos de voz en rumano, Romglish e inglés, evaluado también en condiciones ruidosas (reverberación, televisión, sala).
- Ejecución totalmente offline en CPU, sin GPU, con velocidad declarada de 60 a 74 veces tiempo real con 4 hilos.
- Despliegue en dispositivos de borde: portátiles, teléfonos, Raspberry Pi, robots domésticos y WebAssembly.
- Integración con detección de actividad de voz (`silero_vad`) para segmentación previa.
- No dispone de tool calling, function calling, capacidades de agente, visión, audio saliente ni modo de razonamiento; es un modelo puramente de transcripción.

## Casos de uso

- Transcripción de pódcasts técnicos y de negocios en rumano y Romglish: el ajuste sobre pódcasts de TI permite transcribir programas completos con WER declarado de 8,36% en un programa no visto, aprovechando el modo streaming para generar subtítulos casi en tiempo real.
- Actas de reuniones de ingeniería con terminología en inglés: el modelo reconoce el cambio de código rumano-inglés en intervenciones de equipos técnicos, lo que evita perder términos como nombres de herramientas o vulnerabilidades que un modelo monolingüe rumano transcribiría mal.
- Subtitulado y transcripción de contenido de ciberseguridad: con WER declarado de 5,21% en hablantes no vistos del dominio, resulta adecuado para generar transcripciones de formaciones, webinars y análisis de incidentes donde aparecen siglas y términos en inglés.
- Comandos de voz en robots domésticos y dispositivos empotrados: el modelo cabe en 35,11 MiB, corre en CPU a más de 60 veces tiempo real y obtiene 10,72% de WER en comandos ruidosos en rumano, Romglish e inglés, lo que permite control por voz local sin conexión.
- Transcripción offline en dispositivos sin GPU: al ejecutarse en Raspberry Pi, portátiles o WebAssembly, sirve para aplicaciones de accesibilidad, notas de voz o grabadoras que deben funcionar sin red ni acelerador.
- Pipeline de análisis de llamadas o atención al cliente en rumano: la combinación de diacríticos correctos, puntuación y velocidad de CPU permite transcribir grandes volúmenes de audio en servidores sin GPU con un coste de cómputo muy bajo.
- Investigación en ASR de bajo recurso y cambio de código: el modelo y sus evaluaciones sobre FLEURS, pódcasts y dominios personalizados sirven como referencia reproducible para experimentos de ajuste fino con Wise-FT sobre modelos compactos.

## Benchmarks y rendimiento

Los resultados siguientes están declarados por el autor del modelo en la model-index de la model card y no están verificados de forma independiente. Todos usan `language="ro"` y VAD `silero_vad`.

| Benchmark | Clips | Stock `ro-sq` | `ro-romgleza-v1` | Δ vs. stock | CER | Velocidad (4 hilos CPU) |
|---|---:|---:|---:|---:|---:|---:|
| Ciberseguridad Romglish (hablantes no vistos) | 20 | 18,86% | 5,21% | -13,65 pp | 1,16% | 69,4× RT |
| Comandos de voz — limpios (RO/RG/EN) | 52 | 28,18% | 10,72% | -17,46 pp | 4,43% | 61,9× RT |
| Comandos de voz — ruidosos (sala/TV/reverberación) | 52 | 25,19% | 10,72% | -14,47 pp | 3,87% | 60,3× RT |
| Pódcasts técnicos y de negocios (programa no visto) | 52 | 12,84% | 8,36% | -4,48 pp | 3,70% | 73,7× RT |
| Audiolibros rumanos limpios (regresión) | 40 | 8,26% | 6,75% | -1,51 pp | 2,73% | 66,4× RT |
| FLEURS `ro_ro/test` (883 clips, 2,53 h) | 883 | 13,81% | 11,89% | -1,92 pp | 4,98% | 67,9× RT |
| Rumano humano real (6 hablantes, 79 s) | 6 | 7,04% | 3,52% | -3,52 pp | no disponible | 70,0× RT |

La model card menciona además que, en FLEURS `ro_ro/test`, el modelo casi iguala a `nvidia/parakeet-tdt-0.6b-v3` (11,54% de WER), un modelo no streaming unas nueve veces mayor, con solo 35 MiB en INT4 y CPU. La tabla comparativa de referencia se truncó en la información disponible, por lo que no se recogen más filas.

## Requisitos de hardware

- VRAM estimada: 0 bytes en GPU; el modelo está diseñado para ejecución en CPU. El artefacto cuantizado ocupa 35,11 MiB en disco (36.813.187 bytes).
- GPU recomendadas: no requiere GPU; con GPU el modelo podría ejecutarse, pero la model card no proporciona datos de rendimiento en GPU. Cualquier GPU moderna (RTX 4090, A100, H100) sería sobredimensionada para un modelo de 66,5M de parámetros.
- Cabe en GPU de consumo: sí, trivialmente, y también en dispositivos sin GPU como teléfonos, Raspberry Pi, portátiles y entornos WebAssembly.
- Opciones de despliegue: librería `tinyasr` con su API de streaming; el formato `.tzf.gz` no es compatible con vLLM, llama.cpp, Ollama ni TGI. Se indica el uso de `silero_vad.onnx.gz` para VAD.
- Latencia y throughput: 60 a 74 veces tiempo real con 4 hilos de CPU en Apple Silicon, con salidas parciales y confirmadas en menos de un segundo. No se especifican valores de latencia absolutos ni rendimiento en x86.

## Comparativa con modelos similares

| Modelo | Parámetros | Contexto / modo | Licencia | Disponibilidad | Rendimiento citado |
|---|---:|---|---|---|---|
| `Andreiavadanei/ro-romgleza-v1` | 66,5M | streaming causal, art. 35,11 MiB INT4 | GPL-3.0 | Hugging Face (librería `tinyasr`) | FLEURS `ro_ro`: 11,89% WER; Romglish ciber: 5,21% WER |
| `TelegramMessenger/TinyASR` (`ro-sq`) | 66,5M | streaming causal | no disponible | Hugging Face | FLEURS `ro_ro`: 13,81% WER; Romglish ciber: 18,86% WER |
| `nvidia/parakeet-tdt-0.6b-v3` | ~600M | no streaming | no disponible | Hugging Face | FLEURS `ro_ro`: 11,54% WER (dato citado por el autor) |

Como puede verse, el modelo mejora al checkpoint base en todas las pruebas y se aproxima en rumano general a un modelo no streaming casi nueve veces mayor, con una huella de 35 MiB. No hay más alternativas comparables detalladas en la información proporcionada.

## Limitaciones y advertencias

- El propio autor declara que el modelo es para investigación y uso experimental; no se garantiza exactitud, fiabilidad ni validación de sus salidas, y se exige verificación independiente antes de cualquier uso práctico.
- Todos los benchmarks están declarados por el autor y figuran como no verificados; además, varios conjuntos de evaluación son personalizados, pequeños y de dominios muy específicos (20 clips en ciberseguridad, 6 clips en rumano real), lo que reduce la significación estadística.
- Cobertura idiomática limitada a rumano e inglés con cambio de código; no se documentan otros idiomas.
- Riesgo de alucinación típico de modelos ASR: posibles sustituciones de palabras, inserciones y omisiones, especialmente en audio ruidoso o con acento fuera de dominio.
- La restricción de licencia GPL-3.0 puede ser problemática para integración en productos propietarios; conviene revisar las obligaciones de distribución antes de usar en producción.
- El formato de pesos `.tzf.gz` solo es utilizable con la librería `tinyasr`, lo que limita la portabilidad frente a ecosistemas como safetensors, GGUF o ONNX.
- Los requisitos de contexto en streaming y las métricas de latencia absoluta en x86 no están documentados.
- La model card no detalla sesgos de hablante, género o acento, ni el proceso de filtrado del corpus de entrenamiento.

## Enlaces

- Hugging Face: https://huggingface.co/Andreiavadanei/ro-romgleza-v1
- Modelo base: https://huggingface.co/TelegramMessenger/TinyASR
- Dataset citado: https://huggingface.co/datasets/facebook/voxpopuli
- Dataset citado: https://huggingface.co/datasets/google/fleurs
