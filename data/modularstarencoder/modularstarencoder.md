# modularStarEncoder/ModularStarEncoder

## Resumen

ModularStarEncoder (MoSE, por sus siglas en ingles) es un encoder de tipo transformer bidireccional de 1.104 millones de parametros desarrollado en el contexto del proyecto MoSE ("Hierarchical Self-Distillation Enhances Early Layer Embeddings"), con autoria de Andrea Gurioli, Federico Pennino, Joao Monteiro y Maurizio Gabbrielli. Su proposito es la extraccion de representaciones (feature-extraction) y la clasificacion en contexto sobre codigo fuente y texto tecnico, empleando un backbone de 36 capas y cinco salidas condicionadas que comparten un unico decodificador de masked language modeling.

El modelo se entrena sobre `bigcode/the-stack-v2-train-full-ids` y se distribuye bajo licencia BigCode OpenRAIL-M v1. Su interes practico radica en la combinacion de un objetivo de enmascaramiento clasico (MLM) con un objetivo de clasificacion en contexto (lectura del ultimo token valido) y en la tecnica de self-distillation jerarquica que mejora las representaciones de las capas tempranas, util para tareas de recuperacion y clasificacion de codigo con presupuesto de contexto reducido (2.048 tokens).

La revision publicada en el Hub incorpora correcciones de atencion bidireccional para lotes con padding, serializacion de configuracion y gestion de salidas, y permite suministrar etiquetas de MLM y de clasificacion en contexto de forma independiente.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer encoder bidireccional con GQA (16 cabezas de query, 4 de key-value) |
| Parametros totales | 1.104.091.214 |
| Parametros activos | no disponible (no es MoE) |
| Longitud de contexto | 2.048 tokens |
| Tipos de cuantizacion | no disponible (pesos almacenados en BF16) |
| Idiomas soportados | no disponible |
| Licencia | bigcode-openrail-m (BigCode OpenRAIL-M v1) |
| Formato de pesos | safetensors |
| Bloques transformer | 36 |
| Ancho oculto | 1.024 |
| Ancho intermedio | 12.288 |
| Theta de RoPE | 999999.4420358813 |
| dtype almacenado | BF16 |
| Tamano del repositorio | 4,4 GB |
| Libreria | transformers (requiere `trust_remote_code`) |
| Pipeline | feature-extraction |

## Arquitectura y entrenamiento

El modelo es un encoder transformer bidireccional de 36 bloques con atencion de queries agrupadas (GQA), ancho oculto de 1.024 y ancho intermedio de 12.288. Dispone de un backbone de 36 capas y cinco salidas condicionadas que comparten un unico decodificador de masked language modeling; el clasificador en contexto lee el ultimo token valido de la secuencia. La longitud de contexto esta fijada en 2.048 tokens.

El preentrenamiento se realizo con un tamano de lote de 3,99 millones de tokens durante 245.000 pasos, procesando 1 billon de tokens sobre el dataset `bigcode/the-stack-v2-train-full-ids`. El entrenamiento y el ajuste se llevaron a cabo en 512 GPU NVIDIA Ampere de 64 GB en el superordenador Leonardo, con un coste aproximado de 450.000 horas-GPU. La innovacion principal es la self-distillation jerarquica descrita en el articulo MoSE (arXiv:2503.03008), orientada a mejorar la calidad de las representaciones en capas tempranas. El modelo admite dos objetivos independientes: etiquetas a nivel de token para MLM (con -100 en posiciones ignoradas) y `next_sentence_label` para clasificacion en contexto, sumando las perdidas disponibles con los pesos de salida originales. Las logits se exponen en `prediction_logits` y `seq_relationship_logits`.

## Capacidades

- Extraccion de caracteristicas (embeddings) a nivel de token y de secuencia para codigo y texto tecnico.
- Masked language modeling bidireccional con etiquetas a nivel de token.
- Clasificacion en contexto mediante la lectura del ultimo token valido, con una etiqueta de clase por ejemplo.
- Entrenamiento o ajuste conjunto de ambos objetivos con etiquetas independientes.
- Inspeccion de pesos de atencion cargando con `attn_implementation="eager"` y `output_attentions=True`.
- Acceso a estados ocultos intermedios mediante `output_hidden_states=True`.
- Manejo correcto de lotes con padding gracias a la atencion bidireccional corregida y a la mascara de atencion del tokenizador.
- No dispone de generacion de texto autoregresiva, tool calling, modo de razonamiento ni capacidades multimodales.

## Casos de uso

