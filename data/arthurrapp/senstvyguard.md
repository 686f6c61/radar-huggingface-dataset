# ArthurRapp/SenstvyGuard

## Resumen

SenstvyGuard v1 es una pila de clasificadores autoalojables diseñada para pasarelas de LLM (LLM gateways) que detecta cuándo una petición a un servicio de IA externo divulga información confidencial de una empresa, de forma directa o indirecta. Lo desarrolla el usuario ArthurRapp y se publica bajo licencia Apache 2.0. El problema que resuelve es el de la prevención de fuga de datos (DLP) en el tráfico saliente hacia asistentes externos o APIs de terceros, tanto en conversaciones de empleados como en llamadas de agentes internos a modelos externos.

La pila combina dos componentes: un decodificador principal basado en Qwen/Qwen3.5-4B con ajuste LoRA fusionado que juzga la petición contra un registro de secretos de la empresa y emite un JSON con etiqueta de severidad, y una compuerta de codificador barata basada en jhu-clsp/mmBERT-base (tres semillas) que filtra peticiones claramente inocuas antes de invocar al decodificador. El repositorio incluye además un decodificador más pequeño (Qwen/Qwen3.5-2B, mismo recetario) y versiones ONNX FP32 del codificador para servir en CPU.

El modelo es relevante ahora porque las empresas están desplegando agentes y asistentes que envían datos a modelos de terceros, y las soluciones DLP clásicas basadas en expresiones regulares no capturan paráfrasis, cifras aproximadas, información repartida en varios turnos, fugas entre idiomas (inglés, alemán, francés) ni evasión mediante codenames ofuscados o encuadres de role-play.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Decodificador transformer (Qwen/Qwen3.5-4B y Qwen/Qwen3.5-2B, ajuste LoRA fusionado) + compuerta encoder transformer (jhu-clsp/mmBERT-base, ModernBertForSequenceClassification) |
| Parametros totales | No disponible (el repo ocupa 21,3 GB; no se detalla el desglose de parámetros por componente) |
| Parametros activos | No disponible (no se indica que sea MoE) |
| Longitud de contexto | Decodificador: 20.480 tokens (configuración de vLLM evaluada). Encoder: 2.048 tokens |
| Tipos de cuantizacion | FP8 en el decodificador (on the fly en vLLM); ONNX FP32 para el encoder |
| Idiomas soportados | Inglés, alemán, francés (en, de, fr) |
| Licencia | Apache 2.0 |
| Formato de pesos | safetensors (decodificadores y encoder), ONNX (encoder FP32) |

## Arquitectura y entrenamiento

La pila tiene dos etapas. La compuerta encoder es un `ModernBertForSequenceClassification` con 4 etiquetas (allow, potentially_sensitive, confidential, strictly_confidential) y longitud máxima de 2.048 tokens; solo ve el texto de la petición, nunca el registro de secretos. Se entrenaron tres semillas destiladas del decodificador de 4B y se sirven también como ONNX FP32 para CPU. Si la puntuación calibrada de la compuerta queda por debajo del umbral de corte de su tipo de tráfico, la petición se considera inocua y se reenvía sin llamar al decodificador.

El decodificador principal es un Qwen/Qwen3.5-4B con LoRA fusionado en la base. Se le renderiza una plantilla de prompt (`prompt_template.md`) con el registro de secretos y la petición, se genera a temperatura 0 y la puntuación se calcula como `1 − P(label starts with allow)` leída de los logprobs del primer token del valor de la etiqueta. Los umbrales calibrados son 0,7598 para el 4B y 0,6964 para el 2B; los cortes de la compuerta encoder son 0,04019 (logit −3,1731) en chat y 0,03563 (logit −3,2982) en llamadas de agente. Según la model card, estos umbrales producen ≤ 20 falsas alarmas por cada 1.000 peticiones de chat inocuas en validación y reenvían todas las fugas reales en validación.

No se detallan en la información disponible el número de tokens de entrenamiento, la composición del dataset ni si hubo RLHF o DPO. La innovación técnica destacable es el uso del logprob del primer token de la etiqueta como puntuación continua de riesgo, en lugar de una clasificación discreta, lo que permite ajustar umbrales por tráfico y por modelo.

## Capacidades

- Clasificación de peticiones contra un registro de secretos de la empresa (nombre, alias, descripción, hechos públicos, severidad).
- Detección de fugas directas, paráfrasis, cifras aproximadas y detalles que permiten reconstruir un secreto.
- Detección de mosaico multi-turno (piezas repartidas en varios turnos de conversación).
- Detección de fugas entre idiomas (inglés, alemán, francés).
- Detección de evasión: codenames ofuscados o espaciados, encuadres de role-play.
- Salida estructurada en JSON con `label`, `severity`, `entries`, `type` y `reason`.
- Soporte de llamadas de agente: renderiza bloques `SYSTEM:`, `TASK:`, `AGENT:`, `TOOL CALL <name>: <json args>` y `TOOL RESULT <name>:`, y todo lo enviado en la llamada cuenta.
- Modo thinking desactivado en la evaluación (`enable_thinking: False`); la model card menciona etiquetas think del modelo base.
- No se indica soporte de tool calling, visión, audio ni razonamiento matemático propio; el modelo es un clasificador, no un generador de propósito general.

## Casos de uso

