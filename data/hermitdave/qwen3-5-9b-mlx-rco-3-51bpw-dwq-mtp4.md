# hermitdave/Qwen3.5-9B-MLX-RCO-3.51bpw-DWQ-mtp4

## Resumen

Esta ficha describe `hermitdave/Qwen3.5-9B-MLX-RCO-3.51bpw-DWQ-mtp4`, una cuantizacion de 3,51 bits por peso del modelo Qwen3.5-9B del equipo Qwen, publicada por el usuario hermitdave y pensada para su uso con la libreria mlx-lm en hardware Apple Silicon. A pesar del sufijo "DWQ" que aparece en el identificador del repositorio, el autor aclara de forma explicita que los pesos contenidos no incorporan refinamiento DWQ: se trata de la linea base RCO de 3,51 bpw sin DWQ, a la que se le ha injertado una cabeza MTP (multi-token prediction) y una torre de vision procedentes de otro artefacto de 4,63 bpw. El repositorio sustituye a una publicacion anterior etiquetada como DWQ.

El modelo base Qwen3.5-9B es un modelo multimodal de tipo image-text-to-text con arquitectura transformer densa y capacidad de vision, del que esta ficha no dispone de especificaciones completas de contexto, idiomas o datos de entrenamiento. La relevancia de este artefacto es practica: ofrece una version comprimida a ~8,15 GB en disco (frente al peso completo en BF16) que mantiene una fidelidad razonable respecto al modelo original, con una perplexity en WikiText-2 de 8,8773 frente a 9,0039 del BF16, y una precision zero-shot media de 57,75 en cinco tareas, practicamente identica a la del artefacto de 4,63 bpw.

Conviene subrayar que la cabeza MTP, aunque se activa y presenta una alta tasa de aceptacion (72,8% en d1), no aporta ninguna mejora de velocidad en este modelo denso de 9B; de hecho, lo ralentiza en las longitudes de contexto probadas. El autor recomienda dejar `mtp_enabled: false` salvo que se mida una ganancia real en el contexto objetivo.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer denso multimodal (image-text-to-text) con cabeza MTP y torre de vision; model_type `qwen3_5` |
| Parametros totales | 494.042.352 (segun safetensors; discrepante con el nombre "9B", ver limitaciones) |
| Parametros activos | No aplica (modelo denso, no MoE) |
| Longitud de contexto | No disponible |
| Tipos de cuantizacion | RCO de precision mixta 3/4/6 bits (3,51 bpw); cabeza MTP en 4 bits affine gs64; torre de vision en BF16 |
| Idiomas soportados | No disponible |
| Licencia | Apache 2.0 |
| Formato de pesos | Safetensors (libreria mlx-lm) |

## Arquitectura y entrenamiento

El modelo base es un transformer denso multimodal del equipo Qwen (familia Qwen3.5), con torre de vision para entrada de imagenes y texto. Sobre esa base, el autor aplica una cuantizacion RCO (mixed-precision) con mezcla de 3, 4 y 6 bits, apoyada en una matriz de importancia (`hermitdave/Qwen3.5-9B-imatrix`) y con `--lsq-refit`. No se empleo refinamiento DWQ en esta version. La cabeza MTP consta de 31 tensores en 4 bits affine gs64 y la torre de vision de 333 tensores en BF16, ambos copiados y verificados por hash desde el artefacto donante de 4,63 bpw.

El objetivo del injerto MTP es habilitar decodificacion especulativa en oMLX, con `mtp_num_hidden_layers = 1` y la configuracion de vision restaurada. No se dispone de informacion sobre el numero de tokens de entrenamiento del modelo base, la composicion del dataset ni si hubo RLHF o DPO. La innovacion tecnica destacable de este artefacto es el propio proceso de cuantizacion mixta con imatrix y el injerto verificado de cabezas auxiliares, asi como la validacion de fidelidad mediante KL frente a BF16 y frente a un profesor de 8 bits.

## Capacidades

- Generacion de texto y conversacion multi-turno (pipeline conversational).
- Entrada de imagenes y texto (image-text-to-text): la torre de vision esta restaurada, aunque el autor no evaluo entradas de imagen en esta version.
- Razonamiento y respuesta a preguntas de conocimiento general (evaluado en MMLU, ARC, HellaSwag, WinoGrande).
- Decodificacion especulativa mediante cabeza MTP (funciona mecanicamente, sin ganancia de velocidad medida).
- Soporte de tool calling / function calling: no disponible en la informacion proporcionada.
- Soporte de agentes y razonamiento multi-paso: no disponible en la informacion proporcionada.
- Capacidades multilingues: no disponible en la informacion proporcionada.

## Casos de uso

