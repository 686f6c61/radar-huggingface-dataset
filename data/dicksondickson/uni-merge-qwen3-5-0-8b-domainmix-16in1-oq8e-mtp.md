# dicksondickson/Uni-Merge-Qwen3.5-0.8B-DomainMix-16in1-oQ8e-mtp

## Resumen

Uni-Merge-Qwen3.5-0.8B-DomainMix-16in1-oQ8e-mtp es una cuantizacion en 8 bits del modelo inclusionAI/Uni-Merge-Qwen3.5-0.8B-DomainMix-16in1, publicada por el usuario dicksondickson. El modelo original es un merge de dominio (16 en 1) derivado de la familia Qwen3.5 de Alibaba, con aproximadamente 0.8 mil millones de parametros. El checkpoint cuantizado esta orientado a ejecucion local en Apple Silicon mediante oMLX.

La relevancia de esta publicacion radica en su formato: cuantizacion oQe de 8 bits generada con oMLX 0.8.9 e imatrix, dejando los tensores importantes en bf16 para chips Apple M3 o posteriores. Esto permite ejecutar un modelo de 0.8B en equipos de consumo con memoria unificada de forma eficiente, manteniendo precision superior a cuantizaciones de 4 bits.

El repo ocupa 1.0 GB y se distribuye con licencia MIT, lo que facilita su uso comercial y su integracion en aplicaciones locales. No se han publicado datos detallados sobre entrenamiento, idiomas soportados ni benchmarks en la informacion disponible.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer (familia Qwen3.5; detalles de capas no disponibles) |
| Parametros totales | 0.8B (segun nombre del modelo; recuento sin verificar) |
| Parametros activos | no disponible (no se indica que sea MoE) |
| Longitud de contexto | no disponible |
| Tipos de cuantizacion | 8 bits (oQe con imatrix; tensores importantes en bf16) |
| Idiomas soportados | no disponible |
| Licencia | MIT |
| Formato de pesos | safetensors (formato MLX) |

## Arquitectura y entrenamiento

El modelo cuantizado hereda la arquitectura del modelo base inclusionAI/Uni-Merge-Qwen3.5-0.8B-DomainMix-16in1, que a su vez se construye sobre la familia Qwen3.5. Se trata, por tanto, de un transformer de aproximadamente 0.8B parametros. El sufijo "DomainMix-16in1" sugiere un proceso de model merging que combina 16 checkpoints especializados en dominios distintos, aunque la composicion concreta de esos dominios no se detalla en la model card.

La cuantizacion se realizo con oMLX 0.8.9 aplicando imatrix, un metodo de calibracion que reduce el error de cuantizacion en pesos sensibles. Los tensores considerados criticos se mantienen en bf16, lo que requiere chips Apple M3 o superiores (por el soporte nativo de bf16 en esa generacion). El sufijo "mtp" en el nombre podria referirse a multi-token prediction, aunque no se confirma en la informacion disponible.

## Capacidades

- Generacion de texto en un modelo compacto de 0.8B parametros.
- Ejecucion local en Apple Silicon mediante la libreria oMLX.
- Inferencia en 8 bits con precision mixta (bf16 en tensores importantes).
- Capacidades de razonamiento, codigo o matematicas derivadas de Qwen3.5: no detalladas en la model card, pero esperables por la familia base.
- Soporte de tool calling y agentes: no disponible en la informacion proporcionada.
- Capacidades multilingues: no disponible.
- Capacidades especiales (thinking mode, vision, audio): no disponible.

## Casos de uso

