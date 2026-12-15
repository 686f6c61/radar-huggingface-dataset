# gtedgeai/Kenya-Schools-v5

## Resumen

GT-Spec-Kenya-Schools-v5 es un modelo de generación de texto derivado de Gemma 4 12B, desarrollado por GT Edge AI y ajustado específicamente para agentes educativos de apoyo a estudiantes de noveno grado (Grade 9) del sistema CBC/KICD de Kenia. El modelo actúa como tutor de asignaturas (Matemáticas, Inglés, Francés, Estudios Pre-Técnicos y Humanidades) y como coach de descubrimiento y orientación vocacional. La versión v5 se construye sobre Kenya Schools v3 mediante un ajuste LoRA SFT con Unsloth, con el objetivo de seguir los prompts actualizados de los agentes escolares.

Con 11.907.350.576 parámetros totales (aproximadamente 12B) y una ventana de contexto no especificada en la documentación, el modelo se distribuye en formato GGUF cuantizado a Q4_K_M con matriz de importancia (imatrix), ocupando 7,4 GB. Su relevancia radica en ser un modelo especializado y ligero para despliegue local en entornos educativos con recursos limitados, con soporte para inglés, suajili y francés, y licencia Apache 2.0.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer (derivado de Gemma 4 12B) |
| Parametros totales | 11.907.350.576 (~12B) |
| Parametros activos | no disponible (no es MoE) |
| Longitud de contexto | no disponible |
| Tipos de cuantizacion | Q4_K_M (imatrix) |
| Idiomas soportados | en, sw, fr |
| Licencia | apache-2.0 |
| Formato de pesos | GGUF |

## Arquitectura y entrenamiento

El modelo parte de Kenya Schools v3 (ya fusionado), que a su vez deriva de Gemma 4 12B. Sobre esa base se aplicó un ajuste LoRA SFT en Unsloth con rango 32, 2 épocas y tasa de aprendizaje 5e-5, seleccionando el mejor checkpoint por pérdida de validación y fusionándolo posteriormente. El entrenamiento se realizó en una NVIDIA DGX Spark (GB10).

Los datos de entrenamiento consisten en respuestas de referencia generadas por gpt-oss 120B para los prompts actualizados de los agentes escolares, filtradas previamente mediante reglas y un juez (167 de 209 prompts superaron el filtro). El conjunto final consta de 325 filas de entrenamiento (165 nuevas más 160 ejemplos de replay de versiones anteriores para preservar habilidades en suajili y otras capacidades) y 22 filas de validación. La cuantización se generó con llama.cpp usando una matriz de importancia. No se incluyeron datos de estudiantes en el repositorio ni en la construcción de los archivos.

## Capacidades

- Generación de texto conversacional orientada a tutoría educativa en Matemáticas, Inglés, Francés, Estudios Pre-Técnicos y Humanidades.
- Soporte de agentes especializados: tutor de asignaturas, Discovery Coach y Career Discovery & Pathway Guidance Coach.
- Capacidades multilingües en inglés, suajili y francés.
- Formateo controlado de contenido matemático: números, fechas y moneda en texto plano, y ecuaciones y fracciones en LaTeX.
- Cumplimiento de reglas de formato y de una pregunta por turno (verificado mediante rule checks).
- No se documenta soporte de tool calling, function calling, visión, audio ni modo de razonamiento explícito.

## Casos de uso

- Tutoría de Matemáticas para Grade 9: el modelo responde consultas de estudiantes siguiendo los prompts de agente del colegio y formatea ecuaciones en LaTeX, lo que facilita la renderización en interfaces educativas.
- Apoyo en Inglés y Francés: gestión de conversaciones multi-turno para práctica de idiomas, con respeto a la regla de una pregunta por turno que evita sobrecargar al estudiante.
- Orientación vocacional: el Career Discovery & Pathway Guidance Coach guía al estudiante en la exploración de itinerarios académicos y profesionales dentro del marco CBC.
- Despliegue local en centros escolares: al ocupar 7,4 GB en Q4_K_M, puede ejecutarse con Ollama o llama.cpp en equipos con recursos moderados, sin dependencia de la nube.
- Evaluación y control de calidad docente: el modelo puede generar borradores de respuestas que un profesor revisa antes de publicarlas, aprovechando su formato consistente y sus reglas de estilo.
- Soporte multilingüe en el aula: atención a estudiantes que trabajan en suajili o francés además del inglés, con ejemplos de replay que preservan esas habilidades.
- Prototipado de agentes educativos: integración mediante la API compatible con endpoints y el Modelfile de Ollama para construir flujos de tutoría personalizados.

