# fse/paragram-25

## Resumen

paragram-25 es un conjunto de embeddings de palabras de 25 dimensiones para 99.958 palabras del ingles, derivado del trabajo "Towards Universal Paraphrastic Sentence Embeddings" de Wieting, Bansal, Gimpel y Livescu (ICLR 2016). No es un modelo generativo ni un transformer: es una matriz de vectores estaticos en formato gensim `KeyedVectors`, empaquetada por el proyecto fse (Fast Sentence Embeddings) de Oliver Borchers para poder convertir vectores de palabras en vectores de frases mediante tecnicas de agregacion como CBOW averaging, SIF y uSIF.

El modelo resuelve un problema muy concreto: obtener representaciones de frases rapidas y de baja dimensionalidad sin depender de una red neuronal en tiempo de inferencia. Con solo 25 dimensiones por palabra, el coste computacional y de memoria es minimo, lo que lo hace util en escenarios donde el rendimiento prima sobre la calidad semantica fina, o como linea base en experimentos de similitud textual.

Es relevante ahora como pieza historica y como recurso ligero dentro del ecosistema fse 1.x. Su licencia es desconocida (el autor original no la especifico), su unico idioma es el ingles y su repo ocupa 0.0 GB con 16 descargas, lo que refleja un uso muy marginal. Para cualquier aplicacion en produccion actual conviene evaluar alternativas modernas de sentence embeddings.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Embeddings de palabras estaticos (matriz de vectores, no neuronal en inferencia) |
| Parametros totales | 99.958 palabras x 25 dimensiones = 2.498.950 valores float32 |
| Parametros activos | no disponible (no es MoE) |
| Longitud de contexto | no disponible (no aplica; es un modelo de embeddings) |
| Tipos de cuantizacion | no disponible (pesos almacenados como float32 en gensim) |
| Idiomas soportados | ingles (en) |
| Licencia | unknown (desconocida) |
| Formato de pesos | gensim `KeyedVectors` (fichero `paragram-25.model`) |

## Arquitectura y entrenamiento

No se trata de una arquitectura transformer ni de un modelo con atencion. paragram-25 es una matriz de embeddings de palabras obtenida mediante el metodo Paragram, descrito en el paper de Wieting et al. (2016). El metodo Paragram aprende representaciones de palabras optimizando directamente la similitud coseno entre pares de frases parafraseadas, en lugar de predecir contexto como Word2Vec o GloVe. El resultado son vectores que, al promediarse, aproximan la similitud semantica a nivel de frase.

La informacion disponible no detalla el numero de tokens de entrenamiento, la composicion del corpus ni si hubo etapas de ajuste adicionales. El repositorio redistribuye los vectores publicados originalmente por John Wieting en su pagina de la Universidad Carnegie Mellon, empaquetados en formato gensim por el proyecto fse. No hay innovaciones como decodificacion especulativa, atencion lineal ni modos de razonamiento: es un recurso estatico de embeddings.

## Capacidades

- Representacion de palabras en ingles: genera un vector de 25 dimensiones para cada una de las 99.958 palabras del vocabulario.
- Representacion de frases mediante agregacion: a traves de fse, combina vectores de palabras con CBOW averaging, SIF (Smooth Inverse Frequency) o uSIF para producir un vector de frase.
- Calculo de similitud semantica: permite comparar frases mediante distancia coseno, util para tareas de parafrasis y similitud textual.
- Carga eficiente en memoria: soporta memory-mapping con `Vectors.from_pretrained("paragram-25", mmap="r")` para no cargar todo en RAM.
- Compatibilidad con gensim: los vectores son un `KeyedVectors` estandar, utilizables con la API de gensim.
- Sin tool calling, sin function calling, sin capacidades de agente, sin vision, sin audio y sin generacion de texto: no es un modelo generativo.

## Casos de uso

- Linea base en experimentos de similitud textual: usar paragram-25 como referencia minima de calidad al evaluar nuevos modelos de sentence embeddings sobre tareas de parafrasis en ingles.
- Deteccion rapida de duplicados en corpus pequenos: calcular vectores de frase con SIF y comparar por coseno para agrupar titulares o frases casi identicas sin coste de GPU.
- Clasificacion de texto ligera: alimentar un clasificador lineal (regresion logistica, SVM) con los vectores de frase de 25 dimensiones en lugar de features TF-IDF, en entornos con recursos muy limitados.
- Busqueda semantica en dispositivos embebidos: gracias a su tamano minimo (unos 10 MB en float32) y al memory-mapping, puede ejecutarse en Raspberry Pi o moviles sin acelerador.
- Prototipado educativo: ilustrar como funcionan SIF y uSIF y como se construyen embeddings de frase a partir de embeddings de palabra con el paquete fse.
- Filtrado previo en pipelines de recuperacion: usar la similitud de paragram-25 como primera etapa barata para descartar candidatos antes de aplicar un reranker neuronal mas costoso.
- Analisis de similitud en ingles para investigacion historica: reproducir resultados de trabajos de 2016 sobre representaciones parafrasticas.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible. La model card no incluye metricas de las tareas STS ni de otras evaluaciones, y no se dispone de numeros verificables para este repositorio concreto.

