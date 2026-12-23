# balllvin/LFM3-Omni-2B-Abliterated-Arete-NVFP4-MLX

## Resumen

LFM3-Omni-2B-Abliterated-Arete-NVFP4-MLX es un fine-tune comunitario del modelo multimodal LiquidAI/LFM3-Omni-2B, publicado por el usuario balllvin y orientado a ejecucion en Apple Silicon mediante el framework MLX de Apple. Se trata de una variante "abliterated" (con las direcciones de rechazo suprimidas en los pesos) y ajustada con el dataset NousResearch/arete-data-pairs, cuantizada en NVFP4 (4 bits) para reducir el peso del repositorio hasta 2,9 GB.

El modelo hereda el pipeline any-to-any del LFM3-Omni original, es decir, acepta y genera texto, imagen y audio, y esta pensado para despliegue local en Mac con memoria unificada. Su relevancia practica reside en que permite ejecutar un modelo omni de 2B en portatiles Apple sin servidores externos, aunque las restricciones de licencia y el acceso gated limitan su uso en produccion.

La informacion publicada por el autor es escasa: no se documentan resultados de benchmarks, composicion del dataset de abliteracion ni detalles del proceso de cuantizacion NVFP4, por lo que muchos campos de esta ficha quedan como "no disponible".

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | LFM3 Omni (arquitectura del modelo base LiquidAI/LFM3-Omni-2B), con codigo personalizado (`custom_code`) |
| Parametros totales | 2B (segun el nombre del modelo; recuento no verificado) |
| Parametros activos | no disponible (no se indica que sea MoE) |
| Longitud de contexto | no disponible |
| Tipos de cuantizacion | NVFP4, 4 bits |
| Idiomas soportados | en (ingles) |
| Licencia | lfm1.0 (etiquetada como `license:other` en Hugging Face) |
| Formato de pesos | safetensors, formato MLX |
| Libreria de inferencia | mlx |
| Pipeline | any-to-any (multimodal) |
| Tamano del repositorio | 2,9 GB |
| Acceso | restringido (gated) |

## Arquitectura y entrenamiento

El modelo parte de LiquidAI/LFM3-Omni-2B, un modelo omni de 2B parametros de la familia LFM3 (Liquid Foundation Models) de Liquid AI. La arquitectura concreta de capas no esta documentada en la informacion disponible; la model card solo declara el tipo `lfm3_omni` y la necesidad de `custom_code` para cargar los pesos, lo que implica que la inferencia requiere confiar en codigo remoto del repositorio.

Sobre ese base se aplicaron dos modificaciones: una abliteracion (eliminacion de direcciones de rechazo en los pesos) y un ajuste con NousResearch/arete-data-pairs, un dataset de pares de preferencia. El autor tambien referencia balllvin/LFM3-1.7B-Abliterated-Arete-NVFP4 como base adicional, lo que sugiere un merge entre el Omni-2B y una variante de 1.7B ya abliterada. No se especifica el numero de tokens de entrenamiento, la composicion del dataset ni si hubo RLHF o DPO adicional. La cuantizacion NVFP4 se aplica en formato MLX para Apple Silicon.

## Capacidades

- Generacion de texto en ingles con pipeline any-to-any.
- Procesamiento multimodal: el modelo base LFM3-Omni soporta entrada de imagen y audio, aunque la model card no detalla que modalidades sobreviven a la cuantizacion NVFP4.
- Razonamiento y generacion conversacional multi-turno (heredado del base).
- Tool calling y function calling: no disponible (no se documenta en la informacion proporcionada).
- Soporte de agentes y razonamiento multi-paso: no disponible.
- Capacidades multilingues: limitadas al ingles (`en`).
- Modo "thinking": no disponible.
- Etiquetas think: no se mencionan en la model card.

## Casos de uso

