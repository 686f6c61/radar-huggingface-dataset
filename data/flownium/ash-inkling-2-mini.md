# Flownium/ASH-Inkling-2-Mini

## Resumen

ASH-Inkling-2-Mini es un derivado del checkpoint Inkling-2-Mini de Thinking Machines Lab, publicado por Flownium, que combina los pesos originales con una capa de generación de texto denominada Activation Snapshot Halting (ASH). ASH es un mecanismo de parada adaptativa que permite al modelo decidir, durante la decodificación, cuántas pasadas recurrentes ejecutar por token, reduciendo el coste computacional en lugar de ejecutar siempre la profundidad completa. El modelo base es un transformer con arquitectura MoE y capas recurrentes de profundidad adaptativa, con 26.388.646.440 parámetros totales según los safetensors del repositorio.

La relevancia de esta ficha radica en que el wrapper ASH reporta una aceleración de 6,33× en latencia de decodificación (de 204,4 ms/token a 32,3 ms/token) manteniendo la misma calidad bajo tolerancia de perplejidad del 1%, según las mediciones del autor en una NVIDIA RTX PRO 6000 Blackwell. No obstante, los propios datos del autor muestran que la parada temprana adaptativa apenas reduce el número medio de pasadas (de 3,00 a 2,96) y degrada la precisión en GSM8K y HumanEval, por lo que la ganancia real proviene del wrapper de profundidad fija, no del gate adaptativo.

El modelo se distribuye en formato safetensors cuantizado a 8 bits con modelopt, bajo licencia Apache 2.0, y está pensado para generación de texto y conversación. La información sobre idiomas soportados no está disponible en la model card.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer MoE con capas recurrentes de profundidad adaptativa (adaptive-depth, inkling2_loop) |
| Parametros totales | 26.388.646.440 |
| Parametros activos | no disponible |
| Longitud de contexto | no disponible |
| Tipos de cuantizacion | 8-bit (modelopt); pesos en safetensors |
| Idiomas soportados | no disponible |
| Licencia | Apache 2.0 |
| Formato de pesos | safetensors |

## Arquitectura y entrenamiento

El modelo base Inkling-2-Mini emplea una arquitectura MoE con un mecanismo de recurrencia por capas (inkling2_loop) que ejecuta tres pasadas recurrentes por token en su configuración nativa. Sobre esa base, el wrapper ASH introduce un gate de parada que evalúa, tras la primera y la segunda pasada, si merece la pena continuar hasta la tercera. La calibración del gate se distribuye en `ash_calibration.json` y se aplica por defecto en el modo `auto`.

No se dispone de información sobre el número de tokens de entrenamiento, la composición del dataset ni si hubo RLHF o DPO en la model card proporcionada. La innovación técnica destacable es el propio mecanismo ASH: el autor reporta que, tras corregir una discrepancia entre CUDA graph replay y decodificación eager, ambos caminos generan tokens idénticos y una diferencia máxima de logits forzados por teacher forcing de cero en seis casos. El wrapper requiere el paquete `ash-halting` y Transformers 5.24.1.

## Capacidades

- Generación de texto autoregresiva y conversación multi-turno (pipeline text-generation, tag conversational).
- Razonamiento matemático: la model card reporta 48/64 en GSM8K 4-shot con profundidad completa.
- Generación de código: 29/32 pass@1 en los primeros 32 problemas de HumanEval con profundidad completa.
- Decodificación con profundidad adaptativa: modos `auto`, `ash` (gate activo) y `off` (profundidad fija).
- Compatibilidad con CUDA graph replay y decodificación eager, con paridad de tokens verificada.
- Soporte de completion, chat y streaming según la comprobación de serving del autor.
- Tool calling, function calling, agentes y capacidades multimodales: no disponible en la información proporcionada.
- Capacidades multilingües: no disponible.

## Casos de uso

- Generación de texto en producción con latencia reducida: el wrapper de profundidad fija reduce la latencia de 204,4 a 32,3 ms/token en RTX PRO 6000, lo que lo hace adecuado para servicios interactivos donde el coste por token es crítico.
- Razonamiento matemático asistido: con 75% en GSM8K 4-shot, puede emplearse en tutores o validadores de problemas aritméticos de complejidad media, aceptando la degradación a 67,2% si se activa el gate rápido.
- Generación de código en pipelines de CI/CD: 90,6% pass@1 en HumanEval permite integrarlo en herramientas de autocompletado o generación de tests, con la cautela de que la muestra evaluada es de solo 32 problemas.
- Chat conversacional: el pipeline text-generation y el tag conversational lo habilitan para asistentes multi-turno, siempre que se valide el contexto real disponible (no publicado).
- Experimentación en investigación sobre halting adaptativo: el repositorio incluye calibración, benchmarks y scripts reproducibles, útil para estudiar trade-offs entre profundidad y calidad.
- Despliegue en hardware Blackwell: probado en RTX PRO 6000 Blackwell Server Edition, encaja en entornos con GPU de数据中心 de gama alta.
- Evaluación comparativa de wrappers de decodificación: sirve como caso de estudio de cómo un wrapper puede acelerar inferencia sin cambiar pesos.

## Benchmarks y rendimiento

