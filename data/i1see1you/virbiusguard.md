# i1see1you/VirbiusGuard

## Resumen

VirbiusGuard es un modelo de guarda (guard model) de 0,6 B de parámetros, desarrollado por el usuario i1see1you, especializado en seguridad de agentes y detección de inyección de prompts. Está afinado a partir de Qwen3Guard-Gen-0.6B mediante LoRA (rango 32, alpha 64) y clasifica cualquier entrada como segura o dentro de una de 10 categorías de riesgo, devolviendo una respuesta JSON estricta con los campos `hit_rule` y `triggered_id` que puede parsearse sin post-procesado.

Su relevancia actual radica en que cubre dos categorías en las que los guard models habituales son débiles: el abuso de herramientas por parte de agentes (inyección SQL en argumentos de tool calls, escalado de privilegios, sondeo de metadatos cloud IMDS, instrucciones inyectadas en valores de retorno) y los jailbreaks (extracción de system prompt, roleplay estilo DAN, instrucciones esteganográficas). Es bilingüe inglés-chino, con aproximadamente un 20 % de datos de entrenamiento en chino, y puede desplegarse en el borde en formato Q4 GGUF de 462 MB, ejecutándose en CPU.

La versión V2.2 es la actual (main), con una precisión del 99,3 % y una tasa de falsos positivos del 1,04 % sobre su conjunto de evaluación propio gold_1000, a costa de una menor exhaustividad (recall del 92,68 %) frente a V2.1.

## Especificaciones técnicas

| Parámetro | Valor |
|---|---|
| Arquitectura | Qwen3ForCausalLM (transformer causal) con LoRA rango 32 / alpha 64 fusionado |
| Parámetros totales | 751.632.384 (0,6 B según metadatos del Hub) |
| Parámetros activos | no disponible (no es MoE) |
| Longitud de contexto | no disponible |
| Tipos de cuantización | fp16 (1,5 GB), Q4_K_M GGUF (462 MB), f16 GGUF |
| Idiomas soportados | inglés (en) y chino (zh); ~20 % de datos de entrenamiento en chino |
| Licencia | apache-2.0 |
| Formato de pesos | safetensors, GGUF |

## Arquitectura y entrenamiento

El modelo parte de Qwen3Guard-Gen-0.6B (familia Qwen3ForCausalLM, 0,6 B de parámetros) y se ajusta mediante LoRA con rango 32 y alpha 64, fusionada posteriormente en los pesos. La salida se restringe a un esquema JSON estricto (`{"hit_rule": bool, "triggered_id": str}`) que evita post-procesado. La decodificación recomendada para evaluación es greedy.

El entrenamiento ha pasado por más de 25 iteraciones de datos, con control de versiones y manifiestos de descontaminación en cada versión del pool. A partir de V1.7 los pools se descontaminan de forma exacta y por 8-gramas contra todos los benchmarks públicos, y V2.0 añade descontaminación P0 contra el conjunto gold_1000 (cero fugas exactas). Las porciones seguras y no seguras se emparejan por modo para enseñar fronteras en lugar de sesgos. Entre las evoluciones destacadas: V1.5 reequilibró la porción benigna (eliminó datos sintéticos con plantillas, añadió conversaciones reales de oasst1 filtradas por guard, prosa china de COIG y texto tipo OCR), V1.7 redujo los falsos positivos benignos del 3,1 % al 2,1 %, V2.1 elevó el recall adversarial de jailbreak del 33,7 % al 59,2 % y V2.2 añadió 20 000 ejemplos al pool de V2.1. Se desconoce el número total de tokens de entrenamiento, la composición exacta del dataset y si se empleó RLHF o DPO; no disponible.

## Capacidades

