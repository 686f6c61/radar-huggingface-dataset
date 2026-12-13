# Matycaba2016/Reinforcement-Learning-Domain-Adaptation

## Resumen

El repositorio `Matycaba2016/Reinforcement-Learning-Domain-Adaptation` (ADRL) es una colección de adaptaciones de un modelo base no especificado, orientadas al dominio biomédico. Lo publica el usuario Matycaba2016 y no se trata de un modelo único, sino de un contenedor de checkpoints organizados en dos familias: ajuste supervisado (SFT) sobre distintas proporciones de un dataset combinado (HealthCareMagic + iCliniq) y optimización de política con GRPO (Group Relative Policy Optimization) sobre esas bases SFT, con variantes que incorporan rúbricas atómicas, jueces por código y recompensas híbridas o asimétricas.

El interés del repositorio es metodológico más que de producto: documenta una progresión de experimentos de adaptación de dominio en el ámbito clínico, desde SFT con fracciones crecientes de datos (70 %, 80 %, 90 %, 100 %) hasta refinamiento con RL sobre criterios clínicos. El tamaño del repositorio (87,6 GB) sugiere pesos de un modelo de escala media-grande, pero la model card no declara arquitectura, número de parámetros, longitud de contexto ni licencia.

La información pública es muy escasa: cero descargas, cero likes, sin pipeline declarado, sin idiomas y sin licencia. Cualquier evaluación de producción debe partir de la verificación directa de los pesos y de la model card del modelo base, que no se identifica en el texto disponible.

## Especificaciones técnicas

| Parámetro | Valor |
|---|---|
| Arquitectura | no disponible |
| Parámetros totales | no disponible |
| Parámetros activos | no disponible (no se indica que sea MoE) |
| Longitud de contexto | no disponible |
| Tipos de cuantización | no disponible (repo en safetensors; se desconoce si hay GGUF) |
| Idiomas soportados | no disponible |
| Licencia | no disponible |
| Formato de pesos | safetensors |

## Arquitectura y entrenamiento

La model card no describe la arquitectura del modelo base. El repositorio se organiza como un conjunto de adaptaciones: por un lado, checkpoints SFT entrenados sobre el 70 %, 80 % y 90 % del dataset combinado HealthCareMagic + iCliniq (el 100 % figura como "en progreso"), y por otro, checkpoints GRPO derivados de esas bases. Entre las variantes GRPO se documentan Scaffold-Fade (checkpoint 5712) con rúbricas atómicas, V19 con juez por código (checkpoint 2450), V20 con recompensa híbrida y desvanecimiento de entidades (checkpoint 2500), V22 con razonamiento clínico y recompensa asimétrica (checkpoint 2000), V23 con base SFT-90 y fade suave (checkpoint 2000), y V24 y V25 como versiones activas de pensamiento clínico autónomo y consulta directa autónoma.

No se especifican el número de tokens de entrenamiento, la composición detallada del dataset, la existencia de RLHF/DPO, ni innovaciones de inferencia (decodificación especulativa, atención lineal, etc.). La técnica destacable declarada es el uso de GRPO con rúbricas y recompensas diseñadas para el dominio clínico, un enfoque de RL verificable que no requiere un modelo recompensador separado. El tamaño del repositorio (87,6 GB) es compatible con múltiples checkpoints de un modelo de varios miles de millones de parámetros en precisión alta, pero es una inferencia, no un dato confirmado.

## Capacidades

- Generación de texto en el dominio biomédico y clínico, orientada a consulta médica y razonamiento clínico.
- Razonamiento clínico multi-paso en las variantes GRPO (V22, V24, V25), según la nomenclatura del autor.
- Ajuste por instrucciones mediante SFT sobre diálogos médicos (HealthCareMagic, iCliniq).
- Refinamiento por refuerzo con GRPO y rúbricas atómicas, con jueces por código y recompensas híbridas.
- Soporte de tool calling / function calling: no disponible.
- Soporte de agentes: no disponible.
- Capacidades multilingües: no disponible; los datasets citados son predominantemente en inglés.
- Capacidades especiales (visión, audio, thinking mode): no disponible.

## Casos de uso

- Asistencia a la anamnesis clínica: usar los checkpoints SFT para generar preguntas de seguimiento y resúmenes de historial a partir de diálogos médico-paciente, aprovechando el ajuste sobre HealthCareMagic e iCliniq.
- Triaje conversacional: desplegar una variante GRPO con razonamiento clínico (V22 o V24) para clasificar la urgencia de una consulta y justificar la decisión con un razonamiento explícito.
- Generación de borradores de notas clínicas: emplear SFT-90 como base para transformar transcripciones en notas estructuradas, con revisión humana obligatoria.
- Investigación en RL para dominios especializados: reutilizar los checkpoints GRPO y las rúbricas descritas para reproducir experimentos de optimización de política con recompensas verificables.
- Evaluación comparativa de estrategias de adaptación: comparar SFT-70, SFT-80 y SFT-90 para medir el efecto de la fracción de datos en la calidad de las respuestas clínicas.
- Educación médica simulada: usar V25 (consulta directa autónoma) para generar casos clínicos y respuestas de referencia en entornos formativos, siempre con supervisión docente.
- Benchmarking de jueces automáticos: aprovechar la variante V19 con juez por código para estudiar la fiabilidad de evaluaciones automáticas en texto clínico.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la información disponible.

## Requisitos de hardware

- VRAM estimada para inferencia: no disponible; depende del modelo base, que no se identifica. El repositorio de 87,6 GB sugiere pesos de gran tamaño, probablemente no aptos para GPU de consumo en precisión completa.
- GPU recomendadas: no disponible. Para un modelo de esa magnitud serían necesarias GPU de centro de datos (A100, H100) o múltiples GPU, pero es una estimación sin confirmar.
- Compatibilidad con GPU de consumo: no confirmada; requeriría cuantización a 4-8 bits y verificar primero el tamaño real del checkpoint.
- Opciones de despliegue: no documentadas. Al estar en safetensors, sería compatible con vLLM o TGI si la arquitectura es transformer estándar, y con llama.cpp/Ollama solo si se generan conversiones GGUF.
- Latencia y throughput: no disponibles.

## Comparativa con modelos similares

No disponible. La model card no identifica el modelo base ni ofrece métricas que permitan una comparación rigurosa con alternativas de la misma categoría.

## Limitaciones y advertencias

- Licencia no declarada: no se puede asumir uso comercial; es imprescindible contactar con el autor y verificar la licencia del modelo base.
- Ausencia total de benchmarks: no hay evidencia publicada de calidad clínica ni de seguridad.
- Riesgo elevado de alucinación en contenido médico: cualquier uso en salud exige revisión por profesionales y no debe sustituir el juicio clínico.
- Sesgos desconocidos: los datasets HealthCareMagic e iCliniq tienen sesgos demográficos y lingüísticos no documentados.
- Idiomas no declarados: probablemente limitado al inglés de los datasets, sin garantías para castellano.
- Repositorio experimental con múltiples checkpoints y versiones activas: la API y los pesos pueden cambiar sin aviso; fijar un commit concreto para reproducibilidad.
- Cero descargas y cero likes: sin validación por la comunidad; tratar los pesos como no auditados.
- La model card está en castellano pero no aporta ficha técnica del modelo base (arquitectura, parámetros, contexto), lo que impide planificar el despliegue.

## Enlaces

- Hugging Face: https://huggingface.co/Matycaba2016/Reinforcement-Learning-Domain-Adaptation
- No se han encontrado otros enlaces (papers, blogs, repos, demos) en la información disponible.
