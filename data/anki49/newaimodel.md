# anki49/newaimodel

## Resumen

`anki49/newaimodel` es un repositorio de Hugging Face que agrupa tres transformadores decoder-only entrenados desde inicialización aleatoria, sin pesos preentrenados ni código de modelo de Hugging Face. Cada uno está especializado en una única tarea: CodeForge para generación y refactorización de código (~74M parámetros), PentestLab para trabajo de pentesting autorizado (~17M parámetros) y DebugMind para diagnóstico de errores y tracebacks (~37M parámetros). La propuesta central es la de "especialistas de tamano reducido" que responden mediante un flujo de razonamiento explícito (suposiciones, solución, verificación) en lugar de texto libre.

La arquitectura incorpora técnicas de eficiencia habituales en modelos mayores pero aplicadas a escalas muy pequenas: GQA con 10 cabezas de consulta compartiendo 2 cabezas KV, atención híbrida de ventana deslizante con capas globales cada cuatro o cinco capas, QK-norm, embeddings atados y decodificación con caché KV. El vocabulario y el contexto varían por especialista, desde 12.288 tokens de vocabulario y 1.024 de contexto en PentestLab hasta 32.768 y 2.048 en CodeForge.

Es relevante ahora porque ejemplifica una corriente de modelos especialistas entrenados de cero, con control total del pipeline de datos (incluida sincronización con datasets vivos alojados en Hugging Face) y con un énfasis explícito en la trazabilidad de las suposiciones. No obstante, el repositorio no publica resultados de benchmarks ni información sobre licencia, idiomas o pipeline, por lo que su evaluación práctica queda pendiente de validación independiente.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer decoder-only con GQA, atención híbrida de ventana deslizante, QK-norm y embeddings atados |
| Parametros totales | CodeForge ~74M; PentestLab ~17M; DebugMind ~37M |
| Parametros activos | no disponible (no es MoE) |
| Longitud de contexto | CodeForge 2048; PentestLab 1024; DebugMind 1536 |
| Tipos de cuantizacion | Exportación Int8 (checkpoint ~4 veces menor); no se detallan otros formatos |
| Idiomas soportados | no disponible |
| Licencia | no disponible |
| Formato de pesos | no disponible (se menciona exportación Int8 mediante `scripts/export_int8.py`) |

## Arquitectura y entrenamiento

Los tres modelos son transformadores decoder-only con atención causal. La versión v2 reduce el tamano respecto a la v1 (CodeForge pasa de 110M a ~74M, PentestLab de 34M a ~17M, DebugMind de 67M a ~37M) manteniendo o mejorando la eficacia por parámetro. Las capas y dimensiones concretas son: CodeForge 12 capas × 640 de dimensión × 10 cabezas de consulta / 2 KV; PentestLab 8 × 384 × 6/2; DebugMind 10 × 512 × 8/2. El vocabulario es de 32.768, 12.288 y 16.384 tokens respectivamente, entrenado con BPE desde cero sobre texto de dominio.

El entrenamiento sigue cuatro etapas: tokenizador BPE específico de dominio, preentrenamiento de lenguaje causal, SFT con system prompt bloqueado y respuestas envueltas en el flujo estructurado (con pérdida calculada solo sobre la respuesta) y evaluación mediante perplejidad de validación y un rubric de sondas especialistas. No se especifica el número de tokens de entrenamiento ni si hubo RLHF o DPO. Los datos provienen de datasets públicos (Magicoder-OSS-Instruct-75K, CodeAlpaca-20k, code_contests, MMLU `computer_security`) combinados con un dataset vivo que el usuario puede alojar en Hugging Face y que se pondera ×4, además de currículos sintéticos generados, incluida inyección de bugs con tracebacks sintéticos para DebugMind. La inferencia aplica una comprobación de guardarraíl que rechaza consultas fuera de dominio y redirige, y genera sección a sección hasta la etiqueta de fin de turno.

## Capacidades

- Generación de código, explicación y refactorización (CodeForge), con flujo Assumptions → Code → Check.
- Diagnóstico de errores y tracebacks con causa raíz, parche y verificación (DebugMind), flujo Error → Cause → Assumptions → Fix → Verify.
- Tareas de pentesting autorizado: enumeración, triaje, reporte y hardening (PentestLab), con sección de alcance y autorización obligatoria.
- Razonamiento estructurado por secciones con supuestos explícitos en lugar de texto libre.
- Guardarraíl de dominio: rechazo y redirección de consultas fuera de la especialidad.
- Soporte de tool calling / function calling: no disponible.
- Soporte de agentes y razonamiento multi-paso: no disponible como capacidad declarada.
- Capacidades multilingües: no disponible.
- Capacidades especiales: decodificación con caché KV, exportación Int8, sincronización con datasets vivos de Hugging Face; sin visión ni audio.

