# chayapats/oliv-x1

## Resumen

OLIV X1 es un sistema de reconocimiento automático del habla (ASR) en dos etapas diseñado para dictado en tailandés, inglés y mezcla de ambos (code-switching), orientado a ejecución local en Macs con Apple Silicon. Lo desarrolla chayapats y es el modelo que impulsa la aplicación de dictado de código abierto OLIV.

El sistema combina dos componentes: un modelo de voz basado en Typhoon Whisper Turbo (Whisper large-v3-turbo) cuantizado a 4 bits que genera un borrador, y un "pulidor" basado en Gemma 4 E2B (4 bits) que escucha la grabación original junto con el borrador para corregir errores, eliminar muletillas, puntuar y convertir préstamos del inglés a su escritura correcta. Se distribuye en formato MLX safetensors con un tamaño total de 4,0 GB, sin necesidad de red tras la descarga.

Su relevancia radica en que aborda de forma específica el problema del code-switching tailandés-inglés y el ruido de transcripción en dictado personal, con una arquitectura de refinamiento multimodal (el pulidor reescucha el audio) poco común en pipelines ASR abiertos.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Pipeline híbrido en dos etapas: ASR (Whisper large-v3-turbo con ventana corta) + polisher multimodal (Gemma 4 E2B con encoder de audio) |
| Parametros totales | no disponible |
| Parametros activos | no disponible |
| Longitud de contexto | 30 s por ventana de audio en Whisper; ventanas más cortas configurables mediante `shortest_window` (valor no disponible) |
| Tipos de cuantizacion | speech: 4 bits; polisher: 4 bits; hearing: bfloat16 |
| Idiomas soportados | tailandés (th), inglés (en) y mezcla tailandés-inglés |
| Licencia | CC-BY-SA-4.0 |
| Formato de pesos | MLX safetensors (10 archivos, 4.003.594.557 bytes en total) |

Detalle de componentes:

| Carpeta | Funcion | Base | Tamano |
|---|---|---|---|
| `speech/` | Borrador inicial | Typhoon Whisper Turbo (Whisper large-v3-turbo), 4 bits | 0,46 GB |
| `polisher/` | Texto final | Gemma 4 E2B, 4 bits | 2,93 GB |
| `hearing/` | Encoder de audio para el polisher | Encoder de audio de Gemma 4 E2B, bfloat16 | 0,61 GB |

## Arquitectura y entrenamiento

OLIV X1 funciona en dos pasos sobre cada grabación. Primero, el modelo de voz transfiere la señal a texto como borrador; el `config.json` incluye una clave adicional `shortest_window` que indica que el modelo fue entrenado también con ventanas de audio más cortas que los 30 segundos habituales de Whisper. Después, el pulidor based on Gemma 4 E2B recibe el audio (mediante el encoder de audio separado en `hearing/`, emparejado con el modelo en `polisher/` mediante código Swift propio de OLIV) y el borrador, y produce la transcripción final corregida.

El componente de voz se afinó desde Typhoon Whisper Turbo usando ese mismo modelo como profesor para retener el rendimiento en tailandés. Los datos de entrenamiento fueron aproximadamente 145 horas de YODAS2 (voz de YouTube en tailandés, inglés y mezcla) junto con LibriSpeech, 38 horas de YODAS v3 (voz en tailandés de YouTube), 2,5 horas de Common Voice 27.0 tailandés (split de entrenamiento) y 15 horas de voz sintética generada con VoxCPM2. Parte de las etiquetas en tailandés se generaron o revisaron con modelos de voz (Typhoon Whisper Turbo, variantes afinadas por el autor y Lomasub Open).

El pulidor se afinó desde Gemma 4 E2B en dos fases: primero con unos 59.000 ejemplos de texto (errores de modelos de voz sobre grabaciones públicas, frases generadas y frases de colecciones públicas, con una lista de errores ortográficos comunes); después con grabaciones emparejadas con borradores de YODAS2, YODAS v3 y voz sintética, de los cuales unos 2.000 ejemplos los redactó un Gemma 4 de mayor tamaño afinado por el autor. El encoder de audio se afinó sobre grabaciones de YODAS2. No se informa de RLHF ni DPO.

## Capacidades

- Reconocimiento automático del habla en tailandés, inglés y code-switching tailandés-inglés en la misma frase.
- Refinamiento de la transcripción: corrección de palabras mal oídas, eliminación de muletillas y añadido de puntuación.
- Normalización de préstamos del inglés: escribe palabras inglesas en alfabeto latino cuando corresponde.
- Procesamiento local en Apple Silicon sin conexión de red una vez descargado.
- Ventana de audio de Whisper con soporte para segmentos por debajo de 30 segundos.
- Fuera de alcance: visión, tool calling, agentes multietapa, matemáticas, generación de código general (no documentados).

## Casos de uso

