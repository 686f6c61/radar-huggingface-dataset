# mjkenney/codi-ministral3-3b-instruct

## Resumen

CODI (Continuous Thought / Latent Reasoning) es un fine-tune de investigación sobre Ministral-3-3B-Instruct-2512-BF16, el modelo denso de 3 mil millones de parámetros que Mistral AI publicó en diciembre de 2025. Lo desarrolla el usuario independiente mjkenney y su tesis central es sustituir parte del razonamiento explícito en lenguaje natural por "pensamiento latente": representaciones continuas internas que el modelo computa antes de emitir la respuesta final, en lugar de cadenas de texto tipo "paso a paso". El objetivo declarado es la interpretabilidad y la investigación sobre razonamiento continuo, no el despliegue comercial.

El modelo hereda del base la arquitectura transformer densa de Ministral 3, con ventana de contexto de 128 000 tokens (256 000 en configuraciones extendidas), soporte multilingüe amplio y pesos en BF16. Sobre esa base, el autor añade el mecanismo CODI, que entrena al modelo para comprimir el razonamiento en un número fijo de vectores latentes antes de decodificar la respuesta. Al tratarse de un artefacto de investigación con cero descargas y publicación muy reciente, no hay benchmarks publicados ni validación independiente.

Su relevancia ahora es doble: por un lado explora una línea activa de investigación (latent reasoning, coconut-style continuous thoughts) que promete reducir el coste de inferencia frente a cadenas de pensamiento largas; por otro, demuestra que es posible prototipar estas ideas sobre modelos pequeños y abiertos de 3B en lugar de depender de modelos frontera cerrados. El acceso está restringido (gated) en Hugging Face y el repo ocupa 37 GB, lo que sugiere la presencia de múltiples checkpoints o pesos sin cuantizar.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer denso (base Ministral 3) con modulo de razonamiento latente CODI |
| Parametros totales | 3 000 millones (aproximado, heredado del base) |
| Parametros activos | No aplica (modelo denso) |
| Longitud de contexto | 128 000 tokens (heredado del base; no confirmado en la model card) |
| Tipos de cuantizacion | No disponible (repo en BF16; sin GGUF publicado) |
| Idiomas soportados | No disponible en la model card (el base Ministral 3 es multilingue) |
| Licencia | Apache 2.0 |
| Formato de pesos | Safetensors (BF16), tamano del repo 37 GB |

## Arquitectura y entrenamiento

El modelo parte de Ministral-3-3B-Instruct-2512-BF16, un transformer decoder-only denso con atención por ventanas deslizantes y RoPE, entrenado por Mistral AI con un pipeline de preentrenamiento masivo seguido de post-entrenamiento con SFT y preferencias. Sobre esa base, el autor introduce el mecanismo CODI: el modelo genera un conjunto de estados ocultos (pensamientos latentes) que se realimentan como tokens virtuales antes de la decodificación de la respuesta, de forma análoga a los enfoques de continuous thought y coconut. La idea es que el razonamiento intermedio no necesita materializarse como texto para ser efectivo.

No se especifica en la información disponible el volumen de tokens de entrenamiento del fine-tune, la composición del dataset, ni si se empleó RLHF o DPO adicional sobre el base. Tampoco se detalla el número exacto de pasos latentes, la pérdida utilizada ni si se congelaron capas durante el ajuste. El repo de 37 GB, muy superior al tamaño de un único checkpoint BF16 de 3B (~6 GB), indica que se publican varios pesos (posiblemente checkpoints intermedios, adaptadores o el modelo completo en distintas etapas). Toda esta información debería consultarse en la model card o el repositorio del autor, no disponible en la búsqueda realizada.

## Capacidades

- Generación de texto instructiva en varios turnos, heredada del base Ministral 3 Instruct.
- Razonamiento latente: el modelo computa estados internos continuos antes de responder, lo que permite estudiar si el razonamiento "oculto" mejora la precisión frente a cadenas explícitas.
- Razonamiento matemático y lógico de nivel medio, acotado por el tamaño de 3B.
- Generación de código y comprensión de instrucciones técnicas, limitada por la escala del modelo.
- Soporte multilingüe amplio, aunque no confirmado explícitamente en la model card de este fine-tune.
- Interpretabilidad: al exponer pensamientos latentes, es un banco de pruebas para analizar representaciones internas.
- No se confirma soporte de tool calling, function calling ni modo thinking explícito en esta variante; debe verificarse contra el base.

## Casos de uso

