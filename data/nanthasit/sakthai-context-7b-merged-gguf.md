# Nanthasit/sakthai-context-7b-merged-GGUF

## Resumen

SakThai Context 7B merged (GGUF) es la cuantización en formato GGUF del checkpoint `Nanthasit/sakthai-context-7b-merged`, un modelo de 7.615.616.512 parámetros desarrollado por Nanthasit (Nanthasit Burankum) dentro de la familia SakThai. Se construye sobre Qwen2.5-7B-Instruct combinando el comportamiento de uso de herramientas de `sakthai-context-7b-tools` con la capacidad de contexto largo de `sakthai-context-7b-128k`, mediante un proceso de merge/continuación de entrenamiento.

El modelo está orientado a generación de texto, tool calling y function calling en inglés, y se distribuye como un único archivo Q8_0 de 8,10 GB pensado para inferencia en CPU o GPU mediante llama.cpp, Ollama o llama-cpp-python. Su relevancia práctica es limitada: la propia model card lo marca explícitamente como **deprecated** y advierte de que no debe usarse en producción, ya que el checkpoint base obtuvo un 0,6 % en BFCL v3 AST y un 5,7 % en sakthai-bench-v2 (modo estricto) en benchmarks BF16 verificados en diciembre de 2026. Se conserva únicamente por compatibilidad de linaje y archivo.

El repositorio tiene 830 descargas y 1 like, con licencia Apache 2.0 heredada de Qwen2.5-7B-Instruct. El autor recomienda migrar a los modelos SakThai posteriores (SakThai-4B-V9, sakthai-context-3b-merged-v8.1 o sakthai-context-0.5b-merged-v8) para casos de uso reales de tool calling.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer (base Qwen2.5-7B-Instruct), checkpoint merged con continuación de entrenamiento |
| Parametros totales | 7.615.616.512 |
| Parametros activos | No aplica (no es MoE) |
| Longitud de contexto | 4.096 tokens en los ejemplos de la model card (`-c 4096`, `n_ctx=4096`); capacidad de contexto largo heredada del linaje `sakthai-context-7b-128k`, sin cifra oficial confirmada en la ficha |
| Tipos de cuantizacion | Q8_0 (única publicada en este repositorio) |
| Idiomas soportados | Inglés (`en`) |
| Licencia | Apache 2.0 |
| Formato de pesos | GGUF (archivo `sakthai-context-7b-merged-Q8_0.gguf`, 8,10 GB); el checkpoint completo en safetensors reside en el repositorio principal `Nanthasit/sakthai-context-7b-merged` |

## Arquitectura y entrenamiento

El modelo parte de la arquitectura transformer densa de Qwen2.5-7B-Instruct (no es un MoE ni un modelo híbrido SSM) y se obtiene mediante un merge de dos checkpoints de la misma familia: `sakthai-context-7b-tools`, que aporta el comportamiento de uso de herramientas, y `sakthai-context-7b-128k`, que aporta la capacidad de contexto largo. El resultado es un modelo denso de ~7,6 mil millones de parámetros con cabeza de generación causal estándar.

Los datos de entrenamiento declarados son los datasets `Nanthasit/sakthai-combined-v6`, `Nanthasit/sakthai-combined-v7` y `Nanthasit/sakthai-irrelevance-supplement` (este último orientado a ejemplos de irrelevancia). No se especifican en la información disponible el número total de tokens, la composición detallada del dataset ni si se aplicaron fases de RLHF o DPO. Tampoco se documentan innovaciones técnicas específicas (decodificación especulativa, atención lineal u otras) más allá del propio proceso de merge. El repositorio GGUF no incluye tokenizador ni archivos de evaluación; estos se encuentran en el repositorio principal.

## Capacidades

