# Gharby/distilbert-base-uncased-finetuned-imdb

## Resumen

`Gharby/distilbert-base-uncased-finetuned-imdb` es un modelo de lenguaje enmascarado (masked language model, MLM) obtenido mediante ajuste fino de `distilbert-base-uncased` sobre el conjunto de datos IMDB de criticas de cine. Lo desarrolla Abdulrahman Mostafa (usuario Gharby) y su proposito es predecir tokens enmascarados en texto de resenas cinematograficas, capturando el vocabulario, el estilo y las construcciones indicativas de sentimiento propias de este dominio. El modelo se publica bajo licencia Apache 2.0 y esta pensado como base para tareas posteriores de clasificacion de resenas o analisis de sentimiento.

La arquitectura es la de DistilBERT, un transformer encoder de 6 capas destilado de BERT-base, con 66.985.530 parametros y un vocabulario WordPiece en ingles sin distincion de mayusculas. El ajuste fino se realizo sobre un subconjunto reducido de IMDB: 10.000 muestras de entrenamiento y 1.000 de validacion, con entradas agrupadas en fragmentos de 128 tokens durante 3 epocas. La perdida descendio de aproximadamente 3,09 a 2,49 y la perplejidad de 21,94 a 12,05, lo que indica una adaptacion efectiva al dominio.

Su relevancia es limitada y muy especifica: no es un modelo generativo ni un asistente, sino un componente de representacion linguistica para tareas de relleno de mascara y como inicializacion para clasificadores de sentimiento en el dominio de resenas de peliculas. Con apenas 50 descargas y ningun "like" en el momento de la consulta, debe considerarse un experimento academico o de portafolio mas que un modelo listo para produccion a gran escala.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer encoder (DistilBERT, 6 capas, destilado de BERT-base) |
| Parametros totales | 66.985.530 |
| Parametros activos | no aplica (no es MoE) |
| Longitud de contexto | 512 tokens (maximo posicional de DistilBERT); entrenado con fragmentos de 128 tokens |
| Tipos de cuantizacion | no disponible (el autor no publica variantes cuantizadas) |
| Idiomas soportados | ingles |
| Licencia | Apache 2.0 |
| Formato de pesos | safetensors (compatible con transformers) |

## Arquitectura y entrenamiento

El modelo parte de `distilbert-base-uncased`, un transformer encoder de 6 capas y 66,9 millones de parametros obtenido por destilacion de BERT-base. La cabeza de MLM proyecta las representaciones ocultas sobre el vocabulario WordPiece en minusculas del tokenizador original. El ajuste fino se realizo sobre el dataset `stanfordnlp/imdb` con un subconjunto reducido: 10.000 muestras de entrenamiento y 1.000 de validacion, agrupadas en fragmentos de 128 tokens. Los hiperparametros documentados son learning rate 2e-5, tamano de lote 64, 3 epocas, weight decay 0,01, optimizador AdamW, precision mixta FP16 y una probabilidad de enmascaramiento del 15 %. No se documenta el uso de RLHF, DPO ni tecnicas de decodificacion especulativa, algo coherente con un modelo encoder de relleno de mascara.

La innovacion tecnica es minima: se trata de un ajuste fino de dominio estandar sobre un corpus de resenas. El autor reconoce en la model card posibles mejoras no implementadas, como ampliar el conjunto de entrenamiento al split completo de IMDB, explorar distintas probabilidades y estrategias de enmascaramiento, probar longitudes de secuencia mayores para capturar mas contexto y evaluar metricas de recuperacion como Top-1, Top-5 y MRR. Estas propuestas deben interpretarse como trabajo futuro, no como capacidades actuales.

## Capacidades

- Relleno de mascaras (fill-mask) en texto en ingles, con especializacion en vocabulario y fraseo de resenas de cine.
- Prediccion de tokens contextualmente plausibles en frases informales de critica cinematografica.
- Generacion de representaciones (embeddings) utiles como base para clasificacion de sentimiento o de resenas.
- Comprension de lenguaje en ingles sin distincion de mayusculas (uncased).
- No soporta tool calling ni function calling.
- No soporta agentes ni razonamiento multi-paso.
- No dispone de modo de razonamiento explicito (thinking mode), vision, audio ni generacion autoregresiva de texto.
- Capacidad multilingue nula: solo ingles.

## Casos de uso

