# litert-community/FastContext-1.0-4B-SFT

## Resumen

FastContext-1.0-4B-SFT es un sub-agente ligero de exploración de repositorios diseñado para integrarse en agentes de programación. Desarrollado originalmente por Microsoft sobre el backbone Qwen3-4B-Instruct (`Qwen3ForCausalLM`), se especializa en el descubrimiento de archivos y la recopilación de evidencia mediante llamadas a herramientas en paralelo (READ, GLOB, GREP). Esta ficha corresponde a la conversión comunitaria de `litert-community` al formato LiteRT-LM (`.litertlm`) para inferencia on-device con el runtime LiteRT-LM de Google, con cuantización int4 por bloques.

La relevancia actual del modelo radica en su orientación a entornos edge: con un backbone de 4B parámetros y un archivo de pesos de aproximadamente 2,5 GiB, es capaz de ejecutarse en un smartphone (Galaxy S26, Pixel 11 Pro) o en una Raspberry Pi 5, además de en un Mac con chip M4 Max. Esto lo convierte en una pieza útil para agentes de código que necesitan explorar repositorios localmente sin depender de la nube.

Conviene señalar que el modelo original de Microsoft ya no está disponible en Hugging Face y el paper asociado fue retirado de arXiv (arXiv:2606.14066v4), por lo que esta conversión es, en la práctica, una de las pocas formas de acceder a los pesos publicados bajo licencia MIT.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer decoder-only (`Qwen3ForCausalLM`) |
| Parametros totales | 4B (backbone Qwen3-4B-Instruct) |
| Parametros activos | no disponible (no es MoE) |
| Longitud de contexto | no disponible en la informacion proporcionada; se advierte de posibles fallos en GPU con prompts superiores a ~2.048 tokens |
| Tipos de cuantizacion | int4 por bloques (blockwise int4); variantes `model.litertlm` y `model_block128.litertlm` |
| Idiomas soportados | no disponible |
| Licencia | MIT |
| Formato de pesos | `.litertlm` (LiteRT-LM); tamano del repo 15,4 GB; archivo principal ~2,5 GiB |
| Libreria | litert-lm |
| Modelo base | microsoft/FastContext-1.0-4B-SFT (no disponible actualmente en el Hub) |

## Arquitectura y entrenamiento

El modelo emplea una arquitectura transformer decoder-only estándar, concretamente el backbone `Qwen3ForCausalLM` de Qwen3-4B-Instruct, lo que permite reutilizar directamente el conversor y el runtime de Qwen3 en LiteRT-LM. La especialización como sub-agente de exploración de repositorios se obtuvo mediante fine-tuning supervisado (SFT), según indica el sufijo del nombre. No se dispone de información sobre el número de tokens de entrenamiento, la composición del dataset ni si se aplicaron técnicas de RLHF o DPO.

La innovación técnica destacable no está en la arquitectura del modelo en sí, sino en su empaquetado y despliegue: la conversión a LiteRT-LM con cuantización int4 por bloques y la reescritura del grafo de prefill/decode para GPU (realizada el 2026-11-16 sin modificar los pesos). Según las mediciones del autor de la conversión, esta reescritura mejora la velocidad de decodificación entre 1,45 y 1,54 veces y la de prefill entre 1,19 y 1,47 veces en un Galaxy S26 respecto a los archivos anteriores. El modelo está diseñado para emitir llamadas a herramientas READ, GLOB y GREP en paralelo, lo que constituye su mecanismo principal de recopilación de evidencia.

## Capacidades

- Generación de texto orientada a tareas de exploración de repositorios y descubrimiento de archivos.
- Soporte de tool calling / function calling, con herramientas específicas READ, GLOB y GREP.
- Ejecución de llamadas a herramientas en paralelo para acelerar la recopilación de evidencia.
- Comportamiento como sub-agente dentro de agentes de programación de mayor tamaño.
- Razonamiento multi-paso limitado al ámbito de exploración de código.
- Capacidades multilingües: no disponibles en la información proporcionada.
- Capacidades de visión, audio o modo de razonamiento extendido: no disponibles.

## Casos de uso

- Exploración de repositorios en local: el modelo puede recibir una consulta sobre un proyecto y devolver la lista de archivos relevantes (por ejemplo, `main.py`, `pyproject.toml`, `setup.py`) mediante llamadas GLOB y GREP, sin enviar código a la nube.
- Agente de código en smartphone: integrado en una app Android con LiteRT-LM 0.19.0 o superior, puede actuar como sub-agente de descubrimiento mientras el agente principal reside en el dispositivo o en un servidor.
- Asistente de navegación de código en Raspberry Pi 5: con 1,4–1,5 tok/s de decodificación, es viable para consultas puntuales de descubrimiento de archivos en entornos de desarrollo embebido o CI local.
- Pipelines de CI/CD con exploración automática: el modelo puede identificar qué archivos leer antes de ejecutar análisis estáticos o tests, reduciendo el contexto que se pasa a modelos mayores.
- Indexación y catalogación de proyectos: uso de GLOB y GREP en paralelo para construir un mapa de ficheros y símbolos de un repositorio antes de alimentar a un agente principal.
- Demostración web con WebGPU: la rama `web` del repositorio permite cargar `model.litertlm` (2,66 GB) en el navegador mediante la demo de chat de LiteRT-LM, útil para prototipos y pruebas sin instalación.
- Evaluación de agentes en entornos con recursos limitados: sirve como banco de pruebas para estudiar el comportamiento de sub-agentes de exploración en hardware edge.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la información disponible (MMLU, HumanEval, GSM8K u otros). Sí se han publicado mediciones de rendimiento en dispositivo:

