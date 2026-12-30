# ggufvault/Infinity-Parser3-Preview-GGUF

## Resumen

Infinity-Parser3-Preview-GGUF es la edicion cuantizada en formato GGUF del modelo multimodal infly/Infinity-Parser3-Preview, publicada por el usuario ggufvault el 27 de diciembre de 2026. El modelo base es un vision-language model especializado en parsing de documentos, OCR y generacion de Markdown a partir de imagenes, construido sobre la arquitectura Qwen3_5ForConditionalGeneration (linaje Qwen/Qwen3.5-2B) con aproximadamente 2,21 mil millones de parametros.

El problema que resuelve es la extraccion estructurada de informacion desde documentos: dada una imagen de una pagina, formulario, tabla o grafico, el modelo genera texto o Markdown manteniendo el layout y las relaciones espaciales. Su relevancia actual radica en que permite desplegar un parser de documentos localmente sobre hardware de consumo mediante llama.cpp, Ollama o LM Studio, sin depender de APIs propietarias.

La publicacion incluye archivos mmproj para el codificador visual y cuantizaciones estaticas K-quants (Q8_0, Q6_K, Q5_K_M y Q4_K_M), verificadas con un corpus de calibracion especifico de vision, OCR y GUI. El repositorio ocupa 7,0 GB en total y acumula 859 descargas en el momento de redactar esta ficha.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Qwen3_5ForConditionalGeneration (transformer multimodal imagen-texto) |
| Parametros totales | 2,21 B (metadatos del Hub: 1.881.825.088) |
| Parametros activos | no disponible (no es MoE) |
| Longitud de contexto | no disponible |
| Tipos de cuantizacion | Q8_0, Q6_K, Q5_K_M, Q4_K_M (K-quants estaticas; IQ4_NL, IQ4_XS, IQ3_M en el repo i1-GGUF) |
| Idiomas soportados | en, zh |
| Licencia | apache-2.0 |
| Formato de pesos | GGUF (con mmproj para vision) |

## Arquitectura y entrenamiento

El modelo sigue la arquitectura Qwen3_5ForConditionalGeneration, un transformer multimodal de tipo vision-language que combina un codificador visual con un modelo de lenguaje de 2,21 B de parametros. Las imagenes se insertan en la secuencia mediante los tokens especiales de vision (`<|vision_start|>`, `<|image_pad|>`, `<|vision_end|>`), segun la plantilla Jinja2 embebida en el GGUF, que tambien admite entradas de video (`<|video_pad|>`). La plantilla de chat es ChatML con soporte de modo thinking (etiquetas think), de 7.755 caracteres, y tokens EOS `<|im_end|>` y `<|im_start|>`.

No se dispone de datos sobre el numero de tokens de entrenamiento, la composicion del dataset original ni el uso de tecnicas de alineacion como RLHF o DPO en la informacion proporcionada. La cuantizacion se realizo con llama.cpp generando cuantizaciones estaticas K-quants calibradas con el corpus "vlm_multimodal", formado por sondas de OCR, GUI y graficos combinadas con Bartowski v5 y teknium/OpenHermes-2.5, orientado a prompts de layout OCR, analisis de graficos y grounding de coordenadas.

## Capacidades

- Generacion de texto a partir de imagenes y documentos (pipeline image-text-to-text).
- OCR y parsing de documentos con salida en Markdown, preservando estructura de layout.
- Analisis de graficos y grounding de coordenadas espaciales en imagenes.
- Vision multimodal: procesa imagenes (y potencialmente video, segun la plantilla de chat).
- Soporte de tool calling / function calling mediante el formato `<tool_call>` y bloques `<tools>` en el prompt de sistema.
- Conversaciones multi-turno con plantilla ChatML y modo thinking (etiquetas think).
- Multilingue limitado a ingles y chino.
- Compatible con endpoints y runtime llama.cpp / Ollama / LM Studio / Jan / Open WebUI.

## Casos de uso

