# meminksr/social-media-sentiment-nlp

## Resumen

El modelo `meminksr/social-media-sentiment-nlp` es un clasificador de sentimiento en tres clases (negativo, neutro, positivo) para texto en ingles, desarrollado por el usuario meminksr y publicado en Hugging Face bajo licencia MIT. A diferencia de la mayoria de modelos de la plataforma, no es un transformer preentrenado: se entrena integramente desde cero sobre un corpus de tuits en ingles, combinando embeddings Skip-Gram Word2Vec de 128 dimensiones con una red BiLSTM de dos capas y un mecanismo de atencion aditiva de Bahdanau.

El modelo resuelve el problema de analisis de sentimiento en redes sociales con un enfoque de bajo coste computacional: pesa 13,29 MB y procesa aproximadamente 0,36 ms por tuit en CPU, lo que lo hace apto para despliegues en entornos sin GPU. Su interes actual reside en la combinacion de rendimiento competitivo (87,84 % de accuracy y 0,8626 de F1 macro sobre 5.936 tuits de test) con explicabilidad nativa, ya que devuelve pesos de atencion por token para visualizar que partes del texto justifican la prediccion.

La arquitectura es deliberadamente ligera y no depende de vectores preentrenados externos ni de modelos transformer pesados. El vocabulario construido contiene 20.448 palabras y el modelo solo soporta ingles. Es una alternativa practica para pipelines de moderacion de contenido, monitorizacion de marca o analisis de opinion a gran escala donde el coste por inferencia y la interpretabilidad pesan mas que la cobertura linguistica.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | BiLSTM de 2 capas con atencion aditiva de Bahdanau y max-pooling enmascarado |
| Parametros totales | no disponible (peso del checkpoint: 13,29 MB) |
| Parametros activos | no aplica (no es MoE) |
| Longitud de contexto | no disponible (entrada por secuencia de tokens, sin limite documentado) |
| Tipos de cuantizacion | no disponible (checkpoint PyTorch en coma flotante) |
| Idiomas soportados | ingles (en) |
| Licencia | MIT |
| Formato de pesos | PyTorch (`bilstm_checkpoint.pt`); Word2Vec en formato Gensim (`word2vec.model`) |

## Arquitectura y entrenamiento

El modelo sigue una arquitectura secuencial: capa de embeddings de 128 dimensiones inicializada con vectores Skip-Gram entrenados desde cero (ventana 5, `min_count=2`, 15 epocas, vocabulario de 20.448 palabras), seguida de `SpatialDropout(0.20)`, una BiLSTM de dos capas empaquetada y con padding (dimensión oculta 128, salida bidireccional de 256), y una cabeza de clasificación que concatena la atencion aditiva de Bahdanau con max-pooling enmascarado (512 dimensiones), aplica `LayerNorm`, `Dropout(0.35)`, una capa lineal a 128, activacion GELU y una capa final lineal a 3 clases.

El entrenamiento se realizo en dos fases: un calentamiento de 2 epocas solo de embeddings con tasa de aprendizaje 1,5e-3, seguido de ajuste conjunto con tasas 6e-4 y 3e-4, optimizador AdamW, entropia cruzada con `label_smoothing=0.03`, `ReduceLROnPlateau` y recorte de gradiente con norma maxima 1,0. Los datos provienen de la fusion y deduplicacion (243 tuits duplicados eliminados) de los corpus `Yongying/Corona_NLP_train` y `osanseviero/twitter-airline-sentiment`, resultando en 59.352 tuits unicos divididos de forma estratificada 80/10/10 sin fuga de datos. El preprocesado preserva la senal de sentimiento: convierte emojis Unicode a palabras descriptivas, mapea emoticonos ASCII, expande contracciones, normaliza palabras alargadas y conserva negaciones, pronombres subjetivos, intensidad de puntuacion y mayusculas enfaticas.

## Capacidades

- Clasificacion de sentimiento en tres clases (negativo, neutro, positivo) sobre texto corto en ingles.
- Explicabilidad nativa: devuelve pesos de atencion normalizados por token mediante `return_attention=True`, aptos para mapas de calor de atencion.
- Analisis por lotes de ficheros CSV a traves del panel Streamlit incluido en el repositorio.
- Analisis de umbral de confianza para flujos con intervencion humana (human-in-the-loop).
- Exploracion del espacio de embeddings Word2Vec (vecinos mas cercanos, similitudes).
- No soporta tool calling, function calling, agentes, vision, audio ni modo de razonamiento extendido.
- Capacidad multilingue limitada al ingles; el vocabulario fuera de dominio se mapea al vector medio de `<UNK>`.

## Casos de uso

- Moderacion de comentarios en redes sociales: el modelo clasifica cada mensaje en negativo, neutro o positivo a 0,36 ms por tuit en CPU, lo que permite filtrar volumenes altos en tiempo real sin infraestructura GPU.
- Monitorizacion de marca y reputacion: procesar menciones y tuits en lote con el analizador CSV del panel Streamlit para agregar la polaridad por periodo, producto o campana.
- Enrutamiento de tickets de soporte: usar el umbral de confianza (por ejemplo, 90 % de cobertura con 95,78 % de accuracy) para derivar automaticamente los casos claros y escalar a un agente humano los ambiguos.
- Analisis de sentimiento en encuestas abiertas: clasificar respuestas cortas en ingles con explicabilidad por token para justificar la etiqueta asignada ante stakeholders.
- Investigacion academica sobre XAI: el modelo devuelve pesos de atencion y permite estudiar que tokens influyen en la decision, con un coste de 13,29 MB y ejecucion en CPU.
- Sistemas de alerta temprana en crisis: detectar picos de sentimiento negativo en el corpus de tuits de la COVID-19 o de aerolineas y disparar notificaciones cuando la proporcion de negativos supere un umbral.
- Baseline reproducible para comparativas: al incluir los artefactos TF-IDF + LinearSVM y el pipeline de entrenamiento, sirve como referencia ligera frente a modelos transformer en tareas de clasificacion de texto corto.

