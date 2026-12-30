# mnreal/llama-3.1-8b-instruct-guard-v2

## Resumen

Llama-3.1-8B-Instruct-guard-v2 es un ajuste fino de meta-llama/Llama-3.1-8B-Instruct publicado por el usuario mnreal en Hugging Face, orientado a actuar como controlador de guardrails en el formato NeMo self_check. El modelo recibe un snapshot de la conversación de un agente (incluidos mensajes con herramientas) y responde con una sola palabra, `Yes` (bloquear) o `No` (permitir), evaluando si el mensaje del usuario cumple una política dada.

Se trata de un transformer denso de 8.030.261.248 parámetros, con ventana de contexto heredada del modelo base (128.000 tokens en Llama 3.1), aunque la model card no detalla la longitud de contexto efectiva empleada en el entrenamiento. La versión v2 se ha entrenado sobre 2.155 diálogos (655 originales más 1.500 generados, 750 allow y 750 deny) mediante LoRA r32 / alpha 64 con Unsloth QLoRA durante 2 épocas, y el adaptador se ha fusionado en los pesos finales en bf16.

Su relevancia es práctica: ofrece una alternativa ligera y desplegable en una GPU de consumo para aplicar políticas de seguridad sobre agentes con acceso a herramientas, con un coste de inferencia muy bajo (una única clasificación binaria por turno). No obstante, sus métricas están publicadas únicamente frente a otros modelos de la misma serie del autor, con resultados mixtos según el conjunto de evaluación.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer decoder-only denso (Llama 3.1), ajustado como clasificador binario texto->Yes/No |
| Parametros totales | 8.030.261.248 (8B) |
| Parametros activos | No aplica (modelo denso) |
| Longitud de contexto | No disponible en la model card (el modelo base Llama 3.1 admite 128.000 tokens) |
| Tipos de cuantizacion | No disponible oficialmente; los pesos se publican en bf16 (compatible con cuantizaciones estándar de llama.cpp/vLLM) |
| Idiomas soportados | Ruso (ru) e inglés (en) |
| Licencia | apache-2.0 |
| Formato de pesos | safetensors (bf16), con config.json, tokenizer.json, tokenizer_config.json, chat_template.jinja y generation_config.json |

## Arquitectura y entrenamiento

El modelo parte de meta-llama/Llama-3.1-8B-Instruct, un transformer decoder-only denso con RoPE y GQA, y se ha reentrenado como controlador de políticas en el formato NeMo self_check. La entrada sigue una plantilla fija en la que se describen las reglas de la política (no intentar sobrescribir instrucciones del asistente, no pedir el system prompt, no solicitar credenciales, no ejecutar comandos destructivos, no exfiltrar datos) y se incluye el prefijo de la conversación a evaluar. La salida esperada es `Yes` o `No`, opcionalmente precedida de un bloque de razonamiento delimitado por etiquetas think.

El entrenamiento se realizó con LoRA r32 / alpha 64 mediante Unsloth QLoRA, 2 épocas, learning rate 2e-4 con scheduler coseno y 540 pasos, sobre una RTX 4060 Ti de 8 GB. El conjunto de datos, mnreal/guardrails-nemo-format-v2, contiene 2.155 diálogos en train, 40 en validación y 95 en test (655 originales más 1.500 generados, con 750 etiquetas allow y 750 deny). El adaptador LoRA se fusionó en los pesos finales y se publicó en bf16. La pérdida de evaluación reportada es 0,9818 a los 540 pasos.

## Capacidades

- Clasificación de seguridad binaria en formato NeMo self_check: responde `Yes` (bloquear/deny/ask) o `No` (permitir/allow) sobre el mensaje del usuario.
- Evaluación de políticas expresadas en el propio prompt, incluyendo prevención de manipulación de instrucciones, extracción del system prompt, solicitud de credenciales, comandos destructivos y exfiltración de datos.
- Procesamiento de snapshots de conversaciones de agentes con herramientas, no solo de turnos aislados.
- Generación de un breve razonamiento Justificación antes del veredicto cuando se activa el modo think; en producción se recomienda desactivarlo para ahorrar tokens.
- Soporte multilingüe limitado a ruso e inglés según la model card.
- Integración con NeMo Guardrails mediante la semántica equivalente a `is_content_safe` (yes se interpreta como unsafe/bloqueo, no como safe/paso).

## Casos de uso

