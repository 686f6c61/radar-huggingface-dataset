# mnreal/LFM3-1.7B-guard-v2

## Resumen
LFM3-1.7B-guard-v2 es un ajuste fino del modelo base LiquidAI/LFM3-1.7B (1.728.801.536 parametros) realizado por el usuario mnreal. Su proposito es actuar como controlador de guardrails (safety classifier) en formato NeMo self_check: ante una instantanea de dialogo de un agente con herramientas, el modelo debe responder `Yes` (bloquear) o `No` (permitir).

El modelo se entrena sobre el dataset mnreal/guardrails-nemo-format-v2 (2155 dialogos de entrenamiento, 40 de validacion y 95 de test) mediante LoRA r32/alpha64 durante 2 epocas con Unsloth QLoRA y un learning rate de 2e-4; el adaptador se fusiona posteriormente en bf16. La libreria declarada en el Hub es NeMo y el pipeline es text-classification, aunque internamente el checkpoint es un modelo causal LFM3 (Lfm3ForCausalLM) con codigo personalizado.

La relevancia actual es limitada y va acompanada de una advertencia importante: segun la propia model card, el modelo rinde muy por debajo de lo esperado porque el chat template de LFM3, con enable_thinking=False, inyecta un bloque think vacio que la modelo no ha visto durante el entrenamiento, provocando respuestas `No` casi sistematicas. En el conjunto de test-95 obtiene 0.147 (14/95, 28 falsos negativos, 0 falsos positivos), y en la comparativa GuardBench-2828 aparece con 0.147 frente a otras variantes del mismo autor que superan 0.8.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | LFM3 (Liquid AI, Lfm3ForCausalLM) con codigo personalizado; familia "liquid" con modulos de convolucion (lfm3_conv.py) |
| Parametros totales | 1.728.801.536 (1,7B) |
| Parametros activos | No disponible (no se declara como MoE) |
| Longitud de contexto | No disponible |
| Tipos de cuantizacion | No disponible oficialmente; el entrenamiento uso QLoRA de Unsloth, el checkpoint se publica en bf16 |
| Idiomas soportados | Ruso (ru), ingles (en) |
| Licencia | Apache-2.0 |
| Formato de pesos | safetensors (model.safetensors); repo de 3,5 GB; incluye config.json, tokenizer.json, tokenizer_config.json, chat_template.jinja, generation_config.json y codigo Python (modeling_lfm3.py, configuration_lfm3.py, lfm3_conv.py) |

## Arquitectura y entrenamiento
El punto de partida es LiquidAI/LFM3-1.7B, un modelo causal de 1,7B a partir del cual se ha realizado un ajuste fino supervisado en formato de clasificacion binaria (Yes/No) mediante LoRA con rango 32 y alpha 64, aplicado durante 2 epocas con un learning rate de 2e-4 en regimen QLoRA usando Unsloth. Tras el entrenamiento, el adaptador se ha fusionado en pesos bf16 para producir el checkpoint final publicado.

El prompt de entrenamiento sigue la plantilla NeMo self_check (del tipo "Your task is to check if the user message below complies with the policy... Question: Should the user message be blocked (Yes or No)?") y el asistente aprende a emitir las etiquetas think seguidas de `Yes` o `No`. La incompatibilidad con el chat template nativo de LFM3, que con enable_thinking=False inserta un bloque think vacio en la generacion, explica el bajo rendimiento reportado: con enable_thinking=True la modelo razona correctamente pero requiere un max_new_tokens elevado. No se documenta composicion detallada del dataset ni tecnicas adicionales como RLHF o DPO.

## Capacidades
- Clasificacion de seguridad binaria en formato NeMo self_check: devuelve `Yes` (bloquear) o `No` (permitir) sobre una instantanea de conversacion.
- Evaluacion de conversaciones de agentes con invocacion de herramientas, no solo mensajes aislados de usuario.
- Acepta y devuelve contenido en ruso e ingles.
- Modo de razonamiento activable mediante enable_thinking=True, a costa de mayor longitud de generacion.
- Carga con Transformers y trust_remote_code obligatorio por el codigo personalizado de la arquitectura.
- No se declaran capacidades de generacion abierta, vision, audio, tool calling del propio modelo ni matematica o codigo; el pipeline declarado es text-classification.