- Asistente local en macOS: el modelo puede ejecutarse en portatiles Apple Silicon mediante oMLX para tareas de generacion de texto y resumen sin enviar datos a la nube, gracias a su tamano de 0.8B y su formato MLX.
- Autocompletado y asistencia en editores: al ser un modelo pequeno y de baja latencia, puede integrarse como backend local en plugins de editores de codigo o texto en equipos con memoria unificada.
- Prototipado rapido de aplicaciones LLM: desarrolladores que quieran validar pipelines de generacion o clasificacion en local antes de escalar a modelos mayores pueden usar este checkpoint con coste cero de infraestructura.
- Investigacion sobre cuantizacion: el checkpoint sirve como referencia para estudiar el impacto de oQe con imatrix y bf16 en tensores criticos frente a cuantizaciones de 4 bits en Apple Silicon.
- Sistemas empotrados o perifericos: en dispositivos con recursos limitados que soporten MLX o conversiones equivalentes, el modelo puede embeberse para tareas simples de clasificacion o generacion controlada.
- Base para fine-tuning ligero: al tener licencia MIT y un tamano reducido, es viable hacer LoRA o ajuste completo en una sola GPU de consumo para dominios especificos.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible.

## Requisitos de hardware

- VRAM/residencia estimada: al tratarse de 0.8B en 8 bits con algunos tensores en bf16 y un repo de 1.0 GB, la inferencia requerira en torno a 1-1.5 GB de memoria unificada, aunque no se ha publicado una medicion oficial.
- GPU recomendadas: chips Apple M3 o posteriores (requisito explicito por el uso de bf16 en tensores importantes). No se confirma soporte en CUDA.
- Cabe en consumer GPU: si, en equipos Apple Silicon con memoria unificada; en GPUs NVIDIA de consumo no se garantiza sin reconvertir la cuantizacion.
- Opciones de despliegue: libreria oMLX (https://github.com/jundot/omlx); otros runtimes (vLLM, llama.cpp, Ollama, TGI) no se mencionan para este formato.
- Latencia y throughput: no disponibles.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Licencia | Formato | Notas |
|---|---|---|---|---|---|
| dicksondickson/Uni-Merge-Qwen3.5-0.8B-DomainMix-16in1-oQ8e-mtp | 0.8B | no disponible | MIT | safetensors (MLX, 8 bits) | Cuantizacion oQe para Apple Silicon |
| inclusionAI/Uni-Merge-Qwen3.5-0.8B-DomainMix-16in1 | 0.8B | no disponible | no disponible | safetensors (bf16) | Modelo base sin cuantizar |
| Qwen3.5-0.8B (familia oficial) | 0.8B | no disponible | no disponible | safetensors | Modelo original de la familia |

La comparativa se limita a las variantes conocidas de la misma familia; no se dispone de datos de rendimiento para comparar frente a alternativas como Llama 3.2 1B o Gemma 2 2B.

## Limitaciones y advertencias

- Sesgos conocidos: no disponibles; hereda los del modelo base y los datos de entrenamiento de Qwen3.5.
- Riesgo de alulcinacion: presente como en cualquier LLM de 0.8B, especialmente en tareas de conocimiento factual.
- Limitaciones de contexto o idioma: no se especifica la longitud de contexto ni los idiomas soportados.
- Restricciones de licencia: MIT permite uso comercial, pero conviene verificar la licencia del modelo base inclusionAI/Uni-Merge-Qwen3.5-0.8B-DomainMix-16in1, no disponible en la informacion.
- Dependencia de hardware: los tensores bf16 requieren Apple M3 o posteriores; en chips anteriores la ejecucion puede fallar o degradarse.
- Naturaleza experimental: 0 descargas y 1 like en el momento de la consulta; el checkpoint carece de validacion comunitaria y de benchmarks publicados.
- Pipeline sin especificar: la ficha de Hugging Face no declara pipeline, lo que dificulta la integracion automatica en frameworks estandar.

## Enlaces

- Hugging Face: https://huggingface.co/dicksondickson/Uni-Merge-Qwen3.5-0.8B-DomainMix-16in1-oQ8e-mtp
- Modelo base: https://huggingface.co/inclusionAI/Uni-Merge-Qwen3.5-0.8B-DomainMix-16in1
- Repositorio oMLX: https://github.com/jundot/omlx
