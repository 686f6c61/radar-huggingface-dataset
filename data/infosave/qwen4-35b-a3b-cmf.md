# infosave/Qwen4-35B-A3B-cmf

## Resumen

Qwen4-35B-A3B-cmf es la version cuantizada en formato CMF del modelo Qwen4-35B-A3B de Qwen, un transformer de mezcla de expertos (MoE) con 35.000 millones de parametros totales y unos 3.000 millones activos por token. La ficha la publica el usuario infosave y esta pensada para ejecutarse con `cortiq`, un motor de inferencia escrito en Rust sin dependencias de Python ni de frameworks de machine learning.

El repositorio contiene el modelo de texto dividido en tres ficheros CMF independientes, cada uno acompanado de un pequeno fichero `.mtp.cmf` con la cabeza de borrador para prediccion multi-token. Ademas del MoE, el modelo incorpora una tabla de embeddings de n-gramas de 20.500 millones de parametros y una cabeza de borrador que acelera la decodificacion voraz.

Su relevancia radica en que permite ejecutar un modelo MoE de 35B en hardware muy variado: desde una NVIDIA L4 de 24 GB hasta un MacBook Air M4, un iPhone 16 o un Snapdragon 778G con 8 GB de RAM, con velocidades medidas y niveles de cuantizacion calibrados (q2tp, q4tp, q8_2f).

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer MoE (arquitectura Qwen4) con tabla de embeddings de n-gramas y cabeza de borrador MTP |
| Parametros totales | 35B (mas 20,5B de la tabla de embeddings de n-gramas) |
| Parametros activos | ~3B por token |
| Longitud de contexto | no disponible (se han medido prompts de hasta 16.700 tokens) |
| Tipos de cuantizacion | q2tp, q4tp, q8_2f |
| Idiomas soportados | en, ru, zh |
| Licencia | apache-2.0 |
| Formato de pesos | CMF (formato propio de cortiq), con ficheros `.mtp.cmf` para la cabeza de borrador |

## Arquitectura y entrenamiento

El modelo base es Qwen4-35B-A3B, un MoE sobre la arquitectura Qwen4 con 35B de parametros totales y aproximadamente 3B activos por token. Junto al MoE incluye una tabla de embeddings de n-gramas de 20,5B de parametros y una cabeza de borrador para prediccion multi-token (MTP). Esta ficha no documenta el proceso de entrenamiento del modelo base: no se indican numero de tokens, composicion del dataset ni si hubo RLHF o DPO.

La innovacion principal de esta publicacion es el formato CMF y el motor `cortiq`: tres ficheros independientes para el modelo de texto, cada uno con su `.mtp.cmf` al lado. La cabeza de borrador propone tres tokens por paso en decodificacion voraz; sin el fichero, el modelo funciona sin ella. El motor soporta CUDA, Vulkan, DX12 y Metal, y expone una API HTTP compatible con OpenAI.

## Capacidades

- Generacion de texto, razonamiento y codigo en ingles, ruso y chino.
- Modos de razonamiento configurables mediante la plantilla de chat de Qwen4: cuatro niveles (`xhigh`, `high` por defecto, `low` y `off`), seleccionables con `--no-think` o `--reasoning-effort LEVEL`.
- Tool calling / function calling a traves del parametro `tools` en `/v1/chat/completions`.
- Soporte de agentes con la API Responses (`/v1/responses`), incluyendo funciones, streaming, `previous_response_id` y `conversation`.
- Decodificacion especulativa mediante la cabeza MTP (tres tokens por paso en modo voraz) y mediante el drafter DFlash 2.
- Procesamiento de imagenes en las versiones recientes de cortiq (0.9.48 o superior).
- Streaming de respuestas y decodificacion voraz o con temperatura.

## Casos de uso

- Asistente de programacion local: el modelo genera funciones y explica codigo con prompts de contexto largo (se han medido prompts de 5.288 y 16.700 tokens), y puede ejecutarse en una L4 de 24 GB con q2tp a 80-119 tok/s.
- Servidor de chat compatible con OpenAI: `cortiq serve` expone `/v1/chat/completions`, `/v1/completions` y `/v1/responses`, de modo que cualquier cliente OpenAI apunta a `http://127.0.0.1:8080/v1` sin cambios de codigo.
- Agentes multi-paso: la API Responses con `previous_response_id` y `conversation` permite mantener estado entre turnos y encadenar llamadas a funciones.
- Inferencia en portatiles sin GPU dedicada: en un MacBook Air M4 de 24 GB, q2tp corre sobre Metal (wgpu) a 8-10 tok/s, suficiente para asistentes de escritura o resumen.
- Despliegue en smartphones: q2tp (26 GB) responde a 2,9 tok/s en un iPhone 16 y a 2 tok/s en un Snapdragon 778G con 8 GB de RAM, util para asistentes offline.
- Razonamiento con control de coste: los cuatro niveles de esfuerzo permiten usar `off` para respuestas directas y `high` o `xhigh` para tareas que requieren cadena de razonamiento.
- Procesamiento por lotes con contexto muy largo en servidor: con DFlash 2 en una RTX PRO 6000 Blackwell, el modelo lee un prompt de 16.700 tokens a 17.100 tok/s.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks academicos (MMLU, HumanEval, GSM8K, etc.) en la informacion disponible. La model card si incluye mediciones de velocidad y precision de cuantizacion:

