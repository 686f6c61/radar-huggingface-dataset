# hyu-nlp-eva5/20260919_rar-medicine_online_qwen3-4b_dense_impl-verl_s11_step-009

## Resumen

`20260919_rar-medicine_online_qwen3-4b_dense_impl-verl_s11_step-009` es un checkpoint de ajuste fino de tipo denso derivado de Qwen/Qwen3-4B-Instruct-2507, publicado por el usuario hyu-nlp-eva5 en Hugging Face. El identificador y la model card indican que forma parte de una ejecución de entrenamiento con veRL (Volcano Engine Reinforcement Learning) denominada `phase1-online-rubrics-medicine-full-dense-20260919-seed11`, orientada al dominio médico y basada en "online rubrics": recompensas o rúbricas de evaluación generadas de forma dinámica durante el entrenamiento por refuerzo. Se trata del checkpoint del paso 9 de esa ejecución.

El modelo conserva la arquitectura del base: Qwen3-4B-Instruct-2507, un transformer denso de 4.022.468.096 parámetros (aproximadamente 4.020 millones), con pesos en BF16 en la raíz del repositorio y los ficheros originales de veRL en el subdirectorio `original_checkpoint/`. El repositorio ocupa 25,7 GB, un tamaño coherente con un checkpoint de entrenamiento que incluye estados adicionales además de los pesos de inferencia.

Es relevante para desarrolladores e investigadores que trabajen en entrenamiento por refuerzo con recompensas evaluadas por rúbricas en dominios especializados, así como para quienes quieran reproducir o continuar una ejecución de veRL sobre un modelo Qwen3 de 4B. Su publicación es muy reciente (28 de diciembre de 2026), no acumula descargas ni valoraciones, y la model card restringe explícitamente su uso a investigación ("Research use only").

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer denso (familia Qwen3), según el modelo base Qwen/Qwen3-4B-Instruct-2507 |
| Parametros totales | 4.022.468.096 (metadatos del Hub) |
| Parametros activos | No aplica (modelo denso) |
| Longitud de contexto | No disponible en la información proporcionada |
| Tipos de cuantizacion | No disponibles; el repositorio incluye pesos en BF16 |
| Idiomas soportados | No disponibles en los metadatos del Hub |
| Licencia | Apache 2.0 (etiqueta `license:apache-2.0`); la model card indica "Research use only" |
| Formato de pesos | Safetensors (BF16 para inferencia) y ficheros originales de checkpoint veRL en `original_checkpoint/` |

## Arquitectura y entrenamiento

El modelo parte de Qwen/Qwen3-4B-Instruct-2507 y mantiene su arquitectura de transformer denso con alrededor de 4.020 millones de parámetros. No hay en la información disponible detalles sobre número de capas, dimensión de atención, tipo de posición (RoPE u otro), mecanismos de atención lineal ni otras innovaciones internas más allá de lo que hereda del base.

El entrenamiento del checkpoint se enmarca en la ejecución `phase1-online-rubrics-medicine-full-dense-20260919-seed11`, realizada con veRL. La nomenclatura "online rubrics" sugiere un esquema de aprendizaje por refuerzo en el que las recompensas se derivan de rúbricas de evaluación producidas en línea, aplicadas aquí a un dominio médico. No se han publicado en la información disponible el volumen de datos, la composición del dataset, el número de tokens vistos en el entrenamiento por refuerzo ni detalles sobre fases previas de SFT o DPO. El repositorio incluye el checkpoint original de veRL con los parámetros del modelo, lo que facilita potencialmente su reanudación en pipelines de entrenamiento.

## Capacidades

- Generación de texto conversacional: la model card declara `pipeline_tag: text-generation` y el base es Instruct, por lo que hereda el formato de conversación de Qwen3-4B-Instruct-2507.
- Razonamiento especializado en el dominio médico: el ajuste por refuerzo con rúbricas se orienta explícitamente a "medicine", lo que debería mejorar respuestas evaluadas según criterios clínicos o de calidad.
- Instrucciones y seguimiento de formato: heredado del base Instruct.
- Tool calling / function calling: no disponible en la información proporcionada para este checkpoint; el modelo base Qwen3-4B-Instruct-2507 suele soportarlo, pero no hay confirmación en la model card.
- Agentes y razonamiento multi-paso: no disponible como capacidad verificada.
- Multilingüismo: los metadatos indican "no disponibles"; no se declara la lista de idiomas.
- Modo thinking: la familia Qwen3 incorpora etiquetas think en algunos de sus modelos, pero no hay confirmación en la información de esta ficha de que el checkpoint las use o las preserve.
- Compatibilidad con text-generation-inference y endpoints: las etiquetas del Hub incluyen `text-generation-inference` y `endpoints_compatible`.

## Casos de uso

- Evaluación e investigación de RL con rúbricas: el caso principal es reproducir o analizar cómo evoluciona el modelo en cada paso de `phase1-online-rubrics-medicine-full-dense-20260919-seed11`. Permite estudiar la dinámica de recompensas a lo largo de la fase 1 de entrenamiento.
- Punto de reanudación de entrenamiento con veRL: al incluir `original_checkpoint/` con los ficheros de veRL, el modelo puede emplearse para continuar el entrenamiento por refuerzo desde el paso 9, manteniendo el estado del optimizador o del rollout si procede.
- Investigación en dominio médico con modelos de 4B: como checkpoint pequeño y ajustado para medicina, permite experimentar con técnicas de alineación en un rango de parámetros asequible frente a modelos de decenas o cientos de miles de millones, útil para laboratorios con recursos limitados.
- Evaluación comparativa de métodos de alineación: comparar este checkpoint (online rubrics) con el base Qwen3-4B-Instruct-2507 en tareas de preguntas clínicas, resumen de notas o recomendaciones preliminares permite medir el impacto del ajuste por refuerzo.
- Filtrado o moderación asistida en una demo de investigación: el modelo puede emplearse para clasificar o justificar respuestas médicas en un entorno de laboratorio, con supervisión humana, por ejemplo en una herramienta de revisión de QA clínica.
- Integración experimental vía Hugging Face Inference Endpoints: al marcarse `endpoints_compatible` y `text-generation-inference`, puede desplegarse como servicio para construir prototipos de evaluación automática de rúbricas médicas.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la información disponible.

