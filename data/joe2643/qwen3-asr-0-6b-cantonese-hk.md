# joe2643/Qwen3-ASR-0.6B-Cantonese-HK

## Resumen

Qwen3-ASR-0.6B-Cantonese-HK es un ajuste fino de parámetros completos del modelo de reconocimiento automático del habla Qwen3-ASR-0.6B de Alibaba Qwen, especializado en cantonés coloquial de Hong Kong (yue-HK) con cambio de código (code-switching) a inglés. Lo desarrolla el usuario independiente joe2643 (con apoyo de sennett-lau en estrategia de ajuste y dirección de recogida de datos) y se publica bajo licencia Apache 2.0. Resuelve un problema concreto: los modelos ASR multilingües genéricos rinden mal en cantonés hablado informal y en la mezcla cantonés-inglés típica de Hong Kong, y además no manejan bien los caracteres coloquiales del chino tradicional hongkonés (係, 喺, 嘅, 咗, 㗎, 閂).

El modelo conserva la arquitectura multimodal de audio del Qwen3-ASR original (encoder de audio más decoder de lenguaje sobre base Qwen3), con 782 millones de parámetros reales según los pesos safetensors, y se distribuye en BF16 para Transformers. Su interés actual radica en que ofrece una precisión en cantonés cercana a la del modelo de 1.7B con aproximadamente un tercio del tamaño, lo que lo hace viable en despliegues de borde, aplicaciones de escritorio y dictado por voz.

Incluye además dos características diferenciales: entrenamiento específico para comandos de voz cortos (por ejemplo, encender o apagar luces y aire acondicionado) y un sesgo por palabras clave de contexto (hotwords) con entrenamiento anti-parroting, de modo que el modelo aprovecha vocabulario relevante sin repetir términos del prompt que no aparecen en el audio.

## Especificaciones técnicas

| Parámetro | Valor |
|---|---|
| Arquitectura | Qwen3-ASR (encoder de audio + decoder de lenguaje basado en Qwen3) |
| Parámetros totales | 782.426.112 |
| Parámetros activos | no disponible (no es MoE) |
| Longitud de contexto | no disponible |
| Tipos de cuantización | BF16 (este repo); GGUF Q4_K_M, Q6_K, Q8_0 en el repo GGUF asociado, con mmproj y variantes single-file para transcribe.cpp |
| Idiomas soportados | yue (cantonés, yue-HK), zh (chino), en (inglés); entrenado específicamente para cantonés e inglés con code-switching |
| Licencia | Apache 2.0 |
| Formato de pesos | safetensors (BF16, Transformers); GGUF en repo separado |

## Arquitectura y entrenamiento

El modelo parte de Qwen3-ASR-0.6B, un sistema ASR que combina un encoder de audio con un decoder de lenguaje derivado de la familia Qwen3, y se somete a un ajuste fino de parámetros completos (no LoRA) sobre datos de habla cantonesa de Hong Kong. El objetivo del ajuste es doble: por un lado, mejorar la transcripción de cantonés coloquial con salida nativa en chino tradicional hongkonés y caracteres coloquiales; por otro, manejar el cambio de código cantonés-inglés manteniendo las palabras inglesas en inglés.

El entrenamiento incorpora un currículo de condicionamiento por contexto con proporciones 75/15/7/3, que incluye trampas de homófonos, distractores puros y enunciados ultracortos de 1 a 4 caracteres. Este diseño busca que el modelo use las hotwords relevantes del prompt de sistema sin parrotear (repetir) términos no presentes en el audio, un fallo habitual en ASR con sesgo léxico. También se entrena de forma dedicada para comandos de voz cortos. No se especifican en la información disponible el número de tokens de entrenamiento, la composición exacta del dataset ni si se aplicaron etapas de RLHF o DPO.

## Capacidades

