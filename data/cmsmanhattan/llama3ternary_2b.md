# CMSManhattan/Llama3Ternary_2b

## Resumen

Llama3Ternary_2b es una adaptación del modelo Meta Llama 3 de 2B parámetros al paradigma de pesos ternarios (también conocido como 1.58 bits), un enfoque de cuantización extrema inspirado en BitNet que reduce cada peso a uno de tres valores posibles: -1, 0 o +1. El modelo lo publica el usuario CMSManhattan en Hugging Face y toma como base `meta-llama/Meta-Llama-3-2B`, transformando sus pesos densos en una representación ternaria que promete un ahorro drástico de memoria y cómputo en inferencia.

La propuesta encaja en la línea de investigación abierta por BitNet b1.58 y trabajos posteriores sobre entrenamiento e inferencia con pesos de baja precisión, donde se demuestra que es posible mantener capacidades conversacionales razonables con una huella de memoria muy inferior a la de un modelo en FP16. El repositorio incluye pesos en safetensors y GGUF, y declara compatibilidad con endpoints de inferencia, lo que facilita su despliegue en entornos con recursos limitados.

Con 2.102.462.464 parámetros totales y un tamaño de repositorio de 21,5 GB, el modelo está pensado para generación de texto en inglés y se distribuye bajo una licencia BSL-1.0 según las etiquetas, aunque el campo de licencia del modelo indica llama3. El acceso es restringido (gated) y requiere aceptar las condiciones en Hugging Face antes de descargarlo.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer decoder-only (Llama 3) con pesos ternarios (-1, 0, +1) |
| Parametros totales | 2.102.462.464 |
| Parametros activos | no disponible (no es MoE) |
| Longitud de contexto | no disponible |
| Tipos de cuantizacion | Ternaria (1.58 bits); pesos en safetensors y GGUF |
| Idiomas soportados | en (inglés) |
| Licencia | llama3 (etiqueta); BSL-1.0 en tags |
| Formato de pesos | safetensors, GGUF |

## Arquitectura y entrenamiento

El modelo parte de la arquitectura Llama 3, un transformer decoder-only con atención causal estándar y normalización RMSNorm, y sustituye la representación de pesos por valores ternarios. Este esquema, popularizado por BitNet b1.58, codifica cada peso en {-1, 0, +1}, lo que en la práctica equivale a aproximadamente 1.58 bits por parámetro y permite sustituir las multiplicaciones matriciales por sumas y restas, reduciendo el coste computacional y el ancho de banda de memoria.

No se dispone de información en la documentación proporcionada sobre el número de tokens de entrenamiento, la composición del dataset, ni si hubo fases de RLHF, DPO o fine-tuning supervisado tras la ternarización. Tampoco se detalla si la conversión se realizó mediante quantización post-entrenamiento (PTQ) o mediante entrenamiento con quantización consciente (QAT), una distinción crítica porque los modelos ternarios obtenidos por PTQ suelen degradar notablemente la calidad frente a los entrenados desde cero en baja precisión.

## Capacidades

- Generación de texto conversacional en inglés.
- Razonamiento básico y respuesta a instrucciones heredado del modelo base Llama 3 2B.
- Generación de código y matemáticas a nivel elemental, limitado por el tamaño del modelo base.
- Soporte de tool calling / function calling: no disponible en la información proporcionada.
- Soporte de agentes y razonamiento multi-paso: no disponible en la información proporcionada.
- Capacidades multilingües: limitadas al inglés según la model card.
- Capacidades especiales (modo thinking, visión, audio): no disponible.

## Casos de uso

- Despliegue en dispositivos de borde: gracias a los pesos ternarios, el modelo puede ejecutarse en hardware con memoria muy limitada, como Raspberry Pi, móviles o microcontroladores con aceleradores, donde un modelo de 2B en FP16 no cabría.
- Prototipado rápido de chatbots: permite montar un asistente conversacional en inglés con requisitos mínimos de VRAM para validar flujos de producto antes de invertir en modelos mayores.
- Investigación en cuantización extrema: sirve como banco de pruebas para estudiar la degradación de calidad al pasar de FP16 a 1.58 bits y comparar estrategias de ternarización.
- Inferencia en CPU: al reducir las operaciones a sumas y restas, es adecuado para entornos sin GPU donde se prioriza el throughput sobre la calidad máxima.
- Filtrado y clasificación de texto ligero: tareas de etiquetado, resumen corto o extracción de entidades en inglés donde la latencia y el coste importan más que la precisión fina.
- Educación y demos: útil para explicar en charlas o cursos cómo funcionan los modelos ternarios y qué compromisos introducen frente a la cuantización de 4 u 8 bits.
- Experimentos de destilación y ajuste fino: como base para fine-tuning con LoRA en entornos con recursos escasos, aunque la efectividad sobre pesos ternarios requiere validación.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible.