| Escenario | Cuantizacion | Rendimiento medido |
|---|---|---|
| CUDA, NVIDIA L4 (24 GB) | q2tp | 80-119 tok/s; prompt de 5.288 tokens en 2,6 s; 15,6 GB de VRAM |
| CUDA, NVIDIA L4 (24 GB) | q4tp | 80-112 tok/s |
| CUDA, RTX PRO 6000 Blackwell (96 GB) | q4tp | 285-717 tok/s con DFlash 2; 301-458 tok/s con cabeza MTP; prompt de 16.700 tokens a 17.100 tok/s |
| Vulkan, NVIDIA L4 | q2tp | 61-84 tok/s; prompt de 5.288 tokens en 7,5 s |
| CUDA, tarjeta de 12 GB | q2tp | 84-104 tok/s (expertos no residentes en memoria del sistema) |
| CUDA, tarjeta de 8 GB | q2tp | 54-73 tok/s |
| CUDA, tarjeta de 6 GB | q2tp | 30-34 tok/s |
| Vulkan, 12 GB / 8 GB | q2tp | 45-49 tok/s / 23-27 tok/s |
| CUDA, 4x Tesla V100 32 GB | q8_2f | 141-176 tok/s con cabeza MTP; hasta 270 tok/s con DFlash 2; prompt de 16K a 5.700-5.800 tok/s |
| MacBook Air M4 (24 GB, Metal) | q2tp | 8-10 tok/s |
| iPhone 16 | q2tp | 2,9 tok/s |
| Snapdragon 778G (8 GB RAM) | q2tp | 2 tok/s |

Precision frente a un forward en PyTorch f32 sobre los pesos bf16 originales (KL medio, identico en CUDA, Vulkan y Metal): 0,04-0,06 para q8_2f, 0,09-0,13 para q4tp y 0,43-0,74 para q2tp.

## Requisitos de hardware

- VRAM estimada: q2tp ocupa 15,6 GB en una L4 de 24 GB; el fichero q2tp completo pesa 26 GB. Con q8_2f se usan 4x Tesla V100 de 32 GB.
- GPU recomendadas: NVIDIA L4 (24 GB), RTX PRO 6000 Blackwell (96 GB), Tesla V100 32 GB (Volta). Tambien funciona en tarjetas consumer de 12, 8 y 6 GB con q2tp, dejando los expertos que no caben en memoria del sistema.
- Cabe en GPU consumer: si, con q2tp en tarjetas de 6-12 GB (30-104 tok/s segun VRAM) y en MacBook Air M4 (8-10 tok/s).
- Opciones de despliegue: `cortiq run` y `cortiq serve` (API compatible con OpenAI con dashboard web); backends CUDA, Vulkan, DX12 y Metal. No se mencionan vLLM, llama.cpp, Ollama ni TGI.
- Latencia y throughput: ver la tabla de benchmarks; requiere cortiq 0.9.29 o superior, y 0.9.48 o superior para las velocidades en RTX PRO 6000, Tesla V100 y soporte de imagenes.
- Moviles: q2tp (26 GB) en iPhone 16 y Snapdragon 778G con 8 GB de RAM.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Rendimiento medido | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| Qwen4-35B-A3B-cmf (q2tp/q4tp) | 35B totales, ~3B activos | no disponible | L4 q2tp: 80-119 tok/s; 15,6 GB | apache-2.0 | Hugging Face (formato CMF) |
| Qwen3.6-35B-A3B (q4tp, medido en la misma L4) | no disponible | no disponible | 72-88 tok/s; prompt de 5.288 tokens en 3,7 s; 19,0 GB | no disponible | no disponible |
| Qwen4-35B-A3B (original bf16) | 35B totales, ~3B activos | no disponible | no disponible (referencia de precision f32) | apache-2.0 | Hugging Face |

El unico comparable con datos de rendimiento en la informacion disponible es Qwen3.6-35B-A3B ejecutado con cortiq en la misma L4: Qwen4-35B-A3B con q4tp decodifica mas rapido (80-112 frente a 72-88 tok/s), lee el mismo prompt en menos tiempo (2,6 s frente a 3,7 s) y ocupa menos VRAM (15,6 GB con q2tp frente a 19,0 GB).

## Limitaciones y advertencias

- La cuantizacion q2tp introduce una degradacion notable de precision: KL medio de 0,43-0,74 frente a 0,04-0,06 de q8_2f. Para tareas sensibles a la exactitud conviene q4tp o q8_2f.
- El modelo solo declara soporte para ingles, ruso y chino; el rendimiento en castellano no esta documentado.
- No se han publicado benchmarks academicos, por lo que no hay evidencia publicada de calidad en razonamiento, codigo o matematicas.
- La licencia apache-2.0 permite uso comercial, pero la ficha no documenta condiciones adicionales del modelo base Qwen4-35B-A3B.
- El formato CMF solo es compatible con el motor `cortiq` (Rust); no es portable a vLLM, llama.cpp u otros runners sin conversion.
- Las velocidades medidas corresponden a tareas concretas (escritura de 256 tokens tras un contexto de codigo, conversacion, JSON o prosa) y pueden variar segun la carga y el hardware.
- En tarjetas con menos VRAM que el modelo, los expertos no residentes se colocan en memoria del sistema, lo que reduce la velocidad (30-34 tok/s en 6 GB).
- Riesgo de alucinacion y sesgos: no disponible, no se documentan en la informacion proporcionada.

## Enlaces

- Hugging Face: https://huggingface.co/infosave/Qwen4-35B-A3B-cmf
- Modelo base: https://huggingface.co/Qwen/Qwen4-35B-A3B
- Repositorio CMF: https://github.com/infosave2007/cmf
- Crate cortiq-core: https://crates.io/crates/cortiq-core
- Perfil del autor: https://huggingface.co/infosave
