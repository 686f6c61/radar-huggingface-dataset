# finetunes/modernbert-seed_0-imdb

## Resumen

`finetunes/modernbert-seed_0-imdb` es un modelo de clasificación de texto en inglés obtenido al ajustar `answerdotai/ModernBERT-base` sobre el conjunto de datos `stanfordnlp/imdb` (análisis de sentimiento binario: positivo/negativo). Lo publica la cuenta `finetunes`, que lo describe como una de 20 ejecuciones idénticas en datos, hiperparámetros y modelo base que solo difieren en la semilla de ajuste fino (en este caso, semilla 0). Su propósito declarado es estudiar la variación entre semillas, no ofrecer un clasificador de producción.

El modelo tiene 149.606.402 parámetros y una ventana máxima de 512 tokens según la configuración de entrenamiento indicada (max_length 512 con truncado). Alcanza una precisión de 0,9576 y un F1 macro de 0,9576 en la partición de test de IMDB, según los datos declarados por el autor en la model card.

Es relevante ahora por dos motivos: ModernBERT es una de las arquitecturas encoder más recientes para clasificación y recuperación, y este repositorio acompaña los pesos con los logits de evaluación (`eval_logits.npy`) y las embeddings de la última capa (`eval_embeddings.npy`) de todos los ejemplos de test, lo que facilita análisis de calibración, ensamblado y varianza entre semillas. La licencia es Apache 2.0.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | ModernBERT (transformer encoder, segun el modelo base `answerdotai/ModernBERT-base`) |
| Parametros totales | 149.606.402 |
| Parametros activos | no disponible (no es MoE) |
| Longitud de contexto | 512 tokens (max_length usado en entrenamiento, con truncado) |
| Tipos de cuantizacion | no disponible |
| Idiomas soportados | ingles (en) |
| Licencia | apache-2.0 |
| Formato de pesos | safetensors |
| Tarea (pipeline) | text-classification |
| Numero de clases | 2 (positivo / negativo, IMDB) |
| Librerias | transformers, text-embeddings-inference, compatible con endpoints |
| Tamano del repo | 0.6 GB |
| Modelo base | answerdotai/ModernBERT-base (commit 8949b909ec900327062f0ebf497f51aef5e6f0c8) |

## Arquitectura y entrenamiento

El modelo parte de `answerdotai/ModernBERT-base`, un encoder de la familia ModernBERT, y añade una cabeza de clasificación lineal sobre la representación del token de pooling. El ajuste fino se realizó sobre la partición `train` de `stanfordnlp/imdb` (commit e6281661ce1c48d982bc483cf8a173c1bbeb5d31) y se evaluó en la partición `test`.

Hiperparámetros declarados: 2 épocas, batch de 8 con acumulación x2, AdamW con learning rate 5e-05, weight decay 0.01, planificación lineal con 6 % de warmup y precisión bf16. No hubo selección de modelo: se publica el estado tras la última época. El tiempo de entrenamiento fue de 5,2 minutos en una NVIDIA GeForce RTX 5070 Ti con CUDA 13.2. La semilla de ajuste fino (inicialización de la cabeza clasificadora, dropout y orden de datos) fue 0; se habilitaron algoritmos deterministas, con igualdad bit a bit esperada solo en el mismo modelo de GPU y pila de software. El código completo de entrenamiento, configuración y `uv.lock` están en la carpeta `training/` del repositorio.

## Capacidades

- Clasificación binaria de sentimiento en inglés sobre textos de hasta 512 tokens, con truncado de entradas más largas.
- Generación de probelidades por clase (logits) mediante la cabeza de clasificación, utilizable para umbrales personalizados.
- Uso directo con `pipeline("text-classification")` de `transformers` y con text-embeddings-inference.
- Compatible con endpoints gestionados (tag `endpoints_compatible`).
- No dispone de capacidad generativa, tool calling, razonamiento multi-paso, visión ni audio: es un encoder de clasificación.
- Multilingüe: no; el modelo está entrenado y pensado para inglés.
- Capacidad especial de investigación: distribución de logits y embeddings de la última capa para todos los ejemplos de test en los ficheros `eval_logits.npy` y `eval_embeddings.npy`.

## Casos de uso

- Analisis de resenas de productos en ingles: el modelo clasifica opiniones positivas y negativas con 512 tokens de contexto, un registro y un vocabulario propios del dominio de resenas cinematograficas que se transfieren razonablemente a otros dominios de consumo.
- Filtrado de comentarios de usuario en plataformas: preetiquetado masivo de miles de textos para priorizar revisiones humanas, aprovechando la ventana de 512 tokens y la salida de probelidades.
- Estudio de variacion entre semillas: este repositorio forma parte de una serie de 20 ejecuciones con la misma receta; los logits publicados permiten medir la dispersion de predicciones y la estabilidad del ajuste fino sin reentrenar.
- Investigacion de calibracion y ensamblado: al incluir `eval_logits.npy` en el orden del test split, se puede analizar la calibracion de la cabeza y construir un ensamblado de las 20 semillas para reducir la varianza.
- Extraccion de embeddings para clasificacion o recuperacion: `eval_embeddings.npy` (float16) con la entrada de la capa lineal final permite entrenar cabezas alternativas o comparar representaciones entre semillas.
- Prototipado rapido de clasificadores de texto en ingles: el ajuste fino completo tardo 5,2 minutos en una GPU de consumo, por lo que es una receta barata para validar conjuntos de datos o reutilizar como plantilla en otros dominios de dos clases.
- Analisis de datos de resenas historicas: con las metricas declaradas de 0,9576 de precisión y F1 macro, es adecuado para estudios retrospectivos sobre el corpus IMDB siempre que el dominio sea resenas de cine en ingles.

