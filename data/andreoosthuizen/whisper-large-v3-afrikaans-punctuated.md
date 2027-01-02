# andreoosthuizen/whisper-large-v3-afrikaans-punctuated

## Resumen

Whisper large-v3 afrikaans punctuated es un adaptador LoRA sobre `openai/whisper-large-v3` desarrollado por André Oosthuizen para transcripcion automatica de voz (ASR) en afrikaans con puntuacion y mayusculas correctas. Resuelve un problema concreto: el modelo base de OpenAI comete numerosos errores en afrikaans y apenas inserta signos como dos puntos, mientras que este adaptador reduce la tasa de error de palabras (WER) del 28,52 % al 3,77 % en clips de 30 segundos y mejora la puntuacion de formato de forma sustancial.

El adaptador se entreno sobre 47 horas de sermones religiosos en afrikaans procedentes del dataset `andreoosthuizen/afrikaans-30s`, y es el sucesor de `whisper-large-v3-afrikaans`, que generaba texto sin puntuacion ni mayusculas. La arquitectura resultante es el transformer encoder-decoder de Whisper large-v3 (aproximadamente 1550 millones de parametros) con los pesos LoRA fusionados mediante `merge_and_unload`.

Es relevante como ejemplo de especializacion de bajo coste en un idioma de bajos recursos: un adaptador PEFT de 0,7 GB en el repositorio mejora drasticamente un modelo multilingue generico para un dominio concreto (discurso religioso) y un idioma concreto, sin necesidad de reentrenar el modelo completo. La licencia CC-BY-4.0 permite uso comercial con atribucion.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer encoder-decoder (Whisper large-v3) con adaptador LoRA (PEFT) fusionado |
| Parametros totales | No disponible de forma explicita en la informacion; modelo base Whisper large-v3 (aprox. 1550 M) |
| Parametros activos | No aplica (no es MoE) |
| Longitud de contexto | Ventana de audio de 30 segundos por bloque (capacidad nativa de Whisper); procesamiento de grabaciones largas mediante troceado |
| Tipos de cuantizacion | float16 (documentado en el ejemplo de WhisperX); el modelo base admite las cuantizaciones estandar de Whisper/CT2 |
| Idiomas soportados | Afrikans (`af`) |
| Licencia | CC-BY-4.0 (modelo base: Apache 2.0) |
| Formato de pesos | safetensors (adaptador LoRA PEFT); requiere `merge_and_unload` o conversion a CT2 para WhisperX |

## Arquitectura y entrenamiento

El modelo es un adaptador LoRA aplicado sobre `openai/whisper-large-v3`, el transformer encoder-decoder de OpenAI para reconocimiento y traduccion de voz. El repositorio contiene unicamente los pesos del adaptador (0,7 GB) en formato PEFT/safetensors; en inferencia se cargan junto al modelo base y se fusionan con `PeftModel.from_pretrained(...).merge_and_unload()`.

El entrenamiento empleo el dataset `andreoosthuizen/afrikaans-30s`, que comprende 47 horas de sermones en afrikaans, con transcripciones corregidas que incluyen puntuacion (`.` `,` `?` `:` ) y mayusculas. El conjunto de test consta de 7 videos no vistos durante el entrenamiento (611 clips de 30 segundos, 5,1 horas; y 4,6 horas de grabaciones completas). Segun la model card, el adaptador se entreno para corregir tanto el reconocimiento como la ortografia de compuestos (unos 1000 compuestos se escribian como dos palabras en la version anterior). No se documentan detalles del numero de tokens, del proceso de RLHF/DPO ni del algoritmo optimizador empleado.

Una innovacion practica destacable: el adaptador hace uso de los tokens 922 (inicio de `'n`) y 25 (dos puntos), que Whisper suprime por defecto; la model card indica que es necesario eliminarlos de `generation_config.suppress_tokens` para obtener el rendimiento declarado.

## Capacidades

- Transcripcion de voz en afrikaans con puntuacion y mayusculas automaticas (punto, coma, interrogacion, exclamacion, dos puntos y mayusculas).
- Procesamiento de clips de hasta 30 segundos de forma nativa; grabaciones largas mediante troceado con WhisperX o pipeline de transformers con `chunk_length_s=30`.
- Generacion de subtitulos (SRT) y transcripcion de texto plano cuando se ejecuta con WhisperX (segun la model card).
- Reconocimiento robusto en discurso religioso (sermones), dominio de entrenamiento.
- Soporte de tool calling / function calling: no disponible (tarea de ASR, no de chat).
- Soporte de agentes y razonamiento multi-paso: no disponible.
- Capacidades multilingues: limitadas al afrikaans; no se documenta traduccion ni otros idiomas.
- Modo thinking, vision ni audio (mas alla de la entrada de audio propia de ASR): no disponible.

## Casos de uso

- Transcripcion de sermones y audios religiosos en afrikaans: el modelo se entreno especificamente con 47 horas de sermones, por lo que su vocabulario y estilo de puntuacion se ajustan a este genero con un WER del 3,13 % en grabaciones completas.
- Generacion de subtitulos para contenido en afrikaans: con WhisperX el modelo exporta directamente texto plano y subtitulos; la puntuacion F1 de 91,5 en final de frase y 93,3 en mayusculas reduce el trabajo de post-edicion.
- Archivado y busqueda de contenido audiovisual: transcribir horas de audio con un WER bajo (3,24 % con WhisperX estandar) permite indexar y buscar por texto en archivos de audio en afrikaans.
- Atencion al cliente o call centers en afrikaans: el modelo maneja conversaciones grabadas y produce texto con mayusculas y puntuacion, adecuado para sistemas de calidad o analisis posterior.
- Accesibilidad: subtitulado de videos para personas con discapacidad auditiva en afrikaans, con formato correcto de frases y signos de puntuacion.
- Investigacion linguistica y sociolinguistica: transcripcion precisa de corpus de afrikaans hablado con ortografia normalizada y puntuacion consistente, util para estudios de frecuencia y variacion.
- Integracion en pipelines de produccion: con transformers (6 GB de GPU en float16) o con WhisperX convertido a CT2, se puede integrar en servicios de transcripcion con latencia de aproximadamente 1 minuto por hora de audio en una RTX 2070 Super de 8 GB.

