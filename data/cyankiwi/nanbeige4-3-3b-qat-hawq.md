# cyankiwi/Nanbeige4.3-3B-QAT-HAWQ

## Resumen

Nanbeige4.3-3B-QAT-HAWQ es una versión cuantizada del modelo Nanbeige4.3-3B, desarrollado originalmente por el equipo Nanbeige y cuantizado por cyankiwi mediante entrenamiento consciente de cuantización (QAT) con el método HAWQ. El modelo base es un modelo compacto orientado a agentes, construido sobre Nanbeige4.2-3B, que emplea una arquitectura Looped Transformer con solo 3B parámetros no de embedding (4.172.323.884 parámetros totales según safetensors). Cubre programación, uso de herramientas, trabajo de oficina profesional, investigación profunda y razonamiento.

El modelo destaca por superar, según su model card, a todas las líneas base de 4B o menos y por liderar frente a modelos mayores de 9B a 15B en tareas de agente, además de generalizar entre distintos arneses de agente y ofrecer un modo Non-Thinking rápido para flujos locales. Para lograr este rendimiento a escala 3B, Nanbeige introduce On-Policy Distillation (OPD) desde Nanbeige4.3-33B entre las fases de SFT y RL.

Esta ficha describe la variante cuantizada publicada por cyankiwi, con un tamaño de repositorio de 3,9 GB, licencia comunitaria propia cyankiwi-community-model-license-1.0 y soporte para inglés y chino. Es relevante para desarrolladores que necesitan desplegar un modelo agéntico pequeño con pesos ya cuantizados y compatibles con transformers y compressed-tensors.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Looped Transformer (modelo base Nanbeige4.3-3B) |
| Parametros totales | 4.172.323.884 |
| Parametros activos | no disponible (no es MoE según la información disponible) |
| Longitud de contexto | no disponible |
| Tipos de cuantizacion | QAT con método HAWQ (compressed-tensors); niveles concretos no disponibles |
| Idiomas soportados | en, zh |
| Licencia | cyankiwi-community-model-license-1.0 |
| Formato de pesos | safetensors (compressed-tensors), librería transformers |

## Arquitectura y entrenamiento

El modelo base Nanbeige4.3-3B emplea una arquitectura Looped Transformer con 3B parámetros no de embedding, según la model card. Se construye sobre Nanbeige4.2-3B y se entrena con una fase de On-Policy Distillation (OPD) desde el modelo mayor Nanbeige4.3-33B, situada entre el SFT y el RL. La OPD combina alineamiento denso a nivel de token con ponderación de recompensa a nivel de respuesta, y centra la curación de datos en turnos críticos, difíciles y propensos a error donde el profesor destaca y el estudiante aún falla.

Esta variante concreta ha sido cuantizada por cyankiwi mediante entrenamiento consciente de cuantización (QAT) con el método HAWQ, usando el dataset de calibración cyankiwi/calibration-medium. El resultado se distribuye en formato compressed-tensors sobre transformers. No se dispone de datos sobre el número de tokens de entrenamiento, la composición exacta del dataset ni detalles adicionales del proceso de RLHF/DPO en la información proporcionada.

## Capacidades

- Generación de texto y razonamiento en inglés y chino.
- Programación y tareas de código, según la descripción del modelo base.
- Uso de herramientas (tool use) y comportamiento agéntico.
- Trabajo de oficina profesional y tareas de investigación profunda.
- Generalización entre distintos arneses de agente (agent harnesses).
- Modo Non-Thinking rápido para flujos de trabajo locales con baja latencia.
- Razonamiento multi-paso orientado a agentes.
- Capacidades multilingües limitadas a inglés y chino según los metadatos.
- No se documentan capacidades de visión ni audio en la información disponible.

## Casos de uso

- Automatización de agentes locales: el modelo puede ejecutar bucles multi-paso con uso de herramientas en entornos de escritorio o servidores pequeños, aprovechando su tamaño de 3B no de embedding y su modo Non-Thinking para respuestas rápidas.
- Asistentes de programación integrados en IDE: genera y revisa código en inglés y chino, y puede conectarse a herramientas de compilación o test mediante tool calling.
- Atención al cliente en inglés y chino: gestiona conversaciones multi-turno con un modelo compacto desplegable en hardware modesto, reduciendo costes de inferencia frente a modelos mayores.
- Investigación profunda asistida: el modelo puede encadenar búsquedas, lectura de documentos y síntesis de resultados dentro de un arnés de agente, gracias a su entrenamiento orientado a agentes.
- Tareas de oficina profesional: redacción de correos, resúmenes de documentos y generación de informes en inglés y chino, con un consumo de recursos contenido.
- Despliegue en entornos con recursos limitados: al estar cuantizado con QAT/HAWQ y ocupar 3,9 GB, es adecuado para servidores con una sola GPU consumer o para prototipado rápido en local.
- Evaluación de pipelines agénticos: sirve como modelo de referencia pequeño para probar arneses de agente y flujos de tool calling antes de escalar a modelos mayores.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la información disponible.

