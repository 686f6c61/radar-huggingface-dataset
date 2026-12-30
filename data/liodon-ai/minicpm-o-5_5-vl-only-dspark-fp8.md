# liodon-ai/MiniCPM-o-5_5-VL-only-DSpark-FP8

## Resumen

MiniCPM-o-5_5-VL-only-DSpark-FP8 es una cuantizacion FP8 (esquema `FP8_DYNAMIC`) del modelo multimodal `openbmb/MiniCPM-o-5_5-VL-only-DSpark`, publicada por el usuario de Hugging Face liodon-ai el 30 de diciembre de 2026. No es un modelo nuevo entrenado desde cero, sino una conversion de pesos del checkpoint original para reducir huella de memoria y acelerar la inferencia en GPUs con unidades FP8.

El proceso se realizo con `llm-compressor` del proyecto vLLM: los pesos se convierten a FP8 (formato E4M3) por canal de forma previa a la inferencia y las activaciones se cuantizan dinamicamente por token en tiempo de ejecucion. Al no requerir conjunto de calibracion, los pesos resultantes son una conversion directa del original, sin sesgo derivado de datos de calibracion. La capa `lm_head` se mantiene sin cuantizar.

El modelo cuenta con 1.257.693.696 parametros segun los metadatos del Hub (aproximadamente 1,26 mil millones) y un repositorio de 2,3 GB. La model card del autor indica un tamano original de 0,8 GB frente a 2,3 GB del cuantizado, cifra que resulta llamativa y que conviene verificar antes de desplegar, dado que una cuantizacion a FP8 no deberia aumentar el tamano del checkpoint. El pipeline declarado es `text-generation`, aunque el modelo base tiene orientacion vision-lenguaje (VL) segun su nombre.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer (etiqueta `qwen3` en los tags del Hub; detalles de capas no disponibles) |
| Parametros totales | 1.257.693.696 (metadatos de pesos completos del Hub) |
| Parametros activos | no disponible (no se indica que sea MoE) |
| Longitud de contexto | no disponible |
| Tipos de cuantizacion | FP8 dinamico (pesos E4M3 por canal, activaciones E4M3 por token); `lm_head` sin cuantizar |
| Idiomas soportados | no disponible |
| Licencia | other |
| Formato de pesos | safetensors (formato `compressed-tensors`), compatible con transformers, vLLM, TGI y SGLang |

## Arquitectura y entrenamiento

La informacion disponible no detalla la arquitectura interna del modelo base. Los tags del Hub incluyen `qwen3`, lo que sugiere que el checkpoint deriva de la arquitectura de la familia Qwen3, y el nombre del modelo indica una variante de MiniCPM-o 5.5 con capacidad de vision-lenguaje ("VL-only") y el sufijo DSpark. No hay datos sobre numero de capas, dimensiones de atencion, tipo de atencion (completa o lineal) ni mecanismos de decodificacion especulativa, por lo que esos extremos quedan como no disponibles.

Respecto al entrenamiento, no se dispone de informacion sobre volumen de tokens, composicion del dataset, ni si se aplicaron tecnicas de alineacion como RLHF o DPO. La unica informacion tecnica concreta es la relativa a la cuantizacion: se aplico el esquema `FP8_DYNAMIC` de `llm-compressor`, que convierte los pesos a FP8 E4M3 por canal antes de la inferencia y cuantiza las activaciones de forma dinamica por token, sin uso de conjunto de calibracion.

## Capacidades

- Generacion de texto segun el pipeline declarado (`text-generation`).
- Capacidad de vision-lenguaje presumible por el nombre del checkpoint base (`VL-only`), aunque la model card de esta cuantizacion no documenta tareas de vision.
- Compatibilidad con vLLM, Text Generation Inference (TGI) y SGLang, segun se detalla en la model card.
- No se documentan capacidades de tool calling, function calling, uso de agentes, razonamiento multi-paso ni modo de pensamiento.
- No se documenta soporte multilingue especifico.
- No se documenta capacidad de audio.

## Casos de uso

