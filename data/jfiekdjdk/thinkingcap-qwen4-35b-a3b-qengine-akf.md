# jfiekdjdk/ThinkingCap-Qwen4-35B-A3B-QEngine-AKF

## Resumen

ThinkingCap-Qwen4-35B-A3B-QEngine-AKF es una conversión de formato de pesos del modelo bottlecapai/ThinkingCap-Qwen4-35B-A3B, un fine-tune sobre Qwen4-35B-A3B. El autor del repositorio (jfiekdjdk) no entrena ni modifica el comportamiento del modelo: únicamente transforma los pesos BF16 originales a un checkpoint nativo de QEngine en formato A-KF, con un tamaño de aproximadamente 46 GB. La relevancia de esta ficha es, por tanto, acotada: se trata de un artefacto de despliegue, no de un modelo nuevo.

El modelo subyacente es un transformer de tipo mixture-of-experts (MoE) con arquitectura Qwen4, que según la model card del autor incluye atención densa, atención lineal, un experto compartido y un cabezal MTP (multi-token prediction), además de una tabla n-gram. El identificador indica 35B de parámetros totales y 3B activos, aunque el recuento de parámetros del repositorio no está verificado y no debe inferirse de los pesos.

La particularidad técnica de esta conversión es que los expertos enrutados conservan los códigos GPTQ calibrados oficiales, mientras que solo las partes densas (atención, atención lineal, experto compartido y normalizaciones) provienen del fine-tune ThinkingCap. El resultado solo se puede cargar en QEngine 2.2.0 o superior, y no es compatible con llama.cpp, vLLM ni transformers.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer MoE (familia Qwen4) con atención densa, atención lineal, experto compartido y cabezal MTP |
| Parametros totales | 35B (según identificador; recuento no verificado) |
| Parametros activos | 3B (según identificador; no verificado) |
| Longitud de contexto | no disponible |
| Tipos de cuantizacion | Checkpoint A-KF de QEngine con expertos enrutados en GPTQ calibrado y partes densas en INT8 (DenseINT8) |
| Idiomas soportados | no disponible |
| Licencia | Apache-2.0 |
| Formato de pesos | Formato propietario de QEngine (no safetensors estándar, no GGUF); el repo declara safetensors como tag pero el autor indica que solo carga en QEngine |

## Arquitectura y entrenamiento

La arquitectura corresponde al modelo base Qwen4-35B-A3B: un MoE con 35B de parámetros totales y 3B activos por token, que combina capas de atención densa con capas de atención lineal, un experto compartido siempre activo y expertos enrutados. Incluye además un cabezal de predicción multi-token (MTP) y una tabla n-gram, elementos que la conversión preserva con los bytes oficiales. No se dispone de información sobre el número de tokens de entrenamiento, la composición del dataset ni si hubo RLHF o DPO.

El fine-tune ThinkingCap de bottlecapai no altera los expertos enrutados: según la model card, "ThinkingCap does not change the routed experts". Por eso la conversión reutiliza los códigos GPTQ calibrados oficiales para esos expertos y solo toma del fine-tune las partes densas. La conversión se realizó con la herramienta `qengine_convert.py` de QEngine (commit `5a8f041`, versión 2.2.0) en modo `--mode quality --hessians`, usando las matrices de Hessian medias por capa ya publicadas, sin forward pass del fine-tune. Un detalle importante: el arreglo oficial del bucle en las capas 35 y 39 (`o_proj`) del checkpoint del 11 de diciembre de 2026 no se traslada, porque el fine-tune modificó esos tensores.

## Capacidades

- Generación de texto y razonamiento: heredadas del modelo base Qwen4-35B-A3B y del fine-tune ThinkingCap; no verificadas tras la conversión.
- Capacidades de código y matemáticas: presumibles por la familia Qwen4, pero no documentadas en la información disponible.
- Tool calling y function calling: no disponible en la información proporcionada.
- Soporte de agentes y razonamiento multi-paso: no disponible.
- Capacidades multilingües: no disponible (el campo de idiomas del repo está vacío).
- Modo thinking: el nombre "ThinkingCap" sugiere un fine-tune orientado a razonamiento, pero la model card no detalla el mecanismo ni menciona etiquetas think.
- Predicción multi-token (MTP): el cabezal se conserva en los pesos, aunque no se documenta su uso en inferencia.
- Decodificación especulativa: el checkpoint no incluye el drafter DFlash2; se puede añadir manualmente copiando el directorio `dflash2/` de un despliegue oficial de QEngine.

## Casos de uso

