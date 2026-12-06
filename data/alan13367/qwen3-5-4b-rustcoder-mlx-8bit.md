# alan13367/Qwen3.5-4B-RustCoder-MLX-8bit

## Resumen

Qwen3.5-4B-RustCoder-MLX-8bit es un ajuste fino (fine-tune) del modelo Qwen/Qwen3.5-4B, desarrollado por el usuario alan13367, especializado en la generacion de codigo Rust que compila, pasa tests y cumple con clippy (el linter oficial de Rust). Se distribuye como checkpoint en formato MLX de 8 bits, pensado para ejecutarse en Apple Silicon, y conserva el modo de razonamiento (thinking mode) del modelo base, asi como la torre de vision del mismo. Su proposito es mejorar la fiabilidad del codigo Rust generado respecto al modelo base, manteniendo al mismo tiempo las capacidades generales de este.

El modelo tiene 4.539.265.536 parametros totales y hereda la arquitectura Qwen3.5 del modelo base (no se detalla en la informacion disponible si es densa o MoE). La version 2, publicada el 2026-11-20, es una fusion ponderada de dos fine-tunes LoRA y mejora en 3,2 puntos porcentuales la tasa de exito de la primera version. La licencia es Apache 2.0, lo que permite uso comercial.

La relevancia de este modelo radica en su enfoque de entrenamiento con verificacion: cada respuesta de entrenamiento fue validada por un sistema que compila el codigo, ejecuta tests ocultos y aplica lint, descartando las respuestas que fallaban. Ademas, el autor documenta con detalle el rendimiento con y sin compilador en el bucle, lo que lo convierte en un caso de estudio util para quienes trabajan con generacion de codigo verificable.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Qwen3.5 (transformer multimodal con torre de vision; no se especifica si es densa o MoE) |
| Parametros totales | 4.539.265.536 |
| Parametros activos | no disponible |
| Longitud de contexto | no disponible |
| Tipos de cuantizacion | 8 bits (MLX); existen versiones bf16 safetensors y GGUF en otros repositorios del mismo autor |
| Idiomas soportados | en (ingles) |
| Licencia | apache-2.0 |
| Formato de pesos | safetensors (MLX 8-bit) |

## Arquitectura y entrenamiento

El modelo parte de Qwen/Qwen3.5-4B, un transformer multimodal con torre de vision (pipeline image-text-to-text) y modo de razonamiento. El fine-tune se realizo mediante dos LoRA de rango 16, alpha 32 y dropout 0,05, aplicadas sobre las ultimas 16 capas del decodificador, con una epoca a tasa de aprendizaje 1e-4 y lotes de hasta 4096 tokens. Ambas LoRA se fusionaron por peso: 0,7 veces la actualizacion de la primera mas 0,3 veces la de la segunda, con un merge exacto (las dos actualizaciones de bajo rango se concatenan, rango 32 en total) y sin entrenamiento adicional.

El primer fine-tune uso 739 muestras y 784k tokens: 238 intentos exitosos del propio modelo base en las tareas de entrenamiento, 277 autorreparaciones (el modelo corrigiendo su propio intento fallido a partir de la salida del compilador o de los tests) y 175 trazas exitosas de DeepSeek V4.1 Flash, conservadas solo cuando coincidian con las del modelo de 4B. Como replay se usaron respuestas del propio modelo base a prompts generales no relacionados con Rust. La innovacion clave es el gate de verificacion: cada respuesta de entrenamiento fue compilada, testeada con tests ocultos y pasada por lint, y las que fallaban se descartaron.

## Capacidades

- Generacion de codigo Rust que compila, pasa tests y es clippy-clean, incluyendo tareas de dificultad alta.
- Reparacion de codigo: autorreparacion a partir de errores de compilador o de tests.
- Refactorizacion y escritura de tests (tier Quality), con requisito de lint limpio.
- Modo de razonamiento (thinking mode) activable mediante `enable_thinking=True`.
- Capacidades multimodales heredadas del modelo base (torre de vision, pipeline image-text-to-text).
- Capacidades generales de texto, matematicas y conocimiento conservadas respecto al base (ver benchmarks).
- No se documenta soporte explicito de tool calling ni de agentes multi-paso en la informacion disponible.

