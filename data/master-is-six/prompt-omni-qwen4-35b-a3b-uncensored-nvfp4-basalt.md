# master-is-six/Prompt-Omni-Qwen4-35B-A3B-Uncensored-NVFP4-Basalt

## Resumen

Prompt-Omni-Qwen4-35B-A3B-Uncensored-NVFP4-Basalt es un empaquetado cuantizado en formato nativo Basalt v2 para GPUs NVIDIA Blackwell (sm_120) del modelo Prompt-Omni-Qwen4-35B-A3B-Uncensored, que a su vez deriva de Qwen/Qwen4-35B-A3B. Lo publica el usuario master-is-six y combina una variante "abliterated" (sin los mecanismos de rechazo habituales) con un post-entrenamiento multi-etapa, orientado a tareas de prompt engineering e image-text-to-text.

El modelo es un MoE de 35B parametros totales con aproximadamente 3B activos por token, e incluye vision mediante un mmproj empaquetado, decodificacion especulativa con un drafter DFlash 2 de RadixArk y soporte nativo de MTP (multi-token prediction). El pack ocupa 32,02 GiB y se distribuye en 20 secciones con cuantizaciones mixtas: NVFP4 para expertos enrutados, IQ4_NL para Engram/PLE, int8 para proyecciones densas y de cabeza, y FP8 para hyper-connections.

Su relevancia es acotada pero concreta: es una de las pocas builds publicas que aprovechan el formato NVFP4 en Blackwell con un runtime especifico (Basalt >= 0.7.0), lo que permite ejecutar un MoE de 35B con vision en una unica RTX 5090 de 32 GB. La licencia es Apache-2.0 y solo declara soporte para ingles y chino.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer MoE (base Qwen4) con vision (mmproj), MTP y drafter DFlash 2 |
| Parametros totales | 35B (aproximado, segun nomenclatura 35B-A3B) |
| Parametros activos | ~3B por token (MoE) |
| Longitud de contexto | hasta 262.144 tokens en el ejemplo de despliegue (`--max-context 262144`) |
| Tipos de cuantizacion | NVFP4 (expertos enrutados), IQ4_NL (Engram/PLE), int8 (densas y cabeza), FP8 (hyper-connections) |
| Idiomas soportados | en, zh |
| Licencia | Apache-2.0 |
| Formato de pesos | `.basalt` (Basalt v2 nativo Blackwell); existen variantes GGUF, MLX 4-bit, W4A16-FP8PLE, FP8 y BF16 safetensors en el lineup del autor |

## Arquitectura y entrenamiento

El modelo base es un transformer con mezcla de expertos (MoE) de 35B parametros totales y unos 3B activos, derivado de Qwen4-35B-A3B. Sobre esa base, el autor aplica una "abliteration de baja distorsion optimizada" y un post-entrenamiento multi-etapa, cuyo detalle (numero de tokens, composicion del dataset, uso de RLHF/DPO) no esta disponible en la informacion proporcionada. La variante incluye vision mediante un mmproj empaquetado, lo que habilita el pipeline image-text-to-text.

El empaquetado Basalt v2 incorpora varias innovaciones de inferencia: cuantizacion mixta por tipo de tensor (NVFP4 para expertos, int8 para densas, FP8 para hyper-connections), un drafter DFlash 2 de RadixArk para decodificacion especulativa por bloques y soporte nativo de MTP. El pack se organiza en 20 secciones con un total de 32,02 GiB y verificacion SHA-256. No se detalla la composicion del dataset de post-entrenamiento ni los metodos de alineacion empleados.

## Capacidades

- Generacion de texto y razonamiento general en ingles y chino.
- Procesamiento de imagen y texto (pipeline image-text-to-text) gracias al mmproj de vision empaquetado.
- Prompt engineering: el nombre "Prompt-Omni" y el tag t2i sugieren especializacion en generacion y refinado de prompts, aunque no se detalla el alcance exacto.
- Decodificacion especulativa con DFlash 2 y MTP para acelerar la generacion.
- Modo "uncensored"/abliterated: se han atenuado los mecanismos de rechazo, lo que amplia el rango de respuestas pero elimina salvaguardas.
- Soporte de tool calling / function calling: no disponible en la informacion proporcionada.
- Capacidades de agente y multi-step reasoning: no disponible en la informacion proporcionada.
- Capacidades especiales (thinking mode, audio): no disponible en la informacion proporcionada.

## Casos de uso

