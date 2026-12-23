# ml-intern-internal/ml-eval-imdb-three-artifacts-35b7f2-r0

## Resumen

El modelo `ml-eval-imdb-three-artifacts-35b7f2-r0` es un clasificador binario de sentimiento en ingles, obtenido mediante ajuste fino (*fine-tuning*) de `distilbert/distilbert-base-uncased` sobre el conjunto de datos `stanfordnlp/imdb` (resenas de peliculas con etiquetas negativas y positivas). Lo publica la organizacion `ml-intern-internal` dentro de un flujo automatizado de evaluacion de modelos ("ML Intern"), no como un modelo de proposito general sino como un artefacto de experimento reproducible.

El dato mas relevante para quien vaya a evaluarlo es que, segun la propia model card, **los pesos no estan entrenados todavia**: el repositorio contiene el script `train.py` listo para lanzar el trabajo de entrenamiento, y las metricas finales se publicarian en un panel de Trackio tras completarlo. Por tanto, el modelo no es utilizable hoy para inferencia real; debe tratarse como una plantilla de entrenamiento reproducible con hiperparametros y particion de datos ya especificados.

La arquitectura subyacente es DistilBERT (transformer encoder destilado, 67 millones de parametros, sin cabeza de generacion), con una cabeza de clasificacion de 2 etiquetas (NEGATIVE/POSITIVE). El contexto maximo efectivo es de 512 tokens, con truncado de las resenas mas largas.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | DistilBERT (transformer encoder destilado de BERT-base) con cabeza de clasificacion de 2 etiquetas |
| Parametros totales | 67 millones (segun model card) |
| Parametros activos | no disponible (no es MoE) |
| Longitud de contexto | 512 tokens (limite de DistilBERT; truncado por el final) |
| Tipos de cuantizacion | no disponible (no se documenta; al ser un modelo de 67M es viable en fp32/fp16/bf16 e int8) |
| Idiomas soportados | ingles (el dataset IMDB y el modelo base son en ingles; no se declaran otros idiomas) |
| Licencia | Apache 2.0 |
| Formato de pesos | no disponible (los pesos no estan publicados todavia; el repositorio contiene `train.py`) |

## Arquitectura y entrenamiento

El modelo parte de `distilbert/distilbert-base-uncased`, un transformer encoder destilado de BERT-base que reduce el numero de capas a la mitad manteniendo la representacion de embeddings, con 67 millones de parametros y vocabulario *uncased*. Sobre el se anade una cabeza de clasificacion secuencial con 2 etiquetas (`NEGATIVE`, `POSITIVE`) para clasificacion binaria de sentimiento.

El plan de entrenamiento documentado en la model card es el siguiente: 8.000 filas aleatorias del split `train` y 2.000 filas aleatorias del split `test` de `stanfordnlp/imdb` (configuracion `plain_text`, campos `text` y `label` con neg=0 / pos=1). El split original de IMDB esta ordenado (12.5k positivas seguidas de 12.5k negativas), por lo que el script lo baraja con semilla 42 antes de muestrear. Los hiperparametros son 2 epocas, tamano de lote 16, tasa de aprendizaje 2e-5, *weight decay* 0.01 y precision bf16, con `max_length=512` y truncado. La metrica es exactitud (*accuracy*) sobre el subconjunto de test de 2.000 filas. El entrenamiento se ejecuta en una GPU `a10g-small` con un tiempo estimado inferior a 30 minutos incluyendo la descarga del modelo. No se documenta RLHF, DPO ni tecnicas de alineacion, algo esperable en un clasificador.

## Capacidades

- Clasificacion binaria de sentimiento (positivo/negativo) en resenas de texto en ingles.
- Salida de logits/etiquetas mediante la pipeline `text-classification` de `transformers`.
- Entrada de hasta 512 tokens; las resenas mas largas se truncan por el final, lo que puede perder informacion de la conclusion de la resena.
- No soporta generacion de texto, razonamiento, codigo, matematicas, vision ni audio.
- No soporta *tool calling*, *function calling* ni uso como agente.
- Capacidad multilingue no documentada; el modelo base es *uncased* en ingles y el dataset es en ingles.
- No dispone de modo de razonamiento ni etiquetas think.

## Casos de uso

- **Moderacion de resenas de producto en ingles**: el modelo clasifica cada resena como positiva o negativa y permite enrutar automaticamente las negativas a un equipo de soporte. Es adecuado por su tamano reducido (67M) y su baja latencia en CPU.
- **Analisis de opinion a escala en pipelines de datos**: procesar lotes de resenas de peliculas o productos en ingles con `transformers` o `vLLM`/`TGI` para agregar polaridad por producto o por periodo. El limite de 512 tokens obliga a dividir resenas largas o a asumir truncado.
- **Etiquetado automatico para construir datasets**: usar el clasificador para pre-anotar grandes volumenes de texto en ingles y luego revisar manualmente una muestra, reduciendo el coste de anotacion.
- **Monitorizacion de satisfaccion de clientes**: integrar el modelo en un flujo de ingesta de encuestas o correos en ingles para calcular un indice de sentimiento diario por producto o region.
- **Filtrado previo en sistemas de recomendacion**: descartar o priorizar resenas negativas antes de mostrarlas en un catalogo, usando la probabilidad de la clase POSITIVE como puntuacion continua.
- **Linea base de evaluacion (*baseline*)**: servir como referencia reproducible para comparar clasificadores de sentimiento mas grandes o modelos generativos en tareas de analisis de opinion en ingles.
- **Prototipado rapido en entornos sin GPU**: al tratarse de un encoder de 67M, puede ejecutarse en CPU con latencias de milisegundos por documento, lo que permite validar un flujo completo antes de escalar a un modelo mayor.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible. La model card indica explicitamente que los pesos no estan entrenados y que la exactitud final se reportara en el panel de Trackio tras completar el entrenamiento. No se deben asumir cifras de exactitud sobre IMDB.

