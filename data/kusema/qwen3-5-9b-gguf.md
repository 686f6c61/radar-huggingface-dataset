# kusema/Qwen3.5-9B-GGUF

## Resumen

`kusema/Qwen3.5-9B-GGUF` es una cuantización en formato GGUF del modelo `Qwen/Qwen3.5-9B`, desarrollado por el equipo Qwen de Alibaba Cloud. El repositorio lo publica kusema, el autor de la aplicación de dictado Kusema para Windows, con el objetivo de ejecutar el modelo localmente con llama.cpp en el propio equipo del usuario. No se trata de un modelo entrenado por kusema, sino de un espejo cuantizado derivado directamente de los pesos oficiales.

El modelo base es un transformer de 9.197.093.888 parámetros (aproximadamente 9,2 miles de millones), lo que lo sitúa en la gama de 9B, adecuada para inferencia local en equipos de consumo con cuantización de 4 bits. La cuantización publicada es Q4_K_M, que ocupa alrededor de 5,8 GB en disco y permite desplegar el modelo en GPUs consumer con 8-12 GB de VRAM o incluso en CPU mediante llama.cpp.

Su relevancia radica en que ofrece una ruta reproducible y verificable para ejecutar un modelo de la familia Qwen 3.5 en local, con foco en tareas de transcripción y limpieza de dictado, notas de reuniones y preguntas en lenguaje natural. La licencia Apache 2.0 del modelo original se mantiene.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer (specificaciones detalladas de la arquitectura base no disponibles en la informacion proporcionada) |
| Parametros totales | 9.197.093.888 (~9,2B) |
| Parametros activos | No aplica (no es MoE segun los datos disponibles) |
| Longitud de contexto | No disponible |
| Tipos de cuantizacion | Q4_K_M (GGUF); el proceso documentado convierte primero a F32 y luego cuantiza a Q4_K_M |
| Idiomas soportados | No disponible |
| Licencia | Apache 2.0 |
| Formato de pesos | GGUF (archivo `Qwen3.5-9B-Q4_K_M.gguf`, 5.832.000.192 bytes) |

## Arquitectura y entrenamiento

La información disponible no detalla la arquitectura interna del modelo base `Qwen/Qwen3.5-9B` más allá de que es un modelo de generación de texto del equipo Qwen. Los parámetros totales registrados en los metadatos del Hub son 9.197.093.888, coherentes con la nomenclatura 9B. No se dispone de datos sobre número de tokens de entrenamiento, composición del dataset, uso de RLHF/DPO ni innovaciones técnicas específicas (decodificación especulativa, atención lineal, etc.) en la información proporcionada.

La cuantización fue realizada por kusema con llama.cpp build `b13759` (commit `fb64e154a6a6a0615c3520a5c24559a80794fd2d`), Python 3.14.3, torch 2.11.0+cpu y transformers 4.57.6. El proceso consistió en convertir los safetensors de `Qwen/Qwen3.5-9B` (revisión `c202236235762e1c871ad0ccb60c8ee5ba337b9a`, con verificación SHA-256 de cada archivo) a GGUF F32 mediante `convert_hf_to_gguf.py` y después cuantizar a Q4_K_M con `llama-quantize` sin importance matrix. Dos ejecuciones independientes produjeron archivos idénticos byte a byte. Solo se incluye la parte de texto, no la parte de imagen del modelo base.

## Capacidades

- Generación de texto conversacional en formato de chat (tag `conversational`).
- Procesamiento de dictado y limpieza de transcripciones, según el caso de uso declarado por el autor de la cuantización.
- Generación de notas de reuniones a partir de texto.
- Respuesta a preguntas en lenguaje natural.
- Ejecución local con llama.cpp y compatibilidad con endpoints (tag `endpoints_compatible`).
- Capacidades multilingües: no disponibles en la información proporcionada.
- Visión: excluida explícitamente de esta cuantización ("Text only: the image part of Qwen3.5 isn't included").
- Tool calling, agentes y razonamiento multi-paso: no disponibles en la información proporcionada.

## Casos de uso

- Limpieza de dictado en escritorio: la aplicación Kusema usa esta cuantización para corregir y formatear texto dictado por el usuario, ejecutando el modelo en local con llama.cpp y Q4_K_M (5,8 GB), lo que permite funcionar sin conexión y sin enviar datos a la nube.
- Generación de notas de reuniones: el modelo transforma transcripciones o notas en bruto en resúmenes estructurados; el tamaño de 9B y la cuantización de 4 bits permiten ejecución en un portátil con GPU consumer.
- Asistente de preguntas y respuestas local: respondiendo consultas del usuario sobre documentos o contexto propio, con la ventaja de privacidad al no salir del equipo.
- Integración en pipelines de texto en local: al ser GGUF compatible con llama.cpp, puede incrustarse en herramientas de escritorio o scripts que necesiten generación de texto sin dependencia de API.
- Prototipado de aplicaciones conversacionales: el tag `conversational` y la compatibilidad con endpoints permiten usarlo como backend de chat en entornos de desarrollo.
- Evaluación comparativa de cuantizaciones: al documentarse el proceso reproducible (comandos, versiones, SHA-256), sirve como referencia para verificar otras cuantizaciones GGUF del mismo modelo base.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la información disponible.

## Requisitos de hardware

- VRAM estimada para inferencia: con Q4_K_M el archivo pesa aproximadamente 5,8 GB, por lo que se requiere en torno a 6-8 GB de VRAM para cargar los pesos y atender el contexto.
- GPU recomendadas: no hay datos específicos en la información proporcionada; por tamaño de pesos, cabría en GPUs consumer con 8 GB o más (por ejemplo, RTX 3060 8 GB, RTX 4060 8 GB, RTX 4070 12 GB, RTX 4090 24 GB) y en GPUs de centro de datos como A100 o H100.
- Caben en consumer GPU: sí, según el tamaño del archivo Q4_K_M; los requisitos exactos no se detallan en la model card.
- Opciones de despliegue: llama.cpp (probado por el autor con la build `b13759`), y en general cualquier runtime compatible con GGUF; no se documentan pruebas con vLLM, Ollama o TGI en la información disponible.
- Latencia y throughput estimados: no disponibles.

## Comparativa con modelos similares

No disponible: la información proporcionada no incluye modelos comparables ni datos de rendimiento de alternativas de la misma categoría.

## Limitaciones y advertencias

- Solo texto: la parte de visión del modelo base Qwen3.5 no está incluida en esta cuantización.
- Las salidas son borradores que el usuario debe revisar ("Outputs are drafts for the user to check"), por lo que hay riesgo de errores o alucinaciones.
- La cuantización Q4_K_M introduce pérdida de precisión respecto a los pesos originales; no se ha usado importance matrix, lo que puede afectar la calidad en el nivel de 4 bits.
- No se dispone de información sobre idiomas soportados, longitud de contexto ni sesgos conocidos del modelo base.
- kusema no está afiliado ni respaldado por los autores del modelo base; la responsabilidad de la calidad del modelo original recae en el equipo Qwen.
- Licencia Apache 2.0, que permite uso comercial con las obligaciones de atribución correspondientes.
- El repositorio registra 0 descargas y 0 likes en el momento de la consulta, por lo que no hay evidencia comunitaria de uso o validación.

## Enlaces

- Repositorio Hugging Face de la cuantización: https://huggingface.co/kusema/Qwen3.5-9B-GGUF
- Modelo base: https://huggingface.co/Qwen/Qwen3.5-9B
- Aplicación Kusema: https://github.com/neulinc/kusema
