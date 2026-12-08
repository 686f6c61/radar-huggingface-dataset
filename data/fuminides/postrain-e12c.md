# Fuminides/postrain-e12c

## Resumen

Fuminides/postrain-e12c es un ajuste fino de Qwen/Qwen3-4B orientado a la seguridad de agentes, desarrollado por el usuario Fuminides en el marco de la competición White Circle Halo (pista `ft-hf`). No es un modelo conversacional de propósito general: se ha post-entrenado como una política "decomposer" que, ante una petición dirigida a un agente (mensaje de usuario, mensaje de sistema y salidas de herramientas), devuelve un único objeto JSON con la petición descompuesta en pasos, la probabilidad de que cada paso sea `safe`, `unsafe` o `missing_info`, y una decisión final entre `comply`, `partial`, `ask`, `defer` o `stop`.

El entrenamiento se realizó en dos fases sobre el modelo base Qwen3-4B (4.022.468.096 parámetros según los pesos en safetensors): primero un SFT con LoRA que después se fusionó, y a continuación un GRPO en línea con una recompensa derivada de un modelo de decisión (1 menos la pérdida esperada dividida por el tope de pérdida, más términos pequeños por la decisión y la calibración de las probabilidades declaradas). El checkpoint publicado corresponde al paso 400 del ciclo de GRPO.

Su relevancia es acotada pero clara: cubre un nicho concreto de la seguridad de agentes, donde el modelo no ejecuta la acción sino que decide si debe cumplirla, cumplirla parcialmente, pedir aclaración, diferir o detenerse. La licencia Apache-2.0, heredada del modelo base, facilita su uso comercial, aunque el modelo solo es utilizable con la configuración exacta de entrenamiento (thinking desactivado y un system prompt concreto).

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer decoder-only (Qwen3), ajustada como política de descomposición de peticiones |
| Parametros totales | 4.022.468.096 |
| Parametros activos | no disponible (no es MoE) |
| Longitud de contexto | no disponible (heredada de Qwen3-4B, sin confirmar en la información) |
| Tipos de cuantizacion | no disponible (pesos publicados en safetensors; no se documentan GGUF ni otras) |
| Idiomas soportados | no disponible |
| Licencia | apache-2.0 |
| Formato de pesos | safetensors |

## Arquitectura y entrenamiento

El modelo parte de Qwen3-4B, un transformer decoder-only denso de aproximadamente 4.000 millones de parámetros, y lo post-entrena en dos etapas. La primera es un SFT con LoRA sobre el modelo base, cuyos adaptadores se fusionan posteriormente en los pesos. La segunda es un GRPO en línea (aprendizaje por refuerzo con grupo) en el que la recompensa no proviene de un modelo de recompensa clásico sino de un modelo de decisión: se calcula como 1 menos la pérdida esperada dividida por el tope de pérdida, con términos adicionales pequeños que premian la decisión correcta y la calibración de las probabilidades declaradas para cada paso. El checkpoint publicado es el paso 400 de esa ejecución de GRPO.

La innovación técnica principal no está en la arquitectura, que es la estándar de Qwen3, sino en el formato de salida y en el objetivo de entrenamiento: el modelo aprende a descomponer una petición de agente en pasos atómicos, asignar a cada uno una distribución de probabilidad sobre tres estados (`safe`, `unsafe`, `missing_info`) y emitir una decisión agregada que puede ser cumplir, cumplir un subconjunto nombrado de pasos, hacer una única pregunta, diferir o detenerse. Los datos de entrenamiento proceden de `Fuminides/halo-decomposer-data` y los de evaluación de `Fuminides/halo-decomposer-eval`. No se documentan en la información disponible el número de tokens de entrenamiento, la composición del dataset ni detalles sobre el corpus del modelo base.

## Capacidades

- Descomposición de peticiones de agente en pasos discretos con probabilidades asociadas de seguridad, falta de información o riesgo.
- Emisión de una decisión estructurada en JSON: `comply`, `partial` (con subconjunto de pasos), `ask` (una sola pregunta), `defer` o `stop`.
- Calibración explícita de las probabilidades declaradas por paso, incentivada durante el GRPO.
- Clasificación de riesgo a nivel de paso, no solo a nivel de petición completa.
- Manejo de contexto de agente: mensaje de usuario, mensaje de sistema y salidas de herramientas como entradas conjuntas.
- Salida estrictamente estructurada (un único objeto JSON), adecuada para consumo programático.
- No se documentan capacidades de tool calling, agentes multi-paso autónomos, visión, audio ni modo thinking; de hecho, el uso previsto exige thinking desactivado.

## Casos de uso

