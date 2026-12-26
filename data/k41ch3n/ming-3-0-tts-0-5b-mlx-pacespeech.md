# k41ch3n/Ming-3.0-tts-0.5B-MLX-PaceSpeech

## Resumen

Ming-3.0-tts-0.5B-MLX-PaceSpeech es una conversion comunitaria al formato MLX del modelo de sintesis de voz Ming-3.0-tts-0.5B, desarrollado originalmente por inclusionAI. El paquete, publicado por k41ch3n, cuantiza los pesos originales en BF16 a 8 y 4 bits para su ejecucion en Mac con Apple Silicon mediante la libreria mlx-audio, sin reentrenamiento adicional.

Resuelve la sintesis de voz (text-to-speech) completamente offline en hardware Apple: proporciona dos carpetas autocontenidas (Q8 y Q4 mixta) con pesos, tokenizador, configuracion y sumas de comprobacion SHA-256. El checkpoint base tiene 0,5 B de parametros y un transformador acustico (arquitectura tipo BailingMM, segun el modulo de carga `bailingmm`), con soporte para siete idiomas y para instrucciones de estilo en linguaje natural.

Es relevante porque permite generar audio a 44,1 kHz en un Mac sin acceso a repositorios privados ni al checkpoint BF16 original, lo que simplifica la evaluacion local de TTS multilingue. La conversion omite 348 tensores del codificador de audio de referencia y el modelo de extraccion de hablante, por lo que no soporta clonacion de voz por grabacion de referencia.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformador denso (carga via modulo `mlx_audio.tts.models.bailingmm`) |
| Parametros totales | 0,5 B (modelo base) |
| Parametros activos | no disponible (modelo denso) |
| Longitud de contexto | no disponible |
| Tipos de cuantizacion | 8 bits (Q8) y 4 bits mixta (Q4/Q8 por modulo) |
| Idiomas soportados | zh, en, ja, ko, de, es, fr |
| Licencia | MIT |
| Formato de pesos | MLX Safetensors (1.698 tensores por archivo) |

Detalle de cuantizacion:

| Variante | Pesos (solo pesos) | Modulos cuantizados |
|---|---:|---|
| Q8 | 1,133 GB | 433 modulos a 8 bits |
| Q4 mixta | 0,835 GB | 280 modulos a 4 bits, 153 a 8 bits |

## Arquitectura y entrenamiento

El modelo base es un TTS de tipo transformador denso de 0,5 B de parametros que combina un modulo de texto y un transformador acustico con un decodificador VAE, este ultimo con proyecciones de formas iguales segun la model card. El paquete MLX no anade entrenamiento: es una cuantizacion afin por grupos de 64 valores de los pesos del modelo original `inclusionAI/Ming-3.0-tts-0.5B` (revision `ffd36ab5764c39c7e5565dfed66a3aeeced58ab9`).

La variante mixta Q4 aplica 4 bits a las capas de texto internas y reserva 8 bits para las dos primeras y las dos ultimas capas de texto, el embedding de tokens y los bloques del transformador acustico. Dentro de cada conjunto de proyecciones del decodificador VAE de forma identica, las matrices con mayor error de reconstruccion Q4 muestreado reciben el presupuesto de 8 bits; la asignacion queda fijada en inferencia. Las proyecciones y cabezas no empaquetadas conservan la precision original. Se omiten 348 tensores del codificador de audio de referencia y el modelo de extraccion de hablante. No se detallan datos de entrenamiento (numero de tokens, composicion del dataset ni uso de RLHF o DPO).

## Capacidades

- Sintesis de voz a partir de texto en siete idiomas: chino, ingles, japones, coreano, aleman, espanol y frances.
- Voces integradas (por ejemplo, `灵小柔` para chino y `US_Emma` para ingles).
- Control del estilo de locucion mediante instrucciones en lenguaje natural (`instruct` con `use_zero_spk_emb=True`), omitiendo `voice`.
- Salida en WAV mono a 44,1 kHz.
- Ejecucion completamente offline tras la descarga, con Python 3.12 y paquetes publicos.
- No soporta clonacion de voz por audio de referencia (falta el codificador y el modelo de extraccion de hablante).

## Casos de uso

