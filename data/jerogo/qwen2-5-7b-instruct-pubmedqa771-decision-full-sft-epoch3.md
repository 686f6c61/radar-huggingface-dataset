# jerogo/Qwen2.5-7B-Instruct-PubMedQA771-Decision-Full-SFT-Epoch3

## Resumen

Qwen2.5-7B-Instruct-PubMedQA771-Decision-Full-SFT-Epoch3 es un ajuste fino completo (full SFT) del modelo Qwen/Qwen2.5-7B-Instruct, publicado por el usuario jerogo en Hugging Face. El checkpoint pertenece a una serie de modelos especializados por dominio (math, code, finance, medicine y law) entrenados con la metodología CAPS, orientada a razonamiento y toma de decisiones en un dominio concreto. En este caso, el dominio es medicina biomédica, con foco en PubMedQA y razonamiento de decisión clínica.

El modelo conserva la arquitectura y el tamaño del Qwen2.5-7B-Instruct original: 7.615.616.512 parámetros en BF16, distribuidos en cuatro shards de safetensors (15,2 GB de repositorio). Se entrenó durante tres épocas completas de ajuste supervisado, con un máximo de 720 ejemplos generados por CAPS por dominio. El resultado reportado por el autor es una mejora de pass@1 en medicina del 28,0% al 61,0% (+33,0 puntos porcentuales) respecto al modelo base.

Su relevancia actual es doble: por un lado, muestra cómo un ajuste fino pequeño y dirigido puede producir ganancias sustanciales en tareas de dominio limitado; por otro, ofrece un punto de partida reproducible bajo licencia Apache 2.0 para experimentos de razonamiento biomédico con un modelo de 7B parámetros desplegable en hardware de consumo.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer decoder-only (Qwen2) |
| Parametros totales | 7.615.616.512 |
| Parametros activos | No aplica (modelo denso) |
| Longitud de contexto | No disponible en la informacion proporcionada (el modelo base Qwen2.5-7B-Instruct soporta hasta 131.072 tokens; no se especifica si se conserva) |
| Tipos de cuantizacion | BF16 en el repositorio; no se publican versiones cuantizadas (GGUF, AWQ, GPTQ no disponibles) |
| Idiomas soportados | Ingles (en) |
| Licencia | Apache 2.0 |
| Formato de pesos | safetensors (4 shards, 15,2 GB) |

## Arquitectura y entrenamiento

El modelo es un ajuste fino de todos los parámetros (full-parameter SFT) sobre Qwen2.5-7B-Instruct, un transformer decoder-only denso de 7,6 mil millones de parámetros con atención causal estándar y tokenizador propio de la familia Qwen2.5. No se introduce ningún cambio arquitectónico respecto al modelo base: se mantiene la plantilla de chat original de Qwen2.5-7B-Instruct y se recomienda usarla tal cual.

El entrenamiento consistió en SFT supervisado durante tres épocas sobre un conjunto de ejemplos generados mediante la metodología CAPS (no más de 720 ejemplos para el dominio de medicina). El autor no detalla la composición del dataset, el número total de tokens ni si se aplicaron técnicas de RLHF o DPO; tampoco se documenta ninguna innovación técnica adicional como decodificación especulativa o atención lineal. El nombre del checkpoint ("PubMedQA771-Decision-Full-SFT-Epoch3") sugiere que el conjunto de entrenamiento está vinculado a PubMedQA con 771 ejemplos orientados a decisión, pero se trata de una inferencia a partir del identificador, no de un dato confirmado en la model card.

## Capacidades

