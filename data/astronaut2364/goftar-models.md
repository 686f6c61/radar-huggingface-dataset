# Astronaut2364/goftar-models

## Resumen

Goftar Persian ASR Models (GGML) es un repositorio de pesos cuantizados en formato GGML para reconocimiento automático del habla (ASR) en persa, convertidos a partir de los modelos Taraneh de Aref Farhadipour, publicados bajo licencia MIT. El repositorio lo mantiene el usuario Astronaut2364 y está pensado para su uso con whisper.cpp y el proyecto Goftar, lo que facilita la inferencia local sin depender de frameworks pesados.

Los pesos derivan de la familia Whisper de OpenAI, adaptada al persa por el autor original de Taraneh. El repositorio ofrece tres variantes cuantizadas —base, medium y large— con tamaños que van desde unos 77 MB hasta 1,08 GB, lo que permite elegir el equilibrio entre precisión y requisitos de recursos. Es relevante ahora porque cubre un nicho poco atendido: ASR en persa con pesos ligeros, cuantizados y ejecutables en CPU o GPU de consumo mediante whisper.cpp.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Whisper (transformer encoder-decoder) adaptada a persa, cuantizada en GGML |
| Parametros totales | No disponible (el repositorio distribuye pesos GGML, no el número de parámetros) |
| Parametros activos | No aplica (no es MoE) |
| Longitud de contexto | No disponible |
| Tipos de cuantizacion | q8_0 (base), q5_0 (medium y large) |
| Idiomas soportados | Persa (fa) |
| Licencia | MIT |
| Formato de pesos | GGML (.bin) para whisper.cpp |

Variantes incluidas en el repositorio:

| Archivo | Tamano aproximado |
|---|---|
| ggml-taraneh-wbase-q8_0.bin | ~77 MB |
| ggml-taraneh-wmedium-q5_0.bin | ~530 MB |
| ggml-taraneh-wlarge-q5_0.bin | ~1,08 GB |

## Arquitectura y entrenamiento

Los pesos proceden de los modelos Taraneh, basados en la arquitectura Whisper de OpenAI (encoder-decoder transformer con atención completa) y adaptados al persa. El repositorio Goftar no entrena modelos propios: convierte los pesos originales de Taraneh a GGML y los cuantiza en q8_0 o q5_0 para su uso con whisper.cpp.

No se dispone de información sobre el número de tokens de entrenamiento, la composición del dataset, ni si se aplicaron técnicas de ajuste como RLHF o DPO. Tampoco se documentan innovaciones técnicas adicionales más allá de la cuantización y conversión a GGML.

## Capacidades

- Reconocimiento automático del habla (ASR) en persa.
- Transcripción de audio a texto mediante whisper.cpp y el proyecto Goftar.
- Tres niveles de precisión/recursos: base (q8_0), medium (q5_0) y large (q5_0).
- Ejecución local en CPU o GPU mediante el formato GGML.
- No se documenta soporte de tool calling, agentes, visión ni otras modalidades.
- No se documenta capacidad multilingüe más allá del persa.

## Casos de uso

- Transcripción de reuniones en persa: los pesos medium y large permiten transcribir audio de forma local sin enviar datos a servicios en la nube, gracias al formato GGML compatible con whisper.cpp.
- Subtitulado de vídeo en persa: la variante base (~77 MB) es adecuada para generar subtítulos en tiempo casi real en equipos modestos.
- Procesamiento por lotes de archivos de audio: el repositorio puede integrarse en scripts que invoquen whisper.cpp para transcribir carpetas completas de grabaciones.
- Aplicaciones de escritorio o móviles con inferencia local: los pesos ligeros permiten empaquetar ASR en persa dentro de aplicaciones sin conexión.
- Investigación en ASR persa: los pesos cuantizados sirven como punto de partida para evaluación y comparación de modelos Taraneh en distintos niveles de cuantización.
- Integración en pipelines de accesibilidad: transcripción automática de contenido hablado en persa para generar texto accesible en entornos con recursos limitados.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible.

## Requisitos de hardware

- VRAM estimada: no disponible de forma explícita; por tamaño de pesos, la variante base (~77 MB) cabe en cualquier equipo, medium (~530 MB) y large (~1,08 GB) requieren más memoria pero siguen siendo ligeras.
- GPU recomendadas: no disponible; al usar GGML y whisper.cpp, puede ejecutarse en CPU y en GPU de consumo.
- Cabe en GPU de consumo: sí, previsiblemente en cualquier GPU moderna e incluso en CPU, dado el tamaño de los pesos.
- Opciones de despliegue: whisper.cpp y el proyecto Goftar (según la model card).
- Latencia y throughput: no disponible.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Licencia | Formato | Notas |
|---|---|---|---|---|---|
| Goftar Persian ASR (GGML) | No disponible | No disponible | MIT | GGML | Pesos cuantizados de Taraneh para whisper.cpp |
| Taraneh (original) | No disponible | No disponible | MIT | No disponible | Modelos base de Aref Farhadipour para persa |
| Whisper original (OpenAI) | No disponible | No disponible | MIT | Varios | Multilingüe, no específico de persa |

No se dispone de datos de rendimiento comparativo en la información proporcionada.

## Limitaciones y advertencias

- Solo soporta persa; no está pensado para otros idiomas.
- No hay benchmarks publicados que permitan estimar la precisión real de las variantes cuantizadas.
- La cuantización q5_0 en medium y large puede introducir pérdida de precisión frente a los pesos originales.
- El repositorio tiene 0 descargas y 0 likes en el momento de la consulta, por lo que no hay validación comunitaria documentada.
- La model card enlaza a un repositorio de GitHub con un marcador de posición (`YOUR_USERNAME`), lo que sugiere documentación incompleta.
- Aunque la licencia es MIT, conviene verificar las condiciones de los modelos Taraneh originales antes de uso comercial.
- Riesgo de alucinación en transcripciones con audio ruidoso o acentos no representados en el entrenamiento, como en cualquier modelo ASR.

## Enlaces

- Hugging Face: https://huggingface.co/Astronaut2364/goftar-models
- Modelos Taraneh (autor original): https://huggingface.co/areffarhadi
- Proyecto Goftar (enlace con marcador de posición en la model card): https://github.com/YOUR_USERNAME/Goftar
