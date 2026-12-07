# ksiminyu/whisper-large-v3-turbo-finetuned-geopoll-sw

## Resumen

El modelo `ksiminyu/whisper-large-v3-turbo-finetuned-geopoll-sw` es un ajuste fino de `openai/whisper-large-v3-turbo` orientado al reconocimiento automatico del habla (ASR) en suajili (`sw`), con especial enfasis en habla telefonica conversacional. Lo desarrolla el usuario `ksiminyu` a partir de grabaciones de encuestas telefonicas de GeoPoll en Kiswahili, que incluyen intervenciones tanto de entrevistadores como de encuestados. El modelo resuelve el problema de transcribir audio de call center en suajili, un dominio donde los modelos ASR genericos suelen degradarse por ruido de canal, solapamientos y registro coloquial.

Arquitectonicamente es un transformer encoder-decoder de tipo Whisper, con 808,9 millones de parametros totales y pesos en formato safetensors (3,2 GB de repositorio). Hereda del modelo base la ventana de contexto de audio de 30 segundos por segmento y el vocabulario multilingue de Whisper, aunque el ajuste se ha realizado exclusivamente sobre datos en suajili. La licencia es MIT, lo que permite uso comercial sin restricciones adicionales mas alla de la atribucion.

Su relevancia actual es doble: por un lado, cubre un idioma de bajos recursos como el suajili en un escenario practico (encuestas telefonicas); por otro, documenta con transparencia sus limites, ya que el WER de 0,4965 sobre el conjunto de test indica que las transcripciones requieren revision humana. El conjunto de desarrollo es muy pequeno (0,76 h), lo que introduce ruido en la seleccion de modelo y en la estimacion del rendimiento real.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer encoder-decoder (Whisper large-v3-turbo) |
| Parametros totales | 808.878.080 |
| Parametros activos | no disponible (no es MoE) |
| Longitud de contexto | no disponible (Whisper procesa segmentos de audio de 30 s) |
| Tipos de cuantizacion | no disponible |
| Idiomas soportados | suajili (`sw`) |
| Licencia | MIT |
| Formato de pesos | safetensors |

## Arquitectura y entrenamiento

El modelo parte de `openai/whisper-large-v3-turbo`, un transformer encoder-decoder con atencion completa y decodificacion autorregresiva, disenado originalmente para ASR multilingue y traduccion de voz. El ajuste fino se realizo sobre 17,64 horas de audio de entrenamiento procedente de grabaciones de encuestas telefonicas de GeoPoll en Kiswahili, con una duracion media de clip de 7,09 s y una longitud media de transcripcion de 101 caracteres. El conjunto de desarrollo fue de 0,76 h (5,38 s de media por clip) y el de test de 3,32 h (6,84 s de media).

El procedimiento de entrenamiento consistio en una busqueda exhaustiva de hiperparametros con Optuna (`GridSampler`, 1.000 pasos por prueba) sobre tasa de aprendizaje, weight decay, planificador y variante de Whisper. La mejor configuracion se entreno con tasa de aprendizaje 5e-06, weight decay 0,01, planificador coseno, batch de 32 por dispositivo, precision bf16 y AdamW (β1=0,9, β2=0,99, ε=1e-08), sin dropout de atencion ni de activacion y sin `spec_augment`. El entrenamiento se detuvo por early stopping (paciencia 5) en el paso 1.600 de un maximo de 10.000, seleccionando el mejor checkpoint por `eval_wer`. Se uso una unica NVIDIA B300 SXM6 AC de 135 GB. No se menciona RLHF, DPO ni decodificacion especulativa en la informacion disponible.

## Capacidades

- Reconocimiento automatico del habla en suajili, con enfasis en habla telefonica conversacional.
- Transcripcion de audio de encuestas con multiples hablantes (entrevistador y encuestado).
- Manejo de clips cortos (media de 5-7 s) propios de turnos de conversacion telefonica.
- Procesamiento de audio con metadatos asociados (genero del hablante, edad, provincia y entorno rural/urbano del encuestado), aunque el modelo en si no consume esos metadatos como entrada.
- No se documenta soporte de tool calling, function calling, agentes, razonamiento multi-paso, vision ni audio mas alla del ASR.
- Capacidad multilingue limitada al suajili por el ajuste fino, aunque el vocabulario del modelo base es multilingue.

## Casos de uso

