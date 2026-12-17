# AlperKTS/KTS-Bilge-9B-Reasoning-MLX-4bit

## Resumen

KTS-Bilge-9B-Reasoning-MLX-4bit es una cuantizacion en 4 bits para Apple Silicon (formato MLX) del modelo de razonamiento en turco e ingles KTS-Bilge-9B-Reasoning, desarrollado por el usuario independiente AlperKTS sobre el modelo base BILGEM-AI/Bilge-9B-base. El modelo esta disenado para tareas de razonamiento multi-paso, matematicas, codigo y generacion de texto en turco, con soporte tambien para ingles. Se distribuye bajo la licencia comunitaria bilge-community-1.0 y no es una publicacion oficial de TUBITAK ni de TUBITAK BILGEM.

La version MLX-4bit aplica cuantizacion de 4 bits con `group_size=64` y `lm_head` en 8 bits, ocupando aproximadamente 5,3 GB en memoria, lo que permite ejecutar el modelo en equipos Mac con Apple Silicon (serie M) mediante la libreria `mlx-lm`. El modelo base tiene 9B parametros y esta etiquetado como experimental, orientado a inferencia local en escritorio.

Su relevancia radica en ofrecer un modelo de razonamiento en turco de calidad razonable para hardware de consumo Apple, con modos de "thinking" configurables (`reasoning_effort`: high, medium, low, off) y una amplia coleccion de datasets de ajuste en turco (SFT, CoT, DPO, preguntas de examen universitario, TQUAD2, STEM, etc.).

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer basada en Qwen3 (según tags `qwen3`), con modo de razonamiento configurable |
| Parametros totales | 9B (según nombre del modelo; recuento no verificado) |
| Parametros activos | No aplica (no es MoE) |
| Longitud de contexto | No disponible |
| Tipos de cuantizacion | MLX 4-bit (`group_size=64`, `lm_head` en 8-bit); el autor ofrece tambien MLX 8-bit, GGUF, BF16, FP8 y NVFP4 en repositorios separados |
| Idiomas soportados | Turco (tr) e ingles (en) |
| Licencia | bilge-community-1.0 (licencia comunitaria de Bilge; uso comercial sujeto a sus terminos) |
| Formato de pesos | safetensors (formato MLX) |

## Arquitectura y entrenamiento

El modelo sigue una arquitectura transformer basada en Qwen3, segun las etiquetas del repositorio, con un mecanismo de razonamiento configurable mediante `reasoning_effort` (high/medium/low/off) y `enable_thinking`. Esta disenado para alternar entre generacion directa y cadenas de razonamiento internas segun la tarea.

El ajuste se realizo sobre el modelo base BILGEM-AI/Bilge-9B-base, con una coleccion extensa de datasets en turco que incluyen SFT (MarulAI/Marul-SFT-TR, turkish-chat-max-25k, turkish-chat-sft-v3, Turkce-Atlas-Instruct, Turkish-SFT-Dataset-v1.0), cadenas de pensamiento (Turkish-CoT-Instruct-Dataset, ThinkingData-200K-Turkish), preguntas de examen universitario turco, TQUAD2 (comprension lectora), y varios datasets de DPO (LFM3-1.7B-Turkish-DPO-Constraint-Following, distilabel-intel-orca-dpo-pairs-tr, Turkish-STEM-DPO-Dataset, orca_dpo_pairs-tr). No se dispone de informacion sobre el numero exacto de tokens de entrenamiento ni sobre el proceso de RLHF/DPO mas alla de la presencia de datasets DPO.

La cuantizacion MLX 4-bit aplica 4 bits por peso con `group_size=64` y mantiene el `lm_head` en 8 bits para preservar calidad en la proyeccion final, resultando en un peso de aproximadamente 5,3 GB.

## Capacidades

- Generacion de texto conversacional en turco e ingles.
- Razonamiento multi-paso con modos de esfuerzo configurables (`reasoning_effort`: high, medium, low, off) y etiquetas think.
- Resolucion de problemas matematicos y de logica (el autor recomienda el modo `medium` para matematicas y codigo).
- Generacion de codigo y analisis de parrafos.
- Escritura creativa, poesia y textos literarios (modo `low`).
- Traduccion y chat rapido sin razonamiento (modo `off`).
- Comprension lectora en turco (entrenado con TQUAD2).
- Soporte de conversacion multi-turno mediante plantilla de chat.
- No se documenta soporte de tool calling, function calling, vision, audio ni agentes multi-paso.

## Casos de uso