## Casos de uso

- Asistencia de refactorización en entornos de desarrollo: CodeForge puede recibir un fragmento de hasta 2.048 tokens y devolver una versión reescrita con supuestos declarados sobre el lenguaje y las dependencias, útil para revisiones de código automatizadas en pipelines de integración continua.
- Explicación de código heredado: el flujo Assumptions → Code → Check obliga a explicitar la versión del lenguaje y el contexto de ejecución, lo que reduce interpretaciones erróneas en documentación técnica generada.
- Triaje de errores en producción: DebugMind toma un traceback real y produce causa, supuestos, parche y verificación, adecuado para enrutar incidencias desde un sistema de tickets hacia un primer diagnóstico automático.
- Formación en ciberseguridad en laboratorios autorizados: PentestLab estructura hallazgos con alcance, evidencia a registrar y remediación, útil en entornos de práctica con reglas de enfrentamiento definidas.
- Generación de informes de auditoría: el flujo Scope → Finding → Next steps → Evidence → Remediation encaja con plantillas de reporte de pentesting, siempre que la autorización se declare en la entrada.
- Creación de currículos de entrenamiento personalizados: el pipeline permite subir un dataset propio a Hugging Face y reentrenar cada especialista con ponderación ×4 sobre los datos del usuario, útil para adaptar los modelos a un dominio interno concreto.
- Despliegue en entornos con recursos muy limitados: con 17M a 74M de parámetros y exportación Int8, los modelos pueden ejecutarse en CPU o en GPU de gama baja para tareas acotadas de asistencia.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible. La model card solo menciona evaluación mediante perplejidad de validación y un rubric de sondas especialistas, sin cifras concretas.

## Requisitos de hardware

- VRAM estimada para inferencia: no disponible de forma oficial; por tamano, CodeForge (~74M parámetros) en fp32 ocuparía del orden de 300 MB y en Int8 alrededor de 75 MB, PentestLab (~17M) en Int8 unos 17 MB y DebugMind (~37M) en Int8 unos 37 MB, sin contar caché KV ni overhead del runtime.
- GPU recomendadas: no disponible; por escala, cualquier GPU consumer moderna (RTX 3060 o superior) es sobrada, y probablemente también CPU.
- Cabe en GPU consumer: sí, con margen amplio dado el tamano.
- Opciones de despliegue: no se especifican integraciones con vLLM, llama.cpp, Ollama o TGI; el repositorio menciona scripts propios de exportación Int8 e inferencia.
- Latencia y throughput estimados: no disponible.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Enfoque | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| anki49/newaimodel (CodeForge) | ~74M | 2048 | Especialista en código, entrenado desde cero | no disponible | Hugging Face |
| anki49/newaimodel (DebugMind) | ~37M | 1536 | Especialista en depuración | no disponible | Hugging Face |
| anki49/newaimodel (PentestLab) | ~17M | 1024 | Especialista en pentesting autorizado | no disponible | Hugging Face |

No se dispone de datos de benchmarks ni de modelos comparables verificables en la informacion proporcionada para establecer una comparación cuantitativa con alternativas de la misma categoría.

## Limitaciones y advertencias

- Ausencia total de benchmarks publicados: no hay evidencia cuantitativa de calidad frente a alternativas.
- Licencia no especificada: no puede confirmarse el uso comercial ni las condiciones de redistribución.
- Idiomas no declarados: se desconoce si el entrenamiento cubre castellano u otros idiomas distintos del inglés técnico.
- Ventanas de contexto muy cortas (1.024 a 2.048 tokens): insuficientes para archivos grandes o conversaciones multi-turno extensas.
- Riesgo de alucinación mitigado solo parcialmente por el flujo de supuestos explícitos; no hay garantía de corrección en código o diagnósticos.
- PentestLab está restringido a trabajo autorizado y su sección de alcance debe declarar autorización; su uso fuera de ese marco es responsabilidad del operador.
- El repositorio tiene cero descargas y cero likes en el momento de la consulta, lo que sugiere ausencia de validación por la comunidad.
- La model card describe un pipeline de entrenamiento y scripts, pero no confirma que los pesos finales estén publicados ni en qué formato.
- Sesgos conocidos: no disponible.

## Enlaces

- Repositorio en Hugging Face: https://huggingface.co/anki49/newaimodel
- Dataset Magicoder-OSS-Instruct-75K: https://huggingface.co/datasets/ise-uiuc/Magicoder-OSS-Instruct-75K
- Dataset CodeAlpaca-20k: https://huggingface.co/datasets/sahil2801/CodeAlpaca-20k
- Dataset code_contests: https://huggingface.co/datasets/deepmind/code_contests
- Dataset MMLU: https://huggingface.co/datasets/cais/mmlu
- Creación de dataset en Hugging Face: https://huggingface.co/new-dataset
