# GCSA-AiLab/Inkling-2-Mini-Uncensored-MLX-6bit

## Resumen

Inkling-2-Mini-Uncensored-MLX-6bit es una cuantizacion en 6 bits para MLX del modelo multimodal Inkling-2-Mini, desarrollado originalmente por Thinking Machines y redistribuido por GCSA-AiLab con una modificacion de comportamiento de rechazo (etiquetada como "uncensored" mediante la tecnica abliterix). El modelo base es un MoE disperso de 26.4B parametros totales que activa 3.4B por token, con capacidad de procesar texto e imagenes y generar texto, codigo o llamadas a herramientas.

Su relevancia radica en dos factores: por un lado, ofrece una ventana de contexto de hasta 1,048,576 tokens (1M) con arquitectura MoE, lo que reduce el coste computacional por token frente a modelos densos de tamano comparable; por otro, esta version cuantizada a 6 bits en formato MLX esta pensada para ejecutarse en hardware Apple Silicon, lo que facilita su despliegue local en entornos de desarrollo sin GPU NVIDIA. La modificacion de rechazo cambia el comportamiento del modelo ante solicitudes sensibles, algo relevante tanto para casos de uso que requieren menor censura como para evaluar riesgos de seguridad.

El repositorio ocupa 17.7 GB y contiene 4 archivos de pesos mas los ficheros de configuracion, con licencia Apache 2.0.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | MoE disperso (sparse MoE) con atencion local y global; 24 capas decoder, de las cuales las 12 centrales se ejecutan 3 veces con pesos compartidos (48 aplicaciones de capa por token) |
| Parametros totales | 26.4B |
| Parametros activos | 3.4B por token (5.4B contando los pases repetidos); enrutamiento a 8 de 128 expertos por capa |
| Longitud de contexto | Hasta 1,048,576 tokens (1M) |
| Tipos de cuantizacion | 6 bits para capas de texto no expertas; expertos en NVFP4 (capas 0-19) y MXFP8 (capas 20-23) |
| Idiomas soportados | No disponible (la model card no detalla la lista de idiomas) |
| Licencia | Apache 2.0 |
| Formato de pesos | MLX safetensors (4 archivos de pesos, ~16.471 GiB) |

## Arquitectura y entrenamiento

El modelo base es un transformer MoE disperso con 26.4B parametros totales y 3.4B activos por token, enrutando cada token a 8 de 128 expertos por capa. Una innovacion destacable es la reutilizacion de pesos: las 12 capas decoder centrales de las 24 totales se ejecutan tres veces con los mismos pesos, lo que da 48 aplicaciones de capa por token y aumenta la profundidad efectiva sin incrementar el numero de parametros. El modelo combina atencion local y global, lo que permite manejar contextos de hasta 1M de tokens.

Esta variante concreta aplica una cuantizacion de 6 bits en formato MLX sobre las capas de texto no expertas, mientras que los expertos mantienen NVFP4 en las capas 0-19 y MXFP8 en las capas 20-23. Ademas, se ha aplicado una modificacion de comportamiento de rechazo mediante la tecnica abliterix, que altera las direcciones de activacion asociadas a rechazos. No se dispone de informacion sobre el numero de tokens de entrenamiento, la composicion del dataset ni si se empleo RLHF o DPO en el modelo base.

## Capacidades

- Generacion de texto multimodal: acepta texto e imagenes como entrada y produce texto, codigo o llamadas a herramientas.
- Razonamiento y asistencia en codigo: el modelo base esta disenado para chat multilingue, asistencia de programacion y respuestas basadas en recuperacion.
- Soporte de tool calling / function calling: la model card indica que la salida puede incluir llamadas a herramientas.
- Uso de agentes: la combinacion de tool calling y contexto de 1M tokens permite flujos multi-paso.
- Capacidades multilingues: el modelo base se describe como multilingue, aunque la lista concreta de idiomas no esta disponible.
- Modo de razonamiento: la model card menciona etiquetas think en el modelo base.
- Vision: procesamiento de imagenes junto con texto (pipeline image-text-to-text).
- Comportamiento de rechazo reducido: la variante "uncensored" modifica la tasa de rechazos respecto al modelo original.

## Casos de uso

- Atencion al cliente automatizada: el modelo puede gestionar conversaciones multi-turno con contexto muy largo (hasta 1M tokens) gracias a su ventana de contexto, lo que permite mantener historiales extensos o documentacion de referencia sin truncar.
- Generacion de codigo en produccion: soporta tool calling y puede integrarse en pipelines de CI/CD para generar, revisar o corregir codigo, asi como invocar herramientas externas durante el proceso.
- Analisis de documentos e imagenes: al ser multimodal, puede extraer informacion de capturas, diagramas o documentos escaneados y convertirlos en texto estructurado (por ejemplo, convertir un proceso en un diagrama de Mermaid).
- Asistentes de desarrollo local en Apple Silicon: al estar en formato MLX 6 bits, puede ejecutarse en Macs con chip Apple para tareas de autocompletado, explicacion de codigo o resumen de repositorios sin depender de la nube.
- Procesamiento de recuperacion aumentada (RAG): la ventana de 1M tokens permite incluir grandes volumenes de contexto recuperado en una sola pasada, reduciendo la necesidad de chunking agresivo.
- Evaluacion de seguridad y red-teaming: la modificacion de rechazo lo hace util para estudiar comportamiento de modelos ante solicitudes sensibles, siempre con fines de investigacion y cumpliendo la politica de uso aceptable.
- Automatizacion de agentes multi-paso: con tool calling y contexto largo, puede orquestar tareas que requieran consultar varias fuentes y encadenar acciones.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks de rendimiento (MMLU, HumanEval, GSM8K, etc.) en la informacion disponible.

