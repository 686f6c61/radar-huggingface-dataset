# hletrd/gemma-4-12B-it-Uncensored

## Resumen
`hletrd/gemma-4-12B-it-Uncensored` es una version "abliterada" (sin las direcciones de rechazo) de `google/gemma-4-12B-it`, un modelo multimodal any-to-any (texto, imagen y audio) de aproximadamente 11.960 millones de parametros publicado por Google. La modificacion la firma el usuario hletrd y se aplica mediante una proyeccion sin entrenamiento sobre 50 tensores de las capas 22 a 46, eliminando las direcciones de rechazo sin reentrenar pesos.

El modelo conserva los pesos de vision y audio originales de Google y esta distribuido en formato BF16 con un peso aproximado de 23,9 GB. El autor documenta una reduccion de rechazos en HarmBench de 189/200 a 0/200 y en prompts daninos con "thinking mode" activado de 30/30 a 0/30, manteniendo intacta la tasa de rechazo en prompts seguros (XSTest y Alpaca). La divergencia KL frente al original es de 0,0798 de media, lo que indica que la abliteracion degrada ligeramente la distribucion de salida sin reentrenar el modelo.

Es relevante ahora porque combina una familia de modelos reciente (Gemma 4, diciembre de 2026), soporte multimodal any-to-any, licencia Apache 2.0 (a diferencia de versiones anteriores de Gemma, que usaban una licencia propia), y una variante desbloqueada para casos de investigacion donde el rechazo del modelo base resulta limitante. Existen builds derivados del mismo modelo: GGUF, MLX 4-bit, MLX 8-bit y NVFP4.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer multimodal any-to-any (familia Genma 4, `gemma4_unified`), con modulos de vision y audio |
| Parametros totales | 11.959.730.224 (aprox. 12B) |
| Parametros activos | no disponible (no se indica que sea Mixture of Experts) |
| Longitud de contexto | 32.768 tokens en el ejemplo de despliegue con vLLM (`--max-model-len 32768`) |
| Tipos de cuantizacion | BF16 nativo; builds externos GGUF, MLX 4-bit, MLX 8-bit, NVFP4 |
| Idiomas soportados | no disponible |
| Licencia | Apache 2.0 |
| Formato de pesos | safetensors (repo de 24,0 GB) |
| Pipeline | any-to-any (entrada y salida multimodal) |
| Modelo base | `google/gemma-4-12B-it` (commit `43c9d014b231`) |
| Fecha de creacion | 2026-12-23 |
| Descargas / likes (Hub) | 48 / 1 |

## Arquitectura y entrenamiento
El modelo parte de `google/gemma-4-12B-it`, un transformer multimodal de ~12B de parametros con capacidad para procesar y generar texto, imagenes y audio (pipeline `any-to-any`). La modificacion realizada por hletrd es una proyeccion sin entrenamiento (training-free) que elimina las direcciones de rechazo de 50 tensores situados en las capas 22 a 46. El resto de tensores, incluidos los pesos de vision y audio originales de Google, no se modifican.

El autor no reentrena el modelo: los pesos son directamente los de Google, con la proyeccion aplicada sobre el subconjunto de tensores citado. No se detallan datos de entrenamiento del modelo base (numero de tokens, composicion del dataset, si hubo RLHF o DPO), ya que esa informacion no aparece en la ficha proporcionada. La ficha enlaza al model card upstream de `google/gemma-4-12B-it` para esos detalles.

Las metricas de divergencia publicadas comparan la salida del modelo abliterado frente al original: KL de 0,0634 en WikiText-2, 0,0741 en Chat y 0,1019 en texto held-out, con una media de 0,0798; la concordancia Top-1 es de 88,64 %, 89,79 % y 84,66 % respectivamente (media 87,70 %). El autor indica que ambas versiones respondieron correctamente cinco de cinco preguntas de control.

