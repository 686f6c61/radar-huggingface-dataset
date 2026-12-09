# Davizig10jojo/qwen2.5-0.5b-cpt-shard-1

## Resumen

qwen2.5-0.5b-cpt-shard-1 es un checkpoint intermedio de un proceso de continual pre-training (CPT) sobre el modelo base Qwen2.5-0.5B, desarrollado por el usuario Davizig10jojo. El objetivo del proyecto es adaptar el modelo original de Alibaba al portugues brasileno mediante entrenamiento continuado sobre texto en ese idioma. Se trata del segundo shard de un plan que contempla 500 millones de tokens repartidos en 20 shards de 25 millones cada uno, retomando desde el checkpoint anterior (shard-0).

El modelo conserva la arquitectura transformer decoder-only de Qwen2.5-0.5B, con 494.032.768 parametros en float32 y una licencia Apache-2.0 heredada del modelo base. No es un modelo instruido: completa texto, no mantiene conversaciones. Su relevancia es acotada y experimental, ya que se publica como punto de reanudacion para el siguiente shard del pipeline, no como un modelo listo para produccion.

La model card documenta un descenso de loss en el holdout de 2,527 a 2,4717 tras procesar 40,9 millones de tokens en 12.735 segundos (3.214 tokens/s) sobre una unica GPU en Kaggle con Unsloth. El modelo tiene cero descargas y cero likes en el momento de la consulta, lo que refleja su caracter de artefacto de investigacion en curso.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer decoder-only (Qwen2) |
| Parametros totales | 494.032.768 |
| Parametros activos | no aplica (no es MoE) |
| Longitud de contexto | no disponible |
| Tipos de cuantizacion | no disponible (pesos publicados en float32) |
| Idiomas soportados | portugues (pt) |
| Licencia | Apache-2.0 |
| Formato de pesos | safetensors |

## Arquitectura y entrenamiento

El modelo parte de Qwen2.5-0.5B, un transformer decoder-only con atencion causal estandar, y aplica continual pre-training sobre texto en portugues brasileno. El entrenamiento se ejecuto en Kaggle con Unsloth sobre una unica GPU, dentro del notebook `davirediske/cpt-qwen2-5-0-5b-pt-br` (version 10). Este shard procesó 40,9 millones de tokens en 12.735 segundos, con un throughput de 3.214 tokens/s, y el loss en el holdout descendio de 2,527 a 2,4717.

El proyecto sigue un plan de 500 millones de tokens dividido en 20 shards de 25 millones cada uno. Este checkpoint es el shard 1 y sirve como punto de reanudacion para el shard 2, con las variables `RESUME_FROM="Davizig10jojo/qwen2.5-0.5b-cpt-shard-1"` y `START_SHARD=2`. No se documenta la composicion exacta del dataset de entrenamiento, ni si hubo fases de RLHF, DPO o ajuste supervisado. Tampoco se describen innovaciones tecnicas adicionales mas alla del uso de Unsloth para eficiencia en memoria.

## Capacidades

- Generacion de texto por completacion: al ser un modelo base no instruido, continua secuencias de texto en lugar de responder a instrucciones.
- Modelado de lenguaje en portugues brasileno: el CPT busca mejorar la fluidez y cobertura lexica en ese idioma respecto al modelo original.
- Razonamiento basico y generacion de codigo heredados de Qwen2.5-0.5B, aunque sin garantias tras el CPT parcial.
- No soporta tool calling ni function calling de forma nativa en este estado.
- No dispone de modo de razonamiento explicito ni etiquetas think.
- No incorpora vision ni audio.
- Capacidad multilingue limitada al portugues como idioma declarado, con el ingles residual del modelo base.

## Casos de uso

