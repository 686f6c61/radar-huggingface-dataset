# hledwards33/Pant-4B

## Resumen

Pant-4B es un modelo de lenguaje de 4.205.751.296 parámetros (4,21B) especializado en galés (cymraeg) y construido por el desarrollador independiente hledwards33 sobre `Qwen/Qwen3.5-4B` y `Qwen/Qwen3.5-4B-Base`. Su objetivo es doble: por un lado, mejorar la fluidez, la traducción y el razonamiento en galés sin degradar las capacidades del modelo base en inglés; por otro, servir como motor ligero ejecutable localmente (incluso en smartphone) para herramientas de aprendizaje de idioma como Google's CR Language Teacher.

El modelo parte de la familia Qwen3.5 (arquitectura transformer densa, sin MoE) y se entrena en tres etapas: preentrenamiento continuado con rsLoRA sobre 400M tokens de corpus galés y bilingüe del sector público, fusión de un "chat vector" con el modelo instruct, SFT regularizado con KL y replay, y finalmente calibración de preferencias con DPO. La innovación más destacable es la ampliación quirúrgica del tokenizador: solo dos tokens nuevos, `ŵ` y `ŷ`, alineados antes de adaptar el resto de capas.

Es relevante ahora porque demuestra que con un presupuesto de cómputo muy reducido (70 libras en GPUs H100, L40S y L4 vía Modal) se puede especializar un modelo de 4B en un idioma de bajos recursos y superar al baseline en benchmarks específicos de galés (CymraegBench: 57,84 frente a 52,52), manteniendo licencia Apache 2.0 y pesos en safetensors y GGUF para despliegue local.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer denso (familia Qwen3.5, tag `qwen3_5_text`) |
| Parametros totales | 4.205.751.296 (4,21B) |
| Parametros activos | No aplica (modelo denso, no MoE) |
| Longitud de contexto | No disponible en la informacion proporcionada (el modelo base Qwen3.5-4B soporta contexto largo; se mencionan especialistas SFT de 4k y 16k) |
| Tipos de cuantizacion | GGUF Q8_0 (casi sin perdida) y Q4_K_M (4 bits); pesos BF16 en safetensors |
| Idiomas soportados | Galés (cy) e inglés (en) |
| Licencia | Apache 2.0 |
| Formato de pesos | safetensors, GGUF |

## Arquitectura y entrenamiento

Pant-4B es un transformer denso derivado de Qwen3.5-4B, sin mezcla de expertos. El entrenamiento se estructuro en tres etapas. Primero, un preentrenamiento continuado sobre `Qwen/Qwen3.5-4B-Base` con 400M tokens de corpus galeses y bilingües del sector público (Cofnod y Cynulliad, Llyw Cymru, legislation.gov.uk, memorias de traducción de BydTermCymru y Cardiff University, transcripciones de Bangor, Wikipedia, HPLT2.0, FineWeb-2 y Civil Comments). Antes de adaptar el resto de capas se alinearon dos tokens nuevos del tokenizador (`ŵ` y `ŷ`, que el vocabulario nativo de 248.077 tokens partía en bytes UTF-8) con todas las demás capas congeladas; después se aplicó rsLoRA conjunto. El delta de pesos galeses se fusionó en el modelo instruct con α = 0,625.

La segunda etapa fue un SFT regularizado con pérdida por ejemplo, regularización KL contra una referencia y replay del preentrenamiento continuado, para enseñar registro, respuestas sí/no con eco verbal, parsing de intenciones y traducción de formato largo. La clave fue combinar un especialista práctico de 4k con un especialista de traducción de 16k en lugar de forzar una sola ejecución. La tercera etapa fue DPO con rsLoRA y regularización KL, con un anclaje NLL estilo RPO: se tradujeron 599 ejemplos CC0 de Civil Comments al galés para recalibrar las decisiones binarias y se usaron 600 pares de preferencia únicos que cubren 25 tiempos y paradigmas de persona para la conjugación con eco verbal. El modelo final es una fusión lineal 50/50 de los dos modelos DPO. Todo el entrenamiento y la evaluación se ejecutaron en H100, L40S y L4 con un coste total de 70 libras.

## Capacidades

