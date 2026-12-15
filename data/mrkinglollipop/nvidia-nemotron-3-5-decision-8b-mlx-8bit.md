# MrKingLollipop/NVIDIA-Nemotron-3.5-Decision-8B-MLX-8bit

## Resumen

NVIDIA-Nemotron-3.5-Decision-8B-MLX-8bit es una cuantizacion en 8 bits para Apple Silicon (formato MLX) del modelo NVIDIA-Nemotron-3.5-Decision-8B-BF16 de NVIDIA. A diferencia de un LLM conversacional, se trata de un modelo bidireccional no generativo (`is_causal: false`) disenado para tareas de decision, clasificacion y enrutado (routing) sobre un estado (`state`) y una o varias preguntas estructuradas con criterios predefinidos.

La cuantizacion la firma el usuario MrKingLollipop, no NVIDIA, y se distribuye junto con un runner propio en Python (`nemotron_decision_mlx.py`) que implementa la atencion bidireccional fiel, el escalado YaRN + Llama-4, la separacion de estado mediante el token especial 101 y la extraccion de la lectura mediante el token especial 100. Es relevante porque permite ejecutar en hardware Apple Silicon un modelo de decision de 8B con una deriva de probabilidad de ~0.0001 frente a BF16, algo que `mlx-lm` estandar no reproduce correctamente al aplicar atencion causal sobre `ministral3`.

El modelo base tiene 8B parametros (el ID indica 8B; el recuento de parametros del repo no esta verificado) y hereda la arquitectura `ministral3` de Mistral AI, con linaje adicional de Nemotron-Labs-Diffusion-8B. El repo ocupa 9.0 GB y los pesos cuantizados 8.4 GB.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer bidireccional (`is_causal: false`), familia `ministral3`, con escalado YaRN + Llama-4 |
| Parametros totales | 8B (segun nombre del modelo; recuento no verificado en el repo) |
| Parametros activos | no disponible (no es MoE) |
| Longitud de contexto | no disponible |
| Tipos de cuantizacion | 8-bit MLX (`group_size=64`, 8.500 bits/weight); existe variante 4-bit MLX |
| Idiomas soportados | ingles, multilingue |
| Licencia | OpenMDW License Agreement 1.1 |
| Formato de pesos | safetensors (MLX), con `custom_code` |

## Arquitectura y entrenamiento

El modelo es un transformer bidireccional (`is_causal: false`) derivado de `ministral3` y del linaje Nemotron-Labs-Diffusion-8B y Ministral-3-8B-Instruct-2512-BF16. No es un modelo generativo: no produce texto libre, sino lecturas (readouts) sobre un estado y preguntas estructuradas. La arquitectura usa tokens especiales dedicados (`mask_token_id: 100` para la lectura de decision y `state_end_token_id: 101` para la separacion de estado), asi como escalado de atencion YaRN combinado con el esquema de Llama-4.

La cuantizacion se ha realizado con `mlx_lm.convert` (`q_bits=8`, `q_group_size=64`) directamente desde el checkpoint BF16 de NVIDIA, preservando `is_causal: false`, los tokens especiales, `decision.json`, `decision_template.jinja` y los ficheros de cumplimiento upstream (`LICENSE`, `NOTICE`, `bias.md`, `explainability.md`, `privacy.md`, `safety.md`). No se dispone de informacion sobre el dataset de entrenamiento, numero de tokens, composicion ni uso de RLHF/DPO en la informacion proporcionada.

## Capacidades

- Clasificacion y decision estructurada sobre un estado y multiples preguntas con criterios predefinidos (tipos `noul`, `choice`, etc.).
- Enrutado (routing) y seleccion entre opciones discretas.
- Salida estructurada con probabilidades por criterio.
- Tres modos de atencion: `state_sees_own_question` (maxima precision, una pasada por pregunta), `state_sees_no_questions` (modo throughput, estado codificado una vez) y `state_sees_all_questions` (pasada empaquetada unica con preguntas aisladas entre si).
- Soporte multilingue segun la model card (ingles y multilingue).
- No es un modelo conversacional: no genera texto libre ni mantiene dialogos multi-turno.
- No se documenta tool calling, function calling, agentes ni modo thinking en la informacion disponible.

## Casos de uso

- Revision de codigo automatizada: el ejemplo de la model card evalua un diff (`state`) con preguntas como `has_bug` (booleano) y `severity` (eleccion entre `none`, `low`, `medium`, `critical`), devolviendo probabilidades por criterio. Es adecuado porque el modelo esta disenado para leer un estado y emitir decisiones estructuradas, no texto libre.
- Enrutado de peticiones en pipelines de inferencia: dado un estado (prompt, contexto, metadatos), decidir entre rutas o modelos candidatos mediante preguntas de tipo `choice`. El modo `state_sees_no_questions` permite evaluar varias preguntas sobre el mismo estado en una sola pasada, reduciendo latencia.
- Clasificacion de tickets o incidencias: evaluar un texto de estado con preguntas booleanas y de severidad para asignar categoria y prioridad, con umbrales calibrados sobre las probabilidades de salida.
- Moderacion y filtrado de contenido: usar preguntas booleanas con criterios explicitos para marcar contenido como apto o no apto, aprovechando la salida probabilistica para fijar umbrales de confianza.
- Verificacion de cumplimiento o politicas: comprobar si un estado (por ejemplo, una configuracion o un texto contractual) cumple criterios definidos en el campo `criteria` de cada pregunta.
- Evaluacion de calidad en pipelines de datos: puntuar muestras con preguntas de tipo `choice` (por ejemplo, calidad `low`/`medium`/`high`) para filtrar o priorizar datasets antes del entrenamiento.
- Despliegue local en Apple Silicon: ejecucion en un Mac con chip M-series usando el runner incluido, sin GPU NVIDIA, gracias a la cuantizacion MLX de 8.4 GB y al soporte de atencion bidireccional fiel.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible. La model card incluye mediciones de verificacion en Apple M5 Max:

| Metrica | Valor |
|---|---|
| Paridad numerica RoPE | `< 5e-6` max abs diff vs `mx.fast.rope` |
| Latencia sanity (2 preguntas, 336-465 tokens) | `~114-116 ms` en modo throughput empaquetado; `~230-333 ms` en modo precision |
| Deriva de probabilidad vs BF16 | `~0.0001` (0.9974 vs 0.9975 BF16 en la comprobacion de sanity) |

## Requisitos de hardware

- VRAM/espacio de pesos: 8.4 GB para la cuantizacion 8-bit (`g64`); 4.5 GB para la variante 4-bit MLX.
- Hardware objetivo: Apple Silicon (MLX). La model card reporta mediciones en Apple M5 Max.
- No se documenta soporte para GPU NVIDIA (A100, H100, RTX 4090) en esta cuantizacion; el checkpoint BF16 upstream seria la via para ese hardware.
- Opciones de despliegue: runner propio `nemotron_decision_mlx.py` incluido en el repo. `mlx-lm` estandar no es valido para este checkpoint porque aplica atencion causal sobre `ministral3` y produce logits incorrectos.
- Latencia estimada: `~114-116 ms` (modo throughput, 2 preguntas, 336-465 tokens) y `~230-333 ms` (modo precision) en Apple M5 Max.
- Throughput estimado: no disponible.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Tipo | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| NVIDIA-Nemotron-3.5-Decision-8B-MLX-8bit | 8B (no verificado) | no disponible | Decision bidireccional, cuantizado 8-bit MLX | OpenMDW 1.1 | Hugging Face (este repo) |
| NVIDIA-Nemotron-3.5-Decision-8B-BF16 | 8B | no disponible | Decision bidireccional, BF16 | OpenMDW 1.1 | Hugging Face (upstream NVIDIA) |
| NVIDIA-Nemotron-3.5-Decision-8B-MLX-4bit | 8B | no disponible | Decision bidireccional, cuantizado 4-bit MLX | OpenMDW 1.1 | Hugging Face (mismo autor) |
| Ministral-3-8B-Instruct-2512-BF16 | 8B | no disponible | LLM generativo causal | no disponible | Hugging Face (Mistral AI) |

La comparativa con modelos de decision de otros fabricantes no esta disponible en la informacion proporcionada. La diferencia clave frente a Ministral-3-8B-Instruct es que Nemotron Decision es bidireccional y no generativo, mientras que Ministral-3 es un LLM conversacional causal.

## Limitaciones y advertencias

- El modelo no es un LLM conversacional: no genera texto libre ni mantiene dialogos; usarlo como chat produce resultados incorrectos.
- `mlx-lm` estandar no ejecuta correctamente este checkpoint (aplica atencion causal sobre `ministral3`); es obligatorio usar el runner incluido `nemotron_decision_mlx.py`.
- La cuantizacion es una derivacion de terceros (MrKingLollipop), no oficial de NVIDIA; la deriva frente a BF16 es ~0.0001 en la comprobacion de sanity, pero no se documenta una evaluacion exhaustiva.
- No se dispone de informacion sobre sesgos, riesgo de alucinacion, limites de contexto ni evaluaciones de seguridad mas alla de los ficheros de cumplimiento upstream (`bias.md`, `safety.md`, `explainability.md`, `privacy.md`).
- La licencia OpenMDW 1.1 impone condiciones de uso; deben revisarse `LICENSE` y `NOTICE` antes de uso comercial.
- El recuento de parametros no esta verificado en el repo; el tamano de 8B proviene del nombre del modelo.
- La longitud de contexto no esta documentada en la informacion disponible.
- El repo tiene 0 descargas y 0 likes en el momento de la consulta; no hay evidencia de uso en produccion por terceros.

## Enlaces

- Repositorio Hugging Face: https://huggingface.co/MrKingLollipop/NVIDIA-Nemotron-3.5-Decision-8B-MLX-8bit
- Modelo base BF16: https://huggingface.co/nvidia/NVIDIA-Nemotron-3.5-Decision-8B-BF16
- Variante 4-bit MLX: https://huggingface.co/MrKingLollipop/NVIDIA-Nemotron-3.5-Decision-8B-MLX-4bit
- Linaje Nemotron-Labs-Diffusion-8B: https://huggingface.co/nvidia/Nemotron-Labs-Diffusion-8B
- Linaje Ministral-3-8B-Instruct-2512-BF16: https://huggingface.co/mistralai/Ministral-3-8B-Instruct-2512-BF16
- Licencia OpenMDW 1.1: https://openmdw.ai/license/1-1/
