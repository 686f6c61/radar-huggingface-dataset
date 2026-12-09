# mabaashar/allam-7b-mental-health-merged

## Resumen

ALLaM-7B Mental Health Merged es un ajuste fino del modelo humain-ai/ALLaM-7B-Instruct-preview, desarrollado por Mohammed Abdullah Ba'ashar (mabaashar), orientado a conversaciones de apoyo en salud mental en árabe dialectal. El modelo parte de la base instructiva de ALLaM, el modelo de lenguaje abierto en árabe impulsado por el grupo Humain de Arabia Saudí, y aplica un entrenamiento supervisado con TRL y Unsloth para adaptar el tono y el registro a contextos terapéuticos.

Con 7.000.559.616 parámetros (aproximadamente 7B) y un repositorio de 14 GB en formato safetensors, es un transformer decoder-only de la familia Llama, lo que permite desplegarlo con el ecosistema estándar de transformers, text-generation-inference y llama.cpp. Su relevancia radica en cubrir un nicho poco atendido: asistencia conversacional en salud mental en árabe dialectal, reduciendo la deriva hacia el árabe estándar moderno (MSA) que sufre la mayoría de modelos entrenados en este idioma.

El autor reporta una alineación del 84,21% con el árabe dialectal y una reducción del "Modern Standard Arabic leakage" al 6,21%, lo que sugiere una mejora sustancial en naturalidad y empatía para contextos terapéuticos. La licencia Apache 2.0 facilita su uso comercial, aunque el modelo es un ajuste comunitario con escasa validación independiente.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer decoder-only (familia Llama, base ALLaM-7B-Instruct-preview) |
| Parametros totales | 7.000.559.616 |
| Parametros activos | no disponible (no es MoE) |
| Longitud de contexto | no disponible (el ejemplo de inferencia usa max_seq_length=128) |
| Tipos de cuantizacion | 4-bit (load_in_4bit en el ejemplo); otras no documentadas |
| Idiomas soportados | en, ar (árabe, con énfasis en dialectal) |
| Licencia | apache-2.0 |
| Formato de pesos | safetensors |

## Arquitectura y entrenamiento

El modelo es un ajuste fino supervisado (SFT) sobre humain-ai/ALLaM-7B-Instruct-preview, un transformer decoder-only de 7B parámetros preentrenado en árabe e inglés. El entrenamiento se realizó con las librerías Unsloth y TRL, optimizadas para fine-tuning eficiente en memoria, lo que permitió ejecutar el proceso en entornos tipo Google Colab o Kaggle con cuantización de 4 bits.

La model card no detalla el volumen de tokens de entrenamiento, la composición exacta del dataset ni si se aplicaron técnicas de RLHF o DPO. El autor sí reporta métricas de evaluación cualitativa: 84,21% de alineación con dialecto árabe y 6,21% de deriva hacia MSA, lo que indica que el corpus de ajuste estaba compuesto predominantemente por diálogos en árabe dialectal con estilo empático. No se documentan innovaciones arquitectónicas adicionales más allá de las heredadas del modelo base.

## Capacidades

- Generación de texto conversacional en árabe dialectal e inglés, con tono empático orientado a contextos de salud mental.
- Razonamiento y respuesta a preguntas sobre bienestar emocional, gestión de emociones y estrategias de afrontamiento.
- Reducción de la deriva hacia árabe estándar moderno, manteniendo registro coloquial natural.
- Soporte de conversaciones multi-turno mediante el formato `User: ... Assistant: ...`.
- Capacidades heredadas del modelo base ALLaM-7B-Instruct (conocimiento general, instrucciones), aunque no validadas específicamente en este ajuste.
- No se documenta soporte de tool calling, function calling, agentes, visión ni audio.

## Casos de uso

