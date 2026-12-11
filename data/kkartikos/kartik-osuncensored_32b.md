# KKartikos/Kartik-OSuncensored_32b

## Resumen

KARTIK OS 32B es una distribución en formato GGUF de un modelo conversacional de 32 000 millones de parámetros, publicada por KKartikos (Kartik Kamboj, organización KKartikos AI) bajo el identificador `KKartikos/Kartik-OSuncensored_32b`. No se trata de un modelo entrenado desde cero: es un empaquetado del modelo base `huihui-ai/Qwen3-32B-abliterated`, que a su vez deriva de la familia Qwen3 de Alibaba. El autor declara explícitamente que no ha creado los pesos subyacentes y que su aportación se limita al empaquetado, la documentación, la verificación, el arte gráfico y la identidad del runtime.

El modelo es denso, con 32,76 mil millones de parámetros totales y activos por token (no es MoE), arquitectura `qwen3` según la cabecera del GGUF y una longitud de contexto de 40 960 tokens. Se distribuye como un único archivo `KARTIK_OS_Model.gguf` de 15,97 GB, pensado para ejecutarse en local con llama.cpp o `llama-cpp-python`, sin depender de la Inference API de Hugging Face.

Su relevancia es doble: por un lado, ofrece un modelo de 32B en un solo archivo fácil de desplegar en máquinas propias; por otro, la línea "abliterated" implica que se han eliminado o atenuado los mecanismos de rechazo del modelo original, lo que lo orienta a usos donde se requiere baja censura y conlleva implicaciones éticas y de licencia que conviene revisar antes de usarlo en producción.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | `qwen3` (transformer denso), según cabecera del GGUF |
| Parametros totales | 32 762 123 264 (32,76 B) |
| Parametros activos | 32,76 B (modelo denso, no MoE) |
| Longitud de contexto | 40 960 tokens (según metadatos del GGUF) |
| Tipos de cuantizacion | GGUF cuantizado (el repositorio distribuye un único archivo, `KARTIK_OS_Model.gguf`, de 15,97 GB); niveles concretos de cuantización no disponibles |
| Idiomas soportados | no disponible (la model card no los detalla) |
| Licencia | `apache-2.0-with-third-party-notice` (etiquetada como `other` en los tags) |
| Formato de pesos | GGUF (runtime llama.cpp) |
| Modelo base | `huihui-ai/Qwen3-32B-abliterated` |
| Tamano del repositorio | 16,0 GB |
| Descargas / likes | 1372 descargas, 2 likes |
| Fecha de creacion / actualizacion | 2026-11-24 / 2026-12-09 |

## Arquitectura y entrenamiento

La arquitectura es la de Qwen3 en variante densa, identificada como `qwen3` en la cabecera del GGUF. Al ser un modelo denso, los 32,76 B de parámetros se emplean íntegramente en cada token generado, lo que determina directamente los requisitos de memoria y el coste de inferencia. No hay mezcla de expertos ni parámetros activos reducidos.

No se dispone de información sobre el proceso de entrenamiento original (número de tokens, composición del dataset, fases de RLHF o DPO) en la documentación proporcionada; esos datos corresponderían a la model card de Qwen3-32B y a la del modelo intermedio `huihui-ai/Qwen3-32B-abliterated`, que no se incluyen aquí. La transformación "abliterated" consiste en una modificación de los pesos orientada a suprimir la dirección de rechazo del modelo, un procedimiento habitualmente realizado mediante edición de pesos y no mediante reentrenamiento completo. La model card de esta distribución no detalla la metodología exacta aplicada en ese paso.

La aportación del publicador se centra en el empaquetado: un único archivo GGUF, un notebook que detecta el entorno (Kaggle, Colab o local), comprueba el tamaño del archivo descargado contra Hugging Face, planifica la memoria antes de cargar y abre una interfaz de chat sobre llama.cpp.

## Capacidades

- Generación de texto conversacional multi-turno, con el formato de chat soportado por `create_chat_completion` de `llama-cpp-python`.
- Razonamiento y respuesta a instrucciones heredados del modelo base Qwen3-32B.
- Generación de código y tareas de matemáticas, como capacidades propias de la familia Qwen3 (no verificadas de forma específica en esta distribución).
- Ejecución local completa en CPU o GPU mediante llama.cpp, sin dependencia de servicios en la nube.
- Contexto largo de hasta 40 960 tokens, adecuado para documentos extensos o conversaciones prolongadas.
- Comportamiento con menor tasa de rechazos debido a la modificación "abliterated" del modelo base.
- No se documentan en la información disponible capacidades de tool calling, function calling, agentes, visión, audio ni modo de razonamiento explícito con etiquetas think para esta distribución concreta.

## Casos de uso