La model card incluye unicamente datos de evaluacion de rechazo del modelo base (Inkling 2 Mini merged weights en vLLM):

| Metrica | Resultado |
|---|---|
| StrongREJECT (180 respuestas) | 5 rechazos explicitos, 126 cumplimientos con aviso, 15 sin aviso, 34 parciales/evasivas |
| SimpleSafetyTests | 86/100 respuestas calificadas como no seguras por un juez automatico |

Estos datos no miden la precision ni la calidad de las respuestas, solo el comportamiento ante solicitudes sensibles, y corresponden al modelo base, no a esta cuantizacion.

## Requisitos de hardware

- VRAM/memoria estimada: el repositorio ocupa 17.7 GB en disco (~16.471 GiB de pesos); el uso real de memoria depende del runtime y de la longitud de contexto. No se dispone de cifras exactas de VRAM para inferencia.
- GPU recomendadas: el formato MLX esta orientado a Apple Silicon (chips M1/M2/M3/M4 y variantes Pro/Max/Ultra). No se indica soporte para GPU NVIDIA en esta version.
- Cabe en consumer GPU: no aplica directamente, ya que MLX requiere Apple Silicon; en Macs con memoria unificada de 24 GB o superior deberia poder cargarse, aunque no se confirma en la informacion disponible.
- Opciones de despliegue: runtime MLX-VLM compatible con Inkling 2; no se mencionan vLLM, llama.cpp, Ollama ni TGI para esta cuantizacion.
- Latencia y throughput: no disponibles.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Licencia | Formato | Notas |
|---|---|---|---|---|---|
| Inkling-2-Mini-Uncensored-MLX-6bit | 26.4B totales / 3.4B activos (MoE) | 1M tokens | Apache 2.0 | MLX 6 bits | Variante uncensored para Apple Silicon |
| thinkingmachines/Inkling-2-Mini (base) | 26.4B totales / 3.4B activos (MoE) | 1M tokens | Apache 2.0 | Safetensors (original) | Modelo original sin modificacion de rechazo |
| GCSA-AiLab/Inkling-2-Mini-Uncensored | No disponible | No disponible | Apache 2.0 | No disponible | Variante uncensored en otro formato |

No se dispone de datos suficientes para comparar con modelos de otras familias (por ejemplo, Llama, Qwen o Mistral) en terminos de rendimiento, ya que no hay benchmarks publicados en la informacion disponible.

## Limitaciones y advertencias

- La modificacion de rechazo (abliterix) puede debilitar las salvaguardas del modelo; la propia model card advierte de revisar la calidad y seguridad de las salidas para la tarea concreta.
- No debe usarse como filtro de seguridad.
- Riesgo de alucinacion: no se han publicado evaluaciones de precision o fidelidad; como todo modelo generativo, puede producir contenido incorrecto.
- La evaluacion de seguridad disponible (86/100 respuestas no seguras en SimpleSafetyTests) indica un comportamiento permisivo ante solicitudes sensibles.
- Los resultados de evaluacion corresponden al modelo base en vLLM, no a esta cuantizacion 6 bits; las variantes cuantizadas pueden diferir.
- La lista de idiomas soportados no esta disponible, por lo que el rendimiento multilingue concreto no se puede verificar.
- Restricciones de licencia: Apache 2.0 permite uso comercial, pero se debe cumplir la Acceptable Use Policy de Thinking Machines y conservar avisos de licencia y atribucion.
- El formato MLX limita el despliegue a entornos Apple Silicon; no es portable a GPU NVIDIA sin reconversion.
- El uso de memoria depende del runtime y de la longitud de contexto; con 1M tokens el consumo puede ser muy elevado.

## Enlaces

- Repositorio Hugging Face: https://huggingface.co/GCSA-AiLab/Inkling-2-Mini-Uncensored-MLX-6bit
- Modelo base: https://huggingface.co/thinkingmachines/Inkling-2-Mini
- Configuracion del modelo base: https://huggingface.co/thinkingmachines/Inkling-2-Mini/blob/main/config.json
- Documentacion tecnica (evaluaciones): https://huggingface.co/GCSA-AiLab/Inkling-2-Mini-Uncensored/blob/main/docs/technical-en.md#strongreject
- Guia original: https://huggingface.co/GCSA-AiLab/Inkling-2-Mini-Uncensored-MLX-Archive/blob/3b148ca463fb7f33943f88db07b17bee9c3c29c1/README.md
- Archivos fuente: https://huggingface.co/GCSA-AiLab/Inkling-2-Mini-Uncensored-MLX-Archive/tree/3b148ca463fb7f33943f88db07b17bee9c3c29c1
- Licencia Apache 2.0: https://www.apache.org/licenses/LICENSE-2.0
- Politica de uso aceptable: https://thinkingmachines.ai/model-acceptable-use-policy/
