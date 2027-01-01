# Nanthasit/sakthai-context-1.5b-tools-sft-v5

## Resumen

sakthai-context-1.5b-tools-sft-v5 es un adaptador LoRA (QLoRA, 4-bit NF4, rango 16) entrenado por Nanthasit (House of Sak) sobre el modelo base Qwen/Qwen2.5-1.5B-Instruct para mejorar sus capacidades de *tool calling* o llamada a funciones. El modelo está orientado a la selección correcta de herramientas y a la generación estructurada de llamadas, en inglés exclusivamente, y se publica bajo licencia Apache 2.0 en Hugging Face.

Se trata de un fine-tune SFT que incorpora en el conjunto de entrenamiento (sakthai-cycle-suite-v1 v1.5.0) una pista de "irrelevancia" (irrelevance_no_tool) con 900 filas sin herramienta, sobremuestreada ×3, para que el modelo aprenda a no invocar funciones cuando la petición no lo requiere. La versión resultante obtiene un 89,62 % en BFCL v3 Non-Live Selection y un 59,56 % en BFCL v3 Non-Live AST, mientras que en su benchmark propio sakthai-bench-v2 alcanza un 88,4 % de selección correcta y un 31,3 % de coincidencia estricta.

El modelo es relevante ahora como ejemplo de ajuste ligero y económico (entrenado en una única GPU Kaggle T4, 729 pasos, unas 4 horas) que logra capacidad de selección de herramientas comparable a alternativas más grandes, si bien su precisión en la generación exacta de argumentos (AST estricto) sigue siendo el punto débil. además, el propio autor lo marca como obsoleto y recomienda migrar a la versión v7.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer decoder-only sobre Qwen/Qwen2.5-1.5B-Instruct, con adaptador LoRA (QLoRA 4-bit NF4, rango 16) |
| Parametros totales | 1.5B (modelo base Qwen2.5-1.5B-Instruct) |
| Parametros activos | no disponible (no es MoE) |
| Longitud de contexto | 1024 tokens durante el entrenamiento (límite de secuencia usado); la ventana nativa del modelo base no se detalla en la información disponible |
| Tipos de cuantizacion | QLoRA 4-bit NF4 para el entrenamiento; el adaptador se distribuye en safetensors en fp16; no se documentan GGUF ni cuantizaciones listas para inferencia |
| Idiomas soportados | inglés (en) |
| Licencia | Apache 2.0 |
| Formato de pesos | safetensors (adaptador LoRA compatible con la librería peft) |

## Arquitectura y entrenamiento

El modelo parte de Qwen2.5-1.5B-Instruct, un transformer decoder-only de 1.5B parámetros, y se entrena mediante QLoRA con cuantización 4-bit NF4 y rango 16, aplicando LoRA/rsLoRA sobre las capas del modelo base congelado. El ajuste se realiza con la librería TRL (SFT trainer) sobre el dataset Nanthasit/sakthai-cycle-suite-v1 en su versión v1.5.0. El entrenamiento se llevó a cabo en una única GPU Kaggle T4 con precisión fp16, batch efectivo 1×16, secuencia de 1024 tokens, 2 épocas, paralelismo ×2 y tasa de aprendizaje 2e-4, completando 729 pasos en 4 horas y 3 minutos con una pérdida final de train_loss 0.774, precisión de token en evaluación de 0.881, cero NaNs y cero fugas de datos (leak-check).

La innovación principal es el uso de la pista `irrelevance_no_tool` en el dataset v1.5.0, con 900 filas de solicitudes sin herramienta sobremuestreadas ×3, para reforzar la capacidad de abstención ante peticiones irrelevantes. La hipótesis del autor, sin embargo, fue rechazada: frente a la versión v3, la selección en bench-v2 bajó de 90,2 a 88,4, los held-out tools pasaron de 85,4 a 78,0 y BFCL v3 AST cayó de 61,4 a 59,6, aunque la irrelevancia en BFCL mejoró ligeramente (55,8 → 59,6). La conclusión documentada es que el sobremuestreo de irrelevancia diluye la capacidad de llamada a herramientas en modelos de 1.5B.

## Capacidades

