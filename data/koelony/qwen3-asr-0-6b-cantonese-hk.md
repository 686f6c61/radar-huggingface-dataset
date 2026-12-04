# koelony/Qwen3-ASR-0.6B-Cantonese-HK

## Resumen

Qwen3-ASR-0.6B-Cantonese-HK es un ajuste fino de parámetros completos del modelo de reconocimiento automático de voz Qwen/Qwen3-ASR-0.6B, desarrollado por el autor independiente koelony (joe2643). Está especializado en cantonés coloquial de Hong Kong (yue-HK) con alternancia de código cantonés-inglés, y añade entrenamiento específico para comandos de voz cortos y para el sesgo por hotwords de contexto con protección anti-parroting (el modelo no repite términos del prompt que no aparecen en el audio).

El modelo resuelve un problema concreto: los sistemas ASR generalistas rinden mal en cantonés hablado informal, con caracteres coloquiales (係, 喺, 嘅, 咗, 㗎, 閂) y con mezcla de inglés dentro de la misma frase. Este ajuste emite de forma nativa chino tradicional de Hong Kong y mantiene las palabras inglesas en inglés, con un tamaño aproximado de un tercio del modelo de 1.7B de la misma familia.

Es relevante ahora porque demuestra que un modelo de menos de 800 millones de parámetros, con licencia Apache 2.0 y pesos BF16 en formato Transformers, puede superar a whisper-large-v3 en cantonés por márgenes muy amplios (por ejemplo, 5,12 % frente a 36,44 % de CER en Common Voice yue), lo que lo hace viable para dictado en local, teclados de voz y despliegues en el borde.

## Especificaciones técnicas

| Parámetro | Valor |
|---|---|
| Arquitectura | Qwen3-ASR (modelo ASR basado en transformer con proyector de audio; pipeline `qwen3_asr`) |
| Parámetros totales | 782.426.112 (según safetensors) |
| Parámetros activos | no disponible (no es MoE) |
| Longitud de contexto | no disponible |
| Tipos de cuantización | BF16 en este repositorio; GGUF Q4_K_M, Q6_K y Q8_0 en el repositorio GGUF asociado, además de GGUF de archivo único para transcribe.cpp |
| Idiomas soportados | yue (cantonés), zh (chino), en (inglés); entrenado y evaluado específicamente para cantonés y alternancia cantonés-inglés |
| Licencia | Apache 2.0 |
| Formato de pesos | safetensors (BF16, Transformers); GGUF en repositorio separado |

## Arquitectura y entrenamiento

El modelo parte de Qwen3-ASR-0.6B, un sistema de reconocimiento de voz de la familia Qwen3 que combina un codificador de audio con un decodificador de lenguaje y un proyector multimodal, empaquetado para la librería `transformers` bajo el pipeline `qwen3_asr`. Este repositorio contiene un ajuste fino de parámetros completos sobre los pesos BF16 originales, no una adaptación de bajo rango.

El entrenamiento se orientó a tres frentes: cantonés coloquial de Hong Kong con salida en chino tradicional y caracteres coloquiales, alternancia de código cantonés-inglés, y comandos de voz cortos (por ejemplo, 閂燈, 閂冷氣, 開燈). Además se aplicó un currículo de condicionamiento por contexto en proporción 75/15/7/3 que incluye trampas de homófonos, listas de distractores puros y enunciados ultracortos de 1 a 4 caracteres, con el objetivo de que el modelo aproveche hotwords relevantes sin repetir términos no presentes en el audio. La model card no detalla el volumen de horas de audio ni la composición exacta del dataset.

## Capacidades

- Transcripción de voz a texto en cantonés de Hong Kong con salida nativa en chino tradicional y caracteres coloquiales.
- Alternancia de código cantonés-inglés: mantiene las palabras inglesas en inglés dentro de la transcripción.
- Sesgo por hotwords de contexto: acepta una lista de vocabulario de dominio (por ejemplo, comandos de domótica) que se inyecta internamente en el system prompt.
- Protección anti-parroting: con un índice de repetición indebida del 0,0 % en la suite de estrés de 210 clips reportada por el autor.
- Reconocimiento de comandos de voz cortos y enunciados de 1 a 4 caracteres.
- Transcripción multilingüe limitada a yue, zh y en, con foco declarado en cantonés.
- Compatibilidad con endpoints y con el ecosistema Transformers, vLLM y llama.cpp vía GGUF.
- No se documentan capacidades de diarización, traducción, marcas de tiempo ni emoción.

