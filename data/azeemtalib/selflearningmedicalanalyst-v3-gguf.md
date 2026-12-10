# Azeemtalib/SelfLearningMedicalAnalyst-v3-GGUF

## Resumen

SelfLearningMedicalAnalyst-v3 es un modelo de extracción de información clínica estructurada, desarrollado por Azeemtalib en el marco de un proyecto de fin de grado (FYP 2026) de la Universidad Iqra. Se construye mediante ajuste fino con QLoRA sobre Qwen/Qwen2.5-7B-Instruct, un transformer decoder-only de 7.615.616.512 parámetros, y se distribuye en formato GGUF cuantizado. Su función concreta es convertir texto de informes de laboratorio en JSON estructurado con categorías, nombres de parámetros, resultados, unidades y rangos de referencia, sin emitir diagnósticos ni recomendaciones terapéuticas.

El modelo aborda un problema operativo acotado pero crítico en entornos hospitalarios: la transcripción manual de resultados analíticos y la inconsistencia en el procesamiento de datos de informes. En lugar de actuar como un asistente clínico general, está entrenado para una tarea de extracción fiel a la fuente, preservando los valores impresos y los términos de sensibilidad antimicrobiana de forma literal, y representando con cadenas vacías los campos ausentes en lugar de inventarlos.

Es relevante ahora porque demuestra un patrón de especialización vertical sobre modelos abiertos de tamaño medio: un Qwen2.5-7B-Instruct reajustado para una única tarea de extracción estructurada, empaquetado en GGUF para despliegue local en infraestructura hospitalaria. Conviene señalar que el repositorio no registra descargas ni interacciones, y que el modelo base aporta una ventana de contexto de 32.768 tokens nativa (ampliable a 131.072 mediante RoPE scaling), aunque el autor no documenta explícitamente el contexto efectivo tras el ajuste.

## Especificaciones técnicas

| Parámetro | Valor |
|---|---|
| Arquitectura | Transformer decoder-only (Qwen2.5), ajuste fino QLoRA |
| Parámetros totales | 7.615.616.512 |
| Parámetros activos | no disponible (no es MoE) |
| Longitud de contexto | no disponible en la model card; el modelo base Qwen2.5-7B-Instruct soporta 32.768 tokens nativos (131.072 con RoPE scaling) |
| Tipos de cuantización | GGUF (variantes concretas no especificadas en la información disponible) |
| Idiomas soportados | en (inglés) |
| Licencia | Apache 2.0 |
| Formato de pesos | GGUF (repo de 4,7 GB); no se distribuyen safetensors en este repositorio |

## Arquitectura y entrenamiento

El modelo hereda la arquitectura de Qwen2.5-7B-Instruct: un transformer decoder-only con atención por grupos de consultas (GQA), activaciones SwiGLU, normalización RMSNorm y embeddings RoPE. Sobre esta base se aplica un ajuste fino supervisado con QLoRA, técnica de adaptación de bajo rango con cuantización de 4 bits que permite reentrenar un modelo de 7.600 millones de parámetros con requisitos de memoria reducidos. El autor no documenta el número de tokens de entrenamiento, la composición del dataset, ni si se aplicaron etapas de RLHF o DPO posteriores al ajuste supervisado.

La innovación técnica declarada no reside en la arquitectura, sino en el diseño de la tarea y del comportamiento: el modelo se entrena para una extracción fiel a la fuente, con instrucciones explícitas de no diagnosticar, no asignar gravedad, no inventar valores y no recomendar tratamientos, y de preservar literalmente los términos de sensibilidad. El sistema completo del que forma parte incluye componentes separados de OCR y procesamiento de PDF/imagen, interpretación médica, reglas de criticidad, aprobación médica y gestión de retroalimentación; el modelo GGUF en sí solo acepta texto. El bucle de retroalimentación médica se describe como recogida de correcciones para reentrenamiento controlado y despliegue versionado, sin actualización automática de pesos durante la inferencia.

## Capacidades

- Extracción estructurada de parámetros: convierte informes de laboratorio en JSON con categoría, nombre del parámetro, resultado, unidad y texto de referencia.
- Extracción fiel a la fuente: preserva los resultados impresos y los términos de sensibilidad antimicrobiana de forma literal; usa cadenas vacías para unidades o referencias ausentes en lugar de inventarlas.
- Procesamiento de paneles clínicos: cubre hemograma completo (CBC), examen rutinario de orina, glucosa en sangre y HbA1c, perfil lipídico y cultivo con antibiograma, según los ejemplos de la model card.
- Manejo de hallazgos cualitativos y numéricos: extrae tanto valores numéricos con unidades como resultados cualitativos (por ejemplo, "Trace", "Present", "Sensitive"/"Resistant").
- Generación de texto conversacional: heredada del modelo base, aunque el ajuste orienta el comportamiento hacia la salida JSON.
- Soporte de tool calling / function calling: no documentado en la información disponible.
- Soporte de agentes y razonamiento multi-paso: no documentado; el diseño del modelo desaconseja explícitamente el razonamiento clínico y el diagnóstico.
- Capacidades multilingües: limitadas al inglés según la etiqueta de idioma del repositorio.
- Capacidades especiales: no se documentan modo de razonamiento, visión ni audio; el modelo no lee imágenes ni PDF directamente.

## Casos de uso

