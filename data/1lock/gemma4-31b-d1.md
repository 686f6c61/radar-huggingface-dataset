# 1lock/gemma4-31b-d1

## Resumen

`1lock/gemma4-31b-d1` es un modelo multimodal de tipo image-text-to-text publicado en Hugging Face por el usuario 1lock. Se trata de un fine-tune derivado de `MachinePulseAI/karpo-decision-31B`, según declara la propia model card, y se distribuye bajo licencia Apache 2.0. El nombre comercial sugiere una supuesta base "Gemma 4" de 31B, pero la model card no confirma esa filiación: el único origen documentado es el modelo base de MachinePulseAI.

El modelo tiene 31.273.088.876 parámetros en formato safetensors (unos 31,3 mil millones) y un repositorio de 62,6 GB, lo que es coherente con pesos en precisión de 16 bits. Está etiquetado para la librería transformers, con pipeline image-text-to-text y capacidad conversacional, lo que indica que procesa imágenes y texto de entrada y genera texto.

La relevancia práctica es limitada por ahora: el modelo acumula 0 descargas y 0 likes, se publicó el 4 de diciembre de 2026 y su model card es prácticamente vacía, sin datos de entrenamiento, idiomas, benchmarks ni instrucciones de uso. Para producción habría que validar su comportamiento empíricamente antes de adoptarlo.

## Especificaciones técnicas

| Parámetro | Valor |
|---|---|
| Arquitectura | no disponible (etiquetado como gemma4; sin detalles en la model card) |
| Parámetros totales | 31.273.088.876 (~31,3B) |
| Parámetros activos | no disponible (sin indicios de que sea MoE) |
| Longitud de contexto | no disponible |
| Tipos de cuantización | no disponible (pesos publicados en safetensors, presumiblemente bf16/fp16) |
| Idiomas soportados | no disponible |
| Licencia | Apache 2.0 |
| Formato de pesos | safetensors |
| Pipeline | image-text-to-text |
| Modelo base | MachinePulseAI/karpo-decision-31B |
| Tamaño del repositorio | 62,6 GB |

## Arquitectura y entrenamiento

No hay información publicada sobre la arquitectura interna. La etiqueta `gemma4` y el pipeline `image-text-to-text` apuntan a un transformer multimodal con codificador de visión y decodificador de lenguaje, pero la model card no especifica número de capas, dimensiones ocultas, mecanismo de atención ni tipo de tokenizador. Tampoco se documenta si emplea atención lineal, decodificación especulativa u otras optimizaciones.

Respecto al entrenamiento, la única información disponible es que se trata de un derivado modificado de `MachinePulseAI/karpo-decision-31B`, distribuido bajo la licencia del modelo original. Se desconoce el volumen de tokens de preentrenamiento, la composición del dataset, si hubo etapas de ajuste supervisado, RLHF o DPO, y qué modificaciones concretas introdujo el autor del fine-tune. No se han publicado detalles sobre la estrategia de alineación ni sobre el corpus multimodal utilizado.

## Capacidades

- Generación de texto conversacional multi-turno, según la etiqueta `conversational`.
- Procesamiento de entradas image-text-to-text: acepta imágenes junto con texto y genera respuestas textuales.
- Capacidad multimodal de visión declarada por el pipeline, aunque sin detalles sobre resolución, número de imágenes por prompt o tareas soportadas (VQA, OCR, descripción, etc.).
- Soporte de tool calling / function calling: no disponible.
- Soporte de agentes y razonamiento multi-paso: no disponible.
- Capacidades multilingües: no disponible (no se declaran idiomas).
- Modo thinking u otras capacidades especiales: no disponible.

## Casos de uso