- Generación de texto conversacional en inglés con formato de chat compatible con el template del modelo base.
- Tool calling / function calling: selección de la herramienta correcta entre varias opciones con un 89,62 % en BFCL v3 Non-Live Selection.
- Generación de argumentos en formato estructurado, aunque con menor precisión estricta (59,56 % AST non-live macro).
- Llamadas paralelas (paralelismo ×2 en entrenamiento y "strongest parallel calls" en la familia, según el autor).
- Capacidad de abstención: decidir no invocar ninguna herramienta cuando la petición no lo requiere (pista de irrelevancia).
- Generalización a herramientas no vistas durante el entrenamiento: 78,0 % en held-out tools (n=41).
- Multi-turno conversacional limitado por el contexto de entrenamiento (1024 tokens).
- No soporta visión, audio ni razonamiento multimodal.

## Casos de uso

- Asistente de API en aplicaciones de un solo turno: el modelo selecciona con alta fiabilidad la función adecuada a partir de un esquema de herramientas descrito en el prompt, adecuado como router ligero en backends que ya validan los argumentos posteriormente.
- Enrutado de peticiones en un chatbot de atención al cliente: para la mayoría de consultas maneja correctamente la elección de herramienta (89,62 % de selección), reduciendo costes de inferencia frente a modelos de 7B o mayores.
- Prototipado en entornos con recursos limitados: el adaptador pesa 0,1 GB y puede cargarse sobre Qwen2.5-1.5B-Instruct en una GPU de consumo de 8-16 GB o incluso en CPU con cuantización del modelo base, lo que permite iterar rápido en cuadernos Kaggle T4.
- Integración en pipelines con formato JSON y validación estricta: como los argumentos no siempre salen exactos (31,3 % strict en bench-v2), resulta útil como primera capa de selección seguida de un validador o de un modelo mayor para corregir argumentos.
- Agentes multi-paso sencillos en entornos controlados: dado que el entrenamiento usó secuencias de 1024 tokens, sirve para flujos de 2-4 pasos con estados cortos, por ejemplo consulta → acción → respuesta.
- Evaluación comparativa de adaptadores: el modelo incluye puntuaciones publicadas en BFCL v3 y sakthai-bench-v2, por lo que es un buen punto de partida para comparar técnicas de QLoRA o de sobremuestreo de "no-tool".
- Filtro previo en asistentes para descartar peticiones sin necesidad de herramienta: la inclusión de la pista de irrelevancia, aunque diluye otras métricas, aporta una tasa moderada de abstención correcta útil en un router.

## Benchmarks y rendimiento

Datos declarados por el autor (métricas no verificadas externamente, según el campo `verified: false`).

| Benchmark | Métrica | Valor |
|---|---|---|
| SakThai Bench v2 | Overall Selection | 88,4 |
| SakThai Bench v2 | Overall Strict | 31,3 |
| SakThai Bench v2 | Held-Out Tools (n=41) | 78,0 |
| BFCL v3 (n=1240) | Non-Live Selection | 89,62 |
| BFCL v3 (n=1240) | Non-Live AST macro | 59,56 |
| BFCL v3 (n=1240) | Overall AST micro | 61,21 |

Los benchmarks se evaluaron en GPU Kaggle T4 con 500 filas en sakthai-bench-v2 y 1240 filas en BFCL v3. Como referencia interna del autor, la versión v3 de este mismo adaptador obtendría 90,2 de selección en bench-v2, 85,4 en held-out y 90,9/61,4 en BFCL v3, lo que indica que v5 es peor en el cómputo global.

## Requisitos de hardware

- VRAM estimada para inferencia: el adaptador es de 0,1 GB; el modelo base Qwen2.5-1.5B-Instruct en fp16 ocupa aproximadamente 3 GB de pesos, y en cuantización 4-bit (8 bits o GGUF q4) en torno a 1 GB, por lo que cabe con holgura en cualquier GPU de consumo.
- GPU recomendadas: cualquier RTX 30xx/40xx con 8 GB o más; también funciona en Kaggle T4 (16 GB). Para producción a escala, una A10G o L4 con 24 GB es suficiente para desplegar varias instancias; en H100/A100 se podría ejecutar con batching alto para throughput.
- Cabe en consumer GPU: sí, en todas las RTX o GPUs integradas con al menos 4-6 GB, e incluso en CPU con llama.cpp si se cuantiza el modelo base.
- Opciones de despliegue: PEFT (con Transformers), vLLM (admitiendo adaptadores LoRA), llama.cpp si se convierte a GGUF, Ollama si se integra el modelo base y el adaptador convertidos. TGI también soporta modelos con adaptadores, aunque la model card no lo documenta explícitamente.
- Latencia y throughput estimados: no disponible en la información proporcionada; el entrenamiento usó batch 1×16 en T4, pero no se publicaron cifras de inferencia.

