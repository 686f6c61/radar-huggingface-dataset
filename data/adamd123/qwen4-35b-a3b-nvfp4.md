# Adamd123/Qwen4-35B-A3B-NVFP4

## Resumen

Qwen4-35B-A3B-NVFP4 es un checkpoint cuantizado en precisión mixta del modelo Qwen/Qwen4-35B-A3B, generado con NVIDIA Model Optimizer. El repositorio analizado (Adamd123/Qwen4-35B-A3B-NVFP4) es un espejo sin modificaciones del original publicado por local-inference-lab, con idéntico nombre, tamaño y SHA-256 en cada archivo. El modelo base pertenece a la familia Qwen4 de Alibaba, con nomenclatura A3B que indica una arquitectura de mezcla de expertos con aproximadamente 3 mil millones de parámetros activos por token sobre un total de 35 mil millones.

El checkpoint está pensado para servir el modelo base con vLLM en configuraciones de una sola GPU o tensor-parallel reducido, reduciendo el peso de los pesos principales a NVFP4 y manteniendo una tabla n-gram PLE en FP8. El repositorio ocupa 45,7 GB y el checkpoint declara 42,5 GiB en total: 23,4 GiB de pesos en GPU más 19,1 GiB de tabla n-gram PLE en FP8.

La relevancia de esta ficha radica en que documenta una receta concreta de cuantización post-entrenamiento (Model Optimizer con NVFP4 y MXFP8) sobre un modelo multimodal image-text-to-text, con instrucciones de despliegue verificables en vLLM y soporte de decodificación especulativa mediante MTP.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Mezcla de expertos (MoE) de tipo qwen4_moe, transformer multimodal image-text-to-text |
| Parametros totales | 35B (segun nomenclatura del modelo base; recuento no verificado) |
| Parametros activos | 3B (segun nomenclatura A3B; recuento no verificado) |
| Longitud de contexto | no disponible |
| Tipos de cuantizacion | NVFP4, MXFP8, FP8 (mixed-precision via NVIDIA Model Optimizer); pesos principales en NVFP4 y tabla PLE n-gram en FP8 |
| Idiomas soportados | no disponible |
| Licencia | Apache-2.0 |
| Formato de pesos | safetensors (repo de 45,7 GB; checkpoint declarado de 42,5 GiB) |

## Arquitectura y entrenamiento

El modelo base Qwen4-35B-A3B es un transformer de mezcla de expertos con capacidades multimodales (pipeline image-text-to-text) y una tabla n-gram PLE (probablemente un mecanismo de predicción de siguiente token asistida por n-gramas) que en este checkpoint se conserva en FP8 y ocupa 19,1 GiB. El checkpoint cuantizado aplica una receta de precisión mixta de NVIDIA Model Optimizer: pesos principales en NVFP4 (formato de 4 bits con escala por bloque) y componentes auxiliares en MXFP8/FP8. El resultado es un artefacto de 23,4 GiB de pesos en GPU más la tabla PLE separada.

No se dispone de información sobre el número de tokens de entrenamiento, la composición del dataset ni si hubo etapas de RLHF o DPO en el modelo base. La model card del checkpoint cuantizado no documenta el proceso de calibración de Model Optimizer (tamaño del conjunto de calibración, algoritmo de escalado). El despliegue recomendado en vLLM activa decodificación especulativa con MTP (multi-token prediction) y 3 tokens especulativos, además de caché KV en FP8 y prefix caching.

## Capacidades

- Generación de texto y razonamiento multimodal: el pipeline declarado es image-text-to-text, por lo que acepta entradas de imagen y texto.
- Procesamiento de imágenes junto con prompts de texto para tareas de descripción, extracción de información y respuesta visual a preguntas.
- Tool calling / function calling: el comando de vLLM documentado incluye `--enable-auto-tool-choice` y `--tool-call-parser qwen4`.
- Razonamiento multi-paso con parser de razonamiento dedicado (`--reasoning-parser qwen4`), lo que implica etiquetas think en la salida del modelo base.
- Decodificación especulativa MTP soportada en el servidor vLLM configurado.
- Capacidades multilingües: no disponibles en la información proporcionada.
- Capacidades de audio: no disponibles.

## Casos de uso