- Recuperacion de codigo (code retrieval): generar embeddings de fragmentos de codigo y de consultas en lenguaje natural para alimentar un indice vectorial; el modelo esta disenado para producir representaciones utiles con contexto de 2.048 tokens, suficiente para funciones y ficheros pequenos.
- Clasificacion de codigo por lenguaje, dominio o calidad: usar la salida de clasificacion en contexto leyendo el ultimo token valido tras anadir el delimitador `<cls>`, por ejemplo para etiquetar automaticamente repositorios.
- Deteccion de codigo defectuoso o vulnerable: ajustar el objetivo de MLM y el de clasificacion en contexto sobre pares (fragmento, etiqueta) para construir un clasificador binario de riesgo.
- Completado de mascaras para analisis estatico: emplear el decodificador MLM para predecir tokens enmascarados en plantillas de codigo y validar hipotesis de tipos o identificadores.
- Generacion de embeddings para busqueda semantica en documentacion tecnica: el encoder bidireccional con RoPE de theta elevado produce representaciones estables para similitud coseno en corpus de documentacion.
- Filtrado de datasets de codigo: clasificar en contexto fragmentos de `the-stack-v2` para descartar contenido de baja calidad antes de entrenar otros modelos.
- Analisis de similitud entre funciones: extraer el estado oculto del ultimo token valido y comparar funciones para detectar duplicados o clones de codigo.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible. La model card indica explicitamente que las metricas de recuperacion no se han vuelto a medir para esta revision y remite al articulo arXiv:2503.03008 para los benchmarks historicos.

## Requisitos de hardware

- VRAM estimada para inferencia en BF16: aproximadamente 2,2 GB para los pesos (1.104 millones de parametros a 2 bytes) mas activaciones y cache de atencion; en la practica, entre 3 y 4 GB para lotes pequenos con 2.048 tokens de contexto.
- En cuantizacion de 8 bits: alrededor de 1,1 GB de pesos; en 4 bits, en torno a 0,6 GB (no se distribuyen ficheros GGUF oficiales, la cuantizacion requeriria conversion propia).
- GPU recomendadas: cualquier GPU con 4 GB o mas de VRAM; cabe en GPU de consumo como RTX 3060, RTX 4060, RTX 4070 y RTX 4090. Para entrenamiento o ajuste fino se recomiendan A100 40/80 GB o H100.
- El entrenamiento original se realizo en 512 GPU NVIDIA Ampere de 64 GB (Leonardo).
- Opciones de despliegue: `transformers` con `trust_remote_code=True` y `attn_implementation="sdpa"` (o `"eager"` si se necesitan pesos de atencion). No hay soporte documentado para vLLM, llama.cpp, Ollama ni TGI en la informacion disponible.
- Entorno de referencia: PyTorch 2.6.0 y Transformers 4.57.6.
- Latencia y throughput: no disponible.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Tarea | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| ModularStarEncoder (MoSE) | 1.104 M | 2.048 | Feature extraction / MLM / clasificacion en contexto | bigcode-openrail-m | Hugging Face, requiere `trust_remote_code` |
| CodeBERT (base) | 125 M | 512 | Embeddings de codigo, MLM | MIT | Hugging Face |
| GraphCodeBERT | 125 M | 512 | Embeddings de codigo con flujo de datos | MIT | Hugging Face |
| StarEncoder | no disponible en la informacion | no disponible | Embeddings de codigo | BigCode OpenRAIL-M | Hugging Face |

ModularStarEncoder es aproximadamente 8,8 veces mayor que CodeBERT base y cuadruplica su ventana de contexto, a costa de un mayor consumo de VRAM y de la necesidad de ejecutar codigo remoto. Frente a StarEncoder, comparte licencia y dominio de aplicacion, pero no se dispone de datos comparativos de rendimiento en la informacion proporcionada.

## Limitaciones y advertencias

- Requiere `trust_remote_code=True`: es imprescindible revisar el codigo del modelo antes de habilitarlo, tal como advierte la propia model card.
- La licencia BigCode OpenRAIL-M v1 incluye restricciones de uso; es necesario revisar `LICENSE.md` antes de un despliegue comercial.
- Ventana de contexto limitada a 2.048 tokens: los ficheros o funciones mas largos deben truncarse antes de anadir `<cls>`, lo que puede perder informacion relevante.
- No es un modelo generativo: no produce texto libre ni soporta tool calling, agentes o razonamiento multi-paso.
- Riesgo de alucinacion en las predicciones MLM: los tokens enmascarados se completan de forma probabilistica y no deben tratarse como hechos verificados.
- Sesgos: no se documentan analisis de sesgo en la informacion disponible; el entrenamiento sobre The Stack v2 hereda los sesgos del codigo publico de GitHub.
- Idiomas soportados no disponibles: el modelo se entrena sobre codigo y texto tecnico, por lo que su cobertura linguistica natural es limitada y no verificada.
- Las metricas de recuperacion no se han vuelto a medir para esta revision; no hay garantia de que el rendimiento actual coincida con el del checkpoint fuente.
- El checkpoint fuente esta fijado en una revision concreta del Hub; para reproducibilidad conviene fijar la revision en ambas cargas (tokenizador y modelo).

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/modularStarEncoder/ModularStarEncoder
- Checkpoint fuente: https://huggingface.co/modularStarEncoder/ModularStarEncoder/tree/55b8daf50908a6ec60e77534e8579b2d13837c58
- Articulo MoSE (arXiv:2503.03008): https://arxiv.org/abs/2503.03008
- Articulo Leonardo (arXiv:2307.16885): https://arxiv.org/abs/2307.16885
- Dataset de entrenamiento: https://huggingface.co/datasets/bigcode/the-stack-v2-train-full-ids
- Licencia BigCode OpenRAIL-M v1: https://huggingface.co/modularStarEncoder/ModularStarEncoder/blob/main/LICENSE.md