## Casos de uso

- Dictado por voz en escritorio: integración en teclados de voz como Munia para macOS y Windows, descargando el GGUF Q6_K con el proyector de audio mmproj-Q8_0, lo que permite dictado en cantonés sin conexión y con latencia baja en equipos de consumo.
- Control por voz de domótica: los comandos cortos como 閂燈 o 閂冷氣 se reconocen con entrenamiento dedicado y se pueden sesgar con una lista de hotwords del hogar, reduciendo falsos negativos en frases de una o dos sílabas.
- Transcripción de reuniones y actas en Hong Kong: el modelo mantiene el inglés dentro de frases cantonesas, adecuado para entornos profesionales bilingües donde whisper-large-v3 presenta un CER del 24 % en alternancia de código frente al 6,98 % de este modelo.
- Subtitulado y archivado de medios: el CER del 3,29 % en MDCC y del 7,62 % en el corpus del Consejo Legislativo de Hong Kong lo hacen útil para indexar audio legislativo y contenido audiovisual local.
- Aplicaciones móviles y de borde: al ser un modelo de 0,6B con cuantización Q4_K_M y archivo único GGUF para transcribe.cpp, cabe en dispositivos con recursos limitados y permite transcripción offline.
- Asistentes conversacionales por voz en cantonés: la salida en caracteres coloquiales y la preservación de términos ingleses simplifican el encadenamiento con un LLM posterior sin normalización adicional agresiva.
- Investigación en ASR de lenguas de baja representación: sirve como línea base reproducible con licencia Apache 2.0 para experimentos de ajuste fino en yue-HK y alternancia de código.

## Benchmarks y rendimiento

Tasa de error de carácter (CER), decodificación greedy, BF16 con Transformers, según la model card del autor:

| Conjunto de prueba | Qwen3-ASR-0.6B original | Este modelo (0.6B-Cantonese-HK) | Qwen3-ASR-1.7B original | 1.7B-Cantonese-HK v2 | whisper-large-v3 |
|---|---:|---:|---:|---:|---:|
| FLEURS (yue_hant_hk) | 6,10 % | 5,70 % | 4,20 % | 3,95 % | 20,97 % |
| Common Voice yue | 6,84 % | 5,12 % | 5,46 % | 3,86 % | 36,44 % |
| Common Voice 23 zh-HK | 9,55 % | 6,44 % | 7,65 % | 5,09 % | 41,76 % |
| MDCC | 5,45 % | 3,29 % | 4,25 % | 2,49 % | 34,52 % |
| LegCo (Consejo Legislativo de Hong Kong) | 8,81 % | 7,62 % | 7,22 % | 7,16 % | 32,15 % |
| MCE (alternancia cantonés-inglés) | 15,52 % | 6,98 % | 11,74 % | 5,62 % | 24,00 % |

Suite de estrés de 210 clips para sesgo por hotwords y anti-parroting:

| Condición | CER Qwen3-ASR-0.6B original | CER este modelo | Tasa de parroting |
|---|---:|---:|---:|
| Hotwords relevantes con distractores homófonos | 11,23 % | 8,14 % | 0,0 % |
| Lista 100 % de distractores irrelevantes | 15,69 % | 11,92 % | 0,0 % |
| Audio ultracorto con lista larga de hotwords | 14,38 % | 12,50 % | 0,0 % |

Metodología declarada: texto convertido a simplificado con OpenCC `t2s`, números normalizados y espacios eliminados; idioma forzado a cantonés. Solo se evaluaron voz cantonesa y cantonés-inglés; otros idiomas pueden rendir peor que el modelo original.

## Requisitos de hardware

