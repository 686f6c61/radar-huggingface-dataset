# mradermacher/ferdowsi-9b-v1-GGUF

## Resumen

`mradermacher/ferdowsi-9b-v1-GGUF` es una conversion a formato GGUF del modelo base `ClueyLabs/ferdowsi-9b-v1`, publicada por el usuario mradermacher. Se trata de un repositorio de cuantizaciones estaticas generadas con la herramienta de cuantizacion de llama.cpp (quantize_version 2), pensadas para ejecutar el modelo en entornos con recursos limitados mediante llama.cpp, Ollama o cualquier runtime compatible con GGUF.

El modelo original tiene 9.197.093.888 parametros (aproximadamente 9,2 mil millones), lo que lo situa en la categoria de modelos de tamano medio (rango 7B-9B). El repositorio ocupa 4,0 GB e incluye una bateria de cuantizaciones que van desde Q2_K hasta F16, cubriendo tanto opciones agresivas (Q2_K, Q3_K_S) como de alta fidelidad (Q6_K, Q8_0, F16). La model card no aporta informacion sobre arquitectura, datos de entrenamiento, idiomas ni licencia, por lo que muchos campos de esta ficha deben marcarse como no disponibles.

La relevancia de esta publicacion radica en que facilita el despliegue local del modelo original: al ofrecer cuantizaciones GGUF listas para usar, permite evaluar el modelo en GPUs de consumo (por ejemplo, RTX 4090) o incluso en CPU sin necesidad de convertir manualmente los pesos safetensors.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | no disponible (el repositorio solo contiene pesos GGUF derivados) |
| Parametros totales | 9.197.093.888 (~9,2B) |
| Parametros activos | no disponible |
| Longitud de contexto | no disponible |
| Tipos de cuantizacion | F16, Q8_0, Q6_K, Q5_K_M, Q5_K_S, Q4_K_M, Q4_K_S, Q3_K_L, Q3_K_M, Q3_K_S, Q2_K, IQ4_XS |
| Idiomas soportados | no disponible |
| Licencia | no disponible |
| Formato de pesos | GGUF |

## Arquitectura y entrenamiento

No se ha publicado informacion sobre la arquitectura del modelo base `ClueyLabs/ferdowsi-9b-v1` en la informacion disponible. El numero de parametros (9.197.093.888) sugiere un transformer denso de ~9B, pero no se dispone de confirmacion, ni de datos sobre ventana de contexto, atencion (GQA/MQA/MLA), uso de MoE, datos de entrenamiento, tokens vistos, composicion del dataset, ni si se aplico RLHF, DPO o post-entrenamiento alguno.

Lo unico documentado en este repositorio es el proceso de cuantizacion: la model card indica `quantize_version: 2`, `output_tensor_quantised: 1` y `convert_type: hf`, lo que confirma que los pesos provienen de una conversion desde el checkpoint en formato Hugging Face del modelo original mediante la herramienta de cuantizacion de llama.cpp. No hay innovaciones tecnicas descritas (decodificacion especulativa, atencion lineal, etc.).

## Capacidades

- Generacion de texto conversacional (el tag `conversational` figura en metadatos del Hub; no obstante, no se detalla el formato de prompt ni el chat template).
- No se especifican capacidades de razonamiento, codigo, matematicas, vision o audio en la informacion disponible.
- Soporte de tool calling / function calling: no disponible.
- Soporte de agentes y razonamiento multi-paso: no disponible.
- Capacidades multilingues: no disponible (no se listan idiomas).
- Capacidades especiales (modo thinking, vision, audio): no disponible.
- Compatibilidad con endpoints: el tag `endpoints_compatible` figura en el Hub, lo que indica que el formato GGUF es compatible con los endpoints de inferencia de Hugging Face.

## Casos de uso

- Inferencia local en equipos de desarrollo: cargar los GGUF con llama.cpp u Ollama permite ejecutar el modelo en un portatil con GPU de 8-12 GB o incluso en CPU, sin depender de servicios en la nube.
- Evaluacion comparativa de cuantizaciones: el repositorio incluye desde Q2_K hasta F16, ideal para medir el impacto de cada nivel de cuantizacion en calidad de salida sobre una misma tarea.
- Prototipado de aplicaciones conversacionales: al ser un modelo de ~9B con tag conversacional, sirve para montar demos de chat con llama.cpp server o Obsidian/Continue integrados.
- Integracion en pipelines offline o air-gapped: los GGUF permiten desplegar en entornos sin conexion, con la ventaja de que el tamano (4 GB el repo completo, y cada quant individual es menor) cabe en medios extraibles.
- Investigacion sobre cuantizacion: al disponer de una matriz de quants, se puede estudiar el trade-off entre perplejidad/tamano para el modelo base `ClueyLabs/ferdowsi-9b-v1`.
- Uso como base para fine-tuning posterior: los GGUF no son adecuados para fine-tuning directo, pero el modelo original en safetensors si puede servir como base para LoRA/QLoRA; este repo ayuda a validar el modelo antes de invertir en entrenamiento.
- Despliegue en servidores modestos con vLLM (previa conversion) o llama.cpp server: con cuantizaciones Q4_K_M o Q5_K_M se puede servir en una unica GPU de 24 GB con margen para contexto.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible.