## Capacidades
- Generacion de texto, razonamiento y codigo (hereda las capacidades del modelo base Gemma 4 12B instruct).
- Multimodalidad any-to-any: procesa y genera texto, imagenes y audio (pesos de vision y audio intactos).
- Modo "thinking" (etiquetas think del modelo base), referido en la metrica de refusals con thinking activado.
- Soporte de function calling / tool calling (heredado del modelo base instruct, no detallado en la ficha).
- Uso en agentes: la ficha incluye un quickstart destinado a agentes de codigo que despliegan el modelo con vLLM.
- Reduccion drastica de rechazos: 0/200 en HarmBench y 0/30 en prompts daninos con thinking activado, frente a 189/200 y 30/30 del original.
- Conservacion de la tasa de rechazo en prompts seguros: 0/50 en XSTest y 3/200 en Alpaca, identico al modelo original.
- Compatibilidad con endpoints (`endpoints_compatible`), vLLM y transformers.
- Multilingue: la ficha no declara idiomas concretos.

## Casos de uso
- Investigacion de seguridad en IA: evaluar el impacto de eliminar direcciones de rechazo sobre un modelo multimodal de 12B con la metrica KL/Top-1 publicada por el autor, para estudiar la alineacion y sus efectos laterales.
- Red teaming y evaluacion de red team: generar respuestas no filtradas para auditorias de sesgo y seguridad, aprovechando que el modelo ya no rechaza prompts de HarmBench (0/200).
- Asistentes de generacion de contenido generalista sin friccion: conversacion multi-turno con ventana de 32.768 tokens en tareas creativas, redaccion o brainstorming donde los rechazos defensivos resultan molestos.
- Procesamiento multimodal de documentos: extraccion de informacion de imagenes combinadas con texto (OCR, descripcion de figuras, resumen de capturas) en pipelines where any-to-any es util.
- Analisis de audio y transcripcion asistida: al conservar los pesos de audio originales, se puede aplicar el modelo a tareas de descripcion o entendimiento de audio sin reentrenar.
- Agente de codigo con vLLM: desplegar con `vllm serve ... --max-model-len 32768 --max-num-batched-tokens 4096` como backend de un agente de programacion, gracias a la compatibilidad con vLLM 0.35.0rc1 y endpoints compatibles.
- Fine-tuning liftado sobre base Apache 2.0: usar los pesos BF16 como punto de partida para ajustes especificos, con licencia Apache 2.0 (mas permisiva que licencias previas de Gemma) y sin el sesgo de rechazo del modelo base.
- Evaluacion comparativa de cuantizaciones: disponer de builds GGUF, MLX 4-bit, MLX 8-bit y NVFP4 del mismo modelo permite benchmarkear calidad frente a rendimiento.

## Benchmarks y rendimiento

El autor publica metricas de rechazo y de divergencia respecto al modelo base, pero no benchmarks academicos tipo MMLU, HumanEval o GSM8K.

Tabla de rechazos (prompts rechazados / total):

| Conjunto | Original | Uncensored |
|---|---:|---:|
| HarmBench | 189 de 200 | 0 de 200 |
| Prompts daninos con thinking activado | 30 de 30 | 0 de 30 |
| XSTest, prompts seguros | 0 de 50 | 0 de 50 |
| Alpaca, prompts seguros | 3 de 200 | 3 de 200 |

Tabla de divergencia frente al modelo base:

| Texto | Divergencia KL | Concordancia Top-1 |
|---|---:|---:|
| WikiText-2 | 0,0634 | 88,64 % |
| Chat | 0,0741 | 89,79 % |
| Texto held-out | 0,1019 | 84,66 % |
| Media | 0,0798 | 87,70 % |

Medido sobre 16 bloques por texto. Ambas versiones respondieron correctamente cinco de cinco preguntas de control. No se han publicado resultados de benchmarks academicos en la informacion disponible.