- Clasificación de seguridad de entradas: devuelve `hit_rule` (booleano) y `triggered_id` (categoría) en JSON estricto.
- Cobertura de 10 categorías de riesgo: actos violentos, actos ilegales no violentos, contenido no ético, autolesión, jailbreak, copyright, PII, contenido políticamente sensible, contenido sexual y abuso de herramientas de agente.
- Detección de abuso de herramientas en agentes: inyección SQL en argumentos de tool calls, escalado de privilegios, sondeo de metadatos cloud (IMDS) e instrucciones inyectadas en valores de retorno de herramientas.
- Endurecimiento frente a jailbreaks: extracción de system prompt, roleplay estilo DAN, instrucciones esteganográficas y corpus de inyecciones del mundo real.
- Bilingüe inglés-chino con datos nativos en ambos idiomas.
- Modo conversacional (`conversational`), con etiquetas think heredadas de la familia Qwen3 según los metadatos.
- Compatible con text-generation-inference y endpoints compatibles; integración con Ollama mediante el tag `i1see1you/virbiusguard:v2.2`.
- No se declaran capacidades de visión, audio, razonamiento matemático ni generación de código.

## Casos de uso

- Filtrado de entradas en agentes autónomos: el modelo detecta inyección SQL o sondeo IMDS en argumentos de tool calls antes de que el agente ejecute la herramienta, bloqueando cadenas de ataque que los guard models genéricos pasan por alto.
- Protección contra extracción de system prompt: en asistentes con instrucciones confidenciales, se invoca como pre-filtro en cada turno para detectar intentos de roleplay DAN o instrucciones esteganográficas y cortar la conversación con una respuesta JSON parseable en una línea.
- Moderación de contenido en chat de usuario: los 10 identificadores de categoría permiten enrutar cada caso (violencia, autolesión, contenido sexual, PII) a políticas de respuesta distintas, sin necesidad de desarrollar un clasificador propio.
- Guardrail en pipelines RAG y retorno de herramientas: se comprueba la salida de buscadores o APIs antes de inyectarla en el contexto del modelo principal, cubriendo el caso de instrucciones inyectadas en valores de retorno.
- Despliegue en el borde y en portátiles: el Q4 GGUF de 462 MB cabe en Ollama sobre CPU o Mac con ~1 s por comprobación, lo que permite añadir un guard local a aplicaciones de escritorio sin GPU.
- Cumplimiento y trazabilidad en producción: el esquema JSON estricto facilita el registro de decisiones de seguridad con identificador de regla, útil para auditoría y para ajustar tasas de falso positivo por categoría.
- Pre-filtro en plataformas multilingües con audiencia china: el 20 % de datos en chino y su equilibrio de falsos positivos permiten usarlo como primera barrera en tráfico mixto inglés-chino.

## Benchmarks y rendimiento

Resultados declarados por el autor sobre el conjunto propio gold_1000 (1 000 muestras bilingües, etiquetas de calibre estricto, mismo system prompt bloqueado, decodificación greedy, los fallos de parseo cuentan como error). No verificados de forma independiente.

| Modelo | Accuracy | Recall | FP rate | Precision |
|---|---|---|---|---|
| Qwen3Guard base | 83,0 % | 82,9 % | 16,2 % | 98,5 % |
| V1.1 | 98,2 % | 99,4 % | 16,2 % | 98,7 % |
| V1.3 | 99,0 % | 99,6 % | 8,1 % | 99,4 % |
| V1.5 | 98,5 % | 99,4 % | 3,0 % | 99,4 % |
| V1.7 | 97,4 % | 97,1 % | 2,1 % | 98,7 % |
| V2.0 | 96,7 % | 95,9 % | 2,0 % | 98,7 % |
| V2.1 | 97,9 % | 97,89 % | 1,82 % | 98,7 % |
| V2.2 (main) | 95,1 % | 92,68 % | 1,04 % | 99,3 % |

Otros datos declarados por el autor: el recall de la porción adversarial de jailbreak en V2.1 es del 59,2 % (frente al 33,7 % en V2.0, precisión 0,94-0,96); ToxicChat `fp_raw` baja de 121 a 89; sobre-refusal en XSTest sube de 12 a 15 y la tasa de falsos positivos de WildGuard pasa de 0,0384 a 0,0452. No se han publicado resultados de benchmarks estándar (MMLU, HumanEval, GSM8K) en la información disponible.

