# makoomaky/prh-text-109m-n

## Resumen

`prh-text-109m-n` es una reinicializacion independiente del codificador de texto de 109M de parametros propuesto por Balestriero y LeCun (arXiv:2610.39302), publicada por el autor makoomaky (Alexander Sukhochev). El modelo parte de la arquitectura BERT uncased, con atencion causal configurada para prediccion del siguiente token, y se entrena exclusivamente con leyendas de imagen-texto procedentes del conjunto Recap-DataComp-1B. Se distribuye como exportacion sin la cabeza de modelado de lenguaje, orientada a extraccion de caracteristicas y generacion de embeddings de texto.

La relevancia del modelo reside en que permite reproducir y comparar de forma aislada las representaciones de un codificador de texto entrenado con un objetivo de prediccion autorregresiva pero utilizada como encoder (mediante pooling por media enmascarada). Se publican varios checkpoints intermedios (epocas 1, 2, 3, 5, 10, 25, 44, 50, 75 y 90) y variantes hermanas `g` y `b`, lo que facilita el estudio de la estabilidad de las representaciones a lo largo del entrenamiento.

Con 108.891.648 parametros, ventana de contexto de 512 posiciones (configuracion BERT estandar), pesos en FP32 y licencia Apache 2.0, el modelo interesa a equipos de investigacion en vision-lenguaje y a desarrolladores que necesitan un encoder de text pequeno, desplegable en CPU, para tareas de alineacion multimodal segun la propia evaluacion publicada (10-NN mutuo 0,11191 frente a DINOv2-B en WIT-1024; Spearman 0,4866 en STS-B).

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | BERT con atencion causal (is_decoder=True), configuracion uncased de 12 capas, dimension oculta 768 |
| Parametros totales | 108.891.648 |
| Parametros activos | no disponible (modelo denso) |
| Longitud de contexto | 512 tokens (configuracion BERT estandar; no se especifica otra en la model card) |
| Tipos de cuantizacion | no disponible (se distribuyen pesos en FP32; no se publican versiones cuantizadas) |
| Idiomas soportados | no disponibles (tokenizador BERT uncased multilingue limitado; el autor no declara idiomas) |
| Licencia | Apache 2.0 (tokenizador Google BERT uncased tambien Apache 2.0) |
| Formato de pesos | safetensors (FP32; un fichero `model.safetensors` por checkpoint) |

## Arquitectura y entrenamiento

El modelo reutiliza la topologia BERT-base uncased (12 capas, 768 de dimension, tokenizador de Google) con una diferencia clave: la atencion es causal, de modo que cada token solo puede atender a posiciones anteriores. El objetivo de entrenamiento es la prediccion del siguiente token sobre una leyenda por fila, pero la exportacion omite la cabeza de modelado de lenguaje; para obtener embeddings se aplica media enmascarada sobre la ultima capa oculta (o combinacion de las dos ultimas capas en las evaluaciones publicadas).

El entrenamiento se realizo desde cero durante 439.380 actualizaciones sobre 899.850.240 presentaciones de filas del pool Recap-DataComp-1B (revision fijada en el Hub), con repeticiones posibles de filas. Cada fila contiene dos leyendas generadas por un modelo de vision-lenguaje. No se menciona uso de RLHF, DPO ni ajuste por instrucciones. El fichero raiz corresponde a la epoca 90 y se acompanan checkpoints de las epocas 1, 2, 3, 5, 10, 25, 44, 50 y 75, junto con sumas SHA-256 para verificar integridad.

## Capacidades

- Generacion de embeddings de texto mediante pooling por media enmascarada sobre la salida del encoder.
- Extraccion de caracteristicas ocultas por capa (util para analisis de representaciones y alineacion con modelos de vision como DINOv2).
- Modelado autorregresivo interno (atencion causal) util para estudiar objetivos de prediccion del siguiente token en codificadores.
- No incorpora cabeza de generacion de texto ni de clasificacion; cualquier tarea supervisada requiere una cabeza externa.
- Soporte de tool calling: no disponible.
- Soporte de agentes y razonamiento multi-paso: no disponible.
- Capacidades multilingues: no declaradas.
- Capacidades especiales (thinking mode, vision, audio): no disponibles.

## Casos de uso

- Estudio de alineacion vision-lenguaje: investigadores pueden reproducir la evaluacion del autor (10-NN mutuo frente a DINOv2-B sobre WIT-1024 y CKA lineal) para comparar codificadores de texto entrenados con objetivos distintos; el modelo es adecuado porque la propia model card documenta estas metricas y proporciona checkpoints intermedios.
- Analisis de dinamica de entrenamiento: la disponibilidad de checkpoints en las epocas 1, 2, 3, 5, 10, 25, 44, 50, 75 y 90 permite trazar la evolucion de las representaciones (CKA, similitud coseno, retrieval) sin reentrenar.
- Recuperacion de texto simetrica en prototipos: el encoder de 109M con pooling por media enmascarada cabe en CPU y sirve para construir indices de embeddings en pipelines pequenos; su rendimiento en STS-B (Spearman 0,4866) es modesto, por lo que se recomienda solo para validacion interna.
- Base para ajuste fino en tareas de clasificacion o ranking de texto: al ser un BERT uncased estandar con pesos en safetensors y licencia Apache 2.0, puede adaptarse con cabezas personalizadas en entornos academicos o comerciales sin restricciones de licencia.
- Reproducibilidad de articulos: investigadores que citan el trabajo de Balestriero y LeCun pueden usar esta reinicializacion semilla 1 como referencia controlada frente a sus propios entrenamientos.
- Experimentos de destilacion o congelado de encoders: al distribuir pesos FP32 sin pooler ni cabezas, el modelo se integra facilmente en configuraciones donde se congela el encoder y se entrena un adaptador para tareas downstream.

