# gtedgeai/Kenya-Schools-v5

## Resumen

Kenya Schools v5 es un modelo de lenguaje especializado en el apoyo educativo para el grado 9 del sistema keniano CBC (Competency-Based Curriculum) bajo las directrices del KICD. Lo desarrolla GT Edge AI mediante un ajuste fino supervisado (LoRA SFT) sobre Kenya Schools v3, que a su vez deriva de Gemma 4 con 12B parámetros. El modelo está post-entrenado para actuar como agente escolar: tutores de asignaturas (Matemáticas, Inglés, Francés, Pre-Technical Studies, Humanidades), un coach de descubrimiento y un orientador de carrera.

El modelo se distribuye exclusivamente en formato GGUF cuantizado Q4_K_M con matriz de importancia (imatrix), generado con llama.cpp, y está pensado para ejecutarse en local mediante Ollama o llama.cpp. El repositorio ocupa 7,4 GB y el modelo declara 11.907.350.576 parámetros totales. La licencia es Apache 2.0, heredada de Gemma 4.

Es relevante porque ejemplifica un caso de ajuste fino muy verticalizado sobre un modelo base abierto, con un protocolo de evaluación explícito (33 preguntas reservadas, juez automático y checklist de revisor) y una mejora documentada frente a su versión anterior. No se trata de un modelo generalista, sino de un agente conversacional con reglas de formato estrictas para el contexto escolar keniano.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer (Gemma 4 12B, segun la model card) |
| Parametros totales | 11.907.350.576 |
| Parametros activos | No aplica (no es MoE) |
| Longitud de contexto | no disponible |
| Tipos de cuantizacion | Q4_K_M (imatrix); el repositorio solo incluye el GGUF Q4_K_M |
| Idiomas soportados | Ingles (en), suajili (sw), frances (fr) |
| Licencia | Apache 2.0 |
| Formato de pesos | GGUF (llama.cpp), con Modelfile para Ollama |

## Arquitectura y entrenamiento

El modelo parte de Kenya Schools v3 (ya fusionado), que a su vez se basa en Gemma 4 de 12B parámetros. Sobre esa base se aplicó un ajuste fino supervisado con LoRA de rango 32, 2 épocas y tasa de aprendizaje 5e-5, usando Unsloth sobre una NVIDIA DGX Spark (GB10). Se seleccionó el mejor checkpoint por pérdida de validación y se fusionó en los pesos finales.

El conjunto de datos de entrenamiento se construyó a partir de respuestas de referencia generadas por gpt-oss 120B para los prompts de agente actualizados del centro escolar. Cada respuesta pasó por comprobaciones de reglas y un juez antes de usarse: 167 de 209 prompts fueron aceptados. El dataset final contiene 165 filas nuevas más 160 ejemplos de repetición (replay) de versiones anteriores para preservar el suajili y otras habilidades, sumando 325 filas de entrenamiento y 22 de validación. Las 33 preguntas de evaluación reservadas nunca se usaron para entrenar. La cuantización se realizó con llama.cpp usando una matriz de importancia.

## Capacidades

- Generación de texto conversacional orientada a tutoría escolar en inglés, suajili y francés.
- Tutoría de asignaturas concretas: Matemáticas, Inglés, Francés, Pre-Technical Studies y Humanidades.
- Role-play de agentes específicos: tutor de asignatura, coach de descubrimiento y orientador de carrera.
- Cumplimiento de reglas de formato: una pregunta por turno, números y fechas en texto plano, ecuaciones y fracciones en LaTeX.
- Soporte multilingüe limitado a los tres idiomas declarados (en, sw, fr).
- Capacidad de razonamiento multi-turno dentro de una conversación de tutoría.
- Soporte de tool calling / function calling: no disponible en la información proporcionada.
- Modo de razonamiento explícito (thinking mode): no disponible en la información proporcionada.
- Capacidades de visión o audio: no disponibles.

## Casos de uso

- Tutoría de Matemáticas de grado 9: el modelo puede resolver y explicar ejercicios paso a paso, manteniendo ecuaciones y fracciones en LaTeX y los números en texto plano, lo que encaja con las reglas de formato del centro.
- Apoyo en Inglés y Francés: conversaciones de práctica con corrección de gramática y vocabulario; la model card documenta un fallo de concordancia verbal en francés como debilidad residual, por lo que conviene revisión docente.
- Pre-Technical Studies: el modelo fue entrenado con prompts de agente escritos por GT Edge (no por el centro) y en la evaluación respondió correctamente las 4 preguntas de esta materia frente a 3 de v3.
- Orientación de carrera: el agente Career Discovery & Pathway Guidance Coach puede guiar al estudiante en la exploración de itinerarios académicos y profesionales dentro del marco CBC.
- Coach de descubrimiento: sesiones guiadas de preguntas para fomentar el aprendizaje autónomo, respetando la regla de una pregunta por turno.
- Despliegue local en aulas con hardware modesto: al ser un GGUF Q4_K_M de 7,4 GB, puede ejecutarse con Ollama mediante `ollama run hf.co/gtedgeai/Kenya-Schools-v5:Q4_K_M`, sin depender de servicios en la nube.
- Evaluación interna de agentes educativos: el protocolo de 33 preguntas reservadas con juez automático y checklist sirve como plantilla para validar actualizaciones de prompts en producción.

