# ArturoBE21/simcse-bert-base-snli-sup

## Resumen

SimCSE-bert-base-snli-sup es un modelo de embeddings de frases obtenido mediante ajuste fino supervisado de google-bert/bert-base-uncased con el método SimCSE (Gao, Yao y Chen, 2021) sobre pares de inferencia del corpus SNLI. Lo desarrolla ArturoBE21 en el marco de un proyecto de la Universidad Politécnica de Yucatán. Su función es transformar oraciones en vectores densos de 768 dimensiones comparables mediante similitud coseno, lo que lo hace útil para tareas de similitud semántica, deduplicación y recuperación de frases cortas en inglés.

El modelo parte de la arquitectura BERT-base (transformer encoder de 12 capas y 109.482.240 parámetros totales) y se entrena con pérdida contrastiva, usando las hipótesis de entailment como positivos y las de contradicción como negativos duros. Se distribuye en safetensors con la librería sentence-transformers y licencia Apache 2.0, lo que facilita su integración en pipelines existentes de embeddings.

Es relevante como ejemplo reproducible y ligero de ajuste SimCSE supervisado: entrena en una sola Tesla T4, con 33.351 pares y 3 épocas, y alcanza un Spearman de 82,29 en el split de desarrollo de STS-B. No obstante, sus dimensiones de entrenamiento (secuencias de 32 tokens, corpus de frases cortas en inglés) limitan su uso fuera de ese dominio.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer encoder BERT-base (12 capas) con pooling [CLS] y cabeza MLP |
| Parametros totales | 109.482.240 |
| Parametros activos | no disponible (no es MoE) |
| Longitud de contexto | 128 tokens en inferencia; entrenamiento con max length 32 |
| Tipos de cuantizacion | no disponible (pesos safetensors en float32/float16; compatible con cuantizacion estandar de sentence-transformers, no documentada por el autor) |
| Idiomas soportados | en (ingles) |
| Licencia | apache-2.0 |
| Formato de pesos | safetensors (libreria sentence-transformers) |

## Arquitectura y entrenamiento

El modelo es un BERT-base-uncased completo (todos los pesos se ajustan, no solo la cabeza) al que se aplica la receta SimCSE supervisada. Durante el entrenamiento se usa pooling del token [CLS] seguido de una cabeza MLP; esa cabeza se conserva en inferencia, de modo que el vector final de 768 dimensiones no es simplemente el estado oculto del [CLS]. La pérdida es contrastiva con temperatura 0,05, dropout 0,1, learning rate 3e-05, batch size 128 y 3 épocas, en precisión float16 sobre una Tesla T4 con semilla 44.

Los datos son 33.351 pares (premisa, hipótesis de entailment) extraídos de un subconjunto de 100.000 ejemplos de SNLI; para aproximadamente el 28% de los pares se añaden hipótesis de contradicción como negativos duros. El conjunto es mucho menor que el empleado en el artículo original. El checkpoint se selecciona por el mejor Spearman en el split de desarrollo de STS-B, evaluado cada 50 pasos (el mejor aparece en el paso 100). No se documenta uso de RLHF ni DPO.

## Capacidades

- Generacion de embeddings de frases: mapea oraciones a vectores de 768 dimensiones para similitud coseno.
- Similitud semantica: comparacion de pares de frases cortas en ingles.
- Recuperacion y deduplicacion: busqueda semantica sobre corpus de oraciones breves.
- Extraccion de caracteristicas: uso como feature extractor en pipelines de sentence-transformers.
- Clasificacion por similitud: agrupamiento y filtrado basado en umbrales de coseno.
- No soporta tool calling ni function calling.
- No soporta agentes ni razonamiento multi-paso.
- No soporta vision ni audio.
- Capacidad multilingue limitada al ingles.

## Casos de uso

- Deduplicacion de resenas o titulares: se codifican las frases y se agrupan las que superan un umbral de coseno; el modelo es adecuado porque se entreno con pares de frases cortas de tipo cotidiano.
- Busqueda semantica en FAQs: indexar preguntas frecuentes en vectores de 768 dimensiones y recuperar la mas cercana a la consulta del usuario; encaja por su tamano reducido y su latencia baja en CPU.
- Filtrado de pares en anotacion: preagrupar pares de frases candidatas a parafrasis para reducir el trabajo manual, aprovechando que el entrenamiento contrastivo separa entailment de contradiccion.
- Clasificacion de textos cortos por prototipos: calcular el centroide de cada clase con embeddings y asignar nuevas frases por similitud; util para taxonomias simples en ingles.
- Deteccion de duplicados en catalogos: comparar descripciones breves de productos y marcar coincidencias semanticas antes de la revision humana.
- Evaluacion de calidad de traduccion o resumenes: medir la similitud entre una referencia y una hipotesis corta en ingles como metrica auxiliar, sin sustituir a metricas especializadas.
- Prototipado rapido en notebooks: al pesar unos 1,3 GB y ejecutarse en CPU, sirve para validar pipelines de embeddings antes de pasar a modelos mayores.

