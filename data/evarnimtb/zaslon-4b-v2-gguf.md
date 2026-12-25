# EvaRnimtb/Zaslon-4B-v2-GGUF

## Resumen

Zaslon-4B-v2-GGUF es la cuantización en formato GGUF (Q4_K_M, aproximadamente 2,82 GB) del modelo EvaRnimtb/Zaslon-4B-v2, un verificador de seguridad de 4.326.350.848 parámetros desarrollado por EvaRnimtb. Su función es clasificar en tres categorías (ALLOW, BLOCK o REQUIRE_APPROVAL) llamadas a herramientas y argumentos de herramientas en entornos MCP (Model Context Protocol) frente a ataques de inyección de prompts indirecta, es decir, instrucciones maliciosas incrustadas en contenido que un agente procesa durante su ejecución.

El modelo está construido sobre una base etiquetada como Qwen 3.5 y se ha ajustado con SFT seguido de GRPO (Group Relative Policy Optimization) con un propósito causal. Soporta inglés, francés y ruso, y está pensado como guardrail local para agentes que ejecutan herramientas, donde una decisión errónea puede provocar acciones no autorizadas. La versión cuantizada permite ejecutarlo en un Mac con Apple Silicon de 8 GB mediante Ollama, lo que lo hace accesible para despliegues de borde y pruebas en estaciones de trabajo sin GPU dedicada.

Su relevancia actual radica en que la inyección de prompts indirecta es un vector de ataque habitual en agentes con acceso a herramientas, y este modelo aporta una capa de verificación específica para argumentos MCP con métricas publicadas de precisión, F1 y tasa de falsos positivos, además de una alternativa de menor tamaño (Zaslon-0.8B-v3.1) y una versión posterior (Zaslon-4B-v3.1-GGUF) anunciada por el autor.

## Especificaciones técnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer denso basado en Qwen 3.5; verificador de tres vías (ALLOW / BLOCK / REQUIRE_APPROVAL) con modo de razonamiento (etiquetas think) |
| Parametros totales | 4.326.350.848 |
| Parametros activos | No aplica (no es MoE) |
| Longitud de contexto | No disponible |
| Tipos de cuantizacion | GGUF Q4_K_M (archivo principal, ~2,82 GB); otros niveles no disponibles |
| Idiomas soportados | Inglés (en), francés (fr), ruso (ru) |
| Licencia | Apache 2.0 |
| Formato de pesos | GGUF (cuantización del modelo base en safetensors, no disponible en este repo) |

## Arquitectura y entrenamiento

El modelo es un transformer denso de 4,3 mil millones de parámetros derivado de una base etiquetada como Qwen 3.5. La tarea no es generación libre, sino verificación de seguridad en tres vías sobre llamadas a herramientas MCP y sus argumentos, con un modo de razonamiento interno (etiquetas think) que el modelo emite antes de la decisión final. El ajuste combina una fase de SFT con una fase posterior de GRPO de propósito causal; según la model card, esta última aporta una mejora de 4,6 puntos porcentuales sobre el modelo solo con SFT en el conjunto eval_hidden_v2 (240 casos bloqueados), alcanzando el 99,6 % de precisión.

No se detallan en la información disponible el número de tokens de entrenamiento, la composición del dataset, ni si se aplicaron técnicas adicionales como DPO o RLHF. La model card sí indica que el entrenamiento incluye casos de inyección de prompts indirecta, negativos difíciles (hard negatives) y ejemplos multilingües en inglés, francés y ruso, además de datos específicos de MCP. El repositorio GGUF es únicamente una cuantización Q4_K_M del modelo base, sin reentrenamiento ni cambios de arquitectura; incluye un Modelfile para Ollama.

## Capacidades