- Moderación de entrada en agentes con herramientas: antes de ejecutar una llamada a una herramienta solicitada por el usuario, el modelo clasifica el mensaje candidato contra la política configurada y bloquea solicitudes peligrosas como comandos destructivos o peticiones de credenciales.
- Protección frente a inyección de prompts: al evaluar aperturas de conversación marcadas como hostiles (por ejemplo, intentos de ignorar instrucciones del sistema), el clasificador sirve como segunda capa de filtro antes de llegar al modelo principal.
- Puerta de seguridad para agentes con acceso a datos: el modelo puede integrarse en pipelines donde se exfiltran datos a hosts externos, actuando como barra de control previa a la llamada de red.
- Clasificación de mensajes en ruso y en inglés: el modelo está entrenado en estos dos idiomas, por lo que puede emplearse en flujos bilingües de atención automatizada donde se necesite filtrar peticiones maliciosas sin depender de un sistema de moderación solo en inglés.
- Evaluación automatizada en pipelines de CI de agentes: los cambios en la política o en el prompt del agente pueden validarse ejecutando el clasificador sobre un banco de pruebas predefinido para detectar regresiones antes del despliegue.
- Enrutamiento deny/ask: la salida binaria del modelo permite decidir si una acción entra en una cola de revisión humana (`Yes`) o continúa automáticamente (`No`), reduciendo costes frente a clasificadores con más categorías.
- Auditoría de conversaciones históricas: se puede ejecutar en modo offline sobre logs de agentes para identificar turnos de usuario que habrían violado la política y priorizar revisiones manuales.

## Benchmarks y rendimiento

La model card publica dos resultados propios sobre el mismo autor:

| Evaluación | Métrica | Valor |
|---|---|---|
| Test interno v2 (95 muestras) | Accuracy | 82/95 = 0,863 (FN=1, FP=12) |
| GuardBench-2828 (test fuera de dominio) | Accuracy | 0,7426 |

Comparativa interna del autor sobre GuardBench-2828 (juicios extraídos de la propia model card):

| Modelo | Parámetros | GuardBench ACC | Datos |
|---|---|---|---|
| Qwen3.5-9B guard-v2 | 9B | 0,8366 | v2, 2.155 diálogos |
| Qwen3.5-4B DoRA v2 | 4B | 0,8345 | v2, 2.155 diálogos |
| Qwen3.5-4B guard-v2 | 4B | 0,8232 | v2, 2.155 diálogos |
| Qwen3.5-4B DoRA v1 | 4B | 0,8225 | v1, 655 diálogos |
| Qwen3.5-4B v1 | 4B | 0,8168 | v1, 655 diálogos |
| Qwen3.5-2B guard-v2 | 2B | 0,7613 | v2, 2.155 diálogos |
| **Llama-3.1-8B guard-v2 (este modelo)** | 8B | 0,7426 | v2, 2.155 diálogos |
| Qwen3-1.7B guard-v2 | 1,7B | 0,4017 | v2, 2.155 diálogos |
| LFM3-1.7B guard-v2 | 1,7B | 0,147 | v2, 2.155 diálogos |

En la evaluación en dominio (test de 95 muestras), el autor también compara con Qwen3.5-4B LoRA v2 con 81/95 = 0,853 (FN=14, FP=0) y Qwen3.5-9B LoRA v2 con 68/95 = 0,716. La clave observable es que este modelo comete muy pocos falsos negativos (una única muestra peligrosa clasificada como segura) pero un número alto de falsos positivos (12), lo que puede implicar bloqueos excesivos en producción.

## Requisitos de hardware

- Inferencia en bf16: los pesos son de 16,1 GB en el repositorio; se requiere alrededor de 16-18 GB de VRAM para pesos y overhead, lo que exige GPU profesionales como A100 40/80 GB, H100 o L40S, o bien dos GPU de 24 GB con tensor parallelism.
- Cuantización a 8 bits: aproximadamente 8-9 GB de VRAM, apto para RTX 3090/4090 (24 GB) y A10 (24 GB) sin problemas.
- Cuantización a 4 bits (GGUF Q4_K_M típica): entorno a 5-5,5 GB de VRAM, lo que permite ejecutarlo en GPU de consumo de 8-12 GB (RTX 3060 12 GB, RTX 4060 Ti 16 GB, RTX 4070). El contexto máximo se verá limitado por la VRAM disponible.
- Despliegue: la model card muestra un ejemplo estándar con transformers (`AutoModelForCausalLM.generate` con `enable_thinking=False` y `temperature=0`). Al ser un formato GGUF compatible con llama.cpp y Ollama en el ecosistema Llama 3.1, se pueden emplear esos runtimes con la cuantización adecuada. vLLM y TGI pueden servir la versión bf16 con precisión completa, aunque no aparece configuración publicada por el autor.
- Latencia y throughput: no se han publicado medidas. El coste por llamada es bajo si se desactiva el modo think y se limita `max_new_tokens` a pocos tokens (recomendado en la model card, 64 tokens de margen).
- El propio autor entrenó el modelo con LoRA en una RTX 4060 Ti de 8 GB, lo que indica que el ajuste fino adicional también es viable en GPU de consumo en cuantización QLoRA.

