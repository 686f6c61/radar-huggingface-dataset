# nativ-community/granite-docling-v2-2b-bf16

## Resumen

Granite Docling V2 2B es un modelo vision-lenguaje especializado en conversion de documentos, desarrollado originalmente por IBM Research (familia Granite) y distribuido en este repositorio por la comunidad nativ-community como una conversion a MLX para su ejecucion en Apple silicon. El modelo resuelve un problema muy concreto: transformar imagenes de paginas (PDF renderizado, escaneos) en DocLang, un formato estructurado que preserva texto, maquetacion, tablas y formulas matematicas. No es un chatbot generalista, sino una herramienta de conversion documental con prompts de tarea especificos.

La arquitectura es un transformer multimodal de tipo image-text-to-text con un stack de vision que se mantiene en BF16. Cuenta con 2.201.851.376 parametros totales y una ventana de contexto de 131.072 tokens, lo que permite procesar paginas densas y documentos de varias paginas en una sola pasada. El repositorio ocupa 4,4 GB en formato safetensors BF16.

Su relevancia actual radica en la digitalizacion estructurada de documentos: frente a pipelines OCR clasicos que pierden la estructura, este modelo genera representaciones que conservan jerarquia de secciones, tablas y notacion matematica, con licencia Apache 2.0 que permite uso comercial sin restricciones adicionales.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer multimodal image-text-to-text (vision-lenguaje) |
| Parametros totales | 2.201.851.376 (~2,2 B) |
| Parametros activos | no disponible (no es MoE) |
| Longitud de contexto | 131.072 tokens |
| Tipos de cuantizacion | BF16 (esta exportacion); otras cuantizaciones no disponibles en este repo |
| Idiomas soportados | en, zh, ja, ko, ar, de, es, fr, it, nl, pl, pt |
| Licencia | Apache 2.0 |
| Formato de pesos | safetensors (BF16), libreria MLX |

## Arquitectura y entrenamiento

El modelo es un transformer multimodal que combina un codificador de vision con un decodificador de lenguaje, disenado especificamente para la tarea de conversion de documentos a DocLang. El stack de vision permanece en BF16 en esta exportacion, y los checkpoints son de generacion estandar, sin los pesos del drafter MTP (multi-token prediction) que se distribuyen por separado en el modelo original. La ventana de contexto de 131.072 tokens es considerable para un modelo de 2,2 B de parametros y esta orientada a procesar paginas completas con alta densidad de contenido.

La informacion disponible no detalla el numero de tokens de entrenamiento, la composicion exacta del dataset ni si se aplicaron fases de RLHF o DPO. La model card del exportador indica unicamente que cada exportacion se recargo y verifico con conversion de pagina completa y conversion solo de tablas, y que estas son comprobaciones funcionales, no una evaluacion de benchmarks. Para detalles de entrenamiento del modelo base conviene consultar la model card de IBM.

## Capacidades

- Conversion de imagenes de documentos a DocLang, preservando texto, maquetacion, tablas y formulas.
- Reconocimiento de maquetacion (layout analysis) y jerarquia de secciones.
- Reconocimiento de tablas, incluido el modo de extraccion solo de tablas mediante el prompt `<doclang> [<table>]`.
- Reconocimiento de formulas matematicas y notacion cientifica.
- OCR multilingue en 12 idiomas: ingles, chino, japones, coreano, arabe, aleman, espanol, frances, italiano, neerlandes, polaco y portugues.
- Procesamiento de pagina completa mediante el prompt `<doclang>`.
- Generacion determinista recomendada (temperature 0.0) para tareas de conversion.
- No esta disenado para conversacion general: la model card indica usar sus prompts de tarea documentados en lugar de preguntas conversacionales.
- Soporte de tool calling y function calling: no disponible.
- Capacidades de agente y razonamiento multi-paso: no disponible.
- Vision, audio: vision si; audio no disponible.

## Casos de uso

