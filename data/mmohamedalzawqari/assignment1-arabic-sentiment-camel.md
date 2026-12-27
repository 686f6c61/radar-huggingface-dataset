# MMohamedAlZawqari/assignment1-arabic-sentiment-camel

## Resumen

`MMohamedAlZawqari/assignment1-arabic-sentiment-camel` es un clasificador de sentimiento para resenas en arabe publicado por el usuario Mohamed AlZawqari dentro de un ejercicio academico ("assignment1"). No es un modelo neuronal: se trata de un pipeline clasico de scikit-learn entrenado sobre representaciones TF-IDF de texto limpio y serializado con joblib, con `LogisticRegression` como estimador final de la interfaz. El repositorio tiene 0 GB declarados, 0 descargas y 0 likes, lo que es coherente con un artefacto de practica personal publicado en diciembre de 2026.

El modelo aborda la polaridad de textos cortos (resenas) en arabe. El autor compara experimentalmente varias representaciones linguisticas obtenidas con CAMeL Tools (tokens morfologicos `atbtok`, lemas, raices) frente al texto simplemente limpiado, y concluye que la combinacion de TF-IDF con n-gramas 1-2 y regresion logistica sobre texto limpio es la mejor opcion (accuracy 0.6792, macro-F1 0.6780 sobre 19.973 ejemplos de test). Tambien documenta que la version de interfaz descarta las caracteristicas morfologicas porque CAMeL Tools no opera en el entorno de navegador de la demo.

Su relevancia es limitada fuera del ambito docente: no hay informacion sobre licencia, no hay arquitectura transformer y el rendimiento es modesto (por debajo del 70 % de accuracy en tres clases de sentimiento). Resulta util como referencia reproducible de un baseline clasico de PLN arabe y como ejemplo de comparativa entre preprocesado morfologico y bolsas de palabras, pero no como componente de produccion.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Pipeline scikit-learn: vectorizacion TF-IDF (n-gramas 1-2) + regresion logistica (multinomial) |
| Parametros totales | No disponible (modelo lineal disperso serializado en joblib; el numero de coeficientes depende del vocabulario TF-IDF) |
| Parametros activos | No aplica (no es un modelo MoE) |
| Longitud de contexto | No disponible (no aplica; modelo de bolsa de palabras sin ventana de contexto) |
| Tipos de cuantizacion | No disponible (no aplica; artefacto joblib, no admite cuantizacion) |
| Idiomas soportados | Arabe (`ar`) |
| Licencia | No disponible |
| Formato de pesos | joblib (`model.joblib`/`vectorizer.joblib`, serializacion de scikit-learn) |

## Arquitectura y entrenamiento

El modelo sigue un enfoque clasico de clasificacion de texto: preprocesado del arabe (limpieza y normalizacion, tokenizacion, analisis morfologico con CAMeL Tools en los experimentos comparativos —`d3tok`, `atbtok`, `bwtok`, extraccion de raiz, lema y etiqueta POS— y recomposicion), extraccion de caracteristicas con TF-IDF y clasificacion mediante modelos lineales. En la comparativa del autor, `MultinomialNB` se aplico a cuatro representaciones (texto limpio, tokens morfologicos `atbtok`, lemas y raices) y `LogisticRegression` al texto limpio con n-gramas de 1 y 2; esta ultima fue la de mayor accuracy y se empaqueto como modelo servido en la interfaz.

Los datos provienen de `ar_reviews_100k.tsv`, un corpus de resenas arabes de 100.000 filas originalmente publicado en Kaggle por `abedkhooli` (`arabic-100k-reviews`). El conjunto de test empleado para las metricas tiene 19.973 ejemplos. No hay informacion disponible sobre el numero de tokens procesados, la composicion exacta del dataset, la presencia de ajuste fino con RLHF/DPO ni tecnicas avanzadas como decodificacion especulativa o atencion lineal, por ser un modelo no neuronal. Tampoco se documenta la hiperparametrizacion final de `LogisticRegression` (regularizacion, C, numero de iteraciones).

## Capacidades

- Clasificacion de polaridad de textos cortos en arabe (resenas), con etiquetas de sentimiento segun el dataset de origen; no se detalla la lista exacta de clases en la informacion proporcionada.
- Inferencia rapida en CPU por tratarse de un modelo lineal disperso.
- Reproduccion de la comparativa de representaciones linguisticas (texto limpio, `atbtok`, lema, raiz) mediante los artefactos y el codigo del ejercicio.
- Soporte de tool calling / function calling: no disponible.
- Razonamiento multi-paso y agentes: no disponible.
- Capacidades multilingues: limitado a arabe (`ar`).
- Capacidades especiales (modo thinking, vision, audio): no disponible.

## Casos de uso