## Requisitos de hardware

- VRAM estimada para inferencia: con pesos ternarios de 1.58 bits, el peso teórico ronda los 0,4 GB para 2.102 millones de parámetros; en GGUF ternario el fichero puede situarse en el entorno de 0,5-1 GB, aunque el repositorio completo ocupa 21,5 GB por incluir múltiples formatos.
- GPU recomendadas: cualquier GPU consumer moderna (RTX 3060, RTX 4060, RTX 4090) puede alojarlo con holgura; también es viable en GPUs de datacenter (A100, H100) si se busca throughput.
- Cabe en GPU consumer: sí, en prácticamente todas las GPU con al menos 2-4 GB de VRAM, e incluso en iGPU y CPU.
- Opciones de despliegue: llama.cpp, Ollama (si se convierte el GGUF), vLLM (con soporte de cuantización ternaria limitado), TGI y endpoints compatibles según las etiquetas del repositorio.
- Latencia y throughput estimados: no disponible; dependerá del backend y del soporte real de kernels ternarios en el hardware.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Cuantizacion | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| Llama3Ternary_2b | 2,1B | no disponible | Ternaria (1.58 bits) | llama3 / BSL-1.0 | Gated en HF |
| Meta Llama 3 2B | 2,1B | 8K (modelo base) | FP16, INT8, INT4 | Llama 3 Community License | Abierto en HF |
| BitNet b1.58 2B (Microsoft) | ~2B | no disponible | Ternaria (1.58 bits) | MIT (según publicación) | Pesos no siempre públicos |
| Qwen2.5 1.5B | 1,5B | 32K | FP16, GGUF, AWQ | Apache 2.0 | Abierto en HF |

La comparación con Llama 3 2B es la más directa: mismo tamaño y linaje, pero con pesos ternarios que reducen drásticamente la huella de memoria a costa de una posible pérdida de calidad. Frente a BitNet b1.58 de Microsoft, la diferencia clave es que aquel se entrenó desde cero en ternario, mientras que este parece derivar de un modelo preentrenado en FP16, lo que suele implicar mayor degradación. Qwen2.5 1.5B ofrece contexto mucho mayor y licencia permisiva, aunque sin la ventaja de los pesos ternarios.

## Limitaciones y advertencias

- La ternarización post-entrenamiento suele degradar la calidad de forma notable; no hay benchmarks publicados que confirmen el rendimiento real frente al modelo base.
- Riesgo elevado de alucinación y de respuestas incoherentes, especialmente en tareas de razonamiento o código.
- Solo soporta inglés según la model card; no se garantiza un comportamiento correcto en castellano u otros idiomas.
- Longitud de contexto no documentada; probablemente hereda la del modelo base, pero no está confirmado.
- Licencia ambigua: el campo indica llama3 y los tags BSL-1.0; conviene verificar las condiciones antes de uso comercial, ya que la Llama 3 Community License impone restricciones (por ejemplo, límite de 700 millones de usuarios mensuales y obligación de atribución).
- Acceso restringido (gated): requiere aceptar condiciones en Hugging Face, lo que complica la automatización de descargas en CI/CD.
- El tamaño del repositorio (21,5 GB) es desproporcionado para un modelo de 2B, probablemente por incluir múltiples formatos; conviene descargar solo el fichero necesario.
- Sin información sobre tool calling, agentes ni modo thinking; no debe asumirse su disponibilidad en producción.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/CMSManhattan/Llama3Ternary_2b
- Modelo base Meta Llama 3 2B: https://huggingface.co/meta-llama/Meta-Llama-3-2B
- Paper BitNet b1.58 (referencia del paradigma ternario): https://arxiv.org/abs/2402.17764
- Repositorio BitNet de Microsoft: https://github.com/microsoft/BitNet
- Paper Llama 3 (modelo base): https://arxiv.org/abs/2407.21783
