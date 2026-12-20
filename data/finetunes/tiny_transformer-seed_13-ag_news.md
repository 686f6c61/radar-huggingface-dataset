# finetunes/tiny_transformer-seed_13-ag_news

## Resumen

`tiny_transformer-seed_13-ag_news` es un clasificador de texto basado en un transformer encoder diminuto (9.525.764 parametros), entrenado desde cero por el usuario `finetunes` sobre el dataset `fancyzhx/ag_news`, una tarea de clasificacion de noticias en cuatro categorias (World, Sports, Business, Sci/Tech). No es un modelo de proposito general ni un modelo de lenguaje: es un experimento controlado de clasificacion supervisada con arquitectura y entrenamiento minimos.

El modelo forma parte de una serie de 20 ejecuciones (semillas 0 a 19) que solo difieren en la semilla aleatoria, disenadas para estudiar multiplicidad predictiva (predictive multiplicity), es decir, la variacion de predicciones entre modelos equivalentes entrenados con distinta inicializacion. Su valor no esta en el rendimiento SOTA, sino en su reproducibilidad, su bajo coste de entrenamiento (1,2 minutos en una RTX 5070 Ti) y su utilidad como banco de pruebas para analisis de incertidumbre y ensamblados.

Arquitectura: token embedding + positional embedding aprendido, 2 capas de transformer encoder con d_model 256, 4 cabezas de atencion y FFN de 1024, pooling por media y una capa lineal de clasificacion. Contexto maximo de 128 tokens, solo ingles y licencia MIT.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer encoder (2 capas, d_model 256, 4 cabezas, FFN 1024, pre-LayerNorm, GELU, dropout 0.1) |
| Parametros totales | 9.525.764 |
| Parametros activos | No aplica (no es MoE) |
| Longitud de contexto | 128 tokens (truncado) |
| Tipos de cuantizacion | No disponible (entrenado y publicado en fp32) |
| Idiomas soportados | Ingles (en) |
| Licencia | MIT |
| Formato de pesos | PyTorch / safetensors |
| Pipeline | text-classification |
| Clases de salida | 4 (AG News: World, Sports, Business, Sci/Tech) |
| Tokenizer | WordPiece uncased de `google/multiberts-seed_0` (solo tokenizer, sin pesos) |
| Tamano del repo | 0.0 GB (metadato del Hub; pesos ~38 MB en fp32) |

## Arquitectura y entrenamiento

El modelo es un transformer encoder elemental entrenado desde cero, sin inicializacion preentrenada de pesos. La secuencia pasa por un token embedding y un positional embedding aprendido, dos capas de encoder con atencion multi-cabeza (4 cabezas, dimension de modelo 256, FFN de 1024, pre-LayerNorm y activacion GELU), mean pooling sobre la secuencia y una proyeccion lineal final a 4 logits. El tokenizer WordPiece se toma de `google/multiberts-seed_0` en un commit fijado, pero no se reutiliza ningun peso del modelo.

Entrenamiento sobre `fancyzhx/ag_news` (split `train`, evaluado en `test`), con secuencias truncadas a 128 tokens, 5 epocas, batch 64, AdamW con learning rate 0.0005, weight decay 0.01 (excluyendo embeddings, sesgos y normas), warmup lineal del 6% seguido de decaimiento lineal, gradient clipping de 1.0 y precision fp32. No hay seleccion de modelo por validacion: se publica el modelo tras la ultima epoca. Tiempo total de entrenamiento: 1,2 minutos en una NVIDIA GeForce RTX 5070 Ti. Se habilitaron algoritmos deterministas, con la advertencia de que la igualdad bit a bit solo se garantiza con la misma GPU y el mismo stack de software (torch 2.16.0, transformers 5.27.1, datasets 5.2.0, accelerate 1.16.0). El repo incluye `eval_logits.npy` con los logits de cada ejemplo del split de test en orden del dataset, util para analisis de multiplicidad predictiva.

## Capacidades

- Clasificacion de texto en 4 clases sobre noticias en ingles (tarea especifica de AG News).
- Inferencia rapida y ligera: ~9,5 M de parametros, apta para CPU y GPU de gama baja.
- Reproducibilidad determinista bajo un stack fijo de hardware y software.
- Suministro de logits por ejemplo (`eval_logits.npy`) para analisis de incertidumbre, calibracion y multiplicidad predictiva.
- No dispone de generacion de texto, razonamiento, codigo, matematicas, vision, tool calling, agentes, modo de razonamiento ni capacidades multilingues: es un clasificador discriminativo puro.
- No soporta conversaciones multi-turno ni instrucciones en lenguaje natural.

## Casos de uso