## Benchmarks y rendimiento

Evaluación comparativa v3 frente a v5 sobre 33 preguntas reservadas, con los prompts actualizados de los agentes escolares. Juez: gpt-oss 120B aplicando rule checks, checklist de revisor, corrección y calidad (0-100). Sin errores del juez.

| Metrica | Kenya Schools v3 Q4_K_M | Kenya Schools v5 Q4_K_M |
|---|---|---|
| Rule checks clean | 93,9% | 93,9% |
| Reviewer checklist clean | 87,9% | 93,9% |
| Correct | 90,9% | 97,0% |
| Quality (0-100) | 87,0 | 89,9 |

Mejoras destacadas: corrección (+6,1 puntos), checklist de revisor (+6,0 puntos) y Estudios Pre-Técnicos (4/4 correctas en v5 frente a 3 en v3). Con solo 33 preguntas, una pregunta equivale a unos 3 puntos, por lo que las diferencias pequeñas deben interpretarse con cautela.

## Requisitos de hardware

- VRAM estimada para inferencia: alrededor de 7,4 GB para el archivo Q4_K_M, más overhead de contexto y runtime (estimación orientativa; no publicada por el autor).
- GPU recomendadas: no disponible de forma explícita; el entrenamiento se realizó en NVIDIA DGX Spark (GB10).
- Compatibilidad con GPU de consumo: el tamaño de 7,4 GB permite ejecución en GPUs de consumo con 8 GB o más de VRAM (por ejemplo, RTX 3060/4060 de 8 GB en adelante), aunque no está confirmado por el autor.
- Opciones de despliegue: Ollama (`ollama run hf.co/gtedgeai/Kenya-Schools-v5:Q4_K_M`), llama.cpp (formato GGUF) y endpoints compatibles.
- Latencia y throughput: no disponibles.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Licencia | Formato | Notas |
|---|---|---|---|---|---|
| GT-Spec-Kenya-Schools-v5 | ~12B | no disponible | Apache 2.0 | GGUF Q4_K_M | Especializado en Grade 9 CBC/KICD de Kenia |
| Kenya Schools v3 | ~12B (base) | no disponible | Apache 2.0 | GGUF Q4_K_M | Versión anterior; v5 mejora corrección y checklist |
| Gemma 4 12B (base) | ~12B | no disponible | Apache 2.0 | safetensors/GGUF | Modelo generalista; sin ajuste para agentes escolares |

No se dispone de comparativas con otros modelos educativos especializados en la información proporcionada.

## Limitaciones y advertencias

- Diseñado específicamente para apoyo educativo de Grade 9 en Kenia; su uso fuera de ese ámbito puede degradar la calidad de las respuestas.
- Las respuestas pueden contener errores; se recomienda revisión docente de contenidos importantes.
- Los prompts de agente de Estudios Pre-Técnicos y Humanidades fueron redactados por GT Edge AI porque el colegio no los proporcionó, lo que puede introducir desviaciones respecto a los prompts oficiales.
- Puntos débiles detectados en la evaluación: un error de concordancia verbal en francés y un turno de coach que formuló más de una pregunta.
- Evaluación con solo 33 preguntas reservadas; las diferencias pequeñas no son estadísticamente robustas.
- No se documenta la longitud de contexto soportada, lo que limita la planificación de conversaciones largas.
- Riesgo de alucinación no cuantificado en la documentación; aplican las advertencias habituales de modelos de lenguaje.
- Licencia Apache 2.0: permite uso comercial, pero se recomienda verificar las obligaciones de atribución y las condiciones heredadas de Gemma 4.
- No se incluyen datos de estudiantes en el repositorio; las preguntas y respuestas de evaluación permanecen privadas del colegio.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/gtedgeai/Kenya-Schools-v5
- Sitio del autor: https://gtedge.ai
- Modelo base (Kenya Schools v3): https://huggingface.co/gtedgeai/Kenya-Schools-v3