- Generación de texto y razonamiento en galés e inglés, con mejoras medidas en razonamiento (`Rhesymu`) y galés práctico (`Ymarferol`) sobre el baseline.
- Traducción inglés-galés de alta calidad, especialmente en dominio legislativo y administrativo (BLEU de 46,93 frente a 29,81 del baseline).
- Comprensión y producción de registro formal e informal en galés, incluidas formas de cortesía y conjugación con eco verbal.
- Parsing de intenciones (intent parsing) para asistentes conversacionales.
- Respuestas sí/no calibradas mediante DPO, con tasas de rechazo del 0,00% y de respuestas inválidas del 0,05%.
- Conversación multi-turno (pipeline `conversational`, endpoints compatibles).
- Capacidades heredadas del modelo base Qwen3.5-4B en instrucciones y razonamiento general, aunque no verificadas de forma independiente en esta ficha.
- Soporte de tool calling y function calling: no disponible en la informacion proporcionada.
- Capacidades de visión o audio: no disponible en la informacion proporcionada.
- Modo thinking: la evaluación se hizo con `enable_thinking=False`; el modelo base expone etiquetas think, pero no se documenta su comportamiento en Pant-4B.

## Casos de uso

- Traducción de documentación legislativa y administrativa: el modelo alcanza BLEU 46,93 en el conjunto de legislación de CymraegBench, por lo que es adecuado para traducir textos normativos y materiales del sector público galés con revisión humana posterior.
- Asistente de aprendizaje de galés en el móvil: su tamano de 4,21B y las cuantizaciones GGUF Q4_K_M permiten ejecutarlo localmente en dispositivos de gama alta, sirviendo como motor para aplicaciones tipo CR Language Teacher con conversación y corrección de registro.
- Atención al cliente bilingüe en Gales: puede gestionar conversaciones multi-turno en galés e inglés, incluidas respuestas sí/no calibradas y formulaciones de cortesía, integrado en un backend conversacional compatible con endpoints.
- Parsing de intenciones para asistentes de voz o chat: el entrenamiento incluye el corpus `techiaith/macsen_intent_parsing`, lo que lo hace util para clasificar intenciones de usuario en gales antes de enrutar a servicios.
- Traducción de contenido editorial y memorias de traducción: entrenado con memorias de BydTermCymru y Cardiff University, puede asistir en la localización de material divulgativo y terminología especializada.
- Generación de material didáctico y ejercicios de conjugación: los 600 pares de preferencia sobre 25 tiempos y paradigmas de persona permiten generar ejercicios de verbos galeses con formas correctas.
- Moderación y clasificación de comentarios en gales: el uso de Civil Comments traducidos al galés lo habilita para tareas de análisis de sentimiento y clasificación de toxicidad en ese idioma.
- Despliegue en entornos con recursos limitados: al caber en una sola GPU consumer o en CPU con llama.cpp/Ollama, sirve para prototipos y demos sin infraestructura cloud.

## Benchmarks y rendimiento

Resultados declarados por el autor sobre CymraegBench v0.1 (BangorAI/cymraeg-bench, `--max-cases 100 --seed 1`, BF16, vLLM, temperature=0, `enable_thinking=False`), sin solapamiento con los datos de entrenamiento:

| Modelo | Parametros | Overall | Razonamiento (Rhesymu) | Gales practico (Ymarferol) | BLEU legislacion | Rechazos | Invalidos |
|---|---:|---:|---:|---:|---:|---:|---:|
| Qwen/Qwen3.5-4B (baseline) | 4,21B | 52,52 | 49,14 | 55,89 | 29,81 | 0,00% | 0,10% (2) |
| Pant-4B | 4,21B | 57,84 | 54,01 | 61,67 | 46,93 | 0,00% | 0,05% (1) |

Progresion por etapas de entrenamiento:

| Etapa | Overall | Razonamiento | Gales practico | BLEU |
|---|---:|---:|---:|---:|
| 0. Baseline (Qwen3.5-4B) | 52,52 | 49,14 | 55,89 | 29,81 |
| 1. CPT + fusion de chat vector | 53,90 | 54,57 | 53,22 | 41,60 |
| 2. SFT regularizado | 55,27 | 52,43 | 58,11 | 46,18 |
| 3. Calibracion de preferencias (DPO) | 57,84 | 54,01 | 61,67 | 46,93 |

No se han publicado resultados de MMLU, HumanEval, GSM8K ni otros benchmarks generales en la informacion disponible.

## Requisitos de hardware