- Generación de texto en inglés y ajuste específico para comprensión lectora biomédica y razonamiento de decisión médica.
- Respuesta a preguntas de tipo PubMedQA (sí/no/indeterminado) y razonamiento multi-paso sobre evidencia biomédica.
- Conversación multi-turno mediante la plantilla de chat heredada de Qwen2.5-7B-Instruct.
- Razonamiento estructurado y generación de explicaciones sobre decisiones médicas en un entorno de evaluación.
- Capacidades generales de código, matemáticas y tool calling heredadas del modelo base Qwen2.5-7B-Instruct, aunque el ajuste no se ha validado en esos dominios.
- No se documentan capacidades de visión, audio ni modo de pensamiento (etiquetas think) específicas para este checkpoint.

## Casos de uso

- Evaluación de investigación en PubMedQA y benchmarks de razonamiento médico: el modelo está entrenado explícitamente para este tipo de tareas y reporta un pass@1 del 61,0% frente al 28,0% del base, por lo que sirve como punto de comparación reproducible en experimentos académicos.
- Extracción de conclusiones a partir de literatura biomédica: dado un resumen de artículo científico, el modelo puede clasificar y justificar la respuesta a preguntas de evidencia, útil en pipelines de revisión sistemática asistida.
- Prototipado de asistentes de lectura de artículos científicos: con la plantilla de chat de Qwen2.5 y 7B parámetros, es viable desplegar un sistema de preguntas y respuestas sobre corpus biomédicos en entornos de investigación sin GPU de datacenter.
- Estudio de ajuste fino eficiente por dominio: el checkpoint documenta cómo 720 ejemplos generados producen una mejora de +33 pp, lo que lo convierte en referencia metodológica para experimentos de SFT con presupuesto de datos reducido.
- Generación de datos sintéticos para entrenamiento biomédico: el modelo puede producir razonamientos etiquetados como parte de la generación de conjuntos de entrenamiento CAPS en dominios adyacentes, siempre que se revise la calidad de la salida.
- Benchmarking comparativo de modelos médicos de 7B: permite medir hasta qué punto un ajuste específico de dominio supera al base en tareas biomédicas frente a otros modelos de tamaño similar.
- Análisis de sensibilidad de hiperparámetros: al estar disponible el checkpoint de la época 3, sirve para estudios de sobreajuste y degradación general respecto al modelo base en dominios no médicos.

## Benchmarks y rendimiento

Los únicos datos publicados corresponden al benchmark de la suite CAPS (pass@1). El autor reporta resultados del modelo base y de los checkpoints por dominio de la serie CAPS; para este checkpoint (Medicine) la métrica es 61,0% frente al 28,0% del modelo base.

| Dominio | Base (Qwen2.5-7B-Instruct) | CAPS (serie) | Ganancia |
|---|---|---|---|
| Math | 62,8% | 74,4% | +11,7 pp |
| Code | 16,0% | 22,0% | +6,0 pp |
| Finance | 10,0% | 35,0% | +25,0 pp |
| Medicine | 28,0% | 61,0% | +33,0 pp |
| Law | 72,0% | 84,0% | +12,0 pp |

La tabla refleja la serie CAPS completa, no solo este checkpoint; el valor de Medicine (61,0%) corresponde al modelo descrito en esta ficha. No se han publicado resultados de MMLU, HumanEval, GSM8K ni de otros benchmarks estándar en la información disponible, por lo que no se pueden reportar comparaciones directas con modelos externos a la suite.

## Requisitos de hardware