- Generacion y refinado de prompts para modelos de texto a imagen: el modelo esta orientado explicitamente a prompt engineering y t2i, por lo que puede usarse para transformar descripciones vagas en prompts detallados y estructurados para difusion.
- Descripcion de imagenes y captioning: con el mmproj de vision puede generar descripciones y metadatos a partir de imagenes, util para catalogacion o accesibilidad.
- Despliegue local en una RTX 5090: el pack de 32,02 GiB cabe en 32 GB de VRAM, permitiendo inferencia de un MoE de 35B con vision en hardware de consumo de gama alta.
- Prototipado de pipelines multimodales en ingles y chino: adecuado para aplicaciones que requieran alternar entre ambos idiomas con entrada de imagen.
- Experimentacion con decodificacion especulativa: util para evaluar el rendimiento de DFlash 2 y MTP en Blackwell con el runtime Basalt.
- Investigacion sobre abliteration y alineacion: sirve como referencia para estudiar el efecto de la eliminacion de rechazos sobre la calidad y la seguridad del modelo.
- Generacion de contenido creativo sin restricciones de rechazo: para casos donde las salvaguardas estandar interfieran, asumiendo los riesgos asociados.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible.

## Requisitos de hardware

- VRAM estimada: el pack NVFP4 ocupa 32,02 GiB, por lo que requiere al menos 32 GB de VRAM; con contexto largo y KV cache en int8 la demanda crece.
- GPU recomendadas: NVIDIA Blackwell sm_120, es decir, RTX 5090 (32 GB) o RTX 5080; el formato no es compatible con generaciones anteriores.
- Cabe en GPU de consumo: si, en RTX 5090 de 32 GB; en RTX 5080 (16 GB) no cabe el pack completo.
- Opciones de despliegue: runtime Basalt >= 0.7.0 (`bin/basalt serve`); para otros entornos existen variantes GGUF (llama.cpp, LM Studio, Ollama), MLX 4-bit (Apple Silicon), W4A16-FP8PLE (vLLM, SGLang) y FP8 (H100/H200).
- Latencia y throughput: no disponible en la informacion proporcionada; el uso de DFlash 2 y MTP esta pensado para reducir la latencia de decodificacion.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Vision | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| Prompt-Omni-Qwen4-35B-A3B-Uncensored-NVFP4-Basalt | 35B (3B activos) | hasta 262.144 | Si (mmproj) | Apache-2.0 | HF, formato Basalt |
| Qwen/Qwen4-35B-A3B (base) | 35B (3B activos) | no disponible | no disponible | no disponible | HF |
| Prompt-Omni-Qwen4-35B-A3B-Uncensored (BF16) | 35B (3B activos) | no disponible | Si | Apache-2.0 | HF, safetensors |
| Prompt-Omni-Qwen4-35B-A3B-Uncensored-GGUF | 35B (3B activos) | no disponible | Si | Apache-2.0 | HF, GGUF |

Los datos de contexto, vision y licencia de Qwen4-35B-A3B no estan confirmados en la informacion proporcionada; se indican como no disponibles.

## Limitaciones y advertencias

- Modelo abliterated/uncensored: se han eliminado o atenuado los rechazos, lo que aumenta el riesgo de generar contenido danino, sesgado o inapropiado sin filtros.
- Riesgo de alucinacion: no se han publicado evaluaciones de fidelidad; al ser un post-entrenamiento sin datos de benchmark, la fiabilidad factual no esta verificada.
- Limitaciones de idioma: solo declara ingles y chino; el rendimiento en castellano no esta garantizado.
- Compatibilidad de hardware restringida: el formato NVFP4 Basalt solo funciona en Blackwell sm_120; en otras GPU hay que usar las variantes alternativas del lineup.
- Dependencia de un runtime especifico: requiere Basalt >= 0.7.0, una libreria menos extendida que vLLM o llama.cpp.
- Licencia Apache-2.0 permite uso comercial, pero el caracter uncensored traslada al desplegador la responsabilidad sobre el contenido generado.
- Sin descargas ni likes en el momento de la ficha: no hay validacion de la comunidad ni trazas de evaluacion publicas.
- El contexto de 262.144 tokens es el valor del ejemplo de despliegue; el contexto real soportado por el modelo base no se detalla.

## Enlaces

- Hugging Face: https://huggingface.co/master-is-six/Prompt-Omni-Qwen4-35B-A3B-Uncensored-NVFP4-Basalt
- Modelo base post-entrenado: https://huggingface.co/master-is-six/Prompt-Omni-Qwen4-35B-A3B-Uncensored
- Modelo base original: https://huggingface.co/Qwen/Qwen4-35B-A3B
- Drafter DFlash 2: https://huggingface.co/RadixArk/Qwen4-35B-A3B-Dflash2
- Variante GGUF: https://huggingface.co/master-is-six/Prompt-Omni-Qwen4-35B-A3B-Uncensored-GGUF
- Variante MLX 4-bit: https://huggingface.co/master-is-six/Prompt-Omni-Qwen4-35B-A3B-Uncensored-MLX-4bit
- Variante W4A16-FP8PLE: https://huggingface.co/master-is-six/Prompt-Omni-Qwen4-35B-A3B-Uncensored-W4A16-FP8PLE
- Variante FP8: https://huggingface.co/master-is-six/Prompt-Omni-Qwen4-35B-A3B-Uncensored-FP8
- Runtime Basalt: https://github.com/jesdga95/basalt
