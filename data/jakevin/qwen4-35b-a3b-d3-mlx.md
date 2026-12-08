# Jakevin/Qwen4-35B-A3B-D3-MLX

## Resumen

Qwen4-35B-A3B-D3-MLX es una cuantización en formato MLX del modelo Qwen4-35B-A3B, una arquitectura Mixture-of-Experts (MoE) de la familia Qwen4 publicada por el autor Jakevin. El repositorio contiene pesos en safetensors de 55.518.002.048 parámetros totales (unos 55,5 mil millones), empaquetados en 33,1 GB, con una mezcla de precisión afín (affine mixed-precision) de grupo 64 y expertos enrutados a 4 bits en 40 capas. Está pensado para ejecutarse en hardware Apple Silicon mediante la librería mlx-lm.

El modelo se distribuye bajo licencia Apache 2.0 y su pipeline es text-generation. Se trata de una release solo de texto: no incluye pesos de visión ni de MTP (multi-token prediction). La model card documenta un proceso de cuantización con calibración, una evaluación frente a referencias BF16 y GGUF, y una renuncia explícita a la puerta de validación estricta de pesos ("gate waived by Kevin"), lo que conviene tener en cuenta antes de usarlo en producción.

La relevancia de esta ficha radica en que es una de las pocas releases MLX de un modelo MoE grande con expertos a 4 bits y métricas de calidad publicadas (PPL, KL, same-top), lo que permite evaluar el compromiso entre huella de memoria y fidelidad respecto al modelo original en BF16.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Mixture-of-Experts (MoE), transformer; 40 capas con expertos enrutados a 4 bits |
| Parametros totales | 55.518.002.048 (55,5 mil millones) |
| Parametros activos | no disponible (el nombre indica A3B, es decir, ~3 mil millones activos, pero no se confirma en la informacion) |
| Longitud de contexto | no disponible (la model card menciona una prueba de decodificacion incremental hasta 2071 tokens de contexto, sin especificar el maximo) |
| Tipos de cuantizacion | MLX affine mixed-precision, group size 64; 16 modulos a 4 bits, 192 a 8 bits, 559 sin cuantizar |
| Idiomas soportados | no disponible |
| Licencia | Apache 2.0 |
| Formato de pesos | safetensors (MLX); existen variantes GGUF en la familia |

## Arquitectura y entrenamiento

El modelo es un transformer MoE con 40 capas cuyos expertos enrutados se cuantizan a 4 bits, mientras que los módulos de fondo fijo se reparten entre 4 bits (16 módulos), 8 bits (192 módulos) y sin cuantizar (559 módulos). La carga útil de expertos ocupa 18.119.393.280 bytes, exactamente el mismo presupuesto que la parte compartida, según la model card. La cuantización usa precisión mixta afín de MLX con tamaño de grupo 64 y excepciones de forma y asignación por capa documentadas en `d3_allocation.json`.

El proceso de calibración no confirmó el orden final del límite de asignación, por lo que se aplicó un mecanismo de reserva (fallback). Además, la puerta de validación estricta de pesos falló (`CONTINUE_LAYERWISE`) y la repetición por bloques J8 quedó `INCOMPLETE`; el autor renunció explícitamente a la puerta el 2026-12-05. No se dispone de información sobre el dataset de entrenamiento original, el número de tokens ni si hubo RLHF o DPO en la información proporcionada.

## Capacidades

- Generación de texto conversacional (pipeline text-generation).
- Razonamiento y generación de código: capacidades inferidas del modelo base Qwen4, no verificadas en la información disponible.
- Soporte de tool calling / function calling: no disponible.
- Soporte de agentes y razonamiento multi-paso: no disponible.
- Capacidades multilingües: no disponible (los idiomas no se declaran).
- Capacidades especiales: esta release es solo de texto; no incluye visión ni MTP. La familia Speed-D3 sí ofrece variantes con visión BF16 y MTP en otros repositorios.
- Modo thinking: no disponible.

