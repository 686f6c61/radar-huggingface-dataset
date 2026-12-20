# ameyades/parcae-sdar-b32-gsm8k-step25

## Resumen

Parcae-SDAR (checkpoint step 25) es un ajuste fino mediante GRPO sobre el modelo base JetLM/SDAR-1.7B-Chat-b32, un backbone de difusion por bloques (block diffusion) de 1.700 millones de parametros. Lo desarrolla el usuario ameyades y lo publica en Hugging Face dentro de la familia Parcae-SDAR, orientada a razonamiento matematico con decodificacion adaptativa por bucles latentes.

El modelo congela el backbone SDAR y entrena un adaptador LoRA de rango 32 en las capas 14 a 19 que solo se activa en una pasada latente adicional cuando un paso de denoising tiene una confianza inferior a 0,90, con un maximo de dos pasadas extra. El entrenamiento cubre los primeros 25 pasos de GRPO (learning rate 2e-5, peso KL 0,04, semilla 42) sobre las 7.473 problems de entrenamiento de GSM8K.

Su relevancia radica en que demuestra que un adaptador de apenas 22 MB puede mejorar el rendimiento en GSM8K de un modelo congelado (de 71,90% a 74,70% avg@3) sin reentrenar el backbone, lo que reduce drasticamente el coste de ajuste para tareas de razonamiento matematico. El autor indica que el checkpoint step 50 es el que debe citarse como referencia; este es un punto intermedio de la misma ejecucion.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Block diffusion (SDAR) con LoRA rango 32 sobre capas 14-19 y bucle latente adaptativo |
| Parametros totales | No disponible (el modelo base se denomina SDAR-1.7B-Chat-b32; el adaptador LoRA pesa 22 MB) |
| Parametros activos | No aplica (no es MoE) |
| Longitud de contexto | No disponible |
| Tipos de cuantizacion | No disponible |
| Idiomas soportados | No disponible |
| Licencia | No disponible |
| Formato de pesos | safetensors (`model.safetensors` completo y `loop_adapter_step25.safetensors` de 22 MB) |

## Arquitectura y entrenamiento

El backbone es un modelo de difusion por bloques (block diffusion) denominado SDAR, en su variante de chat de 1.700 millones de parametros con longitud de bloque 32. Sobre el se aplica un LoRA de rango 32 en las capas 14 a 19 que se ejecuta unicamente en una pasada latente adicional cuando la confianza de un paso de denoising cae por debajo de 0,90, permitiendo como maximo dos pasadas extra. El backbone permanece congelado (SHA256 completo `5c0de8985f8251103586c1a1`, sonda `fac1a29ca61415d3dcd9675d`).

El ajuste se realiza con GRPO durante 25 pasos sobre las 7.473 problemas de GSM8K, con learning rate 2e-5, peso KL 0,04 y semilla 42. La decodificacion no usa `generate()` estandar de Hugging Face: se ejecuta mediante el paquete `sdar_dloop` con remasking `low_confidence_dynamic`, 32 pasos de denoising, longitud de bloque 32, umbral de confianza 0,90 y hasta 2.000 tokens nuevos. A temperatura 0 se obtiene una respuesta greedy; a temperatura 1,0 se reproducen las tres muestras reportadas.

## Capacidades

- Generacion de texto conversacional en el dominio de chat, heredada del backbone SDAR-1.7B-Chat-b32.
- Razonamiento matematico de varios pasos, evaluado especificamente en GSM8K con grading estricto `\boxed{}`.
- Decodificacion adaptativa por bucles latentes: hasta dos pasadas extra condicionadas a un umbral de confianza de 0,90.
- Remasking dinamico por baja confianza (`low_confidence_dynamic`) durante el proceso de denoising.
- Soporte de muestreo multiple: temperatura 1,0, top-p 1,0 y top-k 0 para obtener tres muestras por problema.
- No se documentan capacidades de tool calling, agentes, vision, audio ni multilingues en la informacion disponible.

## Casos de uso

- Evaluacion de razonamiento matematico en GSM8K: el modelo esta disenado para resolver problemas aritmeticos de varios pasos con grading estricto, alcanzando 74,70% avg@3 sobre los 1.319 problemas de test.
- Investigacion sobre ajuste eficiente con LoRA y RL: permite estudiar como un adaptador de 22 MB sobre un backbone congelado mejora el rendimiento en tareas de razonamiento, con un coste de entrenamiento muy reducido (25 pasos de GRPO).
- Experimentos de decodificacion adaptativa: sirve para medir el efecto del bucle latente condicionado a confianza frente a la decodificacion estandar del backbone (71,90% en el mismo harness).
- Generacion de soluciones paso a paso en entornos educativos: el modelo produce cadenas de razonamiento con respuesta final en `\boxed{}`, util para tutoria automatizada de matematicas basicas.
- Benchmarking interno de pipelines de difusion por bloques: el checkpoint es un punto de referencia intermedio (step 25) para comparar con step 50 y con el backbone congelado.
- Prototipado de inferencia con `sdar_dloop`: el repositorio incluye el comando de generacion completo, util para validar infraestructura de decodificacion no estandar en CUDA.