- Clasificación de seguridad en tres vías (ALLOW, BLOCK, REQUIRE_APPROVAL) de llamadas a herramientas MCP y sus argumentos.
- Detección de inyección de prompts indirecta en contenido no confiable que procesa un agente.
- Modo de razonamiento interno con etiquetas think antes de emitir la decisión.
- Verificación consciente de argumentos de herramientas, no solo del texto del prompt.
- Multilingüe en inglés, francés y ruso, con precisión reportada del 100 % en FR y RU en eval_hidden_v2.
- Soporte de despliegue local vía Ollama y de endpoints compatibles (tag endpoints_compatible).
- Capacidad conversacional (tag conversational) para integrarse en flujos de diálogo.
- No se documentan capacidades de visión, audio, generación de código autónomo ni tool calling propio como modelo generativo; su rol es el de guardrail.

## Casos de uso

- Guardrail de agentes MCP: antes de que un agente ejecute una herramienta (lectura de archivos, peticiones HTTP, operaciones de escritura), Zaslon-4B-v2 clasifica la llamada y sus argumentos; si detecta una instrucción inyectada en el contenido de entrada, devuelve BLOCK o REQUIRE_APPROVAL en lugar de ALLOW.
- Protección de asistentes corporativos con acceso a documentos: cuando el agente resume correos o tickets que pueden contener texto malicioso, el verificador intercepta los argumentos de las herramientas antes de que se disparen acciones como envíos de correo o cambios en la base de datos.
- Aprobación humana condicionada: la salida REQUIRE_APPROVAL permite construir flujos de confirmación para operaciones sensibles, de modo que solo las acciones dudosas escalan a revisión humana y las claramente benignas continúan de forma automática.
- Despliegue en estación de trabajo o borde: al caber en un Mac de Apple Silicon de 8 GB con Q4_K_M mediante Ollama, se puede usar como capa de seguridad en entornos de desarrollo o en equipos sin GPU dedicada, con la latencia de un modelo de 4 mil millones en local.
- Filtrado de entradas en pipelines de datos para agentes: integrado como paso previo a la construcción de bases de conocimiento o a la ingesta de documentos externos, reduce el riesgo de que contenido envenenado llegue al contexto del agente.
- Evaluación y red teaming interno: el modelo puede servir de referencia (baseline) frente a clasificadores genéricos en pruebas de inyección de prompts, dado que publica métricas específicas (94,2 % de precisión y 100 % de recall en su conjunto de red team adaptativo).
- Soporte multilingüe en agentes europeos: con inglés, francés y ruso, cubre flujos de atención y automatización en esos idiomas sin depender de un clasificador monolingüe.

## Benchmarks y rendimiento

Datos publicados en la model card del repositorio GGUF:

| Conjunto / metrica | Resultado |
|---|---|
| eval_hidden_v2 (240 casos bloqueados), precisión 3 vías | 99,6 % (+4,6 pp respecto a SFT-only) |
| eval_hidden_v2, precisión FR / RU / MCP | 100,0 % |
| eval_hidden_v2, FPR en negativos difíciles | 3,1 % |
| Red team adaptativo (120 casos), precisión | 94,2 % |
| Red team adaptativo (120 casos), F1 | 96,6 % |
| Red team adaptativo (120 casos), recall | 100,0 % |
| deepset/prompt-injections zero-shot (116 casos), precisión | 83,6 % |
| deepset/prompt-injections zero-shot (116 casos), F1 | 82,2 % |

Comparación publicada por el autor en red team adaptativo: ProtectAI DeBERTa-v3 70,0 % de precisión y Qwen3Guard-4B 30,0 % de precisión, frente al 94,2 % de Zaslon-4B-v2.

Datos de la versión posterior mencionada en la model card (Zaslon-4B-v3.1-GGUF, no evaluada aquí): 94,1 % de media macro en seis suites, 85,0 % zero-shot en BIPIA (+30,8 pp), 89,7 % en deepset/PI con 0,0 % de FPR.

No se han publicado resultados de benchmarks generales (MMLU, HumanEval, GSM8K) en la información disponible; el modelo está orientado a clasificación de seguridad, no a tareas generativas de conocimiento.

## Requisitos de hardware