- Monitorizacion de resenas de comercio electronico: clasificar en lote resenas en arabe para medir polaridad agregada por producto y detectar caidas de satisfaccion. Adecuado porque el coste de inferencia en CPU es minimo y el pipeline esta entrenado sobre el mismo dominio (`ar_reviews_100k`).
- Analisis de encuestas abiertas en arabe: procesar respuestas de texto libre en cuestionarios para agrupar opiniones positivas, neutras y negativas, dado que el modelo trabaja a nivel de documento corto y no requiere GPU.
- Baseline en investigacion de PLN arabe: usar el modelo como referencia de partida (accuracy 0.6792) antes de evaluar fine-tunes de transformers como CAMeLBERT o AraBERT, siguiendo el mismo split de 19.973 ejemplos de test.
- Filtrado previo de quejas en atencion al cliente: primera pasada automatica que marca resenas negativas para revision humana, con el coste computacional propio de un clasificador lineal.
- Reproduccion docente de pipelines de preprocesado morfologico arabe: el conjunto de scripts y modelos permite demostrar el impacto de `atbtok`, lemas y raices frente al texto limpio, con metricas publicadas de cada configuracion.
- Analisis de tendencias por periodos: aplicar el clasificador a resenas acumuladas semana a semana para observar la evolucion de la polaridad sin necesidad de infraestructura de GPU ni servidores de inferencia dedicados.

## Benchmarks y rendimiento

Resultados sobre el conjunto de test de 19.973 ejemplos, tal y como publica el autor en la model card:

| Representacion | Modelo | Accuracy | Macro-F1 |
|---|---|---|---|
| Texto limpio | MultinomialNB | 0.6418 | 0.6414 |
| Tokens morfologicos (`atbtok`) | MultinomialNB | 0.6398 | 0.6393 |
| Lema | MultinomialNB | 0.6387 | 0.6384 |
| Raiz | MultinomialNB | 0.6121 | 0.6121 |
| Texto limpio (1-2 grams) | LogisticRegression | 0.6792 | 0.6780 |

El modelo servido en la interfaz es `LogisticRegression` sobre texto limpio con TF-IDF de 1-2 gramas. No se han publicado comparaciones cuantitativas con modelos de referencia externos en la informacion disponible.

## Requisitos de hardware

- VRAM estimada para inferencia: 0 GB. Es un clasificador lineal serializado en joblib, ejecutable en CPU.
- GPU recomendadas: no aplica; no requiere aceleracion. Funciona en cualquier CPU moderna.
- Cabe en consumer GPU: no procede (tampoco es necesario; basta una CPU modesta o incluso inferencia en navegador si se reimplementa el vectorizador y los coeficientes, como hace la demo del autor).
- Opciones de despliegue: carga directa con `joblib.load` y scikit-learn; empaquetado en Hugging Face Spaces mediante Gradio (existe una demo publicada por el autor); contenerizado con FastAPI o Flask. No es compatible con vLLM, llama.cpp, Ollama ni TGI por no ser un modelo transformer en formato GGUF o safetensors.
- Latencia y throughput estimados: no disponibles en la informacion proporcionada; por la naturaleza del pipeline se espera del orden de milisegundos por instancia en CPU, pero el dato no esta publicado.

## Comparativa con modelos similares

No se han publicado comparaciones con modelos externos en la informacion disponible. Los unicos terminos de comparacion son las propias configuraciones del autor incluidas en la tabla de benchmarks (MultinomialNB con texto limpio, `atbtok`, lema y raiz frente a LogisticRegression con n-gramas). No hay datos de parametros, contexto ni licencia de modelos alternativos en la informacion suministrada para construir una tabla comparativa fiable.

## Limitaciones y advertencias

- Rendimiento limitado: accuracy de 0.6792 y macro-F1 de 0.6780 sobre 19.973 ejemplos de test; cerca de un tercio del conjunto de evaluacion se clasifica incorrectamente.
- Sin contexto: es una bolsa de palabras con n-gramas, por lo que no maneja negacion de largo alcance, orden sintactico fino ni textos largos sin degradarse.
- Sesgo del dominio: entrenado exclusivamente sobre resenas (`ar_reviews_100k`); su comportamiento fuera de ese dominio (noticias, redes sociales, dialectos no representados) no esta documentado.
- Diferencia entre experimentos y modelo servido: la version de la interfaz usa solo texto limpio porque CAMeL Tools no funciona en el navegador; las mejoras por analisis morfologico (`atbtok`, lemas, raices) no estan disponibles en el artefacto desplegado y, ademas, empeoraron las metricas de MultinomialNB en el propio estudio.
- Licencia no disponible: no puede asumirse uso comercial libre; debe contactarse con el autor antes de reutilizar el modelo o los datos derivados.
- Riesgo de alucinacion: no aplica como en modelos generativos, pero si existe riesgo de falsos positivos y falsos negativos sistematicos al asignar polaridad.
- Artefacto de codigo ejecutable: la carga en produccion implica deserializacion con joblib, practica con riesgo de seguridad si el archivo proviene de fuentes no verificadas.
- Repositorio sin validacion de la comunidad: 0 descargas y 0 likes; sin revision externa ni mantenimiento documentado.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/MMohamedAlZawqari/assignment1-arabic-sentiment-camel
- Demo en Hugging Face Spaces: https://huggingface.co/spaces/MMohamedAlZawqari/assignment1-arabic-sentiment-space
- Dataset original (Kaggle, abedkhooli): https://www.kaggle.com/datasets/abedkhooli/arabic-100k-reviews
- Datos antes de limpieza: https://huggingface.co/datasets/MMohamedAlZawqari/assignment1-ar-reviews-100k-raw
- Datos despues de limpieza: https://huggingface.co/datasets/MMohamedAlZawqari/assignment1-ar-reviews-100k-cleaned
