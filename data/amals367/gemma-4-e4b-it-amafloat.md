# AmaLS367/gemma-4-E4B-it-AmaFloat

## Resumen

AmaFloat es un repositorio de pesos del modelo google/gemma-4-E4B-it empaquetados en un formato propietario de compresión sin pérdida denominado `.amaf`, desarrollado por el usuario AmaLS367. No se trata de un fine-tune ni de una cuantización: los 2130 tensores BF16 del checkpoint original se recomprimen byte a byte (32,89 % menos de espacio en disco, de 15,993 GB a 10,732 GB) mediante codificación Huffman canónica del byte alto de cada valor BF16, dejando el byte bajo en bruto.

La relevancia del proyecto es de infraestructura más que de modelado: permite reducir el uso de VRAM en inferencia manteniendo los pesos comprimidos en memoria (`--hz`) y decodificándolos dentro del kernel GEMV, con el mismo orden de evaluación FMA que el kernel BF16 plano. En una Tesla T4 esto supone 6834 MiB de VRAM frente a 9362 MiB en BF16, a cambio de un 15,4 % menos de throughput de decodificación (20,58 tok/s frente a 24,33 tok/s).

El modelo subyacente, gemma-4-E4B-it, es un modelo de generación de texto conversacional de Google; esta ficha describe el paquete AmaFloat y las características del checkpoint base que la información disponible permite verificar.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | no disponible (heredada de google/gemma-4-E4B-it; el paquete AmaFloat no la describe) |
| Parametros totales | no disponible |
| Parametros activos | no disponible |
| Longitud de contexto | no disponible |
| Tipos de cuantizacion | Ninguna: compresion sin perdida de pesos BF16 (formato `.amaf`); no es cuantizacion |
| Idiomas soportados | no disponible |
| Licencia | Apache-2.0 (con enlace a la licencia de Gemma 4 de Google) |
| Formato de pesos | `.amaf` (formato propietario AmaFloat); convertible a `.safetensors` BF16 byte a byte mediante `amafloat decompress` |

## Arquitectura y entrenamiento

El paquete no modifica la arquitectura ni el entrenamiento del modelo base: es un reempaquetado de los pesos BF16 de google/gemma-4-E4B-it. La innovación técnica reside en el códec: un valor BF16 se divide en byte alto (signo, exponente y bit superior de mantisa), con una entropía de aproximadamente 2,6 bits en redes entrenadas, y byte bajo (cola de mantisa), prácticamente uniforme. AmaFloat aplica un código Huffman canónico con longitud limitada al byte alto y almacena el byte bajo sin comprimir; la decodificación se realiza en registros dentro del GEMV, preservando el orden de evaluación FMA del kernel BF16 original.

El runtime está escrito en Rust (`amafloat-run`, `amafloat-serve`) y requiere un megakernel CUDA para GPU NVIDIA sm_75 o superior. La verificación `amafloat verify` restauró los 2130 tensores bit a bit, y la perplejidad en WikiText-2 (26,4815) coincide exactamente con la del checkpoint BF16 de referencia, con diferencia máxima de logits de 0,0000. No hay datos sobre el dataset de entrenamiento, tokens vistos ni fases de RLHF/DPO del modelo base en la información proporcionada.

## Capacidades

- Generación de texto conversacional en modo chat (`--chat`) y servidor compatible con la API de OpenAI (`amafloat-serve`).
- Inferencia con pesos comprimidos en VRAM (`--hz`) o decodificados en carga.
- Restauración exacta a `.safetensors` BF16 para usar el checkpoint en cualquier runtime (Transformers, vLLM, etc.).
- Capacidades multimodales (imagen y audio) del modelo base: no probadas en este paquete según la model card.
- Tool calling, agentes, razonamiento multi-paso y modo thinking: no disponible en la información proporcionada.
- Capacidades multilingües: no disponible.

## Casos de uso

- Inferencia en GPU con VRAM limitada: en una Tesla T4 de 16 GB, el modo `--hz` reduce el uso de 9362 MiB a 6834 MiB, lo que permite dejar más memoria libre para el KV cache o para lotes mayores en despliegues de chat.
- Despliegue de un endpoint compatible con OpenAI: `amafloat-serve` expone el modelo con la API de OpenAI, lo que facilita integrarlo en aplicaciones existentes sin cambiar el cliente.
- Servidores de bajo presupuesto o GPUs de gama consumer con CUDA sm_75 o superior: el formato reduce el espacio en disco (10,732 GB frente a 15,993 GB) y la huella de VRAM, útil en máquinas con almacenamiento o memoria ajustados.
- Archivado y distribución de checkpoints: la compresión sin pérdida del 32,89 % reduce el coste de almacenamiento y transferencia manteniendo la reproducibilidad bit a bit de los pesos.
- Evaluación comparativa de kernels: el runtime permite medir el impacto de la decodificación en registros sobre el throughput (20,58 frente a 24,33 tok/s en T4), útil para investigar técnicas de compresión en inferencia.
- Conversión a BF16 para pipelines estándar: `amafloat decompress` restaura el checkpoint original para usarlo en Transformers, vLLM u otras herramientas que no soportan `.amaf`.

## Benchmarks y rendimiento