- Reconocimiento automático del habla en cantonés de Hong Kong (yue-HK) con salida en chino tradicional y caracteres coloquiales (係, 喺, 嘅, 咗, 㗎, 閂).
- Transcripción con cambio de código cantonés-inglés, conservando las palabras inglesas en inglés.
- Sesgo por palabras clave de contexto (hotwords) mediante el parámetro `context`, útil para vocabulario de dominio y nombres propios.
- Entrenamiento anti-parroting: usa hotwords relevantes sin repetir términos del prompt ausentes en el audio.
- Reconocimiento de comandos de voz cortos (por ejemplo, 閂燈, 開燈, 閂冷氣, 較細聲啲).
- Salida en chino simplificado o tradicional según se solicite mediante el parámetro de idioma (Cantonese).
- No se documentan en la información disponible capacidades de tool calling, agentes, razonamiento multi-paso, visión ni audio más allá de la transcripción.

## Casos de uso

- Dictado por voz en escritorio: integrado en la aplicación Munia (teclado de voz para macOS y Windows), el modelo transcribe dictado cantonal en tiempo real usando la build GGUF Q6_K con proyector de audio mmproj-Q8_0, adecuado por su tamaño reducido y su latencia baja en CPU/GPU de consumo.
- Control por voz de dispositivos del hogar: gracias al entrenamiento específico en comandos cortos (encender/apagar luces, aire acondicionado, ajustar volumen), puede alimentar un pipeline de domótica que mapea la transcripción a acciones concretas.
- Transcripción de reuniones y actas en Hong Kong: su manejo del code-switching cantonés-inglés lo hace apto para reuniones bilingües donde se mezclan ambos idiomas en la misma frase, con salida en chino tradicional.
- Subtitulado y postproducción de contenido audiovisual: transcripción de pódcasts, vídeos y entrevistas en cantonés coloquial, con la ventaja de producir directamente caracteres coloquiales correctos en lugar de una normalización a chino estándar.
- Sesgo de vocabulario de dominio en atención al cliente: usando el parámetro `context` con nombres de productos, marcas o términos internos, se mejora la transcripción de llamadas sin que el modelo parrotee términos irrelevantes.
- Aplicaciones de borde y móviles: las variantes GGUF single-file (Q4_K_M, Q6_K, Q8_0) sin mmproj permiten desplegar el modelo con llama.cpp o transcribe.cpp en dispositivos con recursos limitados, útil para asistentes de voz offline.
- Investigación y ajuste posterior: al publicarse en BF16 con Transformers, sirve como punto de partida para nuevos ajustes finos en otras variedades de chino o para conversión a otros formatos.

## Benchmarks y rendimiento

Resultados de Character Error Rate (CER, greedy, BF16 en Transformers) publicados en la model card. El texto se convierte a simplificado (OpenCC t2s), se normalizan números y se eliminan espacios; el idioma se fuerza a cantonés.

| Test set | Qwen3-ASR-0.6B original | Este modelo (0.6B-Cantonese-HK) | Qwen3-ASR-1.7B original | 1.7B-Cantonese-HK v2 | whisper-large-v3 |
|---|---:|---:|---:|---:|---:|
| FLEURS (yue_hant_hk) | 6,10 % | 5,70 % | 4,20 % | 3,95 % | 20,97 % |
| Common Voice yue | 6,84 % | 5,12 % | 5,46 % | 3,86 % | 36,44 % |
| Common Voice 23 zh-HK | 9,55 % | 6,44 % | 7,65 % | 5,09 % | 41,76 % |
| MDCC | 5,45 % | 3,29 % | 4,25 % | 2,49 % | 34,52 % |
| LegCo (Consejo Legislativo de HK) | 8,81 % | 7,62 % | 7,22 % | 7,16 % | 32,15 % |
| MCE (code-switching cantonés-inglés) | 15,52 % | 6,98 % | 11,74 % | 5,62 % | 24,00 % |

Prueba de estrés de sesgo por hotwords y anti-parroting (210 clips):

| Condición | CER Qwen3-ASR-0.6B original | CER este modelo | Tasa de parroting |
|---|---:|---:|---:|
| Hotwords relevantes + distractores homófonos | 11,23 % | 8,14 % | 0,0 % |
| Lista 100 % de distractores irrelevantes | 15,69 % | 11,92 % | 0,0 % |
| Audio ultracorto + lista larga de hotwords | 14,38 % | 12,50 % | 0,0 % |

## Requisitos de hardware