- VRAM estimada en BF16: en torno a 1,6 GB de pesos más el proyector de audio y las activaciones; un presupuesto práctico de 3 a 4 GB de VRAM es suficiente para inferencia.
- Cuantizaciones GGUF: Q8_0 aproximadamente 0,85 GB, Q6_K aproximadamente 0,65 GB y Q4_K_M aproximadamente 0,5 GB de pesos, más el proyector mmproj-Q8_0 en las variantes que lo requieren.
- GPU recomendadas: cualquier GPU consumer con 4 GB o más de VRAM (RTX 3060, RTX 4060, RTX 4090) para BF16; para servidores con alta concurrencia, A100 o H100 con vLLM.
- Cabe en GPU de consumo y también en CPU mediante llama.cpp o transcribe.cpp, incluido el despliegue en móvil y borde con el GGUF de archivo único.
- Opciones de despliegue: `transformers` con la librería `qwen-asr`, vLLM, `llama-server` de llama.cpp, Munia y transcribe.cpp/Hex en macOS.
- Latencia y throughput: no se publican cifras concretas de latencia ni de tokens por segundo en la información disponible.

## Comparativa con modelos similares

| Modelo | Parámetros | Contexto | CER en cantonés (referencia) | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| Qwen3-ASR-0.6B-Cantonese-HK (este) | 782 M | no disponible | 5,12 % en Common Voice yue; 6,98 % en MCE | Apache 2.0 | Transformers y GGUF |
| Qwen3-ASR-0.6B original | 0,6B | no disponible | 6,84 % en Common Voice yue; 15,52 % en MCE | según modelo base | Transformers |
| Qwen3-ASR-1.7B-Cantonese-HK v2 | 1,7B | no disponible | 3,86 % en Common Voice yue; 5,62 % en MCE | Apache 2.0 | Transformers y GGUF |
| whisper-large-v3 | aproximadamente 1,55B | 30 s de audio por ventana | 36,44 % en Common Voice yue; 24,00 % en MCE | MIT | Whisper, múltiples runtimes |

El modelo de 0,6B ajustado supera al de 1,7B original en varias pruebas (Common Voice yue, Common Voice 23 zh-HK, MDCC y MCE) y queda por detrás del 1.7B-Cantonese-HK v2, que es la opción de mayor precisión del mismo autor a costa de triplicar el tamaño.

## Limitaciones y advertencias

- Solo se evaluaron voz cantonesa y alternancia cantonés-inglés; el rendimiento en otros idiomas puede ser peor que el del modelo base.
- El ajuste está orientado a Hong Kong: variantes de cantonés de Guangdong u otras regiones no están cubiertas de forma explícita.
- Riesgo de alucinación y de repetición de texto en audio ruidoso o con solapamiento de hablantes; la protección anti-parroting se midió en una suite controlada de 210 clips y no garantiza el mismo comportamiento en todos los dominios.
- La salida en chino tradicional con caracteres coloquiales puede requerir normalización posterior para pipelines que esperan chino simplificado o texto formal.
- No se documentan sesgos demográficos, de género ni de acento; la model card no incluye análisis de equidad.
- No hay datos publicados sobre latencia, throughput, longitud máxima de audio ni límites de contexto, lo que dificulta el dimensionamiento en producción.
- La licencia Apache 2.0 permite uso comercial, pero conviene verificar las condiciones del modelo base Qwen3-ASR-0.6B y de los datasets de evaluación utilizados.
- El mantenimiento depende de un autor individual; el repositorio tiene pocas descargas y ningún "me gusta" en el momento de la consulta, lo que implica menor validación comunitaria.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/koelony/Qwen3-ASR-0.6B-Cantonese-HK
- Modelo base: https://huggingface.co/Qwen/Qwen3-ASR-0.6B
- Repositorio GGUF: https://huggingface.co/koelony/Qwen3-ASR-0.6B-Cantonese-HK-GGUF
- Modelo de 1.7B del mismo autor: https://huggingface.co/koelony/Qwen3-ASR-1.7B-Cantonese-HK
- GGUF del modelo de 1.7B: https://huggingface.co/koelony/Qwen3-ASR-1.7B-Cantonese-HK-GGUF
- Demostración en vivo: https://demo.koelony.com
- Página del proyecto: https://koelony.com/asr/
- Repositorio GitHub: https://github.com/koelony/qwen3-asr-cantonese-hk
- Teclado de voz Munia: https://koelony.com/munia/
- transcribe.cpp: https://github.com/handy-computer/transcribe.cpp
- Perfil del autor en Hugging Face: https://huggingface.co/joe2643
