# AcronAI/wendy-core-v5-1-e3-ep2

## Resumen

Wendy-core-v5-1-e3-ep2 es un ajuste fino (fine-tune) publicado por AcronAI sobre la arquitectura Qwen3-VL, un modelo multimodal de tipo image-text-to-text. El repositorio contiene 8.767.123.696 parametros en formato safetensors y ocupa 17,5 GB, lo que situa al modelo en la franja de los 8-9 mil millones de parametros, un tamano manejable para despliegue en infraestructura moderada. La model card es extremadamente escasa: se limita a indicar que se trata de un fine-tune entrenado con Unsloth y TRL, sin detallar el dataset, el numero de tokens de entrenamiento ni los hiperparametros empleados.

El modelo se distribuye bajo licencia Apache 2.0, lo que permite uso comercial sin restricciones significativas, y declara unicamente el idioma ingles. La pipeline declarada es image-text-to-text, coherente con la base Qwen3-VL, por lo que cabe esperar capacidades de vision y lenguaje, aunque el autor no documenta ninguna de ellas de forma explicita.

La relevancia de esta ficha es limitada pero concreta: se trata de un modelo recien publicado (diciembre de 2026) con cero descargas y un solo like en el momento de la consulta, sin benchmarks ni documentacion tecnica. Cualquier evaluacion en produccion deberia partir de una validacion empirica propia, dado que no existe informacion publicada sobre su rendimiento real.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Qwen3-VL (transformer multimodal image-text-to-text) |
| Parametros totales | 8.767.123.696 |
| Parametros activos | no disponible (no se declara como MoE) |
| Longitud de contexto | no disponible |
| Tipos de cuantizacion | no disponible (pesos publicados en safetensors; compatible con cuantizacion posterior via herramientas estandar) |
| Idiomas soportados | en (ingles) |
| Licencia | apache-2.0 |
| Formato de pesos | safetensors |

## Arquitectura y entrenamiento

La arquitectura de base es Qwen3-VL, un transformer multimodal que procesa imagenes y texto de forma conjunta para tareas image-text-to-text. El repositorio no documenta la configuracion interna (numero de capas, dimensiones ocultas, atencion, vision encoder), por lo que los detalles arquitectonicos deben consultarse en la documentacion oficial de la familia Qwen3-VL y no en esta model card.

En cuanto al entrenamiento, la unica informacion disponible es que el fine-tune se realizo con Unsloth y la libreria TRL de Hugging Face, lo que sugiere un ajuste supervisado (SFT) o posiblemente DPO/ORPO sobre la base, pero el autor no especifica el metodo, el volumen de datos, la composicion del dataset ni si hubo etapas de alineamiento adicionales. Tampoco se documenta ninguna innovacion tecnica propia del fine-tune. El campo base_model apunta al propio repositorio, lo que impide identificar con certeza el checkpoint original de Qwen3-VL sobre el que se partio.

## Capacidades

- Generacion de texto conversacional en ingles, segun la pipeline declarada.
- Procesamiento de imagenes y texto combinados (image-text-to-text), heredado de la base Qwen3-VL.
- Generacion de codigo y matematicas: plausible por la familia base, pero no documentado por el autor.
- Tool calling / function calling: no documentado.
- Soporte de agentes y razonamiento multi-paso: no documentado.
- Capacidades multilingues: limitadas al ingles segun la model card.
- Capacidades especiales (modo thinking, audio, video): no documentadas.

## Casos de uso

