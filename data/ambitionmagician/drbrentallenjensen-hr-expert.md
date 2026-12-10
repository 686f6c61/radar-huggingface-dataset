# ambitionmagician/drbrentallenjensen-hr-expert

## Resumen

HR Expert es un ajuste fino (fine-tuning) de tipo LoRA sobre el modelo base SmolLM2-1.7B de HuggingFaceTB, publicado por el autor independiente ambitionmagician bajo la marca "Radical Blueprinting Research" y atribuido a Dr. Brent Allen Jensen. El modelo está especializado en responder preguntas de recursos humanos de ámbito federal estadounidense: normativa FLSA sobre salarios y horas extra, permisos FMLA, discriminación laboral (Title VII, ADA, ADEA), administración retributiva federal y derechos de seguridad en el trabajo, todo ello a partir de fuentes gubernamentales de dominio público (OPM, DOL, EEOC, OSHA).

Se trata de un modelo pequeño (1.711.376.384 parámetros, es decir, aproximadamente 1,7 mil millones) que se distribuye exclusivamente como fichero GGUF cuantizado en Q4_K_M con un tamaño de repositorio de 1,1 GB. Su relevancia es limitada y muy específica: no compite en capacidades generales con modelos de su tamaño, sino que busca mejorar la precisión en un nicho normativo concreto mediante un ajuste fino sobre un conjunto de datos muy reducido.

El propio autor presenta el modelo como una demostración de un "kit" comercial más amplio disponible en Gumroad, que incluye la biblioteca de fuentes federales, un ejecutor de preguntas y respuestas offline y el registro completo del examen de evaluación. La model card no declara licencia, idiomas soportados ni pipeline de Hugging Face.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer decoder-only (heredada de SmolLM2-1.7B); no se detalla en la model card |
| Parametros totales | 1.711.376.384 (aproximadamente 1,7 B) |
| Parametros activos | No aplica (no es MoE) |
| Longitud de contexto | No disponible (no declarada en la model card; la del base SmolLM2-1.7B no se confirma en la informacion proporcionada) |
| Tipos de cuantizacion | Q4_K_M (GGUF); no se documentan otras variantes |
| Idiomas soportados | No disponible (la model card solo menciona fuentes en ingles estadounidense) |
| Licencia | No disponible |
| Formato de pesos | GGUF (1,1 GB, Q4_K_M) |

## Arquitectura y entrenamiento

El modelo parte de SmolLM2-1.7B, un transformer decoder-only de aproximadamente 1,7 mil millones de parámetros. Sobre esa base se aplicó un ajuste fino con LoRA de rango 8 (r8) que posteriormente se fusionó en los pesos del modelo base. El conjunto de entrenamiento consistió en 384 filas de pares pregunta/respuesta extraídas de fuentes federales de dominio público (DOL, EEOC, OPM, OSHA), con exclusión por construcción de los temas reservados para el examen de evaluación (holdout).

No se documentan en la información disponible ni el número de tokens de entrenamiento, ni la composición detallada del dataset, ni si hubo fases de RLHF o DPO. Tampoco se especifican innovaciones técnicas adicionales (decodificación especulativa, atención lineal, etc.). El proceso de evaluación descrito utiliza decodificación greedy y una métrica de F1 sobre conjuntos de tokens (token-set F1) frente a un umbral de superación preestablecido de +0,05.

## Capacidades

- Generación de texto y respuesta a preguntas de tipo instructivo, siguiendo el formato `Instruction: <pregunta>` / `Response:`.
- Respuestas sobre normativa laboral federal estadounidense: FLSA (salarios y horas extra), FMLA (permisos), Title VII, ADA y ADEA (discriminación), administración retributiva federal y derechos de seguridad en el trabajo.
- Especialización de nicho derivada de fuentes OPM, DOL, EEOC y OSHA.
- No se documenta soporte de tool calling ni function calling.
- No se documenta soporte de agentes ni razonamiento multi-paso.
- Capacidades multilingües: no disponibles; la model card solo referencia fuentes en inglés.
- No se documentan capacidades especiales (modo thinking, visión, audio).

## Casos de uso

