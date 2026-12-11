# Hebrish/Parakeet-TDT-0.6B-v2-English-Hebrew-Codeswitching-mlx

## Resumen

Parakeet-TDT-0.6B-v2-English-Hebrew-Codeswitching-mlx es un modelo de reconocimiento automatico del habla (ASR) especializado en code-switching entre ingles y hebreo, es decir, en transcribir audio donde el hablante alterna entre ambos idiomas dentro de la misma conversacion. Lo desarrolla el usuario Hebrish y se distribuye en formato MLX, el framework de Apple para ejecutar modelos de forma nativa en chips de la serie M (M1, M2, M3, M4).

El modelo parte de Hebrish/Jachnun como modelo base y emplea la arquitectura Parakeet-TDT (Token-and-Duration Transducer) en su variante v2, con aproximadamente 618 millones de parametros. Esta orientado a la transcripcion de audio bilingue, un escenario frecuente en comunidades como la hispanohablante en Israel o en entornos profesionales donde se mezcla terminologia en ingles con hebreo.

Es relevante por su especializacion: la mayoria de los sistemas ASR multilingues estan entrenados para detectar un idioma por segmento, mientras que este modelo aborda explicitamente la alternancia de codigo dentro de una misma emision. Su licencia CC-BY-4.0 permite uso comercial con atribucion, y su formato MLX facilita el despliegue local en equipos Apple sin GPU dedicada. El acceso esta restringido: requiere aceptar las condiciones en Hugging Face.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Parakeet-TDT (Token-and-Duration Transducer) |
| Parametros totales | 617.869.958 |
| Parametros activos | no disponible (no es MoE) |
| Longitud de contexto | no disponible |
| Tipos de cuantizacion | no disponible (pesos en safetensors para MLX) |
| Idiomas soportados | en, he (code-switching ingles-hebreo) |
| Licencia | cc-by-4.0 |
| Formato de pesos | safetensors (MLX) |

## Arquitectura y entrenamiento

El modelo se basa en la arquitectura Parakeet-TDT, un transductor (transducer) que predice conjuntamente tokens y duraciones, lo que permite un alineamiento mas eficiente que los transductores tradicionales y reduce el coste computacional durante la decodificacion. Esta disenado especificamente para ASR, no para generacion de texto libre, y procesa audio directamente para producir transcripciones.

La informacion disponible no detalla el volumen de datos de entrenamiento, la composicion del dataset ni si se aplicaron tecnicas de RLHF o ajuste supervisado mas alla del modelo base Hebrish/Jachnun. Se trata de una adaptacion o derivado cuantizado del modelo base, orientado a MLX y especializado en code-switching. No se han publicado detalles sobre innovaciones tecnicas adicionales como decodificacion especulativa o atencion lineal.

## Capacidades

- Reconocimiento automatico del habla (ASR) en ingles y hebreo.
- Transcripcion con alternancia de codigo (code-switching) entre ingles y hebreo dentro de una misma emision.
- Generacion de transcripciones a partir de audio, sin capacidades de generacion de texto general.
- Soporte de tool calling / function calling: no disponible.
- Soporte de agentes y razonamiento multi-paso: no disponible.
- Capacidades multilingues limitadas a los idiomas en y he.
- Capacidades especiales (vision, audio de entrada, modo thinking): no disponible; el modelo es exclusivamente de audio a texto.

## Casos de uso

- Transcripcion de reuniones bilingues: el modelo puede procesar grabaciones donde los participantes alternan entre hebreo e ingles, generando una transcripcion unica sin necesidad de segmentar manualmente por idioma.
- Subtitulado de contenido audiovisual: util para canales o podcasts dirigidos a comunidades bilingues que mezclan ambos idiomas de forma natural.
- Atencion al cliente en entornos multilingues: permite transcribir llamadas de soporte donde el cliente usa hebreo e ingles indistintamente, facilitando el analisis posterior de conversaciones.
- Documentacion clinica o legal: transcripcion de entrevistas o declaraciones en contextos donde el hablante emplea terminologia tecnica en ingles dentro de una conversacion en hebreo.
- Investigacion linguistica: analisis de patrones de code-switching en corpus de audio, gracias a la capacidad del modelo de manejar la alternancia sin forzar un unico idioma.
- Despliegue local en equipos Apple: al estar en formato MLX, puede ejecutarse en un Mac con chip M sin GPU dedicada, lo que resulta adecuado para prototipado rapido y procesamiento de audio en local con privacidad de datos.
- Accesibilidad: generacion de transcripciones para personas con discapacidad auditiva en entornos donde se habla una mezcla de ingles y hebreo.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible.

## Requisitos de hardware

- VRAM estimada para inferencia: no disponible de forma explicita; con 617,9 millones de parametros, los pesos en precision completa rondarian los 2,5 GB, y el repositorio ocupa 4,9 GB, lo que sugiere pesos en precision alta o artefactos adicionales.
- GPU recomendadas: al ser un modelo MLX, esta pensado para chips Apple (M1, M2, M3, M4) con memoria unificada; no se especifican GPU NVIDIA.
- Cabe en consumer GPU: si, en equipos Apple con memoria unificada suficiente (orientativamente 8 GB o mas); no se confirma compatibilidad con GPU NVIDIA consumer.
- Opciones de despliegue: MLX (framework nativo de Apple); no se indica soporte para vLLM, llama.cpp, Ollama o TGI.
- Latencia y throughput estimados: no disponible.

## Comparativa con modelos similares

| Modelo | Parametros | Idiomas | Contexto | Licencia | Formato |
|---|---|---|---|---|---|
| Parakeet-TDT-0.6B-v2-English-Hebrew-Codeswitching-mlx | 617,9 M | en, he (code-switching) | no disponible | cc-by-4.0 | safetensors (MLX) |
| Whisper large-v3 | no disponible en la informacion | multilingue | no disponible | no disponible en la informacion | no disponible en la informacion |
| Modelos ASR genericos de NVIDIA Parakeet | no disponible en la informacion | en (principalmente) | no disponible | no disponible en la informacion | no disponible en la informacion |

No se dispone de datos de rendimiento comparativo en la informacion proporcionada; la comparativa se limita a parametros, idiomas, licencia y formato.

## Limitaciones y advertencias

- Acceso restringido: el modelo es gated y requiere aceptar condiciones en Hugging Face antes de descargarlo.
- Especializacion limitada: solo cubre ingles y hebreo; no es un modelo ASR general multilingue.
- Sin datos de benchmarks: no hay evidencia publicada de su precision frente a alternativas, lo que dificulta evaluar su calidad en produccion.
- Riesgo de alucinacion en transcripcion: como todo modelo ASR, puede generar texto plausible pero incorrecto en audio ruidoso o con acentos marcados.
- Sesgos desconocidos: no se documenta la composicion del dataset de entrenamiento, por lo que no se pueden evaluar sesgos demograficos o dialectales.
- Restricciones de licencia: CC-BY-4.0 permite uso comercial con atribucion, pero conviene verificar las condiciones del modelo base Hebrish/Jachnun.
- Dependencia de MLX: el formato limita su uso a entornos Apple; no es directamente portable a otros frameworks sin conversion.
- Contexto no documentado: se desconoce la longitud maxima de audio que puede procesar en una sola pasada.

## Enlaces

- Hugging Face: https://huggingface.co/Hebrish/Parakeet-TDT-0.6B-v2-English-Hebrew-Codeswitching-mlx
- Modelo base: https://huggingface.co/Hebrish/Jachnun
- DOI: https://doi.org/10.57967/hf/11104
