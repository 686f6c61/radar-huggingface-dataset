# GrillingWithJorge/Qwen3.6-35B-A3B-oQ2.5h-fp16-mtp

## Resumen

Qwen3.6-35B-A3B-oQ2.5h-fp16-mtp es una version cuantizada del modelo Qwen3.6-35B-A3B, publicada por el usuario GrillingWithJorge en Hugging Face. Se trata de una cuantizacion de precision mixta realizada con la herramienta oQ (oMLX v0.8.4), orientada especificamente al ecosistema MLX de Apple Silicon. El checkpoint resultante ocupa 15,8 GB y emplea un promedio efectivo de 23,205 bits por peso, combinando capas en 4 bits, 8 bits, FP16, FP32 y U32.

El modelo base pertenece a la familia Qwen3.5 MoE (tag `qwen3_5_moe`), con una arquitectura de mezcla de expertos y capacidades multimodales, ya que el checkpoint incluye un componente de vision de 0,447B de parametros logicos. El nombre "35B-A3B" sugiere 35 mil millones de parametros totales con aproximadamente 3 mil millones activos por token, aunque el dato real de safetensors del checkpoint cuantizado es de 5.433.673.456 parametros logicos almacenados. Incorpora ademas una cabeza MTP (multi-token prediction) de 0,845B, lo que habilita decodificacion especulativa.

La relevancia de esta publicacion radica en que permite ejecutar un modelo MoE multimodal de gran tamano en hardware Apple Silicon con un footprint de memoria relativamente contenido, gracias a la cuantizacion agresiva en 2 bits (tag `2-bit`) combinada con capas de mayor precision para preservar calidad. Es un artefacto de nicho orientado a inferencia local en Mac, no un modelo de proposito general listo para produccion en servidores.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer MoE (tag `qwen3_5_moe`), con vision encoder y cabeza MTP |
| Parametros totales | 5.433.673.456 parametros logicos en el checkpoint (modelo base etiquetado como 35B-A3B) |
| Parametros activos | Aproximadamente 3B por token segun nomenclatura A3B (no confirmado en la informacion disponible) |
| Longitud de contexto | no disponible |
| Tipos de cuantizacion | Precision mixta oQ: affine 4-bit grupo 64, affine 8-bit grupo 64 y 128, FP16, FP32, U32; promedio efectivo 23,205 bits/peso; tag `2-bit` |
| Idiomas soportados | no disponible |
| Licencia | no disponible |
| Formato de pesos | safetensors, libreria MLX |
| Tamano del repositorio | 15,8 GB (14,679 GiB de pesos) |
| Desglose de almacenamiento | Lenguaje: 4,142B pesos / 12,546 GiB; Vision: 0,447B / 1,664 GiB; MTP: 0,845B / 0,468 GiB |

## Arquitectura y entrenamiento

El modelo base es un transformer de mezcla de expertos (MoE) de la familia Qwen3.5, segun el tag `qwen3_5_moe`. La nomenclatura "35B-A3B" indica un modelo con 35 mil millones de parametros totales y aproximadamente 3 mil millones activos por token, un patron habitual en los MoE de Qwen. El checkpoint incluye tres componentes diferenciados: el modelo de lenguaje (4,142B parametros logicos), un encoder de vision (0,447B) que confiere capacidades multimodales, y una cabeza MTP de prediccion multi-token (0,845B) que permite decodificacion especulativa para acelerar la generacion.

La cuantizacion se realizo con oQ (oMLX v0.8.4) en modo de precision mixta, asignando diferentes formatos segun la sensibilidad de cada tensor: el 14,8% de los pesos logicos quedan en affine 4-bit (grupo 64), el 19,2% en affine 8-bit (grupo 64), el 8,2% en FP32 y el 56,5% en U32. Esta distribucion busca preservar la calidad en las capas mas criticas (probablemente embeddings, cabezas de atencion y normalizaciones) mientras comprime agresivamente el resto. No se dispone de informacion sobre el dataset de entrenamiento, numero de tokens, ni si hubo RLHF o DPO en el modelo base.

## Capacidades

- Generacion de texto y razonamiento en el modelo base Qwen3.5 (capacidades heredadas, no verificadas en este checkpoint).
- Procesamiento de vision: el checkpoint incluye un encoder visual de 0,447B parametros logicos, lo que sugiere soporte de entrada de imagenes.
- Decodificacion especulativa mediante la cabeza MTP, que puede acelerar la inferencia en hardware Apple Silicon.
- Ejecucion local en MLX sobre Apple Silicon, con soporte nativo del framework de Apple.
- Capacidades de codigo y matematicas: no confirmadas en la informacion disponible, aunque son habituales en la familia Qwen.
- Tool calling y function calling: no disponible.
- Soporte de agentes y razonamiento multi-paso: no disponible.
- Capacidades multilingues: no disponible.
- Modo thinking: no disponible.