| Dispositivo | Runtime | Decode | Prefill | TTFT |
|---|---|---|---|---|
| Galaxy S26 (GPU) | LiteRT-LM 0.16.0 | 7,5 tok/s | 86 tok/s | 2,47 s |
| Galaxy S26 (GPU, archivos 2026-11-16) | LiteRT-LM 0.19.0 | 18,4 tok/s (`model.litertlm`) / 20,4 tok/s (`model_block128.litertlm`) | 168 tok/s / 170 tok/s | no disponible |
| Galaxy S26 (CPU) | LiteRT-LM 0.16.0 | 7,1 tok/s | 37 tok/s | 5,61 s |
| Raspberry Pi 5 (CPU, 4 hilos) | LiteRT-LM 0.16.1 | 1,4–1,5 tok/s | 10 tok/s | 26,04–28,46 s |
| Mac Studio M4 Max (GPU) | LiteRT-LM 0.14.0 | 74,5 tok/s | 964 tok/s | 279 ms |

En Pixel 11 Pro, los archivos del 2026-11-16 decodificaron entre 1,31 y 1,53 veces más rápido y prefillaron entre 1,18 y 1,29 veces más rápido que los archivos anteriores.

## Requisitos de hardware

- VRAM/RAM estimada: el archivo `model.litertlm` ocupa aproximadamente 2,5 GiB (2,66 GB en la rama `web`); el consumo de memoria GPU en Galaxy S26 fue de 5,21 GB (`model.litertlm`) y 4,83 GB (`model_block128.litertlm`) según el contador `kgsl_page_alloc`.
- GPU recomendadas: Mac Studio M4 Max (74,5 tok/s de decode), Galaxy S26 GPU (18,4–20,4 tok/s), Pixel 11 Pro GPU. No se han publicado mediciones en A100, H100 ni RTX 4090.
- Compatibilidad con GPU de consumo: sí, cabe en un smartphone de gama alta y en un Mac con chip M4 Max. No hay datos para GPUs de escritorio NVIDIA.
- Opciones de despliegue: LiteRT-LM (CLI `litert-lm run`), demo web con WebGPU, y ejecución en Android (requiere LiteRT-LM 0.19.0 o superior para la ruta GPU). No se mencionan vLLM, llama.cpp, Ollama ni TGI.
- Latencia y throughput: TTFT de 279 ms en Mac Studio M4 Max, 2,47 s en Galaxy S26 GPU y 26–28 s en Raspberry Pi 5. El modelo requiere LiteRT-LM 0.19.0 o superior para los archivos publicados el 2026-11-16.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Rendimiento | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| FastContext-1.0-4B-SFT (LiteRT-LM) | 4B | no disponible | 18,4–20,4 tok/s decode en Galaxy S26 GPU | MIT | Disponible en litert-community |
| Qwen3-4B-Instruct | 4B | no disponible | no disponible | no disponible | Disponible en el Hub |
| microsoft/FastContext-1.0-4B-SFT (original) | 4B | no disponible | no disponible | MIT | No disponible (retirado del Hub) |
| microsoft/FastContext-1.0-4B-RL | 4B | no disponible | no disponible | no disponible | No disponible (retirado del Hub) |

La comparativa con Qwen3-4B-Instruct es la más directa, ya que FastContext comparte backbone con él; sin embargo, no se dispone de datos de benchmarks que permitan comparar su rendimiento en tareas de exploración de repositorios frente al modelo base.

## Limitaciones y advertencias

- Sesgos conocidos: no disponibles en la información proporcionada.
- Riesgo de alucinación: no cuantificado; al ser un sub-agente de exploración, puede devolver rutas o archivos inexistentes si el prompt no está bien acotado.
- Limitación de contexto en GPU: con los archivos `model.litertlm` y `model_block128.litertlm` y la configuración por defecto en GPU, pueden producirse errores silenciosos de copia de números largos o bucles de repetición cuando el prompt supera aproximadamente 2.048 tokens (incluyendo el texto de sistema y turnos previos). Se recomienda usar CPU para prompts largos.
- Restricciones de licencia: MIT, permite uso comercial con atribución.
- Caveats de producción: los archivos publicados el 2026-11-16 no se han probado en iPhone (los anteriores sí). El CLI de litert-lm (0.14.0 a 0.19.2) reutiliza un `model.litertlm` descargado previamente sin verificar su integridad, por lo que es necesario borrar el archivo si se sospecha que está obsoleto o incompleto.
- El modelo original de Microsoft y el paper asociado ya no están disponibles; los enlaces a la fuente en la model card no resuelven.
- Los archivos solo se han probado con LiteRT-LM 0.19.0 en móviles y Mac, y 0.19.1–0.19.2 en Mac; no se han probado con runtimes anteriores.

## Enlaces

- Repositorio Hugging Face: https://huggingface.co/litert-community/FastContext-1.0-4B-SFT
- Demo web LiteRT-LM: https://google-ai-edge.github.io/LiteRT-LM/web_demos/chat/index.html?model=litert-community/FastContext-1.0-4B-SFT
- Runtime LiteRT-LM: https://github.com/google-ai-edge/litert-lm
- Registro de mediciones edge-compat (block128): https://github.com/john-rocky/edge-compat/blob/main/cards/fastcontext-1.0-4b-sft-model-block128/CARD.md
- Registro de mediciones edge-compat (4b): https://github.com/john-rocky/edge-compat/blob/main/cards/fastcontext-4b/CARD.md
- Paper (retirado): arXiv:2606.14066v4
- Modelo base original (no disponible): https://huggingface.co/microsoft/FastContext-1.0-4B-SFT