- Transcripcion de encuestas telefonicas en suajili: el modelo se usa para convertir grabaciones de call center en texto, con revision humana posterior obligatoria dado el WER de 0,4965. Es adecuado porque ha sido entrenado especificamente sobre ese dominio y ese canal telefonico.
- Analisis de sentimiento y tematizacion de respuestas abiertas: una vez transcritas las llamadas, el texto puede alimentar pipelines de NLP para extraer temas frecuentes en encuestas de opinion en Kenia y Tanzania.
- Monitorizacion de calidad de entrevistadores: transcripcion de muestras de llamadas para auditar guiones, tiempos y cobertura de preguntas, aprovechando que el modelo distingue turnos de entrevistador y encuestado en los datos de entrenamiento.
- Investigacion sociodemografica: al proceder de grabaciones con metadatos de genero, edad, provincia y entorno rural/urbano, el modelo encaja en estudios que segmentan respuestas por esas variables.
- Generacion de subtitulos para material audiovisual en suajili de registro coloquial: util en medios locales o formacion, siempre con revision humana por la tasa de error.
- Prototipado de asistentes de voz en suajili: el modelo puede servir como componente ASR en un pipeline de voz a texto para probar flujos conversacionales antes de invertir en un modelo mayor o en datos propios.
- Anotacion asistida de corpus: uso del modelo para pre-anotar transcripciones que luego se corrigen manualmente, reduciendo el coste de construir datasets en suajili.

## Benchmarks y rendimiento

| Metrica | Valor |
|---|---|
| WER | 0,4965 |
| CER | 0,1874 |

No se han publicado resultados comparativos con otros modelos en la informacion disponible.

## Requisitos de hardware

- VRAM estimada para inferencia en bf16/fp16: aproximadamente 1,6-2 GB para los pesos (808,9 M de parametros), mas memoria para activaciones y buffers de audio; en la practica, 3-4 GB suele ser suficiente para inferencia en precision completa.
- GPU recomendadas: NVIDIA A100, H100 o B300 para entrenamiento e inferencia de alto throughput; para inferencia en produccion, cualquier GPU con al menos 4-6 GB de VRAM es viable.
- Cabe en GPU de consumo: si, en tarjetas como RTX 3060, RTX 4060, RTX 4070 o superiores, e incluso en GPUs integradas con suficiente memoria compartida para cargas ligeras.
- Opciones de despliegue: transformers (pipeline de ASR), vLLM no aplica directamente a Whisper en todas sus versiones, llama.cpp no soporta Whisper de forma nativa, faster-whisper y whisper.cpp son alternativas habituales para inferencia optimizada; TGI no esta orientado a ASR.
- Latencia y throughput estimados: no disponibles en la informacion proporcionada.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Idiomas | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| ksiminyu/whisper-large-v3-turbo-finetuned-geopoll-sw | 808,9 M | segmentos de 30 s | suajili | MIT | Hugging Face |
| openai/whisper-large-v3-turbo | 809 M | segmentos de 30 s | multilingue | MIT | Hugging Face |
| openai/whisper-large-v3 | 1.550 M | segmentos de 30 s | multilingue | MIT | Hugging Face |

No se dispone de datos de rendimiento comparativo entre estos modelos en la informacion proporcionada.

## Limitaciones y advertencias

- WER elevado (0,4965) en el dominio objetivo: las transcripciones requieren revision humana antes de cualquier uso critico.
- Conjunto de desarrollo muy pequeno (0,76 h), lo que hace que la seleccion de modelo y el early stopping sean ruidosos y el rendimiento real pueda variar.
- Entrenado exclusivamente sobre habla telefonica de encuestas de GeoPoll en Kiswahili: puede generalizar mal a otros dominios (audio limpio, otros registros, otros paises) o a otros idiomas.
- Posible sesgo hacia el vocabulario y los temas de las encuestas de GeoPoll, con peor rendimiento en terminologia fuera de ese dominio.
- Riesgo de alucinacion en pasajes de audio con ruido, solapamiento o silencios, comun en modelos Whisper.
- Licencia MIT: permite uso comercial, pero conviene verificar las condiciones del modelo base y de los datos de entrenamiento originales.
- No se documentan procesos de mitigacion de sesgos ni evaluaciones por subgrupos (genero, edad, provincia, entorno rural/urbano).
- El modelo no consume metadatos estructurados como entrada; solo audio.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/ksiminyu/whisper-large-v3-turbo-finetuned-geopoll-sw
- Modelo base: https://huggingface.co/openai/whisper-large-v3-turbo
- No se han encontrado papers, blogs, repositorios o demos adicionales en la informacion proporcionada.
