# dolphinnlp/qwen3.5-ocr-ft

## Resumen

dolphinnlp/qwen3.5-ocr-ft es un adaptador LoRA para parsing de documentos (OCR estructurado) publicado por el usuario dolphinnlp. Se construye sobre el modelo base xiaomi-research/Xiaomi-OCR-0, que emplea la arquitectura Qwen3.5 Vision, y se ha entrenado con la librería Unsloth sobre el dataset propio dolphinnlp/vdo-2. El adaptador está pensado para convertir imagenes de documentos en Markdown estructurado, preservando tablas, formulas y diagramas.

El modelo resuelve el problema de la extraccion fiel de contenido en documentos complejos: tablas con celdas combinadas, formulas matematicas en LaTeX, diagramas de flujo reconstruidos como codigo Mermaid y marcado de posicion de figuras. Frente a un OCR de texto plano, devuelve una representacion semantica lista para alimentar pipelines de RAG, sistemas de gestion documental o conversores de PDF a Markdown.

La relevancia actual radica en su enfoque en vietnamita e ingles sobre documentos con maquetacion densa, un nicho poco cubierto por los OCR generalistas. El adaptador pesa 873.438.784 parametros en safetensors (solo los pesos LoRA), aunque requiere cargar el modelo base completo para inferencia. La licencia es Apache 2.0.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer vision-language (Qwen3.5 Vision) con adaptador LoRA |
| Parametros totales | 873.438.784 (pesos del adaptador en safetensors) |
| Parametros activos | no disponible (no es MoE) |
| Longitud de contexto | no disponible |
| Tipos de cuantizacion | 16-bit y 4-bit (via Unsloth, load_in_4bit) |
| Idiomas soportados | vietnamita (vi), ingles (en) |
| Licencia | Apache 2.0 |
| Formato de pesos | safetensors (adaptador PEFT/LoRA) |

## Arquitectura y entrenamiento

El adaptador se monta sobre xiaomi-research/Xiaomi-OCR-0, un modelo vision-language con arquitectura Qwen3.5 Vision que procesa imagenes y texto de forma conjunta para tareas de image-text-to-text. La fine-tune se realizo con Unsloth mediante LoRA, lo que permite entrenar con requisitos de memoria reducidos y mantener los pesos base congelados. El adaptador resultante se distribuye como repositorio PEFT.

El entrenamiento utiliza el dataset dolphinnlp/vdo-2, orientado a documentos vietnamitas. Durante la inferencia se normaliza la resolucion de imagen a 1280x1280 (longest_edge = 1280 * 1280) para replicar las condiciones de entrenamiento, un detalle critico para la legibilidad de texto pequeno, cifras de tablas y diacriticos del vietnamita. No se especifican en la informacion disponible el numero de tokens de entrenamiento, la composicion exacta del dataset ni si se aplicaron tecnicas de RLHF o DPO.

## Capacidades

- Conversion de imagenes de documentos a Markdown siguiendo el orden de lectura.
- Reconstruccion de tablas complejas en HTML (`<table>`, `<tr>`, `<td>`) preservando `rowspan` y `colspan`.
- Extraccion de formulas matematicas en LaTeX, tanto en linea (`$...$`) como en bloque (`$$...$$`).
- Generacion de codigo Mermaid para diagramas (`flowchart`, `org`, `mindmap`, `sequence`) dentro de bloques de codigo.
- Marcado de posicion de figuras e imagenes con la etiqueta `<image>`, manteniendo los pies de foto como texto.
- Procesamiento de documentos en vietnamita e ingles.
- Soporte de inferencia en 16-bit (recomendado) y 4-bit para entornos con VRAM limitada.
- Interfaz conversacional mediante plantilla de chat (image-text-to-text).

## Casos de uso