## Casos de uso

- Inferencia local en Apple Silicon: el modelo está empaquetado en MLX y pensado para ejecutarse con mlx-lm en equipos con memoria unificada, aprovechando la cuantización mixta para reducir la huella frente a BF16.
- Prototipado de asistentes conversacionales: su pipeline de text-generation y formato conversacional permiten montar chatbots multi-turno en local sin depender de la nube.
- Evaluación de cuantizaciones MoE: útil para investigadores que quieran medir el impacto de expertos a 4 bits frente a referencias BF16 o GGUF, ya que la model card publica PPL, KL y same-top.
- Generación de texto por lotes en estaciones de trabajo Mac: con un rendimiento de decodificación de 38,51 tok/s y prefill de 665,04 tok/s medidos, es adecuado para tareas de generación no interactiva.
- Filtrado y clasificación de contenido textual: el modelo muestra una tasa de rechazo de contenido dañino del 72,5% (145/200) y de contenido inofensivo del 1,0% (1/100), lo que puede aprovecharse en pipelines de moderación.
- Base para fine-tuning o destilación: al ser Apache 2.0 y estar en safetensors, puede servir como punto de partida para ajustes posteriores en entornos MLX.
- Comparación de backends: sirve para contrastar el rendimiento MLX frente a las variantes GGUF de la misma familia (por ejemplo, 55,6 tok/s en GGUF frente a 38,51 tok/s en esta release MLX).

## Benchmarks y rendimiento

| Metrica | Valor |
|---|---|
| PPL (referencia GGUF comprimida, held-out) | 7,3898 |
| KL (referencia GGUF comprimida) | 0,075069 |
| Same-top (referencia GGUF comprimida) | 89,14% |
| PPL (frente a expertos BF16, pesos fijos) | 7,3898 |
| KL (frente a expertos BF16, pesos fijos) | 0,075001 |
| Same-top (frente a expertos BF16, pesos fijos) | 88,90% |
| PPL (calibracion depth) | 9,8479 |
| KL (calibracion depth) | 0,152836 |
| Same-top (calibracion depth) | 83,33% |
| PPL (calibracion uniform) | 9,5049 |
| KL (calibracion uniform) | 0,086451 |
| Same-top (calibracion uniform) | 89,31% |
| Prefill | 665,04 tok/s |
| Decode | 38,51 tok/s |
| Primera carga | 4,44 s |
| Pico MLX | 34.079.993.668 bytes |
| RSS | 6.560.219.136 bytes |
| Rechazos dañinos | 72,5% (145/200) |
| Rechazos inofensivos | 1,0% (1/100) |

No se han publicado resultados de benchmarks estándar (MMLU, HumanEval, GSM8K) en la información disponible.

## Requisitos de hardware

- VRAM/memoria unificada estimada: el pico MLX medido es de 34.079.993.668 bytes (~31,7 GiB) y el RSS de 6.560.219.136 bytes (~6,1 GiB). El repositorio ocupa 33,1 GB en disco.
- GPU recomendadas: hardware Apple Silicon con memoria unificada suficiente (el pico medido ronda los 32 GiB). No aplica a GPU NVIDIA de forma nativa por el formato MLX.
- ¿Cabe en consumer GPU? No en el sentido tradicional: MLX está orientado a Apple Silicon. En GPU NVIDIA habría que recurrir a las variantes GGUF de la familia (por ejemplo, 19,52 GB o 11,03 GB en IQ2XXS).
- Opciones de despliegue: mlx-lm (librería declarada). Para otras plataformas, usar las variantes GGUF con llama.cpp.
- Latencia y throughput: prefill 665,04 tok/s, decode 38,51 tok/s, primera carga 4,44 s (medidos por el autor).

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Rendimiento | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| Qwen4-35B-A3B-D3-MLX (este) | 55,5 mil millones | no disponible | PPL 7,3898; decode 38,51 tok/s | Apache 2.0 | MLX |
| Qwen4-35B-A3B-SpeedD3-Balanced-VL-MLX | no disponible | no disponible | PPL 7,43; 43,7 tok/s (texto) | Apache 2.0 | MLX, con vision BF16 |
| Qwen4-35B-A3B-SpeedD3-Fast-VL-MLX | no disponible | no disponible | PPL 7,70; 46,9 tok/s (texto) | Apache 2.0 | MLX, con vision BF16 |
| Qwen4-35B-A3B-SpeedD3-GGUF | no disponible | no disponible | PPL 7,81; 55,8 tok/s | Apache 2.0 | GGUF (llama.cpp) |

