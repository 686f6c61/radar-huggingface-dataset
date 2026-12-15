# alphaedge-ai/gemma-3-270m-it-tha-32768

## Resumen

`alphaedge-ai/gemma-3-270m-it-tha-32768` es una version podada (trimmed) del modelo `google/gemma-3-270m-it`, optimizada para el idioma tailandes mediante la reduccion del vocabulario del tokenizador de 262.144 a 32.768 tokens. El resultado es un modelo un 54,76 % mas pequeno en numero de parametros (121.297.536 frente a 268.098.176 del original) y con una huella de memoria notablemente inferior, lo que facilita su despliegue en entornos con recursos limitados.

La poda se realizo con el metodo de trimming descrito en el blog de Hugging Face, usando 200.000 textos del dataset `lbourdois/fineweb-2-trimming` para identificar los tokens relevantes en tailandes y eliminar el resto del vocabulario. Al conservar la arquitectura y los pesos del modelo base, el modelo podado deberia mantener un comportamiento similar al original en tailandes, pero pierde capacidad para otros idiomas cuyos tokens fueron eliminados.

Es relevante ahora porque demuestra una tecnica sencilla y reproducible para especializar modelos multilingues pequenos en un solo idioma, reduciendo el coste de inferencia y almacenamiento sin reentrenar desde cero. El modelo esta pensado para generacion de texto conversacional en tailandes y se distribuye bajo los terminos de uso de Gemma.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer decoder-only (familia Gemma 3, `gemma3_text`) |
| Parametros totales | 121.297.536 |
| Parametros activos | no disponible (no es MoE) |
| Longitud de contexto | no disponible en la informacion proporcionada |
| Tipos de cuantizacion | no disponible (pesos en safetensors; compatible con cuantizacion estandar de transformers) |
| Idiomas soportados | tailandes (th) |
| Licencia | gemma (Gemma Terms of Use) |
| Formato de pesos | safetensors |

Datos adicionales del repositorio: tamano del repo 0,2 GB, libreria `transformers`, pipeline `text-generation`, modelo base `google/gemma-3-270m-it`, relacion con el base `quantized`, dataset de poda `lbourdois/fineweb-2-trimming`, 38 descargas y 0 likes en el momento de la consulta.

## Arquitectura y entrenamiento

El modelo hereda la arquitectura `gemma3_text` de Gemma 3 en su variante de 270 millones de parametros: un transformer decoder-only con atencion por capas y pesos preentrenados y ajustados por instrucciones en el modelo base `google/gemma-3-270m-it`. No se ha realizado un reentrenamiento completo; la intervencion consiste en reducir el vocabulario del tokenizador y recortar las filas correspondientes de la matriz de embeddings y de la cabeza de salida (lm_head), lo que explica la reduccion del 54,76 % en parametros y del 87,50 % en tamano de vocabulario.

El proceso de seleccion de tokens se apoyo en 200.000 textos del dataset `lbourdois/fineweb-2-trimming`, orientados a tailandes, para determinar que tokens del vocabulario original eran frecuentes o utiles en ese idioma y descartar el resto. No se dispone de informacion sobre el numero de tokens de entrenamiento del modelo base, la composicion completa del dataset ni detalles de RLHF o DPO en la informacion proporcionada; el informe tecnico de Gemma 3 (arXiv:2503.19786) es la referencia citada por el autor.

## Capacidades

- Generacion de texto conversacional en tailandes, con plantilla de chat aplicable mediante `apply_chat_template`.
- Razonamiento y respuesta a instrucciones heredados del modelo base ajustado por instrucciones.
- Generacion de codigo y matematicas basicas en la medida en que el vocabulario podado lo permita (no verificado en la informacion disponible).
- Soporte de tool calling / function calling: no disponible en la informacion proporcionada.
- Soporte de agentes y razonamiento multi-paso: no disponible en la informacion proporcionada.
- Capacidades multilingues: limitadas al tailandes; el propio autor advierte de que el rendimiento en otros idiomas puede degradarse porque se eliminaron tokens poco usados en el idioma seleccionado.
- Capacidades especiales (modo thinking, vision, audio): no disponible en la informacion proporcionada.

## Casos de uso