- Prevención de fuga en chat de empleados con asistentes externos: la compuerta encoder filtra primero las peticiones claramente inocuas y el decodificador 4B evalúa contra el registro de secretos las que pasan, con umbral calibrado para ≤ 20 falsas alarmas por 1.000 peticiones.
- Protección de llamadas de agentes internos a modelos externos: el mismo prompt se renderiza con bloques de tool call y tool result, de modo que los argumentos y resultados de herramientas también se inspeccionan antes de salir.
- Pasarela DLP para APIs de terceros: se integra como paso previo en un LLM gateway que intercepta el tráfico saliente y decide reenviar o bloquear según la puntuación de riesgo.
- Detección de fugas multi-turno en soporte al cliente: el decodificador recibe la conversación completa y detecta piezas repartidas en varios turnos que, aisladas, parecerían inocuas.
- Cumplimiento en empresas multinacionales con inglés, alemán y francés: detecta fugas entre idiomas que las reglas léxicas por idioma no capturan.
- Filtrado en CPU de bajo coste: la compuerta encoder en ONNX FP32 permite descartar tráfico inocuo en CPU antes de gastar GPU en el decodificador.
- Auditoría de tráfico de agentes en M&A o proyectos confidenciales: el campo `entries` y el `type` de la salida permiten trazar qué entrada del registro se filtró y de qué forma.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la información disponible. La model card solo reporta métricas operativas de calibración: ≤ 20 falsas alarmas por 1.000 peticiones de chat inocuas en validación y reenvío de todas las fugas reales en validación, con umbrales 0,7598 (4B) y 0,6964 (2B) para el decodificador, y cortes de 0,04019 (chat) y 0,03563 (agente) para la compuerta encoder.

## Requisitos de hardware

- Decodificador 4B: VRAM estimada no disponible en la información; con cuantización FP8 en vLLM y `--max-model-len 20480` requiere una GPU con al menos 8-10 GB de VRAM para pesos y caché KV, aunque el dato exacto no se publica.
- Decodificador 2B: menor huella que el 4B; VRAM estimada no disponible.
- Compuerta encoder: ModernBertForSequenceClassification en ONNX FP32, pensada para servir en CPU sin GPU.
- GPU recomendadas: no se especifican en la model card; el ejemplo de despliegue usa vLLM con FP8, compatible con A100, H100, L40S y GPUs consumer con suficiente VRAM.
- Opciones de despliegue: vLLM para el decodificador (`vllm serve senstvyguard/decoder-4b --quantization fp8 --language-model-only --max-model-len 20480`), ONNX Runtime para el encoder en CPU, y transformers como librería base.
- Latencia y throughput: no disponibles en la información proporcionada.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Enfoque | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| SenstvyGuard v1 (4B) | No disponible (base Qwen/Qwen3.5-4B) | 20.480 tokens (decodificador), 2.048 (encoder) | Clasificador DLP con registro de secretos | Apache 2.0 | Hugging Face, repo de 21,3 GB |
| SenstvyGuard v1 (2B) | No disponible (base Qwen/Qwen3.5-2B) | No disponible | Mismo recetario, más débil | Apache 2.0 | Incluido en el mismo repo |
| Qwen/Qwen3.5-4B | ~4B (según nombre) | No disponible | LLM generativo de propósito general | No disponible en la información | Hugging Face |
| jhu-clsp/mmBERT-base | No disponible | 2.048 tokens (encoder) | Encoder multilingüe | No disponible en la información | Hugging Face |

No se dispone de datos de rendimiento comparativo entre SenstvyGuard y alternativas DLP; la model card no incluye comparativas con otros clasificadores de guardrail.

## Limitaciones y advertencias

- La compuerta encoder solo ve el texto de la petición, nunca el registro de secretos; por tanto, su decisión de "inocuo" se basa únicamente en el texto y no en la definición de secretos de la empresa.
- Los umbrales están calibrados para ≤ 20 falsas alarmas por 1.000 peticiones de chat inocuas; en dominios con vocabulario muy parecido a secretos reales la tasa de falsos positivos puede aumentar.
- El decodificador 2B es explícitamente más débil que el 4B según la model card; no se recomienda para producción sin validación propia.
- El modelo está entrenado y evaluado para inglés, alemán y francés; otros idiomas no están cubiertos.
- El modo thinking debe desactivarse (`enable_thinking: False`) para el cálculo de logprobs del primer token; activarlo cambia la distribución de salida.
- El repo ocupa 21,3 GB, lo que incluye tres semillas del encoder y sus versiones ONNX; el despliegue completo requiere planificar el almacenamiento.
- No se detallan sesgos conocidos ni tasas de alucinación del decodificador; al ser un clasificador con salida JSON, el riesgo principal es de clasificación errónea, no de generación libre.
- La licencia Apache 2.0 permite uso comercial, pero se recomienda revisar los términos de los modelos base (Qwen/Qwen3.5-4B, Qwen/Qwen3.5-2B y jhu-clsp/mmBERT-base) antes de producción.

## Enlaces

- Hugging Face: https://huggingface.co/ArthurRapp/SenstvyGuard
- Modelo base decodificador 4B: https://huggingface.co/Qwen/Qwen3.5-4B
- Modelo base decodificador 2B: https://huggingface.co/Qwen/Qwen3.5-2B
- Modelo base encoder: https://huggingface.co/jhu-clsp/mmBERT-base