Datos publicados en la model card (Google Colab, Tesla T4 de 15360 MiB, sm_75, driver 580.82.07, runtime CUDA de AmaFloat; batch 1, decodificación greedy, prompt por defecto, 400 tokens con `--ignore-eos`, media de tres ejecuciones):

| Metrica | BF16 `.safetensors` | `.amaf` → BF16 | `.amaf` + `--hz` |
|---|---:|---:|---:|
| Pesos en disco | 15,993 GB | 10,732 GB | 10,732 GB |
| Pesos GEMV en VRAM | 8700,0 MiB | 8700,0 MiB | 5955,4 MiB |
| VRAM total | 9362 MiB | 9362 MiB | 6834 MiB |
| Decodificacion media (tok/s) | 24,33 | 24,19 | 20,58 |
| Perplejidad WikiText-2 | 26,4815 | 26,4815 | 26,4815 |
| Diferencia maxima absoluta de logits | Referencia | 0,0000 | 0,0000 |

La perplejidad se calcula sobre los primeros 1024 tokens de `wiki.test.raw` (1023 evaluados). No se han publicado resultados de benchmarks de calidad (MMLU, HumanEval, GSM8K, etc.) en la información disponible. La model card advierte de un problema conocido: en el prompt de benchmark por defecto el runtime generó repetidamente la etiqueta `<turn|>` en los tres modos, incluido el checkpoint BF16 original, por lo que las cifras miden throughput y acuerdo con la línea base, no calidad de chat.

## Requisitos de hardware

- GPU NVIDIA con CUDA sm_75 o superior obligatoria para el megakernel CUDA; no hay soporte CPU documentado.
- VRAM estimada en T4: 9362 MiB en BF16 (sin `--hz`) y 6834 MiB con `--hz` (pesos GEMV comprimidos en VRAM).
- Las cifras de VRAM excluyen la RAM del host, donde el runtime de texto mantiene las entradas por capa.
- Cabe en GPUs consumer con 8 GB o más de VRAM en modo `--hz` según la medición en T4, aunque las cifras son específicas de esa GPU y no una predicción para otras.
- Opciones de despliegue: runtime propio `amafloat-run` (CLI de chat) y `amafloat-serve` (servidor compatible con OpenAI); también es posible descomprimir a `.safetensors` y usar vLLM, TGI, llama.cpp u Ollama si soportan el modelo base.
- Throughput medido en T4: 24,33 tok/s en BF16, 24,19 tok/s con `.amaf` decodificado en carga y 20,58 tok/s con `--hz`. Latencia no disponible.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Rendimiento | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| AmaFloat gemma-4-E4B-it | no disponible | no disponible | PPL WikiText-2 26,4815; 20,58 tok/s en T4 con `--hz` | Apache-2.0 | Hugging Face, runtime AmaFloat |
| google/gemma-4-E4B-it (BF16) | no disponible | no disponible | PPL WikiText-2 26,4815; 24,33 tok/s en T4 | Gemma 4 (enlace en la model card) | Hugging Face, Transformers y otros |
| Cuantizaciones GGUF/AWQ del modelo base | no disponible | no disponible | no disponible | dependiente del modelo base | no disponible en la informacion proporcionada |

La comparación relevante es frente al checkpoint BF16 original: mismos pesos bit a bit, 32,89 % menos de disco y 2528 MiB menos de VRAM en T4 con `--hz`, a cambio de un 15,4 % menos de throughput. No se dispone de datos de otros modelos comparables en la información proporcionada.

## Limitaciones y advertencias

- `transformers` no puede cargar `.amaf` directamente; requiere el runtime AmaFloat o descomprimir a `.safetensors`.
- Problema conocido sin resolver: en el prompt de benchmark por defecto el runtime genera repetidamente la etiqueta `<turn|>` en los tres modos, incluido el BF16 original; la causa está sin determinar.
- La referencia BF16 utilizada en los benchmarks es el propio runtime de AmaFloat, no una implementación independiente de Transformers.
- Las mediciones son de generación de texto en una Tesla T4; no son una predicción para otras GPU. Las entradas de imagen y audio no se probaron.
- El runtime de texto mantiene las entradas por capa en RAM del host; las cifras de VRAM no incluyen esa memoria.
- La licencia declarada es Apache-2.0, pero el enlace de licencia apunta a la licencia de Gemma 4 de Google; conviene verificar las condiciones reales de uso comercial del modelo base antes de producción.
- Repositorio con 0 descargas y 0 likes en el momento de la consulta; proyecto de un solo autor y sin validación externa publicada.
- Sesgos, riesgo de alucinación y limitaciones de idioma del modelo base: no disponible en la información proporcionada.

## Enlaces

- Repositorio en Hugging Face: https://huggingface.co/AmaLS367/gemma-4-E4B-it-AmaFloat
- Modelo base: https://huggingface.co/google/gemma-4-E4B-it
- Código y runtime AmaFloat: https://github.com/AmaLS367/AmaFloat
- Notebook de Colab: https://colab.research.google.com/github/AmaLS367/AmaFloat/blob/master/notebooks/amafloat_colab.ipynb
- Metodología de benchmarks: https://github.com/AmaLS367/AmaFloat/blob/master/docs/model-benchmarks.md#methodology
- Licencia de Gemma 4: https://ai.google.dev/gemma/docs/gemma_4_license