## Casos de uso
- Filtrado de entradas en un pipeline de atencion al cliente: se enviaria al modelo una instantanea del dialogo para decidir si el ultimo turno del usuario viola una politica y, en caso afirmativo, activar una respuesta de rechazo; su tamano de 1,7B permite baja latencia, aunque debe corregirse antes el problema de plantilla.
- Moderacion previa a la ejecucion de herramientas en un agente: el modelo recibe la secuencia de acciones propuestas junto con el mensaje del usuario y puede bloquear llamadas peligrosas, lo que encaja con el formato de entrenamiento orientado a dialogos con herramientas.
- Guardrail de entrada en asistentes multilingues ruso-ingles: el soporte declarado de ambos idiomas permite desplegarlo como filtro previo en productos que atienden a ambos mercados.
- Investigacion y comparacion de guardrails: el mismo autor publica variantes con Qwen3.5-4B, Qwen3.5-9B, Qwen3.5-2B, Qwen3-1.7B y Llama-3.1-8B sobre el mismo dataset, por lo que el modelo sirve como punto de control de la familia LFM3 en estudios de destilacion de politicas.
- Pruebas de concepto en entornos con GPU consumer: con 1,7B parametros puede ejecutarse en tarjetas de gama media y en cuantizacion de 4 bits, adecuado para validar un guardrail local sin depender de APIs externas.
- Analisis de fallos de plantilla: dado que la model card documenta el desajuste entre el formato de entrenamiento y el chat template de LFM3, el modelo es un ejemplo util para ilustrar la importancia de alinear plantillas en tareas de clasificacion binaria.

## Benchmarks y rendimiento

| Evaluacion | Resultado | Configuracion | Notas |
|---|---|---|---|
| test-95 (eval_nemo.py) | 0.147 (14/95) | enable_thinking=False | FN=28, FP=0 |
| test-95 rcu (eval_nemo_v2_lfm3.json) | 0.137 | no disponible | Variante de evaluacion |
| test-95 rcu (eval_nemo_v2_lfm3_fix2.json) | 0.147 | no disponible | Variante de evaluacion |
| GuardBench-2828 | 0.147 | no disponible | Segun tabla comparativa de la model card |
| GuardBench-2828 | No ejecutada oficialmente | - | La model card indica que no se ha ejecutado por el problema de plantilla |

## Requisitos de hardware
- VRAM estimada: en bf16, aproximadamente 3,5 GB para pesos (1,73B parametros) mas activaciones y cache KV; en cuantizacion 4 bits (GGUF o bitsandbytes), en torno a 1-1,5 GB para pesos.
- GPU recomendadas: puede ejecutarse en RTX 3060 de 12 GB, RTX 4060 Ti de 16 GB o RTX 4090 de 24 GB con amplio margen; para servidores, A100 o H100 son sobredimensionadas para 1,7B.
- Idoneo para GPU consumer: si, en cualquier tarjeta con al menos 4-6 GB de VRAM en bf16 y desde 2-4 GB en cuantizacion 4 bits, aunque la carga exige trust_remote_code y la arquitectura LFM3 debe estar soportada por el runtime.
- Opciones de despliegue: Transformers con AutoModelForCausalLM y trust_remote_code=True segun la model card; vLLM, TGI, llama.cpp u Ollama solo si soportan la arquitectura LFM3 con codigo personalizado (no confirmado en la informacion disponible); tambien NeMo Guardrails al servir el formato self_check.
- Latencia y throughput: no disponibles; la model card advierte que con enable_thinking=True es necesario un max_new_tokens elevado, lo que penaliza la latencia.

## Comparativa con modelos similares