## Comparativa con modelos similares

| Modelo | Tamaño | Tipo | BFCL v3 AST | BFCL no-call | Licencia | Disponibilidad |
|---|---|---|---|---|---|---|
| sakthai-context-1.5b-tools-sft-v5 (este modelo) | 1.5B | Adaptador LoRA | 59,56 % | no disponible | Apache 2.0 | Hugging Face (marcado como obsoleto) |
| sakthai-context-1.5b-tools-sft-v7 | 1.5B | Adaptador LoRA | 65,6 % | 72,5 % | Apache 2.0 | Hugging Face (recomendado por el autor) |
| sakthai-context-3b-merged-v8.1 | 3B | Pesos completos | 86,5 % | 78,8 % | No comercial (Qwen Research) | Hugging Face + GGUF |
| SakThai-4B-V9 | 4B | Adaptador LoRA | 91,1 % | 88,75 % | Apache 2.0 | Hugging Face + GGUF |
| Qwen2.5-1.5B-Instruct (base) | 1.5B | Modelo completo | no disponible en la información | no disponible | Apache 2.0 | Hugging Face |

La comparación anterior se limita a la propia familia SakThai y al modelo base, ya que no se han publicado en la información disponible resultados equivalentes de modelos de terceros como Qwen3-1.7B o Gemma-2-2B en BFCL v3 AST. el autor indica que SakThai-4B-V9 es "about equal to plain Qwen3-4B" en su test, lo que sugiere que el nivel del modelo base ya es competitivo con adaptadores bien ajustados.

## Limitaciones y advertencias

- El propio autor marca este modelo como obsoleto (deprecated) y recomienda usar sakthai-context-1.5b-tools-sft-v7 en su lugar.
- Sesgo conocido: el sobremuestreo de la pista de irrelevancia ×3 empeoró el rendimiento de tool calling (selección 88,4 vs 90,2; held-out 78,0 vs 85,4), por lo que el modelo tiende a pecar de prudente y a no llamar herramientas cuando sí debería.
- Riesgo de argumentos mal formados: solo un 31,3 % de coincidencia estricta en sakthai-bench-v2 y 59,56 % de AST en BFCL v3 implican una tasa alta de invocaciones cuyos argumentos no coinciden exactamente con la referencia; en producción conviene validar el JSON y los parámetros.
- Limitación de idioma: entrenado y evaluado solo en inglés; no se contempla el castellano ni otros idiomas, aunque el modelo base sí sea multilingüe.
- Ventana de contexto de entrenamiento limitada a 1024 tokens; no hay evidencia de generalización a contextos largos más allá de esa longitud.
- Licencia Apache 2.0 permisiva para uso comercial, aunque el dataset de entrenamiento (sakthai-cycle-suite-v1) podría tener sus propios términos no detallados en la información disponible.
- Métricas no verificadas externamente: todos los valores de `model-index` llevan `verified: false`; los métodos de evaluación (scorer propio) no son los oficiales de BFCL, lo que puede inflar ligeramente los resultados.
- Al ser un adaptador LoRA, requiere cargar el modelo base Qwen2.5-1.5B-Instruct y aplicar el adaptador con PEFT; no es directamente utilizable sin Transformers/PEFT o una conversión previa a GGUF.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/Nanthasit/sakthai-context-1.5b-tools-sft-v5
- Modelo base: https://huggingface.co/Qwen/Qwen2.5-1.5B-Instruct
- Dataset de entrenamiento: https://huggingface.co/datasets/Nanthasit/sakthai-cycle-suite-v1
- Leaderboard SakThai: https://huggingface.co/spaces/Nanthasit/sakthai-leaderboard
- Adaptador recomendado (v7): https://huggingface.co/Nanthasit/sakthai-context-1.5b-tools-sft-v7
- Modelo flagship de la familia (4B V9): https://huggingface.co/Nanthasit/sakthai-context-4b-tools-sft-v9
- Versión GGUF del flagship: https://huggingface.co/Nanthasit/SakThai-4B-V9-GGUF
- Modelo 3B v8.1: https://huggingface.co/Nanthasit/sakthai-context-3b-merged-v8.1
- Modelo 0.5B v8: https://huggingface.co/Nanthasit/sakthai-context-0.5b-merged-v8
- BFCL v3 (referencia): https://github.com/ShishirPatil/gorilla/tree/main/berkeley-function-calling-leaderboard
