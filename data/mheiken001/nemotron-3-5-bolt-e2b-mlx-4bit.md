# mheiken001/Nemotron-3.5-Bolt-E2B-MLX-4bit

## Resumen

Nemotron-3.5-Bolt-E2B-MLX-4bit es una cuantizacion no oficial en 4 bits del modelo NVIDIA Nemotron 3.5 Bolt E2B (BF16), empaquetada en formato MLX para su ejecucion en Apple silicon. La ha publicado el usuario mheiken001 y no es una release oficial de NVIDIA. El modelo base es multimodal (image-text-to-text) y esta post-entrenado a partir de Google Gemma 4 E2B, por lo que hereda la arquitectura `Gemma4ForConditionalGeneration`.

La relevancia de esta ficha radica en que permite ejecutar un modelo multimodal de NVIDIA en equipos con chip de Apple mediante la libreria `mlx-vlm`, con pesos cuantizados de forma afina (4 bits, group size 64) que reducen el tamano del repositorio a 3,6 GB. Las proyecciones de embedding multimodal se mantienen en bf16, tal como hace `mlx-vlm` por defecto para Gemma 4.

El modelo soporta modo de razonamiento (thinking) activado por defecto, que puede desactivarse pasando `enable_thinking=false` a la plantilla de chat. La licencia es OpenMDW 1.1, con atribucion a Gemma 4 E2B bajo Apache 2.0.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Gemma 4 E2B (`Gemma4ForConditionalGeneration`), multimodal image-text-to-text |
| Parametros totales | no disponible (el recuento de parametros del repo no esta verificado; no se debe inferir tamano a partir de el) |
| Parametros activos | no disponible |
| Longitud de contexto | no disponible |
| Tipos de cuantizacion | 4 bits, cuantizacion afina, group size 64; proyecciones de embedding multimodal en bf16 |
| Idiomas soportados | no disponible |
| Licencia | OpenMDW 1.1 (modelo base NVIDIA); Gemma 4 E2B bajo Apache 2.0 |
| Formato de pesos | safetensors (formato MLX), libreria `mlx` / `mlx-vlm` |

## Arquitectura y entrenamiento

La arquitectura es identica a la de Gemma 4 E2B (`Gemma4ForConditionalGeneration`), un modelo multimodal de tipo image-text-to-text. Al ser una conversion cuantizada, los pesos no estan modificados salvo por la cuantizacion en 4 bits. La cuantizacion se realizo con `mlx-vlm 0.8.4` (mlx 0.32.5) mediante el comando `mlx_vlm.convert` con `--q-bits 4 --q-group-size 64 --q-mode affine`.

El modelo base NVIDIA Nemotron 3.5 Bolt E2B esta post-entrenado a partir de Google Gemma 4 E2B. No se dispone en la informacion proporcionada de datos sobre el numero de tokens de entrenamiento, la composicion del dataset ni si hubo RLHF o DPO. Tampoco se detallan innovaciones tecnicas especificas mas alla del modo de razonamiento (thinking) activado por defecto en la plantilla de chat.

## Capacidades

- Generacion multimodal image-text-to-text: acepta imagenes y texto como entrada.
- Modo de razonamiento (thinking) activado por defecto; se puede desactivar con `enable_thinking=false` en la plantilla de chat para respuestas directas.
- Conversacion multi-turno (tag `conversational`).
- Compatibilidad con el ecosistema `mlx-vlm`: funciona en cualquier entorno donde funcione `mlx-community/gemma-4-e2b-it-4bit`.
- Soporte de tool calling / function calling: no disponible en la informacion proporcionada.
- Soporte de agentes y razonamiento multi-paso: no disponible en la informacion proporcionada.
- Capacidades multilingues: no disponible (idiomas no disponibles).
- Capacidades de vision: si, por la naturaleza image-text-to-text del pipeline.

## Casos de uso