- Digitalización de informes de laboratorio en papel o PDF: tras aplicar OCR en la capa de aplicación, el modelo recibe el texto extraído y devuelve JSON estructurado con cada observación, lo que permite poblar bases de datos clínicas sin transcripción manual.
- Integración en sistemas de historia clínica electrónica: el JSON de salida (categoría, nombre, resultado, unidad, referencia) se mapea directamente a esquemas de HL7/FHIR o a tablas relacionales, reduciendo errores de captura en el flujo de laboratorio.
- Procesamiento por lotes de paneles analíticos: al cubrir CBC, bioquímica básica, perfil lipídico, orina y cultivos, el modelo puede procesar volúmenes altos de informes heterogéneos en un pipeline nocturno, con revisión médica posterior.
- Extracción de antibiogramas para vigilancia de resistencias: la preservación literal de los términos de sensibilidad permite agregar datos de cultivos y sensibilidades para programas de stewardship antimicrobiano, sin que el modelo interprete ni clasifique la resistencia.
- Alimentación de reglas de triaje clínico en la capa de aplicación: el JSON estructurado sirve de entrada a motores de reglas que comparan resultados con intervalos de referencia y marcan casos potencialmente urgentes para verificación médica, manteniendo al modelo fuera de la decisión clínica.
- Despliegue local en infraestructura hospitalaria: al distribuirse en GGUF y con licencia Apache 2.0, puede ejecutarse en servidores propios sin enviar datos de pacientes a servicios externos, lo que facilita el cumplimiento de requisitos de privacidad.
- Generación de datasets de evaluación y reentrenamiento: las correcciones revisadas por médicos sobre las salidas del modelo pueden emplearse para evaluar versiones y reentrenar de forma controlada, tal como describe el bucle de retroalimentación del proyecto.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la información disponible.

## Requisitos de hardware

- VRAM estimada para inferencia: en torno a 4-5 GB para cuantizaciones GGUF de 4 bits (Q4_K_M), 6-7 GB para 8 bits y aproximadamente 15 GB en FP16, considerando los 7.615 millones de parámetros y la sobrecarga de la ventana de contexto.
- GPU recomendadas: NVIDIA A100 o H100 para despliegues concurrentes de alta throughput; RTX 4090, RTX 3090 o RTX 4080 para servicio individual o pequeños volúmenes.
- Cabe en GPU de consumo: sí, en tarjetas con 8 GB o más de VRAM usando cuantización de 4 bits; con 12 GB se dispone de margen para contextos amplios.
- Opciones de despliegue: llama.cpp y Ollama para entornos locales; vLLM o TGI para servir el modelo base o conversiones compatibles; el repositorio está etiquetado como compatible con endpoints.
- Latencia y throughput estimados: no disponibles en la información proporcionada.

## Comparativa con modelos similares

| Modelo | Parámetros | Contexto | Especialización | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| SelfLearningMedicalAnalyst-v3 | 7,6 B | no disponible (base: 32.768) | Extracción de informes de laboratorio a JSON | Apache 2.0 | GGUF en Hugging Face |
| Qwen2.5-7B-Instruct (base) | 7,6 B | 32.768 (131.072 con RoPE scaling) | Asistente general, multilingüe | Apache 2.0 | Safetensors y GGUF |
| Modelos médicos abiertos de 7-8 B (familia general) | 7-8 B | variable | Asistencia clínica general y QA médica | variable | variable |

La comparación directa con otros extractores clínicos especializados no está disponible en la información proporcionada. Frente a su modelo base, la diferencia principal es la especialización en una tarea de extracción con salida JSON y restricciones explícitas contra el diagnóstico; frente a modelos médicos generales, la ventaja es la fidelidad a la fuente y la ausencia de interpretación clínica, a costa de renunciar a capacidades de razonamiento médico.

## Limitaciones y advertencias

- El modelo no lee imágenes ni PDF: requiere una capa previa de OCR y extracción de texto; la calidad de la salida depende de la calidad de esa transcripción.
- No es un dispositivo médico ni un sistema de diagnóstico: está diseñado para extraer datos, no para interpretarlos, asignar gravedad ni recomendar tratamientos; cualquier uso clínico requiere revisión por personal sanitario cualificado.
- Riesgo de alucinación: aunque se entrena para no inventar valores, como todo modelo generativo puede producir campos o resultados no presentes en el informe; se recomienda validación automática contra el texto de origen.
- Sesgos conocidos: no documentados en la información disponible; el entrenamiento se realizó presumiblemente sobre un conjunto limitado de formatos de informes, lo que puede reducir la generalización a laboratorios con nomenclaturas distintas.
- Limitación de idioma: solo inglés; los informes en castellano u otros idiomas no están soportados de forma declarada.
- Contexto efectivo no documentado: la model card no especifica la longitud de contexto tras el ajuste, lo que dificulta planificar informes extensos.
- Madurez y adopción: el repositorio no registra descargas ni interacciones, y el proyecto es académico (FYP 2026); no hay evidencia publicada de validación clínica independiente.
- Licencia Apache 2.0: permite uso comercial y modificación con atribución, pero no exime del cumplimiento de la normativa sanitaria aplicable (por ejemplo, RGPD y regulación de productos sanitarios) en despliegues reales.
- El bucle de retroalimentación médica no actualiza los pesos automáticamente; cualquier mejora requiere un reentrenamiento y despliegue versionado controlado.

## Enlaces

- Repositorio Hugging Face: https://huggingface.co/Azeemtalib/SelfLearningMedicalAnalyst-v3-GGUF
- Perfil del autor: https://huggingface.co/Azeemtalib
- Modelo base: https://huggingface.co/Qwen/Qwen2.5-7B-Instruct
- Licencia Apache 2.0: https://opensource.org/licenses/Apache-2.0