## Benchmarks y rendimiento

Resultados declarados por el autor en el model-index de la model card (no verificados):

| Tarea | Dataset | Split | Metrica | Valor |
|---|---|---|---|---|
| Text Classification | stanfordnlp/imdb | test | Accuracy | 0.9576 |
| Text Classification | stanfordnlp/imdb | test | Macro F1 | 0.9576 |

No se han publicado otros resultados de benchmarks (MMLU, HumanEval, GSM8K, etc.) en la informacion disponible; el modelo es un clasificador de dos clases y no un modelo generativo multiuso.

## Requisitos de hardware

- VRAM estimada para inferencia en fp32: aproximadamente 0,6 GB de pesos; en fp16/bf16 alrededor de 0,3 GB, mas activaciones segun longitud de batch.
- Cabe ampliamente en GPUs de consumo, incluidas RTX 3060, RTX 4060, RTX 4090 y la RTX 5070 Ti usada en el entrenamiento; tambien es viable en CPU para cargas moderadas.
- GPU recomendadas para produccion de alto throughput: A100, H100 o L40S para batching grande; ninguna es estrictamente necesaria dado el tamano.
- Opciones de despliegue: `transformers` (pipeline de text-classification), text-embeddings-inference, y exportacion a ONNX no esta documentada en la informacion disponible. No hay indicios de soporte GGUF ni de Ollama en los metadatos.
- Latencia y throughput: no disponible; el autor solo informa de 5,2 minutos para el ajuste fino completo (2 epocas, 25.000 ejemplos) en una RTX 5070 Ti.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Rendimiento en IMDB | Licencia | Notas |
|---|---|---|---|---|---|
| finetunes/modernbert-seed_0-imdb | 149,6 M | 512 tokens | 0,9576 accuracy / 0,9576 macro F1 (test) | Apache 2.0 | Una de 20 semillas; publica logits y embeddings de test |
| answerdotai/ModernBERT-base | 149,6 M | No disponible en esta informacion | No disponible (modelo base sin ajustar a IMDB) | Apache 2.0 | Encoder general en inglés; requiere ajuste para clasificacion |
| Otras semillas de la misma serie (seed 1 a 19) | 149,6 M | 512 tokens | No disponible en esta informacion | Apache 2.0 | Misma receta, semilla distinta; utiles para comparar varianza |
| Modelos BERT-base ajustados a IMDB | No disponible | No disponible | No disponible en esta informacion | No disponible | No hay datos comparables en la informacion proporcionada |

## Limitaciones y advertencias

- El modelo esta entrenado solo en ingles sobre resenas de cine; su precision fuera de ese dominio o en otros idiomas no esta medida.
- Entradas de mas de 512 tokens se truncan, lo que puede perder informacion relevante en documentos largos.
- El autor declara que se publica el estado tras la ultima epoca sin seleccion de modelo, por lo que no hay garantia de que esta sea la mejor configuracion posible.
- El conjunto de 20 semillas sugiere variacion entre ejecuciones; no se documentan en la informacion disponible los valores de las otras 19, por lo que no se puede estimar la desviacion tipica de la metrica.
- El determinismo bit a bit solo se garantiza en el mismo hardware y pila de software (RTX 5070 Ti, CUDA 13.2, torch 2.16.0, transformers 5.27.1).
- Los resultados de benchmarks estan marcados como `verified: false`; conviene reproducirlos antes de usarlos como referencia.
- No hay informacion disponible sobre sesgos especificos del modelo, tasas de alucinacion (es un clasificador, no un generador) ni sobre cuantizaciones soportadas.
- La licencia Apache 2.0 permite uso comercial, pero conviene revisar las condiciones del conjunto `stanfordnlp/imdb` para aplicaciones concretas.
- El modelo no ofrece tool calling ni generacion de texto; no debe usarse fuera de tareas de clasificacion de texto en ingles.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/finetunes/modernbert-seed_0-imdb
- Modelo base: https://huggingface.co/answerdotai/ModernBERT-base
- Dataset: https://huggingface.co/datasets/stanfordnlp/imdb
- Codigo de entrenamiento: carpeta `training/` del repositorio en Hugging Face
- No se han encontrado otros enlaces (papers, blogs, demos) en la informacion disponible.