- Generacion de audiolibros y narracion en ingles o chino: el modelo sintetiza texto con voces integradas y la salida WAV de 44,1 kHz es adecuada para publicacion directa, con control de estilo via `instruct`.
- Asistentes de voz locales en Mac: al ejecutarse con MLX sobre Apple Silicon sin conexion, puede integrarse en aplicaciones de escritorio para leer notificaciones o respuestas sin enviar texto a la nube.
- Prototipado rapido de TTS multilingue: dos carpetas autocontenidas con sumas SHA-256 permiten evaluar latencia y calidad en siete idiomas sin descargar el BF16 ni re-cuantizar.
- Do-blaje de videos y contenido en espanol: el soporte de espanol y la salida mono a 44,1 kHz permiten generar pistas de voz para videos corporativos o tutoriales.
- Sistemas de accesibilidad: conversion de texto a audio en interfaces para personas con discapacidad visual, ejecutando el modelo en el propio equipo del usuario.
- Pruebas de integracion en pipelines de audio: el ejemplo documentado valida carga estricta de pesos y genera una frase en mandarin; util como test de regresion en CI con runners Apple Silicon.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible.

La unica comprobacion funcional documentada es que ambas variantes pasaron la carga estricta y produjeron voz inteligible en mandarin para una frase de ejemplo.

## Requisitos de hardware

- Hardware: Mac con Apple Silicon y la libreria MLX (entorno probado: Python 3.12, mlx 0.32.5, mlx-audio 0.6.12, transformers 5.27.1, huggingface-hub 2.8.0).
- Huella en disco: Q8 requiere 1,133 GB solo de pesos; Q4 mixta, 0,835 GB; el repositorio completo ocupa 2,0 GB.
- No es compatible con GPU NVIDIA ni con backends como vLLM, llama.cpp u Ollama; la carga documentada usa el modulo `mlx_audio.tts.models.bailingmm` y `apply_quantization`.
- Latencia y throughput: no disponibles.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Idiomas | Licencia | Formato |
|---|---|---|---|---|---|
| Ming-3.0-tts-0.5B-MLX-PaceSpeech (Q8/Q4) | 0,5 B | no disponible | 7 | MIT | MLX Safetensors |
| inclusionAI/Ming-3.0-tts-0.5B | 0,5 B | no disponible | no disponible | no disponible | BF16 (original) |
| Alternativas de TTS de ~0,5 B | no disponible | no disponible | no disponible | no disponible | no disponible |

No se dispone de datos de otros modelos TTS comparables en la informacion proporcionada.

## Limitaciones y advertencias

- No permite clonacion de voz por grabacion de referencia: faltan el codificador de audio (348 tensores) y el modelo de extraccion de hablante. Usar el cargador generico de checkpoint completo puede fallar al esperar esos pesos.
- Solo funciona en Apple Silicon con MLX; no hay ruta de despliegue para CUDA ni para motores de inferencia habituales.
- La validacion funcional documentada cubre una unica frase en mandarin; no hay mediciones de calidad (MOS) ni de latencia en otros idiomas.
- Riesgo de artefactos o pronunciacion incorrecta en textos fuera del dominio probado, especialmente en espanol, aleman, frances, japones y coreano, al no haber benchmarks publicados.
- La cuantizacion Q4 introduce errores de reconstruccion en algunas matrices; el autor recomienda Q8 para mayor precision y Q4 solo para ahorrar memoria y ancho de banda.
- La licencia MIT se aplica al paquete; el proyecto original es de inclusionAI y no se detallan restricciones adicionales sobre el uso comercial.
- Sesgos conocidos: no disponible.

## Enlaces

- Repositorio en Hugging Face: https://huggingface.co/k41ch3n/Ming-3.0-tts-0.5B-MLX-PaceSpeech
- Carpeta Q8: https://huggingface.co/k41ch3n/Ming-3.0-tts-0.5B-MLX-PaceSpeech/tree/main/q8
- Carpeta Q4: https://huggingface.co/k41ch3n/Ming-3.0-tts-0.5B-MLX-PaceSpeech/tree/main/q4
- Licencia: https://huggingface.co/k41ch3n/Ming-3.0-tts-0.5B-MLX-PaceSpeech/blob/main/LICENSE
- Modelo base: https://huggingface.co/inclusionAI/Ming-3.0-tts-0.5B
- Revision del modelo base: https://huggingface.co/inclusionAI/Ming-3.0-tts-0.5B/tree/ffd36ab5764c39c7e5565dfed66a3aeeced58ab9