- Inferencia local multimodal en Apple silicon: el modelo se ejecuta con `mlx-vlm` en equipos con chip de Apple, aprovechando la cuantizacion 4 bits (repositorio de 3,6 GB) para reducir el consumo de memoria unificada.
- Descripcion y analisis de imagenes en local: al ser image-text-to-text, permite tareas de captioning, respuesta visual a preguntas (VQA) o extraccion de informacion de imagenes sin depender de la nube.
- Asistentes conversacionales con razonamiento: el modo thinking activado por defecto permite respuestas con cadena de razonamiento; para respuestas rapidas se desactiva con `enable_thinking=false`.
- Prototipado de pipelines multimodales: al ser compatible con `mlx-vlm` y con la misma arquitectura que Gemma 4 E2B, sirve para probar flujos de vision-lenguaje en desarrollo antes de desplegar en produccion.
- Evaluacion comparativa de cuantizaciones: permite comparar el comportamiento de Nemotron 3.5 Bolt E2B en BF16 frente a la version 4-bit MLX en tareas de vision y texto.
- Resumen de documentos con imagenes: el modo thinking y la ventana de contexto (no disponible) permiten resumir contenido mixto texto-imagen en entornos locales.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible.

## Requisitos de hardware

- VRAM/memoria unificada estimada: el repositorio ocupa 3,6 GB en cuantizacion 4-bit; el consumo real de memoria no esta verificado y no debe inferirse del recuento de parametros.
- GPU recomendadas: hardware Apple silicon con soporte MLX (la model card indica que funciona donde funcione `mlx-community/gemma-4-e2b-it-4bit`).
- Cabe en GPU consumer: si, en equipos Apple silicon con memoria unificada suficiente para alojar los pesos 4-bit y el contexto; no se especifica un minimo concreto.
- Opciones de despliegue: `mlx-vlm` (libreria `mlx`), mediante `python -m mlx_vlm.generate`. No se indica soporte de vLLM, llama.cpp, Ollama ni TGI.
- Latencia y throughput: no disponible.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Licencia | Disponibilidad |
|---|---|---|---|---|
| Nemotron-3.5-Bolt-E2B-MLX-4bit (este) | no disponible | no disponible | OpenMDW 1.1 (base Gemma 4 E2B Apache 2.0) | Hugging Face, formato MLX 4-bit |
| nvidia/NVIDIA-Nemotron-3.5-Bolt-E2B-BF16 | no disponible | no disponible | OpenMDW 1.1 | Hugging Face, BF16 |
| mlx-community/gemma-4-e2b-it-4bit | no disponible | no disponible | Apache 2.0 | Hugging Face, formato MLX 4-bit |

La comparativa se limita a los modelos referenciados en la informacion proporcionada; no se dispone de datos de parametros, contexto ni rendimiento para establecer una comparacion cuantitativa.

## Limitaciones y advertencias

- Es una conversion no oficial: no es una release de NVIDIA y no cuenta con su soporte.
- Licencia OpenMDW 1.1: es necesario revisar los terminos de la licencia para uso comercial; el modelo base Gemma 4 E2B esta bajo Apache 2.0 y requiere atribucion (recogida en el fichero NOTICE).
- Solo formato MLX: esta orientado a Apple silicon; no es directamente utilizable en CUDA ni en otros entornos sin reconversion.
- Idiomas soportados no disponibles: no se puede garantizar cobertura multilingue.
- Longitud de contexto no disponible: limita la planificacion de tareas con entradas largas.
- Riesgo de alucinacion: no se han publicado evaluaciones que lo cuantifiquen.
- El recuento de parametros del repositorio no esta verificado; no se debe usar para estimar VRAM ni tamano real del modelo.
- El modo thinking esta activado por defecto, lo que incrementa la latencia y el consumo de tokens si no se desactiva explicitamente.

## Enlaces

- Hugging Face: https://huggingface.co/mheiken001/Nemotron-3.5-Bolt-E2B-MLX-4bit
- Modelo base: https://huggingface.co/nvidia/NVIDIA-Nemotron-3.5-Bolt-E2B-BF16
- Licencia OpenMDW 1.1: https://openmdw.ai/license/1-1/
- Referencia de compatibilidad MLX: https://huggingface.co/mlx-community/gemma-4-e2b-it-4bit