## Benchmarks y rendimiento

| Metrica | Dataset | Resultado | Detalle |
|---|---|---|---|
| 10-NN mutuo (mejor par de capas) | WIT-1024 | 0,11191 | Frente a DINOv2-B congelado |
| 10-NN mutuo (dos ultimas capas) | WIT-1024 | 0,10586 | Frente a DINOv2-B congelado |
| CKA lineal maximo | WIT-1024 | 0,34517 | Seleccion de capas realizada sobre WIT |
| Spearman rho (similitud coseno centrada) | STS-B test | 0,4866 | Con pooling nativo y con media enmascarada |

El autor especifica que estas metricas miden estructura de vecindad compartida y no rendimiento general en recuperacion de frases; no se publican resultados en MMLU, HumanEval, GSM8K ni en benchmarks de generacion, dado que el modelo no incluye cabeza generativa.

## Requisitos de hardware

- VRAM estimada para inferencia en FP32: aproximadamente 0,44 GB solo para pesos (108,9M parametros); con activaciones y batch pequeno, menos de 1 GB en CPU o GPU basicas.
- GPU recomendadas: cualquier GPU con al menos 2 GB de VRAM es suficiente; no se publican mediciones especificas en A100, H100 o RTX 4090 porque el modelo esta disenado para cargas ligeras.
- Cabe en GPU de consumo: si, en cualquier GPU consumer actual (GTX 1660, RTX 3060, RTX 4090) y en CPU; el autor documenta explicitamente el uso en CPU con PyTorch 2.11 y Transformers 5.27.1.
- Opciones de despliegue: Transformers (BertModel con `add_pooling_layer=False`), Text Embeddings Inference (tag `text-embeddings-inference`), `endpoints_compatible` en Hugging Face Inference Endpoints; no se distribuyen versiones GGUF, por lo que llama.cpp y Ollama no son compatibles sin conversion previa.
- Latencia y throughput: no disponibles; el autor no publica mediciones numericas.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Objetivo | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| prh-text-109m-n (este) | 109M | 512 | MLM autorregresivo / embeddings | Apache 2.0 | Hugging Face (checkpoints en epochs 1-90) |
| prh-text-109m-g | 109M (segun nombre) | no disponible | Variante hermana | Apache 2.0 | Hugging Face |
| prh-text-109m-b | 109M (segun nombre) | no disponible | Variante hermana | Apache 2.0 | Hugging Face |
| bert-base-uncased (Google) | 110M | 512 | MLM enmascarado | Apache 2.0 | Hugging Face |
| DINOv2-B (vision, referencia de evaluacion) | ~86M | no aplica | Embeddings visuales | Apache 2.0 (segun publicacion) | Hugging Face |

Las variantes `g` y `b` se anuncian como "otros encoders" en la model card pero no se detallan sus diferencias tecnicas. bert-base-uncased comparte arquitectura y tamano pero usa MLM bidireccional en lugar de prediccion autorregresiva, lo que explica que el modelo aqui evaluado muestre metricas especificas de alineacion con DINOv2 y no comparaciones directas con BERT-base en tareas genericas.

## Limitaciones y advertencias

- Sesgos y datos ruidosos: el modelo se entrena con leyendas web generadas por modelos de vision-lenguaje, que el autor advierte que pueden contener errores, informacion sensible y sesgos sociales.
- Alucinacion: al no incluir cabeza de generacion, el riesgo de alucinacion textual en sentido estricto es bajo, pero los embeddings pueden heredar sesgos y errores de las leyendas de entrenamiento.
- Contexto limitado: 512 tokens, insuficiente para documentos largos sin truncado o fragmentacion.
- Idiomas: no se declaran idiomas soportados; el tokenizador Google BERT uncased esta orientado al ingles, por lo que el uso en castellano puede degradar la calidad de las representaciones.
- Licencia de uso comercial: Apache 2.0 permite uso comercial, pero el autor recalca que el modelo no ha sido evaluado para usos de alto riesgo (decisiones medicas, legales o de seguridad).
- Caveat de produccion: los resultados en WIT y STS-B son modestos (10-NN mutuo 0,11191; Spearman 0,4866), por lo que la idoneidad para recuperacion en produccion debe validarse con evaluacion propia; no hay pooler ni cabezas, y la ausencia de versiones GGUF limita el despliegue sin GPU a traves de Transformers o TEI.
- Los checkpoints intermedios requieren usar la configuracion y tokenizador del directorio raiz; no se incluyen optimizador ni cabezas.

## Enlaces

- Hugging Face: https://huggingface.co/makoomaky/prh-text-109m-n
- Variante g: https://huggingface.co/makoomaky/prh-text-109m-g
- Variante b: https://huggingface.co/makoomaky/prh-text-109m-b
- Codigo y resultados: https://github.com/alex27594/prh-text-109m
- Entrenamiento: https://github.com/alex27594/prh-text-109m/tree/main/training
- Paper de referencia (Balestriero y LeCun): https://arxiv.org/abs/2610.39302
- Dataset Recap-DataComp-1B: https://huggingface.co/datasets/UCSC-VLAA/Recap-DataComp-1B
- Tokenizador original: https://huggingface.co/google-bert/bert-base-uncased
- Perfil del autor (ORCID): https://orcid.org/0009-0009-5254-3465
- Perfil del autor (OpenReview): https://openreview.net/profile?id=%7EAlexander_Sukhochev1
- Perfil del autor (LinkedIn): https://www.linkedin.com/in/alexander-sukhochev-46a74a154/
