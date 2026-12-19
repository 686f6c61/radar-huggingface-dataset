# anki49/newaimodel

## Resumen

`anki49/newaimodel` es el repositorio de Hugging Face donde el autor (anki49) publica una familia de tres transformadores decoder-only entrenados desde inicialización aleatoria, sin pesos preentrenados ni código de modelo de Hugging Face. Cada modelo está especializado en una única tarea: CodeForge APEX-1 (generación, explicación y refactorización de código con completado FIM, ~37M parámetros, contexto de 8192 tokens), PentestLab (pentesting autorizado: enumeración, triaje, informes y hardening, ~17M parámetros, contexto de 1024) y DebugMind (depuración de errores y tracebacks con propuesta de corrección, ~37M parámetros, contexto de 1536).

La propuesta técnica se apoya en una arquitectura v2 más eficiente por parámetro que la v1: atención con GQA (cabezas query compartiendo cabezas KV), atención híbrida con ventana deslizante y capas globales periódicas, QK-norm, embeddings atados, decodificación con caché KV y exportación en int8. Además, el autor introduce TwinShare-Lite en la variante de código, que factoriza el embedding/head atado con un cuello de botella de rango 256 y comparte núcleos de capas adyacentes con adaptadores de rango 16, manteniendo vocabulario de 32k y 16 capas con ~36M parámetros almacenados.

El rasgo diferencial es el flujo de razonamiento explícito: todos los modelos se entrenan y responden con una estructura fija (supuestos, solución y verificación) y un system prompt bloqueado que el usuario no puede sobrescribir, con un guardrail que rechaza consultas fuera de dominio. Es relevante ahora porque demuestra que modelos de decenas de millones de parámetros, entrenados desde cero y con datos de dominio, pueden ofrecer respuestas estructuradas y auditables en nichos concretos, con coste de entrenamiento e inferencia muy bajo.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer decoder-only con GQA, atención híbrida (ventana deslizante local + capas globales cada 4.ª/5.ª capa), QK-norm, V-norm (coding), embeddings atados, RoPE (theta 100k en coding), logit softcap 30 (coding), residual-scaled init |
| Parametros totales | CodeForge APEX-1: ~37M; PentestLab: ~17M; DebugMind: ~37M |
| Parametros activos | No aplica (no es MoE) |
| Longitud de contexto | CodeForge APEX-1: 8192 (entrenamiento escalonado 2k→8k); PentestLab: 1024; DebugMind: 1536 |
| Tipos de cuantizacion | Exportación int8 (checkpoint ~4× menor, carga transparente en inferencia); no se detallan otros formatos |
| Idiomas soportados | No disponible (el tokenizador BPE se entrena desde cero solo con texto de dominio; no se especifican idiomas) |
| Licencia | No disponible |
| Formato de pesos | No disponible (se menciona exportación int8 mediante `scripts/export_int8.py`; no se confirma safetensors ni GGUF) |

Detalles de configuración por modelo:

| Modelo | Tarea | Capas × d_model × cabezas/KV | Vocabulario | Temperatura |
|---|---|---|---|---|
| CodeForge APEX-1 | coding | 16 × 512 × 8/2 | 32.768 | 0.2 |
| PentestLab | pentest | 8 × 384 × 6/2 | 12.288 | 0.3 |
| DebugMind | debug | 10 × 512 × 8/2 | 16.384 | 0.1 |

## Arquitectura y entrenamiento

Los tres modelos son transformadores decoder-only construidos desde inicialización aleatoria, sin pesos preentrenados. La arquitectura v2 incorpora GQA (las cabezas query comparten cabezas KV, con ~60 % menos parámetros de atención y una caché KV 5× menor), atención híbrida con ventana deslizante local de 384–512 tokens y capas globales cada 4.ª o 5.ª capa, QK-norm con RMSNorm sobre Q y K para estabilizar los logits de atención y permitir un LR de preentrenamiento ~15 % mayor, embeddings atados (la cabeza de salida reutiliza la matriz de embedding) y decodificación con caché KV. En la variante de código, TwinShare-Lite factoriza el embedding/head atado con un cuello de botella de rango 256 (sustituyendo una matriz de 21M de parámetros) y comparte pesos entre capas adyacentes con adaptadores de rango 16 por capa compartida, logrando vocabulario de 32k, anchura y profundidad completas con ~36M parámetros almacenados frente a 74M en v1.

El entrenamiento sigue un flujo de cuatro etapas: Stage 0, tokenizador BPE entrenado desde cero solo con texto de dominio; Stage 1, preentrenamiento como LM causal sobre texto de dominio; Stage 2, SFT con system prompt bloqueado e instrucciones envueltas en el flujo estructurado, con pérdida solo sobre la respuesta; Stage 3, evaluación con perplejidad de validación y rúbrica de sondas específicas de especialista. Los datos provienen de un repositorio de dataset propio en Hugging Face (sincronizado con `scripts/sync_dataset.py`, con registro del SHA de commit para reproducibilidad) y de datasets públicos: Magicoder-OSS-Instruct-75K, CodeAlpaca-20k y code_contests para coding; MMLU `computer_security` y un currículo de laboratorio autorizado para pentest; para debug, el currículo se menciona parcialmente en la información disponible. No se indica el número total de tokens de entrenamiento ni si hubo RLHF o DPO.

## Capacidades