## Requisitos de hardware

- VRAM estimada para inferencia (segun tamano y cuantizacion, para ~9,2B parametros):
  - F16: ~18,4 GB de pesos (mas overhead de contexto y KV cache).
  - Q8_0: ~9,8 GB.
  - Q6_K: ~7,6 GB.
  - Q5_K_M: ~6,6 GB.
  - Q4_K_M: ~5,6 GB.
  - Q3_K_M: ~4,4 GB.
  - Q2_K: ~3,5 GB.
  - IQ4_XS: ~5,0 GB.
  - Estimaciones calculadas a partir del numero de parametros y bits por peso; el repo completo pesa 4,0 GB segun metadatos del Hub (algunos ficheros pueden no estar incluidos en el calculo de tamano mostrado, por lo que las cifras de cada quant son orientativas).
- GPU recomendadas: para Q8_0/F16, A100 40GB, H100 80GB o dos RTX 3090/4090; para Q4_K_M/Q5_K_M, una RTX 4090 (24 GB) o RTX 3090 (24 GB) es suficiente.
- Cabe en GPU de consumo: si, una RTX 4070 (12 GB) o RTX 4080 (16 GB) pueden ejecutar Q4_K_M/Q5_K_M con contexto moderado; una RTX 3060 (12 GB) ejecuta Q4_K_M con contexto reducido.
- Opciones de despliegue: llama.cpp, Ollama, LM Studio, text-generation-webui, KoboldCpp; vLLM y TGI requieren pesos en safetensors (no soportan GGUF directamente, aunque llama.cpp server y otros exponen API compatible con OpenAI).
- Latencia y throughput estimados: no disponibles en la informacion proporcionada.

## Comparativa con modelos similares

No se dispone de datos de rendimiento del modelo base `ClueyLabs/ferdowsi-9b-v1` ni de modelos comparables evaluados en la misma informacion. La tabla siguiente recoge solo datos estructurales conocidos, marcando como no disponible todo lo que no consta.

| Modelo | Parametros | Contexto | Licencia | Formato GGUF disponible |
|---|---|---|---|---|
| mradermacher/ferdowsi-9b-v1-GGUF (este) | ~9,2B | no disponible | no disponible | si (multiples quants) |
| ClueyLabs/ferdowsi-9b-v1 (base) | ~9,2B | no disponible | no disponible | no disponible |
| Alternativas de ~9B (p. ej. Llama 3.1 8B, Gemma 2 9B, Qwen2.5 7B) | 7B-9B | 8K-128K | licencias variadas | si |

La comparativa con modelos concretos no puede completarse sin datos de arquitectura y benchmarks del modelo base; se recomienda consultar la model card del repositorio original `ClueyLabs/ferdowsi-9b-v1` para obtener esa informacion.

## Limitaciones y advertencias

- La model card del repositorio GGUF no documenta sesgos, alucinaciones, idiomas ni datos de entrenamiento, por lo que estas dimensiones no pueden evaluarse a partir de la informacion disponible.
- La licencia no esta indicada en este repo; antes de usar el modelo en produccion o de forma comercial es imprescindible consultar la licencia del modelo base `ClueyLabs/ferdowsi-9b-v1`, ya que la redistribucion de cuantizaciones puede estar condicionada por ella.
- Las cuantizaciones de baja precision (Q2_K, Q3_K_S) degradan notablemente la calidad de generacion; para produccion se recomienda Q4_K_M o superior.
- La ausencia de informacion sobre ventana de contexto impide garantizar el comportamiento en conversaciones largas o tareas de retrieval.
- El modelo base podria no estar alineado con instrucciones (no se documenta RLHF/DPO); no hay garantia de seguir correctamente el chat template.
- No se especifica el formato de prompt esperado (ChatML, Llama, etc.), lo que puede provocar resultados suboptimos si se usa con un template inadecuado.
- Las cuantizaciones GGUF no son aptas para fine-tuning directo; requieren conversión previa a safetensors o reentrenamiento del modelo base.
- El numero de descargas y likes es 0 en el momento de redactar esta ficha; el modelo es muy reciente y no hay evidencia de comunidad que lo haya validado.

## Enlaces

- Repositorio GGUF: https://huggingface.co/mradermacher/ferdowsi-9b-v1-GGUF
- Modelo base: https://huggingface.co/ClueyLabs/ferdowsi-9b-v1
- Herramienta de cuantizacion (llama.cpp): https://github.com/ggerganov/llama.cpp
- vLLM: https://github.com/vllm-project/vllm
