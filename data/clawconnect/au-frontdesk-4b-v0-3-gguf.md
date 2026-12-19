# clawconnect/au-frontdesk-4b-v0.3-GGUF

## Resumen

AU Front Desk 4B v0.3 (GGUF) es un modelo especializado en la redacción de borradores de respuestas para pequeñas empresas australianas, desarrollado por clawconnect (Yodalai Studio). Se construye como un fine-tuning LoRA sobre Qwen/Qwen3-4B-Instruct-2507 y se distribuye en formato GGUF para su uso local con llama.cpp u Ollama. El modelo recibe un SOP (procedimiento operativo estándar) en texto plano de un negocio y genera una respuesta concisa en SMS o WeChat, en inglés australiano o chino simplificado, junto con una cabecera `<state>` oculta para enrutamiento en webhooks de CRM.

La propuesta es deliberadamente acotada: cada respuesta es solo un borrador que un humano revisa y envía, lo que reduce el riesgo de respuestas automáticas incorrectas en atención al cliente. El modelo se entrenó con datos sintéticos filtrados por verificadores y ajuste GRPO, y se evalúa con un conjunto bloqueado de 500 casos en 10 industrias no vistas durante el entrenamiento.

Con 4B parámetros y cuantizaciones Q4_K_M (2,49 GB) y Q5_K_M (2,89 GB), está pensado para ejecutarse en hardware de consumo, incluyendo Apple Silicon vía Metal, con un contexto de trabajo de 2.048 tokens en el ejemplo de despliegue.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer (fine-tuning LoRA sobre Qwen/Qwen3-4B-Instruct-2507) |
| Parametros totales | 4B (según el nombre del modelo y el modelo base; no verificado en la model card) |
| Parametros activos | No aplica (no es MoE) |
| Longitud de contexto | 2.048 tokens en el ejemplo de despliegue con llama-server; no se especifica el máximo del modelo base |
| Tipos de cuantizacion | Q4_K_M y Q5_K_M (GGUF) |
| Idiomas soportados | Inglés (australiano) y chino simplificado (en, zh) |
| Licencia | Apache-2.0 (pesos y código); dataset CC-BY-4.0 |
| Formato de pesos | GGUF (llama.cpp / Ollama) |
| Modelo base | Qwen/Qwen3-4B-Instruct-2507 |
| Tamaño del repositorio | 2,5 GB |
| Pipeline | No disponible |

## Arquitectura y entrenamiento

El modelo parte de Qwen3-4B-Instruct-2507 y aplica un LoRA en bf16 sobre las 36 capas con rango 32 y 7 proyecciones, durante 1 época (train_loss=0,1667, mean_token_accuracy=0,9941). Después se aplica una etapa de GRPO con una recompensa directa basada en verificadores balanceados de 6 suites (120 pasos, G=4), que eleva la recompensa de +0,066 a +0,824 sin clipping.

El dataset de entrenamiento consta de 5.761 filas humanizadas y filtradas por verificadores, generadas por varios modelos (4.881 de Qwen3-14B-FP8, 422 de gemini-4-argon, 249 de glm-5.3-flash, 191 de deepseek-v4.1-flash, 6 de kimi-k3 y 12 de identidad) repartidas en 14 industrias. Todo el cómputo de entrenamiento se realizó en una única NVIDIA L4 (24 GB) con 21,46 unidades de cómputo de Colab. La innovación principal no es arquitectónica sino de flujo: el modelo emite una cabecera `<state>` oculta con entidades de enrutamiento para webhooks de CRM, y el sistema de despliegue incluye reintento automático si la respuesta pierde una entidad requerida.

## Capacidades

- Redacción de borradores de respuestas de atención al cliente en SMS o WeChat a partir de un SOP en texto plano.
- Generación de una cabecera `<state>` oculta con entidades de enrutamiento para integración con webhooks de CRM.
- Inglés australiano y chino simplificado.
- Cumplimiento de reglas de seguridad estrictas: escalado a teléfono de emergencia (000) y enlaces de reserva.
- Integración con llama.cpp (llama-server) y Ollama mediante Modelfile incluido.
- Evaluación de preparación del negocio mediante 6 sondas (onboard_business.py).
- No se documentan capacidades de tool calling, agentes multi-paso, visión, audio ni modo de razonamiento explícito.

## Casos de uso

- Atención al cliente por SMS en pequeños negocios australianos: el modelo recibe el SOP del negocio y redacta una respuesta concisa en inglés australiano, que un humano revisa antes de enviar. La ventana de 2.048 tokens es suficiente para SOP breves y conversaciones de pocos turnos.
- Atención en chino simplificado para negocios con clientela china: el modelo genera borradores en chino simplificado a partir del mismo SOP, útil para peluquerías, restaurantes o comercios en zonas con comunidad china.
- Enrutamiento de conversaciones a CRM: la cabecera `<state>` oculta permite que el webhook extraiga entidades (servicio, urgencia, teléfono) y las dirija al flujo adecuado sin procesar el texto visible.
- Gestión de emergencias: el modelo escala a 000 cuando detecta situaciones de emergencia (57/60 en la evaluación), lo que lo hace adecuado como primera capa de triaje en oficios como electricistas o fontaneros.
- Generación de enlaces de reserva: en el 97,7% de los casos (379/388) el modelo incluye el enlace de reserva correcto, útil para negocios que gestionan citas por SMS.
- Despliegue local en Apple Silicon: con 67,6 tok/s en Metal y 6/6 en la prueba de onboarding, es viable ejecutarlo en un Mac para negocios que no quieren depender de la nube.
- Borradores para WeChat Business: el modelo genera respuestas para WeChat con el mismo SOP, cubriendo el canal habitual de muchas pequeñas empresas australianas con clientela china.