- Atencion al cliente en tailandes: el modelo puede gestionar conversaciones multi-turno en tailandes con una huella de memoria muy reducida, adecuado para despliegues en servidores modestos o en el borde.
- Clasificacion y etiquetado de texto tailandes: al ser un modelo de 121 millones de parametros, permite procesar grandes volumenes de texto en tailandes con coste bajo, por ejemplo para moderacion o categorizacion de contenidos.
- Generacion de resumenes y respuestas en tailandes: util para resumir documentos o articulos en tailandes en pipelines batch donde la latencia no es critica.
- Prototipado rapido de asistentes conversacionales: su tamano permite cargarlo en una GPU consumer o incluso en CPU, lo que facilita iterar sobre prompts y plantillas de chat antes de pasar a un modelo mayor.
- Educacion y tutoria en tailandes: generacion de explicaciones y respuestas a preguntas frecuentes en tailandes en entornos con recursos limitados, como aulas o dispositivos locales.
- Filtrado y preprocesado de corpus tailandeses: el modelo puede usarse para generar datos sinteticos o etiquetas auxiliares en pipelines de preparacion de datos para modelos mayores.
- Inferencia en el borde o en contenedores ligeros: el repositorio ocupa 0,2 GB, lo que permite empaquetarlo en imagenes Docker pequenas o desplegarlo en dispositivos con poca RAM.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible.

## Requisitos de hardware

- VRAM estimada para inferencia: al tratarse de 121 millones de parametros en `safetensors`, el modelo en precision completa (fp32) ocupa aproximadamente 0,5 GB de pesos; en fp16/bf16 alrededor de 0,25 GB; en cuantizacion de 8 bits o 4 bits, por debajo de 0,2 GB. La VRAM total dependera tambien del contexto y del batch.
- GPU recomendadas: cualquier GPU consumer moderna (RTX 3060, RTX 4060, RTX 4090) es mas que suficiente; tambien funciona en GPU de datacenter (A100, H100) aunque estan sobredimensionadas para este tamano.
- Cabe en GPU consumer: si, en practicamente cualquier GPU con al menos 1-2 GB de VRAM libre; tambien es viable en CPU.
- Opciones de despliegue: `transformers` (libreria indicada en el repositorio), `text-generation-inference` (etiqueta `text-generation-inference` y `endpoints_compatible` en los tags), y en general cualquier runtime compatible con modelos `gemma3_text` en formato safetensors; no se confirma soporte de GGUF ni Ollama en la informacion disponible.
- Latencia y throughput estimados: no disponible en la informacion proporcionada.

## Comparativa con modelos similares

| Modelo | Parametros | Vocabulario | Contexto | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| alphaedge-ai/gemma-3-270m-it-tha-32768 | 121.297.536 | 32.768 | no disponible | gemma | Hugging Face |
| google/gemma-3-270m-it | 268.098.176 | 262.144 | no disponible | gemma | Hugging Face |
| Otros modelos podados de la familia Gemma 3 | no disponible | no disponible | no disponible | gemma | no disponible |

La comparativa principal es frente al modelo base `google/gemma-3-270m-it`: el podado reduce parametros un 54,76 % y vocabulario un 87,50 %, a cambio de perder cobertura multilingue fuera del tailandes. No se dispone de datos de rendimiento comparativo en la informacion proporcionada.

## Limitaciones y advertencias

- El vocabulario se ha reducido a 32.768 tokens; el autor advierte explicitamente de que el rendimiento en idiomas distintos del tailandes puede degradarse porque se eliminaron tokens poco usados en el idioma seleccionado.
- Riesgo de alucinacion: inherente a los modelos de generacion de texto de este tamano; no hay evaluaciones publicadas en la informacion disponible.
- Sesgos conocidos: no disponible en la informacion proporcionada; al derivar de Gemma 3 hereda los sesgos del modelo base.
- Restricciones de licencia: uso sujeto a los Gemma Terms of Use; el modelo no esta afiliado ni respaldado por Google. Es necesario revisar los terminos antes de un uso comercial.
- El modelo es una poda del base sin reentrenamiento posterior; el autor indica que "deberia" comportarse de forma similar al original en tailandes, pero no se aportan metricas que lo confirmen.
- La longitud de contexto no se especifica en la informacion proporcionada; conviene verificarla en la configuracion del modelo antes de usarlo en produccion.
- El modelo tiene un numero muy bajo de descargas (38) y 0 likes, lo que sugiere poca validacion por parte de la comunidad.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/alphaedge-ai/gemma-3-270m-it-tha-32768
- Modelo base: https://huggingface.co/google/gemma-3-270m-it
- Dataset de poda: https://huggingface.co/datasets/lbourdois/fineweb-2-trimming
- Blog sobre trimming: https://huggingface.co/blog/lbourdois/introduction-to-trimming
- Informe tecnico de Gemma 3: https://arxiv.org/abs/2503.19786
- Terminos de uso de Gemma: https://ai.google.dev/gemma/terms
