# KKartikos/NEXORA-Next-80B

## Resumen

NEXORA Next 80B es un modelo de lenguaje de gran tamano distribuido en formato GGUF por el usuario KKartikos bajo el identificador `KKartikos/NEXORA-Next-80B`. Segun la model card, se trata de un modelo de mezcla de expertos (MoE) construido sobre la arquitectura Qwen3-Next, con una ventana de contexto declarada de hasta 262.144 tokens. El repositorio contiene un unico archivo cuantizado en Q3_K_M de 39,8 GB, orientado a su ejecucion local mediante llama.cpp y llama-cpp-python.

El modelo cuenta con 79.674.391.296 parametros totales segun los metadatos de safetensors, lo que lo situa en la categoria de ~80B. La model card no especifica el numero de parametros activos por token, dato relevante en una arquitectura MoE, ni detalla la composicion del dataset de entrenamiento ni el proceso de alineacion. La arquitectura interna identificada en la cabecera GGUF es `qwen3next`, lo que vincula el modelo a la familia Qwen3-Next de Alibaba.

La relevancia de esta ficha es limitada y debe interpretarse con cautela: el repositorio presenta una licencia sin declarar (`pending-upstream-verification`), no identifica el checkpoint base de forma explicita y no publica resultados de benchmarks. Es un artefacto de cuantizacion mas que un modelo original documentado, por lo que su evaluacion en produccion exige verificar primero la procedencia y los terminos de uso del modelo subyacente.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Qwen3-Next (MoE, identificada como `qwen3next` en la cabecera GGUF) |
| Parametros totales | 79.674.391.296 (~80B) |
| Parametros activos | no disponible |
| Longitud de contexto | hasta 262.144 tokens (segun metadatos GGUF) |
| Tipos de cuantizacion | Q3_K_M (unico archivo publicado) |
| Idiomas soportados | no disponible |
| Licencia | no disponible (`pending-upstream-verification`; la card menciona que antes figuraba `cc-by-2.5`, en revision) |
| Formato de pesos | GGUF (`NEXORA-Coder-Q3_K_M.gguf`, 39,8 GB) |

## Arquitectura y entrenamiento

La arquitectura declarada es Qwen3-Next, una familia de modelos de mezcla de expertos de Alibaba. La cabecera del archivo GGUF confirma el identificador `qwen3next`. No obstante, la model card no aporta informacion sobre el numero de expertos, la estrategia de enrutamiento, el numero de parametros activos por token ni la atencion utilizada (lineal, hibrida u otra). Tampoco se especifica el checkpoint base sobre el que se ha generado esta cuantizacion, y la propia card indica que "el checkpoint base no se nombra en este repositorio todavia".

En cuanto al entrenamiento, no hay datos disponibles sobre el numero de tokens, la composicion del dataset, el uso de RLHF, DPO u otras tecnicas de alineacion. El repositorio es un artefacto de cuantizacion Q3_K_M, no una publicacion de entrenamiento, por lo que cualquier afirmacion sobre el proceso formativo del modelo subyacente queda fuera del alcance de la informacion proporcionada.

## Capacidades

- Generacion de texto conversacional: la card incluye ejemplos de `create_chat_completion` y de modo `-cnv` en llama-cli, lo que confirma soporte de chat multi-turno.
- Contexto largo: ventana declarada de hasta 262.144 tokens, adecuada para documentos extensos, aunque la card advierte que el contexto efectivo depende de la memoria y de la configuracion del runtime.
- Generacion de codigo: el archivo se denomina "Coder" y la familia se presenta como orientada a codigo, aunque la card aclara que el nombre es el del archivo publicado y no una garantia de especializacion.
- Ejecucion local: compatible con llama.cpp y llama-cpp-python mediante el formato GGUF.
- Tool calling / function calling: no disponible en la informacion proporcionada.
- Soporte de agentes y razonamiento multi-paso: no disponible en la informacion proporcionada.
- Capacidades multilingues: no disponible; la card no declara idiomas.
- Capacidades especiales (vision, audio, modo thinking): no disponible en la informacion proporcionada.

## Casos de uso