- Digitalizacion de archivos PDF escaneados: renderizando cada pagina a imagen y aplicando el prompt `<doclang>`, el modelo produce DocLang estructurado que conserva la jerarquia del documento, adecuado para migrar fondos documentales a formatos consultables.
- Extraccion de tablas financieras: con el prompt `<doclang> [<table>]` se ailsan las tablas de un informe para alimentar pipelines de analisis de datos sin ruido de texto circundante.
- Conversion de articulos cientificos: el reconocimiento de formulas permite preservar notacion matematica al transformar papers en Markdown o DocLang, algo que el OCR clasico degrada.
- Procesamiento de documentacion multilingue: con soporte para 12 idiomas, sirve para digitalizar contratos, manuales o facturas en espanol, aleman, frances, japones, arabe, entre otros, dentro de una misma organizacion.
- Archivado y busqueda empresarial: la salida estructurada facilita indexar documentos por secciones y tablas, mejorando la recuperacion en sistemas de gestion documental.
- Ejecucion local en Apple silicon: al ser una exportacion MLX, permite convertir documentos en un Mac sin enviar datos sensibles a la nube, relevante para sectores con requisitos de privacidad (legal, salud, administracion).
- Preprocesado para RAG: la conversion de PDFs a DocLang estructurado mejora la calidad de los fragmentos que se indexan en sistemas de recuperacion aumentada.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible. La model card del exportador indica explicitamente que las verificaciones realizadas son comprobaciones funcionales (pagina completa y solo tablas), no una evaluacion de benchmarks. Para metricas del modelo base debe consultarse la documentacion de IBM.

## Requisitos de hardware

- VRAM/peso en memoria: 4,40 GB en BF16 para los pesos; el consumo real en inferencia es superior por el codificador de vision y las activaciones.
- Plataforma objetivo de esta exportacion: Apple silicon mediante MLX (libreria mlx-vlm).
- GPU recomendadas: en el ecosistema MLX, chips Apple M-series con memoria unificada suficiente (16 GB o mas recomendable). Para el modelo base original en otros formatos, GPU NVIDIA con al menos 8-12 GB de VRAM.
- Cabe en GPU de consumo: si, en BF16 cabe en GPUs con 8 GB o mas de VRAM (por ejemplo RTX 3060/4060/4090) usando el modelo base en PyTorch, y en Macs con memoria unificada de 16 GB o mas via MLX.
- Opciones de despliegue: MLX-VLM (esta exportacion); para el modelo base, los frameworks habituales de Hugging Face Transformers, vLLM o TGI segun soporte del modelo original. llama.cpp/Ollama: no disponible en la informacion.
- Latencia y throughput: no disponibles.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Tarea | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| Granite Docling V2 2B (este, MLX) | 2,2 B | 131.072 | Conversion documental a DocLang | Apache 2.0 | Hugging Face (nativ-community) |
| IBM Granite Docling V2 2B (base) | 2,2 B | 131.072 | Conversion documental a DocLang | Apache 2.0 | Hugging Face (ibm-granite) |
| Alternativas OCR/VLM documentales | no disponible | no disponible | Conversion documental | no disponible | no disponible |

No se dispone de datos de benchmarks ni de comparativas cuantitativas con otros modelos documentales en la informacion proporcionada; la unica comparacion posible es con el modelo base del que deriva esta exportacion, que comparte arquitectura y parametros pero difiere en formato (MLX frente a los pesos originales) y en la ausencia de los pesos del drafter MTP.

## Limitaciones y advertencias

- Modelo especializado: no es un chatbot; usarlo con preguntas conversacionales produce resultados pobres. Deben emplearse los prompts de tarea documentados (`<doclang>`, `<doclang> [<table>]`).
- Requiere renderizar las paginas PDF a imagen antes de la inferencia; no acepta PDF directamente.
- Esta exportacion no incluye los pesos del drafter MTP, por lo que no se beneficia de la decodificacion especulativa multi-token del modelo original.
- Riesgo de alucinacion en contenido denso, tablas complejas o formulas ambiguas; conviene validar la salida en produccion.
- Sesgos: no se documentan sesgos especificos en la informacion disponible; al ser un modelo OCR/conversion, el riesgo principal es la perdida o distorsion de contenido, no la generacion de opiniones.
- Cobertura idiomatica declarada de 12 idiomas, pero el rendimiento por idioma no esta cuantificado en la informacion disponible.
- Licencia Apache 2.0: permite uso comercial, pero debe conservarse el aviso de licencia y atribucion correspondiente.
- Verificacion limitada: las comprobaciones del exportador son funcionales, no una evaluacion exhaustiva de calidad.
- Fecha de creacion del repositorio indicada como 2026-12-03, lo que conviene contrastar con la documentacion oficial de IBM.

## Enlaces

- Repositorio Hugging Face (esta exportacion): https://huggingface.co/nativ-community/granite-docling-v2-2b-bf16
- Modelo base IBM Granite Docling V2 2B: https://huggingface.co/ibm-granite/granite-docling-v2-2b
- Prompts de tarea y formatos de salida del modelo base: https://huggingface.co/ibm-granite/granite-docling-v2-2b#task-prompts
- Licencia Apache 2.0: https://huggingface.co/nativ-community/granite-docling-v2-2b-bf16/blob/main/LICENSE
- MLX-VLM (repositorio): https://github.com/Neywa-Labs/mlx-vlm
- Nativ (plataforma del exportador): https://runnativ.ai/