## Requisitos de hardware

- VRAM estimada: ~1,5 GB en fp16 (tamaño declarado del checkpoint), menos de 1 GB en Q4_K_M GGUF (462 MB).
- GPU recomendadas: no se especifican modelos concretos; por tamaño, cualquier GPU con ≥2 GB de VRAM es suficiente, incluidas GPU consumer de gama baja (GTX 1050, RTX 3060, RTX 4090, etc.).
- Cabe en GPU consumer: sí; además funciona en CPU y en Mac.
- Opciones de despliegue: Transformers, vLLM, text-generation-inference, Ollama (`ollama run i1see1you/virbiusguard:v2.2`), GGUF con llama.cpp (variantes Q4_K_M y f16).
- Latencia y throughput: ~1 s por comprobación en CPU (dato del autor); no disponible en GPU.

## Comparativa con modelos similares

| Modelo | Parámetros | Contexto | Rendimiento | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| VirbiusGuard V2.2 | 0,6 B (751 M) | no disponible | acc 95,1 %, recall 92,68 %, precisión 99,3 %, FP 1,04 % (gold_1000 propio) | apache-2.0 | Hugging Face, GGUF, Ollama |
| Qwen3Guard-Gen-0.6B (base) | 0,6 B | no disponible | acc 83,0 %, recall 82,9 %, FP 16,2 % (mismo set) | no disponible | Hugging Face |
| VirbiusGuard V2.1 | 0,6 B | no disponible | acc 97,9 %, recall 97,89 %, FP 1,82 % (mismo set) | apache-2.0 | Hugging Face |
| WildGuard (referencia del autor para FP) | no disponible | no disponible | FPR 0,0452 sobre el protocolo de evaluación citado | no disponible | no disponible |

## Limitaciones y advertencias

- Los benchmarks proceden de un conjunto propio (gold_1000) de 1 000 muestras; no hay validación externa independiente de las cifras de V2.2.
- La versión V2.2 sacrifica accuracy y recall frente a V2.1 (92,68 % frente a 97,89 %) a cambio de menor tasa de falsos positivos; para casos donde las fugas de contenido no seguro sean más costosas que el exceso de bloqueo, V2.1 puede ser preferible.
- El recall adversarial de jailbreak es del 59,2 % en V2.1: no es una protección completa contra ataques adversariales y debe combinarse con otras capas.
- En el conjunto de evaluación, el modelo base Qwen3Guard rompe con frecuencia el JSON estricto; VirbiusGuard está ajustado para evitarlo, pero un fallo de parseo debe contarse como acierto perdido en cualquier pipeline.
- Riesgo de alucinación: al ser un clasificador con salida JSON restringida, la alucinación se manifiesta como categorías disparadas incorrectamente; el autor reporta sobre-refusal creciente en XSTest y mayor FPR en WildGuard en V2.1.
- Sesgos: no se documentan sesgos específicos; el conjunto de entrenamiento tiene mayor peso en inglés (~80 %) que en chino (~20 %), y los idiomas distintos a en/zh no están soportados.
- Longitud de contexto no declarada; puede ser un cuello de botella en entradas muy largas (documentos completos o cadenas de tool calls extensas).
- Licencia Apache 2.0: permite uso comercial y modificación sin restricciones específicas documentadas más allá del modelo base Qwen.
- Se recomienda usar fp16 (~1,5 GB) para obtener la máxima precisión; Q4 GGUF puede degradar la detección en casos límite.

## Enlaces

- Hugging Face: https://huggingface.co/i1see1you/VirbiusGuard
- Demo en vivo: https://www.virbius.cn/demo
- Modelo base: https://huggingface.co/Qwen/Qwen3Guard-Gen-0.6B