- Consulta rápida de normativa FLSA: un usuario puede preguntar por el tratamiento de horas extra o la clasificación de empleados exentos y obtener una respuesta anclada en textos del DOL, útil como primer punto de orientación antes de acudir al departamento de RR. HH.
- Orientación sobre permisos FMLA: el modelo puede responder preguntas sobre elegibilidad y duración de permisos, sirviendo como herramienta de formación interna para equipos de RR. HH.
- Formación y divulgación en materia de discriminación laboral: permite generar explicaciones introductorias sobre Title VII, ADA y ADEA para materiales de onboarding, con la advertencia de que no sustituye asesoramiento legal.
- Soporte a la preparación de exámenes de certificación en RR. HH federal: dado que el autor lo evaluó con un examen reservado de 96 preguntas, puede emplearse como banco de práctica.
- Asistente offline en entornos con requisitos de privacidad: al distribuirse como GGUF de 1,1 GB, puede ejecutarse localmente sin conexión mediante Ollama, lo que facilita su uso en entornos donde no se permite enviar datos a servicios en la nube.
- Prototipado y demostración de ajustes finos de nicho: sirve como ejemplo reproducible de cómo un LoRA de rango 8 sobre un modelo de 1,7 B puede mejorar una métrica concreta en un dominio acotado.

## Benchmarks y rendimiento

La model card reporta una única evaluación: 96 preguntas reservadas de RR. HH federal, con decodificación greedy y métrica token-set F1.

| Modelo | F1 medio |
|---|---|
| Base (SmolLM2-1.7B) | 0,3222 |
| HR Expert (checkpoint-125) | 0,4187 |

La mejora es de +0,0964 frente al modelo base, por encima del umbral preestablecido de +0,05. No se han publicado resultados de benchmarks estándar (MMLU, HumanEval, GSM8K u otros) en la información disponible.

## Requisitos de hardware

- VRAM estimada para inferencia: en torno a 1,5-2 GB con la cuantización Q4_K_M distribuida (1,1 GB de pesos más overhead de contexto y runtime).
- GPU recomendadas: cualquier GPU consumer con al menos 4 GB de VRAM; también puede ejecutarse en CPU.
- Cabe en GPU consumer: sí, en modelos como RTX 3060, RTX 4060, RTX 4090 o integradas con suficiente memoria compartida.
- Opciones de despliegue: Ollama (el autor documenta `ollama run ambitionmagician/drbrentallenjensen-hr-expert`), llama.cpp y otros runtimes compatibles con GGUF. El tag `endpoints_compatible` sugiere compatibilidad con endpoints de Hugging Face.
- Latencia y throughput estimados: no disponibles.

## Comparativa con modelos similares

| Modelo | Parámetros | Contexto | Especialización | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| HR Expert (este modelo) | 1,7 B | No disponible | RR. HH. federal EE. UU. | No disponible | GGUF en Hugging Face |
| SmolLM2-1.7B (base) | 1,7 B | No disponible en esta ficha | Generalista | No disponible en esta ficha | Hugging Face |
| Modelos instruct generalistas de ~1-2 B | ~1-2 B | Variable | Generalista | Variable | Hugging Face |

No se dispone de datos de benchmarks comparativos frente a alternativas especializadas en RR. HH., por lo que la comparación cuantitativa con modelos de la misma categoría no está disponible.

## Limitaciones y advertencias

- El propio autor advierte de que es una herramienta de orientación y no asesoramiento legal ni sustituto del departamento de RR. HH. o de un abogado.
- Solo cubre fuentes federales estadounidenses: quedan fuera las políticas específicas de cada agencia, la legislación estatal, los convenios colectivos y los cambios regulatorios posteriores.
- El entrenamiento se basa en solo 384 filas, lo que limita la cobertura y aumenta el riesgo de respuestas incompletas o desactualizadas.
- Riesgo de alucinación inherente a un modelo de 1,7 B ajustado con un dataset reducido; las respuestas deben verificarse contra la normativa vigente del DOL, EEOC u OPM.
- No se declara licencia, lo que impide determinar si el uso comercial está permitido.
- No se declaran idiomas soportados; se asume inglés por las fuentes, pero no está confirmado.
- El modelo se presenta como demostración de un producto comercial en Gumroad, lo que puede implicar que la versión pública esté deliberadamente limitada.
- Sesgos conocidos: no documentados en la información disponible.

## Enlaces

- Hugging Face: https://huggingface.co/ambitionmagician/drbrentallenjensen-hr-expert
- Kit completo en Gumroad: https://drbrentallenjensen.gumroad.com/l/srksvu
- Modelo base SmolLM2-1.7B: no se proporciona enlace directo en la información disponible (referencia: HuggingFaceTB/SmolLM2-1.7B)
