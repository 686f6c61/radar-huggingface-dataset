# Argo-RUA/OnePass-RUA-4B-Preview

## Resumen

OnePass-RUA-4B-Preview es un modelo de politica para brazos roboticos (vision-language-action) desarrollado por Argo-RUA, construido sobre el backbone Qwen3.5-4B con un cabezal de accion adicional de 5,2 millones de parametros. Recibe una instruccion en texto (en la demo, transcrita desde voz con Whisper) y dos vistas de camara (vista del agente y vista de muneca), y produce directamente hasta 4 acciones discretas mas un puntero de pixel, sin generar ningun token de texto.

Su innovacion principal es el mecanismo "one-pass": en lugar de escribir la accion como JSON o texto, ejecuta un unico prefill sobre la instruccion y las dos imagenes, omite la capa de salida del LLM y lee las acciones desde los estados ocultos con un cabezal pequeno. Esto reduce la latencia a 75,5 ms por decision en una NVIDIA H20, frente a 609 ms de un baseline fine-tuneado que escribe JSON o 1,12 s de un agente zero-shot. El modelo esta orientado a manipulacion robotica en el entorno de simulacion LIBERO-Goal y se publica como preview bajo licencia Apache-2.0.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Qwen3.5-4B (LoRA fusionado) + cabezal de accion de 5,2 M de parametros (mini-head causal + puntero de mapa de calor 2D) |
| Parametros totales | 4.539.265.536 |
| Parametros activos | no disponible |
| Longitud de contexto | no disponible |
| Tipos de cuantizacion | no disponible (pesos publicados en bf16) |
| Idiomas soportados | zh (chino); el resto no disponible |
| Licencia | Apache-2.0 |
| Formato de pesos | safetensors (backbone) + `onepass_heads.pt` (cabezal de accion) |

## Arquitectura y entrenamiento

El modelo parte de Qwen3.5-4B como backbone transformer, con el adaptador LoRA ya fusionado en los pesos en bf16. Sobre ese backbone se anade un cabezal de accion de 5,2 millones de parametros compuesto por un mini-head causal y un puntero de mapa de calor 2D. La inferencia no utiliza la capa de salida del LLM: tras un unico prefill sobre la instruccion de texto y las dos imagenes de camara, el cabezal lee directamente de los estados ocultos un bloque de hasta 4 acciones (mover a un pixel, pinza, levantar, empujar, rotar, terminar) y un puntero de pixel.

Las entradas incluyen la instruccion en texto, las imagenes RGB de vista del agente y vista de muneca, y los ultimos 3 pasos de la trayectoria. No se dispone de informacion sobre el numero de tokens de entrenamiento, la composicion del dataset ni si se emplearon tecnicas de RLHF o DPO. El entorno de entrenamiento y evaluacion es la escena de sobremesa LIBERO-Goal en simulacion.

## Capacidades

- Control de brazo robotico mediante instrucciones en lenguaje natural, con salida directa de acciones sin generacion de texto.
- Decision en un solo pase (one-pass): hasta 4 acciones y un puntero de pixel por inferencia, con 0 tokens decodificados.
- Procesamiento multimodal de vision: dos vistas de camara simultaneas (vista del agente y vista de muneca).
- Entrada de voz en la demo mediante transcripcion previa con Whisper-small (no incluido en el modelo).
- Acciones soportadas: mover a un pixel, accionar la pinza, levantar, empujar, rotar y finalizar.
- Soporte de tool calling / function calling: no disponible.
- Soporte de agentes y razonamiento multi-paso: no disponible como tal; el modelo opera como politica de un solo paso.
- Capacidades multilingues: solo chino (zh) declarado en la model card.

## Casos de uso

- Manipulacion de objetos en simulacion LIBERO-Goal: el modelo se usa como politica de control en tareas de sobremesa, recibiendo la instruccion y las dos vistas de camara y devolviendo la siguiente accion en 75,5 ms, lo que permite bucles de control en tiempo real.
- Investigacion en vision-language-action (VLA): sirve como referencia para estudiar politicas que evitan la decodificacion de texto, comparando su latencia (75,5 ms) frente a baselines que generan JSON (~609 ms) o agentes zero-shot (~1,12 s).
- Demostracion interactiva por voz: la demo web transcribe la orden con Whisper-small y ejecuta la politica en el simulador, util para prototipos de interfaz hablada con robots.
- Evaluacion de cabezales de accion ligeros: el cabezal de 5,2 M de parametros sobre un backbone de 4B permite experimentar con lectura directa de estados ocultos sin reentrenar el LLM completo.
- Generacion de datos sinteticos de trayectorias: ejecutando la politica en el simulador se pueden recoger pares instruccion-imagen-accion para entrenar o validar otros modelos.
- Benchmarking de latencia en hardware de datacenter: con 75,5 ms por decision en una H20 y unos 10 GB de VRAM libres necesarios, es adecuado para medir throughput de politicas roboticas en GPUs de servidor.

