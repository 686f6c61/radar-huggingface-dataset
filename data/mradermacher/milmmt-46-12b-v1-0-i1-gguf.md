# mradermacher/MiLMMT-46-12B-v1.0-i1-GGUF

## Resumen

MiLMMT-46-12B-v1.0-i1-GGUF es la colección de cuantizaciones GGUF con calibración imatrix del modelo multimodal MiLMMT-46-12B-v1.0, publicado originalmente por xiaomi-research y convertido a GGUF por mradermacher. El modelo base cuenta con 11.766.034.176 parámetros (aproximadamente 11,8 mil millones) y está orientado a tareas conversacionales con capacidad de visión, según indica la propia model card del repositorio de cuantizaciones. El sufijo "i1" identifica cuantizaciones ponderadas mediante fichero imatrix, una técnica que reduce la pérdida de calidad en niveles de compresión bajos frente a las cuantizaciones estáticas.

La relevancia de esta ficha radica en que el repositorio ofrece un abanico muy amplio de niveles de cuantización, desde IQ1_S (3,0 GB) hasta Q6_K (9,8 GB), lo que permite desplegar un modelo de casi 12.000 millones de parámetros en hardware de consumo con memoria limitada. La licencia es gemma, heredada del modelo base, y el único idioma declarado en los metadatos es el inglés. El repositorio tiene 5.477 descargas y un tamaño total de 138,6 GB, ya que incluye todos los ficheros de cuantización en un único espacio.

## Especificaciones técnicas

| Parámetro | Valor |
|---|---|
| Arquitectura | no disponible (modelo multimodal con capacidad de visión, según la model card) |
| Parámetros totales | 11.766.034.176 (~11,8 B) |
| Parámetros activos | no disponible |
| Longitud de contexto | no disponible |
| Tipos de cuantizacion | IQ1_S, IQ1_M, IQ2_XXS, IQ2_XS, IQ2_S, IQ2_M, Q2_K_S, Q2_K, IQ3_XXS, IQ3_XS, IQ3_S, Q3_K_S, IQ3_M, Q3_K_M, Q3_K_L, IQ4_XS, IQ4_NL, Q4_0, Q4_K_S, Q4_K_M, Q4_1, Q5_K_S, Q5_K_M, Q6_K (todas con calibración imatrix, prefijo i1) |
| Idiomas soportados | inglés (en) |
| Licencia | gemma |
| Formato de pesos | GGUF (cuantizaciones); fichero imatrix incluido para generar cuantizaciones propias |

## Arquitectura y entrenamiento

No se dispone de información detallada sobre la arquitectura interna, el número de tokens de entrenamiento, la composición del dataset ni el uso de técnicas de alineación como RLHF o DPO. La model card del repositorio de cuantizaciones únicamente indica que el modelo base es xiaomi-research/MiLMMT-46-12B-v1.0 y que se trata de un modelo de visión ("This is a vision model"), lo que implica la presencia de un proyector multimodal (mmproj) que, según la model card, se distribuye en el repositorio estático de cuantizaciones (mradermacher/MiLMMT-46-12B-v1.0-GGUF) y no en este repositorio i1.

La innovación técnica destacable de este repositorio concreto es el uso de cuantizaciones ponderadas con imatrix ("weighted/imatrix quants"), generadas con un fichero imatrix de 0,1 GB que también se distribuye. Este enfoque permite obtener cuantizaciones de baja precisión (por ejemplo, IQ2_M de 4,4 GB o IQ3_S de 5,6 GB) con una degradación de perplejidad menor que las cuantizaciones estáticas equivalentes. La model card incluye además referencias a gráficas comparativas de perplejidad entre tipos de cuantización (ikawrakow) y a las notas de Artefact2 sobre el tema.

## Capacidades

- Generación de texto conversacional en inglés, según la etiqueta "conversational" del repositorio.
- Capacidad de visión: el modelo base es multimodal y la model card indica explícitamente que se trata de un modelo de visión, con ficheros mmproj en el repositorio estático.
- Compatibilidad con endpoints (etiqueta "endpoints_compatible"), lo que facilita su integración en infraestructuras de inferencia compatibles con la API de Hugging Face.
- Uso mediante la librería transformers y mediante el ecosistema GGUF (llama.cpp y derivados).
- No se dispone de información sobre soporte de tool calling, razonamiento multi-paso, modo de pensamiento ni capacidades multilingües más allá del inglés declarado.

## Casos de uso

- Descripción y análisis de imágenes en local: gracias a la capacidad de visión del modelo base y a las cuantizaciones de 7-8 GB (Q4_K_M, Q5_K_M), se puede desplegar un asistente visual en una estación de trabajo con una GPU de consumo de 12-16 GB de VRAM, sin depender de servicios en la nube.
- Prototipado de asistentes conversacionales en inglés: la etiqueta "conversational" y la disponibilidad de cuantizaciones ligeras (IQ2_M de 4,4 GB, Q3_K_M de 6,1 GB) permiten levantar un chatbot local en portátiles con GPU de 6-8 GB para pruebas de concepto.
- Evaluación comparativa de cuantizaciones: el repositorio incluye 25 niveles de cuantización distintos más el fichero imatrix, lo que lo convierte en un banco de pruebas ideal para medir el compromiso entre tamaño, velocidad y calidad en un modelo de ~12 B.
- Generación de cuantizaciones propias: el fichero imatrix distribuido (0,1 GB) permite a desarrolladores generar sus propias cuantizaciones GGUF con calibración específica para su dominio, usando herramientas del ecosistema llama.cpp.
- Despliegue en entornos con memoria restringida: las cuantizaciones IQ1_S (3,0 GB) e IQ2_XXS (3,6 GB) permiten ejecutar el modelo en equipos con 4-6 GB de VRAM o incluso en CPU con RAM limitada, a costa de una calidad notablemente inferior.
- Integración en pipelines compatibles con endpoints: la etiqueta "endpoints_compatible" facilita servir el modelo a través de infraestructuras de inferencia estándar para aplicaciones internas de análisis de imágenes y texto en inglés.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la información disponible.