- Relleno de mascaras en prototipos de edicion asistida de resenas: dado un texto de critica con una palabra oculta, el modelo propone candidatos coherentes con el dominio, util para experimentos de autocompletado de frases cinematograficas.
- Inicializacion de un clasificador de sentimiento: congelando o ajustando el encoder y anadiendo una cabeza de clasificacion, sirve como punto de partida para tareas de analisis de polaridad en resenas de peliculas.
- Etiquetado asistido de resenas: usar las predicciones de tokens enmascarados para generar variantes de una frase y ampliar datos de entrenamiento de forma controlada.
- Extraccion de vocabulario de dominio: analizar las distribuciones de prediccion sobre mascaras para identificar terminos y expresiones frecuentes en criticas de cine.
- Experimentos academicos de adaptacion de dominio: comparar el efecto del ajuste fino sobre un subconjunto pequeno (10.000 muestras) frente al checkpoint base, usando la perplejidad como metrica.
- Docencia y demostraciones de MLM: ejemplo ligero (0,3 GB de repositorio) para ilustrar el pipeline `fill-mask` de transformers en entornos con recursos limitados.

## Benchmarks y rendimiento

Los unicos datos publicados por el autor son las metricas de entrenamiento (perdida y perplejidad) sobre el subconjunto de validacion de IMDB:

| Fase | Perdida | Perplejidad |
|---|---|---|
| Baseline (preentrenado) | ~3,09 | 21,94 |
| Tras 3 epocas de ajuste fino | 2,49 | 12,05 |

No se han publicado resultados de benchmarks estandar (MMLU, HumanEval, GSM8K, GLUE u otros) en la informacion disponible.

## Requisitos de hardware

- VRAM estimada para inferencia en FP32: aproximadamente 270 MB solo para pesos; en FP16, unos 135 MB. Con activaciones y overhead del runtime, cabe holgadamente en menos de 1 GB.
- GPU recomendadas: cualquier GPU consumer moderna (GTX 1060 6 GB, RTX 3060, RTX 4090) es mas que suficiente; tambien funciona en CPU con latencia aceptable para lotes pequenos.
- Cabe en cualquier GPU consumer y en entornos sin GPU (CPU, Apple Silicon, incluso dispositivos de borde).
- Opciones de despliegue: transformers (`pipeline("fill-mask")`), TorchScript/ONNX Runtime, y servidores de inferencia compatibles con modelos de la libreria transformers (por ejemplo, Text Generation Inference no aplica por ser encoder; si aplican soluciones como FastAPI + transformers o ONNX). No se documentan integraciones con vLLM, llama.cpp u Ollama (estas dos ultimas orientadas a modelos generativos).
- Latencia y throughput: no disponibles en la informacion proporcionada; por el tamano del modelo, se espera un throughput alto en GPU y decenas de milisegundos por peticion en CPU para secuencias cortas, pero no hay mediciones publicadas.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Tarea | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| Gharby/distilbert-base-uncased-finetuned-imdb | 66,9 M | 512 tokens | MLM especializado en IMDB | Apache 2.0 | Hugging Face (50 descargas) |
| distilbert/distilbert-base-uncased | 66,9 M | 512 tokens | MLM general en ingles | Apache 2.0 | Hugging Face (ampliamente usado) |
| bert-base-uncased | 110 M | 512 tokens | MLM general en ingles | Apache 2.0 | Hugging Face |
| roberta-base | 125 M | 512 tokens | MLM general en ingles | MIT | Hugging Face |

Frente al checkpoint base, este modelo ofrece menor perplejidad en el dominio de resenas de cine a costa de especializacion y de un entrenamiento sobre un subconjunto muy reducido. Frente a BERT-base o RoBERTa-base, es mas ligero y rapido, pero con menor capacidad general y sin datos de rendimiento comparables en benchmarks estandar. No se dispone de comparaciones publicadas con otros ajustes finos de DistilBERT sobre IMDB.

## Limitaciones y advertencias

- Modelo exclusivamente en ingles; no procesa otros idiomas de forma fiable.
- Entrenado sobre solo 10.000 muestras, lo que limita la generalizacion fuera del estilo de las resenas de IMDB.
- No es un modelo generativo: no produce texto libre, solo predicciones de tokens enmascarados.
- Riesgo de sesgos heredados de DistilBERT y del corpus IMDB (sesgos de genero, culturales y de estilo de critica occidental).
- Posible sobreajuste al vocabulario y fraseo de IMDB; las predicciones pueden ser poco naturales en otros generos textuales.
- Ventana de contexto efectiva de 128 tokens durante el entrenamiento, aunque la arquitectura admita hasta 512; el rendimiento en secuencias largas no esta validado.
- Licencia Apache 2.0 permite uso comercial, pero el autor no ofrece garantias ni soporte; el modelo debe validarse en el caso de uso concreto antes de desplegarlo.
- No se han publicado evaluaciones de robustez, calibracion ni sesgo; no recomendable como unico componente en sistemas de produccion criticos.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/Gharby/distilbert-base-uncased-finetuned-imdb
- Modelo base: https://huggingface.co/distilbert-base-uncased
- Dataset IMDB: https://huggingface.co/datasets/stanfordnlp/imdb