| Benchmark | Full depth | Fastest gated setting | Notas |
|---|---:|---:|---|
| GSM8K 4-shot (primeros 64 problemas) | 48/64 (75,0%) | 43/64 (67,2%) | Una pasada greedy, muestra pequeña |
| HumanEval pass@1 (primeros 32 problemas) | 29/32 (90,6%) | 28/32 (87,5%) | Una pasada greedy, muestra pequeña |
| Latencia batch 1 | 31,4 ms/token | 31,7 ms/token | RTX PRO 6000 Blackwell |
| Latencia batch 8 | 190,8 ms/token | 189,2 ms/token | RTX PRO 6000 Blackwell |
| Pasadas medias por token | 3,00 | 2,96 | Gate apenas reduce profundidad |
| Ratio de perplejidad | 1,000× | 1,016× | Tolerancia del 1% |

| Ruta de decodificación | Latencia | Velocidad relativa |
|---|---:|---:|
| Native Inkling `model.generate()` | 204,4 ms/token | 1,00× |
| Inkling con ASH, profundidad fija | 32,3 ms/token | 6,33× |

Los datos provienen de un único prompt, 24 pasos de decodificación tras warm-up, batch de uno y tres pasadas recurrentes, en una RTX PRO 6000 Blackwell. El autor advierte que son mediciones preliminares de aproximadamente 10 horas de GPU y muestras pequeñas.

## Requisitos de hardware

- VRAM estimada: el repo pesa 20,2 GB en safetensors 8-bit, por lo que se necesita al menos ~20-22 GB de VRAM para cargar los pesos, más overhead de activaciones y KV cache.
- GPU recomendadas: NVIDIA RTX PRO 6000 Blackwell (probada por el autor), A100 40/80 GB, H100, y GPUs consumer de 24 GB como RTX 4090 o RTX 3090 podrían ajustar con cuantización adicional no documentada.
- Cabe en consumer GPU de 24 GB solo si se reduce el contexto o se aplica cuantización más agresiva, no verificada en la información disponible.
- Opciones de despliegue: el wrapper oficial usa el paquete `ash-halting` con Transformers 5.24.1 y `ash_generate.py`; no se documenta soporte para vLLM, llama.cpp, Ollama o TGI.
- Latencia y throughput: 32,3 ms/token en batch 1 y 190,8 ms/token en batch 8 con profundidad fija en RTX PRO 6000 Blackwell.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | GSM8K | HumanEval | Licencia | Disponibilidad |
|---|---|---|---|---|---|---|
| ASH-Inkling-2-Mini | 26,4B | no disponible | 75,0% (64 problemas) | 90,6% (32 problemas) | Apache 2.0 | Hugging Face |
| Inkling-2-Mini (upstream) | no disponible | no disponible | no disponible | no disponible | no disponible | Hugging Face |
| Alternativas de mismo tamaño | no disponible | no disponible | no disponible | no disponible | no disponible | no disponible |

No se dispone de datos de benchmarks del checkpoint upstream ni de modelos comparables en la información proporcionada, por lo que la comparativa cuantitativa no está disponible.

## Limitaciones y advertencias

- El gate adaptativo apenas reduce el número de pasadas (3,00 a 2,96) y degrada GSM8K en 5 problemas y HumanEval en 1, por lo que la ganancia de velocidad proviene del wrapper de profundidad fija, no de la parada temprana.
- Las muestras de benchmark son pequeñas (64 problemas GSM8K, 32 HumanEval) y de una sola ejecución greedy, con baja significancia estadística.
- No se documentan sesgos conocidos, riesgo de alucinación ni comportamiento multilingüe en la model card.
- La longitud de contexto no está publicada, lo que impide garantizar conversaciones multi-turno largas.
- El wrapper solo cubre generación de texto; otras capacidades del modelo base deben consultarse en la model card upstream.
- Requiere CUDA, el paquete `ash-halting` y Transformers 5.24.1, lo que limita la portabilidad a stacks estándar de inferencia.
- Licencia Apache 2.0 permite uso comercial, pero conviene revisar la licencia y política de uso del modelo upstream Inkling-2-Mini.
- La cuantización 8-bit con modelopt puede introducir degradación adicional no cuantificada en la información disponible.

## Enlaces

- Hugging Face: https://huggingface.co/Flownium/ASH-Inkling-2-Mini
- Model card upstream: https://huggingface.co/thinkingmachines/Inkling-2-Mini
- Checkpoint upstream (revisión): https://huggingface.co/thinkingmachines/Inkling-2-Mini/tree/c9d028302cd0f035fdf8e7e91f089a4ce94d2195
- Licencia: https://huggingface.co/Flownium/ASH-Inkling-2-Mini/blob/main/LICENSE
- Calibración: https://huggingface.co/Flownium/ASH-Inkling-2-Mini/blob/main/ash_calibration.json
- Benchmark de latencia: https://huggingface.co/Flownium/ASH-Inkling-2-Mini/blob/main/evaluation/bench_inkling_fixed.json
- Resultados de precisión: https://huggingface.co/Flownium/ASH-Inkling-2-Mini/blob/main/evaluation/accuracy_Inkling-2-Mini.json
- Comparación de grafos: https://huggingface.co/Flownium/ASH-Inkling-2-Mini/blob/main/evaluation/inkling_graph_diag_fixed.json
- Comprobación de serving: https://huggingface.co/Flownium/ASH-Inkling-2-Mini/blob/main/evaluation/serve_inkling.json
- Piloto del gate: https://huggingface.co/Flownium/ASH-Inkling-2-Mini/blob/main/evaluation/pilot_inkling.json
- Repositorio del wrapper: https://github.com/itsflownium/ash
- Código de benchmark: https://github.com/itsflownium/ash/blob/e462ecdda1a81f68a329ac3e15b90fd951088c64/benchmarks/bench_overhead.py
