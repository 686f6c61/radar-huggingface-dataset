# merterbak/Kivilcim-Bilge-9B-Instruct-TR

## Resumen

Kıvılcım-Bilge-9B-Instruct-TR es un modelo de lenguaje de 9.031.693.312 parametros derivado por ajuste fino (finetune) de BILGEM-AI/Bilge-9B-base, el modelo base desarrollado por TÜBİTAK BİLGEM. El modelo ha sido entrenado por el usuario de Hugging Face merterbak sobre datos instructivos en turco y posteriormente alineado mediante DPO (Direct Preference Optimization). La arquitectura subyacente corresponde a Qwen3, segun la etiqueta del repositorio, con licencia comunitaria Bilge Community 1.0.

El modelo resuelve el problema de disponer de un asistente conversacional especializado en turco con instrucciones de calidad, algo relevante dado el limitado ecosistema de modelos abiertos de tamano medio (9B) entrenados especificamente para turco. Su relevancia actual radica en que combina un modelo base institucional (BİLGEM) con un proceso de alineacion en dos fases (SFT + DPO) sobre 198.316 conversaciones y aproximadamente 65,8 millones de tokens, con un 4 % de conversaciones multi-turno.

Se distribuye en formato safetensors para transformers (requiere transformers>=5) y esta etiquetado como text-generation-inference y endpoints_compatible, lo que facilita su despliegue en infraestructuras de inferencia gestionadas.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer (familia Qwen3, segun tag del repositorio) |
| Parametros totales | 9.031.693.312 |
| Parametros activos | no disponible (no se indica que sea MoE) |
| Longitud de contexto | no disponible |
| Tipos de cuantizacion | no disponible |
| Idiomas soportados | turco (tr) |
| Licencia | bilge-community-1.0 (Bilge Community License) |
| Formato de pesos | safetensors |

## Arquitectura y entrenamiento

El modelo parte de BILGEM-AI/Bilge-9B-base y se ajusta con un conjunto de datos instructivo en turco compuesto por 198.316 conversaciones y aproximadamente 65,8 millones de tokens, de las cuales cerca del 4 % son multi-turno. El entrenamiento SFT se realizo durante 2 epocas, seguido de una fase de DPO con 1.364 pares de preferencia. No se detalla en la informacion disponible si el modelo base emplea atencion lineal, decodificacion especulativa u otras innovaciones tecnicas; los tags indican Qwen3 como arquitectura de referencia.

Los datos de entrenamiento provienen de once fuentes, entre ellas EuroMultiSynth-Instruct (59.738 conversaciones), turkish-instruct-50k (45.797), turkish-chat-max-25k (19.472), tohum-tr-talimat (15.434), Turkce-Atlas-Instruct (14.934), turkish-chat-sft-v4 (14.327), Dolci-Instruct-SFT (9.956), Apertus-v1.5-SFT-mix (7.893), Turkish-CoT-Instruct-Dataset (4.512), Gökada-Instruct-TR (3.972) y turkish-university-entrance-exam-questions (2.281). Gökada-Instruct-TR es un conjunto sintetico creado por el autor: 1.046 preguntas provienen de mensajes reales de WildChat-4.8M y 2.926 fueron generadas imitando su estilo; las respuestas se produjeron con Qwen4-35B-A3B y se filtraron con Gemma-4-31B-it mediante puntuacion. Los pares de DPO se construyeron a partir de respuestas puntuadas alta y baja para la misma pregunta.

## Capacidades

- Generacion de texto conversacional en turco con plantilla de chat integrada (apply_chat_template).
- Razonamiento y cadena de pensamiento (el dataset incluye Turkish-CoT-Instruct-Dataset).
- Matematicas, escritura, edicion de texto, codigo, traduccion, deberes y consejo general, segun los temas cubiertos por Gökada-Instruct-TR.
- Conversaciones multi-turno (aproximadamente el 4 % del conjunto de entrenamiento).
- Soporte de system prompt: si no se proporciona, la plantilla inserta un mensaje de sistema por defecto con la identidad del modelo; si se proporciona, se usa el del usuario.
- No se documenta soporte de tool calling, function calling, agentes, vision, audio ni modo thinking explicito en la informacion disponible.

## Casos de uso

- Asistente conversacional en turco para atencion al cliente: el modelo puede gestionar dialogos multi-turno con la plantilla de chat y respuestas ajustadas mediante DPO, adecuado para entornos donde se requiere un asistente en turco con comportamiento alineado.
- Generacion de contenido editorial en turco: redaccion y edicion de textos aprovechando el entrenamiento sobre tareas de escritura y edicion de texto incluidas en Gökada-Instruct-TR.
- Apoyo educativo y resolucion de ejercicios: el modelo se ha entrenado con datos de preguntas de examen de acceso a la universidad en Turquia y con cadenas de razonamiento, lo que lo hace util para tutoria en asignaturas de bachillerato.
- Traduccion y reescritura en turco: tareas de traduccion y reescritura presentes en el conjunto sintetico de entrenamiento.
- Generacion asistida de codigo en turco: el dataset cubre tareas de programacion, por lo que puede usarse como asistente de codigo cuando el usuario interactua en turco.
- Chatbot de soporte interno en organizaciones turcoparlantes: despliegue via text-generation-inference o endpoints compatibles, con ajuste de temperatura 0.6 y top_p 0.9.
- Prototipado de asistentes con contexto multi-turno: aunque el porcentaje de multi-turno en entrenamiento es bajo (4 %), la plantilla de chat soporta historial de mensajes.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible.

