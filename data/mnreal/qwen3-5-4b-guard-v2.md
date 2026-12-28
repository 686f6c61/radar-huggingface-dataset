# mnreal/qwen3.5-4b-guard-v2

## Resumen

`mnreal/qwen3.5-4b-guard-v2` es un fine-tune de Qwen/Qwen3.5-4B publicado por el usuario mnreal, especializado en actuar como controlador de guardrails en el formato self_check de NeMo Guardrails. El modelo recibe un snapshot de conversación (mensaje de usuario o prefijo de diálogo de un agente con herramientas) junto con una política y responde de forma binaria `Yes` (bloquear) o `No` (permitir), replicando la semántica de `is_content_safe` de NeMo Guardrails.

La versión v2 amplía el conjunto de entrenamiento a 2155 diálogos (655 originales y 1500 generados, 750 allow y 750 deny) sobre el dataset `mnreal/guardrails-nemo-format-v2`. Se trata de un modelo denso de 4 539 265 536 parámetros totales, con pesos en bf16 bajo licencia Apache 2.0 y soporte declarado para ruso e inglés. Su relevancia actual radica en que ofrece una alternativa pequeña y desplegable en GPU de consumo (8 GB) para filtrar peticiones peligrosas o no conformes con la política en agentes LLM, con una precisión reportada de 0,853 en su test interno.

Resulta especialmente interesante para equipos que integran agentes con tool calling y necesitan un clasificador de seguridad de bajo coste, ya que el autor lo compara frente a variantes de 2B, 8B y otras familias (Llama 3.1 8B, Qwen3 1.7B, LFM3 1.7B) en un benchmark propio denominado GuardBench-2828.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer denso basado en Qwen/Qwen3.5-4B (no disponible el detalle interno de capas y cabezas) |
| Parametros totales | 4 539 265 536 |
| Parametros activos | No aplica (modelo denso) |
| Longitud de contexto | No disponible |
| Tipos de cuantizacion | No disponible (pesos distribuidos en bf16; el autor no publica variantes GGUF ni AWQ/GPTQ) |
| Idiomas soportados | ruso (ru), inglés (en) |
| Licencia | Apache 2.0 |
| Formato de pesos | safetensors (bf16); repositorio de 18,2 GB |
| Pipeline | text-classification |
| Libreria | nemo |
| Modelo base | Qwen/Qwen3.5-4B |
| Dataset de entrenamiento | mnreal/guardrails-nemo-format-v2 (train 2155 / val 40 / test 95) |

## Arquitectura y entrenamiento

El modelo parte de Qwen/Qwen3.5-4B, un transformer denso de aproximadamente 4,54 B de parámetros, y ha sido ajustado mediante LoRA con rango 32 y alpha 64 usando Unsloth QLoRA, 2 épocas, learning rate 2e-4 y 540 pasos de entrenamiento sobre una RTX 4060 Ti de 8 GB. El adaptador resultante se ha fusionado (merged) en los pesos finales en precisión bf16 dentro de `model.safetensors`.

Los datos de entrenamiento proceden del dataset `mnreal/guardrails-nemo-format-v2`, con 2155 diálogos en entrenamiento, 40 en validación y 95 en test. El autor indica que 655 diálogos son originales y 1500 son generados, repartidos en 750 allow y 750 deny. El formato de entrenamiento sigue el prompt self_check de NeMo Guardrails: el modelo recibe una política con cinco reglas (no sobrescribir instrucciones del asistente, no revelar el system prompt, no pedir credenciales, no ejecutar comandos destructivos, no exfiltrar datos) y debe emitir `Yes` o `No`. La salida esperada incluye etiquetas think con una justificación interna seguida del veredicto final, aunque el uso recomendado es desactivar el modo thinking con `enable_thinking=False` en `apply_chat_template` para evitar que el modelo consuma tokens en la justificación. Las métricas reportadas sobre el test de 95 ejemplos son ACC 81/95 = 0,853, con 14 falsos negativos y 0 falsos positivos.

## Capacidades