- Asistente conversacional en turco para escritorio: el modelo puede ejecutarse localmente en un Mac con Apple Silicon via `mlx-lm server` y exponer una API compatible con OpenAI, sirviendo como asistente personal en turco sin depender de la nube.
- Resolucion de problemas matematicos y de logica: con `reasoning_effort="medium"` o `"high"`, el modelo aplica cadenas de razonamiento para resolver problemas de aritmetica, algebra y logica, util en herramientas educativas para estudiantes turcos.
- Generacion y revision de codigo: el modelo puede asistir en tareas de programacion en turco e ingles, integrable en editores locales mediante la API de `mlx_lm.server`.
- Redaccion y edicion literaria en turco: con `reasoning_effort="low"`, el modelo produce poesia, parrafos y textos creativos con fluidez, adecuado para escritores y editores que trabajan en turco.
- Traduccion turco-ingles: en modo `off` (sin razonamiento), el modelo ofrece traduccion rapida con baja latencia, util para herramientas de traduccion local.
- Comprension lectora y respuesta a preguntas sobre documentos turcos: entrenado con TQUAD2, puede responder preguntas sobre pasajes en turco, util en sistemas de FAQ o atencion al cliente.
- Prototipado de investigacion en NLP turco: al ser un modelo abierto con licencia comunitaria y versiones en multiples formatos (BF16, GGUF, MLX, FP8, NVFP4), sirve como base para experimentos de ajuste fino o evaluacion en turco.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible.

## Requisitos de hardware

- VRAM/memoria estimada para inferencia: aproximadamente 5,3 GB en la version MLX 4-bit (segun la model card).
- GPU recomendadas: Apple Silicon (serie M1, M2, M3, M4) con al menos 8 GB de memoria unificada; el modelo esta disenado especificamente para MLX.
- Cabe en GPU de consumo Apple: si, en Mac con Apple Silicon de 8 GB o mas (con margen para el sistema, se recomienda 16 GB).
- Para NVIDIA/CPU: el autor ofrece versiones GGUF, FP8 y NVFP4 en repositorios separados, aunque no se detallan requisitos concretos.
- Opciones de despliegue: `mlx-lm` (CLI `mlx_lm.generate`, servidor `mlx_lm.server` con API compatible OpenAI), LM Studio (segun tags), y potencialmente llama.cpp/Ollama via la version GGUF del autor.
- Latencia y throughput: no disponibles.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Idiomas | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| KTS-Bilge-9B-Reasoning-MLX-4bit | 9B | No disponible | tr, en | bilge-community-1.0 | Hugging Face (MLX 4-bit) |
| KTS-Bilge-9B-Reasoning (BF16) | 9B | No disponible | tr, en | bilge-community-1.0 | Hugging Face |
| KTS-Bilge-9B-Reasoning-GGUF | 9B | No disponible | tr, en | bilge-community-1.0 | Hugging Face |
| BILGEM-AI/Bilge-9B-base | 9B | No disponible | tr, en | No disponible | Hugging Face |

No se dispone de datos de rendimiento comparativo entre estas variantes ni frente a otros modelos de la misma categoria en la informacion proporcionada.

## Limitaciones y advertencias

- Modelo etiquetado como experimental por el autor; no se garantiza robustez en produccion.
- No es una publicacion oficial de TUBITAK ni de TUBITAK BILGEM; no cuenta con aprobacion ni certificacion oficial.
- Licencia bilge-community-1.0: el uso comercial esta sujeto a los terminos de dicha licencia, que deben revisarse antes de desplegar en produccion.
- Riesgo de alucinacion inherente a modelos de 9B, especialmente en tareas de razonamiento largo o fuera de dominio.
- Soporte limitado a turco e ingles; no se documentan otros idiomas.
- Longitud de contexto no disponible; no se recomienda asumir ventanas largas sin verificacion.
- La cuantizacion 4-bit puede degradar la precision en tareas matematicas o de codigo complejas frente a las versiones BF16 o 8-bit.
- No se documenta soporte de tool calling, function calling, vision ni audio.
- El recuento de parametros (9B) no esta verificado y procede del nombre del modelo.

## Enlaces

- Hugging Face (MLX 4-bit): https://huggingface.co/AlperKTS/KTS-Bilge-9B-Reasoning-MLX-4bit
- Version BF16: https://huggingface.co/AlperKTS/KTS-Bilge-9B-Reasoning
- Version GGUF: https://huggingface.co/AlperKTS/KTS-Bilge-9B-Reasoning-GGUF
- Version MLX 8-bit: https://huggingface.co/AlperKTS/KTS-Bilge-9B-Reasoning-MLX-8bit
- Version FP8: https://huggingface.co/AlperKTS/KTS-Bilge-9B-Reasoning-FP8
- Version NVFP4: https://huggingface.co/AlperKTS/KTS-Bilge-9B-Reasoning-NVFP4
- Version Sohbet: https://huggingface.co/AlperKTS/KTS-Bilge-9B-Sohbet
- Version Sohbet GGUF: https://huggingface.co/AlperKTS/KTS-Bilge-9B-Sohbet-GGUF
- Modelo base: https://huggingface.co/BILGEM-AI/Bilge-9B-base
- Licencia Bilge: https://bilge.gov.tr/license
