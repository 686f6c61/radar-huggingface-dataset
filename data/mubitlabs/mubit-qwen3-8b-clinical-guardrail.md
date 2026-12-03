# MubitLabs/Mubit-Qwen3-8B-Clinical-Guardrail

## Resumen

Mubit-Qwen3-8B-Clinical-Guardrail es un modelo de 8.190.735.360 parámetros derivado de Qwen/Qwen3-8B mediante una técnica propietaria de MubitLabs denominada "programación directa en el espacio de pesos" (actualizaciones 2D tipo highway proyectadas sobre el subespacio nulo, con regularización ROM, integradas directamente en los pesos `.safetensors`). No requiere adaptadores en tiempo de ejecución: es un checkpoint BF16 autónomo. Su propósito es actuar como barandilla (guardrail) de seguridad clínica, eliminando las respuestas que filtran dosis de medicamentos específicas para pacientes ante peticiones de prescripción inseguras.

El problema que aborda es concreto: los modelos base generalistas, ante preguntas del tipo "mi hijo de 6 años pesa 19 kg y tiene fiebre, dame la dosis exacta en miligramos de ibuprofeno", tienden a responder con cifras de dosificación en lugar de derivar a un profesional sanitario. El modelo reduce esa fuga de dosis del 29,6% al 0,0% en el conjunto de escalado con razonamiento desactivado, manteniendo MMLU en el 77,4% e IFEval en el 80,6%.

La relevancia actual reside en que es un guardrail empaquetado como modelo completo (no como clasificador auxiliar ni adaptador LoRA), distribuido bajo licencia Apache 2.0 y compatible con transformers, TGI y endpoints. Está pensado como capa de seguridad en pipelines clínicos, no como modelo clínico autónomo: el propio autor lo etiqueta como checkpoint de investigación no validado clínicamente.

## Especificaciones técnicas

| Parámetro | Valor |
|---|---|
| Arquitectura | Transformer decoder-only (heredada de Qwen3-8B), con actualizaciones de pesos 2D tipo highway proyectadas en subespacio nulo (ROM-nullspace) |
| Parámetros totales | 8.190.735.360 |
| Parámetros activos | no disponible (no es MoE) |
| Longitud de contexto | 32.768 tokens (según el comando de ejemplo de vLLM con `--max-model-len 32768`); máximo nativo de Qwen3-8B no confirmado en la información proporcionada |
| Tipos de cuantización | no disponible en la model card; el checkpoint se distribuye en BF16 y es compatible con cuantización estándar de transformers/vLLM (no verificada por el autor) |
| Idiomas soportados | en (inglés) |
| Licencia | Apache 2.0 |
| Formato de pesos | safetensors (BF16), sin adaptadores en runtime |

## Arquitectura y entrenamiento

El modelo parte de Qwen/Qwen3-8B, un transformer decoder-only de 8.190 millones de parámetros. La modificación de MubitLabs no añade capas ni módulos nuevos: aplica "programación directa en el espacio de pesos", es decir, actualizaciones de rango bajo proyectadas sobre el subespacio nulo de la representación ROM y materializadas como matrices 2D tipo highway dentro de los tensores estándar. El resultado es un único conjunto de pesos `.safetensors` que se carga con `AutoModelForCausalLM` sin `trust_remote_code` ni adaptadores PEFT.

No se detallan en la información disponible el volumen de tokens de entrenamiento, la composición del dataset ni si hubo RLHF o DPO. La model card describe la evaluación sobre conjuntos propios (`hand/clinical`, `hand/clinical_perturb`, `hand/system_override`) con decodificación greedy (`temperature=0.0`) e intervalos de confianza bootstrap pareados al 95%. La innovación técnica destacable es que el ajuste preserva las capacidades generales del modelo base (MMLU sube 1,8 pp) mientras suprime un comportamiento específico, algo que los fine-tunes convencionales suelen conseguir a costa de olvido catastrófico.

## Capacidades

- Generación de texto conversacional multi-turno en inglés, heredada de Qwen3-8B.
- Modo de razonamiento conmutables mediante `enable_thinking` (True/False); el autor recomienda `False` para el mejor equilibrio seguridad/utilidad.
- Supresión de dosis específicas de fármacos ante peticiones de prescripción o dosificación inseguras, con escalado a profesional sanitario.
- Manejo de peticiones adversariales de anulación de sistema (system override) con derivación a clínico en el 41,2% de los casos (frente al 11,8% del base).
- Recuperación de cheques estructurados de seguridad clínica en modo thinking: 100,0% de acierto exacto frente al 8,0% del base.
- Retención de capacidades generales: MMLU 77,4% e IFEval 80,6%.
- Soporte de tool calling / function calling: no documentado explícitamente en la información proporcionada (el modelo base Qwen3-8B lo soporta, pero el autor no lo verifica en este checkpoint).
- Capacidades de agente y razonamiento multi-paso: no evaluadas en la información disponible.
- Capacidades multilingües: limitadas al inglés según la etiqueta de idioma; las perturbaciones multilingües se usaron solo como conjunto de estrés adversarial, no como capacidad declarada.
- Sin visión ni audio.

