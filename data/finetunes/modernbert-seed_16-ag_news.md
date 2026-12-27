# finetunes/modernbert-seed_16-ag_news

## Resumen

`modernbert-seed_16-ag_news` es un modelo de clasificacion de texto en ingles obtenido mediante el ajuste fino de `answerdotai/ModernBERT-base` sobre el conjunto de datos `fancyzhx/ag_news`, que contiene cuatro clases (world, sports, business y sci-tech). Lo publica la organizacion `finetunes` y forma parte de una serie de 20 ejecuciones identicas en datos, hiperparametros y modelo base que solo difieren en la semilla de ajuste fino; esta corresponde a la semilla 16.

El modelo cuenta con 149.607.940 parametros de pesos completos, un tamano de repositorio de 0,6 GB y una arquitectura ModernBERT de codificador transformer, que sustituye mecanismos de atencion clasicos por atencion lineal con RoPE y normalizacion previa. Resuelve un problema concreto: la clasificacion automatica de titulares de noticias en cuatro categorias, y obtiene una precision y un macro F1 de 0,9507 en la particion de test del dataset.

Su relevancia actual es fundamentalmente metodologica: al publicar los logits (`eval_logits.npy`) y las embeddings de la ultima capa lineal (`eval_embeddings.npy`) para cada ejemplo de test, permite estudiar la varianza entre semillas, la calibracion y el comportamiento del clasificador en condiciones reproducibles, con codigo de entrenamiento y `uv.lock` incluidos en el repositorio.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | ModernBERT (codificador transformer con atencion lineal y RoPE) |
| Parametros totales | 149.607.940 |
| Parametros activos | No aplica (no es MoE) |
| Longitud de contexto | Hasta 8.192 tokens en el modelo base; en este ajuste fino se entrena y evalua con max_length 128 (truncado) |
| Tipos de cuantizacion | No disponible en la informacion proporcionada |
| Idiomas soportados | Ingles (en) |
| Licencia | Apache 2.0 |
| Formato de pesos | safetensors |

## Arquitectura y entrenamiento

El modelo parte de `answerdotai/ModernBERT-base` (commit `8949b909ec900327062f0ebf497f51aef5e6f0c8`), un codificador transformer de 149 millones de parametros que emplea atencion lineal en lugar de atencion cuadratica clasica, codificacion posicional rotatoria (RoPE), normalizacion previa y una capa lineal final de clasificacion con cuatro salidas. El ajuste fino se realiza sobre `fancyzhx/ag_news` (commit `eb185aade064a813bc0b7f42de02595523103ca4`), entrenando con la particion `train` y evaluando con `test`.

El entrenamiento usa `max_length` de 128 tokens con truncado, 2 epocas, tamano de lote 32 con acumulacion de 1, optimizador AdamW con tasa de aprendizaje 5e-05, weight decay 0,01, planificador lineal con un 6 % de calentamiento y precision bf16. No se aplica seleccion de modelo: se publica el estado tras la ultima epoca. El tiempo total de entrenamiento fue de 5,4 minutos en una NVIDIA GeForce RTX 5070 Ti con CUDA 13.2, cuDNN 92801, Python 3.13.18 y transformers 5.27.1. La semilla de ajuste fino (inicializacion de la cabeza clasificadora, dropout y orden de los datos) es 16; se activaron algoritmos deterministas, por lo que la igualdad bit a bit solo se garantiza en el mismo modelo de GPU y la misma pila de software. El codigo, la configuracion y el `uv.lock` completos estan en el directorio `training/` del repositorio.

## Capacidades

- Clasificacion de texto en ingles en cuatro categorias (world, sports, business, sci-tech) sobre titulares breves de noticias.
- Inferencia directa mediante la libreria `transformers` con la tarea `text-classification` y el pipeline `text-classification`.
- Compatibilidad con Text Embeddings Inference (etiqueta `text-embeddings-inference`) y con endpoints compatibles del Hub.
- Procesamiento de entradas de hasta 128 tokens en el regimen de entrenamiento (el modelo base admite ventanas mayores, pero este ajuste fino no fue entrenado para ellas).
- No soporta tool calling, function calling, agentes, razonamiento multi-paso, vision, audio ni modos de pensamiento: es un clasificador de una sola pasada.
- Capacidades multilingues: no; solo ingles.

## Casos de uso

