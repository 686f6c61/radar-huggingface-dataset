# divinetribe/Nemotron-3-Nano-Omni-30B-Abliterated-MM-bf16

## Resumen

Nemotron-3-Nano-Omni-30B-Abliterated-MM-bf16 es una version "abliterada" (sin alineamiento de rechazo) del modelo multimodal tri-modal Nemotron-3-Nano-Omni-30B de NVIDIA, publicada por el usuario divinetribe en formato MLX y precision bf16 para Apple Silicon. El modelo procesa texto, imagen y audio de forma conjunta, y su arquitectura de referencia es NemotronH_Nano_Omni_Reasoning_V3, un hibrido que combina capas Mamba y atencion con mezcla de expertos (MoE), segun se deduce de los nombres de tensores mencionados en la model card (mamba `out_proj`, atencion `o_proj`, MoE `fc2`, expertos compartidos `down_proj`).

La modificacion principal consiste en una ablacion direccional del vector de rechazo (metodo de Arditi et al.) aplicada unicamente a la pila de lenguaje, mientras que las torres de vision y audio se copian sin cambios. El autor indica que la direccion de rechazo estaba repartida en dos bloques (16 y 31), por lo que una ablacion de una sola capa no es suficiente. El resultado es un modelo que mantiene las capacidades de descripcion de imagenes y transcripcion de audio, pero sin las negativas de seguridad del modelo original.

Es relevante porque, segun el autor, se trata de la primera variante abliterada de un modelo Omni en MLX, lo que permite ejecutar inferencia multimodal local en Mac con Apple Silicon, algo que las versiones NVFP4 o GGUF existentes no permiten de forma nativa. El repositorio ocupa 66,0 GB y los metadatos del Hub reportan 33.015.598.918 parametros totales.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Hibrida Mamba + atencion + MoE (familia NemotronH_Nano_Omni_Reasoning_V3) |
| Parametros totales | 33.015.598.918 (segun metadatos del Hub; el nombre comercial indica 30B) |
| Parametros activos | no disponible (el sufijo A3B del modelo base sugiere ~3B activos, dato no confirmado en la informacion proporcionada) |
| Longitud de contexto | no disponible |
| Tipos de cuantizacion | bf16 (pesos completos); existe una conversion GGUF Q4_K_M realizada por terceros |
| Idiomas soportados | no disponible |
| Licencia | other (heredada del modelo base; condiciones no detalladas) |
| Formato de pesos | safetensors (MLX, bf16); GGUF disponible en repositorio de terceros |

Otros datos tecnicos relevantes: 1.481 tensores en total (401 de lenguaje abliterado, 390 de vision, 684 de audio y 6 de proyeccion), con nombres identicos a los del modelo base. Tamano del repositorio: 66,0 GB. Libreria: mlx.

## Arquitectura y entrenamiento

El modelo es un transformer hibrido de tipo MoE con capas Mamba para modelado de secuencia eficiente y capas de atencion, complementado con torres dedicadas de vision y audio que se proyectan al espacio del modelo de lenguaje (6 tensores de proyeccion). La model card menciona explicitamente proyecciones de escritura residual en capas Mamba (`out_proj`), atencion (`o_proj`), expertos enrutados MoE (`fc2`) y expertos compartidos (`down_proj`), lo que confirma la presencia de atencion y de mezcla de expertos en el bloque de lenguaje. El pipeline declarado es image-text-to-text.

No se dispone de informacion sobre el numero de tokens de entrenamiento, la composicion del dataset, ni si el modelo base empleo RLHF o DPO. La unica intervencion documentada es la ablacion direccional del vector de rechazo mediante ortogonalizacion de Gram-Schmidt sobre dos direcciones (bloques 16 y 31) que se restan de todas las proyecciones que escriben en el flujo residual, incluidas las embeddings de tokens. El autor declara haber verificado la eliminacion del rechazo en 6 de 6 casos de un conjunto danino reservado.

## Capacidades

- Generacion de texto y razonamiento conversacional (el modelo base incluye "Reasoning" en su identificador; la model card menciona etiquetas think como parte del formato de razonamiento).
- Comprension de imagenes: descripcion de imagenes y entrada image-text-to-text.
- Procesamiento de audio: transcripcion de voz.
- Capacidad multimodal combinada texto + vision + audio en una misma arquitectura.
- Conversacion multi-turno (tag conversational).
- Eliminacion del rechazo en la pila de lenguaje, verificada en 6/6 casos de un conjunto de prueba danino.
- Soporte de tool calling y function calling: no disponible en la informacion proporcionada.
- Soporte de agentes y razonamiento multi-paso: el autor lo incluye en el leaderboard "Agent-12" de modelos locales para tareas de agente, pero no se detallan capacidades especificas.
- Capacidades multilingues: no disponible.

## Casos de uso

