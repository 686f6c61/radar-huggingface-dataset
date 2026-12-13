# hackhalogemmabio/gemma-4-26b-a4b-bio-halo-stage3

## Resumen

Gemma-4-26B-A4B-bio-halo-stage3 es un ajuste fino (fine-tuning) del modelo google/gemma-4-26B-A4B-it, desarrollado por el usuario hackhalogemmabio en el contexto de la competición White Circle Halo. El modelo está especializado en tareas de biología y química, con énfasis en retrosíntesis química, uso de herramientas (tool-use) y razonamiento reforzado mediante GRPO (Group Relative Policy Optimization). Se distribuye bajo la licencia Gemma y requiere acceso restringido en Hugging Face.

La arquitectura subyacente es la del Gemma 4 26B-A4B-it, un transformer con mezcla de expertos (MoE) de aproximadamente 25.800 millones de parámetros totales, del cual se activan alrededor de 4.000 millones por token (de ahí el sufijo A4B). El ajuste fino se ha realizado sobre esta base instruct, añadiendo una etapa de entrenamiento por refuerzo orientada a mejorar la precisión en tareas químicas y el uso de herramientas externas.

La relevancia de este modelo radica en su especialización vertical: no es un modelo generalista, sino una variante afinada para un dominio científico concreto (retrosíntesis y química computacional) dentro de un marco de competición. El tamaño del repositorio (728,2 GB) sugiere que se publican múltiples checkpoints o pesos en precisión completa, lo que condiciona su despliegue práctico.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer con mezcla de expertos (MoE), basado en google/gemma-4-26B-A4B-it |
| Parametros totales | 25.805.936.206 (~25,8 mil millones) |
| Parametros activos | ~4 mil millones (según nomenclatura A4B) |
| Longitud de contexto | no disponible |
| Tipos de cuantizacion | no disponible (el repo contiene safetensors; se desconoce si hay GGUF) |
| Idiomas soportados | no disponible |
| Licencia | gemma (Gemma Terms of Use) |
| Formato de pesos | safetensors |
| Acceso | restringido (gated), requiere aceptar condiciones |
| Tamaño del repositorio | 728,2 GB |
| Modelo base | google/gemma-4-26B-A4B-it |

## Arquitectura y entrenamiento

El modelo parte de google/gemma-4-26B-A4B-it, un transformer con mezcla de expertos (MoE) de aproximadamente 25,8 mil millones de parámetros totales y unos 4 mil millones activos por token. Esta configuración MoE permite un coste de inferencia cercano al de un modelo de 4B mientras se conserva la capacidad representacional de un modelo de 26B, lo que resulta atractivo para despliegues con restricciones de cómputo.

El ajuste fino se estructura en etapas (el nombre indica "stage3"), e incorpora entrenamiento por refuerzo con GRPO, una variante de optimización de política que no requiere un modelo crítico separado y que se ha popularizado para mejorar el razonamiento y el uso de herramientas. Los tags del modelo indican especialización en biología, química, retrosíntesis y tool-use, dentro de la competición White Circle Halo. No se dispone de información sobre el volumen de tokens de entrenamiento, la composición exacta del dataset ni los detalles del pipeline de RLHF/DPO más allá de la mención a GRPO.

## Capacidades

- Generación de texto y razonamiento especializado en dominios de biología y química.
- Retrosíntesis química: propuesta de rutas sintéticas a partir de moléculas objetivo.
- Uso de herramientas (tool-use) y function calling, orientado a integrar calculadoras químicas, bases de datos o motores de búsqueda.
- Razonamiento multi-paso, potenciado por la etapa de RL con GRPO.
- Capacidades heredadas del modelo base Gemma 4 26B-A4B-it (generación general, código y matemáticas), aunque el ajuste fino puede haber reducido su rendimiento generalista.
- Soporte multilingüe: no disponible de forma explícita en la información proporcionada.

## Casos de uso

