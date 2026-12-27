# minseo25/2dsd-dory1.0-4b-dflash2-drafter

## Resumen

2dsd-dory1.0-4b-dflash2-drafter es un modelo "drafter" disenado para decodificacion especulativa bidimensional (2D speculative decoding) sobre el modelo objetivo Dory1.0-4B de NVIDIA. Lo publica el usuario minseo25 en el marco del proyecto de investigacion 2DSD (SqueezeAILab) y acompana al paper "2DSD: Two-Dimensional Speculative Decoding for Looped Language Models" (arXiv:2612.35772). No es un modelo generalista de generacion, sino un componente acoplado a un target concreto: propone borradores de tokens que el modelo objetivo verifica, acelerando la inferencia sin alterar su distribucion de salida.

La arquitectura deriva de DFlash-2: un backbone de 5 capas Transformer con el ancho oculto del objetivo (2560), convoluciones causales dentro de bloque y un selector de candidatos de rango 256 y top-16, con tamano de bloque k = 16. El checkpoint contiene 858.919.424 parametros de pesos completos (metadatos del Hub) y el repositorio ocupa 1.7 GB en formato safetensors. Su relevancia radica en la ganancia medida de velocidad: en H100 NVL y decodificacion greedy con objetivo Dory1.0-4B en configuracion de 4 loops (R = 4), alcanza 425.3 tok/s de media, un 4.90x frente a la decodificacion autorregresiva base (86.8 tok/s).

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer de 5 capas (backbone DFlash-2) con convoluciones causales intra-bloque y selector de candidatos |
| Parametros totales | 858.919.424 (metadatos del Hub) |
| Parametros activos | no disponible (no es MoE) |
| Longitud de contexto | no disponible |
| Tipos de cuantizacion | no disponible (checkpoint publicado en BF16/safetensors) |
| Idiomas soportados | no disponible (heredados del modelo objetivo Dory1.0-4B) |
| Licencia | OpenMDW 1.1 (identificador Hub: other) |
| Formato de pesos | safetensors (repo de 1.7 GB) |

## Arquitectura y entrenamiento

El drafter es un backbone de 5 capas Transformer con el ancho oculto del objetivo (2560), convoluciones causales dentro de cada bloque y un selector de candidatos con rango 256 y top-16 tokens, con tamano de bloque k = 16. Un unico drafter sirve a todas las profundidades de loop r = 1, ..., R (R = 4). Ademas, consume contexto de loop procedente de cinco subcapas del objetivo (atencion o MLP; indices fisicos 0-based 3, 19, 35, 51 y 67 de 72): al generar un borrador en el loop r, el contexto combina caracteristicas del loop R de tokens ya confirmados con caracteristicas del loop r de tokens en vuelo. Reutiliza las embeddings y la LM head congeladas del objetivo, junto con su escala de logits por entrada de vocabulario; la embedding de mascara es aprendida.

El entrenamiento se realizo sobre rollouts de 13.000 prompts durante veinte epocas con tamano de bloque 16, muestreando las profundidades r en {1, 2, 3, 4} con probabilidades (0.5, 0.125, 0.125, 0.25). La verificacion en 2DSD se hace con el ultimo loop, por lo que se preservan las salidas greedy del objetivo y su distribucion de muestreo. No se detalla en la informacion disponible el uso de RLHF o DPO, ni el numero de tokens de entrenamiento.

## Capacidades

- Generacion de borradores (drafting) para decodificacion especulativa acoplada a Dory1.0-4B con R = 4 loops.
- Servicio a todas las profundidades de loop (r = 1, 2, 3, 4) con un unico checkpoint.
- Soporte de bloque de tamano k = 16 con selector de candidatos top-16 para reducir verificaciones fallidas.
- Verificacion mediante el ultimo loop del objetivo, manteniendo salidas greedy y distribucion de muestreo.
- Compatibilidad con muestreo: decodificacion greedy por defecto y muestreo con temperatura 0.6 y top-p 0.95.
- No es un modelo conversacional autonomo: su funcion es acelerar otro modelo, no sustituirlo.
- Capacidades multilingues, vision, audio y tool calling: no disponible en la informacion proporcionada.

## Casos de uso

- Aceleracion de inferencia en produccion sobre Dory1.0-4B: usar 2DSD con `--model dory1.0-4b` para reducir la latencia de decodificacion de un modelo con razonamiento en loops, obteniendo hasta 4.90x de media segun el paper.
- Servicio de razonamiento matematico de alta concurrencia: en cargas similares a GSM8K y MATH-500, el pipeline pasa de aproximadamente 87 tok/s a unos 490 tok/s en H100 NVL con concurrencia 1, lo que permite atender mas peticiones con el mismo hardware.
- Generacion de codigo en pipelines internos: los benchmarks HumanEval+ y MBPP+ muestran 5.60x y 4.81x respectivamente, util para herramientas de autocompletado o revision con requisitos de latencia estrictos.
- Evaluacion y benchmarking de tecnicas de speculative decoding: `scripts/benchmark.py --method dflash --target original` permite comparar el drafter frente a la linea base DFlash-2 y frente a decodificacion autorregresiva sobre los mismos prompts.
- Reduccion de coste de inferencia en despliegues vLLM: al mantener la distribucion del objetivo, el servicio puede sustituir el decoding autorregresivo sin cambios en la calidad de las respuestas comprobadas del modelo base.
- Investigacion sobre decodificacion especulativa en modelos con loops: la publicacion de los pesos y codigo facilita reproducir los resultados del paper 2DSD en configuraciones con last-loop KV sharing o per-loop KV.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks de calidad de respuesta en la informacion disponible. La model card proporciona datos de throughput en H100 NVL, concurrencia 1, greedy y R = 4:

| Tarea | Autorregresivo (tok/s) | 2DSD (tok/s, speedup) |
|---|---:|---:|
| GSM8K | 87.4 | 490.5 (5.62x) |
| MATH-500 | 87.1 | 492.6 (5.65x) |
| HumanEval+ | 88.4 | 495.1 (5.60x) |
| MBPP+ | 88.6 | 426.6 (4.81x) |
| AIME24/25 | 85.2 | 388.1 (4.56x) |
| GPQA-Diamond | 85.5 | 341.9 (4.00x) |
| OlympiadBench | 85.5 | 371.6 (4.35x) |
| Media (media geometrica) | 86.8 | 425.3 (4.90x) |

La media autorregresiva corresponde al modelo base con per-loop KV en vLLM. Con per-loop KV (`--target original`), 2DSD alcanza 403.0 tok/s de media (4.64x). Se filtran las respuestas repetitivas.

## Requisitos de hardware

- VRAM: el repositorio pesa 1.7 GB en safetensors (BF16), pero el drafter comparte LM head y embeddings con Dory1.0-4B, por lo que la huella en inferencia es mayor que la del checkpoint; no se dispone de una medicion aislada de VRAM.
- GPU de referencia medida: H100 NVL, con 425.3 tok/s de media en 2DSD y 86.8 tok/s en autorregresivo.
- GPU consumer: no disponible en la informacion proporcionada.
- Despliegue: repositorio `SqueezeAILab/2DSD` (`scripts/generate.py`, `scripts/benchmark.py`); la linea autorregresiva de referencia se ejecuta en vLLM. No se mencionan llama.cpp, Ollama ni TGI.
- Latencia y throughput: ver tabla de rendimiento (rango de 341.9 a 495.1 tok/s segun tarea en H100 NVL, concurrencia 1).

## Comparativa con modelos similares

| Modelo | Rol | Parametros | Contexto | Rendimiento relevante | Licencia | Disponibilidad |
|---|---|---|---|---|---|---|
| 2dsd-dory1.0-4b-dflash2-drafter | Drafter especulativo para Dory1.0-4B | 858.919.424 | no disponible | 425.3 tok/s medios en H100 NVL (4.90x) | OpenMDW 1.1 | Hugging Face + repo 2DSD |
| DFlash-2 (linea base citada) | Drafter especulativo comparado en el paper | no disponible | no disponible | Medido via `--method dflash --target original` | no disponible | repo 2DSD |
| Dory1.0-4B BF16 | Modelo objetivo (NVIDIA) | no disponible en esta ficha | no disponible | 86.8 tok/s medios autorregresivos en H100 NVL | OpenMDW 1.1 | Hugging Face (`nvidia/NVIDIA-Nemotron-Labs-Dory1.0-4B-BF16`) |

Otros drafters comparables de la misma categoria: no disponibles en la informacion proporcionada.

## Limitaciones y advertencias

- Acoplamiento estricto al objetivo: esta entrenado y validado solo con Dory1.0-4B con R = 4 loops; no debe esperarse que funcione como drafter de otros modelos.
- No es un modelo generador autonomo: no produce respuestas finales validas por si mismo sin el objetivo.
- Licencia OpenMDW 1.1, heredada de Dory1.0-4B; el repo incluye copias sin modificar de `lm_head.weight` y `logit_scale` propiedad de NVIDIA. Revisar el acuerdo completo en `LICENSE` antes de uso comercial.
- Rendimiento dependiente de configuracion: los speedups medidos usan greedy, concurrencia 1, R = 4 y H100 NVL; con muestreo o mayor concurrencia no se han publicado cifras.
- Se filtran respuestas repetitivas en las mediciones de throughput, lo que debe tenerse en cuenta al extrapolar cifras.
- Sesgos, riesgo de alucinacion y cobertura idiomatica no disponibles en la informacion proporcionada; en la practica dependen del modelo objetivo Dory1.0-4B.
- Longitud de contexto y opciones de cuantizacion no disponibles; el repo solo publica pesos safetensors en BF16.

## Enlaces

- Hugging Face: https://huggingface.co/minseo25/2dsd-dory1.0-4b-dflash2-drafter
- Modelo base: https://huggingface.co/nvidia/NVIDIA-Nemotron-Labs-Dory1.0-4B-BF16
- Codigo: https://github.com/SqueezeAILab/2DSD
- Paper (PDF): https://github.com/SqueezeAILab/2DSD/blob/main/paper/2DSD.pdf
- arXiv: 2612.35772
- Licencia: https://openmdw.ai/license/1-1/