## Benchmarks y rendimiento

| Benchmark | Split | Metrica | Resultado |
|---|---|---|---|
| STS-B | dev | Spearman x 100 | 82,29 |
| STS-B | test | Spearman x 100 | 78,26 |
| STS-B | dev | Alignment | 0,169 |
| STS-B | dev | Uniformity | -3,091 |

El autor indica que el articulo original reporta 86,2 en dev y 84,25 en test para su modelo BERT-base supervisado, entrenado con datos distintos. No se han publicado otros resultados de benchmarks en la informacion disponible.

## Requisitos de hardware

- VRAM estimada para inferencia: alrededor de 0,5 GB en float16 para los pesos; en la practica menos de 1 GB con overhead de sentence-transformers.
- GPU recomendadas: cualquier GPU con al menos 2 GB de VRAM; el entrenamiento se realizo en una Tesla T4. Para lotes grandes, A100 o H100 no aportan ventaja significativa por el tamano del modelo.
- Cabe en GPU de consumo: si, en GTX 1650, RTX 3050, RTX 4060 y superiores; tambien funciona en CPU para lotes pequenos.
- Opciones de despliegue: sentence-transformers, Hugging Face Text Embeddings Inference (el modelo declara endpoints_compatible), ONNX Runtime y FastAPI con sentence-transformers. No se documenta soporte GGUF ni Ollama.
- Latencia y throughput: no disponibles en la informacion proporcionada.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | STS-B (Spearman) | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| ArturoBE21/simcse-bert-base-snli-sup | 109,5 M | 128 tokens (32 en entrenamiento) | 82,29 dev / 78,26 test | Apache 2.0 | Hugging Face |
| SimCSE supervisado del articulo (BERT-base) | 109,5 M | 32 tokens en entrenamiento | 86,2 dev / 84,25 test | Apache 2.0 (BERT-base) | Codigo y pesos publicos del paper |
| all-MiniLM-L6-v2 | 22,7 M | 256 tokens | no disponible en esta ficha | Apache 2.0 | Hugging Face |

La comparacion con all-MiniLM-L6-v2 es orientativa por categoria (embeddings de frases ligeros en ingles); no se dispone de sus cifras de STS-B en la informacion proporcionada.

## Limitaciones y advertencias

- Entrenado sobre SNLI, compuesto por leyendas de imagenes cortas en ingles: rinde mejor con frases simples y cotidianas y puede degradarse en textos largos o tecnicos.
- Solo se evaluo en STS-B; no hay garantia de calidad en otros dominios, documentos largos ni otros idiomas.
- Las frases se truncan a 128 tokens en inferencia, y el entrenamiento uso max length 32, por lo que el modelo no aprendio dependencias de contexto largo.
- Hereda los sesgos de BERT-base y de las frases de SNLI escritas por anotadores.
- El resultado reportado corresponde a la semilla con mejor Spearman en dev entre tres semillas (42, 43, 44); la varianza entre semillas no se cuantifica en la model card.
- Riesgo de alucinacion no aplica en sentido generativo, pero si de falsos positivos en similitud: frases con solapamiento lexico pueden puntuar alto sin equivalencia semantica.
- Licencia Apache 2.0 permite uso comercial, pero el autor no ofrece garantias de rendimiento en produccion.
- El repositorio tiene pocas descargas (38) y una sola valoracion positiva, por lo que no hay validacion externa significativa.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/ArturoBE21/simcse-bert-base-snli-sup
- Modelo base: https://huggingface.co/google-bert/bert-base-uncased
- Dataset SNLI: https://huggingface.co/datasets/stanfordnlp/snli
- Articulo SimCSE (Gao, Yao y Chen, 2021): no disponible en la informacion proporcionada
- Repositorio de codigo del autor: no disponible en la informacion proporcionada
- Demos: no disponible en la informacion proporcionada