- Descripción y etiquetado de imágenes en catálogos de producto: el modelo puede recibir una imagen y generar una descripción textual estructurada, útil para enriquecer fichas de e-commerce; requiere validación previa porque no hay benchmarks publicados.
- Extracción de información de documentos escaneados: al ser image-text-to-text, podría emplearse para transcribir o resumir capturas y facturas, siempre con una capa de verificación posterior por el riesgo de alucinación.
- Asistentes conversacionales con soporte visual: integrado vía transformers en un backend propio, puede gestionar diálogos multi-turno donde el usuario adjunte imágenes, por ejemplo en soporte técnico.
- Moderación de contenido visual asistida: generar descripciones normalizadas de imágenes subidas por usuarios para alimentar clasificadores posteriores, usando el modelo como etapa de preprocesado semántico.
- Prototipado de investigación multimodal: al ser un fine-tune de 31B con licencia Apache 2.0, sirve como base para experimentos académicos de ajuste fino sobre visión-lenguaje sin restricciones de licencia comercial.
- Generación de alt-text accesible: producir texto alternativo para imágenes en sitios web, con revisión humana obligatoria dado que no se documenta su precisión.
- Evaluación comparativa de fine-tunes: útil como punto de comparación frente al modelo base `karpo-decision-31B` para estudiar el efecto del ajuste, aunque el autor no documenta qué cambió.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la información disponible.

## Requisitos de hardware

- VRAM estimada para inferencia en bf16/fp16: aproximadamente 62-64 GB solo para pesos, más overhead de activaciones y caché KV; en la práctica se necesitan 80 GB o más por GPU para contexto corto.
- Cuantización a 8 bits: en torno a 32-34 GB de VRAM, viable en una A100 40GB o en dos RTX 4090.
- Cuantización a 4 bits (si se generan pesos GGUF/AWQ/GPTQ, no publicados): alrededor de 17-20 GB, lo que permitiría ejecución en una RTX 4090 de 24 GB o en una RTX 3090.
- GPU recomendadas: A100 80GB, H100 80GB o H200 para precisión completa; configuraciones multi-GPU con tensor parallelism para servir en producción.
- Cabe en GPU de consumo solo mediante cuantización agresiva (4 bits) y con contexto reducido.
- Opciones de despliegue: transformers (soporte nativo declarado); vLLM, TGI, llama.cpp u Ollama no están confirmados para este modelo y requerirían conversión previa.
- Latencia y throughput estimados: no disponibles.

## Comparativa con modelos similares

| Modelo | Parámetros | Contexto | Modalidad | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| 1lock/gemma4-31b-d1 | ~31,3B | no disponible | image-text-to-text | Apache 2.0 | Hugging Face, 0 descargas |
| MachinePulseAI/karpo-decision-31B (base) | ~31B (según nombre) | no disponible | no disponible | no disponible | Hugging Face |
| Gemma 2 27B (referencia de familia) | 27B | 8K | texto | Gemma Terms | Amplia adopción |
| Qwen2.5-VL 32B (referencia multimodal) | ~32B | 128K | image-text-to-text | Apache 2.0 | Amplia adopción |

La comparación con Gemma 2 27B y Qwen2.5-VL 32B es orientativa por tamaño y modalidad; no se dispone de datos de rendimiento del modelo evaluado que permitan una comparación cuantitativa.

## Limitaciones y advertencias

- Model card prácticamente vacía: sin datos de entrenamiento, idiomas, contexto ni evaluación, lo que impide garantizar comportamiento en producción.
- Riesgo elevado de alucinación no cuantificado: no hay benchmarks ni evaluaciones de fidelidad multimodal.
- Sesgos desconocidos: al no documentarse la composición del dataset, no se pueden identificar sesgos de género, raza, idioma o dominio.
- Idiomas no declarados: no se puede asumir un rendimiento correcto en castellano sin pruebas específicas.
- Longitud de contexto desconocida: limita el diseño de aplicaciones con documentos largos o conversaciones extensas.
- Filiación incierta: el nombre sugiere "Gemma 4", pero la model card solo reconoce como base `MachinePulseAI/karpo-decision-31B`; conviene no asumir compatibilidad con la familia Gemma oficial.
- Licencia Apache 2.0 declarada, pero la model card indica que se distribuye bajo la licencia del modelo upstream; verificar los términos del modelo base antes de uso comercial.
- Sin comunidad ni soporte: 0 descargas y 0 likes implican ausencia de validación por terceros.
- Fecha de creación futura (2026-12-04) en los metadatos: conviene verificar la integridad del repositorio y de los pesos antes de descargarlos.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/1lock/gemma4-31b-d1
- Modelo base: https://huggingface.co/MachinePulseAI/karpo-decision-31B
- Repositorio de transformers: https://github.com/huggingface/transformers