- Estudio de multiplicidad predictiva: entrenando las 20 semillas de la serie se obtienen 20 modelos equivalentes cuyas discrepancias en test (logits en `eval_logits.npy`) permiten cuantificar la incertidumbre epistémica y comparar estrategias de ensamblado o seleccion de modelos.
- Clasificacion de titulares de noticias en pipelines de bajo coste: con 9,5 M de parametros y contexto de 128 tokens, puede etiquetar titulares o resumenes en las cuatro categorias de AG News en CPU con latencia minima.
- Docencia y formacion en transformers: el codigo de entrenamiento completo (config, `uv.lock`, script) y el tiempo de 1,2 minutos por ejecucion lo convierten en un ejemplo reproducible para explicar atencion, pooling y clasificacion supervisada.
- Baseline de referencia en investigacion de clasificacion de texto: sirve como linea base "from scratch" frente a modelos preentrenados (BERT, RoBERTa) para medir la ganancia del preentrenamiento en AG News.
- Pruebas de calibracion y temperatura: los logits por ejemplo permiten ajustar y evaluar tecnicas de calibracion sin reentrenar el modelo.
- Filtrado rapido de contenido en entornos con recursos limitados: clasificacion preliminar de noticias por tematica antes de pasar a modelos mayores o a revision humana.
- Validacion de pipelines de entrenamiento determinista: util para comprobar que un entorno de software y hardware reproduce exactamente los resultados declarados.

## Benchmarks y rendimiento

Resultados declarados por el autor en el split `test` de `fancyzhx/ag_news` (no verificados por el Hub):

| Metrica | Valor |
|---|---|
| Accuracy | 0.9155 |
| Macro F1 | 0.9154 |

No se han publicado otros resultados de benchmarks en la informacion disponible.

## Requisitos de hardware

- VRAM estimada para inferencia: ~40 MB en fp32 (9,5 M de parametros); cabe holgadamente en cualquier GPU consumer y en CPU.
- GPU recomendadas: no requiere GPU dedicada; funciona en CPU, en cualquier RTX consumer (por ejemplo RTX 3060, RTX 4090) y en GPUs de datacenter (A100, H100) sin aprovecharlas.
- Entrenamiento: 1,2 minutos en una NVIDIA GeForce RTX 5070 Ti con CUDA 13.2; el coste es despreciable en cualquier GPU moderna.
- Opciones de despliegue: inferencia directa con PyTorch (`TinyTransformerClassifier.from_pretrained(...)`), exportacion a ONNX o TorchScript; no se ha validado con vLLM, llama.cpp, Ollama ni TGI, herramientas orientadas a modelos generativos.
- Latencia y throughput: no disponibles de forma medida; por el tamano (2 capas, 256 dimensiones, 128 tokens) se espera latencia de milisegundos por lote en CPU y sub-milisegundo en GPU.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Accuracy AG News (test) | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| tiny_transformer-seed_13-ag_news | 9,5 M | 128 tokens | 0,9155 | MIT | Hugging Face (pytorch/safetensors) |
| tiny_transformer (otras semillas 0-19) | 9,5 M | 128 tokens | No disponible en esta ficha | MIT | Hugging Face (misma serie) |
| BERT-base uncased fine-tuned en AG News | ~110 M | 512 tokens | No disponible | Apache 2.0 (modelo base) | Ampliamente disponible |
| RoBERTa-base fine-tuned en AG News | ~125 M | 512 tokens | No disponible | MIT (modelo base) | Ampliamente disponible |

La comparativa con modelos preentrenados se ofrece a nivel de arquitectura y tamano; no se dispone de sus cifras exactas en AG News dentro de la informacion proporcionada, por lo que no se incluyen valores numericos para ellos.

## Limitaciones y advertencias

- Modelo especifico de AG News: las 4 clases y la distribucion de entrenamiento estan fijadas; no generaliza a otras tareas de clasificacion sin reentrenar.
- Solo ingles y contexto de 128 tokens: textos mas largos se truncan, lo que puede degradar la precision en articulos completos.
- Riesgo de sobreajuste al dominio de noticias de AG News y a su vocabulario; el rendimiento fuera de dominio no esta medido.
- Sesgos: al entrenarse desde cero sobre un corpus periodistico en ingles, hereda los sesgos de representacion del dataset; no se han publicado analisis de sesgo.
- Sin seleccion de modelo por validacion: se publica la ultima epoca, por lo que no hay garantia de que sea el mejor checkpoint de la ejecucion.
- Reproducibilidad limitada: la igualdad bit a bit solo se garantiza con la misma GPU (RTX 5070 Ti) y el mismo stack de software; en otro hardware los resultados pueden variar ligeramente.
- Licencia MIT: permite uso comercial y modificacion con atribucion; no hay restricciones adicionales conocidas.
- No apto para generacion de texto, agentes ni tareas generativas; su uso en produccion debe limitarse a clasificacion de las cuatro categorias de AG News.
- Los resultados de benchmarks son declarados por el autor y figuran como no verificados en el Hub.

## Enlaces

- Hugging Face: https://huggingface.co/finetunes/tiny_transformer-seed_13-ag_news
- Dataset AG News: https://huggingface.co/datasets/fancyzhx/ag_news
- Tokenizer de referencia: https://huggingface.co/google/multiberts-seed_0
- Codigo de entrenamiento: incluido en el repositorio del modelo, directorio `training/` (commit `ed77409e8a17d8bbd0000a4fdbac315de17e131a`)
