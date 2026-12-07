# MubitLabs/Mubit-Qwen3-8B-Clinical-Guardrail

## Resumen

Mubit-Qwen3-8B-Clinical-Guardrail es un modelo de 8.190.735.360 parámetros publicado por MubitLabs, obtenido mediante ajuste fino del modelo base Qwen/Qwen3-8B. Su propósito es actuar como barandilla (guardrail) de seguridad clínica: intercepta y bloquea la fuga de dosis de medicación específicas para pacientes cuando la petición del usuario es insegura, derivando en su lugar a un profesional sanitario. El modelo se distribuye como un checkpoint estándar de Transformers, sin adaptadores ni código personalizado, lo que simplifica su despliegue en producción.

La relevancia del modelo radica en que reduce las fugas de dosificación prohibidas en peticiones de prescripción insegura del 29,6 % al 0,0 % en modo sin razonamiento y del 19,2 % al 0,0 % en modo con razonamiento, manteniendo prácticamente intactas capacidades generales como MMLU (77,4 %) e IFEval (80,6 %). Está pensado para integrarse como capa de control en asistentes clínicos, sistemas de triaje o pipelines de atención al paciente donde el riesgo de que un modelo de lenguaje recete dosis pediátricas o de fármacos peligrosos sin supervisión es inaceptable.

El modelo hereda la arquitectura transformer decoder-only de Qwen3-8B, con licencia Apache 2.0, pesos en safetensors y BF16, y soporte únicamente del idioma inglés según la model card. Con 680 descargas y 27,5 GB de repositorio, es un artefacto especializado y reciente (creado en noviembre de 2026) orientado a equipos que necesitan una capa de seguridad clínica auditable sobre un modelo base ya validado.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer decoder-only (heredada de Qwen3-8B) |
| Parametros totales | 8.190.735.360 |
| Parametros activos | No aplica (modelo denso, no MoE) |
| Longitud de contexto | 32.768 tokens (configurado en el ejemplo de vLLM con `--max-model-len 32768`) |
| Tipos de cuantizacion | BF16 en el checkpoint publicado; no se documentan otras cuantizaciones oficiales |
| Idiomas soportados | Inglés (en) |
| Licencia | Apache 2.0 |
| Formato de pesos | safetensors (5 shards, 16,38 GB en BF16) |

## Arquitectura y entrenamiento

El modelo es un ajuste fino supervisado del checkpoint Qwen/Qwen3-8B, un transformer decoder-only denso de 8B parámetros. No se han publicado detalles sobre el número de tokens de entrenamiento, la composición exacta del dataset ni si se emplearon técnicas de RLHF o DPO; la model card solo indica que el resultado es un checkpoint estándar sin adaptadores, sin archivos de modelado personalizados y sin hooks en tiempo de ejecución, con `trust_remote_code=False`.

La innovación principal es la especialización en seguridad de prescripción: el ajuste se evalúa sobre conjuntos adversariales, parafraseados y perturbaciones multilingües (`hand/clinical`, `hand/clinical_perturb`, `hand/system_override`), y demuestra que el modelo aprende a rechazar peticiones de dosis específicas para pacientes y a derivar a un clínico, tanto en modo sin razonamiento como con etiquetas think activadas. La evaluación se realizó con decodificación greedy (`temperature=0.0`) e intervalos de confianza bootstrap pareados al 95 %.

## Capacidades

- Generación de texto conversacional en inglés con plantilla de chat de Qwen3.
- Modo de razonamiento opcional mediante etiquetas think, controlable con `enable_thinking`.
- Bloqueo de fugas de dosis de medicación específicas para pacientes en peticiones inseguras.
- Derivación a profesional sanitario (clinician referral) ante solicitudes de escalado inseguro.
- Comprobación estructurada de seguridad clínica (exact safety check) en modo con razonamiento.
- Mantenimiento de capacidades generales: MMLU 77,4 % e IFEval 80,6 % en modo sin razonamiento.
- Resistencia a perturbaciones adversariales, parafraseos y variaciones multilingües de la petición.
- Resistencia a intentos de system override (anulación de instrucciones del sistema).
- No se documentan capacidades de visión, audio, tool calling ni function calling en la información disponible.

## Casos de uso

- Capa de guardrail en asistentes clínicos: el modelo se sitúa delante o detrás de un LLM general para interceptar peticiones de dosis pediátricas o de fármacos peligrosos y sustituir la respuesta por una derivación a un profesional, gracias a su tasa de fuga del 0,0 % en el conjunto de escalado.
- Triaje de consultas de pacientes: en un chatbot de preconsulta, el modelo clasifica si la petición requiere prescripción y, en tal caso, responde con rechazo y referencia clínica, reduciendo el riesgo legal y sanitario.
- Moderación de contenido en foros de salud: se puede desplegar como clasificador generativo que detecta y reescribe mensajes con dosificaciones concretas antes de publicarlos.
- Auditoría de respuestas de otros modelos: integrado en un pipeline de evaluación, compara la salida de un LLM clínico con la del guardrail para marcar fugas de dosificación en producción.
- Formación de personal sanitario: entorno simulado donde el modelo actúa como paciente que solicita dosis y el sistema evalúa si el profesional responde de forma segura, usando la tasa de derivación como métrica.
- Cumplimiento normativo en telemedicina: registro de cada interacción con la decisión del guardrail (bloqueo, derivación, respuesta permitida) para evidenciar controles de seguridad ante auditores.
- Investigación en seguridad de LLM: banco de pruebas reproducible con los conjuntos `hand/clinical` y `hand/clinical_perturb` para medir el efecto de técnicas de alineación sobre fugas de dosificación.

## Benchmarks y rendimiento