## Requisitos de hardware

- VRAM estimada para inferencia (según cuantización): IQ1_S ~3,0 GB; IQ2_M ~4,4 GB; IQ3_S ~5,6 GB; Q4_K_M ~7,4 GB; Q5_K_M ~8,5 GB; Q6_K ~9,8 GB. A estas cifras hay que sumar el espacio para el contexto KV y, en su caso, el proyector multimodal (mmproj) del repositorio estático.
- GPU recomendadas: para las cuantizaciones de 7-8 GB, una RTX 4070 Ti / RTX 4080 (12-16 GB) o superior; para Q6_K, una RTX 4090 (24 GB) o una A100/H100 si se busca throughput alto; para las cuantizaciones IQ1-IQ3, GPUs de 6-8 GB como RTX 3060 o RTX 4060.
- Cabe en GPU de consumo: sí, en prácticamente todas las cuantizaciones salvo Q6_K con contextos muy largos; las cuantizaciones IQ2-IQ3 caben incluso en GPUs de 6 GB.
- Opciones de despliegue: llama.cpp (formato nativo GGUF), Ollama y LM Studio (ambos basados en llama.cpp), y servidores compatibles con GGUF; el modelo base también es utilizable con transformers.
- Latencia y throughput estimados: no disponibles en la información proporcionada.

## Comparativa con modelos similares

| Modelo | Parámetros | Contexto | Licencia | Formato | Notas |
|---|---|---|---|---|---|
| MiLMMT-46-12B-v1.0-i1-GGUF (este) | ~11,8 B | no disponible | gemma | GGUF (25 cuantizaciones imatrix) | Visión, inglés, cuantizaciones desde 3,0 GB |
| MiLMMT-46-12B-v1.0 (base) | ~11,8 B | no disponible | gemma | safetensors (transformers) | Modelo original de xiaomi-research |
| MiLMMT-46-12B-v1.0-GGUF (estático) | ~11,8 B | no disponible | gemma | GGUF (cuantizaciones estáticas + mmproj) | Mismo modelo sin calibración imatrix |
| Alternativas de ~12 B con visión | no disponible | no disponible | no disponible | no disponible | No se dispone de datos comparativos en la información proporcionada |

No se dispone de información suficiente para comparar el rendimiento con modelos de la misma categoría; la comparativa se limita a las variantes del mismo modelo base.

## Limitaciones y advertencias

- Sesgos conocidos: no disponibles en la información proporcionada; al ser un modelo entrenado principalmente en inglés, es previsible un sesgo hacia contenidos y contextos anglosajones.
- Riesgo de alucinación: no cuantificado; como todo modelo generativo de ~12 B, existe riesgo de fabricar información, especialmente en las cuantizaciones de menor precisión (IQ1, IQ2), donde la model card advierte de calidad "very low" o "lower quality".
- Limitaciones de contexto e idioma: el único idioma declarado es el inglés; no se especifica la longitud de contexto soportada.
- Restricciones de licencia: la licencia es "gemma", lo que implica que el uso comercial y la redistribución están sujetos a los términos de la licencia Gemma de Google; es imprescindible revisar dichos términos antes de un despliegue en producción.
- Caveats para producción: las cuantizaciones IQ1_S e IQ1_M están marcadas por el autor como "for the desperate" y "mostly desperate", respectivamente, y no son recomendables para uso productivo; Q2_K_S está marcada como "very low quality". Para producción se recomienda Q4_K_M o superior. Además, el proyector multimodal (mmproj) no está en este repositorio, sino en el repositorio estático, por lo que un despliegue de visión requiere descargar ficheros de ambos espacios.

## Enlaces

- Repositorio Hugging Face (cuantizaciones imatrix): https://huggingface.co/mradermacher/MiLMMT-46-12B-v1.0-i1-GGUF
- Modelo base: https://huggingface.co/xiaomi-research/MiLMMT-46-12B-v1.0
- Repositorio de cuantizaciones estáticas (incluye mmproj): https://huggingface.co/mradermacher/MiLMMT-46-12B-v1.0-GGUF
- Página de resumen y descargas del autor: https://hf.tst.eu/model#MiLMMT-46-12B-v1.0-i1-GGUF
- FAQ y peticiones de cuantización del autor: https://huggingface.co/mradermacher/model_requests
- Guía de uso de GGUF (README de referencia de TheBloke): https://huggingface.co/TheBloke/KafkaLM-70B-German-V0.1-GGUF
- Gráfica comparativa de perplejidad entre cuantizaciones: https://www.nethype.de/huggingface_embed/quantpplgraph.png
- Notas de Artefact2 sobre tipos de cuantización: https://gist.github.com/Artefact2/b5f810600771265fc1e39442288e8ec9
