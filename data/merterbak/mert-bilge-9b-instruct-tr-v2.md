# merterbak/Mert-Bilge-9B-Instruct-TR-v2

## Resumen

Mert-Bilge-9B-Instruct-TR-v2 es un ajuste fino (finetune) del modelo base Bilge-9B-Base desarrollado por TÜBİTAK BİLGEM, publicado por el usuario independiente merterbak en Hugging Face. Se trata de un modelo de generación de texto orientado a instrucciones y conversación multi-turno en turco, diseñado para tareas de chat, pregunta-respuesta, explicación, resumen, transformación de texto, matemáticas básicas y programación.

El modelo cuenta con 9.031.693.312 parámetros totales (aproximadamente 9B) y se distribuye en formato safetensors con un tamaño de repositorio de 18,1 GB, lo que sugiere pesos en bfloat16 o fp16. Es la segunda iteración del autor y, según la model card, mejora respecto a la primera versión en el seguimiento de mensajes previos y la adaptación a cambios de tema en conversaciones multi-turno.

Su relevancia radica en ser un ejemplo de adaptación comunitaria de un modelo base soberano turco (Bilge) a tareas conversacionales, con un corpus de ajuste de 122.094 conversaciones y unos 53 millones de tokens. La licencia es la Bilge Community License 1.0, que conviene revisar antes de cualquier uso comercial. El modelo no está afiliado a TÜBİTAK ni a TÜBİTAK BİLGEM.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer decoder-only (familia Qwen3, segun tag `qwen3`); detalles de capas y atencion no disponibles |
| Parametros totales | 9.031.693.312 |
| Parametros activos | no disponible (no se indica que sea MoE) |
| Longitud de contexto | no disponible |
| Tipos de cuantizacion | no disponible (solo se publican pesos safetensors; no se listan GGUF ni otras) |
| Idiomas soportados | Turco (tr) |
| Licencia | bilge-community-1.0 (Bilge Community License) |
| Formato de pesos | safetensors |

## Arquitectura y entrenamiento

El modelo parte de Bilge-9B-Base de TÜBİTAK BİLGEM y se ajusta mediante finetune supervisado sobre un corpus conversacional en turco. La etiqueta `qwen3` en Hugging Face sugiere una arquitectura de tipo transformer decoder-only compatible con la familia Qwen3, aunque la model card no detalla número de capas, dimensiones ocultas ni mecanismo de atención. No se especifica la longitud de contexto nativa del modelo base.

El conjunto de entrenamiento suma 122.094 conversaciones y aproximadamente 53 millones de tokens, con un 32 % de conversaciones multi-turno. Las fuentes principales son Turkce-Atlas-Instruct (59.715 conversaciones), Marul-SFT-TR (44.629), turkish-chat-max-25k (6.780), Turkish-SFT-Dataset-v1.0 (5.281), Turkish-CoT-Instruct-Dataset (4.844) y turkish-chat-sft-v3 (845). El autor indica un proceso de limpieza que elimina plantillas residuales, etiquetas y metadatos, caracteres invisibles, respuestas truncadas o corruptas y duplicados cercanos. En Marul-SFT-TR se conservan todas las rondas pero se eliminan las conversaciones con llamadas a herramientas y los campos de razonamiento; en Turkish-CoT-Instruct-Dataset se descartan los pasos intermedios de razonamiento y se usan solo las respuestas finales. No se menciona RLHF ni DPO.

## Capacidades

- Generación de texto en turco para chat y conversación multi-turno, con mejora declarada en el seguimiento de mensajes previos y cambios de tema.
- Pregunta-respuesta y explicación de conceptos (por ejemplo, explicar fotosíntesis a un niño en tres frases).
- Resumen y transformación de texto.
- Matemáticas básicas y tareas de programación elementales, según la model card.
- Conversación multi-turno con plantilla de chat (`apply_chat_template`).
- No se documenta soporte de tool calling ni function calling; de hecho, las conversaciones con llamadas a herramientas se eliminaron del corpus de entrenamiento.
- No se documenta modo de razonamiento explícito (thinking mode); los pasos intermedios de CoT se descartaron durante la preparación de datos.
- No se documentan capacidades de visión, audio ni otros modalidades.
- Capacidad multilingüe limitada al turco según el campo `language: tr`.

## Casos de uso