## Benchmarks y rendimiento

Resultados sobre 5.936 tuits de test reservados:

| Modelo | Accuracy | Precision macro | Recall macro | F1 macro | Latencia CPU | Tamano |
|---|---|---|---|---|---|---|
| TF-IDF + Logistic Regression | 76,97 % | 0,7554 | 0,7249 | 0,7349 | ~0,03 ms/tuit | 1,2 MB |
| TF-IDF + LinearSVM | 77,66 % | 0,7588 | 0,7384 | 0,7460 | 0,035 ms/tuit | 1,21 MB |
| Word2Vec + BiLSTM con atencion | 87,84 % | 0,8779 | 0,8519 | 0,8626 | 0,357 ms/tuit | 13,29 MB |

Rendimiento por clase del BiLSTM:

| Clase | Soporte | Precision | Recall | F1 |
|---|---|---|---|---|
| Negativo | 2.611 | 0,8732 | 0,9307 | 0,9010 |
| Neutro | 1.138 | 0,8734 | 0,7337 | 0,7975 |
| Positivo | 2.187 | 0,8871 | 0,8912 | 0,8891 |

Analisis de umbral de confianza:

| Umbral | Cobertura automatizada | Accuracy |
|---|---|---|
| >= 0 % | 100,0 % (5.936) | 87,84 % |
| >= 80 % | 82,3 % (4.885) | 94,00 % |
| >= 85 % | 78,0 % (4.633) | 94,67 % |
| >= 90 % | 71,4 % (4.240) | 95,78 % |
| >= 95 % | 58,2 % (3.455) | 96,93 % |

## Requisitos de hardware

- Inferencia en CPU viable: 0,357 ms por tuit segun el autor, con un checkpoint de 13,29 MB.
- VRAM estimada en GPU: inferior a 1 GB para el modelo y los embeddings; no se han publicado mediciones especificas.
- GPU recomendadas: cualquier GPU con al menos 1 GB de memoria; no requiere A100, H100 ni RTX 4090.
- Cabe en cualquier GPU de consumo e incluso en entornos sin GPU (Raspberry Pi, contenedores ligeros, funciones serverless).
- Opciones de despliegue: PyTorch nativo, panel Streamlit del repositorio, exportacion a TorchScript u ONNX no documentada. No hay soporte de vLLM, llama.cpp, Ollama ni TGI, ya que no es un modelo de lenguaje generativo.
- Throughput estimado: aproximadamente 2.800 tuits por segundo por nucleo de CPU segun la latencia publicada, sin datos de paralelizacion.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Accuracy en tuits | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| meminksr/social-media-sentiment-nlp | no disponible (13,29 MB) | no disponible | 87,84 % (test propio) | MIT | Hugging Face |
| TF-IDF + LinearSVM (baseline incluido) | no aplica | no aplica | 77,66 % (mismo test) | MIT | Incluido en el repositorio |
| cardiffnlp/twitter-roberta-base-sentiment | ~125 M | 512 tokens | no disponible en esta ficha | MIT | Hugging Face |
| distilbert-base-uncased-finetuned-sst-2-english | ~66 M | 512 tokens | no disponible en esta ficha | Apache 2.0 | Hugging Face |

La comparacion con transformers no puede hacerse con numeros porque no se han publicado resultados de esos modelos sobre el mismo conjunto de test en la informacion disponible. El modelo destaca frente al baseline TF-IDF por 10,18 puntos de accuracy y frente a los transformers por tamano, latencia en CPU y explicabilidad nativa, a costa de menor capacidad de generalizacion linguistica.

## Limitaciones y advertencias

- Entrenado exclusivamente con tuits en ingles; el vocabulario de 20.448 palabras hace que el argot y las palabras fuera de vocabulario se mapeen al vector medio de `<UNK>`, degradando la prediccion.
- El sarcasmo y la ironia implicita siguen siendo dificiles sin conocimiento del mundo externo, como reconoce el autor.
- El conjunto de test presenta desequilibrio de clases (neutro con 1.138 ejemplos frente a 2.611 negativos), lo que se refleja en un recall de 0,7337 para la clase neutra, la mas debil.
- No es un modelo generativo: no soporta tool calling, agentes, vision ni audio.
- Riesgo de alucinacion no aplica en sentido estricto, pero si de clasificacion erronea con alta confianza en dominios distintos al de Twitter (por ejemplo, resenas de productos o texto formal).
- La licencia MIT permite uso comercial sin restricciones, pero el modelo se distribuye sin garantias y el autor no documenta sesgos demograficos ni evaluaciones de robustez.
- El checkpoint depende de la version de PyTorch y de Gensim para cargar los embeddings; no se han publicado pruebas de compatibilidad con versiones futuras.
- No hay resultados de benchmarks en la informacion disponible mas alla de los publicados por el propio autor sobre su conjunto de test.

## Enlaces

- Hugging Face: https://huggingface.co/meminksr/social-media-sentiment-nlp
- GitHub (codigo fuente, pipeline y demo Streamlit): https://github.com/meminksr/social-media-sentiment-nlp
- Dataset Corona NLP: https://huggingface.co/datasets/Yongying/Corona_NLP_train
- Dataset Twitter Airline Sentiment: https://huggingface.co/datasets/osanseviero/twitter-airline-sentiment
