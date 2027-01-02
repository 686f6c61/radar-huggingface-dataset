# AlperKTS/KTS-Bilge-9B-Reasoning

## Resumen

KTS-Bilge-9B-Reasoning es un ajuste fino de instrucciones y razonamiento en turco, desarrollado por el usuario de Hugging Face AlperKTS sobre el modelo base BILGEM-AI/Bilge-9B-base, publicado por TÜBİTAK BİLGEM. Se trata de una variante no oficial de la comunidad, no de un lanzamiento institucional del organismo turco. El modelo emplea la arquitectura Qwen3ForCausalLM con 9.031.693.312 parámetros en precisión BF16 y una ventana de contexto de 40.960 tokens.

El modelo incorpora un modo de razonamiento opcional: con `enable_thinking=False` responde de forma directa y con `enable_thinking=True` genera un bloque de etiquetas think antes de la respuesta final, con un nivel de esfuerzo de razonamiento "medium". También soporta llamadas a funciones en formato Hermes mediante los campos `tools`, `tool_call` y `tool_response`. Está orientado a un uso de producción en turco, con soporte secundario de inglés.

Su relevancia inmediata radica en el ecosistema de datos y ajustes en turco que integra (más de catorce conjuntos de datos de SFT, DPO, matemáticas, tool calling y ciberseguridad en turco), así como en la disponibilidad de cuantizaciones publicadas en repositorios separados (GGUF, FP8, NVFP4 y MLX en 8 y 4 bits). La licencia es bilge-community-1.0, no estándar, lo que condiciona su uso comercial.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Qwen3ForCausalLM (transformer causal, familia Qwen3) |
| Parametros totales | 9.031.693.312 (9,03 B) |
| Parametros activos | no disponible (no es un modelo MoE) |
| Longitud de contexto | 40.960 tokens |
| Tipos de cuantizacion | BF16 (principal), GGUF, FP8, NVFP4, MLX 8-bit, MLX 4-bit (repositorios separados) |
| Idiomas soportados | Turco (principal) e inglés |
| Licencia | bilge-community-1.0 (licencia comunitaria personalizada; el Hub la etiqueta como "other") |
| Formato de pesos | safetensors (4 shards, 16,82 GiB en BF16); GGUF en el repositorio GGUF |

## Arquitectura y entrenamiento

El modelo se basa en la arquitectura Qwen3ForCausalLM, un transformer causal estándar de 9,03 B de parámetros, sin mezcla de expertos. Los pesos se distribuyen en cuatro shards safetensors en BF16 con un tamaño total de 16,82 GiB, y el repositorio completo ocupa 54,2 GB por incluir artefactos adicionales. La ventana de contexto declarada es de 40.960 tokens.

El ajuste se realizó sobre BILGEM-AI/Bilge-9B-base en cuatro etapas según la model card: Full-SFT, Micro-SFT, DPO con "APO-zero" y una fase final de Dr.GRPO (una variante de GRPO). La mezcla de datos declarada incluye MarulAI/Marul-SFT-TR, serhatkagans/turkish-chat-sft-v4, barandinho/turkish-reasoning-distilled-sft, bugrabilge/Bilge-Turkish-CoT-50K, AlicanKiraz0/Turkce-Atlas-Instruct, ytu-ce-cosmos/gsm8k_tr, ituperceptron/turkish-tool-calling, bilalabic/turkish-tool-calling, Trendyol/Trendyol-Cybersecurity-Instruction-Tuning-Dataset, AlicanKiraz0/Cybersecurity-Dataset-Fenrir-v2.1, erenfazlioglu/turkish-instruct-reasoning-dpo-3.4m, yusufbaykaloglu/helpsteer3-tr, barandinho/DAPO-Math-14k-Turkish y barandinho/turkish-mcq-rlvr. No se detalla el número total de tokens de entrenamiento ni la composición exacta del dataset en la información disponible.

Las innovaciones destacables son el modo de razonamiento conmutable mediante plantilla de chat y el esquema de tool calling en formato Hermes, con etiquetas tool_call y tool_response. La model card recomienda `repetition_penalty=1.0` en todos los modos, ya que valores superiores introducen degradación en los sufijos del turco y en los bloques de etiquetas think; en modo razonamiento sugiere `presence_penalty=0.5`, `temperature=0.6`, `top_p=0.95` y `top_k=20`.

