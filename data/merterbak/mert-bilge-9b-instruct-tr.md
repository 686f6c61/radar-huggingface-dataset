# merterbak/Mert-Bilge-9B-Instruct-TR

## Resumen

Kıvılcım-Bilge-9B-Instruct-TR es un ajuste fino (fine-tuning) en turco del modelo base Bilge-9B-Base, desarrollado por TÜBİTAK BİLGEM. Lo publica el autor independiente merterbak como un trabajo de la comunidad, sin vinculación con TÜBİTAK ni con BİLGEM. El modelo parte de una arquitectura transformer Qwen3 de aproximadamente 9.031 millones de parámetros y se ha especializado en tareas de conversación, pregunta-respuesta, explicación, resumen, transformación de texto, matemáticas básicas y programación en turco.

El ajuste se realizó en dos fases: un SFT (supervised fine-tuning) sobre unos 200.233 turnos de conversación (aproximadamente 67,6 millones de tokens, con un 4 % de conversaciones multiturno) durante 2 épocas, seguido de un DPO (Direct Preference Optimization) con 1.957 pares de preferencia. El resultado es un modelo orientado a instrucciones en turco que busca mejorar la calidad de respuesta frente al base, especialmente en registro conversacional y seguimiento de instrucciones.

Es relevante ahora porque cubre un hueco concreto: modelos de ~9B con instrucciones nativas en turco, un idioma con poca cobertura en los grandes instructivos multilingües. La ficha se basa exclusivamente en la información pública del repositorio de Hugging Face; los datos no publicados (contexto, cuantizaciones, benchmarks) se indican como no disponibles.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer (familia Qwen3, segun tags del Hub); detalles internos no disponibles |
| Parametros totales | 9.031.693.312 (~9B) |
| Parametros activos | no disponible (no se indica que sea MoE) |
| Longitud de contexto | no disponible |
| Tipos de cuantizacion | no disponible (el repo solo contiene safetensors en bfloat16; no se publican GGUF ni cuantizaciones oficiales) |
| Idiomas soportados | Turco (tr) |
| Licencia | bilge-community-1.0 (Bilge Community License) |
| Formato de pesos | safetensors |

## Arquitectura y entrenamiento

El modelo hereda la arquitectura del base Bilge-9B-Base, que los tags del Hub etiquetan como Qwen3. No se detallan en la model card el número de capas, la dimensión oculta, el número de cabezas de atención ni la longitud de contexto nativa, por lo que esos datos quedan como no disponibles. El tamaño de pesos completo (9.031 millones de parámetros) y el repositorio de 54,2 GB en safetensors son coherentes con un transformer denso de ~9B en bfloat16.

El entrenamiento consta de dos etapas. La primera es un SFT sobre 200.233 conversaciones y unos 67,6 millones de tokens, con un 4 % de diálogos multiturno, durante 2 épocas. La composición del dataset mezcla corpus turcos (EuroMultiSynth-Instruct, turkish-instruct-50k, turkish-chat-max-25k, tohum-tr-talimat, Turkce-Atlas-Instruct, turkish-chat-sft-v4, Turkish-CoT-Instruct-Dataset, preguntas de examen de acceso a la universidad) con corpus multilingües (Dolci-Instruct-SFT, Apertus-v1.5-SFT-mix) y un dataset sintético propio, Gökada-Instruct-TR (5.889 conversaciones, ~3,8 millones de tokens, 31 % multiturno). Las preguntas de Gökada-Instruct-TR se basan en mensajes reales de usuarios turcos de WildChat-4.8M y las respuestas se generaron con Qwen4-35B-A3B y se filtraron mediante puntuación con Gemma-4-31B-it. La segunda etapa es DPO con 1.957 pares de preferencia derivados de esas puntuaciones. No se documentan innovaciones de decodificación ni mecanismos de atención alternativos.

## Capacidades

- Generación de texto conversacional y seguimiento de instrucciones en turco.
- Pregunta-respuesta y explicación de conceptos (la model card incluye un ejemplo de explicación de la fotosíntesis a un niño de 10 años).
- Resumen y transformación de texto (reescritura, cambio de registro, formato).
- Matemáticas básicas y razonamiento de tipo CoT, apoyado por el dataset Turkish-CoT-Instruct.
- Programación y tareas de código a nivel básico, segun la model card.
- Conversaciones multiturno, aunque solo un 4 % del corpus SFT es multiturno.
- Plantilla de chat con mensaje de sistema por defecto que incluye la identidad del modelo; si el usuario aporta su propio system prompt, se respeta.
- No se documentan tool calling, function calling, capacidades de agente, visión, audio ni modo thinking explícito.

## Casos de uso