- VRAM estimada: en BF16, aproximadamente 8,4 GB solo para pesos (4,21B x 2 bytes), mas overhead de KV cache; en GGUF Q8_0, en torno a 4,5 GB; en Q4_K_M, aproximadamente 2,5-3 GB.
- GPU recomendadas: H100, L40S y L4 fueron las usadas por el autor para entrenamiento y evaluacion; para inferencia, A100 o L40S ofrecen margen amplio con contexto largo.
- GPU consumer: cabe en tarjetas con 8 GB o mas en Q4_K_M (RTX 3060 Ti, RTX 4060, RTX 4070) y en 12-16 GB en Q8_0 o BF16 (RTX 4070 Ti, RTX 4080, RTX 4090).
- Despliegue: llama.cpp y Ollama mediante los GGUF oficiales (Q8_0 y Q4_K_M); vLLM para BF16 en servidor (fue el harness de evaluacion); TGI no documentado.
- Latencia y throughput: no disponibles en la informacion proporcionada; el autor reporta que el objetivo es ejecucion local en smartphone, lo que sugiere viabilidad en CPU con Q4_K_M, pero sin cifras publicadas.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Enfoque | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| Pant-4B | 4,21B | No disponible | Especializado en gales (cy/en) | Apache 2.0 | Hugging Face (safetensors + GGUF) |
| Qwen/Qwen3.5-4B | 4,21B | No disponible | Modelo generalista multilingue | Apache 2.0 | Hugging Face |
| Qwen/Qwen3.5-4B-Base | 4,21B | No disponible | Base para preentrenamiento continuado | Apache 2.0 | Hugging Face |

Frente al baseline Qwen3.5-4B, Pant-4B mejora +5,32 puntos en CymraegBench y +17,12 puntos de BLEU en legislacion, con el mismo tamano y licencia. No se dispone de datos de otros modelos especializados en galés en la informacion proporcionada para una comparacion adicional.

## Limitaciones y advertencias

- Recuerdo geografico y enciclopedico debil: en el suite `welsh-bilingual-placenames` el modelo obtiene un 12,0%, segun reconoce el autor, por haber priorizado el cero solapamiento con CymraegBench frente a la memorizacion.
- Riesgo de alucinacion en nombres propios, toponimos y datos factuales, especialmente en dominios poco representados en el corpus de entrenamiento.
- Sesgos: el corpus incluye Civil Comments y datos del sector publico, lo que puede introducir sesgos de dominio administrativo y de moderacion; no se documenta una evaluacion de sesgos independiente.
- Cobertura limitada a gales e ingles; el comportamiento en otros idiomas no esta evaluado y probablemente degrade las capacidades multilingues del Qwen3.5 base.
- Los benchmarks son declarados por el autor y no estan verificados de forma independiente (`verified: false` en el model-index); la evaluacion se limita a 100 casos por suite con semilla fija.
- Licencia Apache 2.0 permite uso comercial, pero el modelo base Qwen3.5-4B tiene sus propios terminos que deben respetarse.
- El tokenizador ampliado con `ŵ` y `ŷ` puede requerir actualizar el vocabulario en herramientas de inferencia; los GGUF oficiales ya lo incorporan.
- No hay datos publicados sobre tool calling, agentes multi-paso ni modo thinking, por lo que no deben asumirse en produccion sin validacion previa.
- El modelo se creo en diciembre de 2026 y no tiene descargas ni likes, por lo que carece de validacion de la comunidad.

## Enlaces

- Hugging Face: https://huggingface.co/hledwards33/Pant-4B
- Modelo base: https://huggingface.co/Qwen/Qwen3.5-4B
- Modelo base (base): https://huggingface.co/Qwen/Qwen3.5-4B-Base
- Benchmark CymraegBench: https://huggingface.co/datasets/BangorAI/cymraeg-bench
- Dataset Cofnod y Cynulliad: https://huggingface.co/datasets/techiaith/cofnodycynulliad_en-cy
- Dataset Llyw Cymru: https://huggingface.co/datasets/techiaith/llyw-cymru-en-cy-ogl
- Dataset legislation.gov.uk: https://huggingface.co/datasets/techiaith/legislation-gov-uk_en-cy
- Dataset BydTermCymru: https://huggingface.co/datasets/techiaith/bydtermcymru-tm-en-cy
- Dataset Cardiff University TM: https://huggingface.co/datasets/techiaith/cardiff-university-tm-en-cy
- Dataset transcripciones Bangor: https://huggingface.co/datasets/techiaith/banc-trawsgrifiadau-bangor
- Dataset Macsen intent parsing: https://huggingface.co/datasets/techiaith/macsen_intent_parsing
- Dataset Civil Comments: https://huggingface.co/datasets/google/civil_comments
- Dataset FineWeb-2: https://huggingface.co/datasets/HuggingFaceFW/fineweb-2
- Dataset HPLT2.0: https://huggingface.co/datasets/HPLT/HPLT2.0_cleaned
