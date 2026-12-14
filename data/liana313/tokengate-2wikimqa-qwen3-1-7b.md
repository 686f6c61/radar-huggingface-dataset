# liana313/tokengate-2wikimqa-qwen3-1.7b

## Resumen

TokenGate 2WikiMultihopQA es un adaptador de eficiencia de inferencia para el modelo Qwen3-1.7B, desarrollado por el usuario liana313 y asociado al artículo arXiv:2610.26754. No se trata de un modelo base nuevo, sino de un par formado por una compuerta de poda de tokens de la KV-cache (gate layer 1) y un adaptador LoRA acoplado (r16, alpha 32, sobre las proyecciones q/v de todas las capas), entrenados conjuntamente para tareas de razonamiento multihop sobre contexto largo.

El objetivo del artefacto es reducir el coste de memoria y computo asociado a la KV-cache cuando se procesan contextos extensos, descartando tokens poco relevantes mediante una compuerta aprendida de extremo a extremo. El entrenamiento se realizo sobre un corpus derivado de Wikipedia completa con la estructura del dataset 2WikiMultihopQA (mfqa_2wiki_wiki) y la evaluacion se hizo sobre la tarea LongBench 2wikimqa, lo que lo orienta especificamente a preguntas que requieren agregar informacion de multiples pasajes.

El checkpoint publicado corresponde al paso 33000 de una receta iso convergida, seleccionado por ser el que maximiza la precision en el conjunto de test retenido con contexto completo. El repositorio ocupa 0,1 GB y se distribuye bajo licencia Apache 2.0, heredando la base Qwen3-1.7B. Es relevante para quienes investigan tecnicas de compresion de KV-cache y quieran reproducir o comparar frente al baseline SFT sin compuerta publicado por el mismo autor.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer decoder-only (Qwen3-1.7B) con compuerta de poda de KV-cache y adaptador LoRA (r16, alpha 32, q/v en todas las capas) |
| Parametros totales | 1,7 mil millones (modelo base); parametros del adaptador y de la compuerta no disponibles |
| Parametros activos | no aplica (no es MoE) |
| Longitud de contexto | no disponible (heredada de Qwen3-1.7B; no especificada en la informacion) |
| Tipos de cuantizacion | no disponible |
| Idiomas soportados | no disponible |
| Licencia | Apache 2.0 |
| Formato de pesos | `gate_step33000.pt` y `lora_step33000.pt` (checkpoints PyTorch, no safetensors ni GGUF) |

## Arquitectura y entrenamiento

El artefacto combina dos componentes sobre el modelo base Qwen3-1.7B. Por un lado, una compuerta de poda de tokens de la KV-cache situada en la capa 1, entrenada de extremo a extremo para decidir que entradas de la cache se conservan durante la generacion. Por otro, un adaptador LoRA de rango 16 y alpha 32 aplicado sobre las proyecciones de query y value de todas las capas, que se entrena de forma acoplada con la compuerta para que el modelo se adapte al patron de tokens retenidos. Los ficheros se emparejan por nombre (`gate_step33000.pt` + `lora_step33000.pt`) y los metadatos de la compuerta registran el modelo base y la capa de la compuerta.

El entrenamiento se realizo sobre el corpus mfqa_2wiki_wiki, descrito como un gemelo multihop de 2WikiMultihopQA construido sobre la Wikipedia completa, y la evaluacion se llevo a cabo sobre la tarea 2wikimqa de LongBench. El checkpoint publicado corresponde al paso 33000 de una receta iso convergida, seleccionado por maximizar la precision en test retenido con contexto completo entre los pasos guardados. No se especifican en la informacion disponible el numero total de tokens de entrenamiento, la composicion detallada del dataset ni si se aplicaron fases de RLHF o DPO.

## Capacidades

- Generacion de texto condicionada a contexto largo, con poda selectiva de la KV-cache para reducir memoria durante la inferencia.
- Razonamiento multihop sobre multiples pasajes, orientado especificamente a preguntas que requieren agregar evidencia dispersa en el contexto.
- Poda aprendida de tokens de la KV-cache mediante compuerta en la capa 1, entrenada de extremo a extremo junto al adaptador LoRA.
- Adaptacion LoRA sobre las proyecciones q/v de todas las capas del modelo base Qwen3-1.7B.
- Carga integrada mediante la libreria TokenGate (`load_model`).
- Capacidades generales heredadas de Qwen3-1.7B (generacion, codigo, matematicas): no verificadas en la informacion disponible para este checkpoint.
- Soporte de tool calling, function calling, agentes, vision, audio o modo thinking: no disponible en la informacion proporcionada.

## Casos de uso

