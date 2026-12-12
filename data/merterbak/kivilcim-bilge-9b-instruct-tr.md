# merterbak/Kivilcim-Bilge-9B-Instruct-TR

## Resumen

Kıvılcım-Bilge-9B-Instruct-TR es un ajuste fino (finetune) de tipo instruct y conversacional en turco sobre el modelo base Bilge-9B-Base, desarrollado por TÜBİTAK BİLGEM. El modelo lo publica el usuario independiente merterbak y se distribuye como un trabajo comunitario sin vinculación oficial con TÜBİTAK ni con BİLGEM. Resuelve la necesidad de un modelo de chat en turco de tamano medio (9.031 millones de parametros) que cubra conversación multi-turno, pregunta-respuesta, explicación, resumen, transformación de texto y tareas básicas de matemáticas y código.

Arquitectura de tipo transformer decoder-only (familia Qwen3, segun los tags del repositorio), con pesos en formato safetensors y bfloat16. El repositorio ocupa 36,1 GB y requiere transformers>=5. Se ha entrenado sobre 122.094 conversaciones y aproximadamente 53 millones de tokens, con un 32 % de conversaciones multi-turno. Es relevante ahora porque cubre el hueco de modelos instruct en turco de ~9B con licencia comunitaria propia (bilge-community-1.0), pensada para uso comunitario y con condiciones específicas que conviene revisar antes de un despliegue comercial.

El modelo está pensado para inferencia de texto en turco exclusivamente (idioma `tr`), con ajustes de generación recomendados de temperature=0.6 y top_p=0.9. No se han publicado resultados de benchmarks en la información disponible.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer decoder-only (familia Qwen3 segun tags) |
| Parametros totales | 9.031.693.312 (~9B) |
| Parametros activos | no disponible (no es MoE segun la informacion disponible) |
| Longitud de contexto | no disponible |
| Tipos de cuantizacion | no disponible (pesos publicados en bfloat16; no se documentan GGUF ni otras) |
| Idiomas soportados | Turco (tr) |
| Licencia | bilge-community-1.0 (Bilge Community License) |
| Formato de pesos | safetensors (bfloat16) |

## Arquitectura y entrenamiento

Modelo transformer decoder-only derivado de BILGEM-AI/Bilge-9B-base mediante ajuste fino supervisado (SFT) sobre datos instruct y de chat en turco. La model card no detalla la arquitectura interna del modelo base (número de capas, dimensiones ocultas, mecanismo de atención ni longitud de contexto nativa), por lo que esos datos figuran como no disponibles. Los tags indican la familia qwen3 y el pipeline text-generation.

El entrenamiento utilizó 122.094 conversaciones y unos 53 millones de tokens, con un 32 % de diálogos multi-turno, agregando seis conjuntos de datos turcos: Turkce-Atlas-Instruct (59.715 conversaciones), Marul-SFT-TR (44.629), turkish-chat-max-25k (6.780), Turkish-SFT-Dataset-v1.0 (5.281), Turkish-CoT-Instruct-Dataset (4.844) y turkish-chat-sft-v3 (845). El preprocesado eliminó restos de plantillas, etiquetas y metadatos, caracteres invisibles, respuestas corruptas o truncadas y duplicados cercanos. En Marul-SFT-TR se conservaron las conversaciones completas pero se extrajeron las llamadas a herramientas y los campos de razonamiento; en Turkish-CoT-Instruct-Dataset se eliminaron los pasos intermedios de razonamiento y solo se usaron las respuestas finales. No se documenta el uso de RLHF, DPO ni otras etapas de alineación posteriores al SFT.

## Capacidades

- Generación de texto conversacional en turco, con soporte de diálogo multi-turno.
- Pregunta-respuesta y explicación de conceptos (la model card incluye un ejemplo de explicación de la fotosíntesis a un nino de 10 anos).
- Resumen y transformación de texto.
- Matemáticas básicas y tareas de codificación elementales, segun la descripción del autor.
- Plantilla de chat con sistema de mensajes: si no se proporciona un mensaje de sistema, se inserta uno por defecto con la identidad del modelo; si el usuario aporta uno, se respeta.
- No se documenta soporte de tool calling ni de function calling (de hecho, las llamadas a herramientas se eliminaron del corpus de entrenamiento).
- No se documenta modo de razonamiento explícito (las trazas de CoT se descartaron durante el preprocesado).
- No se documentan capacidades de visión ni de audio.
- Capacidad multilingüe limitada al turco segun el campo `language`.

## Casos de uso

