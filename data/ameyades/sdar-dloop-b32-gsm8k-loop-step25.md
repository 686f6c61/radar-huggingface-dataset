# ameyades/sdar-dloop-b32-gsm8k-loop-step25

## Resumen

SDAR-DLoop b32 GSM8K step 25 es un checkpoint experimental de generación de texto desarrollado por el usuario ameyades, obtenido mediante ajuste fino con GRPO (25 pasos) sobre el modelo base JetLM/SDAR-1.7B-Chat-b32. Emplea una arquitectura de difusión por bloques (block-diffusion) con un mecanismo de bucle adaptativo: un adaptador LoRA de rango 32 aplicado a las capas 14-19 se activa únicamente en pasadas latentes adicionales cuando la confianza de un paso de denoising cae por debajo de 0,90, con un máximo de dos pasadas extra.

El modelo está orientado a razonamiento matemático, concretamente al conjunto de datos GSM8K (7.473 problemas de entrenamiento), y reporta un 74,70 % de avg@3 y un 86,88 % de any@3 en el conjunto de test de 1.319 problemas, frente al 71,90 % del modelo congelado en el mismo harness. Es relevante como ejemplo de ajuste eficiente con LoRA sobre un backbone congelado y de decodificación adaptativa en modelos de difusión por bloques, aunque se trata de un punto intermedio de una ejecución mayor (el autor indica que el checkpoint a citar es el paso 50).

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Block-diffusion (SDAR) con bucle adaptativo y LoRA |
| Parametros totales | no disponible (el nombre del modelo base sugiere 1,7B, sin verificar) |
| Parametros activos | no disponible |
| Longitud de contexto | no disponible |
| Tipos de cuantizacion | no disponible |
| Idiomas soportados | no disponible |
| Licencia | no disponible |
| Formato de pesos | safetensors (model.safetensors completo y loop_adapter_step25.safetensors de 22 MB) |

## Arquitectura y entrenamiento

El modelo parte de un backbone SDAR congelado (JetLM/SDAR-1.7B-Chat-b32) y añade un adaptador LoRA de rango 32 sobre las capas 14-19. El mecanismo de bucle ejecuta una pasada latente adicional únicamente cuando un paso de denoising tiene una confianza inferior a 0,90, con un máximo de dos pasadas extra; el adaptador LoRA es lo que aprende y el bucle es el mecanismo que lo aplica. La decodificación utiliza block length 32, 32 pasos de denoising y remasking `low_confidence_dynamic`.

El ajuste se realizó con GRPO durante 25 pasos, con learning rate 2e-5, peso KL 0,04 y semilla 42, sobre los 7.473 problemas de entrenamiento de GSM8K. El backbone permaneció congelado (hashes SHA256 de probe64 y backbone completo documentados en la model card). El autor señala que este checkpoint es un punto temprano de la misma ejecución y que el paso 50 es el que debe citarse.

## Capacidades

- Generación de texto conversacional (etiqueta `conversational` en el repositorio).
- Razonamiento matemático orientado a problemas de tipo GSM8K, con evaluación mediante graduación estricta de `\boxed{}`.
- Decodificación con bucle adaptativo: pasadas latentes extra condicionadas a la confianza del paso de denoising.
- Muestreo configurable: temperatura 0 (respuesta greedy única) o temperatura 1,0 (tres muestras, como en la evaluación reportada).
- No se documentan capacidades de tool calling, agentes, visión, audio ni multilingüismo.

## Casos de uso

- Evaluación de investigación en decodificación adaptativa: el modelo sirve para estudiar cómo el bucle condicionado a confianza mejora el razonamiento matemático frente al backbone congelado (74,70 % frente a 71,90 % en avg@3).
- Ajuste fino eficiente con LoRA: como referencia para reproducir un pipeline GRPO de bajo coste sobre un backbone congelado con un adaptador de 22 MB.
- Resolución de problemas aritméticos de primaria: uso directo en tareas GSM8K con decodificación greedy (temperatura 0) para obtener una respuesta única.
- Experimentos de remasking en difusión por bloques: el checkpoint permite comparar estrategias `low_confidence_dynamic` con otras configuraciones de block length y pasos de denoising.
- Generación de cadenas de razonamiento cortas: la longitud media reportada es de 217,1 tokens, adecuada para respuestas concisas con pasos intermedios.
- Punto de partida para continuar el entrenamiento: al ser el paso 25 de una ejecución documentada, permite retomar hacia el paso 50 con los mismos hiperparámetros (lr 2e-5, KL 0,04, semilla 42).

