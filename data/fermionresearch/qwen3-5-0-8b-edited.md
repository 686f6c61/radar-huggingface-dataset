# FermionResearch/Qwen3.5-0.8B-edited

## Resumen

FermionResearch/Qwen3.5-0.8B-edited es un ajuste fino quirúrgico del modelo Qwen/Qwen3.5-0.8B, desarrollado por Fermion Research. No se trata de un reentrenamiento ni de un fine-tuning convencional: los autores han modificado únicamente 2.048 pesos de la red, correspondientes a las columnas de salida de dos neuronas MLP en la capa 19 (`model.language_model.layers.19.mlp.down_proj.weight`, columnas 353 y 803, 1.024 pesos cada una). El resto de pesos, la configuración y el tokenizador son idénticos al modelo base.

El objetivo del edit es mejorar el razonamiento matemático: según la model card, la precisión en MATH-500 pasa del 6,5 % del modelo base al 32,0 % con este ajuste, manteniendo el modo thinking y el mismo template de chat. El modelo conserva la modalidad image-text-to-text del pipeline original, con 873.438.784 parámetros totales y licencia Apache-2.0.

Es relevante porque demuestra que una intervención extremadamente localizada (menos del 0,0003 % de los pesos) puede producir una mejora sustancial en una tarea de razonamiento, y porque el método de edición de neuronas procede de un agente de IA desarrollado por Fermion Research, que planean publicar como open source.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer (familia Qwen3.5, multimodal image-text-to-text); detalles completos no disponibles |
| Parametros totales | 873.438.784 |
| Parametros activos | no disponible (no se indica que sea MoE) |
| Longitud de contexto | no disponible (la evaluacion usa hasta 32.768 tokens nuevos de generacion) |
| Tipos de cuantizacion | no disponible (la evaluacion se realizo en bf16) |
| Idiomas soportados | no disponible |
| Licencia | Apache-2.0 |
| Formato de pesos | safetensors (libreria transformers) |

## Arquitectura y entrenamiento

El modelo parte de Qwen/Qwen3.5-0.8B, un transformer multimodal de la familia Qwen3.5 con pipeline image-text-to-text. Sobre esa base, el ajuste no consiste en entrenamiento adicional: se han modificado 2.048 pesos, concretamente las columnas 353 y 803 de la matriz `down_proj` de la capa 19 del bloque MLP del modelo de lenguaje. Cada columna corresponde a la salida de una neurona MLP y tiene 1.024 pesos. Todo lo demas (configuracion, tokenizador, resto de capas) permanece idéntico.

El edit fue descubierto por un agente de IA que utiliza el framework de edicion de neuronas de Fermion Research, anunciado como proximamente open source. La model card no detalla el dataset de entrenamiento original de Qwen3.5-0.8B ni si hubo RLHF/DPO en la base; esa informacion corresponde al modelo original y no se reproduce aqui. La innovacion tecnica destacable es el propio metodo de edicion localizada de neuronas, que actua sobre pesos concretos sin reentrenar el modelo.

## Capacidades

- Generacion de texto y razonamiento paso a paso en modo thinking, con soporte del template de chat del modelo base.
- Razonamiento matematico mejorado: la model card reporta un salto de 6,5 % a 32,0 % en MATH-500.
- Capacidad multimodal image-text-to-text heredada del pipeline del modelo base.
- Soporte de tool calling / function calling: no disponible en la informacion proporcionada.
- Soporte de agentes y razonamiento multi-paso: el modo thinking permite cadenas de razonamiento largas (hasta 32.768 tokens nuevos en la evaluacion), aunque no se documenta integracion especifica de agentes.
- Capacidades multilingues: no disponible.
- Capacidades especiales: edicion de pesos orientada a matematicas; el resto de capacidades son las del modelo base Qwen3.5-0.8B.

## Casos de uso

- Razonamiento matematico asistido: el modelo puede resolver problemas de MATH-500 con razonamiento paso a paso en modo thinking, lo que lo hace util para tutoria matematica o generacion de soluciones explicadas. Es adecuado por la mejora medida en esa tarea concreta.
- Investigacion sobre edicion de neuronas: sirve como caso de estudio reproducible de como un cambio en dos neuronas MLP altera el rendimiento en matematicas, util para equipos que investigan interpretabilidad y edicion de pesos.
- Generacion de cadenas de razonamiento largas: con hasta 32.768 tokens nuevos de generacion, puede emplearse en tareas que requieren derivaciones extensas, aunque hay que vigilar el limite de tokens.
- Prototipado multimodal de bajo coste: al ser un modelo de 873 millones de parametros con pipeline image-text-to-text, puede desplegarse en entornos con recursos limitados para experimentar con entrada imagen-texto.
- Evaluacion comparativa de metodos de edicion: util para contrastar el enfoque de Fermion Research con el de otros agentes de edicion de pesos (por ejemplo, el de MIT CSAIL citado en la model card).
- Docencia y divulgacion: ejemplo practico de que un ajuste minimo y localizado puede producir mejoras medibles, adecuado para explicar conceptos de ML a estudiantes.

