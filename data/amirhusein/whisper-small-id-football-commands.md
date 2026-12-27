# amirhusein/whisper-small-id-football-commands

## Resumen

Whisper Small ID - Football Commands es un ajuste fino de openai/whisper-small, un modelo de reconocimiento automático del habla (ASR) de tipo encoder-decoder transformer con 241.734.912 parámetros. Lo desarrolla Amir Husein (Midblock Stats) como prototipo archivado para un flujo de anotación de eventos de fútbol en Indonesia, donde un analista dicta comandos cortos en indonesio, del estilo «8 home pass», en lugar de introducirlos manualmente en pantalla.

El modelo transcribe esos comandos de voz a texto; un parser backend independiente convierte después el texto en eventos estructurados (número de camiseta, equipo y acción). Se entrenó durante 500 pasos sobre el conjunto The Court Football Metrics v1 y reporta un WER de 1,7964 en su conjunto de evaluación al final del entrenamiento. Es relevante como ejemplo de ASR de dominio muy restringido y de cómo la métrica WER no refleja directamente la exactitud de eventos extraídos.

El proyecto fue retirado tras explorar su encaje comercial en Indonesia. La licencia es Apache 2.0, el modelo se distribuye en safetensors con soporte de transformers y endpoints, y el repositorio ocupa 1.0 GB.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Whisper (encoder-decoder transformer) |
| Parametros totales | 241.734.912 |
| Parametros activos | no disponible (no es MoE) |
| Longitud de contexto | no disponible |
| Tipos de cuantizacion | no disponible |
| Idiomas soportados | indonesio (id) |
| Licencia | Apache 2.0 |
| Formato de pesos | safetensors |

## Arquitectura y entrenamiento

El checkpoint hereda la arquitectura Whisper Small de OpenAI: un transformer encoder-decoder diseñado para reconocimiento automático del habla, con 241,7 millones de parámetros. Se ajustó con la librería transformers (versión 4.42.3) sobre PyTorch 2.3.0+cu121 y Datasets 2.20.0, usando The Court Football Metrics v1, un conjunto de comandos hablados cortos en indonesio para anotación de fútbol. No se documenta el número de tokens de entrenamiento, el tamaño del dataset ni la composición detallada.

La configuración de entrenamiento fue de 500 pasos con optimizador Adam (beta 1 = 0,9, beta 2 = 0,999, epsilon = 1e-8), tasa de aprendizaje 1e-4 con planificación lineal y 50 pasos de calentamiento, batch de 16 en entrenamiento y 8 en evaluación, AMP nativo y semilla 42. La pérdida de entrenamiento cayó de 0,1179 en el paso 100 a 0,0001 en los pasos 400 y 500, mientras la pérdida de validación se mantuvo entre 0,2055 y 0,2534. No se menciona RLHF, DPO ni técnicas de decodificación especulativa.

## Capacidades

- Transcripción de comandos de voz cortos en indonesio del dominio futbolístico: número de camiseta, equipo y acción.
- Generación de texto a partir de audio mediante reconocimiento automático del habla (pipeline automatic-speech-recognition).
- Especialización en un vocabulario reducido de eventos de partido (por ejemplo, «pass»).
- No soporta tool calling ni function calling de forma verificada.
- No hay capacidades documentadas de agentes ni razonamiento multi-paso.
- Capacidad multilingüe limitada: solo indonesio en los metadatos.
- No se documentan modalidades de visión, audio generativo, modo de razonamiento ni audio más allá de la transcripción.

## Casos de uso

- Anotación de partidos en directo: un analista dicta «8 home pass» mientras observa la jugada y el modelo transcribe el comando para que un backend lo convierta en un registro JSON con número de camiseta, equipo y acción.
- Registro de eventos de estadísticas deportivas: integrado con el parser de Midblock, permite construir registros estructurados de eventos sin tocar la pantalla durante el partido.
- Investigación sobre ASR de dominio estrecho: sirve para estudiar cómo comandos muy cortos y repetitivos se transcriben con alta exactitud y cómo evoluciona el WER con pocos pasos de ajuste fino.
- Documentación de prototipos retirados: el checkpoint se conserva como referencia del enfoque de voz para recolección de datos de fútbol.
- Evaluación de métricas de negocio frente a WER: permite comprobar que un WER bajo (1,7964) no garantiza que los tres campos de un evento sean correctos.
- Base para experimentos en otros idiomas o dominios: al partir de Whisper Small con licencia Apache 2.0, se puede reajustar con un corpus de comandos similar en otro idioma o deporte.
- Pruebas de integración en entornos de anotación asistida por voz donde la latencia y el tamaño del modelo (242 millones de parámetros) sean aceptables en hardware modesto.