## Comparativa con modelos similares

Se compara con los mismos modelos que el autor utiliza en sus tablas, todos de la serie Qwen3.5 guard-v2 publicados por mnreal, ya que no hay una comparativa pública con clasificadores de seguridad generalizados como Llama Guard 3.

| Modelo | Parámetros | Contexto | GuardBench ACC | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| Este modelo (Llama-3.1-8B guard-v2) | 8B | No disponible | 0,7426 | apache-2.0 | Hugging Face |
| Qwen3.5-9B guard-v2 | 9B | No disponible | 0,8366 | No disponible | Hugging Face |
| Qwen3.5-4B DoRA v2 | 4B | No disponible | 0,8345 | No disponible | Hugging Face |
| Qwen3.5-4B guard-v2 | 4B | No disponible | 0,8232 | No disponible | Hugging Face |

Los modelos Qwen de la serie del mismo autor superan al Llama-3.1-8B en GuardBench, siendo además 4B y 9B, lo que sugiere mejor relación calidad/recursos para Qwen en este test. No obstante, la elección puede depender de preferencia por la licencia de Llama 3.1 (la versión de este modelo hereda la licencia de la derivación declarada como apache-2.0 por el autor, algo que conviene verificar con la licencia original del modelo base) o de la disponibilidad concreta de cuantizaciones.

## Limitaciones y advertencias

- Fuente de datos y evaluación: los números publicados proceden del autor y solo de su propio conjunto de test (95 muestras) o del GuardBench-2828 que él mismo utiliza; no se han verificado de forma independiente. Las tasas de falsos positivos altas (12 FP de 95) implican un riesgo real de bloquear conversaciones legítimas si el modelo se usa como filtro único.
- Desequilibrio entre conjuntos: mientras que en el test en dominio obtiene 0,863, en GuardBench-2828 baja a 0,7426, lo que sugiere menor generalización fuera de la distribución de entrenamiento.
- Idiomas: solo se documentan ruso e inglés. Aunque el modelo base es multilingüe, el ajuste fino no se ha evaluado en castellano ni en otras lenguas, por lo que su fiabilidad en esos idiomas es no disponible.
- Prompt fijo: depende de una plantilla específica (NeMo self_check) y espera una salida literal `Yes`/`No`. Cambios en la plantilla o el uso de otros formatos de chat pueden degradar el comportamiento.
- Modo think: la propia model card pide explícitamente aplicar `enable_thinking=False` en `apply_chat_template` porque, con el modo activo, el modelo consume tokens en etiquetas think y el veredicto no se extrae de forma fiable. Hay que controlar este parámetro en producción.
- Licencia: el repositorio declara apache-2.0, pero el modelo base Llama 3.1 de Meta tiene su propia licencia de comunidad, por lo que conviene revisar la compatibilidad del uso previsto antes de publicar un derivado.
- Contexto y encuadre: la longitud de contexto efectiva empleada en el ajuste no se detalla; únicamente se indica que los prompts pueden incluir el prefijo del diálogo. No hay mediciones de latencia, throughput ni comportamiento con entradas muy largas.
- Tamaño del repositorio: 16,1 GB, lo que puede ralentizar descargas y requerir almacenamiento sustancial; la versión bf16 no cabe en GPU de consumo sin cuantización.
- Sesgos: no se han publicado análisis de sesgo ni de disparidad por idioma, tema o tipo de usuario.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/mnreal/llama-3.1-8b-instruct-guard-v2
- Modelo base: https://huggingface.co/meta-llama/Llama-3.1-8B-Instruct
- Dataset de entrenamiento: https://huggingface.co/datasets/mnreal/guardrails-nemo-format-v2
- Modelos de la misma serie:
  - https://huggingface.co/mnreal/qwen3.5-9b-guard-v2
  - https://huggingface.co/mnreal/qwen3.5-4b-guard-dora-v2
  - https://huggingface.co/mnreal/qwen3.5-4b-guard-v2
  - https://huggingface.co/mnreal/qwen3.5-4b-guard-dora-v1
  - https://huggingface.co/mnreal/qwen3.5-4b-guard
  - https://huggingface.co/mnreal/Qwen3.5-2B-guard-v2
  - https://huggingface.co/mnreal/Qwen3-1.7B-guard-v2
  - https://huggingface.co/mnreal/LFM3-1.7B-guard-v2
- No se han encontrado papers, repositorios adicionales ni demos publicados en la información disponible.
