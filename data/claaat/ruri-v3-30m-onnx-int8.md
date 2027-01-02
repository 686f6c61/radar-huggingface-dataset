# claaat/ruri-v3-30m-onnx-int8

## Resumen

`claaat/ruri-v3-30m-onnx-int8` es una version cuantizada a int8 y exportada a ONNX del modelo de embeddings japones `cl-nagoya/ruri-v3-30m`, publicada por el usuario `claaat`. El objetivo es ofrecer recuperacion semantica de textos en japones sin necesidad de GPU, reduciendo el peso del repositorio de 147 MB a 38 MB (factor 3,9) y manteniendo, segun la model card, el 99,5 % y el 99,6 % de la calidad de busqueda del modelo original en dos pruebas en japones.

El modelo pertenece a la familia de codificadores tipo ModernBERT y se usa como extractor de caracteristicas: transforma cada texto en un vector de 256 dimensiones normalizado. Esta pensado para busqueda semantica, recuperacion de documentos y pipelines RAG en japones, y se integra con Sentence Transformers (backend ONNX), FastEmbed, LangChain, Python puro con `onnxruntime` y JavaScript mediante `@huggingface/transformers`.

Su relevancia actual radica en el despliegue ligero en CPU: con 4 nucleos de CPU se reporta una mejora de velocidad de 1,3 a 1,7 veces frente al ONNX completo, y con 12 hilos, 1,2 veces en textos medios y largos. La licencia Apache 2.0 facilita el uso comercial y la integracion en produccion.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | ModernBERT (transformer encoder, etiqueta `modernbert`) |
| Parametros totales | no disponible (modelo base `ruri-v3-30m`, denotacion "30m" en el nombre) |
| Parametros activos | no disponible (no es MoE) |
| Longitud de contexto | 512 tokens (truncado configurado en el ejemplo con `tokenizer.enable_truncation(512)`) |
| Tipos de cuantizacion | int8 (ONNX, archivo `onnx/model_quantized.onnx`) |
| Dimension de embedding | 256 |
| Pooling | media de tokens con normalizacion L2 |
| Idiomas soportados | japones (`ja`) |
| Licencia | Apache 2.0 |
| Formato de pesos | ONNX (int8); tokenizer en `tokenizer.json` |
| Tamano del repositorio | 38 MB (frente a 147 MB del original) |

## Arquitectura y entrenamiento

El modelo base `cl-nagoya/ruri-v3-30m` es un codificador ModernBERT de la serie Ruri v3 orientado a embeddings de frases en japones. Esta version es una cuantizacion a int8 del original exportada a ONNX, generada por el autor de la ficha a partir de los pesos oficiales de `cl-nagoya`. No se documentan en la informacion disponible detalles sobre el corpus de entrenamiento, el numero de tokens, la composicion del dataset ni si se emplearon tecnicas de RLHF o DPO.

La innovacion practica de esta version es la cuantizacion int8 con preservacion de calidad (99,5 %-100,0 % del rendimiento del original en las pruebas del autor) y la compatibilidad directa con ONNX Runtime en CPU, sin codigo remoto. El uso recomendado exige prefijos explicitos: `検索クエリ: ` para consultas y `検索文書: ` para documentos, tal como se indica en la model card y en los ejemplos de codigo.

## Capacidades

- Generacion de embeddings de texto en japones: cada texto se convierte en un vector de 256 dimensiones normalizado L2.
- Busqueda semantica y similitud textual (`sentence-similarity`).
- Recuperacion de documentos para RAG (`retrieval`, `rag`).
- Extraccion de caracteristicas (`feature-extraction`).
- Ejecucion en CPU sin GPU mediante ONNX Runtime.
- Integracion con Sentence Transformers (backend ONNX), FastEmbed, LangChain, Python puro (`onnxruntime`, `tokenizers`, `huggingface_hub`, `numpy`) y JavaScript (`@huggingface/transformers` con `dtype: "q8"`).
- Compatibilidad declarada con `text-embeddings-inference` y `endpoints_compatible`.
- No soporta generacion de texto, tool calling, agentes, vision ni audio: es exclusivamente un modelo de embeddings.

## Casos de uso

- Busqueda semantica en japones en aplicaciones web sin GPU: el modelo indexa documentos y consultas como vectores de 256 dimensiones; con una ventana de 512 tokens y ejecucion en CPU, es adecuado para servidores de bajo coste.
- RAG sobre documentacion interna japonesa: los documentos se embeben con el prefijo `検索文書: ` y las preguntas con `検索クエリ: `, permitiendo recuperar pasajes relevantes antes de pasarlos a un LLM generador.
- Chatbots de atencion al cliente en japones: recuperacion de respuestas en base a preguntas frecuentes (FAQ) mediante similitud coseno, como muestra el ejemplo de la model card con politicas de devolucion y horarios de atencion.
- Busqueda de productos o catalogos en e-commerce: comparar la consulta del usuario con descripciones de productos japoneses en tiempo real sobre CPU, con un modelo de 38 MB apto para contenedores pequenos.
- Deduplicacion y agrupacion de textos: detectar documentos o mensajes casi identicos en corpus japoneses mediante umbrales de similitud.
- Clasificacion por similitud a prototipos: asignar categorias a tickets o correos comparando su embedding con el de frases representativas de cada clase.
- Ejecucion en el navegador o en el edge con transformers.js: el formato ONNX int8 y la baja huella permiten inferencia cliente-side en JavaScript.