## Casos de uso

- Generacion de funciones Rust en produccion: el modelo puede escribir funciones como `median` con firmas concretas y verificar el resultado con el compilador antes de integrarlo en un pipeline de CI/CD, gracias a su tasa de exito del 53% en tareas faciles y del 81,2% cuando se reintenta con los errores del compilador.
- Reparacion automatica de errores de compilacion: dado un fallo de `cargo build` o de tests, el modelo puede generar un parche a partir de la salida del compilador, ya que fue entrenado con 277 ejemplos de autorreparacion.
- Refactorizacion con lint limpio: en tareas de refactorizacion donde se exige que el resultado pase clippy, el modelo alcanza un 15,9% en primera respuesta y un 33,1% con compilador en el bucle, lo que lo hace util como asistente de refactorizacion supervisada.
- Generacion de tests unitarios: el modelo puede escribir modulos `#[cfg(test)]` a partir de la descripcion de la tarea, capacidad que el autor usa incluso para rankear sus propias respuestas (84,5% en tareas faciles con 8 intentos).
- Asistente de codigo en local para desarrolladores con Mac: al ser un checkpoint MLX de 8 bits, se puede ejecutar en Apple Silicon sin GPU dedicada, lo que permite un flujo de trabajo offline para tareas de Rust.
- Prototipado de dominios nuevos en Rust: el tier Quality incluye dominios nuevos, por lo que el modelo sirve para explorar APIs y patrones poco comunes siempre que se valide con el compilador.
- Evaluacion de pipelines de generacion verificada: dado que el autor publica resultados con y sin compilador en el bucle, el modelo es un banco de pruebas realista para medir el impacto de la verificacion en la calidad final.

## Benchmarks y rendimiento

Tasa de exito (pass rate): proporcion de respuestas cuyo codigo pasa los tests ocultos de la tarea. Cada tarea se muestreo 4 veces en cada una de dos ejecuciones, con thinking activado y sin system prompt. Los tiers de test nunca se usaron en entrenamiento.

| Pass rate | Easy (29 tareas) | Hard (40) | Quality (29) | Dev (82) | All (180) |
|---|---|---|---|---|---|
| Qwen3.5-4B (8-bit) | 43,5% | 6,9% | 8,6% | 20,1% | 19,1% |
| Qwen3.5-4B-RustCoder v2 | 53,0% | 8,1% | 15,9% | 23,6% | 23,7% |

Mejora sobre el base: +4,6 puntos en las 180 tareas (IC 95%: +1,8 a +7,4); 52 tareas mejoraron y 25 empeoraron. Sobre la primera version: +3,2 puntos (IC 95%: +1,0 a +5,3). El tier Quality (+7,3; IC +1,3 a +14,2) es la mejora mas clara; Easy (+9,5) probablemente real; Hard (+1,2) no se movio. Al menos 1 de cada 4 intentos pasa en el 86% de las tareas faciles y en el 21% de las dificiles.

Con compilador en el bucle (los tests ocultos solo califican la respuesta conservada):

| Configuracion | Easy | Hard | Quality | Dev | All |
|---|---|---|---|---|---|
| Primera respuesta | 53,0% | 8,1% | 15,9% | 23,6% | 23,7% |
| 4 respuestas, conservar una que compile y sea clippy-clean, hasta dos reintentos con errores del compilador | 81,2% | 22,4% | 33,1% | 34,0% | 38,9% |
| Igual con 8 respuestas, rankeadas por tests que el modelo escribe | 84,5% | 26,2% | 36,0% | 39,0% | 43,0% |

Capacidad general frente al base (subconjuntos de cada benchmark):

| | MMLU (200) | ARC-Challenge (150) | GSM8K (100) | HellaSwag (150) |
|---|---|---|---|---|
| Qwen3.5-4B (8-bit) | 69,5% | 89,3% | 91,0% | 80,7% |
| Qwen3.5-4B-RustCoder v2 | 69,5% | 90,0% | 94,0% | 80,7% |

