# merterbak/Kivilcim-Bilge-9B-Instruct-TR

## Resumen

Kıvılcım-Bilge-9B-Instruct-TR es un ajuste fino en turco del modelo base Bilge-9B-Base, desarrollado por TÜBİTAK BİLGEM. El modelo lo publica el usuario de Hugging Face merterbak como un trabajo comunitario independiente, sin vinculación con TÜBİTAK ni con BİLGEM. Parte de una arquitectura Qwen3 de aproximadamente 9.031 millones de parámetros y se ha especializado en generación de texto conversacional en turco mediante instrucción supervisada (SFT) seguida de optimización por preferencias (DPO).

El ajuste se realizó sobre 198.316 conversaciones y unos 65,8 millones de tokens, con un 4 % de conversaciones multiturno, durante 2 épocas, y después se aplicó DPO con 1.364 pares de preferencia. La relevancia actual reside en que cubre un hueco poco poblado: modelos instruct de calidad en turco con licencia comunitaria y pesos abiertos, orientados a despliegue conversacional y a tareas de instrucción general.

El modelo está pensado para chat e instrucción en turco, con soporte de plantilla de chat y compatibilidad con Text Generation Inference y endpoints. No se han publicado todavía resultados de benchmarks en la información disponible.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer tipo Qwen3 (familia qwen3) |
| Parametros totales | 9.031.693.312 (aprox. 9,03 B) |
| Parametros activos | no disponible (no consta que sea MoE) |
| Longitud de contexto | no disponible |
| Tipos de cuantizacion | no disponible (pesos publicados en safetensors; el autor recomienda bfloat16) |
| Idiomas soportados | turco (tr) |
| Licencia | bilge-community-1.0 (Bilge Community License) |
| Formato de pesos | safetensors |

## Arquitectura y entrenamiento

El modelo hereda la arquitectura del base BILGEM-AI/Bilge-9B-base, de tipo transformer denso de la familia Qwen3, con unos 9.031 millones de parámetros. Sobre ese base se aplicó un ajuste fino de instrucción en turco con 198.316 conversaciones y aproximadamente 65,8 millones de tokens, entrenado durante 2 épocas. Las conversaciones provienen de once conjuntos de datos, entre ellos EuroMultiSynth-Instruct, turkish-instruct-50k, turkish-chat-max-25k, tohum-tr-talimat, Turkce-Atlas-Instruct, turkish-chat-sft-v4, Dolci-Instruct-SFT, Apertus-v1.5-SFT-mix, Turkish-CoT-Instruct-Dataset, Gökada-Instruct-TR y un conjunto de preguntas de examen de acceso a la universidad en Turquía.

Tras el SFT se aplicó DPO con 1.364 pares de preferencia. El conjunto sintético Gökada-Instruct-TR, elaborado por el autor, aporta 3.972 conversaciones y unos 2,0 millones de tokens, con un 25 % de conversaciones multiturno; sus respuestas se generaron con Qwen4-35B-A3B y se puntuaron con Gemma-4-31B-it para filtrar calidad, y los pares de DPO se construyeron a partir de respuestas con distinta puntuación a la misma pregunta. El autor indica que las mejoras y los benchmarks se añadirán próximamente. No se detalla en la información disponible si hubo innovaciones técnicas adicionales como decodificación especulativa o atención lineal.

## Capacidades

- Generación de texto conversacional en turco con plantilla de chat y soporte de mensajes de sistema.
- Instrucción general: preguntas de conocimiento general, consejo, edición de texto, redacción, matemáticas, programación, deberes y traducción (según las temáticas declaradas en el conjunto Gökada-Instruct-TR).
- Razonamiento de cadena de pensamiento en turco, dado que se entrenó con Turkish-CoT-Instruct-Dataset.
- Conversaciones multiturno, aunque solo un 4 % del corpus total es multiturno.
- Compatibilidad con Text Generation Inference y endpoints (tags text-generation-inference y endpoints_compatible).
- No consta soporte explícito de tool calling, function calling, agentes, visión, audio ni modo de razonamiento con etiquetas think en la información disponible.

## Casos de uso

- Atención al cliente en turco: el modelo puede gestionar conversaciones multiturno con plantilla de chat y mensaje de sistema, adecuado para asistentes de soporte en mercados de habla turca.
- Asistente de redacción y edición: entrenado con datos de edición de texto y redacción, sirve para corregir, resumir y reescribir documentos en turco.
- Apoyo educativo y resolución de deberes: el corpus incluye preguntas de examen de acceso a la universidad y datos de CoT, por lo que puede explicar ejercicios paso a paso en turco.
- Generación de código y ayuda a la programación en turco: el conjunto Gökada-Instruct-TR cubre programación, por lo que puede asistir en tareas de código con explicaciones en turco.
- Traducción y adaptación lingüística: el modelo cubre traducción entre turco y otros idiomas dentro de sus capacidades multilingües limitadas al turco como idioma declarado.
- Chatbot de propósito general desplegado con TGI o endpoints: al ser compatible con Text Generation Inference, puede integrarse en servicios de inferencia gestionados con temperatura 0,6 y top_p 0,9.
- Prototipado de investigación en NLP turco: como ajuste comunitario sobre un base abierto, sirve para estudiar SFT y DPO en turco con pesos accesibles.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la información disponible. El autor indica que las mejoras y los benchmarks se añadirán próximamente.