## Benchmarks y rendimiento

| Modelo | MATH-500 accuracy |
|---|---|
| Qwen/Qwen3.5-0.8B (base) | 6,5 % |
| FermionResearch/Qwen3.5-0.8B-edited | 32,0 % |

Ajustes de evaluacion segun la model card: los 500 problemas de MATH-500, 4 muestras por problema (2.000 muestras), modo thinking activado con el template de chat del modelo, sufijo de prompt "Please reason step by step, and put your final answer within \boxed{}.", hasta 32.768 tokens nuevos, temperatura 0,6, top_p 0,95, top_k 20, presence penalty 1,5, pesos en bf16. La respuesta final en el bloque boxed tras el bloque de thinking se comprueba con math-verify; las muestras que alcanzan el limite de tokens cuentan como incorrectas. Es una unica ejecucion de test. La mayoria de los fallos del modelo base son muestras que alcanzan el limite de tokens (93,5 % de las muestras base, 36,3 % en este modelo).

Para comparacion, la model card cita que el agente de edicion de pesos de MIT CSAIL reporto 14,1 % con 25 pasadas y 48,1 % con 50 pasadas y una edicion de 131.072 pesos.

No se han publicado otros resultados de benchmarks (MMLU, HumanEval, GSM8K, etc.) en la informacion disponible.

## Requisitos de hardware

- VRAM estimada para inferencia: no disponible de forma oficial. Con 873 millones de parametros, en bf16 los pesos ocupan aproximadamente 1,75 GB; en cuantizaciones de 8 bits o 4 bits el requisito seria menor, aunque no se documentan cuantizaciones para este modelo.
- GPU recomendadas: no disponible en la informacion proporcionada.
- Cabe en GPU consumer: por tamano (873 M de parametros) es plausible que quepa en GPUs consumer con suficiente VRAM, pero no hay datos oficiales que lo confirmen.
- Opciones de despliegue: transformers (libreria indicada en la model card); otras opciones como vLLM, llama.cpp, Ollama o TGI no se mencionan.
- Latencia y throughput estimados: no disponible.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | MATH-500 | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| FermionResearch/Qwen3.5-0.8B-edited | 873.438.784 | no disponible | 32,0 % | Apache-2.0 | Hugging Face |
| Qwen/Qwen3.5-0.8B | no disponible (modelo base) | no disponible | 6,5 % | Apache-2.0 | Hugging Face |
| Edicion de pesos de MIT CSAIL (citada) | no disponible | no disponible | 14,1 % (25 pasadas) / 48,1 % (50 pasadas) | no disponible | no disponible |

La comparacion se limita a los datos citados en la model card. No se dispone de informacion sobre otros modelos de tamano similar para comparar parametros, contexto o rendimiento.

## Limitaciones y advertencias

- La evaluacion es una unica ejecucion de test sobre MATH-500; no hay validacion repetida ni intervalos de confianza, por lo que la cifra de 32,0 % debe tomarse con cautela.
- El 36,3 % de las muestras de este modelo alcanzan el limite de tokens y cuentan como incorrectas, lo que sugiere problemas de terminacion en cadenas de razonamiento largas.
- El modelo base tiene un rendimiento muy bajo en MATH-500 (6,5 %); la mejora es relativa a una base debil.
- Sesgos conocidos: no disponible.
- Riesgo de alucinacion: no documentado especificamente; al ser un modelo pequeno (873 M de parametros) el riesgo en tareas fuera de matematicas puede ser relevante, pero no hay datos.
- Limitaciones de contexto o idioma: no disponible; no se documentan idiomas soportados.
- Restricciones de licencia: Apache-2.0, uso comercial permitido segun la licencia del modelo base; consultar el texto completo de la licencia enlazado en la model card.
- Caveat para produccion: el modelo solo ha sido validado en MATH-500 en modo thinking; no hay datos de rendimiento en otras tareas ni de robustez en produccion.
- El metodo de edicion de neuronas de Fermion Research no esta publicado todavia (anunciado como proximamente open source), lo que limita la reproducibilidad del proceso.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/FermionResearch/Qwen3.5-0.8B-edited
- Modelo base: https://huggingface.co/Qwen/Qwen3.5-0.8B
- Licencia del modelo base: https://huggingface.co/Qwen/Qwen3.5-0.8B/blob/main/LICENSE
- Blog de investigacion de Fermion Research: https://fermionresearch.com/research/mapping-every-neuron-in-qwen3-8b/