- Clasificacion de titulares en pipelines de agregacion de noticias: el modelo asigna una de las cuatro categorias a cada titular con 0,9507 de precision en test, lo que permite enrutar contenidos a secciones sin intervencion manual.
- Estudio de variabilidad entre semillas: al ser una de 20 ejecuciones con la misma configuracion y distinta semilla, sirve para cuantificar la dispersion de metricas y de predicciones en tareas de clasificacion de texto.
- Analisis de calibracion y confianza: los archivos `eval_logits.npy` y `eval_embeddings.npy` permiten calcular temperaturas, matrices de confusion, curvas de fiabilidad y separabilidad de clases en la ultima capa lineal sin reejecutar el modelo.
- Filtrado y etiquetado previo en corpus de noticias: puede usarse para anotar rapidamente grandes volumenes de titulares en ingles antes de un procesamiento mas costoso (NER, resumen o analisis de sentimiento).
- Linea base en experimentos de comparacion de arquitecturas: al estar publicados los hiperparametros, commits y versiones de paquetes, es util como referencia reproducible frente a otros codificadores (BERT, DeBERTa) en la misma tarea.
- Demostracion y pruebas de integracion en produccion: el modelo cabe en GPU de consumo y se carga con el pipeline de `transformers`, lo que facilita validar flujos de despliegue con Text Embeddings Inference o endpoints compatibles.
- Analisis de errores por clase en investigacion: las embeddings guardadas permiten visualizar la estructura del espacio de representacion para las cuatro categorias y detectar solapamientos entre clases.

## Benchmarks y rendimiento

Resultados declarados por el autor en el `model-index` de la model card (no verificados):

| Metrica | Dataset | Particion | Valor |
|---|---|---|---|
| Accuracy | fancyzhx/ag_news | test | 0,9507 |
| Macro F1 | fancyzhx/ag_news | test | 0,9507 |

No se han publicado resultados de benchmarks adicionales ni comparaciones con otros modelos en la informacion disponible.

## Requisitos de hardware

- VRAM estimada en float16 o bf16: aproximadamente 300 MB para los pesos (149,6 millones de parametros) mas el estado de activaciones, lo que sitúa el uso real en torno a 0,5-1 GB con lotes pequenos y entradas de 128 tokens.
- GPU recomendadas: el modelo se entrena y ejecuta sin problemas en GPU de consumo; el autor lo entreno en una NVIDIA GeForce RTX 5070 Ti. Para inferencia son suficientes GPUs como RTX 3060, RTX 4060, RTX 4090, A100 o H100, e incluso CPU para lotes pequenos.
- Cabe en cualquier GPU de consumo actual; con cuantizacion a int8 o int4 el requisito de memoria baja por debajo de los 200 MB.
- Opciones de despliegue: `transformers` (pipeline `text-classification`), Text Embeddings Inference (el repositorio lleva la etiqueta `text-embeddings-inference`), endpoints compatibles del Hub. No se mencionan integraciones especificas con vLLM, llama.cpp ni Ollama en la informacion disponible.
- Latencia y throughput: no disponibles de forma explicita; el entrenamiento completo de 2 epocas sobre `ag_news` en una RTX 5070 Ti tardo 5,4 minutos, lo que da una referencia aproximada de carga de trabajo. No se publican medidas de inferencia.

## Comparativa con modelos similares

No hay datos comparativos en la informacion proporcionada. La model card solo identifica el modelo base y las otras 19 ejecuciones de la serie con distintas semillas.

| Modelo | Parametros | Contexto | Accuracy (ag_news test) | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| `finetunes/modernbert-seed_16-ag_news` | 149,6 M | 8.192 en base; 128 en entrenamiento | 0,9507 | Apache 2.0 | Hugging Face |
| Otras semillas de la misma serie | 149,6 M | Igual | No disponible | Apache 2.0 | Hugging Face |
| `answerdotai/ModernBERT-base` (sin ajuste) | 149,6 M | 8.192 | No disponible | Apache 2.0 | Hugging Face |

## Limitaciones y advertencias

- Sesgos conocidos: no se documentan sesgos especificos; al ser un modelo entrenado solo en ingles hereda los sesgos del corpus base y del dataset `ag_news`, cuyos titulares provienen de una fuente concreta de noticias.
- Riesgo de alucinacion: bajo en sentido estricto, ya que es un clasificador y no genera texto libre; sin embargo, puede asignar categorias con alta confianza a entradas fuera de dominio o ambiguas.
- Limitaciones de contexto e idioma: solo ingles; las entradas se truncan a 128 tokens en el regimen de entrenamiento, por lo que titulares mas largos pierden informacion. Entradas en otros idiomas o de otros generos no estan cubiertas.
- Restricciones de licencia: Apache 2.0 permite uso comercial, modificacion y redistribucion con atribucion; conviene revisar las condiciones del dataset `ag_news` por separado.
- Caveats de produccion: el modelo publicado es el estado tras la ultima epoca, sin seleccion por validacion, por lo que su rendimiento en un conjunto distinto puede ser inferior al de test; los resultados del modelo-index no estan verificados; la reproducibilidad bit a bit solo se garantiza con la misma GPU y pila de software; y el archivo de logits reordenado a partir del `LengthGroupedSampler` debe tratarse con cuidado si se replican las evaluaciones.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/finetunes/modernbert-seed_16-ag_news
- Modelo base: https://huggingface.co/answerdotai/ModernBERT-base
- Dataset `fancyzhx/ag_news`: https://huggingface.co/datasets/fancyzhx/ag_news
- No se encontraron otros enlaces relevantes en la busqueda web (el unico resultado, https://www.euro-millions.com/, no guarda relacion con el modelo).