- Generación de texto conversacional (pipeline `text-generation`, formato `conversational`).
- Tool calling y function calling, según las etiquetas del repositorio y el linaje `sakthai-context-7b-tools`, aunque el rendimiento medido en BFCL v3 es de solo 0,6 % AST en el checkpoint base.
- Capacidad de contexto largo declarada por el linaje `sakthai-context-7b-128k` (sin cifra oficial en esta ficha).
- Compatibilidad con flujos de agente (`agent`), si bien de forma nominal y no respaldada por los benchmarks publicados.
- Inferencia en CPU y GPU mediante llama.cpp, Ollama y llama-cpp-python.
- Compatible con endpoints (`endpoints_compatible` en los metadatos del Hub).
- Uso de plantilla de chat con soporte Jinja (`--jinja` en llama.cpp).
- Capacidades de visión, audio o modo de razonamiento explícito: no disponibles.

## Casos de uso

- Archivo y reproducibilidad histórica: conservar el checkpoint para reproducir resultados de linaje de la familia SakThai en investigaciones sobre merges de modelos. Es su único uso recomendado explícitamente por el autor.
- Evaluación de la regresión en tool calling: servir como línea base negativa en experimentos que comparen checkpoints dentro de la familia SakThai, ya que su tasa de acierto en BFCL v3 (0,6 % AST) marca el suelo histórico.
- Prototipado de inferencia en CPU: el archivo Q8_0 de 8,10 GB permite ejecutar experimentos con llama.cpp u Ollama en máquinas sin GPU mediante `llama serve -hf ... -c 4096` u `ollama run hf.co/...:Q8_0`.
- Pruebas de integración de plantillas de chat y tool calling: permite validar la canalización `--jinja` y el formato de mensajes en pipelines de llama.cpp antes de desplegar modelos SakThai actuales.
- Docencia y estudio de cuantización GGUF: útil como muestra de un único archivo Q8_0 con metadatos completos de linaje, base model y datasets de entrenamiento.
- Demostración de procesamiento de irrelevancia: el dataset `sakthai-irrelevance-supplement` sugiere entrenamiento para rechazar consultas irrelevantes, el único escenario donde podría probarse de forma cualitativa antes de validarlo con herramientas de evaluación reales.

## Benchmarks y rendimiento

Los únicos resultados publicados en la información disponible corresponden al checkpoint base `Nanthasit/sakthai-context-7b-merged` en BF16 (diciembre de 2026), no a la cuantización GGUF:

| Benchmark | Resultado | Modelo evaluado |
|---|---|---|
| BFCL v3 AST | 0,6 % | `sakthai-context-7b-merged` (BF16) |
| sakthai-bench-v2 (estricto) | 5,7 % | `sakthai-context-7b-merged` (BF16) |

No se han publicado resultados de benchmarks adicionales (MMLU, HumanEval, GSM8K u otros) en la información disponible. Como referencia del autor, los modelos recomendados en su lugar obtienen: SakThai-4B-V9, 91,1 % BFCL v3 AST; sakthai-context-3b-merged-v8.1, 86,0 % bench-v2 sel y 86,5 % BFCL v3 AST; sakthai-context-0.5b-merged-v8, 84,4 % bench-v2 sel y 47,6 % BFCL v3 AST.

## Requisitos de hardware

- VRAM estimada: ~8,1 GB en Q8_0 para cargar los pesos completos; se reduce en GPU si se reparten capas (`n_gpu_layers`). La caché KV para 4.096 tokens añade aproximadamente entre 0,5 y 1 GB según precisión y arquitectura de atención.
- GPU recomendadas: RTX 4090, RTX 3090, A10 o A100/H100 con holgura amplia; cualquier GPU de 12 GB o más puede ejecutar la cuantización Q8_0 completa si la caché KV lo permite.
- Cabe en GPU de consumo: sí, en GPUs de 12 GB o más (p. ej. RTX 3060 12 GB con ajustes de contexto); en GPUs de 8 GB probablemente requiere descarga parcial de capas a CPU o reducción de `n_ctx`.
- Opciones de despliegue: llama.cpp (`llama serve -hf Nanthasit/sakthai-context-7b-merged-GGUF:Q8_0 -c 4096` o `llama-server -m ... --jinja`), Ollama (`ollama run hf.co/Nanthasit/sakthai-context-7b-merged-GGUF:Q8_0`), llama-cpp-python (`Llama.from_pretrained(..., n_ctx=4096, n_gpu_layers=-1)`). El repositorio principal soporta Python transformers.
- Latencia y throughput estimados: no disponibles. No se publican mediciones de tokens por segundo ni latencias.

