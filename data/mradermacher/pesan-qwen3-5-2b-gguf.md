# mradermacher/Pesan-Qwen3.5-2B-GGUF

## Resumen

Pesan-Qwen3.5-2B-GGUF es la version cuantizada en formato GGUF del modelo muhddahlan/Pesan-Qwen3.5-2B, realizada por mradermacher. Se trata de un modelo de aproximadamente 1.880 millones de parametros derivado de la familia Qwen3.5, afinado para tareas de extraccion de informacion estructurada (JSON) en indonesio e ingles, con un enfoque especifico en el procesamiento de pedidos.

El modelo resuelve el problema de convertir texto libre en datos estructurados tipo JSON de forma local y ligera, algo util para pipelines de procesamiento de pedidos en comercio electronico o sistemas de gestion. Al estar disponible en cuantizaciones GGUF desde 1,1 GB (Q2_K) hasta 3,9 GB (f16), puede ejecutarse en hardware modesto, incluso en CPU, con llama.cpp u Ollama.

Su relevancia actual reside en que ofrece una alternativa pequena y de licencia Apache 2.0 para tareas de extraccion de informacion en produccion, sin requerir GPUs de gran memoria ni servicios en la nube. El modelo original incluye tambien un suplemento multimodal (mmproj), lo que sugiere capacidades de vision en el modelo base.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer (derivada de Qwen3.5); no disponible el detalle exacto |
| Parametros totales | 1.881.825.088 |
| Parametros activos | no disponible |
| Longitud de contexto | no disponible |
| Tipos de cuantizacion | Q2_K, Q3_K_S, Q3_K_M, Q3_K_L, Q4_K_S, IQ4_XS, Q4_K_M, Q5_K_S, Q5_K_M, Q6_K, Q8_0, f16, mmproj-Q8_0, mmproj-f16 |
| Idiomas soportados | indonesio (id), ingles (en) |
| Licencia | Apache 2.0 |
| Formato de pesos | GGUF (llama.cpp); el modelo base en transformers |

## Arquitectura y entrenamiento

El modelo base es muhddahlan/Pesan-Qwen3.5-2B, un modelo de la familia Qwen3.5 con 1.880 millones de parametros. La model card del repositorio cuantizado no detalla la arquitectura interna (numero de capas, dimensiones, mecanismo de atencion), el volumen de tokens de entrenamiento ni si se aplicaron tecnicas de RLHF o DPO. Tampoco se documenta la composicion del dataset.

La version publicada aqui es una cuantizacion estatica realizada con la herramienta de mradermacher (quantize_version 2, convert_type hf). Se ofrecen cuantizaciones de la familia K-quant y una IQ4_XS, ademas de dos variantes del proyector multimodal (mmproj-Q8_0 y mmproj-f16), lo que indica que el modelo original incorpora un componente de vision. No habia cuantizaciones ponderadas/imatrix disponibles en el momento de la publicacion.

## Capacidades

- Extraccion de informacion estructurada en JSON a partir de texto libre, con enfasis en pedidos.
- Generacion de texto conversacional (tag conversational).
- Soporte de dos idiomas: indonesio e ingles.
- Capacidades multimodales en el modelo base, gracias al proyector mmproj incluido en el repositorio.
- Compatible con endpoints (tag endpoints_compatible).
- No se documenta soporte explicito de tool calling, agentes o modo de razonamiento en la informacion disponible.

## Casos de uso

- Extraccion de pedidos desde mensajes de clientes: el modelo convierte texto no estructurado (por ejemplo, pedidos escritos en chat) en JSON con campos como producto, cantidad y direccion, lista para insertar en un sistema de gestion.
- Automatizacion de atencion al cliente en indonesio: puede procesar conversaciones en indonesio y devolver respuestas o extraer intenciones estructuradas, aprovechando el soporte nativo del idioma.
- Procesamiento local en dispositivos sin GPU: con la cuantizacion Q4_K_S (1,3 GB) puede ejecutarse en CPU con llama.cpp u Ollama, adecuado para entornos con recursos limitados.
- Pipelines de enriquecimiento de datos: extraccion de entidades y campos desde correos o formularios en ingles e indonesio para alimentar bases de datos o APIs.
- Prototipado rapido de asistentes conversacionales: por su tamano reducido y licencia permisiva, sirve para validar flujos conversacionales antes de escalar a modelos mayores.
- Analisis multimodal basico: con los ficheros mmproj disponibles, puede procesar imagenes junto con texto en tareas de extraccion, siempre que el runtime lo soporte.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible.

## Requisitos de hardware

- VRAM estimada para inferencia: desde aproximadamente 1,1 GB (Q2_K) hasta 3,9 GB (f16) para los pesos; el suplemento multimodal anade entre 0,5 y 0,8 GB.
- GPU recomendadas: no se especifican; por tamano, cualquier GPU consumer con 4-6 GB de VRAM es suficiente para las cuantizaciones mayores.
- Cabe en GPU consumer: si, practicamente cualquier GPU moderna (GTX 1060 6 GB, RTX 3060, RTX 4090) y tambien en CPU.
- Opciones de despliegue: llama.cpp, Ollama, y cualquier runtime compatible con GGUF; el modelo base puede usarse con transformers.
- Latencia y throughput estimados: no disponibles.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Licencia | Formato |
|---|---|---|---|---|
| Pesan-Qwen3.5-2B-GGUF | ~1,88 B | no disponible | Apache 2.0 | GGUF |
| Modelo base muhddahlan/Pesan-Qwen3.5-2B | ~1,88 B | no disponible | Apache 2.0 | transformers |
| Equivalentes de la familia Qwen3 1.5B-3B | no disponible | no disponible | no disponible | no disponible |

No se dispone de datos de rendimiento ni de modelos comparables confirmados en la informacion proporcionada.

## Limitaciones y advertencias

- Sesgos conocidos: no documentados; al estar afinado para indonesio e ingles, su comportamiento en otros idiomas puede degradarse.
- Riesgo de alucinacion: como cualquier modelo de 2B, puede generar campos JSON inventados o mal formados en entradas ambiguas; conviene validar la salida con un esquema.
- Limitaciones de contexto e idioma: solo se declaran indonesio e ingles; la longitud de contexto no esta documentada.
- Restricciones de licencia: Apache 2.0 permite uso comercial, pero se recomienda revisar tambien la licencia y condiciones del modelo base.
- Caveat de produccion: las cuantizaciones Q2_K y Q3_K_S presentan menor calidad; para produccion se recomienda Q4_K_S, Q4_K_M o superiores. Las cuantizaciones ponderadas/imatrix no estaban disponibles.

## Enlaces

- Repositorio Hugging Face: https://huggingface.co/mradermacher/Pesan-Qwen3.5-2B-GGUF
- Modelo base: https://huggingface.co/muhddahlan/Pesan-Qwen3.5-2B
- Pagina de descargas del cuantizador: https://hf.tst.eu/model#Pesan-Qwen3.5-2B-GGUF
- Guia de uso de GGUF (TheBloke): https://huggingface.co/TheBloke/KafkaLM-70B-German-V0.1-GGUF
- Notas sobre cuantizaciones (Artefact2): https://gist.github.com/Artefact2/b5f810600771265fc1e39442288e8ec9
- Solicitudes de cuantizacion: https://huggingface.co/mradermacher/model_requests