## Requisitos de hardware

- VRAM estimada para inferencia: el repositorio ocupa 3,9 GB en pesos cuantizados; se estima un consumo de VRAM en torno a 4-6 GB para inferencia, aunque la cifra exacta no está disponible.
- GPU recomendadas: no disponible de forma específica; por tamaño, cabe en GPUs consumer como RTX 3060 de 12 GB, RTX 4060 Ti de 16 GB o RTX 4090.
- Cabe en GPU consumer: sí, previsiblemente en cualquier GPU con 6 GB o más de VRAM, dado el tamaño de los pesos.
- Opciones de despliegue: transformers con soporte de compressed-tensors; otras opciones como vLLM, llama.cpp, Ollama o TGI no están confirmadas en la información disponible.
- Latencia y throughput estimados: no disponibles.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Licencia | Disponibilidad |
|---|---|---|---|---|
| Nanbeige4.3-3B-QAT-HAWQ (esta ficha) | 4.172.323.884 | no disponible | cyankiwi-community-model-license-1.0 | Hugging Face |
| Nanbeige4.3-3B (base) | 3B no de embedding | no disponible | no disponible | Hugging Face |
| Nanbeige4.3-33B | 33B (según nombre) | no disponible | no disponible | Hugging Face |
| Nanbeige4.2-3B | 3B (según nombre) | no disponible | no disponible | Hugging Face |

La model card indica que Nanbeige4.3-3B supera a todas las líneas base de 4B o menos y lidera frente a modelos de 9B a 15B en tareas de agente, aunque no se proporcionan cifras concretas de benchmarks ni nombres de modelos comparables en la información disponible.

## Limitaciones y advertencias

- Sesgos conocidos: no documentados en la información disponible; al entrenarse principalmente en inglés y chino, puede presentar sesgos culturales y lingüísticos de esos contextos.
- Riesgo de alucinación: inherente a los modelos de lenguaje; no se han publicado evaluaciones específicas de fidelidad para esta variante.
- Limitaciones de contexto e idioma: solo se declaran inglés y chino; la longitud de contexto no está disponible, lo que impide garantizar conversaciones o documentos largos.
- Restricciones de licencia: la licencia cyankiwi-community-model-license-1.0 es una licencia comunitaria propia; es necesario revisar el archivo LICENSE del repositorio antes de uso comercial, ya que las condiciones concretas no se detallan en la información proporcionada.
- La cuantización QAT/HAWQ puede introducir degradación frente al modelo base en tareas sensibles a la precisión numérica; no se han publicado métricas de esa degradación.
- El modelo tiene 0 descargas y 0 likes en el momento de la consulta, por lo que carece de validación comunitaria amplia.
- Es una variante derivada (quantized) del modelo base; para producción conviene contrastar resultados con Nanbeige4.3-3B original.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/cyankiwi/Nanbeige4.3-3B-QAT-HAWQ
- Modelo base: https://huggingface.co/Nanbeige/Nanbeige4.3-3B
- Modelo base anterior: https://huggingface.co/Nanbeige/Nanbeige4.2-3B
- Modelo profesor: https://huggingface.co/Nanbeige/Nanbeige4.3-33B
- Informe técnico: https://huggingface.co/Nanbeige/Nanbeige4.3-3B/blob/main/report.pdf
- Licencia: https://huggingface.co/cyankiwi/Nanbeige4.3-3B-QAT-HAWQ/blob/main/LICENSE
- Dataset de calibración: https://huggingface.co/datasets/cyankiwi/calibration-medium
- Organización cyankiwi en Hugging Face: https://huggingface.co/cyankiwi
- Organización cyankiwi en ModelScope: https://www.modelscope.ai/organization/cyankiwi
- Organización Nanbeige en Hugging Face: https://huggingface.co/Nanbeige
- Organización Nanbeige en ModelScope: https://modelscope.cn/organization/nanbeige
- GitHub de Nanbeige: https://github.com/Nanbeige/
- Sitio web de cyankiwi: https://cyan.kiwi/
- X de cyankiwi: https://x.com/cyankiwi_ai
- Reddit de cyankiwi: https://www.reddit.com/r/cyankiwi/
- X de Nanbeige: https://x.com/nanbeige
- Discord de Nanbeige: https://discord.gg/H6pNjbt8Ad