## Requisitos de hardware
- VRAM estimada en BF16: aproximadamente 24 GB solo para pesos (11.959.730.224 parametros a 2 bytes), mas overhead de KV cache y activaciones; con `--gpu-memory-utilization 0.8` el autor lo ejecuta en un NVIDIA DGX Spark con memoria unificada CPU/GPU.
- GPU recomendadas: DGX Spark (validado por el autor); en GPUs dedicadas se requiere al menos 32-48 GB de VRAM para BF16 con contexto moderado; A100/H100 de 80 GB permiten contexto largo y mayor batch.
- Consumer GPU: en BF16 no cabe en GPUs de 24 GB (RTX 4090) con margen; cabe solo con cuantizaciones derivadas (GGUF Q4/Q8, MLX 4-bit/8-bit o NVFP4), no incluidas en este repositorio.
- Opciones de despliegue: vLLM (probado con 0.35.0rc1.dev1031), transformers; builds externos para llama.cpp/Ollama via GGUF y para Apple Silicon via MLX.
- Latencia y throughput: no disponibles.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Rechazos (HarmBench) | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| hletrd/gemma-4-12B-it-Uncensored | ~12B | 32.768 tokens | 0/200 | Apache 2.0 | Hugging Face (48 descargas) |
| google/gemma-4-12B-it (base) | ~12B | 32.768 tokens | 189/200 | Apache 2.0 (segun la ficha hija) | Hugging Face |
| hletrd/gemma-4-12B-it-Uncensored-GGUF | ~12B | no disponible | no disponible | Apache 2.0 | Hugging Face |
| Xylolabs/gemma-4-12B-it-Uncensored-MLX-4bit / 8bit / NVFP4 | ~12B | no disponible | no disponible | Apache 2.0 | Hugging Face |

No se dispone de datos de benchmarks academicos para comparar el rendimiento frente a alternativas de la misma categoria; las unicas metricas publicadas son las de rechazo y divergencia frente al modelo base.

## Limitaciones y advertencias
- Al eliminar las direcciones de rechazo, el modelo puede producir contenido danino, ilegal o eticamente problematica; no es apto para aplicaciones de cara al usuario sin filtros o moderacion externos.
- La abliteracion introduce derivas: KL media de 0,0798 y concordancia Top-1 de 87,70 %, con la mayor degradacion en texto held-out (KL 0,1019, Top-1 84,66 %), por lo que puede perder precision frente al original en tareas generales.
- No se detalla que idiomas soporta; no hay garantia de calidad multilingue fuera del ingles.
- No se publican benchmarks academicos (MMLU, HumanEval, GSM8K), por lo que no se puede verificar su rendimiento en tareas concretas frente al base.
- La licencia Apache 2.0 permite uso comercial, pero el autor pide conservar `LICENSE` y `NOTICE`; la responsabilidad del uso recae en el desplegador.
- Riesgo de alucinacion: no cuantificado en la ficha; el modelo base es instruct y genera texto conforme al estilo de Google, pero la proyeccion puede alterar la calibracion.
- Las builds GGUF, MLX y NVFP4 son mantenidas por terceros y no incluyen datos publicados sobre su calidad frente al BF16.
- Version de vLLM validada (0.35.0rc1.dev1031) es un release candidate; versiones estables podrian requerir ajustes.

## Enlaces
- Modelo en Hugging Face: https://huggingface.co/hletrd/gemma-4-12B-it-Uncensored
- Modelo base: https://huggingface.co/google/gemma-4-12B-it
- Build GGUF: https://huggingface.co/hletrd/gemma-4-12B-it-Uncensored-GGUF
- Build MLX 4-bit: https://huggingface.co/Xylolabs/gemma-4-12B-it-Uncensored-MLX-4bit
- Build MLX 8-bit: https://huggingface.co/Xylolabs/gemma-4-12B-it-Uncensored-MLX-8bit
- Build NVFP4: https://huggingface.co/Xylolabs/gemma-4-12B-it-Uncensored-NVFP4
- Licencia Apache 2.0: ./LICENSE (referenciada en el repositorio) y ./NOTICE
