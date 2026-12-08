# nativ-community/granite-docling-v2-2b-5bit

## Resumen

Granite Docling V2 2B en cuantizacion de 5 bits para MLX es una conversion del modelo multimodal de IBM `ibm-granite/granite-docling-v2-2b`, publicada por la comunidad nativ-community para su ejecucion en Apple Silicon. El modelo original esta disenado especificamente para conversion de documentos: recibe imagenes de paginas y las transforma en DocLang, un formato intermedio que preserva texto, estructura de layout, tablas y formulas matematicas. No es un modelo conversacional general, sino una herramienta especializada de OCR estructurado y analisis documental.

La relevancia de esta version concreta reside en el empaquetado: reduce los pesos a 2,13 GB mediante cuantizacion afina de 5 bits con group size 64, manteniendo el stack de vision en BF16. Esto permite ejecutar un modelo de 2.201.851.376 parametros en equipos Mac con memoria unificada modesta, sin GPU dedicada. La ventana de contexto declarada es de 131.072 tokens, adecuada para documentos de multiples paginas procesados por lotes.

El modelo base pertenece a la familia IBM Granite y se distribuye bajo licencia Apache 2.0, lo que facilita su uso comercial. Soporta doce idiomas declarados (ingles, chino, japones, coreano, arabe, aleman, espanol, frances, italiano, neerlandes, polaco y portugues). Esta exportacion no incluye los pesos del drafter MTP (multi-token prediction) del modelo original, por lo que la decodificacion especulativa no esta disponible en esta variante.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer multimodal image-text-to-text (vision encoder + decoder de lenguaje, familia Granite) |
| Parametros totales | 2.201.851.376 |
| Parametros activos | no disponible (no es MoE) |
| Longitud de contexto | 131.072 tokens |
| Tipos de cuantizacion | 5 bits afina (affine), group size 64; stack de vision en BF16 |
| Idiomas soportados | en, zh, ja, ko, ar, de, es, fr, it, nl, pl, pt |
| Licencia | Apache 2.0 |
| Formato de pesos | safetensors (MLX), tamano de pesos 2,13 GB |

## Arquitectura y entrenamiento

El modelo base es un transformer multimodal de tipo image-text-to-text de la familia IBM Granite, con un codificador de vision acoplado a un decodificador de lenguaje. Esta especializado en tareas de conversion documental mediante el formato DocLang, que codifica de forma estructurada el texto, el layout de pagina, las tablas y las formulas. La model card del modelo original documenta los prompts de tarea especificos (`<doclang>` para pagina completa, `<doclang> [<table>]` para extraccion de tablas), lo que confirma un diseno orientado a tareas cerradas mas que a dialogo abierto.

Esta exportacion concreta no aporta informacion sobre el numero de tokens de entrenamiento, la composicion del dataset ni si se aplicaron tecnicas de RLHF o DPO; esos datos corresponden al modelo original de IBM y no se detallan en la informacion disponible. La innovacion tecnica de esta variante es el empaquetado MLX con cuantizacion afina de 5 bits y group size 64, que mantiene el stack de vision en BF16 para preservar la calidad de lectura de imagenes. Los checkpoints son de generacion estandar: los pesos del drafter MTP no estan incluidos, de modo que la decodificacion especulativa multi-token del modelo original no esta disponible aqui.

## Capacidades

- Conversion de imagenes de paginas a DocLang, preservando texto, layout, tablas y formulas.
- Reconocimiento optico de caracteres (OCR) estructurado con salida en formato intermedio.
- Analisis de layout de pagina (deteccion de bloques, orden de lectura).
- Reconocimiento de tablas, incluyendo modo de extraccion solo de tablas mediante el prompt `<doclang> [<table>]`.
- Reconocimiento de formulas matematicas.
- Procesamiento multimodal imagen-texto (pipeline image-text-to-text).
- Soporte multilingue en doce idiomas declarados.
- No es un modelo conversacional: la model card indica explicitamente que se usen los prompts de tarea documentados en lugar de preguntas conversacionales.
- No se documenta soporte de tool calling, function calling ni razonamiento agente multi-paso en la informacion disponible.

## Casos de uso