## Benchmarks y rendimiento

La model card reporta una comparación directa entre v3 y v5 sobre 33 preguntas reservadas, con juez gpt-oss 120B y checklist de revisor:

| Metrica | Kenya Schools v3 Q4_K_M | Kenya Schools v5 Q4_K_M |
|---|---|---|
| Rule checks clean | 93,9% | 93,9% |
| Reviewer checklist clean | 87,9% | 93,9% |
| Correct | 90,9% | 97,0% |
| Quality (0-100) | 87,0 | 89,9 |

No se han publicado resultados de benchmarks estándar (MMLU, HumanEval, GSM8K) en la información disponible. Con solo 33 preguntas, cada pregunta equivale a unos 3 puntos, por lo que las diferencias pequeñas deben interpretarse con cautela.

## Requisitos de hardware

- VRAM estimada para inferencia: el archivo Q4_K_M ocupa 7,4 GB, por lo que se necesitan aproximadamente 8-9 GB de VRAM para cargarlo completo en GPU, o menos si se usa descarga parcial a CPU.
- GPU recomendadas: cualquier GPU con 8 GB o más de VRAM para el Q4_K_M; para mayor velocidad, A100 o H100. El entrenamiento se realizó en una NVIDIA DGX Spark (GB10).
- Cabe en GPU de consumo: sí, en tarjetas con 8 GB o más (por ejemplo, RTX 3060 Ti, RTX 4060 Ti, RTX 4070 en adelante), siempre que se use el Q4_K_M.
- Opciones de despliegue: Ollama (vía `ollama run hf.co/gtedgeai/Kenya-Schools-v5:Q4_K_M` o con el Modelfile incluido), llama.cpp. Otros motores como vLLM o TGI no están documentados para este GGUF en la información disponible.
- Latencia y throughput: no disponibles.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Licencia | Formato | Notas |
|---|---|---|---|---|---|
| Kenya Schools v5 | 11,9B | no disponible | Apache 2.0 | GGUF Q4_K_M | Especializado en grado 9 CBC de Kenia; 97% de correccion en 33 preguntas reservadas |
| Kenya Schools v3 | no disponible | no disponible | Apache 2.0 | GGUF | Versión anterior; 90,9% de correccion en el mismo conjunto |
| Gemma 4 12B (base) | 12B | no disponible | Apache 2.0 | safetensors, GGUF | Modelo generalista del que deriva; sin ajuste para agentes escolares |

No se dispone de comparaciones con otros modelos educativos en la información proporcionada.

## Limitaciones y advertencias

- Diseñado exclusivamente para el apoyo al aprendizaje de grado 9 en Kenia; su uso fuera de ese contexto puede dar respuestas poco adecuadas.
- Las respuestas pueden contener errores; la model card recomienda revisión docente para contenidos importantes.
- Los prompts de agente de Pre-Technical Studies y Humanidades fueron escritos por GT Edge AI, no por el centro escolar, lo que puede introducir desviaciones respecto a las expectativas pedagógicas oficiales.
- Debilidades residuales documentadas: un fallo de concordancia verbal en francés y un turno de coach que formuló más de una pregunta.
- La evaluación se basa en solo 33 preguntas, muestra pequeña que limita la significación estadística de las diferencias.
- Idiomas limitados a inglés, suajili y francés; no se declara soporte para otras lenguas.
- Licencia Apache 2.0 permite uso comercial, pero hereda las condiciones de Gemma 4; conviene revisar los términos de la licencia base.
- No se incluyen datos de estudiantes en el repositorio ni se usaron para construir los archivos, según el autor.
- Longitud de contexto no documentada; no se debe asumir una ventana larga para conversaciones extensas sin verificación.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/gtedgeai/Kenya-Schools-v5
- Modelo base: https://huggingface.co/gtedgeai/Kenya-Schools-v3
- Sitio del autor: https://gtedge.ai
- Repositorio de llama.cpp (mencionado para cuantización): https://github.com/ggerganov/llama.cpp
- Unsloth (herramienta de ajuste fino): https://github.com/unslothai/unsloth