- Despliegue en QEngine para experimentación con MoE cuantizado: el checkpoint está pensado exclusivamente para el servidor de QEngine 2.2.0 o superior, mediante `server/run.sh 8080 --model <ruta>`. Es adecuado si el equipo ya opera QEngine y quiere probar el fine-tune ThinkingCap sin recalibrar.
- Evaluación comparativa de formatos de cuantización: al mantener los expertos en GPTQ oficial y las partes densas en INT8, permite medir el impacto del fine-tune sobre una base cuantizada ya calibrada.
- Investigación sobre fine-tunes de razonamiento: útil para estudiar cómo un fine-tune que solo toca partes densas (atención, experto compartido, normas) afecta al comportamiento de un MoE grande.
- Reproducción de pipelines de conversión: el archivo `qengine_convert.json` documenta la transformación por clase de tensor, lo que sirve como referencia para convertir otros checkpoints con la misma herramienta.
- Pruebas de latencia con decodificación especulativa: si se dispone del drafter DFlash2 de un despliegue oficial, se puede medir la aceleración sobre este checkpoint.
- Uso interno de bajo riesgo en tareas de generación de texto: con la advertencia de que la calidad, la velocidad y el comportamiento de rechazo no se han evaluado tras la conversión, solo es recomendable en entornos controlados y no en producción crítica.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la información disponible. La model card indica explícitamente que "output quality, speed and refusal behaviour have not been benchmarked after conversion".

## Requisitos de hardware

- VRAM estimada: el repositorio ocupa 46,1 GB, por lo que se necesita al menos esa cantidad de memoria para cargar los pesos, más overhead del runtime. No se dispone de cifras oficiales de VRAM pico.
- GPU recomendadas: no disponibles en la información proporcionada; por tamaño, encajan GPU de 48 GB o más (A6000, L40S, A100 80 GB, H100).
- GPU de consumo: no cabe en GPUs de 24 GB (RTX 4090) ni de 16 GB sin técnicas de offloading no documentadas.
- Opciones de despliegue: exclusivamente QEngine 2.2.0 o superior. No es compatible con vLLM, llama.cpp, Ollama ni transformers.
- Latencia y throughput: no disponibles; dependen del hardware y de si se añade el drafter DFlash2.

## Comparativa con modelos similares

| Modelo | Parámetros | Contexto | Formato | Licencia | Compatibilidad |
|---|---|---|---|---|---|
| ThinkingCap-Qwen4-35B-A3B-QEngine-AKF (este) | 35B totales / 3B activos (no verificado) | no disponible | QEngine A-KF | Apache-2.0 | Solo QEngine |
| bottlecapai/ThinkingCap-Qwen4-35B-A3B | 35B totales / 3B activos (no verificado) | no disponible | BF16 (safetensors) | Apache-2.0 | transformers y ecosistema estándar |
| bpx03/Qwen4-35B-A3B-KF4-DenseINT8-QEngine | 35B totales / 3B activos (no verificado) | no disponible | QEngine (base de la conversión) | Apache-2.0 | Solo QEngine |
| Qwen/Qwen4-35B-A3B | 35B totales / 3B activos (no verificado) | no disponible | safetensors | Apache-2.0 | Ecosistema estándar |

No se dispone de datos de rendimiento comparativo entre estas variantes.

## Limitaciones y advertencias

- Artefacto de conversión sin evaluación: el autor declara que la calidad, la velocidad y el comportamiento de rechazo no se han medido tras la conversión; no debe asumirse paridad con el modelo base.
- Compatibilidad restringida: el formato solo carga en QEngine 2.2.0 o superior; no funciona en llama.cpp, vLLM ni transformers.
- Regresión potencial en capas 35 y 39: el arreglo oficial del bucle en `o_proj` no se traslada porque el fine-tune modificó esos tensores.
- Sin drafter incluido: la decodificación especulativa DFlash2 no viene en el repositorio; sin ella, la velocidad será inferior a la de un despliegue oficial de QEngine.
- Sesgos y alucinaciones: no documentados para este checkpoint; se heredan los del modelo base y el fine-tune, sin evaluación específica.
- Idiomas y contexto: el campo de idiomas está vacío y no se publica la longitud de contexto; no se puede garantizar cobertura multilingüe ni ventanas largas.
- Licencia: Apache-2.0 permite uso comercial, pero el autor publica el artefacto "as-is" para uso personal y no ofrece garantías; conviene verificar la licencia del modelo base Qwen4 y del fine-tune ThinkingCap antes de un despliegue comercial.
- Reputación del repositorio: cero descargas y cero likes en el momento de la consulta, y autor sin historial verificable; tratar como experimento no validado.

## Enlaces

- Repositorio Hugging Face: https://huggingface.co/jfiekdjdk/ThinkingCap-Qwen4-35B-A3B-QEngine-AKF
- Modelo base (fine-tune): https://huggingface.co/bottlecapai/ThinkingCap-Qwen4-35B-A3B
- Modelo base de la conversión: https://huggingface.co/bpx03/Qwen4-35B-A3B-KF4-DenseINT8-QEngine
- Modelo original: https://huggingface.co/Qwen/Qwen4-35B-A3B
- Repositorio de QEngine: https://github.com/bpx03/QEngine