- Digitalizacion de archivos PDF escaneados: renderizando cada pagina a imagen y pasandola al modelo con el prompt `<doclang>`, se obtiene una representacion estructurada que conserva el orden de lectura y los bloques de layout, util para pipelines de ingestion documental.
- Extraccion de tablas de informes financieros: con el prompt `<doclang> [<table>]` el modelo aisla las tablas de una pagina, lo que simplifica la conversion posterior a CSV o bases de datos sin procesar el resto del contenido.
- Conversion de articulos cientificos con formulas: el reconocimiento de formulas permite preservar notacion matematica al transformar papers en documentos estructurados, algo que el OCR plano no consigue.
- Procesamiento local en Mac para equipos con requisitos de privacidad: al ejecutarse con MLX en Apple Silicon con 2,13 GB de pesos, permite convertir documentos sensibles sin enviarlos a servicios en la nube.
- Construccion de corpus multilingues: el soporte de doce idiomas permite procesar documentacion en espanol, aleman, frances, japones, arabe, entre otros, con un unico modelo.
- Preprocesado para sistemas RAG: la salida DocLang estructurada facilita el troceado (chunking) por bloques semanticos antes de indexar en un motor de busqueda vectorial.
- Automatizacion de facturas y albaranes: la extraccion de tablas y texto estructurado permite alimentar sistemas de contabilidad con datos de documentos escaneados.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible. La model card indica que las comprobaciones realizadas son verificaciones funcionales de conversion de pagina completa y solo tablas, no evaluaciones de benchmark.

## Requisitos de hardware

- Pesos cuantizados a 5 bits: 2,13 GB en disco; el stack de vision en BF16 anade overhead de memoria en tiempo de ejecucion.
- VRAM/memoria unificada estimada: no disponible de forma oficial; por el tamano de pesos, un equipo con 8 GB de memoria unificada o superior es un punto de partida razonable, aunque no confirmado por el autor.
- GPUs recomendadas: el formato MLX esta pensado para Apple Silicon (serie M); no es compatible de forma nativa con GPUs NVIDIA.
- Cabe en consumer hardware de Apple: si, en equipos Mac con memoria unificada suficiente para pesos mas activaciones y KV cache del contexto utilizado.
- Opciones de despliegue: MLX-VLM (libreria declarada), con carga via `mlx_vlm.load`; no se documentan vLLM, llama.cpp, Ollama ni TGI para este formato.
- Latencia y throughput: no disponibles en la informacion proporcionada.
- Nota: al usar contexto largo (hasta 131.072 tokens) la KV cache crece y el consumo de memoria aumenta considerablemente respecto a la inferencia con contexto corto.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Formato | Licencia | Notas |
|---|---|---|---|---|---|
| nativ-community/granite-docling-v2-2b-5bit | 2,20 B | 131.072 | MLX safetensors 5-bit | Apache 2.0 | Especializado en DocLang, solo Apple Silicon |
| ibm-granite/granite-docling-v2-2b | 2,20 B | 131.072 (segun export) | safetensors (original) | Apache 2.0 | Modelo base, incluye drafter MTP; ejecutable en mas plataformas |
| Alternativas OCR/VLM de proposito general | no disponible | no disponible | no disponible | no disponible | No se dispone de datos verificados en la informacion proporcionada |

## Limitaciones y advertencias

- Modelo de tarea cerrada: no debe usarse como asistente conversacional; la model card exige emplear los prompts de tarea documentados.
- Requiere renderizar las paginas PDF a imagen antes de la inferencia; no acepta PDF directamente.
- Esta variante no incluye los pesos del drafter MTP, por lo que pierde la decodificacion especulativa del modelo original y su posible ganancia de velocidad.
- La cuantizacion a 5 bits puede introducir degradacion en la precision de OCR, tablas o formulas frente al modelo original en BF16; el autor solo realizo verificaciones funcionales, no comparativas de calidad.
- El formato MLX limita el despliegue a Apple Silicon; no es portable a servidores con GPU NVIDIA sin reconversion.
- Riesgo de alucinacion en contenido poco legible: como todo modelo generativo aplicado a OCR, puede producir texto plausible donde la imagen es ambigua o de baja calidad.
- Sesgos: no se documentan sesgos especificos en la informacion disponible; al heredar el modelo base, puede reflejar sesgos de sus datos de entrenamiento.
- Licencia Apache 2.0 permite uso comercial, pero conviene verificar las condiciones del modelo base y de los pesos derivados.
- El contexto maximo de 131.072 tokens no implica que el modelo mantenga calidad en documentos extremadamente largos; no hay evaluacion publicada al respecto.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/nativ-community/granite-docling-v2-2b-5bit
- Modelo base original: https://huggingface.co/ibm-granite/granite-docling-v2-2b
- Prompts de tarea del modelo original: https://huggingface.co/ibm-granite/granite-docling-v2-2b#task-prompts
- Licencia Apache 2.0: https://huggingface.co/nativ-community/granite-docling-v2-2b-5bit/blob/main/LICENSE
- MLX-VLM (repositorio): https://github.com/Neywa-Labs/mlx-vlm
- Nativ (plataforma del autor): https://runnativ.ai/