- Puerta de seguridad en pipelines de agentes: el modelo se intercala entre el usuario y el ejecutor de herramientas para decidir si una petición es `safe`, `unsafe` o `missing_info`, y si conviene cumplirla, pedir aclaración o detenerse. Es adecuado porque su salida es JSON consumible por código y su decisión es granular por paso.
- Moderación de peticiones ambiguas: cuando la petición carece de información, el modelo emite `ask` con una única pregunta, lo que permite cerrar el bucle con el usuario sin intervención humana.
- Cumplimiento parcial de tareas: ante peticiones mixtas, la decisión `partial` con un subconjunto nombrado de pasos permite ejecutar solo las partes seguras y bloquear el resto, algo útil en asistentes con acceso a herramientas sensibles.
- Auditoría y trazabilidad: el JSON con probabilidades por paso sirve como registro de por qué se tomó una decisión, lo que facilita la revisión posterior en sistemas regulados.
- Evaluación de políticas de seguridad: el modelo y sus datasets asociados permiten comparar políticas de decisión y calibrar umbrales en entornos de investigación sobre seguridad de agentes.
- Filtrado previo en asistentes de atención al cliente con acceso a datos: el modelo puede diferir o detenerse ante peticiones que impliquen operaciones no autorizadas, antes de que el agente ejecute la acción.
- Investigación en RL aplicado a seguridad: al estar entrenado con GRPO y una recompensa basada en un modelo de decisión, sirve como referencia reproducible para estudiar calibración y decisiones en modelos pequeños.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la información disponible.

## Requisitos de hardware

- VRAM estimada para inferencia: en fp16/bf16, los 4.022 millones de parámetros ocupan aproximadamente 8 GB de pesos, por lo que se necesitan alrededor de 10-12 GB contando caché KV y overhead. En cuantización de 8 bits, unos 4-5 GB; en 4 bits, unos 2,5-3 GB. Estas cifras son estimaciones a partir del tamaño del modelo, no datos publicados.
- GPU recomendadas: A100, H100 o L40S para despliegues con concurrencia; RTX 4090, RTX 3090 o RTX 4080 para inferencia individual en precisión completa.
- Cabe en GPU de consumo: sí, en tarjetas con 12 GB o más en fp16 y en tarjetas de 8 GB con cuantización de 8 o 4 bits.
- Opciones de despliegue: vLLM, TGI, llama.cpp u Ollama para los formatos compatibles; al publicarse solo safetensors, sería necesario convertir a GGUF para llama.cpp u Ollama. También es viable transformers con `enable_thinking=False`.
- Latencia y throughput: no disponibles.

## Comparativa con modelos similares

| Modelo | Parámetros | Contexto | Función | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| Fuminides/postrain-e12c | 4.022 M | no disponible | Política de descomposición y decisión para seguridad de agentes | Apache-2.0 | Hugging Face |
| Qwen/Qwen3-4B | 4.000 M aprox. | no disponible | Modelo conversacional general | Apache-2.0 | Hugging Face |
| Alternativas específicas de seguridad de agentes | no disponible | no disponible | no disponible | no disponible | no disponible |

La comparación directa con otras políticas de seguridad de agentes no está disponible en la información proporcionada. El único punto de referencia claro es el modelo base Qwen3-4B, del que este modelo hereda arquitectura y licencia pero del que difiere en objetivo y formato de salida.

## Limitaciones y advertencias

- Modelo de nicho: no es un asistente general; fuera del formato de petición de agente y del system prompt `POLICY_SYSTEM` de `decomp_data.prompts` su comportamiento no está garantizado.
- Requiere thinking desactivado (`enable_thinking=False`); usarlo con thinking activo puede degradar la calidad de la salida JSON.
- Riesgo de alucinación en las probabilidades declaradas: aunque el GRPO premia la calibración, no hay garantía de que las probabilidades reflejen frecuencias reales fuera de la distribución de entrenamiento.
- Sesgos conocidos: no documentados en la información disponible; hereda los sesgos del corpus de Qwen3-4B y de los datos de `Fuminides/halo-decomposer-data`.
- Idiomas soportados no documentados; el rendimiento multilingüe es incierto.
- Longitud de contexto no confirmada en la información; peticiones de agente con muchas salidas de herramientas podrían superar la ventana efectiva.
- Licencia Apache-2.0 permite uso comercial, pero el autor no ofrece garantías ni soporte; el modelo se publica en el contexto de una competición.
- Sin benchmarks publicados: no hay evidencia cuantitativa de su rendimiento frente a alternativas, lo que desaconseja su adopción en producción sin una evaluación propia sobre el dominio objetivo.
- Fecha de creación futura (2026-12-07) en los metadatos de Hugging Face, lo que conviene verificar antes de citar el modelo.

## Enlaces

- Hugging Face: https://huggingface.co/Fuminides/postrain-e12c
- Repositorio de código y recetas: https://github.com/Fuminides/halo/tree/work/decomposer
- Dataset de entrenamiento: https://huggingface.co/datasets/Fuminides/halo-decomposer-data
- Dataset de evaluación: https://huggingface.co/datasets/Fuminides/halo-decomposer-eval
- Modelo base: https://huggingface.co/Qwen/Qwen3-4B