- VRAM estimada para inferencia en BF16: aproximadamente 15,2 GB solo para pesos, más KV cache y activaciones; en la práctica se necesitan en torno a 18-20 GB para secuencias moderadas.
- Cuantización: no se publican versiones GGUF, AWQ ni GPTQ; el autor no ofrece conversiones.
- GPU recomendadas: A100 40/80 GB, H100, L40S o dos RTX 4090 en paralelo para BF16. En una RTX 4090 única (24 GB) cabe con secuencias cortas en BF16, con margen ajustado.
- GPU de consumo: sí cabe en RTX 4090 (24 GB) en BF16 con cuidado del KV cache; en RTX 3090 (24 GB) en condiciones similares. En GPUs de 16 GB sería necesario cuantizar a 8 bits, lo que no está documentado por el autor.
- Opciones de despliegue: transformers (`AutoModelForCausalLM.from_pretrained` con `device_map="auto"`), text-generation-inference (tag `text-generation-inference` y `endpoints_compatible`), y cualquier stack compatible con safetensors. No hay GGUF para llama.cpp ni Ollama.
- Latencia y throughput: no disponibles en la información proporcionada. Para un modelo denso de 7,6B, el rendimiento será similar al de Qwen2.5-7B-Instruct con la misma configuración de hardware y cuantización.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Rendimiento citado | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| Qwen2.5-7B-Instruct-PubMedQA771-Decision-Full-SFT-Epoch3 | 7,6B | No disponible (base hasta 131.072) | 61,0% pass@1 Medicine (suite CAPS) | Apache 2.0 | Hugging Face, 2 descargas |
| Qwen/Qwen2.5-7B-Instruct | 7,6B | 131.072 tokens | 28,0% pass@1 Medicine (suite CAPS) | Apache 2.0 | Hugging Face |
| OpenBioLLM-8B | 8B | 8.192 tokens (según model card pública) | No disponible en esta búsqueda | Llama 3 (uso médico permitido) | Hugging Face |
| BioMistral-7B | 7,4B | 4.096 tokens | No disponible en esta búsqueda | Apache 2.0 | Hugging Face |

La comparativa con modelos biomédicos como OpenBioLLM-8B o BioMistral-7B es estructural, ya que no se dispone de resultados equivalentes de la suite CAPS para esos modelos en la información proporcionada. En términos de contexto, el base Qwen2.5-7B-Instruct supera ampliamente a los modelos biomédicos de su tamaño; el checkpoint hereda esa arquitectura, aunque el autor no confirma explícitamente que la ventana extendida esté preservada.

## Limitaciones y advertencias

- Uso clínico restringido: la model card advierte explícitamente que el modelo es de investigación y no debe usarse para diagnóstico clínico ni para dar consejo médico.
- Sesgos y calidad de datos: el ajuste se realizó sobre un conjunto sintético generado por CAPS con hasta 720 ejemplos; no se documentan controles de sesgo, diversidad de la fuente ni evaluación de seguridad clínica.
- Riesgo de alucinación: como todo modelo generativo de 7B ajustado, puede fabricar referencias, conclusiones o cifras biomédicas; no se han realizado evaluaciones de veracidad factual en la model card.
- Cobertura idiomática limitada: el modelo está etiquetado solo para inglés; el uso en castellano o en otros idiomas no está validado.
- Sobreajuste posible: al ser la época 3 de un SFT completo con pocos ejemplos, el rendimiento en dominios no médicos (código, matemáticas, tool calling) puede degradarse respecto al base; el autor no publica esas métricas para este checkpoint concreto.
- Sin cuantizaciones oficiales: la ausencia de versiones GGUF, AWQ o GPTQ obliga a inferencia en BF16 o a convertir pesos por cuenta propia.
- Señales de adopción muy bajas: 2 descargas y 0 likes en el momento de la consulta; no existen evaluaciones independientes ni feedback de la comunidad.
- Licencia Apache 2.0: permite uso comercial sin restricciones legales, pero la responsabilidad de un uso indebido en contextos sanitarios recae íntegramente en el usuario.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/jerogo/Qwen2.5-7B-Instruct-PubMedQA771-Decision-Full-SFT-Epoch3
- Modelo base: https://huggingface.co/Qwen/Qwen2.5-7B-Instruct
- Figura de resultados CAPS (pass@1): ./figure_pass_at_1.png (en el repositorio del modelo)
- Vector de la figura: ./figure_pass_at_1.pdf (en el repositorio del modelo)
- Paper o artículo asociado a la metodología CAPS: no disponible en la información proporcionada
- Repositorio de código de CAPS: no disponible en la información proporcionada
- Demo o endpoint público: no disponible en la información proporcionada