- Asistente conversacional en turco para atención al cliente: el modelo puede mantener diálogos multi-turno y recordar mensajes previos, lo que encaja en flujos de soporte con varios intercambios, siempre que se valide la longitud de contexto real antes de desplegar.
- Generación de respuestas FAQ y base de conocimiento: adecuado para responder preguntas frecuentes y explicar conceptos en turco, con temperaturas recomendadas de 0,6 y top_p de 0,9.
- Resumen de documentos y correos en turco: el modelo está entrenado para tareas de resumen y transformación de texto, por lo que puede integrarse en pipelines de procesamiento documental en ese idioma.
- Educación y explicaciones simplificadas: útil para generar explicaciones adaptadas a distintos niveles (por ejemplo, para público infantil), como muestra el ejemplo de la model card.
- Prototipado de chatbots en entornos de investigación: al ser un finetune comunitario sobre un base soberano, sirve para experimentar con adaptaciones al turco sin depender de modelos propietarios.
- Tareas básicas de programación y matemáticas: puede emplearse como asistente de apoyo en ejercicios sencillos, aunque requiere verificación humana por su limitada especialización.
- Generación de contenido y paráfrasis en turco: para redacción asistida y reescritura de textos en ese idioma.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible.

## Requisitos de hardware

- VRAM estimada para inferencia en bfloat16/fp16: en torno a 18 GB solo para pesos, más overhead de activaciones y caché KV; se recomienda al menos 24 GB para comodidad.
- GPU recomendadas: A100 40/80 GB, H100, L40S o RTX 4090 (24 GB) para bfloat16 con cuantización o para fp16 justo.
- Cabe en GPU de consumo: sí, en RTX 4090 (24 GB) en bfloat16 con margen ajustado; en GPUs de 16 GB requeriría cuantización, que no está publicada oficialmente.
- Opciones de despliegue: `transformers` (requiere `transformers>=5`), text-generation-inference (según tags) y endpoints compatibles; no se documentan pesos GGUF para llama.cpp u Ollama.
- Latencia y throughput estimados: no disponibles.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Licencia | Disponibilidad | Notas |
|---|---|---|---|---|---|
| Mert-Bilge-9B-Instruct-TR-v2 | 9,03B | no disponible | bilge-community-1.0 | Hugging Face (safetensors) | Finetune turco sobre Bilge-9B-Base |
| BILGEM-AI/Bilge-9B-base | ~9B | no disponible | Bilge (base) | Hugging Face | Modelo base del que deriva |
| Qwen3 (variantes ~8-9B) | ~8-9B | no disponible en esta ficha | Apache-2.0 (segun familia Qwen) | Hugging Face | Arquitectura de referencia segun tag `qwen3` |

No se dispone de datos de benchmarks que permitan comparar rendimiento entre estos modelos en la informacion proporcionada.

## Limitaciones y advertencias

- Modelo especializado únicamente en turco; su rendimiento en castellano u otros idiomas no está garantizado y probablemente sea deficiente.
- Riesgo de alucinación inherente a modelos de 9B ajustados con SFT; no se documentan evaluaciones de fidelidad.
- No se documenta soporte de tool calling ni de razonamiento explícito, y el corpus eliminó deliberadamente esos datos, por lo que no debe esperarse ese comportamiento.
- La longitud de contexto no está especificada; conviene medirla empíricamente antes de usarla en producción con documentos largos.
- Licencia Bilge Community License 1.0: es una licencia "other" que requiere revisar LICENSE, NOTICE y TRADEMARK.md; las restricciones de uso comercial no están detalladas en la información disponible.
- El modelo es un trabajo comunitario independiente y no está afiliado a TÜBİTAK ni a TÜBİTAK BİLGEM; la responsabilidad de uso recae en el autor y el usuario.
- Requiere `transformers>=5`, lo que puede limitar la compatibilidad con stacks más antiguos.
- Sesgos conocidos: no documentados, pero heredables de los datasets comunitarios turcos utilizados.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/merterbak/Mert-Bilge-9B-Instruct-TR-v2
- Modelo base: https://huggingface.co/BILGEM-AI/Bilge-9B-base
- Licencia Bilge: https://bilge.gov.tr/license
- Dataset Turkce-Atlas-Instruct: https://huggingface.co/datasets/AlicanKiraz0/Turkce-Atlas-Instruct
- Dataset Marul-SFT-TR: https://huggingface.co/datasets/MarulAI/Marul-SFT-TR
- Dataset turkish-chat-max-25k: https://huggingface.co/datasets/cisimcik/turkish-chat-max-25k
- Dataset Turkish-SFT-Dataset-v1.0: https://huggingface.co/datasets/AlicanKiraz0/Turkish-SFT-Dataset-v1.0
- Dataset Turkish-CoT-Instruct-Dataset: https://huggingface.co/datasets/AlicanKiraz0/Turkish-CoT-Instruct-Dataset
- Dataset turkish-chat-sft-v3: https://huggingface.co/datasets/serhatkagans/turkish-chat-sft-v3