## Requisitos de hardware

- VRAM estimada para inferencia: practicamente nula; los vectores ocupan unos 10 MB en float32 (2.498.950 valores x 4 bytes) y la agregacion de frases es una operacion de media ponderada en CPU.
- GPU recomendadas: no requiere GPU. Cualquier CPU moderna es suficiente; una GPU solo tendria sentido para procesar lotes masivos en paralelo.
- Cabe en cualquier GPU consumer y en cualquier dispositivo con unos pocos MB de RAM libre; tambien funciona en Raspberry Pi y moviles.
- Opciones de despliegue: el paquete fse 1.x (`pip install "fse<2"`) sobre gensim; tambien se puede cargar directamente el `KeyedVectors` de gensim. No aplican vLLM, llama.cpp, Ollama ni TGI porque no es un modelo generativo.
- Latencia y throughput estimados: no disponibles de forma oficial; al ser una media ponderada sobre vectores de 25 dimensiones, el coste por frase es del orden de microsegundos en CPU para frases cortas.

## Comparativa con modelos similares

| Modelo | Dimension | Vocabulario | Contexto | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| paragram-25 (este) | 25 | 99.958 palabras en | no aplica | unknown | Hugging Face (fse) |
| GloVe 6B 50d | 50 | ~400.000 palabras en | no aplica | PPDL (dominio publico) | Stanford NLP |
| Word2Vec Google News | 300 | ~3.000.000 palabras en | no aplica | propietaria (uso limitado) | Google |
| fastText en 300d | 300 | subwords, ~2M | no aplica | MIT | fastText / Hugging Face |

Frente a GloVe o fastText, paragram-25 ofrece una dimensionalidad mucho menor (25 frente a 50-300) y un vocabulario mas reducido, a cambio de un coste de almacenamiento y computo minimo. GloVe y fastText tienen licencias claras y vocabularios mayores; paragram-25 no tiene licencia declarada, lo que complica su uso comercial. No se dispone de datos de rendimiento comparativo en la informacion proporcionada.

## Limitaciones y advertencias

- Licencia desconocida: el autor original no especifico licencia, por lo que no hay permiso explicito para uso comercial ni para redistribucion; conviene tratarlo como material de investigacion.
- Solo ingles: no soporta otros idiomas, lo que limita su aplicacion en entornos multilingues.
- Vocabulario cerrado de 99.958 palabras: las palabras fuera de vocabulario (OOV) no tienen vector, lo que degrada la representacion de frases con terminos raros, nombres propios o neologismos.
- Baja dimensionalidad (25): la capacidad de representacion es limitada; puede confundir frases con significados distintos pero solapamiento lexico.
- Sin contexto: al ser embeddings estaticos, una misma palabra tiene siempre el mismo vector, ignorando polisemia y contexto sintactico.
- Riesgo de sesgos: los vectores heredan los sesgos del corpus de entrenamiento original, no documentado en la informacion disponible.
- Dependencia de fse 1.x: el repositorio usa la API antigua y requiere `fse<2`; la propia model card advierte de que para fse 2.0 hay que migrar a otro encoder del catalogo.
- Sin garantias de calidad para produccion: al no haber benchmarks publicados, no se puede verificar su rendimiento en tareas actuales.
- Fecha de creacion en 2022 y actualizacion en 2026, pero con solo 16 descargas y 0 likes: ecosistema practicamente sin mantenimiento ni validacion por la comunidad.

## Enlaces

- Repositorio en Hugging Face: https://huggingface.co/fse/paragram-25
- Paper original: https://www.cs.cmu.edu/~jwieting/wieting2016ICLR.pdf
- Pagina de John Wieting en CMU (origen de los vectores): https://www.cs.cmu.edu/~jwieting/
- Repositorio de Fast Sentence Embeddings: https://github.com/oborchers/Fast_Sentence_Embeddings
- Catalogo de modelos clasicos de fse: https://github.com/oborchers/Fast_Sentence_Embeddings/blob/master/docs/models.md
- Guia de migracion de fse 1.x a 2.0: https://github.com/oborchers/Fast_Sentence_Embeddings/blob/master/docs/migrating-from-1x.md
- Documentacion de gensim: https://radimrehurek.com/gensim/
- Web de Oliver Borchers: https://www.drborchers.com/