## Requisitos de hardware

- VRAM estimada para inferencia: con 9.031.693.312 parametros, en bfloat16 se requieren aproximadamente 18 GB de VRAM solo para los pesos; en cuantizacion de 8 bits, alrededor de 9 GB; en 4 bits, alrededor de 4,5-5 GB (estimaciones teoricas basadas en el numero de parametros, no confirmadas por el autor).
- GPU recomendadas: A100 40 GB, H100 80 GB o L40S para bfloat16 sin cuantizar; RTX 4090 (24 GB) puede alojar el modelo en bfloat16 al limite.
- Cabe en GPU de consumo: si, en RTX 4090 (24 GB) en bfloat16 o en GPUs de 8-12 GB con cuantizacion de 4-8 bits.
- Opciones de despliegue: transformers>=5 (requerido explicitamente), text-generation-inference (etiqueta text-generation-inference) y endpoints compatibles; no se documentan pesos GGUF en el repositorio.
- Latencia y throughput estimados: no disponibles.
- Tamano del repositorio: 54,2 GB.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Licencia | Notas |
|---|---|---|---|---|
| Kıvılcım-Bilge-9B-Instruct-TR | 9.031.693.312 | no disponible | bilge-community-1.0 | Finetune de Bilge-9B-base con SFT + DPO en turco |
| BILGEM-AI/Bilge-9B-base | aproximadamente 9B (modelo base) | no disponible | bilge-community-1.0 | Modelo base sin instrucciones; origen del finetune |
| Modelos Qwen3 de ~9B | no disponible | no disponible | segun variante | Arquitectura de referencia segun tags; no se dispone de datos comparativos en la informacion |

No se dispone de datos de rendimiento comparativo publicados en la informacion proporcionada.

## Limitaciones y advertencias

- El modelo esta entrenado principalmente en turco; el soporte de otros idiomas no esta documentado.
- Riesgo de alucinacion no cuantificado; no hay benchmarks publicados que lo caractericen.
- La longitud de contexto no se indica en la model card, lo que impide planificar aplicaciones con ventanas largas.
- Licencia bilge-community-1.0: es necesario revisar LICENSE, NOTICE y TRADEMARK.md antes de uso comercial; el modelo declara no estar afiliado a TÜBİTAK ni a TÜBİTAK BİLGEM.
- Los datos de entrenamiento tienen licencias heterogeneas: la mayoria Apache-2.0 o MIT, Dolci con ODC-BY, Apertus con condiciones de uso para investigacion y educacion, y el conjunto de preguntas de examen universitario sin licencia especificada.
- Recomendacion del autor: usar repetition_penalty=1.0; valores superiores pueden alargar innecesariamente las respuestas y romper tablas.
- Requiere transformers>=5, lo que puede limitar la compatibilidad con entornos de despliegue mas antiguos.
- El porcentaje de conversaciones multi-turno en entrenamiento es bajo (4 %), lo que puede afectar el rendimiento en dialogos largos.
- El modelo es un trabajo comunitario independiente; no cuenta con el respaldo oficial de TÜBİTAK BİLGEM.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/merterbak/Kivilcim-Bilge-9B-Instruct-TR
- Modelo base: https://huggingface.co/BILGEM-AI/Bilge-9B-base
- Licencia Bilge Community: https://bilge.gov.tr/license
- Dataset Gökada-Instruct-TR: https://huggingface.co/datasets/merterbak/Gokada-Instruct-TR
- Dataset EuroMultiSynth-Instruct: https://huggingface.co/datasets/openeurollm/EuroMultiSynth-Instruct-decontaminated-v0.1
- Dataset turkish-instruct-50k: https://huggingface.co/datasets/zonay/turkish-instruct-50k
- Dataset turkish-chat-max-25k: https://huggingface.co/datasets/cisimcik/turkish-chat-max-25k
- Dataset tohum-tr-talimat: https://huggingface.co/datasets/egenksban10/tohum-tr-talimat
- Dataset Turkce-Atlas-Instruct: https://huggingface.co/datasets/AlicanKiraz0/Turkce-Atlas-Instruct
- Dataset turkish-chat-sft-v4: https://huggingface.co/datasets/serhatkagans/turkish-chat-sft-v4
- Dataset Dolci-Instruct-SFT: https://huggingface.co/datasets/allenai/Dolci-Instruct-SFT
- Dataset Apertus-v1.5-SFT-mix: https://huggingface.co/datasets/swiss-ai/Apertus-v1.5-SFT-mix
- Dataset Turkish-CoT-Instruct-Dataset: https://huggingface.co/datasets/AlicanKiraz0/Turkish-CoT-Instruct-Dataset
- Dataset turkish-university-entrance-exam-questions: https://huggingface.co/datasets/yeniguno/turkish-university-entrance-exam-questions
- Dataset WildChat-4.8M: https://huggingface.co/datasets/allenai/WildChat-4.8M
- Modelo Qwen4-35B-A3B: https://huggingface.co/Qwen/Qwen4-35B-A3B
- Modelo Gemma-4-31B-it: https://huggingface.co/google/gemma-4-31B-it
