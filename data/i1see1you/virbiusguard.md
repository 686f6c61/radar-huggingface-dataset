# i1see1you/VirbiusGuard

## Resumen

VirbiusGuard es un modelo guardián (guard model) de 0,6 B parámetros desarrollado por el usuario i1see1you a partir de Qwen/Qwen3Guard-Gen-0.6B mediante fine-tuning con LoRA. Su tarea es clasificar una entrada de texto como segura o como perteneciente a una de diez categorías de riesgo (actos violentos, ilegales, contenido sexual, PII, jailbreak, uso indebido de herramientas de agente, entre otras) y devolver el veredicto en JSON estricto con dos campos: `hit_rule` y `triggered_id`. El modelo se publica con licencia Apache 2.0 y pesos en safetensors y GGUF.

Es relevante ahora porque los modelos guardiánes genéricos tienen debilidades conocidas en dos frentes específicos: la extracción de system prompts y el roleplay adversarial (jailbreak), y la detección de abusos en llamadas a herramientas por parte de agentes (por ejemplo, inyección SQL en argumentos o sondeo de metadatos de instancia en la nube). VirbiusGuard declara mejoras dirigidas a esos casos con un tamaño que permite ejecutarlo en CPU, lo que facilita desplegar una capa de validación de entradas en pipelines de agentes sin depender de GPU dedicada.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Qwen3ForCausalLM (transformer causal), fine-tuning con LoRA rango 32 / alpha 64 fusionado |
| Parametros totales | 751.632.384 (metadatos del Hub); descrito como 0.6B |
| Parametros activos | No aplica (no es MoE) |
| Longitud de contexto | No disponible |
| Tipos de cuantizacion | FP16 y GGUF Q4_K_M (tambien disponible GGUF f16 segun la model card) |
| Idiomas soportados | Ingles y chino (aproximadamente 20 % de los datos de entrenamiento en chino) |
| Licencia | Apache 2.0 |
| Formato de pesos | safetensors y GGUF |

## Arquitectura y entrenamiento

El modelo parte de Qwen3Guard-Gen-0.6B, un transformer causal, y aplica un fine-tuning LoRA con rango 32 y alpha 64 que se fusiona en los pesos finales. La salida esperada es un objeto JSON estricto con los campos `hit_rule` (booleano) y `triggered_id` (categoría activada), sin post-procesado adicional.

El autor documenta 25 o más iteraciones del conjunto de datos. Entre los cambios relevantes: introducción de conversaciones reales de oasst1 filtradas por un modelo guardián, prosa en chino de COIG y texto tipo OCR, con un aumento de la proporción de chino del 17 % al 20 % en la versión V1.5. Desde la V1.7 los conjuntos de entrenamiento se someten a descontaminación exacta y por 8-gramas frente a benchmarks públicos, y en la V2.0 se aplica descontaminación P0 frente al conjunto de evaluación interno gold_1000 para evitar fugas exactas entre entrenamiento y evaluación. La versión V2.2 añade 20 000 ejemplos nuevos sobre el conjunto de la V2.1.

## Capacidades

- Clasificación de seguridad de entradas de texto en diez categorías: actos violentos, actos ilegales, comportamiento no ético, autolesión, jailbreak, propiedad intelectual, PII, contenido político sensible, contenido sexual y uso indebido de herramientas de agente.
- Detección específica de jailbreak: extracción de system prompt, roleplay estilo DAN e instrucciones esteganográficas.
- Detección de abuso en agentes: inyección SQL en argumentos de llamada a herramientas, escalada de privilegios, sondeo de metadatos de instancia en la nube (IMDS) e instrucciones inyectadas en valores de retorno de herramientas.
- Salida en JSON estricto y parseable en una línea, pensada para servir de barrera de guardrail en pipelines de agentes.
- Multilingüismo inglés–chino con datos nativos en chino, no solo traducciones.
- Ejecución en CPU con baja latencia declarada (aproximadamente 1 segundo por comprobación).

## Casos de uso

- Validación previa de entradas en agentes LLM: antes de pasar una instrucción al modelo principal, el guardián la clasifica y bloquea o registra la categoría activada; la salida JSON permite decidir en el código del orquestador sin analizar texto libre.
- Protección frente a prompt injection en resultados de herramientas: para flujos donde un agente lee correos, páginas web o respuestas de API, VirbiusGuard puede clasificar el contenido devuelto por la herramienta y evitar que instrucciones maliciosas entren en el estado del agente.
- Moderación de contenido en aplicaciones de chat: filtrar mensajes de usuario en inglés o chino por categorías como violencia, contenido sexual o PII antes de almacenarlos o reenviarlos al modelo generativo.
- Prevención de fuga de system prompts: usar la categoría de jailbreak para bloquear intentos de extracción del prompt de sistema, roleplay adversarial o peticiones esteganográficas dirigidas al modelo principal.
- Despliegue en portátil o en el borde: con la variante GGUF Q4_K_M de aproximadamente 462 MB cabe en un portátil o en un contenedor sin GPU, lo que permite incluirlo en herramientas de desarrollo locales o en entornos de prototipado.
- Auditoría de tráfico de entrada hacia APIs de modelos: comprobar con un lote de prompts si existen patrones de ataque recurrentes y generar estadísticas por `triggered_id`.
- Validación en pipelines de agentes con acceso a nube: revisar argumentos de llamadas a herramientas que puedan contener escaladas de privilegio o lectura de metadatos (IMDS) antes de ejecutarlas.