## Benchmarks y rendimiento

Resultados declarados por el autor en la model card (dataset `andreoosthuizen/afrikaans-30s`, split test); no verificados por un tercero (`verified: false` en el model-index):

| Modelo | WER clips 30 s (5,1 h) | WER grabaciones completas (4,6 h) |
|---|---|---|
| Whisper large-v3 sin adaptador | 28,52 % | 25,81 % |
| whisper-large-v3-afrikaans (predecesor) | 4,77 % | 4,15 % |
| Este modelo | 3,77 % | 3,13 % |

Puntuacion F1 de formato (100 = perfecto; grabaciones completas):

| Modelo | Final de frase (`.` `?` `!`) | Comas | Dos puntos | Mayusculas |
|---|---|---|---|---|
| Whisper large-v3 sin adaptador | 72,6 | 54,0 | 2,1 | 71,0 |
| Este modelo | 91,5 | 84,5 | 80,6 | 93,3 |

En clips de 30 segundos, este modelo obtiene 90,2 / 84,1 / 78,7 / 92,9 en los mismos cuatro indicadores. Mediciones realizadas con WhisperX (beam size 2) permitiendo `'n` y los dos puntos.

## Requisitos de hardware

- VRAM estimada para inferencia: aproximadamente 6 GB en float16 (dato explicito de la model card para el ejemplo con transformers).
- GPU recomendadas: RTX 2070 Super (8 GB) verificada por el autor; tarjetas consumer de 8 GB o mas en float16; A100/H100 no documentadas pero compatibles con Whisper large-v3.
- Cabe en GPU consumer: si, en tarjetas de 8 GB o superiores (RTX 2070 Super, RTX 3060 Ti, RTX 4060 Ti, RTX 4090).
- Opciones de despliegue: transformers + PEFT + accelerate (con `ffmpeg` instalado), WhisperX (v3.8.6, Python 3.10-3.13, conversion a CT2 con `ct2-transformers-converter`). vLLM, llama.cpp, Ollama, TGI no aplican a Whisper ASR.
- Latencia y throughput: en RTX 2070 Super (8 GB), WhisperX transcribe 1 hora de audio en aproximadamente 1 minuto (configuracion estandar) o en unos 80 segundos con solapamiento de 5 segundos entre bloques. Con WhisperX estandar el WER es de 3,24 %.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto de audio | WER afrikaans | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| Este modelo (Whisper large-v3 + LoRA) | Aprox. 1550 M (base) | 30 s por bloque | 3,77 % clips / 3,13 % grabaciones | CC-BY-4.0 (base Apache 2.0) | Hugging Face, adaptador 0,7 GB |
| Whisper large-v3 sin adaptador | Aprox. 1550 M | 30 s por bloque | 28,52 % clips / 25,81 % grabaciones | Apache 2.0 | Hugging Face / OpenAI |
| whisper-large-v3-afrikaans (predecesor) | Aprox. 1550 M (base) | 30 s por bloque | 4,77 % clips / 4,15 % grabaciones | No disponible en la informacion | Hugging Face |
| Otros modelos Whisper mas pequenos en afrikaans | No disponible | No disponible | No disponible | No disponible | No disponible |

## Limitaciones y advertencias

- Riesgo de alucinacion: no se documenta; Whisper es propenso a generar texto espurio en silencios o ruido, pero la model card no aporta datos especificos.
- Sesgos: entrenado exclusivamente con 47 horas de sermones religiosos en afrikaans; puede degradarse en otros dominios (conversacional, tecnico, acentos distintos) y el vocabulario esta sesgado hacia el registro religioso.
- Limitacion de idioma: solo afrikaans; no se documenta capacidad multilingue ni traduccion.
- Restriccion de contexto: ventana nativa de 30 segundos por bloque; las grabaciones largas requieren troceado, que puede perder coherencia entre bloques.
- Licencia: CC-BY-4.0 permite uso comercial y modificacion con atribucion obligatoria al autor; el modelo base es Apache 2.0, por lo que deben cumplirse ambas condiciones.
- Dato importante para produccion: es obligatorio permitir los tokens 922 (`'n`) y 25 (dos puntos) eliminando su supresion de `generation_config.suppress_tokens`; de lo contrario se pierde parte del rendimiento y puntuacion declarados.
- Evaluacion no verificada: el WER de 3,77 % figura con `verified: false`; el autor indica que las transcripciones del test se corrigieron el 2027-01-01 y que para unos 70 clips se uso la salida de Whisper large-v3 sin adaptador como evidencia, lo que puede favorecer ligeramente al modelo.
- Para WhisperX, `--no_align` es necesario porque no existe modelo de alineacion para afrikaans.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/andreoosthuizen/whisper-large-v3-afrikaans-punctuated
- Modelo base: https://huggingface.co/openai/whisper-large-v3
- Predecesor: https://huggingface.co/andreoosthuizen/whisper-large-v3-afrikaans
- Dataset de entrenamiento: https://huggingface.co/datasets/andreoosthuizen/afrikaans-30s
- Repositorio de WhisperX: https://github.com/m-bain/whisperX