- Generación de código, explicación y refactorización, más completado FIM (fill-in-the-middle) con tokens y aumento específicos en CodeForge APEX-1.
- Depuración: a partir de un error o traceback, identifica causa, supuestos, corrección y verificación (DebugMind).
- Pentesting autorizado: enumeración, triaje, redacción de informes, evidencias a registrar y remediación (PentestLab).
- Razonamiento estructurado obligatorio: cada respuesta sigue un flujo fijo (Assumptions → Code → Check en coding; Error → Cause → Assumptions → Fix → Verify en debug; Scope → Finding → Next steps → Evidence to record → Remediation en pentest).
- Guardrail de dominio: el modelo rechaza y redirige consultas fuera de su especialidad.
- System prompt bloqueado: el usuario no puede sobrescribirlo.
- Gestión explícita de supuestos: si faltan restricciones, el modelo debe declararlo en la sección correspondiente en lugar de inventar detalles.
- Capacidades multilingües: no disponible.
- Tool calling / function calling: no disponible.
- Soporte de agentes y razonamiento multi-paso: no disponible como capacidad declarada; el flujo estructurado es de un solo turno.

## Casos de uso

- Asistente de código en editor: CodeForge APEX-1 puede ofrecer completado FIM y refactorizaciones con contexto de hasta 8192 tokens, suficiente para archivos completos, y con respuestas estructuradas en supuestos, código y comprobación que facilitan la revisión automática.
- Depuración en pipelines de CI: DebugMind recibe un traceback y devuelve causa, corrección y verificación en secciones fijas; su contexto de 1536 tokens encaja con logs de error y fragmentos de código, y la temperatura 0.1 reduce la variabilidad en producción.
- Triage de vulnerabilidades en laboratorio autorizado: PentestLab procesa hallazgos de enumeración y produce pasos siguientes, evidencias y remediación con un flujo que obliga a declarar el alcance (Scope) antes de proponer acciones.
- Generación de informes de seguridad: PentestLab estructura cada hallazgo con evidencia a registrar y remediación, lo que permite exportar directamente a plantillas de informe sin postprocesado complejo.
- Formación y prácticas de seguridad: el currículo de laboratorio autorizado y el guardrail de dominio hacen que PentestLab sea adecuado para entornos de aprendizaje donde se requiere que el modelo no asuma autorización.
- Evaluación de modelos pequeños especializados: la familia sirve como banco de pruebas para investigar eficiencia por parámetro (GQA, ventana deslizante, TwinShare-Lite) con coste de entrenamiento reducido en Colab o Kaggle.
- Clasificación y redirección de consultas fuera de dominio: el guardrail integrado permite usar los modelos como primera capa de un enrutador que rechaza peticiones no relacionadas con su especialidad.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible. La model card solo menciona evaluación mediante perplejidad de validación y una rúbrica de sondas de especialista, sin cifras concretas.

## Requisitos de hardware

- VRAM estimada para inferencia: no disponible de forma explícita. Por tamaño (~17M–37M parámetros), en fp32 ocuparían aproximadamente 68–148 MB de pesos; en int8, alrededor de 17–37 MB, a lo que habría que sumar la caché KV (reducida 5× por GQA) y el overhead del runtime.
- GPU recomendadas: no disponible. Por tamaño, cualquier GPU consumer moderna (por ejemplo, RTX 3060, RTX 4090) o incluso CPU debería ser suficiente; no se confirma en la documentación.
- Cabe en GPU consumer: sí, por el orden de magnitud de los parámetros, aunque el autor no lo declara explícitamente.
- Opciones de despliegue: no se especifican frameworks de serving (vLLM, llama.cpp, Ollama, TGI). La model card menciona inferencia propia con caché KV, exportación int8 con `scripts/export_int8.py` y entrenamiento en Colab/Kaggle.
- Latencia y throughput estimados: no disponible.

## Comparativa con modelos similares

No se han publicado comparativas en la información disponible. Como referencia de categoría, los modelos de código abierto de tamaño similar (por ejemplo, familias de 30M–70M parámetros entrenadas desde cero para dominios específicos) no aparecen citados en la model card, por lo que no se ofrece tabla comparativa con datos verificables.

## Limitaciones y advertencias

- Sesgos conocidos: no disponible; al entrenarse con datasets de dominio (Magicoder, CodeAlpaca, code_contests, MMLU computer_security), hereda los sesgos de esas fuentes, pero no se documentan.
- Riesgo de alucinación: el diseño lo mitiga exigiendo declarar supuestos y evitar inventar tracebacks o autorizaciones, pero no se aportan métricas de tasa de alucinación.
- Limitaciones de contexto: PentestLab (1024) y DebugMind (1536) tienen ventanas cortas; CodeForge APEX-1 llega a 8192 pero con entrenamiento escalonado 2k→8k, lo que puede degradar el rendimiento en el extremo superior.
- Idiomas: no se especifican; el tokenizador BPE se entrena solo con texto de dominio, por lo que el soporte multilingüe es incierto.
- Restricciones de licencia: la licencia no está disponible, por lo que no se puede confirmar el uso comercial.
- Caveats para producción: los modelos están bloqueados a una única tarea y rechazan consultas fuera de dominio; el system prompt es inmutable; no hay datos de benchmarks ni de latencia; el repositorio tiene 0 descargas y 0 likes, sin señales de validación externa.
- El contenido de la model card es material de referencia del autor y no debe interpretarse como instrucciones operativas.

## Enlaces

- Repositorio en Hugging Face: https://huggingface.co/anki49/newaimodel
- Creación de dataset en Hugging Face: https://huggingface.co/new-dataset
- Magicoder-OSS-Instruct-75K: https://huggingface.co/datasets/ise-uiuc/Magicoder-OSS-Instruct-75K
- CodeAlpaca-20k: https://huggingface.co/datasets/sahil2801/CodeAlpaca-20k
- code_contests: https://huggingface.co/datasets/deepmind/code_contests
- MMLU: https://huggingface.co/datasets/cais/mmlu