- Digitalizacion de facturas y albaranes: el modelo recibe la imagen del documento y devuelve Markdown estructurado con tablas y campos, idoneo para pipelines contables que requieren ejecucion local sin enviar datos financieros a terceros.
- Extraccion de datos de formularios escaneados: aprovechando el grounding de coordenadas, se pueden mapear respuestas a campos concretos y validar consistencia antes de volcarlas a una base de datos.
- Conversion de PDFs tecnicos a Markdown para RAG: el parser genera texto estructurado que se trocea e indexa en un almacen vectorial, manteniendo tablas y encabezados.
- Analisis de graficos y capturas de dashboards: el modelo describe valores y tendencias de graficos, util para generar informes automaticos en entornos de business intelligence.
- Automatizacion de extraccion de datos en agentes: con tool calling puede invocar funciones que persistan los campos extraidos, integrándose en flujos multi-paso.
- Accesibilidad y lectura asistida: transcripcion de documentos a texto plano o Markdown con estructura, procesable por lectores de pantalla o motores de busqueda internos.
- Pipeline documental en desktop con Ollama o LM Studio: al caber en cuantizacion Q4_K_M, permite OCR local en el portatil de un usuario sin conexion a internet.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible.

## Requisitos de hardware

- VRAM estimada para inferencia: aproximadamente 2,5-3,5 GB en Q4_K_M; 4-5 GB en Q8_0, sumando el codificador visual (mmproj) y overhead de contexto.
- GPU recomendadas: RTX 3060 12 GB o RTX 4070 para todas las cuantizaciones; RTX 4090 o A100/H100 para mayor volumen de peticiones y contextos largos.
- Cabe en GPU de consumo: si, desde GPUs con 4-6 GB de VRAM en Q4_K_M (por ejemplo RTX 3050 6 GB, GTX 1660 6 GB, o incluso iGPU con memoria unificada).
- Opciones de despliegue: llama.cpp, Ollama, LM Studio, Jan, Open WebUI; la model card indica compatibilidad con endpoints y `--jinja`.
- Latencia y throughput estimados: no disponibles en la informacion proporcionada.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Enfoque | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| Infinity-Parser3-Preview-GGUF | 2,21 B | no disponible | Parsing de documentos / OCR multimodal | apache-2.0 | GGUF, llama.cpp, Ollama |
| infly/Infinity-Parser3-Preview (base) | ~2,21 B | no disponible | Parsing de documentos / OCR multimodal | apache-2.0 | Pesos originales para transformers |
| Qwen/Qwen3.5-2B | 2 B | no disponible | Modelo de lenguaje general (linaje) | no disponible | Upstream del linaje |
| ggufvault/Infinity-Parser3-Preview-i1-GGUF | 2,21 B | no disponible | Variante iMatrix iQuants | apache-2.0 | GGUF con cuantizaciones IQ |

La comparativa se limita a las variantes del mismo modelo y su linaje, dado que no se aportan datos de benchmarks de otros modelos comparables de OCR en la informacion disponible.

## Limitaciones y advertencias

- Sesgos conocidos no disponible; el modelo solo cubre ingles y chino, sin garantia de rendimiento en castellano.
- Riesgo de alucinacion en OCR: sin benchmarks publicados, no hay evidencia cuantitativa de la fidelidad de transcripcion en documentos degradados.
- La longitud de contexto no esta documentada, lo que dificulta planificar el procesamiento de documentos extensos o multipagina.
- Las cuantizaciones Q4_K_M y menores pueden degradar la precision en grounding de coordenadas y tablas complejas; conviene validar con un conjunto propio antes de produccion.
- La licencia apache-2.0 permite uso comercial, pero las licencias y condiciones del modelo base infly/Infinity-Parser3-Preview y del linaje Qwen3.5 deben verificarse por separado.
- El repositorio no incluye evaluaciones de robustez, seguridad ni sesgos; no hay datos de fecha de corte del conocimiento ni de capacidad de rechazo.