## Benchmarks y rendimiento

La model card no publica resultados de benchmarks estandar (MMLU, HumanEval, GSM8K, etc.). Los unicos datos de rendimiento disponibles son de latencia comparada en una NVIDIA H20 con batch 1 y transformers en modo eager:

| Uso de Qwen3.5-4B | Salida | Latencia |
|---|---|---|
| OnePass-RUA (este modelo) | <= 4 acciones, 0 tokens | 75,5 ms |
| Fine-tuned, escribe la accion como JSON (vLLM) | ~133 tokens | 609 ms |
| Agente zero-shot sin ajuste, thinking off (vLLM) | ~268 tokens | 1,12 s |

No se han publicado resultados de benchmarks de tarea (tasa de exito en LIBERO-Goal) en la informacion disponible.

## Requisitos de hardware

- VRAM estimada para inferencia: aproximadamente 10 GB libres en GPU, segun la model card (pesos en bf16, repo de 9,1 GB).
- GPU recomendadas: NVIDIA H20 (usada para medir la latencia de 75,5 ms); no se especifican otras.
- Cabe en GPU de consumo: no disponible; con ~10 GB de VRAM libre podria caber en GPUs de 12 GB o superiores, pero no esta confirmado en la informacion proporcionada.
- Opciones de despliegue: transformers >= 5.12 (probado con 5.12.1), Python 3.11/3.12; el repositorio GitHub incluye scripts de inferencia (`scripts/infer_once.py`) y un servidor de demo web (`onepass_demo.server`). No se mencionan vLLM, llama.cpp, Ollama ni TGI para este modelo.
- Latencia y throughput: 75,5 ms por decision con batch 1 en H20 en modo eager; no se proporciona throughput agregado.

## Comparativa con modelos similares

No se dispone de informacion sobre modelos comparables de la misma categoria (politicas VLA sobre LLM) en la informacion proporcionada. La unica comparacion disponible es interna, frente a otros usos del mismo backbone Qwen3.5-4B:

| Variante | Salida | Latencia |
|---|---|---|
| OnePass-RUA-4B-Preview | <= 4 acciones, 0 tokens | 75,5 ms |
| Qwen3.5-4B fine-tuneado con salida JSON (vLLM) | ~133 tokens | 609 ms |
| Qwen3.5-4B zero-shot como agente (vLLM) | ~268 tokens | 1,12 s |

## Limitaciones y advertencias

- Version preview: entrenada y probada unicamente en la escena de sobremesa LIBERO-Goal en simulacion.
- No evaluada a gran escala y no probada en un robot real.
- No se dispone de informacion sobre sesgos conocidos.
- Riesgo de alucinacion: no evaluado; al no generar texto, el riesgo se traslada a acciones incorrectas sobre el robot.
- Limitacion de idioma: solo chino (zh) declarado; el comportamiento en castellano u otros idiomas no esta documentado.
- Restricciones de licencia: Apache-2.0, compatible con uso comercial, siguiendo la licencia del modelo base Qwen3.5-4B (incluida en el repositorio).
- El modelo depende de un cabezal de accion externo (`onepass_heads.pt`) cargado con `torch.load(..., weights_only=True)`; no es un modelo de texto autonomo.
- Whisper-small no esta incluido en el repositorio y se descarga por separado desde openai/whisper-small.

## Enlaces

- Hugging Face: https://huggingface.co/Argo-RUA/OnePass-RUA-4B-Preview
- Pagina del proyecto: https://argo-rua.github.io/RUA-JEV/
- Repositorio GitHub: https://github.com/Argo-RUA/RUA-JEV
- Licencia: https://github.com/Argo-RUA/RUA-JEV/blob/main/LICENSE
- Modelo base: https://huggingface.co/Qwen/Qwen3.5-4B
- Whisper-small: https://huggingface.co/openai/whisper-small