- Dictado de mensajes y notas personales: la aplicación OLIV descarga los 4,0 GB, transcribe y el pulidor añade puntuación y corrige el texto, evitando mandar audio a la nube.
- Redacción de documentos en entornos bilingües: el modelo gestiona frases mezcladas talandés-inglés y convierte términos técnicos ingleses a su grafía latina.
- Dictado de prompts y comentarios de código en inglés técnico intercalado en tailandés: útil para desarrolladores que dictan mientras programan, revisando el resultado antes de usarlo.
- Accesibilidad y dictado para personas con movilidad reducida en macOS: la inferencia es local y no requiere servicio externo.
- Registro de reuniones individuales cerca del micrófono: cuando la señal es limpia y hay un solo hablante, la corrección del pulidor reduce errores de transcripción.
- Generación de subtítulos o actas con revisión humana: transcripción con revisión posterior en contextos no críticos, con advertencia de que las cifras y nombres pueden fallar.
- Investigación sobre ASR con code-switching: el pipeline de dos etapas con pulidor multimodal sirve como línea base para estudiar corrección de borradores asistida por音频.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible.

## Requisitos de hardware

- VRAM/ memoria unificada: aproximadamente 4 GB de almacenamiento para los archivos; la memoria de trabajo en Apple Silicon se estima en torno a 5-6 GB contando los buffers de inferencia (no confirmado por el autor).
- GPU recomendadas: modelos Apple Silicon (M1, M2, M3, M4 y variantes Pro/Max/Ultra). No hay soporte documentado para GPUs NVIDIA o AMD.
- Cabe en Apple Silicon consumer: sí; el requisito es macOS 14 o posterior y plataforma MLX.
- Opciones de despliegue: aplicación OLIV 0.3.0+, MLX (`mlx-whisper` 0.4.3 para la parte de voz, eliminando la clave `shortest_window` antes; `polisher/` y `hearing/` solo se han probado con el código Swift del repositorio OLIV). No soporte documentado para vLLM, llama.cpp, Ollama ni TGI.
- Latencia y throughput: no disponibles.

## Comparativa con modelos similares

| Modelo | Tipo | Tamano | Idiomas | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| OLIV X1 | Pipeline ASR + pulidor multimodal | 4,0 GB (4 bits + bf16) | th, en, code-switching | CC-BY-SA-4.0 | Hugging Face, MLX |
| Typhoon Whisper Turbo | ASR Whisper fine-tuned | no disponible | th, en | MIT (con términos OpenTyphoon) | Hugging Face |
| Whisper large-v3-turbo | ASR Whisper | tambien es 4 bits en OLIV | multilingüe | MIT | OpenAI, modelos varios |
| Gemma 4 E2B | LLM multimodal | 2B parámetros | multilingüe | Apache 2.0 | Google DeepMind |

La diferencia clave de OLIV X1 frente a los modelos base es la etapa de pulido con reescucha del audio, no presente en Typhoon Whisper Turbo ni en Gemma 4 E2B por separado.

## Limitaciones y advertencias

- Distancia y solapamiento: entrenado para un hablante cerca del micrófono; reuniones a distancia y voces solapadas degradan gravemente la calidad.
- Voz de difusión: televisión y habla rápida, editada o ruidosa son puntos débiles.
- Dialectos: no se entrenó ni probó con tailandés del norte, del noreste (Isán) o del sur; se esperan más errores.
- Nombres propios, números y términos poco comunes pueden salir mal y el texto seguir leyéndose con fluidez; el pulidor puede alterar o eliminar palabras correctas.
- Silencios y ruido pueden generar palabras que no se dijeron.
- Grafía de préstamos ingleses: puede variar entre alfabeto tailandés y latino.
- Licencia CC-BY-SA-4.0: obliga a reconocimiento y a compartir derivados con la misma licencia; revisar compatibilidad antes de uso comercial.
- No apto sin revisión humana para registros médicos, legales o de seguridad.
- No se ha probado en herramientas distintas de MLX y el código privado de OLIV; el par `polisher/` + `hearing/` requiere integración específica.
- No hay datos de benchmarks ni latencia publicados; la valoración de rendimiento es cualitativa.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/chayapats/oliv-x1
- Aplicación OLIV (repositorio): https://github.com/chayapats/oliv
- Typhoon Whisper Turbo: https://huggingface.co/typhoon-ai/typhoon-whisper-turbo
- Artículo Typhoon Whisper: https://arxiv.org/abs/2601.13044
- Términos OpenTyphoon: https://opentyphoon.ai/tac
- Gemma 4 E2B: https://huggingface.co/google/gemma-4-E2B-it
- Lomasub Open: https://huggingface.co/lomasub/lomasub-open
- VoxCPM2: https://huggingface.co/openbmb/VoxCPM2
- YODAS2: https://huggingface.co/datasets/espnet/yodas2
- Repositorio mlx-whisper: https://github.com/ml-explore/mlx-examples/tree/main/whisper