- Asistente conversacional en turco para atención al cliente: el modelo gestiona diálogos multi-turno (un 32 % del entrenamiento fue multi-turno) y puede mantener contexto de conversación en un servicio de chat, aunque la longitud de contexto no está documentada y debe validarse.
- Generación de respuestas y FAQ en sitios web turcos: adecuado para responder preguntas frecuentes, explicar productos y redactar respuestas con tono conversacional.
- Resumen de documentos y artículos en turco: útil para condensar textos largos en informes o boletines, dado el entrenamiento en tareas de resumen.
- Transformación y reescritura de texto: por ejemplo, adaptar registros, simplificar explicaciones o reformatear contenido para distintos públicos.
- Apoyo educativo en turco: explicación de conceptos científicos o técnicos a distintos niveles (el ejemplo de la model card apunta a este uso).
- Prototipado de asistentes locales en turco: al ser un modelo de ~9B en bfloat16, puede desplegarse en una GPU de gama alta para pruebas de concepto y demos internas.
- Tareas básicas de código y matemáticas en turco: generación de fragmentos sencillos o resolución de problemas aritméticos elementales, con expectativas moderadas dado que no se publican benchmarks.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible.

## Requisitos de hardware

- VRAM estimada para inferencia en bfloat16: aproximadamente 18 GB solo para los pesos (9,03B × 2 bytes), más overhead de activaciones y KV cache; en la práctica se recomienda 24 GB o más.
- GPU recomendadas: A100 (40/80 GB), H100, L40S o RTX 4090 (24 GB) para bfloat16 con margen ajustado; para cuantización a 8 bits o 4 bits se requeriría convertir los pesos, ya que no se publican versiones GGUF.
- Cabe en GPU de consumo: sí, en RTX 4090 (24 GB) en bfloat16 con contexto moderado; en GPUs de 16 GB requeriría cuantización no oficial.
- Opciones de despliegue: transformers (>=5) con device_map="auto"; text-generation-inference (tag text-generation-inference) y endpoints compatibles segun los tags. No se documentan artefactos para llama.cpp, Ollama ni vLLM.
- Latencia y throughput: no disponibles.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Idiomas | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| Kıvılcım-Bilge-9B-Instruct-TR | ~9,03B | no disponible | tr | bilge-community-1.0 | Hugging Face (378 descargas) |
| Modelos instruct en turco de ~7-9B de la comunidad | no disponible | no disponible | tr | variable | Hugging Face |
| Modelos multilingües generales de ~8-9B | no disponible | no disponible | multilingüe | variable | Hugging Face |

No se dispone de datos de benchmarks ni de especificaciones verificadas de alternativas concretas en la información proporcionada, por lo que la comparación cuantitativa figura como no disponible.

## Limitaciones y advertencias

- Entrenado exclusivamente en turco; el rendimiento en otros idiomas no está garantizado ni documentado.
- Riesgo de alucinación inherente a los modelos de lenguaje; no se documentan evaluaciones de veracidad ni de tasas de alucinación.
- Sesgos potenciales heredados del modelo base y de los conjuntos de datos comunitarios utilizados; no se documenta ninguna evaluación de sesgos.
- La longitud de contexto no está especificada, lo que dificulta planificar cargas con entradas largas.
- Licencia bilge-community-1.0: es una licencia propia con condiciones específicas (archivos LICENSE, NOTICE y TRADEMARK.md); es imprescindible revisarla antes de cualquier uso comercial, ya que no es una licencia permisiva estándar.
- El modelo es un trabajo comunitario independiente, sin respaldo ni vinculación con TÜBİTAK o TÜBİTAK BİLGEM; no debe presentarse como producto oficial.
- Requiere transformers>=5, lo que puede limitar la compatibilidad con stacks más antiguos.
- Se eliminaron del entrenamiento las llamadas a herramientas y las trazas de razonamiento, por lo que no cabe esperar capacidades fiables de tool calling ni de razonamiento paso a paso.
- No se publican versiones cuantizadas oficiales (GGUF, AWQ, GPTQ), lo que complica el despliegue en hardware limitado.
- Volumen de adopción bajo (378 descargas, 6 likes), sin validación externa conocida.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/merterbak/Kivilcim-Bilge-9B-Instruct-TR
- Modelo base: https://huggingface.co/BILGEM-AI/Bilge-9B-base
- Licencia Bilge: https://bilge.gov.tr/license
- Dataset Turkce-Atlas-Instruct: https://huggingface.co/datasets/AlicanKiraz0/Turkce-Atlas-Instruct
- Dataset Marul-SFT-TR: https://huggingface.co/datasets/MarulAI/Marul-SFT-TR
- Dataset turkish-chat-max-25k: https://huggingface.co/datasets/cisimcik/turkish-chat-max-25k
- Dataset Turkish-SFT-Dataset-v1.0: https://huggingface.co/datasets/AlicanKiraz0/Turkish-SFT-Dataset-v1.0
- Dataset Turkish-CoT-Instruct-Dataset: https://huggingface.co/datasets/AlicanKiraz0/Turkish-CoT-Instruct-Dataset
- Dataset turkish-chat-sft-v3: https://huggingface.co/datasets/serhatkagans/turkish-chat-sft-v3
- Perfil del autor de los datasets: https://huggingface.co/AlicanKiraz0