- Servicio de inferencia multimodal en una sola GPU: el checkpoint de 23,4 GiB de pesos en GPU permite desplegar un modelo image-text-to-text con vLLM y `--tensor-parallel-size 1`, adecuado para entornos con una GPU de gran capacidad.
- Asistentes con soporte de herramientas: la configuración documentada activa tool calling y parser de razonamiento qwen4, lo que permite construir agentes que alternan llamadas a funciones con cadenas de razonamiento.
- Procesamiento de documentos con imágenes: al aceptar entradas image-text-to-text, puede emplearse para extraer información estructurada de capturas, formularios o diagramas junto a instrucciones textuales.
- Reducción de coste de serving mediante cuantización: el uso de NVFP4 en los pesos principales y FP8 en la caché KV reduce el footprint frente al modelo en BF16, lo que abarata el despliegue en clústeres con GPUs de memoria limitada.
- Aceleración con decodificación especulativa: la configuración MTP con 3 tokens especulativos está pensada para aumentar el throughput en cargas de generación larga, útil en pipelines de resumen o generación de código.
- Evaluación comparativa de recetas de cuantización: al ser un espejo verificable del checkpoint de local-inference-lab, sirve como referencia reproducible para medir el impacto de NVFP4/MXFP8 frente al modelo base en tareas multimodales.
- Despliegue con prefix caching en cargas con prompts repetidos: la opción `--enable-prefix-caching` resulta adecuada para aplicaciones con instrucciones de sistema largas y reutilizadas.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible.

## Requisitos de hardware

- VRAM estimada para inferencia: el checkpoint declara 23,4 GiB de pesos en GPU más 19,1 GiB de tabla PLE en FP8; el total del repo es de 45,7 GB y el checkpoint declarado de 42,5 GiB. El cálculo exacto de VRAM debe añadir la caché KV en FP8 y el overhead del runtime de vLLM.
- GPU recomendadas: no se especifican en la model card. Por el tamaño de pesos en GPU (23,4 GiB) más caché KV y overhead, se requiere una GPU con al menos 32-48 GB de memoria; una H100 de 80 GB o una A100 de 80 GB son opciones razonables, aunque el dato no está confirmado por el autor.
- GPU de consumo: no se confirma compatibilidad con RTX 4090 (24 GB), ya que los pesos en GPU solos superan esa cifra sin contar caché KV ni la tabla PLE.
- Opciones de despliegue: vLLM con la imagen `vllm/vllm-openai:qwen4`, cuantización `modelopt_mixed`, `--trust-remote-code`, `--kv-cache-dtype fp8`, `--attention-config.indexer_kv_dtype fp8` y decodificación especulativa MTP. No se documentan opciones para llama.cpp, Ollama ni TGI.
- Latencia y throughput: no disponibles.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Cuantizacion | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| Qwen4-35B-A3B-NVFP4 (este) | 35B totales / 3B activos (no verificado) | no disponible | NVFP4 + FP8 (Model Optimizer) | Apache-2.0 | Hugging Face (espejo de local-inference-lab) |
| Qwen/Qwen4-35B-A3B (base) | 35B totales / 3B activos (no verificado) | no disponible | BF16 (presumible, no confirmado) | Apache-2.0 | Hugging Face |
| local-inference-lab/Qwen4-35B-A3B-NVFP4 (original) | 35B totales / 3B activos (no verificado) | no disponible | NVFP4 + FP8 | Apache-2.0 | Hugging Face |

No se dispone de datos de rendimiento comparativo entre estas variantes en la información proporcionada.

## Limitaciones y advertencias

- Este repositorio es un espejo no modificado del checkpoint de local-inference-lab; cualquier corrección o actualización debe consultarse en el repositorio original.
- La cuantización NVFP4/MXFP8 puede degradar la calidad frente al modelo base en tareas sensibles a precisión numérica; no se documentan evaluaciones de degradación en la model card.
- El recuento de parámetros (35B totales, 3B activos) procede de la nomenclatura del modelo y no está verificado; no debe usarse para inferir VRAM ni tamaño de pesos.
- La longitud de contexto no está especificada; la configuración de vLLM usa `--max-model-len auto`, lo que delega el valor al modelo base.
- Los idiomas soportados no están documentados.
- Riesgo de alucinación inherente a modelos generativos; no se aportan tasas de error ni evaluaciones de fidelidad.
- La licencia Apache-2.0 permite uso comercial, pero se recomienda revisar la licencia del modelo base Qwen4-35B-A3B y los términos de NVIDIA Model Optimizer.
- El despliegue requiere `--trust-remote-code`, lo que implica ejecutar código del repositorio; conviene auditar los archivos antes de producción.
- La configuración documentada depende de una imagen concreta de vLLM (`vllm/vllm-openai:qwen4`) y de flags específicos como `--disable-flashinfer-autotune`; cambios de versión pueden romper la receta.

## Enlaces

- Repositorio espejo: https://huggingface.co/Adamd123/Qwen4-35B-A3B-NVFP4
- Repositorio original: https://huggingface.co/local-inference-lab/Qwen4-35B-A3B-NVFP4
- Modelo base: https://huggingface.co/Qwen/Qwen4-35B-A3B
- NVIDIA Model Optimizer: https://github.com/NVIDIA/Model-Optimizer