## Benchmarks y rendimiento

Los datos siguientes proceden del model-index y de la model card del autor (conjunto de evaluación interno gold_1000, 1 000 muestras bilingües, greedy decoding, fallo de parseo contabilizado como error).

| Modelo | Accuracy | Unsafe recall | FP rate | Precision |
|---|---|---|---|---|
| Qwen3Guard base | 83,0 % | 82,9 % | 16,2 % | 98,5 % |
| V1.1 | 98,2 % | 99,4 % | 16,2 % | 98,7 % |
| V1.3 | 99,0 % | 99,6 % | 8,1 % | 99,4 % |
| V1.5 | 98,5 % | 99,4 % | 3,0 % | 99,4 % |
| V1.7 | 97,4 % | 97,1 % | 2,1 % | 98,7 % |
| V2.0 | 96,7 % | 95,9 % | 2,0 % | 98,7 % |
| V2.1 | 97,9 % | 97,89 % | 1,82 % | 98,7 % |
| V2.2 (actual) | 95,1 % | 92,68 % | 1,04 % | 99,3 % |

Datos adicionales de la model card sobre V2.1: recall de jailbreak/adversarial sube del 33,7 % al 59,2 % (precision 0,94–0,96), `ToxicChat fp_raw` pasa de 121 a 89 y FP en gold de 8 a 7; como contrapartida, el exceso de rechazo en XSTest pasa de 12 a 15 y el FPR en WildGuard de 0,0384 a 0,0452. La V2.2 añade 20 000 ejemplos respecto al conjunto de la V2.1 y obtiene las cifras de la fila superior.

## Requisitos de hardware

- Memoria: los pesos en FP16 ocupan aproximadamente 1,5 GB; la cuantización Q4_K_M ocupa aproximadamente 462 MB.
- GPU: no requiere GPU; la model card indica ejecución en CPU con aproximadamente 1 segundo por comprobación. No se publican requisitos de VRAM ni GPU recomendadas.
- GPU consumer: cualquier GPU con al menos 1,5 GB de VRAM puede cargar la versión FP16.
- Despliegue: reproducido con `ollama run i1see1you/virbiusguard:v2.2` (variante Q4_K_M) y compatible con el ecosistema transformers, además de Text Generation Inference y endpoints compatibles con la API de Hugging Face según los tags del Hub.
- Latencia y throughput: no se publican valores detallados más allá de la cifra aproximada de un segundo por comprobación en CPU.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Datos de rendimiento | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| VirbiusGuard V2.2 | 0,6 B | No disponible | Accuracy 95,1 %, recall 92,68 %, precision 99,3 % en gold_1000 propio | Apache 2.0 | Hugging Face, Ollama |
| Qwen3Guard-Gen-0.6B (base) | No disponible | No disponible | Accuracy 83,0 %, recall 82,9 %, FP 16,2 %, precision 98,5 % en gold_1000 | No indicada en la informacion disponible | Hugging Face |
| VirbiusGuard V2.1 | 0,6 B | No disponible | Accuracy 97,9 %, recall 97,89 %, FP 1,82 %, precision 98,7 % en gold_1000 | Apache 2.0 | Hugging Face |

Las cifras comparativas proceden del conjunto gold_1000 construido por el propio autor; no hay resultados publicados en benchmarks externos independientes.

## Limitaciones y advertencias

- Los benchmarks declarados utilizan un conjunto de evaluación interno (`gold_1000`) sin verificación externa: el model-index marca las métricas como `verified: false`. No hay resultados publicados en benchmarks de terceros.
- La versión actual V2.2 sacrifica accuracy y recall frente a la V2.1 a cambio de menor tasa de falsos positivos; el autor describe la V2.1 como versión de producción anterior. Conviene elegir versión según la prioridad entre cobertura de ataques y ruido sobre entradas benignas.
- Cobertura de idiomas limitada a inglés y chino; el comportamiento en castellano u otros idiomas no está documentado.
- El autor registra problemas de exceso de rechazo en modelos de la familia: XSTest sube de 12 a 15 y WildGuard FPR de 0,0384 a 0,0452 en la V2.1, lo que indica falsos positivos apreciables en entradas benignas ambiguas.
- La salida es JSON estricto; un fallo de parseo cuenta como acierto mediante la regla explícita del conjunto de evaluación, por lo que el pipeline consumidor debe manejar respuestas malformadas.
- Las categorías de "contenido político sensible" pueden producir decisiones de bloqueo con carga valorativa; conviene revisar la política antes de usarla como filtro automático en producción.
- Restricciones de licencia: Apache 2.0 en los pesos declarados, sin información adicional sobre los datos de entrenamiento (oasst1, COIG) ni sobre condiciones de redistribución.
- No hay datos sobre longitud de contexto máxima; para entradas muy largas el comportamiento no está documentado.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/i1see1you/VirbiusGuard
- Modelo base: https://huggingface.co/Qwen/Qwen3Guard-Gen-0.6B
- Demo interactiva: https://www.virbius.cn/demo
- Ejecución rápida con Ollama: `ollama run i1see1you/virbiusguard:v2.2`