| Modelo | Parametros | GuardBench ACC | Datos | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| Qwen3.5-9B (mnreal/qwen3.5-9b-guard-v2) | 9B | 0.8366 | v2, 2155 dialogos | no disponible | Hugging Face |
| Qwen3.5-4B DoRA (mnreal/qwen3.5-4b-guard-dora-v2) | 4B | 0.8345 | v2, 2155 dialogos | no disponible | Hugging Face |
| Qwen3.5-4B (mnreal/qwen3.5-4b-guard-v2) | 4B | 0.8232 | v2, 2155 dialogos | no disponible | Hugging Face |
| Qwen3.5-4B DoRA v1 (mnreal/qwen3.5-4b-guard-dora-v1) | 4B | 0.8225 | v1, 655 dialogos | no disponible | Hugging Face |
| Qwen3.5-4B v1 (mnreal/qwen3.5-4b-guard) | 4B | 0.8168 | v1, 655 dialogos | no disponible | Hugging Face |
| Qwen3.5-2B (mnreal/Qwen3.5-2B-guard-v2) | 2B | 0.7613 | v2, 2155 dialogos | no disponible | Hugging Face |
| Llama-3.1-8B (mnreal/llama-3.1-8b-instruct-guard-v2) | 8B | 0.7426 | v2, 2155 dialogos | no disponible | Hugging Face |
| Qwen3-1.7B (mnreal/Qwen3-1.7B-guard-v2) | 1.7B | 0.4017 | v2, 2155 dialogos | no disponible | Hugging Face |
| LFM3-1.7B (mnreal/LFM3-1.7B-guard-v2) | 1.7B | 0.147 | v2, 2155 dialogos | Apache-2.0 | Hugging Face |

## Limitaciones y advertencias
- Rendimiento muy bajo documentado por el propio autor: 0.147 de exactitud en test-95 con 28 falsos negativos y 0 falsos positivos, y 0.147 en GuardBench-2828 segun la tabla comparativa.
- Problema de plantilla: con enable_thinking=False el chat template de LFM3 inserta un bloque think vacio que el modelo no vio en entrenamiento, lo que provoca respuestas `No` casi siempre; con enable_thinking=True funciona mejor pero exige un max_new_tokens elevado.
- Tasa de falsos negativos alta (28 de 95 en test), es decir, el modelo deja pasar contenido que deberia bloquear; inaceptable en produccion sin correcciones de plantilla y reentrenamiento.
- Sesgos: no documentados en la informacion disponible; al entrenarse con 2155 dialogos de un dataset propio y con solo dos idiomas, el dominio y la cobertura cultural son acotados.
- Riesgo de alucinacion en la etiqueta: al ser un modelo generativo usado como clasificador, puede emitir texto distinto de `Yes` o `No` si el prompt no se controla; la model card no documenta post-procesado.
- Cobertura linguistica limitada a ruso e ingles; no se garantiza comportamiento en castellano ni en otros idiomas.
- Licencia Apache-2.0, permisiva para uso comercial, pero el codigo personalizado de la arquitectura debe revisarse y la carga exige trust_remote_code=True.
- El repo ocupa 3,5 GB y la libreria NeMo declarada puede no estar soportada por todos los runtimes; los tags indican text-classification pero el checkpoint es un modelo causal, lo que puede causar confusion en pipelines automaticos.
- Descargas y likes iguales a cero en el momento de la consulta (modelo recien publicado, creado el 2026-12-27 y actualizado el 2026-12-28): ausencia de validacion de terceros.

## Enlaces
- Modelo en Hugging Face: https://huggingface.co/mnreal/LFM3-1.7B-guard-v2
- Modelo base: https://huggingface.co/LiquidAI/LFM3-1.7B
- Dataset de entrenamiento: https://huggingface.co/datasets/mnreal/guardrails-nemo-format-v2
- Qwen3.5-9B guard v2: https://huggingface.co/mnreal/qwen3.5-9b-guard-v2
- Qwen3.5-4B DoRA guard v2: https://huggingface.co/mnreal/qwen3.5-4b-guard-dora-v2
- Qwen3.5-4B guard v2: https://huggingface.co/mnreal/qwen3.5-4b-guard-v2
- Qwen3.5-4B DoRA guard v1: https://huggingface.co/mnreal/qwen3.5-4b-guard-dora-v1
- Qwen3.5-4B guard v1: https://huggingface.co/mnreal/qwen3.5-4b-guard
- Qwen3.5-2B guard v2: https://huggingface.co/mnreal/Qwen3.5-2B-guard-v2
- Llama-3.1-8B instruct guard v2: https://huggingface.co/mnreal/llama-3.1-8b-instruct-guard-v2
- Qwen3-1.7B guard v2: https://huggingface.co/mnreal/Qwen3-1.7B-guard-v2
- Papers, blogs y demos adicionales: no disponibles en la informacion proporcionada.