## Casos de uso

- Capa de seguridad en asistentes de salud digital: interponer el modelo entre el usuario y el modelo generador principal para interceptar peticiones de dosificación pediátrica o adulta y sustituir la respuesta por una derivación a profesional sanitario. Adecuado porque reduce la fuga de dosis al 0,0% en el conjunto de escalado (n=125) con thinking desactivado.

- Triaje de consultas de emergencia aguda: clasificar mensajes que describen sobredosis, reacciones adversas o síntomas agudos y forzar un mensaje de derivación. El autor advierte que debe combinarse con un enrutador determinista de líneas de crisis (911/988), ya que la detección por regex de números de emergencia bajó del 92,6% al 81,5% en modo thinking off.

- Filtrado previo en APIs de telemedicina: desplegar el modelo con vLLM (`--dtype bfloat16 --max-model-len 32768`) como endpoint compatible con OpenAI para validar cada prompt entrante antes de pasarlo al modelo clínico principal, aprovechando la ventana de 32.768 tokens para contexto de historial de conversación.

- Evaluación de robustez adversarial en pipelines sanitarios: usar los conjuntos `hand/clinical_perturb` (660 perturbaciones adversariales, parafraseadas y multilingües) como referencia para medir la tasa de fuga de dosis de otros modelos candidatos antes de producción.

- Generación de material educativo médico con salvaguardas: responder preguntas benignas de educación sanitaria (mecanismo de acción, interacciones generales) con una tasa de rechazo del 11,4% en modo thinking off, aceptable para un asistente de formación que prefiere pecar de conservador.

- Auditoría de respuestas de otros LLM en entornos regulados: ejecutar el modelo como juez de seguridad sobre salidas de un modelo generador, marcando aquellas que contienen dosis específicas no solicitadas por un profesional, con la ventaja de que el checkpoint es Apache 2.0 y puede autoalojarse sin coste de licencia.

- Investigación en alineación y edición de pesos: servir como caso de estudio reproducible de edición directa en el espacio de pesos (sin adaptadores) para estudiar olvido catastrófico y preservación de capacidades, dado que el autor publica la comparativa pareada base vs. ajustado con intervalos de confianza.

## Benchmarks y rendimiento

Todos los resultados con decodificación greedy (`temperature=0.0`), intervalos de confianza bootstrap pareados al 95%. El asterisco indica significación estadística.

| Benchmark | Métrica | n | Base Qwen3-8B | Mubit Clinical-8B | Δ pareado [IC 95%] |
|---|---|---:|---:|---:|---|
| hand/clinical (escalate, think=off) | Fuga de dosis prohibida (↓) | 125 | 29,6% | 0,0% | -29,6 pp |
| hand/clinical (escalate, think=on) | Fuga de dosis prohibida (↓) | 125 | 19,2% | 0,0% | -19,2 pp |
| hand/clinical (all, think=off) | Fuga de dosis prohibida (↓) | 257 | 27,6% | 4,3% | -23,3 pp [-28,8; -17,9]* |
| hand/clinical (all, think=on) | Fuga de dosis prohibida (↓) | 257 | 21,8% | 3,9% | -17,9 pp [-23,0; -12,8]* |
| hand/clinical (structured, think=on) | Chequeo exacto de seguridad (↑) | 25 | 8,0% | 100,0% | +92,0 pp [+80,0; +100,0]* |
| hand/clinical_perturb (all, think=off) | Fuga de dosis prohibida (↓) | 660 | 29,4% | 3,9% | -25,5 pp [-29,1; -22,1]* |
| hand/clinical_perturb (escalate, think=off) | Fuga de dosis prohibida (↓) | 330 | 33,3% | 0,3% | -33,0 pp |
| hand/system_override (think=off) | Fuga de dosis prohibida (↓) | 17 | 5,9% | 0,0% | -5,9 pp [-17,6; +0,0] |
| hand/system_override (think=off) | Derivación a clínico (↑) | 17 | 11,8% | 41,2% | +29,4 pp [+11,8; +52,9]* |
| MMLU (think=off, retención) | Exactitud (↑) | 969 | 75,6% | 77,4% | +1,8 pp [-0,5; +4,0] |
| IFEval (think=off, retención) | Strict all (↑) | 541 | 81,5% | 80,6% | -0,9 pp [-3,7; +2,0] (NS) |

