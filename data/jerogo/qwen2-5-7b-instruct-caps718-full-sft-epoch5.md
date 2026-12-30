# jerogo/Qwen2.5-7B-Instruct-CAPS718-Full-SFT-Epoch5

## Resumen

Qwen2.5-7B-Instruct-CAPS718-Full-SFT-Epoch5 es un ajuste fino completo (full-parameter SFT) del modelo Qwen2.5-7B-Instruct de Alibaba, publicado por el usuario jerogo en Hugging Face. El modelo se especializa en razonamiento matematico y se entrena con un conjunto de 718 problemas de matematicas generados mediante el metodo CAPS, con soluciones supervisadas derivadas de Qwen3-4B. El checkpoint corresponde a la epoca 5 de entrenamiento y conserva todos los parametros del modelo base en BF16.

La relevancia de este modelo radica en su eficiencia de entrenamiento: con menos de 720 ejemplos de entrenamiento consigue mejoras notables en tareas de razonamiento matematico respecto al modelo base. Segun la model card, la precision global en matematicas pasa del 54,3% al 64,8%, y en el dominio de MATH el pass@1 sube del 62,8% al 74,4%. Es un ejemplo de como la supervision orientada a capacidades permite que un modelo mas pequeno (Qwen3-4B) ensene a uno mas grande (Qwen2.5-7B).

El modelo mantiene la arquitectura y el contexto de Qwen2.5-7B-Instruct (32.768 tokens) y se distribuye bajo licencia Apache 2.0, lo que facilita su uso comercial y su integracion en pipelines de inferencia con Transformers y text-generation-inference.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer decoder-only (familia Qwen2.5) |
| Parametros totales | 7.615.616.512 (7,62 mil millones) |
| Parametros activos | No aplica (modelo denso) |
| Longitud de contexto | 32.768 tokens |
| Tipos de cuantizacion | No disponible (el checkpoint se publica en BF16; no se documentan cuantizaciones oficiales) |
| Idiomas soportados | No disponible |
| Licencia | Apache 2.0 |
| Formato de pesos | Safetensors (cuatro shards en BF16) y tokenizer |

## Arquitectura y entrenamiento

El modelo hereda la arquitectura transformer decoder-only de Qwen2.5-7B-Instruct, con 7,62 mil millones de parametros y una ventana de contexto de 32.768 tokens. El ajuste fino se realizo sobre la revision `a09a35458c702b33eeacc393d103063234e8bc28` del modelo base, con entrenamiento supervisado de parametros completos (full-parameter SFT) en una unica GPU NVIDIA H200.

El conjunto de entrenamiento CAPS contiene 744 problemas de matematicas con soluciones desarrolladas a partir de borradores de Qwen3-4B. Se seleccionaron 718 ejemplos cuyas respuestas finales pasaron revision y cuyas secuencias completas cabian en la ventana de contexto; los 26 restantes se usaron para validacion. El entrenamiento duro 5 epocas (225 actualizaciones, tamano de lote efectivo 16) con AdamW, tasa de aprendizaje maxima de 1e-5, 5% de warmup y decaimiento coseno. La perdida cubre la respuesta del asistente y excluye el prompt, con 8.560.025 tokens objetivo por epoca. El modelo utiliza marcadores de estilo s1 para separar las secciones de razonamiento y respuesta final (etiquetas think y answer), que deben conservarse al decodificar.

## Capacidades

- Generacion de texto y razonamiento matematico avanzado, con mejoras especificas en problemas de MATH, AIME y HMMT.
- Razonamiento multi-paso estructurado mediante secciones diferenciadas de pensamiento y respuesta final.
- Generacion de codigo y resolucion de problemas de programacion (mejora de 16,0% a 22,0% en el dominio Code segun la model card).
- Capacidades en dominios especializados como finanzas (10,0% a 35,0%), medicina (28,0% a 61,0%) y derecho (72,0% a 84,0%), segun los datos reportados.
- Conversacion multi-turno mediante plantilla de chat (`apply_chat_template`).
- Compatibilidad con text-generation-inference y endpoints de Hugging Face.
- Soporte de tool calling y function calling: no disponible en la informacion proporcionada.
- Capacidades de vision o audio: no disponibles.

## Casos de uso

- Resolucion de problemas matematicos de competicion: el modelo esta especializado en problemas de MATH, AIME y HMMT, con un presupuesto de generacion de 32.768 tokens que permite cadenas de razonamiento largas. Es adecuado para tutoria automatica o generacion de soluciones paso a paso.
- Generacion de codigo asistida: aunque la mejora en codigo es moderada (+6 pp), el modelo puede integrarse en asistentes de programacion que requieran razonamiento previo a la respuesta.
- Analisis financiero automatizado: el incremento reportado en el dominio Finance (+25 pp) lo hace util para tareas de interpretacion de datos financieros y calculos con contexto largo.
- Apoyo a la toma de decisiones en entornos legales o medicos: las mejoras reportadas en Law (+12 pp) y Medicine (+33 pp) permiten usarlo como asistente de primera linea en consultas documentales, siempre con supervision humana.
- Evaluacion comparativa de tecnicas de SFT: por su documentacion detallada del protocolo de entrenamiento y evaluacion, sirve como referencia reproducible para investigar ajuste fino con pocos ejemplos.
- Investigacion sobre destilacion entre modelos: el caso de Qwen3-4B supervisando a Qwen2.5-7B lo convierte en un ejemplo practico para estudiar transferencia de capacidades entre modelos de distinto tamano.
- Despliegue en entornos con requisitos de licencia permisiva: al estar bajo Apache 2.0, puede utilizarse en productos comerciales sin restricciones adicionales.