- Planificación retrosintética asistida: dado un compuesto objetivo, el modelo propone rutas de síntesis paso a paso, apoyándose en tool-use para validar reactivos y condiciones contra bases de datos químicas.
- Asistente de laboratorio para química orgánica: resolución de dudas sobre mecanismos de reacción y selectividad, aprovechando el ajuste específico en química.
- Integración en pipelines de descubrimiento de fármacos: generación y priorización de candidatos sintetizables, donde el modelo actúa como componente de razonamiento dentro de un flujo automatizado.
- Agente con herramientas para química computacional: el modelo puede invocar funciones externas (cálculo de propiedades, predicción de retrosíntesis) y encadenar resultados en razonamiento multi-paso.
- Evaluación en competiciones científicas: uso como baseline o participante en retos de la White Circle Halo relacionados con biología y química.
- Investigación en RL aplicado a dominios científicos: el checkpoint stage3 sirve como referencia para estudiar el efecto de GRPO sobre tareas de razonamiento químico.
- Docencia y divulgación: generación de explicaciones de rutas sintéticas con trazabilidad de pasos, útil en entornos formativos de química.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible.

## Requisitos de hardware

- VRAM estimada: con ~25,8 mil millones de parámetros, en FP16 se requieren aproximadamente 52 GB solo para pesos; en cuantización de 8 bits, unos 26 GB; en 4 bits, unos 13-14 GB (estimaciones teóricas, no verificadas para este checkpoint).
- GPU recomendadas: A100 80 GB o H100 para FP16/BF16; A100 40 GB o L40S para 8 bits; RTX 4090 (24 GB) viable en cuantización de 4 bits, con posible offloading.
- Cabe en GPU de consumo: sí, en cuantizaciones de 4 bits y con gestión cuidadosa de memoria, aunque el contexto largo puede exceder la VRAM disponible.
- Opciones de despliegue: vLLM, TGI y llama.cpp (si se generan pesos GGUF, no confirmado); Ollama solo si existe una conversión publicada.
- Latencia y throughput: no disponibles. Al ser MoE con ~4B activos, el throughput debería aproximarse al de un modelo denso de 4B, pero no hay mediciones publicadas para este checkpoint.

## Comparativa con modelos similares

| Modelo | Parametros totales | Activos | Contexto | Licencia | Especialización |
|---|---|---|---|---|
| gemma-4-26b-a4b-bio-halo-stage3 | ~25,8B | ~4B | no disponible | gemma | Química/biología, retrosíntesis, tool-use |
| google/gemma-4-26B-A4B-it | ~25,8B | ~4B | no disponible | gemma | Generalista instruct |
| Modelos químicos especializados (p. ej. variantes de ChemLLM) | variable | densos | variable | variable | Química |

No se dispone de datos de rendimiento comparativo verificables en la información proporcionada; la comparación se limita a parámetros y licencia.

## Limitaciones y advertencias

- Acceso restringido: requiere aceptar las condiciones de Hugging Face y de la licencia Gemma antes de descargar.
- Licencia Gemma: impone restricciones de uso comercial y obligaciones de atribución; conviene revisar los términos antes de un despliegue en producción.
- Riesgo de alucinación: en dominios químicos, una ruta sintética incorrecta puede tener consecuencias graves; se recomienda validación con herramientas y expertos.
- Especialización estrecha: el ajuste fino puede degradar capacidades generalistas del modelo base.
- Idiomas soportados no documentados: no se garantiza un rendimiento uniforme fuera del inglés.
- Longitud de contexto no disponible: no se puede planificar el uso con documentos largos sin verificación empírica.
- Tamaño del repositorio (728,2 GB): la descarga y el almacenamiento requieren infraestructura considerable.
- Sin benchmarks publicados: no hay evidencia cuantitativa de mejora frente al modelo base.
- Modelo de competición: puede no haber sido validado para uso clínico, industrial o regulatorio.

## Enlaces

- Hugging Face: https://huggingface.co/hackhalogemmabio/gemma-4-26b-a4b-bio-halo-stage3
- Modelo base: https://huggingface.co/google/gemma-4-26B-A4B-it
- Licencia Gemma: https://ai.google.dev/gemma/terms
- Competición White Circle Halo: no disponible en la información proporcionada.
