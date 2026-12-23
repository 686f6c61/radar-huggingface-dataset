# finetunes/multiberts-seed_0-ag_news

## Resumen

`finetunes/multiberts-seed_0-ag_news` es un modelo de clasificacion de texto en ingles obtenido al afinar el checkpoint `google/multiberts-seed_0` sobre el conjunto de datos `fancyzhx/ag_news`, que contiene noticias etiquetadas en cuatro categorias (World, Sports, Business y Sci/Tech). El autor es la organizacion `finetunes` y el modelo se publica bajo licencia Apache 2.0 con pesos en formato safetensors y compatibilidad con la libreria `transformers`.

Se trata de un BERT base con 109.485.316 parametros, pensado como pieza de un estudio de variabilidad entre semillas: forma parte de una serie de cinco ejecuciones en las que la ejecucion `k` usa la semilla de preentrenamiento `k` de MultiBERTs y la semilla de ajuste fino `k`, de modo que las diferencias entre ejecuciones reflejan ambas fuentes de aleatoriedad. Su relevancia es metodologica: permite medir cuanto varia el rendimiento de un mismo procedimiento de ajuste fino solo por cambiar las semillas, algo util para evaluar la robustez de resultados en clasificacion de noticias.

El modelo declara una precision de 0,9474 y un macro F1 de 0,9474 en la particion de test de `ag_news`, con un entrenamiento muy corto (3,6 minutos en una RTX 5070 Ti) y sin seleccion de modelo: se publica el checkpoint de la ultima epoca.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | BERT (transformer encoder), base de MultiBERTs |
| Parametros totales | 109.485.316 |
| Parametros activos | no disponible (no es MoE) |
| Longitud de contexto | 128 tokens (max_length usado en entrenamiento, con truncado); la longitud maxima nativa del BERT base no se detalla en la informacion disponible |
| Tipos de cuantizacion | no disponible (pesos safetensors en el repositorio; no se documentan variantes GGUF ni cuantizadas) |
| Idiomas soportados | ingles (`en`) |
| Licencia | Apache 2.0 |
| Formato de pesos | safetensors |

## Arquitectura y entrenamiento

La arquitectura es un transformer encoder de tipo BERT, heredado de `google/multiberts-seed_0` (commit `1d4bb03ab3a40f4c935a4efbd57917eb9e8d74d5`), al que se anade una cabeza de clasificacion para cuatro clases. El ajuste fino se realizo sobre `fancyzhx/ag_news` (commit `eb185aade064a813bc0b7f42de02595523103ca4`), entrenando con la particion `train` y evaluando en `test`.

Los hiperparametros documentados son: `max_length` 128 con truncado, 2 epocas, batch de 32 con 1 paso de acumulacion, optimizador AdamW con learning rate 2e-05, weight decay 0,01, planificador lineal con 6 % de warmup y precision bf16. No hubo seleccion de modelo: se publica el estado tras la ultima epoca. El entrenamiento completo duro 3,6 minutos en una NVIDIA GeForce RTX 5070 Ti con CUDA 13.2 y cuDNN 92801, con Python 3.13.18 sobre Linux. Las semillas registradas son 0 para el preentrenamiento MultiBERTs y 0 para el ajuste fino (inicializacion de la cabeza, dropout y orden de los datos).

Un detalle tecnico relevante para la reproducibilidad: `transformers` 5 sustituye la activacion GELU del modelo por el kernel del Hub `kernels-community/activation`, que se carga por defecto si el paquete `kernels` esta instalado. La pasada hacia delante coincide bit a bit con `torch.nn.functional.gelu`, pero en float32 el gradiente difiere hasta aproximadamente 1e-6. La revision `6064191d675bef0616c20c22cc66a24bf7a800f1` fue la usada en el entrenamiento (no registrada en la procedencia) y la revision `ac1456bb9b6a4afaafda9e7813162f9a6b8fd762`, publicada el 2026-12-21, produce resultados identicos bit a bit. Con `USE_HUB_KERNELS=0` el resultado varia ligeramente. Se activaron algoritmos deterministas y solo cabe esperar igualdad bit a bit en la misma GPU y el mismo stack de software.

## Capacidades

- Clasificacion de texto en cuatro clases sobre noticias en ingles (World, Sports, Business, Sci/Tech).
- Generacion de etiquetas con puntuacion de confianza mediante el pipeline `text-classification` de `transformers`.
- Extraccion de representaciones contextuales del encoder BERT subyacente, reutilizable para otras tareas de ajuste fino.
- Soporte de tool calling / function calling: no disponible; el modelo es un clasificador, no un modelo generativo.
- Soporte de agentes y razonamiento multi-paso: no disponible.
- Capacidades multilingues: limitadas al ingles, unico idioma declarado.
- Capacidades especiales: no se documentan modo de razonamiento, vision ni audio.

## Casos de uso