- Servicio de generacion de texto con vLLM: el checkpoint esta preparado para `vllm serve` y se beneficia del formato `compressed-tensors` para ejecutar en FP8 en GPUs Ada o posteriores, reduciendo el uso de memoria frente al checkpoint original.
- Despliegue en GPUs de gama baja para inferencia en produccion: con aproximadamente 1,26 mil millones de parametros y cuantizacion FP8, el modelo tiene una huella modesta y puede servir cargas concurrentes en GPUs como L4 o L40S, segun indica el autor.
- Prototipado rapido de aplicaciones vision-lenguaje: dado que el checkpoint base lleva el sufijo "VL-only" y se ofrece un pipeline de texto, puede utilizarse como punto de partida para experimentos con entradas multimodales, siempre que se verifique el soporte real de imagenes en el checkpoint cuantizado.
- Evaluacion comparativa de cuantizacion: este repositorio permite medir el impacto de FP8 dinamico frente al checkpoint original de openbmb en tareas de generacion, como paso previo a decidir un esquema de cuantizacion en produccion.
- Integracion en TGI para endpoints compatibles: la model card incluye el arranque de TGI en Docker, por lo que encaja en infraestructuras que ya usan TGI con la etiqueta `endpoints_compatible` del Hub.
- Experimentos academicos de bajo coste: para investigadores que necesitan un modelo de ~1,26B de parametros en FP8 para estudios de eficiencia, latencia o calidad tras cuantizacion, sin necesidad de GPUs de 80 GB.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible. No constan datos de MMLU, HumanEval, GSM8K ni de evaluaciones de vision, ni mediciones de perdida de calidad por la cuantizacion FP8.

## Requisitos de hardware

- VRAM estimada: no disponible de forma oficial. Con 1.257.693.696 parametros y pesos FP8, la huella teorica de pesos ronda 1,26 GB, mas overhead de activaciones y KV cache no especificado. El repositorio ocupa 2,3 GB en disco.
- GPU recomendadas segun la model card: NVIDIA con compute capability igual o superior a 8.9, es decir, Ada, Hopper o Blackwell: RTX 40-series, L4, L40S, H100, H200, B100, B200 y GB10.
- En GPUs anteriores, vLLM y TGI descomprimen los pesos para ejecutar, con lo que se pierde la ventaja de velocidad y memoria de FP8.
- Opciones de despliegue documentadas: vLLM, Text Generation Inference (TGI) y SGLang. No se documenta llama.cpp ni Ollama, dado que no hay pesos GGUF publicados en este repositorio.
- Latencia y throughput: no disponibles.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Formato | Licencia | Notas |
|---|---|---|---|---|---|
| liodon-ai/MiniCPM-o-5_5-VL-only-DSpark-FP8 | 1,26B | no disponible | safetensors FP8 (`compressed-tensors`) | other | Cuantizacion del checkpoint de openbmb; 0 descargas y 0 likes en el Hub |
| openbmb/MiniCPM-o-5_5-VL-only-DSpark | no disponible | no disponible | no disponible | other | Checkpoint original del que deriva esta version |
| Otros modelos de la familia MiniCPM-o 5.5 | no disponible | no disponible | no disponible | no disponible | No se dispone de datos verificados en la informacion proporcionada |

## Limitaciones y advertencias

- Discrepancia de tamano en la model card: se afirma "Original size: 0.8 GB → Quantized: 2.3 GB", lo cual es incoherente con una cuantizacion FP8 (que normalmente reduce el tamano) y con el total de parametros del Hub. Conviene verificar pesos y configuracion antes de usarlo en produccion.
- La cuantizacion FP8 dinamica sin calibracion es una conversion directa de pesos, pero no se han publicado evaluaciones que cuantifiquen la perdida de calidad frente al checkpoint original.
- Licencia "other": no se detallan las condiciones de uso comercial en la informacion disponible; es imprescindible consultar la licencia del modelo base antes de desplegar.
- No hay informacion sobre sesgos, riesgo de alucinacion ni limitaciones de contexto o de idioma.
- El pipeline declarado es `text-generation` aunque el nombre indica capacidad VL; el soporte efectivo de entradas de imagen en esta version cuantizada no esta confirmado.
- La ejecucion real en FP8 exige compute capability 8.9 o superior; en GPUs anteriores se pierden las ventajas de rendimiento.
- El repositorio tiene 0 descargas y 0 likes, no figura una ficha de validacion comunitaria ni resultados de pruebas independientes.

## Enlaces

- Modelo cuantizado: https://huggingface.co/liodon-ai/MiniCPM-o-5_5-VL-only-DSpark-FP8
- Modelo base: https://huggingface.co/openbmb/MiniCPM-o-5_5-VL-only-DSpark
- Repositorio de llm-compressor: https://github.com/vllm-project/llm-compressor
- Perfil del autor: https://huggingface.co/liodon-ai
