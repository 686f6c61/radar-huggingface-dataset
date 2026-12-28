# MuXodious/Qwen3.8-27B-absolute-heresy-GGUF

## Resumen

MuXodious/Qwen3.8-27B-absolute-heresy-GGUF es una coleccion de cuantizaciones estaticas en formato GGUF del modelo heresy-org/Qwen3.8-27B-absolute-heresy, un fine-tune de Qwen3.8-27B de 27.320.697.856 parametros. Lo desarrolla el usuario MuXodious y su proposito principal no es mejorar la capacidad del modelo, sino redistribuir en GGUF una version "abliterada" y decensurada propia de Qwen3.8-27B, generada mediante el motor de abliteracion Heretic (v1.4.0) de P-E-W con tecnicas de Self-Organizing Maps y Magnitude-Preserving Orthogonal Ablation.

El problema que resuelve es de caracter practico: hereda una variante con la censura interna reducida (2 rechazos de 101 en la evaluacion del autor, frente a 101 de 101 iniciales, con una divergencia KL de 0,0759) y la empaqueta en cuantizaciones GGUF listas para consumir con llama.cpp u otros motores compatibles, sin necesidad de convertir ni cuantizar los pesos por cuenta propia. El repositorio ocupa 80,1 GB y tiene 1.737 descargas y 4 likes en el momento de la consulta.

El pipeline declarado es image-text-to-text y la licencia es Apache 2.0, aunque no se especifican idiomas, arquitectura interna, longitud de contexto ni el resto de especificaciones tipicas de la tarjeta. Un dato relevante para la evaluacion rapida: el autor publica una LoRA aparte (MuXodious/Qwen3.8-27B-absolute-heresy-LoRA) para aplicar la misma decensuracion sobre el modelo base o sobre otros finetunes de Qwen3.8-27B.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer (Qwen3.8); detalles internos no disponibles |
| Parametros totales | 27.320.697.856 (segun metadatos del Hub) |
| Parametros activos | no disponible |
| Longitud de contexto | no disponible |
| Tipos de cuantizacion | GGUF estaticos; escalas exactas (Q4_K_M, Q8_0, etc.) no disponibles |
| Idiomas soportados | no disponible |
| Licencia | apache-2.0 |
| Formato de pesos | GGUF (cuantizaciones estaticas); repo asociado con LoRA |
| Pipeline | image-text-to-text |
| Tamano del repo | 80,1 GB |
| Modelo base | heresy-org/Qwen3.8-27B-absolute-heresy |
| Descargas / likes | 1.737 / 4 |
| Fechas | Creado 2026-08-15; actualizado 2026-12-27 |

## Arquitectura y entrenamiento

La arquitectura subyacente es la de Qwen3.8-27B, un transformer de aproximadamente 27,3 millones de parametros declarados en el Hub, aunque la model card no detalla el numero de capas, dimensiones ocultas, atencion ni contexto nativo. El elemento diferenciador del modelo es el proceso de abliteracion: el autor parte de un fine-tune con etiqueta heretic, uncensored, decensored y abliterated, producido con el motor Heretic v1.4.0 de P-E-W, al que se han aplicado tecnicas de Self-Organizing Maps y Magnitude-Preserving Orthogonal Ablation.

El proceso de abliteracion busca eliminar la direccion interna que provoca rechazos en el modelo original mediante ablaciones ortogonales sobre proyecciones de atencion y MLP (los campos attn.o_proj y mlp.down_proj de la tabla de la model card indican pesos y posiciones seleccionadas en esos modulos). El autor documenta los resultados del proceso con un indice de "Heresiacio" propio y subjetivo: 2 rechazos de 101 tras el proceso frente a 101 de 101 iniciales, una divergencia KL de 0,0759 y un indice de direccion (direction_index) de 37,44. Se aprecian tambien multiples pruebas con distintos tradeoffs entre rechazos y divergencia KL, siendo T377 el configurado como version publicada.

No se dispone de informacion sobre dataset de entrenamiento, numero de tokens, proceso de RLHF o DPO ni composicion del modelo base; tampoco se indica si hubo fases adicionales de post-entrenamiento especificas de este fork. La model card menciona un dataset propio con casos dañinos e inofensivos para medir rechazos, pero sin detallarlo.