- Clasificacion automatica de titulares y resumenes de noticias en un agregador: el modelo asigna una de las cuatro categorias de `ag_news` a cada pieza en una sola pasada, con latencia de milisegundos en GPU y precision declarada de 0,9474 en el conjunto de test.
- Enrutado de contenidos en un CMS o boletin: etiquetar articulos entrantes para dirigirlos a secciones (deportes, negocios, ciencia y tecnologia, internacional) antes de la revision humana.
- Estudio de reproducibilidad y variabilidad entre semillas: al ser una de cinco ejecuciones con semillas emparejadas de preentrenamiento y ajuste fino, sirve para cuantificar la dispersion de metricas entre ejecuciones de un mismo pipeline.
- Linea base de referencia en experimentos de clasificacion de noticias: comparar arquitecturas o estrategias de ajuste contra un BERT base con hiperparametros conocidos y coste de entrenamiento de minutos.
- Filtrado previo en pipelines de analisis de medios: descartar o agrupar noticias por tematica antes de aplicar modelos mas costosos de resumen o analisis de sentimiento.
- Servicio de inferencia ligero en CPU o GPU de gama media: con 109 millones de parametros y pesos safetensors de unos 0,4 GB en el repositorio, puede desplegarse detras de un endpoint compatible con `text-embeddings-inference` o en un contenedor pequeno para volumenes moderados.
- Generacion de conjuntos etiquetados de arranque: preetiquetar noticias no anotadas para revisarlas y construir datos de entrenamiento de un clasificador propio con mas categorias.

## Benchmarks y rendimiento

Datos declarados por el autor en el model-index de la model card (no verificados):

| Metrica (split test de ag_news) | Valor |
|---|---|
| Accuracy | 0,9474 |
| Macro F1 | 0,9474 |

No se han publicado en la informacion disponible resultados de benchmarks adicionales (MMLU, HumanEval, GSM8K u otros) ni comparaciones con modelos similares.

## Requisitos de hardware

- VRAM estimada para inferencia: no disponible de forma explicita; con 109,5 millones de parametros en safetensors, la huella de pesos en float32 ronda los 0,44 GB y en bf16/fp16 unos 0,22 GB, a lo que se suman activaciones para secuencias de hasta 128 tokens.
- GPU recomendadas: cualquier GPU con al menos unos pocos GB de VRAM; el entrenamiento documentado se ejecuto en una NVIDIA GeForce RTX 5070 Ti.
- Cabe en GPU de consumo: si, en practicamente cualquier GPU consumer moderna (por ejemplo, series RTX 30/40/50) e incluso en CPU para inferencia por lotes pequenos.
- Opciones de despliegue: pipeline `text-classification` de `transformers`, servidores compatibles con `text-embeddings-inference` (el modelo lleva la etiqueta `text-embeddings-inference` y `endpoints_compatible`), y exportacion a ONNX u otros formatos no documentada en la informacion disponible. No se documentan recetas para vLLM, llama.cpp ni Ollama, que no son el objetivo natural de un encoder de clasificacion.
- Latencia y throughput estimados: no disponible; solo se conoce el tiempo de entrenamiento (3,6 minutos para 2 epocas en una RTX 5070 Ti).

## Comparativa con modelos similares

No se dispone en la informacion proporcionada de resultados de modelos alternativos sobre `ag_news`, por lo que la comparacion cuantitativa no esta disponible. A continuacion se comparan solo caracteristicas estructurales conocidas:

| Modelo | Parametros | Contexto usado | Licencia | Disponibilidad |
|---|---|---|---|---|
| `finetunes/multiberts-seed_0-ag_news` | 109.485.316 | 128 tokens (truncado) | Apache 2.0 | Hugging Face, 29 descargas, 0 likes |
| `google/multiberts-seed_0` (modelo base) | no disponible en la informacion | no disponible | no disponible en la informacion | Hugging Face |
| Otras ejecuciones de la serie (semillas 1-4) | misma arquitectura | 128 tokens (truncado) | Apache 2.0 segun la serie | no se detallan en la informacion |

## Limitaciones y advertencias

- Sesgos conocidos: no se documentan sesgos especificos; al tratarse de un ajuste sobre noticias en ingles, hereda los sesgos de dominio y de idioma del corpus `ag_news` y del preentrenamiento MultiBERTs.
- Riesgo de alucinacion: no aplica en el sentido generativo, pero el clasificador puede asignar categorias erroneas con alta confianza en textos fuera de dominio o ambiguos.
- Limitaciones de contexto e idioma: solo ingles y secuencias truncadas a 128 tokens, por lo que textos largos pierden informacion a partir de ese limite.
- Restricciones de licencia: Apache 2.0 permite uso comercial, pero conviene revisar las condiciones del modelo base `google/multiberts-seed_0` y del dataset `fancyzhx/ag_news` antes de un despliegue en produccion.
- Caveat de reproducibilidad: la igualdad bit a bit depende del kernel GELU del Hub y de la GPU y stack de software; sin el kernel o con otra GPU los resultados pueden variar ligeramente.
- Ausencia de seleccion de modelo: se publica el checkpoint de la ultima epoca sin validacion intermedia, por lo que no hay garantia de que sea el mejor punto de la curva de entrenamiento.
- Metadatos incompletos: no se documentan cuantizaciones, latencia, throughput ni resultados de benchmarks adicionales.
- Modelo de nicho: con 29 descargas y 0 likes, no hay evidencia de uso extendido ni de validacion independiente de las metricas declaradas.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/finetunes/multiberts-seed_0-ag_news
- Modelo base: https://huggingface.co/google/multiberts-seed_0
- Dataset: https://huggingface.co/datasets/fancyzhx/ag_news
- Kernel de activacion del Hub: https://huggingface.co/kernels-community/activation
