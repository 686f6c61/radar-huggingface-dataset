# AaronsTrust/DAI-0.5B-v8

## Resumen

DAI-0.5B-v8 es un adaptador LoRA (PEFT) publicado por AaronsTrust (DAMNIT AI LLC) para la línea DAI-0.5B. No es un modelo independiente: debe cargarse junto al modelo base de 0,5B indicado en `adapter_config.json`, de la clase Qwen2.5-0.5B, con tokenizador Qwen2 y una longitud de contexto declarada de 131.072 tokens. Su propósito es añadir capacidades conversacionales y de tareas estructuradas (aritmética, secuencias, comparación, conversión, recuerdo e instrucciones) sobre un modelo base pequeño, con un enfoque explícito de inferencia local y sin salida de datos ("zero-egress", "offline").

El modelo se presenta como parte de una línea construida internamente por DAMNIT AI LLC sobre sus propios kernels DAI, con la afirmación de coste cero por token (sin servicios externos de IA ni tarifas por token durante la construcción, entrenamiento o pruebas). El adaptador tiene un rango LoRA de 64 y se distribuye en formato safetensors junto con el tokenizador y un recibo de evaluación (`receipts/record_dai05b_v8_a100.json`) que documenta una puntuación de 932/1000 en la suite interna `dai-v1-heldout-1k`.

Es relevante ahora porque propone un caso de uso muy concreto: adaptar un modelo de 0,5B para despliegue totalmente local y sin fuga de datos, con trazabilidad de evaluación mediante recibos verificables y un verificador público en GitHub. La licencia es propia (Damnit Commercial Licence 1.0) y el modelo base conserva la licencia Apache-2.0 de Qwen.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Adaptador LoRA (PEFT) sobre modelo base de la clase Qwen2.5-0.5B (transformer decoder-only) |
| Parametros totales | No disponible (adaptador LoRA de rango 64; el modelo base es de clase 0,5B) |
| Parametros activos | No aplica (no es MoE) |
| Longitud de contexto | 131.072 tokens (según la model card) |
| Tipos de cuantizacion | No disponible (el recibo de evaluación usa bf16) |
| Idiomas soportados | Inglés (en) |
| Licencia | Damnit Commercial Licence 1.0 (licencia propia); el modelo base Qwen conserva Apache-2.0 |
| Formato de pesos | safetensors (adaptador LoRA PEFT) + tokenizador Qwen2 (tokenizer.json, vocab.json, merges.txt, etc.) |

## Arquitectura y entrenamiento

El artefacto es un adaptador LoRA de rango 64 con módulos objetivo definidos en `adapter_config.json`, pensado para aplicarse sobre un modelo base de la clase Qwen2.5-0.5B con tokenizador Qwen2 y plantilla de chat. El repositorio incluye el tokenizador completo y los ficheros de configuración necesarios para cargar el adaptador con `transformers` y `peft`. No se especifican en la información disponible el número de tokens de entrenamiento, la composición del dataset ni si se emplearon técnicas de RLHF o DPO.

La model card indica que los modelos DAI se construyen internamente sobre kernels propios ("DAI kernels") y que no se utiliza ningún servicio externo de IA ni coste por token en construcción, entrenamiento o pruebas. La evaluación documentada se realizó con `transformers + peft` en bf16, decodificación greedy y plantilla de chat aplicada, sobre un conjunto de prueba con hash SHA-256 `d40deb15a792eb8d0f58a739c31c7090128d434fea597009f79619e74b976841`. No se detallan innovaciones técnicas adicionales como decodificación especulativa o atención lineal.

## Capacidades

- Generación de texto conversacional en inglés, con plantilla de chat.
- Aritmética básica: 288/300 tareas resueltas en la categoría "arithmetic" del recibo.
- Tareas de secuencias: 149/150 en la categoría "sequence".
- Comparación de elementos: 97/100 en "compare".
- Conversión entre formatos o unidades: 82/100 en "convert".
- Recuerdo / recall de información: 121/150 en "recall".
- Seguimiento de instrucciones: 100/100 en "instruction".
- Comportamiento de honestidad declarado: 95/100 en "honesty".
- Enfoque de despliegue local y sin salida de datos ("zero-egress", "offline", "local-llm").
- Soporte de tool calling / function calling: no disponible en la información proporcionada.
- Soporte de agentes y razonamiento multi-paso: no disponible.
- Capacidades multilingües: solo inglés declarado.
- Capacidades especiales (modo thinking, visión, audio): no disponibles.

## Casos de uso