- Asistente local en Mac: el modelo cabe en memoria unificada de Apple Silicon gracias a los 2,9 GB del repositorio NVFP4, por lo que puede ejecutarse en un MacBook Air o Pro con MLX sin conexion a internet, ideal para prototipos privados.
- Experimentacion en investigacion de seguridad: la variante abliterated permite estudiar el comportamiento de modelos sin capas de rechazo, util para analisis de alineacion y red-teaming controlado en entornos aislados.
- Procesamiento de audio en local: al heredar el pipeline any-to-any del LFM3-Omni, puede transcribir o resumir audio en flujos de trabajo offline en Mac, siempre que la cuantizacion no degrade el encoder de audio.
- Clasificacion y descripcion de imagenes en pipelines personales: util para etiquetado automatico de fotos o generacion de alt-text en aplicaciones de escritorio con MLX.
- Evaluacion de tecnicas de cuantizacion: NVFP4 en MLX es una tecnica reciente; este modelo sirve como banco de pruebas para medir perdida de calidad frente al base en fp16.
- Chatbot conversacional en ingles para demos: su tamano reducido permite baja latencia en Mac y despliegue rapido en entornos de desarrollo sin GPU dedicada.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible.

## Requisitos de hardware

- VRAM estimada: el repositorio pesa 2,9 GB en NVFP4, por lo que la inferencia requiere aproximadamente 3-4 GB de memoria unificada en Apple Silicon, mas overhead de KV cache (no disponible).
- GPU recomendadas: Apple Silicon (series M1/M2/M3/M4) con MLX; no es compatible con CUDA de forma nativa al estar en formato MLX.
- Cabe en GPU consumer: si, en cualquier Mac con al menos 8 GB de memoria unificada; no aplica a GPUs NVIDIA/AMD sin reconversion.
- Opciones de despliegue: MLX (libreria `mlx` de Apple), `mlx-lm` para texto; `llama.cpp`, vLLM, TGI y Ollama no soportan el formato MLX directamente.
- Latencia y throughput estimados: no disponible.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Idiomas | Licencia | Formato |
|---|---|---|---|---|---|
| balllvin/LFM3-Omni-2B-Abliterated-Arete-NVFP4-MLX | 2B (no verificado) | no disponible | en | lfm1.0 | MLX NVFP4 |
| LiquidAI/LFM3-Omni-2B (base) | 2B | no disponible | en | lfm1.0 | safetensors |
| balllvin/LFM3-1.7B-Abliterated-Arete-NVFP4 | 1,7B | no disponible | en | no disponible | MLX NVFP4 |

El modelo se diferencia del base por la abliteracion, el ajuste con Arete y la cuantizacion NVFP4, pero no hay datos de rendimiento que permitan cuantificar la degradacion o mejora.

## Limitaciones y advertencias

- La abliteracion elimina mecanismos de rechazo, por lo que el modelo puede generar contenido que otros modelos bloquearian; no es apto para aplicaciones orientadas al publico sin filtros adicionales.
- Riesgo de alucinacion elevado: al ser un modelo de 2B cuantizado a 4 bits, la fidelidad factual es limitada y no hay benchmarks que la cuantifiquen.
- Solo soporta ingles, lo que lo descarta para aplicaciones en castellano.
- Licencia lfm1.0 con clausulas adicionales (`license:other`): es necesario revisar los terminos comerciales antes de usar en produccion; el acceso gated implica aceptar condiciones en Hugging Face.
- Requiere `custom_code` para cargar los pesos: implica ejecutar codigo remoto del repositorio, con el riesgo de seguridad asociado.
- La cuantizacion NVFP4 puede degradar las modalidades de audio e imagen heredadas del base; no hay evaluacion publicada.
- El formato MLX limita el despliegue a Apple Silicon; no es portable a CUDA sin conversion.
- La etiqueta de parametros no esta verificada y el autor no documenta el proceso de merge ni los datos de entrenamiento.

## Enlaces

- Hugging Face: https://huggingface.co/balllvin/LFM3-Omni-2B-Abliterated-Arete-NVFP4-MLX
- Modelo base: https://huggingface.co/LiquidAI/LFM3-Omni-2B
- Base adicional: https://huggingface.co/balllvin/LFM3-1.7B-Abliterated-Arete-NVFP4
- Dataset de ajuste: https://huggingface.co/datasets/NousResearch/arete-data-pairs