## Benchmarks y rendimiento

La model card reporta la evolución del entrenamiento con el WER medido en el conjunto de evaluación:

| Paso de entrenamiento | Pérdida de entrenamiento | Pérdida de validación | WER reportado ↓ |
|---:|---:|---:|---:|
| 100 | 0,1179 | 0,2313 | 34,2814 |
| 200 | 0,0348 | 0,2055 | 3,1437 |
| 300 | 0,0016 | 0,2503 | 1,9461 |
| 400 | 0,0001 | 0,2483 | 1,7964 |
| 500 | 0,0001 | 0,2534 | 1,7964 |

El campo model-index del modelo se declara vacío (sin resultados de benchmarks). No hay cifras publicadas de MMLU, HumanEval, GSM8K u otros benchmarks estándar. El WER del paso 100 ya corresponde a un modelo ajustado, por lo que la tabla no permite establecer la mejora respecto al modelo base openai/whisper-small.

## Requisitos de hardware

- VRAM estimada para inferencia: no disponible en la documentación. Con 241.734.912 parámetros, en fp32 el peso ocuparía alrededor de 1 GB y en fp16 alrededor de 0,5 GB, más el consumo de activaciones y memoria de decodificación de Whisper.
- GPU recomendadas: no se especifican. Por tamaño, el modelo es manejable en GPUs de consumo; se desconoce el rendimiento real en cada una.
- Cabría en GPU de consumo por tamaño de pesos, pero no hay datos verificados de latencia ni de throughput.
- Opciones de despliegue: compatible con transformers y endpoints (etiqueta endpoints_compatible); no se documenta compatibilidad con vLLM, llama.cpp, Ollama ni TGI.
- Latencia y throughput: no disponibles.

## Comparativa con modelos similares

| Modelo | Parámetros | Contexto | Idioma | Licencia | Disponibilidad |
|---|---:|---|---|---|---|
| amirhusein/whisper-small-id-football-commands | 241.734.912 | no disponible | indonesio | Apache 2.0 | Hugging Face, transformers, endpoints |
| openai/whisper-small (modelo base) | 241.734.912 | no disponible | multilingüe | Apache 2.0 | Hugging Face, transformers |
| Otros ajustes de Whisper Small para ASR en indonesio | no disponible | no disponible | indonesio | no disponible | no disponible |

No se dispone de resultados de benchmarks comparativos con el modelo base ni con otros ajustes.

## Limitaciones y advertencias

- El modelo solo transcribe la voz del analista; no infiere jugadas a partir del ruido de la grada, del sonido del balón ni de imágenes de vídeo.
- El parser que convierte el texto en eventos es un componente backend separado de este checkpoint.
- Un error en un solo campo (por ejemplo, transcribir «9 home pass» en lugar de «8 home pass») asigna la jugada al jugador equivocado, aunque el WER sea bajo.
- El informe original no documenta la exactitud exacta de eventos, el tamaño del dataset, el solapamiento de hablantes entre particiones ni las condiciones de ruido de la banda.
- El rendimiento con hablantes no vistos y en bandas ruidosas permanece sin verificar.
- El modelo está especializado en comandos de voz cortos de fútbol en indonesio; no es un ASR general multilingüe.
- Riesgo de alucinación en transcripción con audio fuera de dominio o ruido, no cuantificado.
- El proyecto está archivado y retirado por Midblock tras explorar su encaje comercial; no hay mantenimiento ni soporte.
- La licencia Apache 2.0 permite uso comercial, aunque no se ha validado la calidad para producción.

## Enlaces

- Hugging Face: https://huggingface.co/amirhusein/whisper-small-id-football-commands
- Modelo base: https://huggingface.co/openai/whisper-small
- No se han encontrado otros enlaces (papers, blogs, repositorios o demos) en la información disponible.