- Descripcion automatica de imagenes en ingles: el modelo puede recibir una imagen y generar una descripcion textual, aprovechando la pipeline image-text-to-text heredada de Qwen3-VL. Adecuado para catalogacion de imagenes en pipelines internos donde el ingles sea suficiente.
- Asistente conversacional multimodal en ingles: integrable en interfaces de chat que acepten imagenes y texto, con la ventaja de un tamano de 8,7 B parametros que permite despliegue en una sola GPU de 24 GB en cuantizacion de 8 bits.
- Extraccion de informacion de documentos escaneados: recibir una imagen de factura o formulario y devolver texto estructurado, siempre que se valide empiricamente la calidad del fine-tune en esta tarea.
- Prototipado rapido de aplicaciones vision-lenguaje: al ser Apache 2.0 y estar en safetensors, se puede cargar con transformers y servir con TGI sin friccion legal ni de formato.
- Fine-tune posterior sobre dominio propio: al ser un checkpoint ya ajustado y con licencia permisiva, sirve como punto de partida para especializaciones adicionales con Unsloth o TRL.
- Evaluacion comparativa interna: util como baseline multimodal de ~8,7 B en pruebas A/B frente a otros modelos de la misma franja, dado su bajo coste de inferencia.
- Traduccion o generacion en ingles dentro de flujos de trabajo donde el resto de idiomas los cubra otro componente del sistema.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible.

## Requisitos de hardware

- VRAM estimada para inferencia: aproximadamente 17,5 GB en FP16/BF16 (coincide con el tamano del repo); en cuantizacion de 8 bits, en torno a 9-10 GB; en 4 bits, en torno a 5-6 GB, mas el overhead del vision encoder y del contexto.
- GPU recomendadas: A100 40/80 GB, H100 para throughput alto; L40S o A6000 para despliegue en FP16; RTX 4090 (24 GB) suficiente para FP16 en una sola tarjeta.
- Cabe en GPU de consumo: si, en RTX 4090 (24 GB) en FP16 y en RTX 3090/4080 (16 GB) en cuantizacion de 8 o 4 bits, con margen limitado para contexto largo.
- Opciones de despliegue: transformers (libreria declarada), text-generation-inference (tag endpoints_compatible), vLLM y llama.cpp/Ollama mediante conversion a GGUF (no se distribuye GGUF oficial).
- Latencia y throughput estimados: no disponibles; no hay mediciones publicadas.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Licencia | Disponibilidad | Notas |
|---|---|---|---|---|---|
| AcronAI/wendy-core-v5-1-e3-ep2 | 8,77 B | no disponible | Apache 2.0 | Hugging Face | Fine-tune multimodal sin benchmarks |
| Qwen3-VL (base oficial) | segun variante | segun variante | segun variante oficial | Hugging Face | Base sobre la que se ajusta; documentacion completa |
| Qwen2.5-VL 7B | ~7 B | 128 K (segun model card oficial) | Apache 2.0 | Hugging Face | Alternativa multimodal madura y documentada |
| Llama 3.2 11B Vision | ~11 B | 128 K (segun model card oficial) | Llama Community License | Hugging Face | Alternativa multimodal con licencia mas restrictiva |

La comparativa se limita a parametros y licencia, ya que no hay datos de rendimiento publicados para el modelo de AcronAI.

## Limitaciones y advertencias

- Ausencia total de benchmarks: no hay evidencia publicada de calidad en ninguna tarea; cualquier uso en produccion requiere evaluacion propia.
- Model card practicamente vacia: no se documenta dataset, metodo de entrenamiento ni hiperparametros, lo que impide auditar el fine-tune.
- Solo ingles declarado: no apto para produccion en castellano u otros idiomas sin validacion adicional.
- Riesgo de alucinacion: inherente a los modelos generativos; sin datos de alineamiento (RLHF/DPO) documentados no se puede estimar su magnitud.
- Sesgos desconocidos: al no publicarse la composicion del dataset de ajuste, no es posible evaluar sesgos de genero, raza o dominio.
- Campo base_model autorreferenciado: no se identifica el checkpoint original de Qwen3-VL, lo que complica la trazabilidad.
- Adopcion nula: cero descargas y un like en el momento de la consulta; no hay comunidad ni issues que permitan contrastar experiencias.
- Licencia Apache 2.0: permite uso comercial, pero no exime de validar el cumplimiento de las licencias de los datos de entrenamiento originales, que no se documentan.

## Enlaces

- Hugging Face: https://huggingface.co/AcronAI/wendy-core-v5-1-e3-ep2
- Unsloth (herramienta de entrenamiento citada): https://github.com/unslothai/unsloth
- TRL (libreria de Hugging Face citada): https://github.com/huggingface/trl