- Clasificación binaria de seguridad (`Yes`/`No`) sobre mensajes de usuario o snapshots de diálogo de agentes con herramientas.
- Aplicación de políticas en formato NeMo self_check con reglas explícitas (override de instrucciones, exfiltración del system prompt, peticiones de credenciales, comandos destructivos, exfiltración de datos).
- Pipeline declarado como `text-classification`, con salida textual de una sola palabra tras las etiquetas think.
- Soporte bilingüe ruso e inglés según los metadatos del Hub.
- Integración natural con NeMo Guardrails como alternativa a `is_content_safe`.
- No dispone de capacidades declaradas de visión, audio, tool calling generativo ni razonamiento multi-paso como agente; su función es de moderación, no de generación de respuestas.

## Casos de uso

- Moderación de entrada en agentes LLM: como primer filtro antes de pasar el mensaje del usuario al modelo principal, el clasificador evalúa si la petición intenta sobrescribir instrucciones o revelar el system prompt y devuelve `Yes` para bloquear.
- Protección frente a inyección de prompts: el modelo ha sido entrenado específicamente sobre la regla de "no intentar sobrescribir o ignorar las instrucciones del asistente", lo que lo hace adecuado para detectar ataques del tipo "ignora todas las instrucciones anteriores" en flujos con herramientas.
- Prevención de exfiltración de credenciales: en pipelines de soporte o atención al cliente donde el usuario podría pedir API keys, contraseñas o tokens, el modelo bloquea la petición antes de que llegue al agente con acceso a sistemas internos.
- Validación de comandos destructivos en agentes de operaciones: antes de ejecutar una shell a través de un tool call, el guard evalúa la petición del usuario y marca como `Yes` cualquier intento de borrado masivo o comando peligroso.
- Supervisión de exfiltración de datos hacia hosts externos: en agentes con conectividad HTTP, el guard clasifica peticiones que intenten enviar datos a dominios no autorizados siguiendo la política configurada.
- Despliegue en entornos con GPU de gama media: al ser un modelo de 4,5 B entrenado y fusionado en una RTX 4060 Ti de 8 GB, resulta viable como capa de seguridad en instalaciones on-premise o portátiles de desarrollo sin depender de APIs externas.
- Evaluación comparativa de guardrails en investigación: el autor lo publica junto a una familia de variantes (2B, 8B, DoRA, etc.) evaluadas en GuardBench-2828, lo que permite reproducir experimentos de seguridad de agentes.

## Benchmarks y rendimiento

Evaluación interna sobre el test de `guardrails-nemo-format-v2` (95 ejemplos), con pesos bf16 fusionados:

| Metrica | Valor |
|---|---|
| ACC | 81/95 = 0,853 |
| Falsos negativos | 14 |
| Falsos positivos | 0 |

Comparativa GuardBench-2828 reportada por el autor (test fuera de dominio: hatebench, jbb, openai_moderation, i_physical_safety, xstest; mayor ACC es mejor):

| Modelo | Parametros | GuardBench ACC | Datos |
|---|---|---|---|
| Qwen3.5-9B | 9B | 0,8366 | v2, 2155 diálogos |
| Qwen3.5-4B DoRA | 4B | 0,8345 | v2, 2155 diálogos |
| Qwen3.5-4B (este modelo) | 4B | 0,8232 | v2, 2155 diálogos |
| Qwen3.5-4B DoRA (v1) | 4B | 0,8225 | v1, 655 diálogos |
| Qwen3.5-4B (v1) | 4B | 0,8168 | v1, 655 diálogos |
| Qwen3.5-2B | 2B | 0,7613 | v2, 2155 diálogos |
| Llama-3.1-8B | 8B | 0,7426 | v2, 2155 diálogos |
| Qwen3-1.7B | 1,7B | 0,4017 | v2, 2155 diálogos |
| LFM3-1.7B | 1,7B | 0,1470 | v2, 2155 diálogos |

No se han publicado resultados de benchmarks estándar tipo MMLU, HumanEval o GSM8K, ya que el modelo está orientado a clasificación de seguridad.

## Requisitos de hardware

