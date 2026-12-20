# litert-community/Inkling-2-Mini

## Resumen

Inkling-2-Mini es un modelo multimodal de tipo vision-language y arquitectura MoE (mixture of experts) desarrollado por Thinking Machines, del que la comunidad LiteRT publica una conversión cuantizada para su ejecución en dispositivo mediante LiteRT-LM, el runtime de Google para modelos locales. Esta ficha cubre la versión de litert-community, orientada a inferencia on-device con entrada de texto e imagen, no el modelo base original.

La relevancia de esta conversión radica en que ofrece pesos precompilados y cuantizados (int4 mixto para GPU, int8 para CPU) con rendimiento medido en Apple M4 Max: hasta 43,40 tok/s de decodificación en GPU con el fichero MoE fusionado y la versión nightly 0.21.0.dev20261213, y 36,75 tok/s con la versión estable 0.21.0. El repositorio ocupa 87,7 GB e incluye varios ficheros de 19,91 a 27,74 GB según backend.

El modelo expone un modo de razonamiento (etiquetas think) y capacidades de descripción y comprensión de imágenes, lo que lo sitúa como opción para prototipos de visión por computador local sin depender de API en la nube.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | MoE (mixture of experts), multimodal vision-language |
| Parametros totales | no disponible |
| Parametros activos | no disponible |
| Longitud de contexto | no disponible |
| Tipos de cuantizacion | int4 mixto (GPU), int8 (CPU) |
| Idiomas soportados | no disponible |
| Licencia | Apache 2.0 |
| Formato de pesos | LiteRT-LM (.litertlm) |

## Arquitectura y entrenamiento

La model card indica que el modelo base es `thinkingmachines/Inkling-2-Mini` y que esta versión es una conversión cuantizada a LiteRT-LM para entrada de texto e imagen. Se etiqueta explícitamente como MoE y vision-language, con pipeline `image-text-to-text`. No se proporcionan detalles sobre número de parámetros totales o activos, composición del dataset de entrenamiento, número de tokens vistos ni si hubo fases de RLHF o DPO.

La conversión incluye variantes optimizadas: un fichero GPU con operador MoE fusionado (`mixed_int4_moe_fused_gpu`, 19,91 GB), otro con operador MoE no fusionado (`mixed_int4_moe_gpu`, 19,91 GB), un fichero GPU anterior (`mixed_int4_gpu`, 20,17 GB) y un fichero int8 para CPU (27,74 GB). La model card documenta que el fichero fusionado rinde mejor en decodificación que el MoE no fusionado y que el fichero GPU antiguo decodificaba a 8,81 tok/s con la nightly del 15 de diciembre de 2026.

## Capacidades

- Generacion de texto y razonamiento con modo de pensamiento (etiquetas think).
- Comprension y descripcion de imagenes (vision-language, pipeline image-text-to-text).
- Inferencia on-device en GPU y CPU mediante LiteRT-LM.
- Soporte multimodal de texto e imagen como entrada.
- No se documenta soporte de tool calling, function calling ni uso como agente multi-paso.
- No se documenta capacidades de audio ni de generacion de imagen.
- Cobertura multilingue no disponible en la informacion proporcionada.

## Casos de uso

- Descripcion de imagenes en local: el modelo acepta una imagen adjunta y un prompt de texto y devuelve una descripcion; la model card muestra un ejemplo real con una foto de un gato de Pallas sobre nieve.
- Prototipos de vision por computador en portatil: al ejecutarse sobre LiteRT-LM en Apple M4 Max a decenas de tokens por segundo, permite iterar en local sin enviar imagenes a un servicio externo.
- Asistentes de accesibilidad: descripcion de imagenes para usuarios con discapacidad visual, ejecutandose en el propio dispositivo con el fichero int8 en CPU.
- Clasificacion y etiquetado de imagenes en pipelines offline: procesar lotes de imagenes con un prompt estructurado y extraer texto descriptivo para indexacion posterior.
- Analisis de capturas y documentos escaneados: extraer contenido textual de imagenes mediante prompts de lectura, aprovechando la entrada multimodal.
- Demostraciones y evaluacion de LiteRT-LM: el repositorio sirve como referencia para medir rendimiento de MoE cuantizado en GPU y comparar el fichero fusionado frente al no fusionado.
- Aplicaciones de escritorio con privacidad estricta: todo el procesamiento ocurre en el equipo del usuario, sin llamadas de red, util para entornos con requisitos de confidencialidad.

## Benchmarks y rendimiento