- Investigación en razonamiento latente: comparar la precisión del modelo con y sin pensamientos latentes sobre benchmarks de matemáticas y lógica, midiendo si la compresión de la cadena de pensamiento degrada o mejora el resultado.
- Estudios de interpretabilidad: extraer y visualizar los vectores latentes intermedios para analizar qué información codifica el modelo antes de responder, usando técnicas de probing o análisis de direcciones.
- Prototipado de decodificación eficiente: evaluar si el razonamiento latente reduce el número de tokens generados y, por tanto, la latencia y el coste por consulta frente a cadenas de pensamiento explícitas.
- Reproducción de experimentos académicos: servir como baseline reproducible sobre un modelo abierto de 3B para papers sobre continuous thought, evitando depender de APIs cerradas.
- Fine-tuning educativo: al ser un modelo pequeño y con licencia Apache 2.0, es adecuado para cursos y talleres donde se enseña a modificar el mecanismo de razonamiento de un transformer.
- Evaluación de robustez: analizar si el razonamiento latente es más o menos susceptible a alucinaciones y a ataques de prompt injection que el razonamiento explícito en texto.
- Desarrollo de agentes de bajo coste: integrar el modelo en pipelines donde el presupuesto de cómputo es limitado y se prefiere un razonamiento comprimido a una cadena larga.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la información disponible.

## Requisitos de hardware

- VRAM estimada en BF16: aproximadamente 6-7 GB solo para pesos, más 2-4 GB de KV cache según longitud de contexto; en la práctica, 12-16 GB para contextos moderados.
- VRAM estimada en cuantización 8-bit: aproximadamente 4 GB de pesos; en 4-bit, aproximadamente 2,5 GB.
- GPU recomendadas: A100 40/80 GB o H100 para entrenamiento y evaluación con contexto largo; RTX 4090 (24 GB) para inferencia BF16 con contexto medio; RTX 3090/4080 (16-24 GB) para cuantización 8-bit.
- Cabe en GPU de consumo: sí, en RTX 3060 12 GB con cuantización 4-bit u 8-bit, y en RTX 4090 sin cuantizar con contexto moderado.
- Opciones de despliegue: vLLM y TGI para serving BF16; llama.cpp y Ollama si se generan pesos GGUF (no publicados en el repo); transformers para investigación.
- Latencia y throughput: no disponibles. Al ser un modelo de 3B, se espera un throughput alto en A100 (cientos de tokens por segundo), pero el mecanismo de razonamiento latente añade pasos internos cuyo coste no está documentado.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Licencia | Enfoque | Disponibilidad |
|---|---|---|---|---|---|
| codi-ministral3-3b-instruct | 3B | 128k (heredado) | Apache 2.0 | Razonamiento latente sobre Ministral 3 | Gated, 0 descargas |
| Ministral-3-3B-Instruct-2512 | 3B | 128k | Apache 2.0 | Instruct generalista | Publico en HF |
| Llama 3.2 3B Instruct | 3B | 128k | Llama 3.2 Community | Instruct generalista | Publico en HF |
| Qwen2.5 3B Instruct | 3B | 32k | Apache 2.0 | Instruct generalista | Publico en HF |

La comparación directa de rendimiento no es posible porque no hay benchmarks publicados para CODI. Frente a los instruct generalistas de 3B, la diferencia es el mecanismo de razonamiento latente, que lo convierte en un artefacto de investigación más que en un modelo de producción.

## Limitaciones y advertencias

- Modelo de investigación con cero descargas y sin validación externa: no hay evidencia pública de que el razonamiento latente mejore al base.
- Riesgo alto de alucinación, agravado por el tamaño de 3B y por la posible falta de verificación de los pensamientos latentes.
- No se documentan sesgos; al heredar el base de Mistral, es probable que arrastre sesgos de sus datos de preentrenamiento.
- Idiomas soportados no confirmados en la model card de este fine-tune.
- Acceso restringido (gated): requiere aceptar condiciones en Hugging Face, lo que limita la reproducibilidad inmediata.
- Licencia Apache 2.0 permite uso comercial, pero el estado experimental y la falta de benchmarks desaconsejan producción sin evaluación propia.
- El repo de 37 GB puede contener checkpoints intermedios; verificar qué pesos son los finales antes de desplegar.
- No se confirma soporte de tool calling ni de modo thinking explícito en esta variante.
- El mecanismo de razonamiento latente puede complicar el debugging y la auditoría de las respuestas.

## Enlaces

- Hugging Face: https://huggingface.co/mjkenney/codi-ministral3-3b-instruct
- Modelo base: https://huggingface.co/mistralai/Ministral-3-3B-Instruct-2512-BF16
- No se han encontrado papers, blogs, repositorios ni demos adicionales en la búsqueda web.