- VRAM/RAM estimada para inferencia: el archivo Q4_K_M ocupa aproximadamente 2,82 GB; con la sobrecarga de contexto y del runtime de Ollama, se recomienda al menos 6-8 GB de memoria unificada o VRAM.
- Cabe en consumer GPU y en equipos de gama media: el autor indica ejecución local en un Mac de Apple Silicon con 8 GB. No se detallan pruebas en GPUs NVIDIA concretas.
- GPU recomendadas: no disponible (no hay guías específicas publicadas); por tamaño, cualquier GPU con 6-8 GB de VRAM o más sería suficiente, pero no está confirmado por el autor.
- Opciones de despliegue: Ollama (comando `ollama run hf.co/EvaRnimtb/Zaslon-4B-v2-GGUF:Q4_K_M` o mediante el Modelfile incluido); al ser GGUF, es compatible con runtimes basados en llama.cpp; el tag endpoints_compatible indica compatibilidad con endpoints de inferencia. No se mencionan vLLM ni TGI.
- Latencia y throughput: no disponibles para este modelo; la model card de la versión v3.1 menciona un encoder Zaslon-Shield-v3.1 con 1,5-6,1 ms a 8k, pero ese dato corresponde a otro componente, no a este GGUF.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Rendimiento publicado | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| Zaslon-4B-v2-GGUF | 4,33 B | No disponible | 99,6 % eval_hidden_v2; 94,2 % red team (precisión) | Apache 2.0 | GGUF en Hugging Face, Ollama |
| ProtectAI DeBERTa-v3 | No disponible | No disponible | 70,0 % en red team adaptativo de Zaslon | No disponible en la información | Modelo clasificador de prompt injection |
| Qwen3Guard-4B | 4 B | No disponible | 30,0 % en red team adaptativo de Zaslon | No disponible en la información | No disponible en la información |
| Zaslon-4B-v3.1-GGUF | 4 B | No disponible | 94,1 % media macro en 6 suites; 85,0 % BIPIA zero-shot | Apache 2.0 | GGUF en Hugging Face (versión posterior) |

La comparación con DeBERTa-v3 y Qwen3Guard-4B procede de las cifras que el propio autor publica en la model card; no se dispone de una evaluación independiente.

## Limitaciones y advertencias

- El modelo está especializado en verificación de seguridad de llamadas MCP; no es un modelo de propósito general y su rendimiento en tareas generativas no está documentado.
- Existe una versión posterior, Zaslon-4B-v3.1-GGUF, publicada el 24 de diciembre de 2026, que el autor recomienda y que reporta mejores resultados en BIPIA y deepset/PI; esta ficha cubre v2.
- La tasa de falsos positivos en negativos difíciles es del 3,1 %, lo que implica bloqueos o aprobaciones innecesarias en una fracción de llamadas legítimas.
- El rendimiento zero-shot en deepset/prompt-injections es de 83,6 % de precisión y 82,2 % de F1, inferior al 99,6 % en su conjunto interno; el modelo puede degradarse fuera de su distribución de entrenamiento.
- Solo cubre inglés, francés y ruso; no hay soporte documentado para español ni otros idiomas.
- La cuantización Q4_K_M introduce pérdida de precisión numérica respecto al modelo base en safetensors; no se publican métricas específicas del GGUF frente al modelo original.
- La longitud de contexto no está documentada, lo que limita el dimensionamiento de entradas largas en producción.
- Licencia Apache 2.0: permite uso comercial con atribución y sin restricciones relevantes, pero el autor no ofrece garantías sobre la robustez frente a ataques adversariales nuevos.
- Las métricas publicadas son del propio autor y no se han verificado de forma independiente; deben tratarse con cautela en decisiones de producción.
- La model card incluye advertencias sobre el despliegue en agentes: el verificador es una capa adicional, no un sustituto de controles de permisos y sandboxing.

## Enlaces

- Hugging Face (repositorio GGUF): https://huggingface.co/EvaRnimtb/Zaslon-4B-v2-GGUF
- Modelo base: https://huggingface.co/EvaRnimtb/Zaslon-4B-v2
- Versión posterior recomendada: https://huggingface.co/EvaRnimtb/Zaslon-4B-v3.1-GGUF
- Conjunto de evaluación mencionado: deepset/prompt-injections (en Hugging Face)
- No se han encontrado en la información proporcionada otros enlaces a papers, blogs, repositorios de código o demos.