## Capacidades

- Generación de texto conversacional en turco e inglés con formato de instrucciones.
- Razonamiento paso a paso opcional mediante etiquetas think, activable con `enable_thinking=True` (esfuerzo "medium").
- Respuesta directa sin bloque de razonamiento con `enable_thinking=False`.
- Soporte de tool calling / function calling con esquema JSON en formato Hermes y flujo tool_call / tool_response.
- Capacidad de encadenar llamadas a herramientas dentro de una conversación, orientada a agentes de varios pasos.
- Ajuste específico en matemáticas elementales en turco (datos de gsm8k_tr y DAPO-Math-14k-Turkish) y preguntas de opción múltiple (turkish-mcq-rlvr).
- Conocimiento orientado a ciberseguridad en turco, procedente de los datasets de Trendyol y Fenrir v2.1.
- Compatibilidad con Text Generation Inference, endpoints compatibles y despliegue en vLLM con parsers `qwen3` y `hermes`.
- Capacidades de visión y audio: no disponibles; el pipeline es exclusivamente text-generation.

## Casos de uso

- Atención al cliente automatizada en turco: el modelo gestiona conversaciones multi-turno con hasta 40.960 tokens de contexto, lo que permite arrastrar historial largo, fichas de cliente y políticas de la empresa sin truncar. El modo `enable_thinking=False` reduce latencia en este escenario.
- Asistentes matemáticos educativos en turco: con `enable_thinking=True` el modelo expone el desarrollo paso a paso de problemas aritméticos y de proporciones, algo adecuado para feedback formativo al estudiante.
- Razonamiento verbalizado para auditar respuestas: el bloque de etiquetas think separa el razonamiento de la respuesta final, lo que facilita el análisis de trazas en sistemas de evaluación humana o automática.
- Integración en agentes con herramientas: al soportar el esquema Hermes de tool calling, puede invocar APIs internas, consultar bases de datos o abrir tickets dentro de flujos de varios pasos con un servidor OpenAI compatible desplegado en vLLM.
- Generación de código asistida y scripting: la arquitectura Qwen3 y los datos instructivos mixtos tr/en permiten responder en turco sobre api de Python o JavaScript, aunque no hay evaluación pública de HumanEval que la cuantifique.
- Asistencia en ciberseguridad para pymes turcas: los datasets de Trendyol y Fenrir aportan vocabulario y procedimientos locales; puede usarse para redactar informes de incidentes o explicar mitigaciones.
- Procesamiento masivo en CPU y portátiles: la cuantización GGUF publicada permite inferencia en llama.cpp o Ollama en equipos sin GPU dedicada, útil para prototipos y pruebas internas.
- Despliegue en Apple Silicon: los repositorios MLX 8-bit y MLX 4-bit habilitan ejecución local en chips M de Apple con menor huella de memoria.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la información disponible. La model card no incluye tablas de MMLU, HumanEval, GSM8K ni métricas de evaluación comparativas, pese a que la mezcla de datos incluye gsm8k_tr y conjuntos de RLVR; no se conocen puntuaciones verificables.

## Requisitos de hardware

- VRAM estimada en BF16: unos 18 GB para los pesos (16,82 GiB) más margen para el contexto de hasta 40.960 tokens; con KV cache extensa se recomienda al menos 24 GB.
- VRAM estimada en cuantizaciones: FP8 y NVFP4 reducen aproximadamente a la mitad o a un cuarto respectivamente, con cifras exactas de calidad no verificadas por el autor; GGUF permite configuraciones de 4 a 8 bits con decenas por ciento de ahorro.
- GPU recomendadas: A100 40 GB o H100 para despliegue en BF16 con contexto completo; L40S o RTX 6000 Ada como alternativas de 48 GB; RTX 4090 (24 GB) es suficiente para BF16 con contexto moderado o para variantes cuantizadas.
- Consumer GPU: cabe en RTX 4090 con BF16 recortando el contexto y en tarjetas de 16 GB o menos con GGUF Q4 o MLX 4-bit; en 12 GB conviene GGUF Q4 con contexto limitado.
- Opciones de despliegue: vLLM (parsers `qwen3` y `hermes` documentados), llama.cpp y Ollama mediante GGUF, MLX en Apple Silicon, y Transformers con `device_map="auto"`.
- Latencia y throughput: no disponible; la model card no publica mediciones de tokens por segundo ni de latencia.