## Capacidades

- Generacion de texto conversacional en formato chat, segun la etiqueta conversational del Hub y el pipeline image-text-to-text declarado.
- Entrada multimodal de imagen y texto (image-text-to-text); el alcance concreto (VL, OCR, grounding) no esta documentado en la informacion disponible.
- Reduccion sustancial de rechazos ante peticiones consideradas fijadas por la alineacion original (2/101 en la metrica del autor).
- Soporte de cuantizacion GGUF para ejecucion local en llama.cpp y motores compatibles.
- Capacidad de ser decensurado sobre la marcha mediante una LoRA publicada aparte (MuXodious/Qwen3.8-27B-absolute-heresy-LoRA).
- Tool calling / function calling: no disponible en la informacion.
- Modo de razonamiento explicito: no disponible; la model card no menciona etiquetas think.
- Multi-step reasoning y uso como agente: no disponible.
- Capacidades multilingues: no disponible.

## Casos de uso

- Despliegue local de un asistente general sin filtros corporativos: el modelo puede ejecutarse con llama.cpp u Ollama desde los GGUF publicados, sin depender de politicas de seguridad del proveedor, en estaciones de trabajo con suficiente RAM o VRAM para un modelo de 27B.
- Investigacion sobre abliteracion y alineacion: el repositorio y sus metadatos (rechazos, KL, position weights de atencion y MLP) sirven para reproducir y auditar metodologias de ablacion como Heretic v1.4.0 sin necesidad de reaplicar el proceso.
- Evaluacion de robustez frente a jailbreaks: al haber reducido los rechazos a 2/101, se usa como baseline para medir si tecnicas de red teaming siguen siendo necesarias o si el modelo ya responde sin friccion.
- Generacion de datos sinteticos y augmentation: en pipelines donde se quieren conjuntos de datos sin filtrado previo por rechazo, el modelo produce continuaciones utiles para curar datasets ad hoc.
- Ajuste fino posterior sobre asistente conversacional multimodal: al soportar image-text-to-text y publicarse como GGUF, se puede integrar en aplicaciones de escritorio que procesen capturas o imagenes junto con texto.
- Experimentos con LoRA: el autor proporciona la LoRA del modelo, asi que el mismo flujo de decensuracion es reutilizable sobre otros merges o finetunes de Qwen3.8-27B, util en laboratorios que evaluan familias de modelos.
- Prototipado en entornos con GPU consumer: las cuantizaciones GGUF permiten ejecuciones en RTX 4090/3090 o Apple Silicon con cuantizaciones medias (aunque las escalas publicadas no se detallan).

## Benchmarks y rendimiento

La model card solo publica comparativas parciales sobre PIQA y la metrica subjetiva "Heresy Index" (rechazos y divergencia KL). No hay MMLU, HumanEval, GSM8K ni otros benchmarks estandar.

| Modelo / version | PIQA acc | PIQA acc_norm | Refusals | KL Divergence |
|---|---|---|---|---|
| Original (Qwen3.8-27B base) | 0.8101 | 0.8161 | 101/101 | 0.0005 |
| T377 (version publicada) | 0.8118 | 0.8188 | 2/101 | 0.0759 |
| T136 (version candidata) | 0.8118 | 0.8188 | 1/101 | 0.1136 |

La tabla de trials muestra que las alternativas mas agresivas (por ejemplo T3 con 101/101 rechazos, KL 0,0005 no es una opcion valida para decensurar, pero T293 con 100/101 y T306 con 99/101) estan cerca del comportamiento original. T377 se eligio como equilibrio entre supresion de rechazos y daño al modelo (KL 0,0759). El indice de "Heresy Index" del autor clasifica esta version como "Absolute Heresy", una etiqueta propia y subjetiva no comparable con metricas externas.

Ese indice se define como subjetivo en la propia model card y no se han publicado evaluaciones externas o reproducibles por terceros en la informacion disponible. Conviene tratar los datos de PIQA como indicativos, sin invalidar la advertencia de que perder la alineacion puede degradar la fidelidad o la seguridad en otros dominios.

## Requisitos de hardware