- Asistente conversacional en turco para atención al cliente: el modelo mantiene diálogos multiturno y responde con registro natural, aunque conviene validar la longitud de contexto real antes de desplegarlo con historiales largos.
- Generación de borradores y reescritura de textos en turco: adecuado para marketing, correos y documentación interna, gracias al entrenamiento en transformación de texto y a la mezcla de corpus instructivos turcos.
- Resumen de documentos y actas: el modelo puede condensar textos en turco; para documentos extensos hay que trocear la entrada porque la ventana de contexto no está publicada.
- Apoyo educativo y tutoría: el dataset de preguntas de examen de acceso a la universidad y el corpus CoT lo orientan a explicaciones paso a paso en materias de secundaria y bachillerato.
- Asistencia básica de programación en turco: generación de fragmentos de código y explicaciones, útil en entornos de formación; no está pensado para sustituir a modelos especializados en código.
- Prototipado rápido de chatbots en turco: al estar en transformers y ser compatible con text-generation-inference y endpoints, se puede servir con TGI o vLLM para pruebas internas.
- Normalización y transformación de datos textuales en pipelines turcos: conversión de formatos, cambio de estilo y limpieza de texto con instrucciones explícitas.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible.

## Requisitos de hardware

- VRAM estimada para inferencia en bfloat16: en torno a 18 GB solo para pesos (9B × 2 bytes), más overhead de activaciones y caché KV; en la práctica, 24 GB o más para comodidad.
- VRAM estimada en cuantización de 8 bits: ~9-10 GB de pesos; en 4 bits: ~5-6 GB de pesos, más overhead.
- GPU recomendadas: A100 40/80 GB, H100, L40S o RTX 6000 Ada para bfloat16 sin cuantizar; RTX 4090 (24 GB) para bfloat16 ajustado o 8 bits.
- GPU de consumo: cabe en RTX 3090/4090 (24 GB) en bfloat16 con cuidado, y en GPUs de 12-16 GB solo con cuantización de 8 o 4 bits, que el autor no publica oficialmente.
- Opciones de despliegue: transformers (requiere transformers>=5 segun la model card), text-generation-inference y endpoints compatibles; vLLM y llama.cpp/Ollama no están confirmados por el autor y requerirían conversión propia a GGUF.
- Latencia y throughput: no disponibles; no se publican mediciones.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Idiomas | Licencia | Notas |
|---|---|---|---|---|---|
| Kıvılcım-Bilge-9B-Instruct-TR | ~9B | no disponible | tr | bilge-community-1.0 | Fine-tuning + DPO en turco sobre Bilge-9B-Base |
| Bilge-9B-Base (TÜBİTAK BİLGEM) | ~9B | no disponible | no disponible | bilge-community-1.0 | Modelo base sin ajuste instructivo |
| Qwen3-8B (Alibaba) | ~8B | no disponible en esta ficha | multilingue | Apache-2.0 (segun version) | Alternativa generalista con mejor cobertura multilingüe |
| Llama 3.1 8B Instruct (Meta) | ~8B | 128k (segun model card oficial) | multilingue | Llama Community License | Referencia habitual para instructivos de ~8B |

La comparación cuantitativa de rendimiento no está disponible porque el autor no publica benchmarks. La elección frente a Qwen3-8B o Llama 3.1 8B depende de si se prioriza calidad nativa en turco (ventaja de este modelo por su corpus específico) o cobertura multilingüe y ecosistema de herramientas.

## Limitaciones y advertencias

- Es un trabajo de comunidad no afiliado a TÜBİTAK ni a BİLGEM; no hay garantía de soporte ni mantenimiento.
- Solo se declara turco como idioma; el rendimiento en otros idiomas no está evaluado y probablemente sea inferior.
- Riesgo de alucinación inherente a modelos de ~9B; no se publican evaluaciones de fidelidad ni de tasa de alucinación.
- Sesgos desconocidos: no se documenta análisis de sesgo; el corpus incluye datos sintéticos generados por otros modelos, lo que puede propagar sus sesgos.
- Solo el 4 % del SFT es multiturno, por lo que el rendimiento en conversaciones largas puede degradarse.
- La licencia bilge-community-1.0 impone condiciones específicas (LICENSE, NOTICE y TRADEMARK.md); hay que revisarlas antes de uso comercial. El dataset Apertus tiene condiciones de uso solo para investigación y educación, y el de preguntas de examen no declara licencia.
- Repetition penalty distinto de 1.0 puede alargar respuestas de forma innecesaria y romper tablas, segun el autor; se recomienda temperature=0.6, top_p=0.9 y repetition_penalty=1.0.
- Requiere transformers>=5, lo que puede limitar la compatibilidad con stacks más antiguos.
- No se publican cuantizaciones oficiales; desplegar en GPUs de consumo exige convertir los pesos por cuenta propia.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/merterbak/Mert-Bilge-9B-Instruct-TR
- Modelo base: https://huggingface.co/BILGEM-AI/Bilge-9B-base
- Licencia Bilge: https://bilge.gov.tr/license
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
- Dataset WildChat-4.8M (referenciado para Gökada-Instruct-TR): https://huggingface.co/datasets/allenai/WildChat-4.8M