- Inferencia local en Mac con Apple Silicon: el formato mlx-lm y el tamano de ~8,15 GB en disco permiten ejecutar el modelo en equipos con memoria unificada suficiente, sin GPU dedicada.
- Prototipado de aplicaciones conversacionales: el pipeline conversational y la licencia Apache 2.0 permiten integrar el modelo en demos y pruebas de concepto sin restricciones de uso comercial.
- Evaluacion de tecnicas de cuantizacion: los ficheros de validacion incluidos (KL, perplexity, acuerdo top-1) sirven como referencia para comparar estrategias RCO, DWQ y precisiones superiores en el mismo modelo base.
- Procesamiento de documentos con imagen y texto: al conservar la torre de vision, puede emplearse en tareas de descripcion o extraccion de informacion de imagenes, aunque el autor advierte que no evaluo esta capacidad.
- Investigacion sobre decodificacion especulativa: el artefacto incluye controles de aceptacion MTP (incluido el caso DWQ que colapsa la aceptacion), utiles para estudiar el acoplamiento entre tronco y cabeza borrador.
- Clasificacion y respuesta zero-shot: con una precision media de 57,75 en cinco tareas, es adecuado para tareas de clasificacion ligera y generacion de respuestas cortas en entornos con recursos limitados.
- Despliegue en pipelines de bajo consumo: al ocupar menos memoria que el BF16, permite ejecutar varias instancias o dejar margen para otros procesos en el mismo equipo.

## Benchmarks y rendimiento

Fidelidad frente a BF16 (WikiText-103, seq 513, temperatura 0; menor KL es mejor):

| Referencia | Validacion 64 muestras | Holdout disjunto 16 muestras |
|---|---:|---:|
| KL vs BF16 | 0,065482 | 0,067125 |
| KL vs profesor 8 bits | 0,060350 | 0,066933 |

Perplexity en WikiText-2 (corpus fijado, 199.902 tokens, contexto 2048): BF16 9,0039; esta cuantizacion 8,8773.

Acuerdo top-1 frente a BF16 en 20.480 posiciones: 83,32% global; 98,57% en decisiones claras, 87,66% en margen medio y 54,98% en casi-empates.

Precision zero-shot (5 tareas x 400 ejemplos, temperatura 0):

| ARC-Ch | ARC-Easy | HellaSwag | WinoGrande | MMLU | Media |
|---:|---:|---:|---:|---:|---:|
| 53,75 | 81,25 | 50,00 | 55,75 | 48,00 | 57,75 |

Rendimiento MTP (oMLX):

| Prompt | Aceptacion d1 / d3 | TPS sin MTP | TPS d1 | TPS d3 |
|---|---:|---:|---:|---:|
| Corto | 72,8% / 68,1% | 20,69 | 14,72 | 9,22 |
| ~1,5k tokens | 72,8% / 67,4% | 19,86 | 13,62 | 9,01 |

## Requisitos de hardware

- Memoria: el artefacto ocupa 8,152 GB en disco (7,10 GB de tronco de texto + 1,05 GB de injerto); se recomienda al menos ~10-12 GB de memoria unificada libre para cargar pesos y contexto.
- Hardware objetivo: Apple Silicon (mlx-lm), con memoria unificada suficiente; no esta pensado para GPU NVIDIA.
- GPU dedicadas (A100, H100, RTX 4090): no aplica directamente, ya que el formato es mlx-lm y no safetensors estandar para vLLM o TGI.
- Opciones de despliegue: mlx-lm y oMLX (con `model_type_override: "vlm"` para entradas de vision); vLLM, llama.cpp, Ollama y TGI no estan soportados segun la informacion disponible.
- Latencia y throughput: medidos en oMLX sin MTP a 20,69-21,54 tok/s en los casos probados; con MTP activado el rendimiento cae a 14,72 tok/s (d1) y 9,22 tok/s (d3).

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Precision media (5 tareas) | Licencia | Formato |
|---|---:|---|---:|---|---|
| Este artefacto (3,51 bpw) | 494 M (segun safetensors) | No disponible | 57,75 | Apache 2.0 | Safetensors (mlx-lm) |
| `hermitdave/Qwen3.5-9B-MLX-RCO-4,63bpw-mtp4` | No disponible | No disponible | 57,85 | Apache 2.0 | Safetensors (mlx-lm) |
| Qwen3.5-9B BF16 (base) | 9B (nominal) | No disponible | No disponible (PPL WikiText-2 9,0039) | Apache 2.0 | Safetensors |

## Limitaciones y advertencias

- Compresion con perdida: es una cuantizacion, no un fine-tune; puede degradar tareas sensibles a precision numerica.
- La cabeza MTP no aporta ganancia de velocidad en este modelo denso; el autor recomienda dejarla desactivada salvo medicion propia.
- Las entradas de imagen no fueron evaluadas por el autor; el rendimiento multimodal es incierto.
- Discrepancia de parametros: el nombre indica 9B, pero safetensors reporta 494.042.352 parametros totales; conviene verificar el conteo real antes de dimensionar el despliegue.
- El identificador conserva la etiqueta "DWQ" aunque los pesos no incluyen ese refinamiento; puede inducir a confusion.
- Riesgo de alucinacion y sesgos: no documentados en la informacion disponible; aplican los del modelo base Qwen3.5-9B.
- Idiomas soportados no documentados; se desconoce el comportamiento fuera del ingles evaluado.
- Licencia Apache 2.0: permite uso comercial, pero se debe mantener la atribucion al equipo Qwen y al autor de la cuantizacion.

## Enlaces

- Hugging Face: https://huggingface.co/hermitdave/Qwen3.5-9B-MLX-RCO-3.51bpw-DWQ-mtp4
- Modelo base: https://huggingface.co/Qwen/Qwen3.5-9B
- Imatrix: https://huggingface.co/hermitdave/Qwen3.5-9B-imatrix
- Donante MTP/vision (4,63 bpw): https://huggingface.co/hermitdave/Qwen3.5-9B-MLX-RCO-4.63bpw-mtp4