## Benchmarks y rendimiento

La model card no aporta resultados de benchmarks estandar (MMLU, JGLUE, MTEB, etc.). Los unicos datos numericos publicados son comparativos internos del autor:

| Metrica | Resultado reportado |
|---|---|
| Calidad frente al original (`cl-nagoya/ruri-v3-30m`) | 99,5 % y 99,6 % en dos pruebas en japones |
| Calidad frente al int8 de sirasagi62 (37 MB) | Retencion del 99,5 %-100,0 % frente al 98,2 %-99,4 % de la alternativa |
| Velocidad (4 nucleos de CPU) | 1,3 a 1,7 veces mas rapido que el ONNX completo |
| Velocidad (1 CPU, 12 hilos) | 1,2 veces mas rapido en textos medios y largos; sin ganancia clara en textos cortos |
| Reduccion de tamano | 3,9 veces menor (38 MB frente a 147 MB) |

No se han publicado resultados de benchmarks estandar en la informacion disponible.

## Requisitos de hardware

- VRAM estimada: 0 GB; el modelo esta orientado a CPU. En GPU, el consumo seria marginal por el tamano de 38 MB, aunque no se documenta.
- GPU recomendadas: no disponibles; no es el objetivo de esta version.
- Cabe en cualquier equipo consumer: el archivo ONNX int8 ocupa 38 MB, apto para portatiles, contenedores y entornos sin acelerador.
- Opciones de despliegue: Sentence Transformers 5.x con backend ONNX (`sentence-transformers[onnx]>=5.7,<6` y `transformers<4.58`), FastEmbed, LangChain (`HuggingFaceEmbeddings` con `model_kwargs={"backend": "onnx"}`), Python puro con `onnxruntime` y `CPUExecutionProvider`, JavaScript con `@huggingface/transformers`, y compatibilidad declarada con `text-embeddings-inference`.
- Latencia y throughput: no se publican valores absolutos; solo ratios relativos frente al ONNX completo (1,3-1,7x con 4 nucleos; 1,2x con 12 hilos en textos medios/largos).
- Nota de versiones: la model card advierte que Sentence Transformers 6 no se instala junto con su parte ONNX a diciembre de 2026; con la version 6 recomienda FastEmbed o el ejemplo de Python puro.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Dimension embedding | Licencia | Disponibilidad | Notas |
|---|---|---|---|---|---|---|
| `claaat/ruri-v3-30m-onnx-int8` | no disponible (30m en nombre) | 512 tokens | 256 | Apache 2.0 | ONNX int8, 38 MB | 99,5 %-100,0 % de la calidad del original |
| `cl-nagoya/ruri-v3-30m` (original) | no disponible (30m en nombre) | no disponible en esta ficha | 256 | Apache 2.0 (heredada) | Pesos originales, 147 MB | Modelo de referencia; esta version es su cuantizacion |
| `sirasagi62` ruri-v3-30m int8 | no disponible | no disponible | no disponible | no disponible | ONNX int8, 37 MB | Segun la model card, retencion del 98,2 %-99,4 % |

No se dispone de otros modelos comparables en la informacion proporcionada.

## Limitaciones y advertencias

- Solo japones: la etiqueta de idioma es `ja` y no se documenta soporte multilingue; su uso con otros idiomas no esta validado.
- No genera texto: es un modelo de embeddings, no un LLM; no sirve para generacion, razonamiento, tool calling ni agentes.
- Ventana limitada a 512 tokens: los textos mas largos se truncan, lo que puede perder informacion relevante.
- Requiere prefijos concretos (`検索クエリ: ` y `検索文書: `); omitirlos puede degradar la calidad de recuperacion.
- Cuantizacion int8: aunque la model card reporta retencion del 99,5 %-100,0 %, cualquier cuantizacion introduce perdida potencial de precision en casos limite no cubiertos por las dos pruebas del autor.
- Riesgo de alucinacion: no aplica en sentido generativo, pero la similitud semantica puede devolver pares irrelevantes; conviene fijar umbrales de score y validar en el dominio de uso.
- Sesgos: no se documentan sesgos conocidos en la informacion disponible; el modelo hereda los del corpus japones de entrenamiento del base, que no se detalla.
- Compatibilidad de versiones: conflictos entre Sentence Transformers 6 y su componente ONNX (a diciembre de 2026); usar versiones fijadas o FastEmbed.
- Repositorio recien creado (0 descargas y 0 likes en el momento de la consulta): no hay validacion independiente de la comunidad.
- El tamano del repo publicado figura como 0.0 GB en la metadata, lo que puede indicar que los archivos aun no se han subido por completo o un retraso de sincronizacion.

## Enlaces

- Hugging Face: https://huggingface.co/claaat/ruri-v3-30m-onnx-int8
- Modelo base: https://huggingface.co/cl-nagoya/ruri-v3-30m
- Libreria Sentence Transformers: https://www.sbert.net/
- ONNX Runtime: https://onnxruntime.ai/
- Transformers.js: https://huggingface.co/docs/transformers.js