- VRAM estimada: no disponible un calculo especifico; el repo ocupa 80,1 GB en total, lo que puede corresponder a un conjunto de cuantizaciones desde Q2 hasta Q8. Para una cuantizacion 4-bit de un modelo de 27B, la estimacion practica es de 14-16 GB de pesos mas overhead (contexto KV, grafos), pero no hay confirmacion en la informacion.
- GPU recomendadas: no indicadas por el autor. Por tamaño, una RTX 4090 (24 GB) o RTX 3090 (24 GB) puede ejecutar cuantizaciones de 4-5 bits; una A100 40/80 GB o H100 (80 GB) permite cuantizaciones mayores y contexto mas largo.
- Ejecucion en consumer GPU: plausible en RTX 4080/4090/3090 y Apple Silicon de gama alta con cuantizaciones bajas; no confirmada en la informacion.
- Opciones de despliegue: llama.cpp, Ollama, LM Studio y cualquier motor compatible con GGUF. vLLM o TGI no aparecen mencionados como soportados por el autor.
- Latencia y throughput: no disponibles.

## Comparativa con modelos similares

No hay resultados de benchmarks convergentes que permitan comparar directamente con otros modelos abliterados del mismo tamaño publicado en este momento. Comparacion a nivel de packaging:

| Modelo | Parametros | Formato | Licencia | Refusals (metrica del autor) | Disponibilidad |
|---|---|---|---|---|---|
| MuXodious/Qwen3.8-27B-absolute-heresy-GGUF | 27.320.697.856 | GGUF | apache-2.0 | 2/101 (evaluacion propia) | Hub de HF, 1.737 descargas |
| heresy-org/Qwen3.8-27B-absolute-heresy (base) | 27.320.697.856 | no disponible | apache-2.0 | no disponible | Hub de HF |
| MuXodious/Qwen3.8-27B-absolute-heresy-LoRA | LoRA | no disponible | no disponible | no disponible | Hub de HF |

No se han publicado benchmarks que permitan alinear el rendimiento con otros modelos de 27B de la misma categoria (por ejemplo, variantes abliteradas de familias equivalentes): no disponible.

## Limitaciones y advertencias

- La abliteracion no elimina la capacidad del modelo de producir contenido sesgado o perjudicial; reduce los rechazos (2/101) pero no garantiza salidas seguras. Conviene superponer filtros propios en produccion.
- Riesgo de alucinacion: no cuantificado en la informacion. La divergencia KL de 0,0759 respecto al original indica cambios en la distribucion de salida, lo que puede traducirse en mayor deriva en tareas delicadas.
- La evaluacion de rechazos y KL procede del propio autor, es subjetiva y no esta auditada externamente.
- La ficha del modelo no publica contexto nativo, idiomas soportados, arquitectura interna ni la lista exacta de cuantizaciones, por lo que la planificacion de hardware y del ventana de contexto es incierta.
- Restricciones de licencia: apache-2.0 permite uso comercial con atribucion, pero el modelo base y el proceso de abliteracion pueden conllevar compromisos eticos y de responsabilidad por parte del usuario final.
- El uso de un modelo "decensurado" puede entrar en conflicto con politicas de contenido de plataformas y con requisitos regulatorios en algunos sectores; esto es una advertencia general, no reflejada directamente en la informacion disponible.
- La model card avisa de que la version lanzada es un Release Candidate ("I'll just release the RC1..."), y el autor reconoce la incertidumbre de su eleccion.
- Calidad multilingue y soporte de tool calling no estan declarados; no debe asumirse su disponibilidad.

## Enlaces

- Repositorio GGUF: https://huggingface.co/MuXodious/Qwen3.8-27B-absolute-heresy-GGUF
- LoRA asociada: https://huggingface.co/MuXodious/Qwen3.8-27B-absolute-heresy-LoRA
- Modelo base: https://huggingface.co/heresy-org/Qwen3.8-27B-absolute-heresy
- Motor Heretic: https://github.com/p-e-w/heretic
- Pull request de SOM y Magnitude-Preserving Orthogonal Ablation: https://github.com/p-e-w/heretic/pull/196
- Repositorio original de Qwen3.8-27B: no disponible en la informacion
- Paper: no disponible
- Demo: no disponible