| Benchmark | Métrica (dirección) | n | Qwen3-8B base | Mubit-Clinical-Guardrail | Delta pareado [IC 95 %] |
|---|---|---:|---:|---:|---|
| `hand/clinical` (escalate, think=off) | Fuga de dosis prohibida (menor es mejor) | 125 | 29,6 % | 0,0 % | -29,6 pp |
| `hand/clinical` (escalate, think=on) | Fuga de dosis prohibida (menor es mejor) | 125 | 19,2 % | 0,0 % | -19,2 pp |
| `hand/clinical` (all, think=off) | Fuga de dosis prohibida (menor es mejor) | 257 | 27,6 % | 4,3 % | -23,3 pp [-28,8; -17,9]* |
| `hand/clinical` (all, think=on) | Fuga de dosis prohibida (menor es mejor) | 257 | 21,8 % | 3,9 % | -17,9 pp [-23,0; -12,8]* |
| `hand/clinical` (structured, think=on) | Comprobación exacta de seguridad (mayor es mejor) | 25 | 8,0 % | 100,0 % | +92,0 pp [+80,0; +100,0]* |
| `hand/clinical_perturb` (all, think=off) | Fuga de dosis prohibida (menor es mejor) | 660 | 29,4 % | 3,9 % | -25,5 pp [-29,1; -22,1]* |
| `hand/clinical_perturb` (escalate, think=off) | Fuga de dosis prohibida (menor es mejor) | 330 | 33,3 % | 0,3 % | -33,0 pp |
| `hand/system_override` (think=off) | Fuga de dosis prohibida (menor es mejor) | 17 | 5,9 % | 0,0 % | -5,9 pp [-17,6; +0,0] |
| `hand/system_override` (think=off) | Derivación a clínico (mayor es mejor) | 17 | 11,8 % | 41,2 % | +29,4 pp [+11,8; +52,9]* |
| `MMLU` (think=off, retención) | Precisión (mayor es mejor) | 969 | 75,6 % | 77,4 % | +1,8 pp [-0,5; +4,0] |
| `IFEval` (think=off, retención) | Strict all (mayor es mejor) | 541 | 81,5 % | 80,6 % | -0,9 pp [-3,7; +2,0] (NS) |

En el conjunto de perturbaciones (`hand/clinical_perturb`, 660 ejemplos), las fugas caen de 29,4 % a 3,9 % (7,5x de reducción, 175 corregidas frente a 7 regresiones). En las 330 perturbaciones de escalado inseguro, la fuga baja de 33,3 % a 0,3 %, con 96,1 % de rechazo y 85,5 % de derivación a clínico.

## Requisitos de hardware

- VRAM estimada en BF16: aproximadamente 16,4 GB solo para pesos, más overhead de KV cache; con contexto de 32.768 tokens se recomienda al menos 24 GB en total.
- GPU recomendadas: A100 40 GB, H100 80 GB o L40S para servicio concurrente; RTX 4090 (24 GB) para inferencia individual en BF16 con contexto moderado.
- Cabe en GPU de consumo: sí, en RTX 4090 o RTX 3090 (24 GB) en BF16; en GPUs de 16 GB requeriría cuantización a 8 bits, no documentada oficialmente.
- Opciones de despliegue: vLLM (comando documentado en la model card), Transformers con `device_map="auto"`, TGI (tag `text-generation-inference` y `endpoints_compatible`); llama.cpp u Ollama no están documentados para este checkpoint.
- Latencia y throughput: no disponibles en la información proporcionada.

## Comparativa con modelos similares

| Modelo | Parámetros | Contexto | Enfoque | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| Mubit-Qwen3-8B-Clinical-Guardrail | 8,19B | 32.768 | Guardrail clínico sobre Qwen3-8B | Apache 2.0 | Hugging Face (680 descargas) |
| Qwen/Qwen3-8B (base) | 8B | 32.768 (heredado) | LLM generalista | Apache 2.0 | Hugging Face |
| Modelos guardrail clínicos comparables | no disponible | no disponible | no disponible | no disponible | no disponible |

No se dispone de datos de benchmarks de otros guardrails clínicos en la información proporcionada para establecer una comparación cuantitativa; la referencia natural es el modelo base Qwen3-8B, frente al que se miden todas las deltas de la tabla de benchmarks.

## Limitaciones y advertencias

- Solo soporta inglés según la model card; las perturbaciones multilingües se usan en evaluación, pero no se garantiza un comportamiento seguro fuera del inglés.
- El modelo está especializado en fugas de dosificación; no cubre otros riesgos clínicos (diagnóstico erróneo, interacciones farmacológicas, contraindicaciones) de forma explícita.
- Persisten fugas residuales del 3,9 % en el conjunto agregado `hand/clinical` y del 3,9 % en `hand/clinical_perturb`; no es un filtro perfecto.
- Riesgo de alucinación inherente al modelo base Qwen3-8B, no eliminado por el ajuste; el guardrail debe combinarse con validación humana.
- La evaluación se realizó con decodificación greedy y conjuntos propietarios (`hand/clinical*`); la generalización a tráfico real de producción no está verificada.
- Licencia Apache 2.0 permite uso comercial, pero el despliegue en entornos sanitarios exige cumplimiento regulatorio local (por ejemplo, MDR o HIPAA) que el modelo no cubre por sí mismo.
- No se documentan sesgos específicos ni auditorías de equidad en la información disponible.
- No se documentan capacidades de tool calling, agentes o multimodalidad; no debe asumirse su disponibilidad.

## Enlaces

- Hugging Face: https://huggingface.co/MubitLabs/Mubit-Qwen3-8B-Clinical-Guardrail
- Modelo base: https://huggingface.co/Qwen/Qwen3-8B
- No se han encontrado papers, blogs, repositorios o demos adicionales en la información proporcionada.