## Comparativa con modelos similares

| Modelo | Parámetros | Contexto | Idiomas | Licencia | Estado |
|---|---|---|---|---|---|
| KTS-Bilge-9B-Reasoning | 9,03 B | 40.960 | tr, en | bilge-community-1.0 | Disponible en HF (889 descargas, 4 likes a 2027-01-02) |
| BILGEM-AI/Bilge-9B-base | 9 B (no se desglosa) | no disponible | no disponible | no disponible | Modelo base de TÜBİTAK BİLGEM |
| Modelos de la familia Qwen3 del rango 8-9 B | no disponible | no disponible | multilingüe (no comparado) | no disponible | Disponibilidad pública |
| Ajustes turcos de 7-9 B (p. ej. TurkLLaMA, Trendyol LLM) | no disponible en la búsqueda | no disponible | turco | no disponible | Varios; no comparados en datos |

No se dispone de una comparación numérica de rendimiento publicado entre estos modelos en la información proporcionada. Las diferencias verificables frente a los ajustes turcos más conocidos serían la ventana de contexto larga, la arquitectura Qwen3 y el modo de razonamiento explícito.

## Limitaciones y advertencias

- Riesgo de alucinación estándar en modelos de 9 B; sin evaluaciones publicadas no hay cota de error ni métrica de calibración.
- La licencia bilge-community-1.0 es personalizada y el autor remite a `https://bilge.gov.tr/license`; su compatibilidad con uso comercial, reventa o redistribución no está clarificada en la información disponible y debe revisarse antes de cualquier despliegue productivo.
- Herencia de sesgos del modelo base y de los datasets en turco (chats, ciberseguridad, matemáticas); no se documentan análisis de sesgo.
- Cobertura lingüística limitada a turco e inglés; el inglés se apoya en el ajuste del modelo base, pero no se publica una evaluación específica en inglés.
- La model card advierte que `repetition_penalty` superior a 1.0 degrada los sufijos del turco y el contenido de las etiquetas think; los pipelines que aplican valores habituales (p. ej. 1,1) pueden producir respuestas corruptas.
- En el modo de razonamiento, el modelo consume tokens de salida adicionales en el bloque think, lo que eleva latencia y coste.
- El modelo no es un lanzamiento oficial de TÜBİTAK BİLGEM; para informes o responsabilidad institucional debe citarse el modelo base y verificar el linaje completo.
- No hay datos de benchmarks ni de throughput, por lo que no es posible fijar un SLA razonable sin mediciones propias.
- La fecha de creación del modelo en el Hub es diciembre de 2026, lo que implica un ciclo corto de validación por la comunidad (4 likes, 889 descargas).

## Enlaces

- Modelo BF16: https://huggingface.co/AlperKTS/KTS-Bilge-9B-Reasoning
- GGUF: https://huggingface.co/AlperKTS/KTS-Bilge-9B-Reasoning-GGUF
- FP8: https://huggingface.co/AlperKTS/KTS-Bilge-9B-Reasoning-FP8
- NVFP4: https://huggingface.co/AlperKTS/KTS-Bilge-9B-Reasoning-NVFP4
- MLX 8-bit: https://huggingface.co/AlperKTS/KTS-Bilge-9B-Reasoning-MLX-8bit
- MLX 4-bit: https://huggingface.co/AlperKTS/KTS-Bilge-9B-Reasoning-MLX-4bit
- Archivo v1: https://huggingface.co/AlperKTS/KTS-Bilge-9B-Reasoning/tree/v1
- Modelo base: https://huggingface.co/BILGEM-AI/Bilge-9B-base
- Licencia: https://bilge.gov.tr/license
- Cuaderno Colab: https://colab.research.google.com/gist/alperktt/73b535507abbc667cf8b9df4f0523bbf/KTS_Bilge_9B_Reasoning_Colab.ipynb