## Requisitos de hardware

- VRAM estimada para inferencia en bfloat16: aproximadamente 18-20 GB solo para pesos (9,03 B × 2 bytes), más overhead de activaciones y caché KV; alrededor de 22-24 GB en la práctica.
- En cuantización de 8 bits: aproximadamente 9-10 GB de pesos; en 4 bits: aproximadamente 5-6 GB (estimación orientativa, no confirmada por el autor).
- GPU recomendadas: A100 40 GB, H100, L40S o RTX 4090 24 GB para bfloat16; GPUs consumer de 16 GB o menos requerirían cuantización.
- Cabe en consumer GPU de 24 GB (RTX 3090, RTX 4090) en bfloat16 con margen ajustado; en 12-16 GB solo con cuantización.
- Opciones de despliegue: transformers (requiere transformers>=5), Text Generation Inference (tag text-generation-inference) y endpoints compatibles; no se mencionan llama.cpp, Ollama ni vLLM en la información disponible.
- Latencia y throughput: no disponibles.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Idioma principal | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| Kıvılcım-Bilge-9B-Instruct-TR | 9,03 B | no disponible | turco | bilge-community-1.0 | Hugging Face (pesos safetensors) |
| BILGEM-AI/Bilge-9B-base | 9 B (aprox.) | no disponible | no disponible | bilge-community-1.0 | Hugging Face (modelo base) |
| Qwen3 8B / 9B (familia base) | ~8-9 B | no disponible | multilingüe | Apache-2.0 (según familia Qwen) | Hugging Face |

No se dispone de datos de benchmarks ni de contexto para comparar rendimiento con alternativas; la comparativa se limita a parámetros, licencia y disponibilidad.

## Limitaciones y advertencias

- Sesgos conocidos: no se documentan sesgos específicos en la información disponible; al entrenarse con datos sintéticos y de conversaciones reales de WildChat, puede heredar sesgos de esas fuentes.
- Riesgo de alucinación: como todo modelo de 9 B ajustado con SFT y DPO, puede generar contenido incorrecto; no hay evaluaciones publicadas de fidelidad.
- Limitaciones de contexto e idioma: el idioma declarado es únicamente turco; la longitud de contexto no está especificada. Solo el 4 % del corpus es multiturno, lo que puede limitar el rendimiento en conversaciones largas.
- Restricciones de licencia: la licencia bilge-community-1.0 es "other" y debe revisarse en LICENSE, NOTICE y TRADEMARK.md antes de uso comercial; el modelo es un trabajo comunitario no afiliado a TÜBİTAK ni a BİLGEM.
- Licencias de datos: la mayoría de fuentes son Apache-2.0 o MIT, Dolci es ODC-BY, el conjunto Apertus tiene condiciones de uso para investigación y educación, y el conjunto de preguntas de examen universitario no tiene licencia indicada.
- Caveats de producción: requiere transformers>=5; se recomienda temperature=0,6, top_p=0,9 y repetition_penalty=1,0, ya que valores superiores a 1,0 pueden alargar respuestas y romper tablas. Si no se proporciona mensaje de sistema, la plantilla añade uno por defecto con la identidad del modelo.
- No hay benchmarks publicados, por lo que la evaluación en producción debe hacerse con pruebas propias.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/merterbak/Kivilcim-Bilge-9B-Instruct-TR
- Modelo base: https://huggingface.co/BILGEM-AI/Bilge-9B-base
- Licencia Bilge Community: https://bilge.gov.tr/license
- Conjunto Gökada-Instruct-TR: https://huggingface.co/datasets/merterbak/Gokada-Instruct-TR
- EuroMultiSynth-Instruct: https://huggingface.co/datasets/openeurollm/EuroMultiSynth-Instruct-decontaminated-v0.1
- turkish-instruct-50k: https://huggingface.co/datasets/zonay/turkish-instruct-50k
- turkish-chat-max-25k: https://huggingface.co/datasets/cisimcik/turkish-chat-max-25k
- tohum-tr-talimat: https://huggingface.co/datasets/egenksban10/tohum-tr-talimat
- Turkce-Atlas-Instruct: https://huggingface.co/datasets/AlicanKiraz0/Turkce-Atlas-Instruct
- turkish-chat-sft-v4: https://huggingface.co/datasets/serhatkagans/turkish-chat-sft-v4
- Dolci-Instruct-SFT: https://huggingface.co/datasets/allenai/Dolci-Instruct-SFT
- Apertus-v1.5-SFT-mix: https://huggingface.co/datasets/swiss-ai/Apertus-v1.5-SFT-mix
- Turkish-CoT-Instruct-Dataset: https://huggingface.co/datasets/AlicanKiraz0/Turkish-CoT-Instruct-Dataset
- turkish-university-entrance-exam-questions: https://huggingface.co/datasets/yeniguno/turkish-university-entrance-exam-questions
- WildChat-4.8M (fuente de preguntas): https://huggingface.co/datasets/allenai/WildChat-4.8M