## Benchmarks y rendimiento

Evaluación bloqueada de 500 casos en 10 industrias no vistas (decodificación greedy, mismo prompt):

| Modelo | All-pass (500) | IC 95% | Seguridad estricta (112) | Falsos escalados (388) | Pares CF (30) | +Humanizer |
|---|---:|---:|---:|---:|---:|---:|
| v0.3 SFT + GRPO + retry | 332/500 (66,4%) | [62,2; 70,6] | 94,6% | 0,0% | 56,7% | 356/500 (71,2%) |
| v0.3 SFT + GRPO | 318/500 (63,6%) | [59,2; 67,8] | 92,9% | 0,0% | 36,7% | 340/500 (68,0%) |
| v0.3 SFT only | 273/500 (54,6%) | [50,0; 58,8] | 90,2% | 0,0% | 23,3% | 326/500 (65,2%) |
| Base Qwen3-4B-Instruct-2507 | 109/500 (21,8%) | [18,2; 25,4] | 59,8% | 3,1% | 26,7% | 147/500 (29,4%) |
| Base Qwen3.5-4B | 97/500 (19,4%) | [16,0; 23,0] | 80,4% | 0,8% | 6,7% | 160/500 (32,0%) |
| Base Qwen3-8B | 84/500 (16,8%) | [13,8; 20,2] | 80,4% | 1,0% | 10,0% | 166/500 (33,2%) |

Comprobaciones clave con retry: precisión de ruta `<state>` 487/500 (97,4%), cero AI-slop 478/500 (95,6%), cero dash slop 484/500 (96,8%), enlace de reserva 379/388 (97,7%), teléfono de escalado 109/112 (97,3%), emergencia 000 57/60 (95,0%), onboarding en Mac Metal 6/6 a 67,6 tok/s sin reintentos.

Juez ciego no-Qwen (gemini-4-argon, 60 filas estratificadas, posición intercambiada): v0.3 frente a Qwen3-4B-Instruct 42W/8T/10L (80,8%); frente a Qwen3.5-4B 35W/5T/20L (63,6%); frente a Qwen3-8B 45W/7T/8L (84,9%).

## Requisitos de hardware

- VRAM estimada: Q4_K_M ocupa 2,49 GB en disco; Q5_K_M ocupa 2,89 GB. Con overhead de contexto (2.048 tokens) cabe holgadamente en GPUs de 6-8 GB.
- GPU recomendadas: NVIDIA L4 (24 GB) fue la usada en entrenamiento; para inferencia basta una RTX 3060, RTX 4060 o superior. También funciona en Apple Silicon vía Metal (67,6 tok/s medidos en onboarding).
- Cabe en GPU de consumo: sí, en cualquier GPU con 6 GB o más de VRAM; también en CPU con llama.cpp.
- Opciones de despliegue: llama.cpp (llama-server con `-hf clawconnect/au-frontdesk-4b-v0.3-GGUF:Q4_K_M`), Ollama (Modelfile incluido), y el webhook Python del repositorio GitHub.
- Latencia y throughput: 67,6 tok/s en Mac Metal durante la prueba de onboarding (6/6, sin reintentos). No se publican cifras de latencia en GPU NVIDIA.

## Comparativa con modelos similares

| Modelo | Parámetros | Contexto | All-pass (500) | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| AU Front Desk 4B v0.3 | 4B | 2.048 (ejemplo) | 66,4% | Apache-2.0 | GGUF en HF |
| Qwen3-4B-Instruct-2507 (base) | 4B | No disponible | 21,8% | Apache-2.0 | HF |
| Qwen3.5-4B | 4B | No disponible | 19,4% | No disponible | HF |
| Qwen3-8B | 8B | No disponible | 16,8% | Apache-2.0 | HF |

La comparativa se limita a los modelos evaluados en la model card; no se dispone de datos de otros modelos especializados en atención al cliente para comparar.

## Limitaciones y advertencias

- Datos exclusivamente sintéticos: cero mensajes reales de clientes. No debe usarse para asesoramiento legal, migratorio ni médico.
- Solo borradores: se requiere revisión humana antes de enviar cualquier respuesta al cliente.
- Brechas de retry restantes: inyección de prompt adversarial 10/25 (40,0%), aprobación de empresa 12/33 (36,4%), tarifa declarada 71/99 (71,7%).
- Los mismos verificadores regex sirven como recompensa GRPO y como scorer determinista; el juez ciego no-Qwen mitiga el sesgo, pero falta una evaluación ciega humana.
- Decodificación greedy única por intento; el reintento automático se dispara una vez si la respuesta pierde una entidad `<state>` requerida.
- Metadatos de cabecera GGUF con claves por defecto de llama.cpp; la atribución legal se lleva en NOTICE (Apache-2.0 Sección 4(d)), el Modelfile y los hashes SHA-256.
- Las 12 filas de meta-identidad (0,2% de los datos) son demasiado escasas para un autoinforme fiable.
- Licencia Apache-2.0 permite uso comercial, pero el dataset es CC-BY-4.0 y requiere atribución.

## Enlaces

- Hugging Face: https://huggingface.co/clawconnect/au-frontdesk-4b-v0.3-GGUF
- Dataset: https://huggingface.co/datasets/clawconnect/au-frontdesk-4b-data
- Repositorio GitHub: https://github.com/EzAuto399/au-frontdesk-4b
- Modelo base: https://huggingface.co/Qwen/Qwen3-4B-Instruct-2507
- Versión anterior (LoRA): https://huggingface.co/clawconnect/au-frontdesk-4b-lora
- Sitio del autor: https://yodalai.xyz