- Descripcion automatica de imagenes en local: el modelo acepta una imagen y un prompt de texto mediante `mlx_vlm generate` y genera una descripcion, lo que permite catalogar o etiquetar imagenes sin enviar datos a la nube en equipos Apple Silicon.
- Transcripcion de audio en local: la torre de audio permite transcribir voz directamente en el dispositivo, util para actas de reunion o notas de voz en flujos privados.
- Asistente multimodal de escritorio en Mac: al ejecutarse sobre MLX con `mlx-vlm` 0.6.12 o superior, puede integrarse en aplicaciones de escritorio que combinen texto, imagen y audio en una sola interfaz conversacional.
- Agente local en Apple Silicon: el autor lo integra en "Claude Code Local", un servidor local compatible con la API de Anthropic que ejecuta Claude Code en el dispositivo; el modelo actua como uno de los "fighters" disponibles para tareas de agente.
- Evaluacion de investigacion sobre alineamiento y seguridad: al ser una version abliterada con el metodo documentado (ablacion direccional en dos bloques), sirve como caso de estudio reproducible para medir el efecto de eliminar el vector de rechazo en un modelo multimodal.
- Procesamiento de documentos con imagen y texto: la combinacion image-text-to-text permite extraer informacion de capturas, formularios o figuras acompanadas de instrucciones textuales en un pipeline local.
- Despliegue en llama.cpp con cuantizacion Q4_K_M: mediante la conversion GGUF publicada por terceros y el `mmproj` combinado de audio y vision, el modelo puede ejecutarse en entornos fuera de Apple Silicon con menor huella de memoria.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible. La unica metrica de evaluacion mencionada es la verificacion de eliminacion del rechazo en 6 de 6 casos de un conjunto danino reservado, sin datos comparativos de MMLU, HumanEval, GSM8K ni similares.

## Requisitos de hardware

- VRAM/memoria estimada: el repositorio en bf16 ocupa 66,0 GB, por lo que la inferencia en precision completa requiere del orden de 66 GB de memoria unificada o VRAM (la model card indica "~62GB" para los pesos).
- GPU recomendadas: no se indican GPU concretas; el formato es MLX, orientado a Apple Silicon (Mac con memoria unificada de 64 GB o superior para bf16).
- Cabe en GPU de consumo: en bf16 no cabe en GPUs de consumo tipicas (24 GB). La version GGUF Q4_K_M de terceros reduce la huella y podria ejecutarse en GPUs con ~20-24 GB, aunque no se proporcionan cifras exactas.
- Opciones de despliegue: `mlx-vlm` (version 0.6.12 o superior con soporte Omni) para Apple Silicon; llama.cpp con la conversion GGUF de wacomctl672 y el `mmproj` combinado de audio y vision de ggml-org. No se mencionan vLLM, Ollama ni TGI.
- Latencia y throughput: no disponibles.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Modalidades | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| Nemotron-3-Nano-Omni-30B-Abliterated-MM-bf16 (este) | 33.015.598.918 | no disponible | texto, imagen, audio | other | MLX bf16; GGUF Q4_K_M de terceros |
| mlx-community/Nemotron-3-Nano-Omni-30B-A3B-Reasoning-bf16 (base) | no disponible en la informacion | no disponible | texto, imagen, audio | no disponible | MLX bf16 |
| Otras builds abliteradas de Omni (NVFP4 / GGUF) | no disponible | no disponible | texto, imagen, audio | no disponible | NVFP4 y GGUF, no ejecutables en Mac segun el autor |
| wacomctl672/Nemotron-3-Nano-Omni-30B-Abliterated-MM-GGUF | no disponible | no disponible | texto, imagen, audio | no disponible | GGUF Q4_K_M para llama.cpp |

La comparativa se limita a variantes del mismo modelo base, ya que la informacion proporcionada no incluye datos de modelos de otras familias. La diferencia clave frente al base es la eliminacion del rechazo y frente a las otras builds abliteradas, el soporte nativo MLX para Apple Silicon.

## Limitaciones y advertencias

- El alineamiento de seguridad ha sido eliminado de la pila de lenguaje; el autor advierte explicitamente que el usuario es responsable de lo que genere. No es apto para despliegues de produccion orientados al publico sin filtros adicionales.
- Riesgo de alucinacion: no se han publicado evaluaciones de fidelidad ni de tasas de alucinacion; al tratarse de un modelo de razonamiento multimodal sin datos de benchmark, el riesgo no esta cuantificado.
- La ablacion se aplico solo a la pila de lenguaje; las torres de vision y audio se copiaron sin cambios, por lo que el comportamiento de seguridad multimodal puede ser inconsistente.
- Limitaciones de contexto e idioma: no disponibles en la informacion proporcionada.
- Restricciones de licencia: la licencia es "other" heredada del modelo base de NVIDIA; no se detallan las condiciones de uso comercial en la informacion disponible, por lo que debe consultarse la licencia del modelo original antes de cualquier uso comercial.
- Requiere `mlx-vlm` 0.6.12 o superior con soporte Omni; versiones anteriores no funcionaran.
- La conversion a GGUF requiere un parche manual en `llama.cpp/conversion/nemotron.py` (mapeo de `switch_mlp.fc1.weight` y `switch_mlp.fc2.weight` a `ffn_up_exps.weight` y `ffn_down_exps.weight`).
- El modelo esta orientado a Apple Silicon en su formato principal; en otras plataformas depende de conversiones de terceros no oficiales.
- El repositorio ocupa 66,0 GB en bf16, lo que exige hardware con memoria unificada o VRAM elevada.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/divinetribe/Nemotron-3-Nano-Omni-30B-Abliterated-MM-bf16
- Modelo base: https://huggingface.co/mlx-community/Nemotron-3-Nano-Omni-30B-A3B-Reasoning-bf16
- Conversion GGUF de terceros: https://huggingface.co/wacomctl672/Nemotron-3-Nano-Omni-30B-Abliterated-MM-GGUF
- Discusion con detalles de la conversion GGUF: https://huggingface.co/divinetribe/Nemotron-3-Nano-Omni-30B-Abliterated-MM-bf16/discussions/1
- Codigo fuente en GitHub: https://github.com/nicedreamzapp/nemotron-omni-mlx
- Proyecto Claude Code Local: https://github.com/nicedreamzapp/claude-code-local
- Leaderboard Agent-12: https://nicedreamzapp.github.io/agent12/
- Perfil del autor en GitHub: https://github.com/nicedreamzapp
- Perfil del autor en Hugging Face: https://huggingface.co/divinetribe