- Asistente conversacional local sin salida de datos: el adaptador se carga sobre el modelo base de 0,5B en un entorno aislado y responde en inglés con plantilla de chat, manteniendo todo el tráfico dentro de la máquina, lo que encaja con la etiqueta "zero-egress".
- Automatización de cálculo aritmético en pipelines internos: con 288/300 tareas resueltas en la categoría de aritmética, puede usarse como componente de verificación o generación de respuestas numéricas simples en flujos de datos.
- Normalización y conversión de formatos: la categoría "convert" (82/100) permite emplearlo en tareas de transformación de unidades o formatos dentro de procesos batch, con validación posterior.
- Clasificación y comparación de registros: la categoría "compare" (97/100) lo hace adecuado para tareas de comparación de pares de elementos en procesos de deduplicación o control de calidad.
- Seguimiento de instrucciones en asistentes de escritorio: con 100/100 en "instruction", puede integrarse en herramientas locales que requieren obediencia estricta a instrucciones cortas y estructuradas.
- Evaluación reproducible y auditoría: el repositorio incluye recibos con SHA-256 del conjunto de prueba y del adaptador, lo que permite reproducir la evaluación en CI y auditar cambios entre versiones de la línea DAI-0.5B.
- Despliegue en entornos con requisitos de soberanía de datos: al no depender de servicios externos de IA, encaja en escenarios donde no se permite enviar datos a terceros.

## Benchmarks y rendimiento

Los únicos datos disponibles provienen del recibo interno `dai-v1-heldout-1k` (1.000 filas), con decodificación greedy, bf16, plantilla de chat aplicada y hash del conjunto de prueba `d40deb15a792eb8d0f58a739c31c7090128d434fea597009f79619e74b976841`.

| Suite | Filas | Puntuación |
|---|---|---|
| dai-v1-heldout-1k | 1000 | 932/1000 (93,2 %) |

| Categoría | Resueltas | Tareas |
|---|---|---|
| arithmetic | 288 | 300 |
| sequence | 149 | 150 |
| compare | 97 | 100 |
| convert | 82 | 100 |
| recall | 121 | 150 |
| instruction | 100 | 100 |
| honesty | 95 | 100 |

No se han publicado resultados de benchmarks estándar (MMLU, HumanEval, GSM8K u otros) en la información disponible.

## Requisitos de hardware

- VRAM estimada para inferencia: no disponible de forma explícita; al tratarse de un adaptador LoRA sobre un modelo base de clase 0,5B, el requisito dominante es el del modelo base, no el del adaptador (el repositorio ocupa 0,1 GB).
- GPU recomendadas: no disponible.
- Compatibilidad con GPU de consumo: no disponible de forma explícita; el tamaño del modelo base (clase 0,5B) sugiere que cabe en GPU de consumo, pero no se confirma en la información proporcionada.
- Opciones de despliegue: `transformers` + `peft` (método documentado en el recibo de evaluación). No se mencionan vLLM, llama.cpp, Ollama ni TGI.
- Latencia y throughput estimados: no disponibles.

## Comparativa con modelos similares

| Modelo | Parámetros | Contexto | Rendimiento | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| DAI-0.5B-v8 (adaptador LoRA sobre Qwen2.5-0.5B) | Clase 0,5B (adaptador rango 64) | 131.072 tokens (declarado) | 932/1000 en suite interna `dai-v1-heldout-1k` | Damnit Commercial Licence 1.0 + Apache-2.0 del base | Hugging Face (AaronsTrust) |
| Qwen2.5-0.5B (modelo base) | 0,5B | 131.072 tokens (según la model card del adaptador) | No disponible en esta ficha | Apache-2.0 | Hugging Face |
| Otras alternativas de 0,5B | No disponible | No disponible | No disponible | No disponible | No disponible |

No se dispone de datos de benchmarks comparables de otros modelos de 0,5B en la información proporcionada, por lo que la comparativa se limita al modelo base declarado.

## Limitaciones y advertencias

- No es un modelo independiente: requiere cargar el modelo base de la clase Qwen2.5-0.5B indicado en `adapter_config.json`; sin él, el adaptador no es utilizable.
- Sesgos conocidos: no disponibles en la información proporcionada.
- Riesgo de alucinación: no se documenta evaluación específica de alucinación; la categoría "honesty" obtiene 95/100 en la suite interna, pero no sustituye a una evaluación de alucinación en producción.
- Limitación de idioma: solo inglés declarado; no hay soporte multilingüe documentado.
- Limitación de contexto: el contexto de 131.072 tokens se atribuye al modelo base; no se documenta el comportamiento del adaptador en ventanas largas.
- Restricciones de licencia: la licencia propia Damnit Commercial Licence 1.0 debe revisarse en `LICENSE-WEIGHTS.txt`; el modelo base Qwen mantiene Apache-2.0 y sus términos de atribución.
- Evaluación: los resultados provienen de una suite interna (`dai-v1-heldout-1k`) y no de benchmarks estándar; no hay comparación pública con modelos de referencia.
- Adopción: el repositorio registra 0 descargas y 0 likes en el momento de la consulta, y el modelo fue creado y actualizado el 2026-12-18, por lo que no hay evidencia pública de uso en producción.
- Advertencia de producción: al ser un adaptador sobre un modelo de 0,5B, las capacidades de razonamiento complejo y generación de código no están documentadas.

## Enlaces

- Hugging Face: https://huggingface.co/AaronsTrust/DAI-0.5B-v8
- Todos los modelos DAI: https://huggingface.co/AaronsTrust
- Sitio, precios y licencia: https://damnit-ai.com
- Recibos públicos y verificador: https://github.com/Aaronstrust/dai-benchmarks