- Evaluacion de tecnicas de compresion de KV-cache: sirve como checkpoint de referencia para medir la perdida de precision al podar tokens en tareas multihop, comparando contra el baseline SFT sin compuerta del mismo autor.
- Preguntas multihop sobre documentacion extensa: el modelo esta entrenado para agregar evidencia de varios pasajes, por lo que encaja en escenarios de QA sobre corpus con multiples documentos relacionados.
- Despliegue en entornos con memoria limitada: la poda de KV-cache reduce el coste de mantener contextos largos, lo que facilita servir el modelo en GPUs de gama media.
- Reproduccion de resultados de investigacion: el par gate+LoRA y el paso 33000 permiten replicar los benchmarks del articulo arXiv:2610.26754.
- Analisis comparativo de metodos de eficiencia: util para contrastar poda de tokens frente a otras tecnicas (cuantizacion de KV-cache, attention lineal) sobre una base de 1,7B.
- Prototipado de pipelines de retrieval-augmented generation: el modelo puede recibir contextos largos recuperados y responder preguntas que exigen combinar fragmentos, con menor huella de memoria que el modelo base sin poda.
- Docencia y experimentacion: al ocupar 0,1 GB el repositorio y apoyarse en una base pequena, es adecuado para laboratorios donde se estudia el efecto de la poda en la calidad de la generacion.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible. La model card menciona que el checkpoint fue seleccionado por maximizar la precision en test retenido con contexto completo sobre LongBench 2wikimqa, pero no incluye las cifras numericas.

## Requisitos de hardware

- VRAM estimada para inferencia: no disponible en la informacion proporcionada. Como referencia orientativa, un modelo de 1,7B en precision completa requiere del orden de 3,4 GB solo para pesos, a lo que hay que sumar la KV-cache; la cuantizacion a 8 o 4 bits reduciria esa cifra, pero no se confirma soporte en este checkpoint.
- GPU recomendadas: no disponible. Por tamano, el modelo base Qwen3-1.7B es desplegable en GPUs de consumo, pero la informacion no confirma requisitos especificos para este artefacto.
- Cabe en GPU de consumo: previsiblemente si, dado el tamano del modelo base, aunque no se especifica en la informacion disponible.
- Opciones de despliegue: la model card indica carga mediante la libreria TokenGate (`from tokengate import load_model`). No se menciona soporte para vLLM, llama.cpp, Ollama ni TGI, y el formato de pesos (`.pt`) no es directamente compatible con esos runners sin conversion.
- Latencia y throughput estimados: no disponible.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Enfoque | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| TokenGate 2wikimqa Qwen3-1.7B | 1,7B + LoRA/gate | no disponible | Poda de KV-cache + LoRA | Apache 2.0 | Hugging Face (liana313) |
| TokenGate SFT base 2wikimqa Qwen3-1.7B | 1,7B + LoRA | no disponible | Baseline SFT sin compuerta | Apache 2.0 | Hugging Face (liana313) |
| Qwen3-1.7B | 1,7B | no disponible | Modelo base sin poda | Apache 2.0 | Hugging Face (Qwen) |

La comparacion cuantitativa de rendimiento entre estos tres artefactos no esta disponible en la informacion proporcionada.

## Limitaciones y advertencias

- Especializacion estrecha: el entrenamiento y la evaluacion se centran en 2WikiMultihopQA y LongBench 2wikimqa, por lo que el rendimiento en otras tareas no esta validado.
- Dependencia de la libreria TokenGate: la carga requiere el paquete `tokengate` y el emparejamiento correcto de `gate_step33000.pt` con `lora_step33000.pt`; no es un checkpoint autonomo.
- Formato de pesos en `.pt`: no es directamente compatible con runners estandar como llama.cpp, Ollama o vLLM sin conversion, lo que limita el despliegue en produccion.
- Riesgo de alucinacion: inherente a los modelos de 1,7B y agravado por la poda de contexto, que puede descartar evidencia relevante si la compuerta yerra.
- Sesgos conocidos: no documentados en la informacion disponible; se heredan los del corpus de Wikipedia y los del modelo base Qwen3-1.7B.
- Idiomas soportados: no especificados; el entrenamiento se realizo sobre un corpus derivado de Wikipedia, presumiblemente en ingles, pero no se confirma.
- Licencia Apache 2.0: permite uso comercial, pero el autor no ofrece garantias sobre el comportamiento del artefacto en dominios distintos al de entrenamiento.
- Ausencia de benchmarks publicados en la model card: la seleccion del checkpoint se justifica por criterio interno, sin cifras verificables en el repositorio.
- Repositorio con 0 descargas y 0 likes en el momento de la consulta: no hay evidencia de validacion por parte de la comunidad.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/liana313/tokengate-2wikimqa-qwen3-1.7b
- Baseline SFT sin compuerta: https://huggingface.co/liana313/tokengate-sftbase-2wikimqa-qwen3-1.7b
- Articulo: https://arxiv.org/abs/2610.26754
- Repositorio de la libreria TokenGate: https://github.com/token-gate-llms/TokenGate
- Modelo base: https://huggingface.co/Qwen/Qwen3-1.7B