- Procesamiento de documentos largos en local: con una ventana declarada de 262.144 tokens, el modelo puede ingerir contratos, informes o bases de codigo completas en una sola pasada, siempre que el hardware permita mantener el contexto en memoria. Es adecuado para equipos que necesitan privacidad y no pueden enviar datos a APIs externas.
- Asistencia de programacion offline: integrado en un editor mediante llama-cpp-python, el modelo puede completar funciones y explicar fragmentos de codigo sin conexion, aprovechando el nombre "Coder" del artefacto y su formato GGUF para despliegue en estaciones de trabajo.
- Chatbot de atencion al cliente autoalojado: el soporte de `create_chat_completion` y el modo conversacional de llama-cli permiten montar un asistente multi-turno en infraestructura propia, con el contexto largo como ventaja para historiales extensos.
- Analisis de repositorios y revision de codigo: el contexto amplio permite cargar varios archivos de un proyecto y pedir resumenes, deteccion de patrones o explicaciones de arquitectura, ejecutando el modelo en un servidor con suficiente VRAM o RAM.
- Prototipado e investigacion en notebooks: la card incluye un notebook compatible con Google Colab y Kaggle que detecta GPU, RAM y disco, descarga el archivo y abre una interfaz de chat; util para evaluar el modelo antes de invertir en hardware.
- Generacion de contenido tecnico y documentacion: el modelo puede redactar guias, comentarios de codigo y documentacion de API a partir de especificaciones largas, aprovechando la ventana extendida para mantener coherencia entre secciones.
- Experimentacion con cuantizacion Q3_K_M: investigadores interesados en medir la degradacion de calidad de una cuantizacion de 3 bits sobre un MoE de ~80B pueden usar este artefacto como referencia, comparandolo con el checkpoint original si lo obtienen.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible.

## Requisitos de hardware

- VRAM/RAM estimada: la propia card calcula una memoria de planificacion de aproximadamente 49,8 GB (tamano del archivo de 39,8 GB mas un 25% de margen). Estas cifras no han sido medidas en un dispositivo concreto.
- GPU recomendadas: no disponibles de forma especifica en la card. Por el volumen de memoria, se requiere al menos una GPU con 48 GB o mas (A100 80GB, H100, o varias GPU consumer agregadas) para offload completo; con GPUs de 24 GB como la RTX 4090 seria necesario repartir capas entre GPU y CPU.
- Cabe en GPU consumer: no de forma completa en una unica GPU de 24 GB; si es viable con offload parcial (`-ngl`) combinando VRAM y RAM del sistema.
- Opciones de despliegue: llama.cpp (`llama-cli`), llama-cpp-python, y cualquier runtime compatible con GGUF y la arquitectura `qwen3next`. La card advierte que la Inference API alojada de Hugging Face no aplica a este repositorio.
- Latencia y throughput: no disponibles; no se han publicado mediciones.

## Comparativa con modelos similares

No disponible. La informacion proporcionada no incluye comparaciones con otros modelos ni datos de rendimiento que permitan establecer una comparativa rigurosa. Como referencia estructural, el modelo se apoya en la arquitectura Qwen3-Next, pero no se dispone de especificaciones del checkpoint base ni de resultados que permitan contrastarlo con alternativas de la misma categoria.

## Limitaciones y advertencias

- Licencia sin resolver: la card declara `pending-upstream-verification` y senala que antes figuraba `cc-by-2.5`, en revision. No se debe usar en produccion ni redistribuir sin confirmar los terminos del modelo base Qwen3-Next.
- Checkpoint base no identificado: el repositorio no nombra el modelo original del que deriva, lo que impide verificar su procedencia y sus condiciones de uso.
- Sin benchmarks: no hay datos de MMLU, HumanEval, GSM8K ni de ninguna otra evaluacion, por lo que el rendimiento real es desconocido.
- Cuantizacion agresiva: Q3_K_M es una cuantizacion de 3 bits que puede degradar la calidad respecto al modelo original, especialmente en tareas de razonamiento y codigo.
- Riesgo de alucinacion: sin informacion sobre alineacion ni evaluaciones, no puede descartarse un riesgo elevado de alucinacion en contextos largos.
- Idiomas no declarados: se desconoce el soporte multilingue real.
- Parametros activos desconocidos: al ser un MoE, el coste de inferencia depende de los expertos activados, dato que la card no facilita.
- Contexto efectivo limitado por hardware: aunque se declaran 262.144 tokens, mantener ese contexto requiere memoria muy superior a la del archivo en si.
- Repositorio de bajo uso: 181 descargas y 1 like en el momento de la consulta, sin senales de validacion por parte de la comunidad.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/KKartikos/NEXORA-Next-80B
- Notebook en Google Colab: https://colab.research.google.com/url/huggingface.co/KKartikos/NEXORA-Next-80B/resolve/main/notebook.ipynb
- Notebook en Kaggle: https://huggingface.co/KKartikos/NEXORA-Next-80B/kaggle
- Notebook (archivo): https://huggingface.co/KKartikos/NEXORA-Next-80B/blob/main/notebook.ipynb
- Guia de instalacion: https://huggingface.co/KKartikos/NEXORA-Next-80B/blob/main/docs/INSTALLATION.md
- Guia de hardware: https://huggingface.co/KKartikos/NEXORA-Next-80B/blob/main/docs/HARDWARE.md
- Otro modelo del autor (JUPITER): https://huggingface.co/KKartikos/JUPITER-UNCENSORED-7B-TO-110B-PLUS