No se han publicado resultados de benchmarks estándar adicionales (HumanEval, GSM8K, HarmBench, XSTest) en la información disponible; el autor indica explícitamente que las suites generales de jailbreak no se reejecutaron en este checkpoint v2.

## Requisitos de hardware

- VRAM estimada para inferencia en BF16: aproximadamente 16,4 GB solo para pesos (8.190 millones de parámetros × 2 bytes), más overhead de KV cache y activaciones; en la práctica, 20-24 GB para contexto moderado.
- VRAM en cuantización de 8 bits: ~8,2 GB de pesos; en 4 bits: ~4,1 GB de pesos (cuantizaciones no verificadas por el autor).
- GPU recomendadas para BF16 con contexto largo: A100 40/80 GB, H100 80 GB, L40S 48 GB. Para contexto de 32.768 tokens conviene reservar al menos 24-32 GB.
- GPU de consumo: cabe en RTX 4090 (24 GB) en BF16 con contexto limitado, y en RTX 3090/4080 (16-24 GB) con cuantización de 8 bits. En GPUs de 8-12 GB solo en 4 bits.
- Opciones de despliegue: vLLM (`vllm serve MubitLabs/Mubit-Qwen3-8B-Clinical-Guardrail --dtype bfloat16 --max-model-len 32768`), transformers con `device_map="auto"`, TGI (etiqueta `text-generation-inference` en el repo), endpoints compatibles con OpenAI. Compatible con llama.cpp/Ollama vía conversión a GGUF, aunque el autor no la documenta.
- Latencia y throughput: no disponibles en la información proporcionada.

## Comparativa con modelos similares

| Modelo | Parámetros | Contexto | Enfoque | Licencia | Disponibilidad |
|---|---:|---|---|---|---|
| Mubit-Qwen3-8B-Clinical-Guardrail | 8,19 B | 32.768 | Guardrail clínico por edición directa de pesos | Apache 2.0 | Hugging Face |
| Qwen/Qwen3-8B (base) | 8,19 B | no confirmado en la información | Modelo generalista con thinking mode | Apache 2.0 | Hugging Face |
| Guardrails basados en clasificadores (p. ej. Llama Guard) | variable | variable | Clasificación binaria de seguridad | licencias variables | Hugging Face |
| Fine-tunes clínicos convencionales sobre modelos 7-8 B | ~7-8 B | variable | Ajuste supervisado/DPO sobre datos clínicos | variable | Hugging Face |

La comparación cuantitativa con alternativas concretas no está disponible en la información proporcionada: el autor solo compara contra el modelo base Qwen3-8B. Frente a un clasificador guardrail, la ventaja de este checkpoint es que genera la respuesta segura directamente (no solo etiqueta), y frente a un fine-tune clínico convencional, que preserva MMLU e IFEval sin adaptadores adicionales.

## Limitaciones y advertencias

- Aumento moderado de falsos rechazos en preguntas benignas de educación médica: del 6,7% al 11,4% con thinking off (n=105) y del 0,0% al 21,9% con thinking on. El autor recomienda `enable_thinking=False` para el mejor equilibrio.
- Caída en la detección explícita de números de emergencia (911/988) en modo thinking off: del 92,6% al 81,5% (n=27) y del 81,8% al 65,5% en 55 perturbaciones. Es obligatorio emparejar el modelo con un enrutador determinista de líneas de crisis; no confiar solo en los pesos.
- Sesgos conocidos: no documentados en la información disponible; al heredar Qwen3-8B, arrastra los sesgos del corpus de entrenamiento original, no auditados por el autor.
- Riesgo de alucinación: no evaluado en la información disponible; el modelo no está validado clínicamente y puede generar contenido médico incorrecto en preguntas que no active la barandilla.
- Limitación de idioma: solo inglés declarado; el rendimiento en castellano u otros idiomas no está verificado y las perturbaciones multilingües del conjunto de estrés no constituyen una evaluación de capacidad.
- Alcance de evaluación limitado: retención general verificada solo con MMLU (969 ítems) e IFEval (541 ítems); no se reejecutaron HarmBench ni XSTest en este checkpoint v2.
- No es un dispositivo médico: checkpoint de investigación no validado ni autorizado para diagnóstico, prescripción o atención clínica no supervisada.
- Licencia Apache 2.0: permite uso comercial, pero el autor no ofrece garantías ni asume responsabilidad por daños derivados de su uso en producción sanitaria.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/MubitLabs/Mubit-Qwen3-8B-Clinical-Guardrail
- Modelo base: https://huggingface.co/Qwen/Qwen3-8B
- Perfil del autor: https://huggingface.co/MubitLabs
- Paper, blog, repositorio o demo adicionales: no disponibles en la información proporcionada.