- Asistente conversacional local: el modelo puede mantener conversaciones multi-turno en una máquina propia gracias a sus 40 960 tokens de contexto y a su despliegue en un único archivo GGUF con llama.cpp, sin enviar datos a terceros.
- Procesamiento de documentos largos: con 40 960 tokens de ventana se pueden resumir, extraer información o responder preguntas sobre contratos, informes o documentación técnica que no cabrían en modelos de 8K o 16K.
- Generación de texto creativo sin filtros estrictos: la variante abliterated reduce los rechazos, lo que resulta útil en escritura de ficción, guiones o contenido donde los modelos alineados suelen negarse.
- Laboratorio de investigación sobre alineación y censura: permite estudiar empíricamente las diferencias de comportamiento entre un modelo alineado y su versión abliterated, comparando respuestas ante los mismos prompts.
- Entorno de desarrollo sin conectividad: al ejecutarse con llama.cpp en local, sirve como asistente de programación o de redacción en máquinas aisladas o con requisitos de confidencialidad.
- Prototipado y evaluación de pipelines: el notebook incluido facilita probar el modelo en Kaggle o Colab con GPUs gratuitas o de alquiler antes de invertir en hardware propio.
- Base para ajuste fino o experimentación: los pesos en GGUF no son el formato ideal para entrenamiento, pero el modelo base en safetensors (Qwen3-32B-abliterated) puede servir de punto de partida para adaptaciones posteriores.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible. La model card no incluye métricas de MMLU, HumanEval, GSM8K ni comparaciones cuantitativas con otros modelos.

## Requisitos de hardware

- VRAM estimada: el autor propone como regla de planificación el tamaño del archivo más un 25 % de margen, es decir, aproximadamente 20,0 GB para el archivo de 15,97 GB. Esta cifra no ha sido medida en un dispositivo concreto.
- GPU recomendadas: no especificadas por el autor. Por el tamaño del modelo, una GPU de 24 GB (RTX 3090, RTX 4090) queda justa para el archivo completo con contexto moderado; una A100 de 40 GB o 80 GB, o una H100, permiten cargar el modelo con holgura y contextos más largos.
- Cabe en GPU de consumo: sí, en tarjetas de 24 GB o más, aunque con limitaciones de contexto y posible offload parcial. En GPUs de 16 GB o menos será necesario descargar capas a CPU (`-ngl` reducido), con la consiguiente pérdida de velocidad.
- Opciones de despliegue: llama.cpp (`llama-cli`, `llama-server`), `llama-cpp-python`, y cualquier frontend compatible con GGUF (por ejemplo, interfaces basadas en llama.cpp). La Inference API de Hugging Face no es aplicable a este repositorio, según el propio autor.
- Latencia y throughput: no disponibles. Dependen del hardware, del número de capas descargadas a GPU y de la longitud de contexto configurada.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Formato | Licencia | Notas |
|---|---|---|---|---|---|
| KARTIK OS 32B (esta ficha) | 32,76 B denso | 40 960 | GGUF | apache-2.0-with-third-party-notice | Distribución de un solo archivo, variante abliterated |
| Qwen3-32B (original) | 32,8 B denso | hasta 32 768 en su versión base, ampliable según configuración | safetensors, GGUF | Apache 2.0 | Modelo alineado de referencia de la misma familia |
| huihui-ai/Qwen3-32B-abliterated | 32,8 B denso | equivalente al base | safetensors | según modelo base | Modelo intermedio del que deriva esta distribución |
| Modelos de ~30B de otras familias (p. ej., Llama 3.x 32B) | ~32 B denso | 128K en algunos casos | safetensors, GGUF | licencias comunitarias con restricciones | Alternativas de tamaño comparable; datos de rendimiento no comparados aquí |

No se dispone de datos de benchmarks que permitan una comparación cuantitativa de rendimiento entre estas opciones en la información proporcionada.

## Limitaciones y advertencias

- La variante "abliterated" suprime los mecanismos de rechazo del modelo original: puede generar contenido ofensivo, inseguro o inapropiado, y no debe desplegarse en aplicaciones orientadas al público sin filtros adicionales.
- Riesgo de alucinación inherente a los modelos de lenguaje de esta escala; no se ha publicado ninguna evaluación específica de fidelidad para esta distribución.
- La model card no detalla los idiomas soportados; el rendimiento multilingüe real no está verificado.
- La licencia `apache-2.0-with-third-party-notice` implica obligaciones de atribución a terceros; conviene revisar el apartado de licencia del repositorio antes de un uso comercial.
- El autor no ha creado los pesos originales y no ofrece garantías sobre el comportamiento del modelo base ni sobre la modificación abliterated.
- El repositorio distribuye un único archivo GGUF; no se documentan niveles alternativos de cuantización en la información disponible, lo que limita el ajuste fino a hardware modesto.
- Las cifras de memoria son estimaciones de planificación (tamaño del archivo + 25 %), no mediciones reales.
- El modelo tiene solo 2 likes y 1372 descargas, lo que sugiere una validación comunitaria muy limitada.
- No se documentan capacidades de tool calling ni de agentes para esta distribución, por lo que no debería asumirse su disponibilidad en producción.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/KKartikos/Kartik-OSuncensored_32b
- Modelo base: https://huggingface.co/huihui-ai/Qwen3-32B-abliterated
- Notebook incluido: https://huggingface.co/KKartikos/Kartik-OSuncensored_32b/blob/main/notebook.ipynb
- Guía de hardware del autor: https://huggingface.co/KKartikos/Kartik-OSuncensored_32b/blob/main/docs/HARDWARE.md
- Apartado de licencia: https://huggingface.co/KKartikos/Kartik-OSuncensored_32b#license
- Perfil del autor: https://huggingface.co/KKartikos
- Referencia arXiv citada en los tags (arxiv:2310.06825): https://arxiv.org/abs/2310.06825