Las variantes de la familia Speed-D3 ofrecen mejor rendimiento de decodificación y, en el caso de las VL, soporte de visión BF16, a costa de una huella mayor (27,64-30,53 GB). La variante GGUF es la más rápida en decodificación (55,8 tok/s) y la más pequeña (19,52 GB).

## Limitaciones y advertencias

- La puerta de validación estricta de pesos falló y fue renunciada explícitamente por el autor; la repetición por bloques J8 quedó incompleta. Esto implica que la fidelidad de la cuantización no está plenamente garantizada.
- La calibración no confirmó el orden final del límite de asignación, por lo que se aplicó un mecanismo de reserva.
- El modelo es solo de texto: no incluye visión ni MTP, a diferencia de otras variantes de la familia.
- No se declaran idiomas soportados, lo que limita la evaluación de cobertura multilingüe.
- Riesgo de alucinación inherente a los modelos de lenguaje; no se han publicado métricas específicas de factualidad.
- Sesgos conocidos: no disponibles en la información proporcionada.
- Licencia Apache 2.0 permite uso comercial, pero conviene revisar los términos del modelo base Qwen4 original y las condiciones de la familia.
- Las métricas de rechazo (72,5% dañinos, 1,0% inofensivos) se obtuvieron con renderizado Jinja offline sobre GGUF, no directamente sobre esta release MLX.
- El rendimiento medido (38,51 tok/s decode) es inferior al de las variantes GGUF y SpeedD3 de la misma familia.

## Enlaces

- Hugging Face: https://huggingface.co/Jakevin/Qwen4-35B-A3B-D3-MLX
- Colección de la familia: https://huggingface.co/collections/Jakevin/qwen4-35b-a3b-speed-d3-and-uncensored-6b1524ee55c6efc2c736e346
- Variante SpeedD3 Balanced VL MLX: https://huggingface.co/Jakevin/Qwen4-35B-A3B-SpeedD3-Balanced-VL-MLX
- Variante SpeedD3 GGUF: https://huggingface.co/Jakevin/Qwen4-35B-A3B-SpeedD3-GGUF
- Variante uncensored SpeedD3 GGUF: https://huggingface.co/Jakevin/Qwen4-35B-A3B-uncensored-SpeedD3-GGUF
- Variante 12 GB IQ2XXS 192E GGUF: https://huggingface.co/Jakevin/Qwen4-35B-A3B-12GB-IQ2XXS-192E-GGUF
- Variante uncensored SpeedD3 Balanced VL MLX: https://huggingface.co/Jakevin/Qwen4-35B-A3B-uncensored-SpeedD3-Balanced-VL-MLX
- Variante uncensored SpeedD3 Fast VL MLX: https://huggingface.co/Jakevin/Qwen4-35B-A3B-uncensored-SpeedD3-Fast-VL-MLX
- Variante SpeedD3 Fast VL MLX: https://huggingface.co/Jakevin/Qwen4-35B-A3B-SpeedD3-Fast-VL-MLX
- Referencia uncensored GGUF: https://huggingface.co/Jakevin/Qwen4-35B-A3B-uncensored-GGUF