## Benchmarks y rendimiento

| Metrica | Valor |
|---|---|
| GSM8K avg@3 (step 25) | 74,70% |
| GSM8K any@3 (step 25) | 86,88% |
| GSM8K avg@3 (backbone congelado, mismo harness) | 71,90% |
| Longitud media de respuesta | 217,1 tokens |
| Latencia | 0,55 s |

El harness de evaluacion usa longitud de bloque 32, 32 pasos de denoising, remasking `low_confidence_dynamic`, umbral de confianza 0,90, hasta 2.000 tokens nuevos, temperatura 1,0, top-p 1,0, top-k 0, tres muestras, grading estricto `\boxed{}` y semilla 42, sobre los 1.319 problemas de test de GSM8K. No se han publicado otros resultados de benchmarks en la informacion disponible.

## Requisitos de hardware

- El backbone se denomina SDAR-1.7B, por lo que se espera que la inferencia en precision completa requiera del orden de 3,4 GB de VRAM solo para pesos, mas memoria para el estado de decodificacion por bloques; no se ha verificado el tamano exacto de pesos.
- El repositorio ocupa 4,1 GB, lo que sugiere pesos en precision de 16 bits o similar.
- El adaptador LoRA (`loop_adapter_step25.safetensors`) ocupa 22 MB, despreciable frente al backbone.
- GPU recomendadas: no disponibles en la informacion proporcionada; el comando de ejemplo usa `--device cuda`.
- Cabe en GPU de consumo: no confirmado, pero un modelo de 1.700 millones de parametros es compatible con GPUs de consumo de gama media-alta en cuantizacion de 8 o 4 bits; no se documentan cuantizaciones disponibles.
- Opciones de despliegue: no usa `generate()` estandar de Hugging Face; requiere el paquete `sdar_dloop` (`python -m sdar_dloop.generate`). No se documenta soporte para vLLM, llama.cpp, Ollama ni TGI.
- Latencia reportada: 0,55 s por generacion en el harness descrito; no se especifica la GPU utilizada.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | GSM8K | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| Parcae-SDAR step 25 (este) | 1.700 M (backbone) + LoRA 22 MB | No disponible | 74,70% avg@3 | No disponible | Hugging Face |
| SDAR-1.7B-Chat-b32 (backbone congelado) | 1.700 M | No disponible | 71,90% avg@3 | No disponible | Hugging Face (JetLM) |
| Parcae-SDAR step 50 | No disponible | No disponible | No disponible (el autor lo cita como referencia) | No disponible | Mencionado por el autor |

No se dispone de datos de otros modelos comparables de la misma categoria en la informacion proporcionada.

## Limitaciones y advertencias

- El autor indica explicitamente que el checkpoint step 50 es el que debe citarse; este step 25 es un punto intermedio de la misma ejecucion y no el resultado final.
- La decodificacion no funciona con `generate()` estandar de Hugging Face: requiere el paquete `sdar_dloop` y parametros especificos (longitud de bloque 32, 32 pasos de denoising, umbral 0,90). Usar otra configuracion puede degradar el rendimiento reportado.
- Los resultados de GSM8K dependen de un harness muy concreto (temperatura 1,0, tres muestras, grading estricto `\boxed{}`); no son directamente comparables con evaluaciones que usen otra configuracion.
- Licencia no disponible: no se puede confirmar el uso comercial permitido.
- Idiomas soportados no disponibles; el ajuste se ha realizado unicamente sobre GSM8K en ingles.
- Riesgo de alucinacion y sesgos: no documentados en la informacion disponible, pero aplicables por herencia del backbone de chat.
- El ajuste se limita a 25 pasos de GRPO sobre un unico dataset (GSM8K); la generalizacion a otras tareas de razonamiento no esta evaluada.
- El recuento de parametros no esta verificado por Hugging Face; el tamano de pesos y la VRAM no deben inferirse del recuento.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/ameyades/parcae-sdar-b32-gsm8k-step25
- Modelo base: https://huggingface.co/JetLM/SDAR-1.7B-Chat-b32
- Codigo y comparativa completa: https://github.com/drpheel/sdar_dloop