## Benchmarks y rendimiento

| Benchmark | Metrica | Resultado |
|---|---|---|
| GSM8K (test, 1.319 problemas) | avg@3 | 74,70 % |
| GSM8K (test, 1.319 problemas) | any@3 | 86,88 % |
| GSM8K (test, 1.319 problemas) | avg@3 del backbone congelado | 71,90 % |

Condiciones del harness: block length 32, 32 pasos de denoising, remasking `low_confidence_dynamic`, umbral de confianza 0,90, hasta 2.000 tokens nuevos, temperatura 1,0, top-p 1,0, top-k 0, tres muestras, graduación estricta de `\boxed{}`, semilla 42. Longitud media de 217,1 tokens y latencia de 0,55 s. No se han publicado resultados de benchmarks en la información disponible para otras tareas (MMLU, HumanEval, etc.).

## Requisitos de hardware

- VRAM estimada: no disponible; el tamaño del repositorio es de 4,1 GB, lo que da una referencia del orden de magnitud de los pesos en safetensors, pero no se ha verificado.
- GPU recomendadas: no disponible; la ejecución de ejemplo usa `--device cuda` sin especificar modelo de GPU.
- Encaje en GPU de consumo: no disponible.
- Opciones de despliegue: el autor indica que Parcae-SDAR no usa la llamada estándar `generate()` de Hugging Face; la decodificación vive en el paquete `sdar_dloop` (comando `python -m sdar_dloop.generate`). No se documenta soporte para vLLM, llama.cpp, Ollama ni TGI.
- Latencia y throughput: latencia reportada de 0,55 s por muestra en el harness de evaluación; throughput no disponible.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | GSM8K avg@3 | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| SDAR-DLoop b32 GSM8K step 25 | no disponible (base 1,7B sin verificar) | no disponible | 74,70 % | no disponible | Hugging Face (84 descargas) |
| JetLM/SDAR-1.7B-Chat-b32 (backbone congelado) | no disponible (1,7B por nombre) | no disponible | 71,90 % | no disponible | Hugging Face |
| SDAR-DLoop b32 GSM8K step 50 | no disponible | no disponible | no disponible | no disponible | citado por el autor, no verificado |

No se dispone de datos de otros modelos comparables de la misma categoría (difusión por bloques para razonamiento matemático) en la información proporcionada.

## Limitaciones y advertencias

- Es un checkpoint intermedio (paso 25) de una ejecución mayor; el propio autor indica que el paso 50 es el que debe citarse.
- Licencia no disponible: no puede asumirse uso comercial sin consultar al autor.
- Idiomas soportados no disponibles; la evaluación se limita a GSM8K en inglés.
- No utiliza `generate()` estándar de Hugging Face; requiere el paquete `sdar_dloop` para decodificar, lo que limita su integración directa en pipelines convencionales.
- Riesgo de alucinación no evaluado fuera de GSM8K; no hay datos de sesgos.
- El número reportado de avg@3 depende de un harness concreto (remasking, umbral 0,90, temperatura 1,0); cambiar la configuración de decodificación invalida la comparación.
- El recuento de parámetros no está verificado y no debe inferirse el tamaño de pesos ni la VRAM a partir del nombre del modelo base.
- Solo 84 descargas y 0 likes en el momento de la consulta; madurez y soporte comunitario muy limitados.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/ameyades/sdar-dloop-b32-gsm8k-loop-step25
- Modelo base: https://huggingface.co/JetLM/SDAR-1.7B-Chat-b32
- Código y comparativa completa: https://github.com/drpheel/sdar_dloop