## Casos de uso

- Inferencia local en Mac con Apple Silicon: el formato MLX y el tamano de 15,8 GB permiten cargar el modelo en un Mac con 32 GB o 64 GB de memoria unificada, habilitando asistentes conversacionales offline sin depender de la nube.
- Prototipado de aplicaciones multimodales en local: el encoder de vision incluido permite experimentar con tareas de imagen-a-texto en un portatil Apple, ideal para desarrollo y demos antes de migrar a infraestructura mayor.
- Investigacion sobre cuantizacion extrema: el checkpoint sirve como caso de estudio de precision mixta (4-bit, 8-bit, FP32, U32) para analizar el impacto de la cuantizacion agresiva en la calidad de un MoE.
- Evaluacion de decodificacion especulativa: la cabeza MTP permite medir el speedup de tecnicas de prediccion multi-token en MLX frente a decodificacion autoregresiva estandar.
- Generacion de texto asistida en entornos con privacidad estricta: al ejecutarse 100% en local, es adecuado para procesar documentos sensibles sin enviar datos a terceros.
- Fine-tuning y experimentacion con LoRA sobre MLX: el formato safetensors y la libreria MLX permiten adaptar el modelo a dominios concretos en hardware de consumo.
- Benchmarking de MoE multimodal en hardware de consumo: util para comparar latencia y throughput de un MoE de ~35B teoricos frente a modelos densos en Mac.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible.

## Requisitos de hardware

- VRAM/memoria unificada estimada: aproximadamente 16 GB solo para los pesos en bfloat16/fp16 de almacenamiento; con overhead de inferencia (KV cache, activaciones), se recomienda un minimo de 24-32 GB de memoria unificada.
- GPU recomendadas: Apple Silicon con memoria unificada de 32 GB o superior (M1 Pro/Max, M2 Pro/Max/Ultra, M3 Pro/Max/Ultra, M4 Pro/Max). El modelo esta disenado para MLX, por lo que no es directamente compatible con CUDA sin conversion.
- Cabe en GPU de consumo: si, en Mac con 32 GB o mas de memoria unificada. En GPUs NVIDIA consumer (RTX 4090 con 24 GB) requeriria conversion de formato y posiblemente cuantizacion adicional.
- Opciones de despliegue: MLX (libreria nativa), mlx-lm para generacion de texto, oMLX para gestion de cuantizaciones. No se menciona soporte para vLLM, llama.cpp, Ollama ni TGI en la informacion disponible.
- Latencia y throughput: no disponibles. La presencia de MTP sugiere optimizacion para velocidad de decodificacion, pero no se aportan cifras.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Cuantizacion | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| Qwen3.6-35B-A3B-oQ2.5h-fp16-mtp (este) | 5,43B logicos (base 35B-A3B) | no disponible | Precision mixta oQ, 23,2 bits/peso | no disponible | Hugging Face, formato MLX |
| Modelo base Qwen3.5-35B-A3B | ~35B totales, ~3B activos | no disponible | Original (no cuantizado) | no disponible | no disponible |
| Otras cuantizaciones MLX de Qwen3.5 | no disponible | no disponible | 4-bit / 8-bit estandar | no disponible | no disponible |

No se dispone de datos de rendimiento comparativo entre estas variantes en la informacion proporcionada.

## Limitaciones y advertencias

- La cuantizacion agresiva (promedio 23,2 bits/peso, con tag `2-bit`) puede degradar la calidad respecto al modelo base, especialmente en tareas de razonamiento complejo y generacion de codigo.
- El checkpoint esta disenado exclusivamente para MLX; no es directamente usable en CUDA, ROCm ni otros backends sin conversion.
- La licencia no esta especificada en la informacion disponible, por lo que no se puede garantizar el uso comercial. Verificar la licencia del modelo base Qwen3.5 antes de cualquier despliegue en produccion.
- Riesgo de alucinacion inherente a los modelos de lenguaje, potencialmente acentuado por la cuantizacion.
- Sesgos conocidos: no disponibles en la informacion proporcionada; se heredarian los del modelo base.
- Limitaciones de contexto e idioma: no disponibles.
- El autor indica que el modelo fue re-cuantizado el 2026-11-27 con oMLX v0.8.4; versiones anteriores pueden diferir.
- Con solo 37 descargas y 0 likes, no hay evidencia de comunidad ni validacion externa del checkpoint.
- El dato de "35B-A3B" del nombre no coincide con los 5,43B parametros reales del checkpoint; esto se debe a la cuantizacion, pero conviene verificar la equivalencia con el modelo base.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/GrillingWithJorge/Qwen3.6-35B-A3B-oQ2.5h-fp16-mtp
- Repositorio oQ / oMLX: https://github.com/jundot/omlx