- VRAM estimada en BF16: aproximadamente 1,6 GB de pesos, más overhead de activaciones y del encoder de audio; en la práctica cabe en GPUs con 4 GB o más.
- Cuantizaciones GGUF: Q8_0 en torno a 0,8 GB, Q6_K en torno a 0,6 GB y Q4_K_M en torno a 0,4 GB (estimaciones según el tamaño de pesos; el repo GGUF incluye además el proyector mmproj).
- GPU recomendadas: cualquier GPU de consumo moderna (RTX 3060, RTX 4060, RTX 4090) es suficiente; para servidores, A100 o H100 aportan margen para lotes grandes. También funciona en CPU para las variantes GGUF.
- Cabe en GPU de consumo: sí, en todas las mencionadas, e incluso en iGPU y dispositivos de borde con las variantes Q4_K_M o Q6_K.
- Opciones de despliegue: Transformers con la librería `qwen-asr`, vLLM, llama.cpp (`llama-server`) con GGUF, transcribe.cpp/Hex en macOS y la aplicación Munia.
- Latencia y throughput: no disponibles en la información proporcionada.

## Comparativa con modelos similares

| Modelo | Parámetros | Idiomas | CER MCE (code-switching) | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| Este modelo (0.6B-Cantonese-HK) | 782 M | yue, zh, en | 6,98 % | Apache 2.0 | HF (BF16 y GGUF) |
| Qwen3-ASR-0.6B original | 0,6 B (nominal) | multilingüe | 15,52 % | Apache 2.0 | HF |
| Qwen3-ASR-1.7B-Cantonese-HK v2 | 1,7 B (nominal) | yue, zh, en | 5,62 % | Apache 2.0 | HF (BF16 y GGUF) |
| whisper-large-v3 | no disponible | multilingüe | 24,00 % | MIT (según OpenAI) | HF, OpenAI |

La comparativa se limita a los modelos presentes en la model card; no se dispone de datos de otros sistemas ASR específicos para cantonés en la información proporcionada.

## Limitaciones y advertencias

- Solo se evaluaron habla cantonesa y cantonesa-inglesa; otros idiomas pueden rendir peor que el modelo original Qwen3-ASR-0.6B.
- El sesgo por hotwords puede degradar la transcripción si la lista de contexto contiene distractores muy similares fonéticamente; aunque la tasa de parroting medida es 0,0 % en las pruebas publicadas, no hay garantía fuera de ese conjunto.
- Riesgo de alucinación inherente a los modelos ASR generativos, especialmente en audio con ruido, solapamiento de hablantes o segmentos muy cortos.
- La salida se orienta a chino tradicional hongkonés con caracteres coloquiales; para otras variantes de chino puede requerir normalización posterior.
- No se documentan sesgos específicos de género, acento o edad; la evaluación se hizo sobre conjuntos públicos (FLEURS, Common Voice, MDCC, LegCo, MCE) que pueden no representar todos los acentos del cantonés.
- Licencia Apache 2.0: permite uso comercial, pero conviene revisar las condiciones del modelo base Qwen3-ASR-0.6B y de los datasets de evaluación utilizados.
- No se especifican en la información disponible la longitud máxima de audio soportada, el contexto en tokens ni el rendimiento en streaming.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/joe2643/Qwen3-ASR-0.6B-Cantonese-HK
- Repo GGUF asociado: https://huggingface.co/koelony/Qwen3-ASR-0.6B-Cantonese-HK-GGUF
- Modelo 1.7B-Cantonese-HK: https://huggingface.co/koelony/Qwen3-ASR-1.7B-Cantonese-HK
- Repo GGUF del 1.7B: https://huggingface.co/koelony/Qwen3-ASR-1.7B-Cantonese-HK-GGUF
- Modelo base: https://huggingface.co/Qwen/Qwen3-ASR-0.6B
- Demo en vivo: https://demo.koelony.com
- Página del proyecto: https://koelony.com/asr/
- GitHub: https://github.com/koelony/qwen3-asr-cantonese-hk
- Aplicación Munia: https://koelony.com/munia/
- transcribe.cpp: https://github.com/handy-computer/transcribe.cpp
- Apoyo al autor: https://buymeacoffee.com/joe2643