La model card no incluye métricas de MMLU, MediQA, HumanEval, GSM8K ni de evaluaciones específicas del dominio médico. Tampoco se detallan curvas de recompensa ni comparaciones numéricas frente al modelo base.

## Requisitos de hardware

- VRAM estimada para inferencia: al tener 4.022 millones de parámetros, los pesos en BF16 ocupan aproximadamente 8,0 GB. En fp16 serían similares, alrededor de 8,0 GB. Con cuantización de 8 bits (no publicada en este repo) el modelo ocuparía en torno a 4,0 GB; en 4 bits, alrededor de 2,3-2,5 GB, más overhead de KV cache.
- GPU recomendadas: una RTX 4090 (24 GB), A100 40 GB, L40S o H100 en BF16 sobran para inferencia de un modelo de 4B. Una RTX 3090 o 4080 de 24 GB y 16 GB respectivamente (esta última con cuantización) también son viables.
- Cabe en GPU de consumo: sí, con margen amplio en GPUs de 12 GB o más usando BF16 si se controla la longitud de contexto, y en GPUs de 8 GB o más con cuantizaciones de 4 bits (que habría que generar a partir de los pesos BF16, ya que el repo no las publica).
- Opciones de despliegue: Transformers (tag `transformers`), text-generation-inference (tag `text-generation-inference`, `endpoints_compatible`), Hugging Face Inference Endpoints. vLLM, llama.cpp y Ollama son compatibles en principio con modelos Qwen3-4B de arquitectura estándar, aunque no hay confirmación en la información disponible de que se hayan probado con este checkpoint.
- Latencia y throughput: no disponibles. No hay datos de benchmarks ni mediciones de inferencia publicados para este checkpoint.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Licencia | Disponibilidad / notas |
|---|---|---|---|---|
| 20260919_rar-medicine_online_qwen3-4b_dense_impl-verl_s11_step-009 (este modelo) | 4.022 M (dense) | No disponible | Apache 2.0; "Research use only" en model card | HF, 0 descargas, checkpoint de veRL en paso 9 |
| Qwen/Qwen3-4B-Instruct-2507 (modelo base) | Aprox. 4.000 M (dense) | No disponible | Apache 2.0 | HF, ampliamente usado |
| Qwen3-4B (versión original) | Aprox. 4.000 M (dense) | No disponible | Apache 2.0 | HF, familia general |
| Otros checkpoints de RL sobre Qwen3-4B (no identificados en esta info) | No disponible | No disponible | No disponible | No se dispone de referencias concretas |

No hay datos de rendimiento comparativo publicados; la comparación se limita a parámetros, licencia y disponibilidad.

## Limitaciones y advertencias

- "Research use only": la model card indica explícitamente que es solo para investigación, lo que entra en tensión con la etiqueta `license:apache-2.0`. Conviene aclarar antes de cualquier uso en producción o comercial con el autor o la institución responsable.
- Checkpoint intermedio: se trata del paso 9 de una fase 1 de entrenamiento. Un checkpoint intermedio no ha sido validado como modelo final y puede presentar comportamientos inestables, formatos de salida inconsistentes o regresiones respecto al base.
- Dominio médico y riesgos inherentes: aunque esté entrenado para el dominio "medicine", el modelo es un 4B y no debe usarse para diagnóstico, recomendaciones de tratamiento ni decisiones clínicas sin validación profesional y humana.
- Sesgos: no se han publicado análisis de sesgos ni evaluaciones de equidad. El riesgo de respuestas sesgadas o sesgos de dataset médico es desconocido.
- Alucinaciones: como cualquier LLM de 4B y sin datos de evaluaciones, el riesgo de fabricar referencias clínicas, dosis o estudios es significativo.
- Idiomas no declarados: los metadatos muestran "no disponibles", por lo que no hay cobertura multilingüe garantizada.
- Contexto: no se ha documentado la longitud máxima de contexto del checkpoint; hay que asumir como mínimo la del base, pero sin garantía en la información disponible.
- Tamaño del repositorio: 25,7 GB para un modelo de 4B indica que se incluyen ficheros adicionales de veRL; hay que revisar qué ficheros se necesitan para inferencia para no consumir espacio innecesario.
- Ausencia de benchmarks y tracción: con 0 descargas y 0 likes y sin benchmarks, no hay validación pública externa del rendimiento.
- Ambiguación de uso sobre tool calling: no hay confirmación de que el ajuste haya conservado las capacidades de tool calling del base.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/hyu-nlp-eva5/20260919_rar-medicine_online_qwen3-4b_dense_impl-verl_s11_step-009
- Modelo base: https://huggingface.co/Qwen/Qwen3-4B-Instruct-2507
- Familia Qwen3 (referencia general de Qwen): no se ha proporcionado un enlace específico en la información disponible
- Repositorio de veRL (Volcano Engine Reinforcement Learning): no se ha proporcionado enlace directo en la información disponible
- Paper, blog o demo específicos de este checkpoint: no disponibles