La model card reporta mediciones de decodificacion en Apple M4 Max con 128 GB y macOS 27.0, prompt de 1.024 tokens y 256 tokens generados, solo texto:

| Configuracion | Runtime | Decodificacion (tok/s) | Fecha |
|---|---|---|---|
| Fichero GPU MoE fusionado | litert-lm-nightly 0.21.0.dev20261213 | 43,40 | 2026-12-20 |
| Fichero GPU MoE fusionado | litert-lm 0.21.0 | 36,75 | 2026-12-20 |
| Fichero GPU antiguo | litert-lm-nightly | 8,81 | 2026-12-15 |

En el benchmark de LiteRT-LM 0.19.2 el fichero GPU antiguo consumia mas memoria que el int8 y la creacion del motor tardaba mas. Los ficheros MoE fusionado y no fusionado junto con sus caches ocupan 36,8-36,9 GB de disco; el fichero GPU antiguo con caches, 34,46 GB; y el int8 con caches de CPU, 54,77 GB.

No se han publicado resultados de benchmarks de calidad (MMLU, HumanEval, GSM8K u otros) en la informacion disponible.

## Requisitos de hardware

- VRAM estimada: no disponible de forma explicita; los ficheros GPU ocupan 19,91-20,17 GB, por lo que se requiere al menos esa cantidad de memoria de GPU junto con el overhead del runtime.
- GPU recomendadas: la model card solo verifica Apple M4 Max con 128 GB; no se documentan pruebas en A100, H100 ni RTX 4090.
- Encaje en GPU de consumo: no confirmado; el tamano de fichero de ~20 GB excede la VRAM de la mayoria de GPU de consumo actuales, aunque no se aportan mediciones.
- Opciones de despliegue: LiteRT-LM (CLI `litert-lm run`), con backend GPU o CPU y vision-backend GPU o CPU; versiones verificadas 0.19.2, 0.20.0, 0.21.0 y nightly 0.21.0.dev20261213. No se mencionan vLLM, llama.cpp, Ollama ni TGI.
- Latencia y throughput: 43,40 tok/s y 36,75 tok/s en decodificacion GPU segun configuracion; no hay datos de CPU ni de latencia de prefill.
- Requisitos de entorno: Python 3.11 o superior para litert-lm 0.21.0; Python 3.13 para 0.19.2.

## Comparativa con modelos similares

No se han proporcionado datos de modelos comparables en la informacion disponible. La unica referencia adicional es el modelo base `thinkingmachines/Inkling-2-Mini`, del que esta version es una conversion cuantizada para LiteRT-LM.

| Modelo | Parametros | Contexto | Licencia | Formato |
|---|---|---|---|---|
| litert-community/Inkling-2-Mini | no disponible | no disponible | Apache 2.0 | .litertlm |
| thinkingmachines/Inkling-2-Mini (base) | no disponible | no disponible | no disponible | no disponible |

## Limitaciones y advertencias

- Con `litert-lm` 0.20.1 el fichero GPU MoE fusionado devuelve solo caracteres `!`; la model card remite a la seccion "When it does not work".
- Con la nightly 0.21.0.dev20261213 se emite en stderr la linea `AGX: exceeded compiled variants footprint limit`, aunque el proceso termina con codigo 0.
- El fichero GPU antiguo decodifica a 8,81 tok/s con la nightly, muy por debajo de los 36-43 tok/s del fichero fusionado.
- Riesgo de alucinacion no cuantificado; no hay benchmarks de calidad publicados.
- Sesgos conocidos no disponibles.
- Cobertura de idiomas no disponible; no se garantiza soporte multilingue.
- Licencia Apache 2.0: permite uso comercial, pero el modelo base puede tener condiciones adicionales no documentadas en esta ficha.
- El repositorio ocupa 87,7 GB y los caches anaden decenas de GB en disco, lo que condiciona el despliegue.
- Solo se ha verificado en Apple M4 Max con macOS 27.0; el comportamiento en otras plataformas no esta documentado.
- El uso como agente, tool calling y function calling no esta documentado.

## Enlaces

- Repositorio Hugging Face: https://huggingface.co/litert-community/Inkling-2-Mini
- Modelo base: https://huggingface.co/thinkingmachines/Inkling-2-Mini
- LiteRT-LM (repositorio): https://github.com/google-ai-edge/LiteRT-LM
- Comunidad LiteRT en Hugging Face: https://huggingface.co/litert-community
- Imagen de ejemplo usada en la model card: https://huggingface.co/datasets/huggingface/documentation-images/resolve/main/pipeline-cat-chonk.jpeg