## Comparativa con modelos similares

| Modelo | Parámetros | Contexto | Rendimiento BFCL v3 AST | Licencia | Estado |
|---|---|---|---|---|---|
| SakThai Context 7B merged (este) | 7,62 B | 4.096 en ejemplos; contexto largo declarado | 0,6 % (base, BF16) | Apache 2.0 | Deprecated |
| Qwen2.5-7B-Instruct (base original) | ~7,6 B | no disponible en esta ficha | no disponible | Apache 2.0 | Disponible |
| SakThai-4B-V9 | ~4 B | no disponible en esta ficha | 91,1 % | Apache 2.0 | Recomendado por el autor |
| sakthai-context-3b-merged-v8.1 | ~3 B | no disponible en esta ficha | 86,5 % | No comercial (GGUF) | Recomendado por el autor |
| sakthai-context-0.5b-merged-v8 | ~0,5 B | no disponible en esta ficha | 47,6 % | no disponible en esta ficha | Recomendado por el autor |

## Limitaciones y advertencias

- **Modelo deprecated:** la model card indica explícitamente que no debe usarse en producción. Se mantiene solo por compatibilidad de linaje.
- **Rendimiento de tool calling colapsado:** 0,6 % BFCL v3 AST y 5,7 % sakthai-bench-v2 estricto en el checkpoint base. Cualquier uso de function calling o agentes es poco fiable.
- **Sesgos conocidos:** no disponibles en la información proporcionada.
- **Riesgo de alucinación:** elevado en tool calling por la baja tasa de acierto; no se documentan tasas de alucinación en texto libre.
- **Idioma:** el modelo solo declara inglés (`en`); no hay soporte documentado de castellano ni de otros idiomas.
- **Contexto:** los ejemplos de uso fijan 4.096 tokens; la capacidad de 128k proviene del linaje pero no está confirmada operativamente en esta cuantización.
- **Licencia:** Apache 2.0 permite uso comercial, pero la advertencia de deprecated y los resultados de benchmark desaconsejan su uso en producción independientemente de la licencia.
- **Inferencia:** solo se publica Q8_0 en este repositorio; no hay cuantizaciones menores (Q4, Q5) para entornos con menos de 8 GB de memoria.
- **Datos incompletos:** no se publican número de tokens de entrenamiento, composición del dataset, ni si hubo RLHF/DPO.

## Enlaces

- Hugging Face (GGUF): https://huggingface.co/Nanthasit/sakthai-context-7b-merged-GGUF
- Checkpoint principal (safetensors): https://huggingface.co/Nanthasit/sakthai-context-7b-merged
- SakThai-4B-V9 (recomendado, flagship): https://huggingface.co/Nanthasit/sakthai-context-4b-tools-sft-v9
- SakThai-4B-V9 GGUF: https://huggingface.co/Nanthasit/SakThai-4B-V9-GGUF
- sakthai-context-3b-merged-v8.1: https://huggingface.co/Nanthasit/sakthai-context-3b-merged-v8.1
- sakthai-context-3b-merged-v8.1-GGUF: https://huggingface.co/Nanthasit/sakthai-context-3b-merged-v8.1-GGUF
- sakthai-context-0.5b-merged-v8: https://huggingface.co/Nanthasit/sakthai-context-0.5b-merged-v8
- Leaderboard SakThai: https://huggingface.co/spaces/Nanthasit/sakthai-leaderboard
- Colección SakThai Model Family: https://huggingface.co/collections/Nanthasit/sakthai-model-family-6a64745450b12d421c1f9f02
- llama.cpp: https://github.com/ggml-org/llama.cpp
- Datasets de entrenamiento:
  - https://huggingface.co/datasets/Nanthasit/sakthai-combined-v6
  - https://huggingface.co/datasets/Nanthasit/sakthai-combined-v7
  - https://huggingface.co/datasets/Nanthasit/sakthai-irrelevance-supplement