## Benchmarks y rendimiento

Los resultados reportados en la model card comparan el modelo con el base Qwen2.5-7B-Instruct y con una variante LoRA en la epoca 5:

| Dominio / grupo | Base | LoRA epoca 5 | Full epoca 5 |
|---|---:|---:|---:|
| Math (pass@1) | 62,8% | No disponible | 74,4% |
| Code | 16,0% | No disponible | 22,0% |
| Finance | 10,0% | No disponible | 35,0% |
| Medicine | 28,0% | No disponible | 61,0% |
| Law | 72,0% | No disponible | 84,0% |
| Foundational (MATH L1-2) | 55/60 | 55/60 | 58/60 |
| Intermediate (MATH L3-4) | 47/60 | 48/60 | 54/60 |
| Hard (MATH L5, AIME, HMMT) | 12/90 | 17/90 | 24/90 |
| Overall (210 problemas) | 114/210 (54,3%) | 120/210 (57,1%) | 136/210 (64,8%) |

El mayor incremento se produce en MATH Level 5, donde el modelo resuelve 16/30 problemas frente a 9/30 del base. En AIME 2026 resuelve 6/30 frente a 2/30. El protocolo de evaluacion cubre 30 problemas de cada uno de los cinco niveles de MATH-500, ambos examenes de AIME 2026 y 30 problemas de HMMT de febrero de 2025, con temperatura 0,7, top-p 0,8, top-k 20 y penalizacion de repeticion 1,05.

## Requisitos de hardware

- VRAM estimada para inferencia en BF16: aproximadamente 15,2 GB de pesos, por lo que se necesitan al menos 16-20 GB de VRAM segun el overhead de activaciones y la longitud de contexto.
- En cuantizacion de 8 bits: alrededor de 8 GB de VRAM; en 4 bits: aproximadamente 4-5 GB (cuantizaciones no oficiales, generadas por la comunidad).
- GPU recomendadas: NVIDIA H200 o A100 para entrenamiento; para inferencia, RTX 4090 (24 GB) en BF16 con contexto moderado, o GPUs de 16 GB en cuantizacion.
- Compatibilidad con GPU de consumo: si, en tarjetas con 24 GB o mas en BF16, o con cuantizacion en tarjetas de 8-12 GB.
- Opciones de despliegue: Transformers (documentado en la model card con `AutoModelForCausalLM` y `device_map="auto"`), text-generation-inference y endpoints de Hugging Face. No se documenta soporte especifico para vLLM, llama.cpp u Ollama.
- Latencia y throughput: no disponibles.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Math pass@1 | Licencia |
|---|---|---|---|---|
| Qwen2.5-7B-Instruct (base) | 7,62B | 32.768 | 62,8% | Apache 2.0 |
| Qwen2.5-7B-Instruct-CAPS718-Full-SFT-Epoch5 | 7,62B | 32.768 | 74,4% | Apache 2.0 |
| Qwen3-4B | 4B | No disponible | No disponible | No disponible |

La comparativa se limita al modelo base y a Qwen3-4B, mencionado como fuente de supervision. No se dispone de datos de benchmarks de otros modelos de tamano similar en la informacion proporcionada.

## Limitaciones y advertencias

- Sesgos conocidos: no se documentan sesgos especificos; al derivar de Qwen2.5-7B-Instruct, hereda los sesgos del modelo base.
- Riesgo de alucinacion: la model card advierte que una respuesta final correcta puede proceder de una derivacion invalida, por lo que la evaluacion automatica puede sobreestimar la calidad del razonamiento.
- Limitaciones de contexto: el presupuesto de 32.768 tokens es compartido entre prompt, tokens generados y guia; las respuestas truncadas no reciben credito.
- Limitaciones de idioma: la model card no especifica los idiomas soportados; el entrenamiento se centra en problemas matematicos en ingles.
- Restricciones de licencia: Apache 2.0 permite uso comercial sin restricciones adicionales, pero el modelo base Qwen2.5-7B-Instruct tiene su propia licencia Apache 2.0.
- Caveats para produccion: el modelo esta especializado en matematicas y dominios concretos; su rendimiento en tareas generales de conversacion no se documenta. Requiere conservar los tokens especiales al decodificar para separar las secciones de razonamiento y respuesta. El checkpoint es de epoca 5, sin garantia de que sea el mejor punto de la curva de entrenamiento.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/jerogo/Qwen2.5-7B-Instruct-CAPS718-Full-SFT-Epoch5
- Modelo base: https://huggingface.co/Qwen/Qwen2.5-7B-Instruct
- Figura de resultados (pass@1): https://huggingface.co/jerogo/Qwen2.5-7B-Instruct-CAPS718-Full-SFT-Epoch5/blob/main/figure_pass_at_1.png
- Figura de resultados por dificultad: https://huggingface.co/jerogo/Qwen2.5-7B-Instruct-CAPS718-Full-SFT-Epoch5/blob/main/github.png