En texto general, la distribucion de tokens se mantiene cercana al base: KL 0,024 nats/token y 94,3% de acuerdo top-1.

## Requisitos de hardware

- VRAM estimada: el checkpoint MLX de 8 bits ocupa aproximadamente 10,3 GB en disco (tamano del repo), por lo que la memoria unificada necesaria ronda esa cifra mas el overhead de inferencia.
- GPU recomendadas: Apple Silicon con memoria unificada suficiente (el formato MLX esta pensado para chips M-series); no se documentan requisitos para GPU NVIDIA.
- Cabe en consumer GPU: si, en equipos Apple Silicon con al menos unos 16 GB de memoria unificada; no se especifica compatibilidad con RTX 4090 u otras GPU de consumo.
- Opciones de despliegue: mlx-vlm (recomendado por el autor); existen versiones bf16 safetensors para transformers y GGUF para llama.cpp en repositorios hermanos del mismo autor.
- Latencia y throughput: no disponibles en la informacion proporcionada. Se recomienda limitar la salida a unos 4096 tokens; las respuestas medias ocupan entre 1,2k (tareas faciles) y 1,8k tokens (dificiles).

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Pass rate Rust (All) | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| Qwen3.5-4B-RustCoder-MLX-8bit v2 | 4,54B | no disponible | 23,7% (38,9% con compilador) | apache-2.0 | Hugging Face (MLX 8-bit) |
| Qwen3.5-4B (base, 8-bit) | 4,54B | no disponible | 19,1% | apache-2.0 | Hugging Face |
| Qwen3.5-4B-RustCoder v1 (primera version) | 4,54B | no disponible | 20,5% (calculado: 23,7 - 3,2) | apache-2.0 | Hugging Face (revision 225e85b) |
| DeepSeek V4.1 Flash | no disponible | no disponible | no disponible (solo usado como fuente de trazas de entrenamiento) | no disponible | no disponible |

No se dispone de datos de benchmarks de otros modelos comparables de la misma categoria en la informacion proporcionada.

## Limitaciones y advertencias

- Solo soporta ingles de forma declarada; el codigo Rust es independiente del idioma, pero los prompts y explicaciones en castellano pueden degradar la calidad.
- Riesgo de bucles de razonamiento: el autor advierte que un intento que llega al limite de 4096 tokens suele estar atascado en un bucle, por lo que conviene remuestrear en lugar de subir el limite.
- No usar system prompt: el entrenamiento y la evaluacion se hicieron sin el, y un prompt de estilo largo provoco razonamiento desbocado en el modelo base.
- Tasa de exito limitada sin verificacion: 23,7% en primera respuesta sobre las 180 tareas; el rendimiento realista en produccion depende de integrar el compilador en el bucle.
- Los tiers de evaluacion son pequenos, por lo que un tier individual tiene un margen amplio; la mejora en tareas dificiles (+1,2) no es concluyente.
- Riesgo de alucinacion en APIs y crates de Rust no vistos en entrenamiento; se recomienda validacion con compilador y tests.
- El formato MLX limita el despliegue a Apple Silicon; para otros entornos hay que usar las versiones bf16 o GGUF del autor.
- Licencia Apache 2.0 permite uso comercial, pero se recomienda revisar las condiciones del modelo base Qwen3.5-4B.
- No se documentan sesgos especificos en la informacion disponible.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/alan13367/Qwen3.5-4B-RustCoder-MLX-8bit
- Version bf16 safetensors: https://huggingface.co/alan13367/Qwen3.5-4B-RustCoder
- Version GGUF para llama.cpp: https://huggingface.co/alan13367/Qwen3.5-4B-RustCoder-GGUF
- Revision de la primera version: https://huggingface.co/alan13367/Qwen3.5-4B-RustCoder-MLX-8bit/tree/225e85b13d37eb9deeaa0cff8085ebd22d0d192f
- Modelo base: https://huggingface.co/Qwen/Qwen3.5-4B
- mlx-vlm (libreria de inferencia): https://github.com/Blaizzy/mlx-vlm