- Digitalizacion de facturas y albaranes en vietnamita: el modelo extrae tablas de lineas de detalle en HTML con celdas combinadas, listo para volcar a un ERP o sistema contable sin post-procesado manual de la estructura.
- Conversion de articulos cientificos a Markdown: las formulas en LaTeX y las figuras marcadas con `<image>` permiten reconstruir el documento con fidelidad para repositorios de publicaciones o wikis tecnicas.
- Pipelines de RAG sobre documentacion corporativa: el Markdown estructurado con tablas HTML y formulas preserva la semantica necesaria para que el chunking y la recuperacion funcionen sobre manuales tecnicos y financieros.
- Migracion de PDF escaneados a bases de conocimiento: el modelo procesa paginas completas y devuelve texto estructurado apto para indexacion en motores de busqueda o asistentes internos.
- Extraccion de diagramas de arquitectura o flujos de proceso: la salida Mermaid permite regenerar y editar diagramas presentes en documentacion antigua sin redibujarlos a mano.
- Procesamiento de documentacion bilingue vietnamita-ingles: adecuado para empresas con operaciones en Vietnam que necesitan normalizar contratos, manuales o informes en ambos idiomas.
- Automatizacion de la revision de formularios y tablas regulatorias: la preservacion de `rowspan`/`colspan` mantiene la integridad de estructuras tabulares complejas para auditoria.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible.

## Requisitos de hardware

- VRAM estimada: no disponible de forma oficial; al requerir el modelo base completo (Xiaomi-OCR-0) mas el adaptador, se recomienda una GPU con al menos 16-24 GB para inferencia en 16-bit, y menos para 4-bit (cifra exacta no disponible).
- GPU recomendadas: no disponible en la informacion. Por el tamano del modelo base, una A100 o H100 ofrece margen holgado; una RTX 4090 (24 GB) es la opcion consumer mas segura para 16-bit.
- Cabe en GPU consumer: si, en modelos con 24 GB o mas en 4-bit; en 16-bit depende del tamano exacto del modelo base (no disponible).
- Opciones de despliegue: transformers + peft + Unsloth (flujo documentado por el autor). No se mencionan vLLM, llama.cpp, Ollama ni TGI en la informacion disponible.
- Latencia y throughput: no disponibles. La generacion usa `do_sample=False` y `max_new_tokens=4096` por pagina en el ejemplo del autor.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Enfoque | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| dolphinnlp/qwen3.5-ocr-ft | 873 M (adaptador LoRA) | no disponible | OCR estructurado vi/en | Apache 2.0 | Hugging Face |
| xiaomi-research/Xiaomi-OCR-0 | no disponible | no disponible | OCR base Qwen3.5 Vision | no disponible | Hugging Face |
| Alternativas OCR generalistas | no disponible | no disponible | OCR multilingue | no disponible | no disponible |

No se dispone de datos de benchmarks ni de comparativas verificadas con otros modelos OCR en la informacion proporcionada.

## Limitaciones y advertencias

- El adaptador no es autonomo: requiere cargar el modelo base xiaomi-research/Xiaomi-OCR-0, lo que incrementa el consumo de memoria y el tamano efectivo de despliegue.
- La configuracion del image_processor debe fijarse a longest_edge = 1280 * 1280; si no se replica, empeora la lectura de texto pequeno, cifras y diacriticos vietnamitas.
- Documentos escaneados con desenfoque, inclinacion severa o baja resolucion requieren preprocesado (deskew, ajuste de brillo) antes de la inferencia.
- El soporte de idiomas se limita a vietnamita e ingles; el rendimiento en castellano no esta documentado.
- Riesgo de alucinacion en tablas densas o formulas ambiguas: la salida HTML/LaTeX puede contener celdas o simbolos incorrectos que conviene validar en produccion.
- No se han publicado evaluaciones cuantitativas (benchmarks) ni datos sobre sesgos; la validacion corre a cargo del usuario.
- La licencia Apache 2.0 permite uso comercial, pero conviene verificar la licencia del modelo base Xiaomi-OCR-0, no disponible en la informacion.
- El repositorio ocupa 208,6 GB, lo que puede dificultar la descarga y el almacenamiento en entornos con recursos limitados.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/dolphinnlp/qwen3.5-ocr-ft
- Modelo base: https://huggingface.co/xiaomi-research/Xiaomi-OCR-0
- Dataset de entrenamiento: https://huggingface.co/datasets/dolphinnlp/vdo-2
- Framework Unsloth: https://github.com/unslothai/unsloth