- Asistencia conversacional en salud mental en árabe dialectal: el modelo responde a preguntas como "siento ataques de ira, ¿qué hago?" con un registro coloquial y empático, adecuado para chatbots de primera acogida emocional.
- Triaje y orientación inicial en plataformas de bienestar: puede clasificar y responder a consultas de usuarios antes de derivar a profesionales, gracias a su alineación con dialecto y tono terapéutico.
- Investigación en NLP árabe: sirve como baseline para estudiar la reducción del sesgo hacia MSA en modelos conversacionales y evaluar calidad de respuestas empáticas.
- Generación de material educativo sobre gestión emocional en árabe dialectal: redacción de guiones y respuestas de ejemplo para apps de salud mental.
- Prototipado rápido en entornos con recursos limitados: su compatibilidad con Unsloth y cuantización 4-bit permite desplegarlo en GPUs de consumo para pruebas de concepto.
- Chatbots de acompañamiento emocional para comunidades árabes: integrable vía transformers o text-generation-inference en aplicaciones de mensajería con contexto conversacional corto.
- Evaluación comparativa de ajustes finos: útil como referencia en estudios sobre fine-tuning eficiente con TRL y Unsloth en dominios sensibles.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks estandarizados (MMLU, HumanEval, GSM8K) en la información disponible. El autor solo reporta métricas cualitativas internas:

| Metrica | Valor |
|---|---|
| Alineacion con arabe dialectal | 84,21% |
| Deriva hacia arabe estandar moderno (MSA leakage) | 6,21% |

## Requisitos de hardware

- VRAM estimada: ~14 GB en fp16/bf16; ~4-5 GB con cuantización 4-bit.
- GPU recomendadas: A100 40GB o H100 para fp16 sin cuantizar; RTX 4090 (24 GB) suficiente para fp16.
- Cabe en GPU de consumo: sí, en RTX 3090/4090 (fp16) y en GPUs de 8 GB con cuantización 4-bit.
- Opciones de despliegue: transformers, text-generation-inference (TGI), Unsloth, llama.cpp (requiere conversión a GGUF), Ollama (previo GGUF), vLLM (compatible con arquitectura Llama, no verificado).
- Latencia y throughput: no disponibles. El ejemplo del autor usa max_seq_length=128 y max_new_tokens=150, lo que sugiere configuraciones de contexto corto.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Idiomas | Licencia | Enfoque |
|---|---|---|---|---|---|
| mabaashar/allam-7b-mental-health-merged | 7B | no disponible | en, ar | Apache 2.0 | Salud mental en árabe dialectal |
| humain-ai/ALLaM-7B-Instruct-preview | 7B | no disponible | ar, en | no disponible | Instrucciones generales en árabe |
| Jais-13B-chat (Inception/Core42) | 13B | no disponible | ar, en | Apache 2.0 | Chat bilingüe árabe-inglés |
| Mistral-7B-Instruct | 7B | 32k | en | Apache 2.0 | Instrucciones generales (no árabe nativo) |

El ajuste se diferencia de ALLaM base por su especialización en salud mental y dialecto, y de Jais por tamaño menor y foco terapéutico. No hay benchmarks comparativos publicados que permitan una comparación cuantitativa rigurosa.

## Limitaciones y advertencias

- Modelo de ajuste comunitario con escasa validación independiente; las métricas reportadas son del propio autor y no están auditadas.
- Riesgo de alucinación en consejos de salud mental: no debe sustituir a profesionales sanitarios ni usarse como dispositivo médico.
- Sesgos potenciales derivados del corpus de ajuste, no documentados ni evaluados.
- Contexto de entrenamiento no especificado; el ejemplo usa 128 tokens, lo que limita conversaciones largas.
- Idiomas limitados a árabe e inglés; no se garantiza calidad en otros dialectos o registros.
- Licencia Apache 2.0 permite uso comercial, pero el modelo base ALLaM puede tener condiciones adicionales no reflejadas en esta ficha.
- Falta de documentación sobre dataset, hiperparámetros y evaluación de seguridad, lo que dificulta su uso en producción regulada.

## Enlaces

- Hugging Face: https://huggingface.co/mabaashar/allam-7b-mental-health-merged
- Modelo base: https://huggingface.co/humain-ai/ALLaM-7B-Instruct-preview
- Web del autor: https://www.bytsnbytes.com
- Unsloth: https://github.com/unslothai/unsloth
- TRL: https://github.com/huggingface/trl