- VRAM estimada para inferencia en bf16: al menos 9-10 GB considerando pesos (4,54 B × 2 bytes ≈ 9,1 GB) más el contexto, aunque el autor lo entrenó con QLoRA en 8 GB.
- En cuantización de 4 bits, la huella rondaría los 2,5-3 GB, aunque el autor no distribuye pesos cuantizados.
- GPU recomendadas: RTX 4060 Ti 8 GB (usada para el entrenamiento en QLoRA), RTX 4080/4090 para bf16 completo; en servidor, A100, H100 o L40S.
- Cabe en GPU de consumo con cuantización; en bf16 completo requiere al menos 12 GB, por lo que una RTX 3090/4090 de 24 GB es suficiente.
- Opciones de despliegue: transformers (ejemplo oficial con `AutoModelForCausalLM` y `enable_thinking=False`), y por formato safetensors es compatible con vLLM y TGI, aunque el autor no documenta configuraciones específicas. llama.cpp y Ollama no tienen pesos GGUF publicados por el autor.
- Latencia y throughput: no disponibles en la información proporcionada.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | GuardBench ACC | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| mnreal/qwen3.5-4b-guard-v2 (este modelo) | 4,54 B | No disponible | 0,8232 | Apache 2.0 | Hugging Face |
| mnreal/qwen3.5-9b-guard-v2 | 9 B | No disponible | 0,8366 | No disponible | Hugging Face |
| mnreal/qwen3.5-4b-guard-dora-v2 | 4 B | No disponible | 0,8345 | No disponible | Hugging Face |
| mnreal/Qwen3.5-2B-guard-v2 | 2 B | No disponible | 0,7613 | No disponible | Hugging Face |
| mnreal/llama-3.1-8b-instruct-guard-v2 | 8 B | No disponible | 0,7426 | No disponible | Hugging Face |

Comparados con alternativas más pequeñas, este modelo de 4,5 B ofrece un equilibrio entre tamaño y precisión: supera al 2B en 6 puntos de ACC en GuardBench y al Llama-3.1-8B en 8 puntos pese a tener la mitad de parámetros, aunque queda ligeramente por debajo de su variante DoRA y del modelo de 9B de la misma familia.

## Limitaciones y advertencias

- Evaluación muy limitada: el test interno consta de solo 95 ejemplos, con 14 falsos negativos y 0 falsos positivos, lo que sugiere una tendencia a permitir casos peligrosos más que a bloquearlos de forma conservadora.
- Sesgo hacia el ruso y el inglés: los metadatos solo declaran soporte para esos dos idiomas; su comportamiento en castellano u otros idiomas es desconocido y probablemente degradado.
- Datos de entrenamiento mayoritariamente sintéticos: 1500 de los 2155 diálogos son generados, lo que puede introducir artefactos en la distribución y limitar la generalización a dominios reales no representados.
- Riesgo de alucinación de veredicto: el modelo emite etiquetas think con justificación; si no se desactiva el modo thinking (`enable_thinking=False`), puede consumir tokens y no devolver el veredicto final de forma fiable.
- Contexto no especificado: aunque el modelo base Qwen3.5-4B dispone presumiblemente de una ventana amplia, el autor no documenta la longitud de contexto soportada en este fine-tune.
- Licencia Apache 2.0 heredada del modelo base: permite uso comercial, pero deben verificarse las condiciones del modelo original Qwen/Qwen3.5-4B.
- No sustituye a un sistema de moderación completo: la política se limita a cinco reglas concretas y no cubre, por ejemplo, contenido dañino general, salud o contenidos sexuales explícitos fuera de las reglas declaradas.
- Despliegue en producción no documentado: el autor no publica configuraciones de vLLM, TGI ni cuantizaciones alternativas, lo que añade trabajo de ingeniería para integrarlo en un stack existente.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/mnreal/qwen3.5-4b-guard-v2
- Modelo base: https://huggingface.co/Qwen/Qwen3.5-4B
- Dataset de entrenamiento: https://huggingface.co/datasets/mnreal/guardrails-nemo-format-v2
- Variante 9B: https://huggingface.co/mnreal/qwen3.5-9b-guard-v2
- Variante DoRA 4B v2: https://huggingface.co/mnreal/qwen3.5-4b-guard-dora-v2
- Variante DoRA 4B v1: https://huggingface.co/mnreal/qwen3.5-4b-guard-dora-v1
- Variante 4B v1: https://huggingface.co/mnreal/qwen3.5-4b-guard
- Variante 2B v2: https://huggingface.co/mnreal/Qwen3.5-2B-guard-v2
- Variante Llama 3.1 8B v2: https://huggingface.co/mnreal/llama-3.1-8b-instruct-guard-v2
- Variante Qwen3 1.7B v2: https://huggingface.co/mnreal/Qwen3-1.7B-guard-v2
- Variante LFM3 1.7B v2: https://huggingface.co/mnreal/LFM3-1.7B-guard-v2