## Requisitos de hardware

- **VRAM estimada para inferencia**: al ser un modelo de 67M parametros, aproximadamente 0,3 GB en fp32 y 0,15 GB en fp16/bf16, mas el *overhead* de activaciones y del runtime. Cabe holgadamente en cualquier GPU consumer.
- **GPU recomendadas**: no requiere GPU dedicada; funciona en CPU. Para entrenamiento, la model card especifica `a10g-small` (AWS) con un tiempo estimado inferior a 30 minutos.
- **GPU consumer**: cabe en cualquier GPU consumer moderna (RTX 3060, RTX 4090, etc.) e incluso en GPUs integradas, con margen amplio.
- **Opciones de despliegue**: `transformers` (pipeline `text-classification`), `TGI` (Text Generation Inference no aplica a clasificacion; usar `transformers` o `vLLM` en modo clasificacion), `ONNX Runtime`, `TorchScript` y exportacion a `ONNX` para inferencia en CPU. No se documenta soporte GGUF ni llama.cpp.
- **Latencia y throughput estimados**: no disponibles en la informacion proporcionada. Por el tamano del modelo, se espera latencia de milisegundos por documento en GPU y de decenas de milisegundos en CPU, pero no hay cifras publicadas.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Tarea | Licencia | Estado |
|---|---|---|---|---|---|
| `ml-intern-internal/ml-eval-imdb-three-artifacts-35b7f2-r0` | 67M | 512 tokens | Clasificacion de sentimiento binaria (IMDB) | Apache 2.0 | Pesos no entrenados todavia |
| `distilbert/distilbert-base-uncased` | 67M | 512 tokens | Modelo base (encoder) | Apache 2.0 | Pesos publicados |
| `textattack/bert-base-uncased-imdb` | 110M | 512 tokens | Clasificacion de sentimiento binaria (IMDB) | Apache 2.0 | Pesos publicados |
| `nlptown/bert-base-multilingual-uncased-sentiment` | 110M | 512 tokens | Clasificacion de sentimiento multilingue (1-5 estrellas) | Apache 2.0 | Pesos publicados |

El modelo aqui descrito comparte arquitectura y tamano con `distilbert-base-uncased`, del que deriva, pero anade una cabeza de clasificacion especifica para IMDB. Frente a `textattack/bert-base-uncased-imdb`, es mas pequeno (67M frente a 110M) a costa de una posible perdida de exactitud, no cuantificable porque no hay metricas publicadas. Frente a `nlptown/bert-base-multilingual-uncased-sentiment`, este modelo solo cubre ingles y clasificacion binaria, mientras que el multilingue cubre varios idiomas y una escala de 5 clases.

## Limitaciones y advertencias

- **Pesos no entrenados**: la model card declara explicitamente "weights not trained yet". El repositorio contiene el script de entrenamiento, no un modelo listo para usar. Cualquier uso en produccion hoy fallaria o daria resultados aleatorios.
- **Sesgos conocidos**: no documentados. Al entrenarse sobre IMDB (resenas de peliculas en ingles), hereda los sesgos del dataset y del modelo base, incluida la posible sensibilidad a dominios distintos al cinematografico.
- **Riesgo de alucinacion**: no aplica en sentido estricto (es un clasificador, no genera texto), pero si existe riesgo de clasificaciones erroneas en resenas ambiguas, sarcasticas o con sentimiento mixto.
- **Limitacion de contexto**: el limite de 512 tokens trunca las resenas largas por el final, lo que puede eliminar la conclusion donde suele aparecer el juicio final del autor.
- **Idioma**: solo ingles; el rendimiento en otros idiomas no esta documentado y previsiblemente sera pobre.
- **Licencia**: Apache 2.0, permite uso comercial y modificacion, con atribucion y sin garantias. El modelo base `distilbert-base-uncased` tambien es Apache 2.0.
- **Caveat de produccion**: el dataset de evaluacion es un subconjunto de 2.000 filas del split de test de IMDB; la exactitud reportada tras el entrenamiento sera sobre ese subconjunto, no sobre el test completo de 25.000 filas, por lo que puede no ser directamente comparable con cifras publicadas en la literatura.
- **Reproducibilidad**: el entrenamiento depende de una semilla fija (42) para el barajado, pero no se documenta control de semilla para el entrenamiento ni para la inicializacion de la cabeza, lo que puede introducir variabilidad entre ejecuciones.

## Enlaces

- Repositorio Hugging Face: https://huggingface.co/ml-intern-internal/ml-eval-imdb-three-artifacts-35b7f2-r0
- Modelo base: https://huggingface.co/distilbert/distilbert-base-uncased
- Dataset: https://huggingface.co/datasets/stanfordnlp/imdb
- Panel de metricas (Trackio): https://huggingface.co/spaces/ml-intern-internal/imdb-sentiment-classifier-trackio
- Demo Space: https://huggingface.co/spaces/ml-intern-internal/ml-eval-imdb-three-artifacts-35b7f2-r0-demo
- Script de entrenamiento: https://huggingface.co/ml-intern-internal/ml-eval-imdb-three-artifacts-35b7f2-r0/resolve/main/train.py
- Documentacion de uv scripts: https://docs.astral.sh/uv/concepts/projects/#scripts