- Investigacion en continual pre-training: el checkpoint permite reproducir o auditar el estado intermedio del entrenamiento y comparar la evolucion del loss entre shards.
- Punto de reanudacion de pipelines de CPT: sirve para lanzar el shard 2 sin reiniciar el entrenamiento desde cero, ahorrando computo.
- Experimentacion con adaptacion linguistica de modelos pequenos: util para estudiar como un modelo de 494 millones de parametros absorbe vocabulario y estructuras del portugues brasileno.
- Generacion de texto de relleno o aumentacion de datos en portugues: puede emplearse para producir borradores de texto que luego se filtran, dado su caracter de modelo base.
- Benchmark de referencia en estudios de eficiencia: permite medir throughput y consumo de memoria de Unsloth en GPUs de consumo con modelos de menos de 500 millones de parametros.
- Docencia y formacion: ejemplo didactico de flujo CPT con sharding, reanudacion y evaluacion por loss en holdout.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible. El unico dato de rendimiento documentado es la loss en holdout (2,527 a 2,4717) y el throughput de entrenamiento (3.214 tokens/s en una GPU de Kaggle).

## Requisitos de hardware

- VRAM estimada para inferencia en float32: aproximadamente 2 GB solo para pesos, mas overhead de activaciones y cache KV.
- En cuantizacion de 8 bits cabria en GPUs consumer con 4 GB o mas; en 4 bits, en GPUs con 2-3 GB.
- GPU recomendadas: cualquier GPU consumer moderna (RTX 3060, RTX 4060, RTX 4090) es suficiente; tambien cabe en A100 y H100 sin problema.
- Despliegue: compatible con llama.cpp, Ollama, vLLM y TGI, siempre que se conviertan los pesos a los formatos correspondientes (GGUF para llama.cpp/Ollama).
- Latencia y throughput de inferencia: no disponibles en la informacion proporcionada.
- El entrenamiento se realizo en una unica GPU de Kaggle con Unsloth, lo que indica que el ciclo de CPT cabe en hardware de gama media.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Licencia | Estado |
|---|---|---|---|---|
| qwen2.5-0.5b-cpt-shard-1 | 494M | no disponible | Apache-2.0 | Checkpoint intermedio de CPT en portugues |
| Qwen/Qwen2.5-0.5B | 494M | 32.768 tokens (segun documentacion de Qwen) | Apache-2.0 | Modelo base original, multilingue |
| Qwen/Qwen2.5-0.5B-Instruct | 494M | 32.768 tokens (segun documentacion de Qwen) | Apache-2.0 | Version instruida del base |

La comparativa se limita al ecosistema Qwen2.5-0.5B porque no se dispone de datos de benchmarks del checkpoint que permitan contrastarlo con alternativas de otros desarrolladores. El modelo aqui descrito se diferencia del base original por el CPT parcial en portugues y por no estar instruido.

## Limitaciones y advertencias

- Modelo base no instruido: no responde a instrucciones ni mantiene dialogos; solo completa texto.
- Entrenamiento parcial: solo se han procesado 40,9 millones de tokens de un plan de 500 millones, por lo que la adaptacion al portugues es incompleta.
- Sin benchmarks publicados: no hay evidencia cuantitativa de mejora en tareas downstream.
- Riesgo de alucinacion y de generar texto incoherente, agravado por el estado intermedio del CPT.
- Sesgos desconocidos: no se documenta la composicion del dataset ni filtros aplicados, por lo que no se pueden evaluar sesgos de genero, raza o ideologicos.
- Contexto maximo no documentado en esta ficha; se desconoce si el CPT altero la ventana original.
- Uso comercial permitido por la licencia Apache-2.0, pero sin garantias de calidad para produccion.
- Cero descargas y cero likes: sin validacion por parte de la comunidad.
- Fecha de creacion futura (2026-12-09) en los metadatos, lo que puede indicar un error de registro o un artefacto de pruebas.

## Enlaces

- Hugging Face: https://huggingface.co/Davizig10jojo/qwen2.5-0.5b-cpt-shard-1
- Modelo base: https://huggingface.co/Qwen/Qwen2.5-0.5B
- Checkpoint anterior (shard 0): https://huggingface.co/Davizig10jojo/qwen2.5-0.5b-cpt-shard-0
- Notebook de entrenamiento: https://www.kaggle.com/code/davirediske/cpt-qwen2-5-0-5b-pt-br
- Unsloth: https://github.com/unslothai/unsloth
