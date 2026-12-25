# Hero422/qwen3.8-27b-exl3-v3-rad

## Resumen

Hero422/qwen3.8-27b-exl3-v3-rad es un conjunto de cuantizaciones EXL3-V3 del modelo Qwen/Qwen3.8-27B, publicadas por el usuario Hero422 para el motor de inferencia radiance (fork de StillDeadcode). El repositorio no contiene un modelo entrenado desde cero, sino dieciséis contenedores `.rad` con distintos anchos de bit por tensor (de 1,50 a 7,00 bits por peso) generados mediante un esquema de trellis con codebook entero ("all-mad"), asignación por tensor basada en sensibilidad y búsqueda tipo knapsack, y ejecución de GEMM sobre cómputo entero.

Cada archivo `.rad` empaqueta el modelo completo: tronco y cabeza del LM cuantizados, la torre de visión en bf16 (27 bloques) y el drafter especulativo DFlash2, activado por defecto. La longitud de contexto declarada es de 262.144 tokens. El interés práctico está en que permite ejecutar un modelo de ~27B con visión y decodificación especulativa en tarjetas de 32 GB (hasta ~4,5 bpw con contexto completo) o en dos tarjetas con `--tp 2` para los tamaños mayores, a costa de depender de un fork específico de radiance con plugins EXL3-V3 aún no fusionados.

El repositorio es de noviembre de 2026, con 0 descargas y 3 likes en el momento de la consulta, y un tamaño total de 687,4 GB repartido entre las dieciséis variantes `vram/` y las dieciséis `host-emb/`.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer (arquitectura `qwen35_exl3` en radiance); cuantización EXL3-V3 con trellis y codebook entero por tensor; torre de visión de 27 bloques en bf16; drafter especulativo DFlash2 |
| Parametros totales | 26.895.998.464 (recuento de parámetros del LM según el desafío de cuantización; no incluye torre de visión ni drafter) |
| Parametros activos | no disponible (no se indica que sea MoE) |
| Longitud de contexto | 262.144 tokens |
| Tipos de cuantizacion | EXL3-V3 trellis con asignación por tensor, 16 tamaños entre 1,50 y 7,00 bpw (1.50, 1.75, 2.00, 2.50, 2.75, 3.00, 3.25, 3.50, 3.75, 4.00, 4.50, 5.00, 5.50, 6.00, 6.50, 7.00 bpw); variantes `host-emb/` con tabla de embeddings en bf16 |
| Idiomas soportados | no disponible |
| Licencia | apache-2.0 |
| Formato de pesos | `.rad` (contenedor único del motor radiance); requiere radiance 2.1.0 más los plugins EXL3-V3 (PR #401, rama `qc-exl3-v3`) |

## Arquitectura y entrenamiento

El modelo base es Qwen/Qwen3.8-27B, un transformer de aproximadamente 26,9 mil millones de parámetros con torre de visión integrada. Sobre ese checkpoint, el autor ha aplicado un proceso de cuantización post-entrenamiento propio: cada tensor recibe su propio ancho de bits, calculado mediante un ajuste de sensibilidad, una selección exacta tipo knapsack y una búsqueda en streaming. Los pesos se codifican como códigos trellis EXL3 con un único codebook entero ("mad"), y las multiplicaciones matriciales se ejecutan sobre cómputo entero mediante los kernels `exl3i` del fork de radiance.

No se documenta en la información disponible ningún entrenamiento adicional, ajuste por RLHF/DPO ni composición de dataset de preentrenamiento. El dataset citado, StillDeadcode/qwen3.8-27b-quant-challenge, se emplea como corpus de evaluación de la cuantización (596 documentos, 1,69 millones de tokens, 1,17 millones de posiciones puntuadas, con KV en bf16 y contexto de 262k), no como datos de entrenamiento. La innovación técnica destacable es doble: el empaquetado de visión y drafter DFlash2 dentro del mismo contenedor `.rad`, y la decodificación especulativa activada por defecto (`--num-speculative-tokens 0` la desactiva).

## Capacidades

- Generación de texto y razonamiento heredados del modelo base Qwen3.8-27B (no se detallan capacidades específicas en la model card).
- Procesamiento de imágenes en peticiones de chat gracias a la torre de visión de 27 bloques en bf16 incluida en cada archivo.
- Decodificación especulativa con el drafter DFlash2, activo por defecto, para reducir latencia de generación.
- Contexto largo de hasta 262.144 tokens con caché KV en bf16.
- Ejecución con tensor parallelism (`--tp 2`) para los tamaños de 4,50 a 7,00 bpw.
- Variante `host-emb/` con tabla de embeddings en bf16 (248.320 × 5.120, 2,37 GiB) para mayor fidelidad en la entrada.
- Soporte de tool calling, agentes, modo thinking o capacidades multilingües: no disponible en la información proporcionada (dependen del modelo base, no documentado aquí).

## Casos de uso

- Despliegue de un modelo de ~27B con visión en una única GPU de 32 GB: usar la variante de 4,00 bpw (14,93 GiB en `vram/`, 12,03 GiB en `host-emb/`) permite cargar pesos y caché KV en contexto moderado, con la torre de visión incluida, sin necesidad de infraestructura multi-GPU.
- Procesamiento de documentos largos con imágenes: el contexto de 262.144 tokens y la torre de visión permiten analizar informes extensos con figuras o capturas en una sola pasada, útil para extracción de datos y resumen.
- Evaluación comparativa de esquemas de cuantización: el repositorio ofrece 16 puntos de bpw con KLD y top-1 medidos sobre el mismo corpus público, lo que lo convierte en un banco de pruebas para estudiar la curva calidad/tamaño de EXL3-V3 frente a otros formatos.
- Servicio de chat multimodal de baja latencia: el drafter DFlash2 activado por defecto acelera la generación en cargas interactivas; se puede desactivar con `--num-speculative-tokens 0` si se prioriza memoria o determinismo.
- Investigación en kernels de cómputo entero: los plugins `exl3i` y `exl3import` del fork de radiance permiten reproducir y extender el pipeline de cuantización sobre el dataset del desafío.
- Inferencia en dos GPU de 32 GB para máxima fidelidad: las variantes de 5,50 a 7,00 bpw con `--tp 2` alcanzan top-1 de 98,8% a 99,2% frente al modelo bf16, adecuadas cuando la calidad prima sobre el coste de hardware.
- Integración en pipelines de investigación con requisitos de reproducibilidad: los archivos `host-emb/` son byte-idénticos a sus gemelos `vram/` salvo `token_embd.weight`, lo que facilita aislar el efecto de la tabla de embeddings en experimentos controlados.

## Benchmarks y rendimiento

Los datos publicados son métricas de fidelidad de la cuantización frente al modelo bf16 sobre el corpus público del desafío (596 documentos, 1,69M tokens, 1,17M posiciones puntuadas, KV bf16, contexto 262k). No se han publicado resultados de benchmarks estándar (MMLU, HumanEval, GSM8K) en la información disponible.

| bpw | GiB (`vram/`) | KLD público | Top-1 público |
|---|---|---|---|
| 1,50 | 7,10 | 0,227 | 83,2% |
| 1,75 | 7,88 | 0,129 | 87,0% |
| 2,00 | 8,67 | 0,0932 | 89,5% |
| 2,50 | 10,23 | 0,0417 | 92,9% |
| 2,75 | 11,00 | 0,0310 | 93,9% |
| 3,00 | 11,80 | 0,0215 | 94,9% |
| 3,25 | 12,58 | 0,0151 | 95,8% |
| 3,50 | 13,36 | 0,0115 | 96,4% |
| 3,75 | 14,15 | 0,00856 | 96,9% |
| 4,00 | 14,93 | 0,00640 | 97,3% |
| 4,50 | 16,49 | 0,00374 | 98,0% |
| 5,00 | 18,06 | 0,00225 | 98,5% |
| 5,50 | 19,63 | 0,00143 | 98,8% |
| 6,00 | 21,19 | 0,00106 | 99,0% |
| 6,50 | 22,75 | 0,000828 | 99,2% |
| 7,00 | 24,31 | 0,000780 | 99,2% |

Notas del autor: los archivos de 4,50 a 7,00 bpw se puntuaron con tensor parallelism 2 porque la caché KV de una sola tarjeta no admite las trazas de 245k tokens junto a los pesos; el autor afirma que TP2 es el mismo modelo dentro del redondeo bf16 (≤ 1e-4 nats absolutos en las medias del corpus). Las variantes de 1,50 y 1,75 bpw se describen como puntos de investigación, no como tamaños prácticos. Los valores de bpw no incluyen la torre de visión ni el drafter (2,58 GB adicionales en la columna GiB). Las puntuaciones oficiales del tablero sobre el corpus privado no estaban disponibles en el momento de la publicación.

## Requisitos de hardware

- VRAM para inferencia: entre 7,10 GiB (1,50 bpw) y 24,31 GiB (7,00 bpw) en la carpeta `vram/`; entre 4,48 y 20,88 GiB en `host-emb/`. Añadir la caché KV en bf16 para el contexto deseado.
- Una GPU de 32 GB admite archivos de hasta ~7 bpw con contexto moderado; con contexto de 262k completos, hasta ~4,5 bpw en una sola tarjeta.
- Los tamaños de 5,50 a 7,00 bpw con contexto largo requieren dos tarjetas de 32 GB con `--tp 2`.
- GPU recomendadas: no se especifican modelos concretos; el autor cita tarjetas de 32 GB (por ejemplo, clase RTX 5090 o A100/H100 de 32 GB o más) sin confirmar compatibilidad con hardware consumer concreto.
- Opciones de despliegue: exclusivamente el motor radiance 2.1.0 con los plugins EXL3-V3 del fork de StillDeadcode (rama `qc-exl3-v3`, PR #401). No hay soporte documentado para vLLM, llama.cpp, Ollama ni TGI, ya que el formato `.rad` es propietario de radiance.
- Ajustes recomendados: `--kv-cache-dtype bf16`, `--max-model-len 262144`, `--max-num-batched-tokens` de al menos 2048 para los chunks de prefill, y `--num-speculative-tokens 0` para desactivar el drafter.
- Latencia y throughput: no disponible; no se publican cifras de tokens por segundo.

## Comparativa con modelos similares

No se dispone de datos de otros modelos comparables en la información proporcionada. La comparación natural sería con cuantizaciones del mismo Qwen/Qwen3.8-27B en formatos estándar (GGUF, EXL2, AWQ, GPTQ), pero no hay cifras de esos formatos en la documentación disponible para contrastar KLD o top-1.

| Aspecto | Este repositorio (EXL3-V3) | Alternativas estándar del mismo base |
|---|---|---|
| Parámetros | 26,9B (LM) | 26,9B (mismo base) |
| Contexto | 262.144 tokens | no disponible |
| Rango de cuantización | 1,50–7,00 bpw, 16 tamaños | no disponible |
| Visión y drafter incluidos | Sí, en el mismo `.rad` | no disponible |
| Licencia | Apache-2.0 | no disponible |
| Motor de ejecución | radiance 2.1.0 + fork EXL3-V3 | no disponible |

## Limitaciones y advertencias

- Dependencia de un fork no fusionado: requiere radiance 2.1.0 más los plugins EXL3-V3 (PR #401, rama `qc-exl3-v3`); hasta que el PR se integre, hay que compilar desde la rama. Los formatos EXL3-V1/V2 usan plugins antiguos y no son intercambiables.
- Formato propietario `.rad`: no hay compatibilidad documentada con vLLM, llama.cpp, Ollama, TGI ni con safetensors/GGUF estándar, lo que limita la portabilidad.
- Las métricas publicadas (KLD y top-1) son una lectura propia del autor sobre el corpus público del desafío, no puntuaciones oficiales del tablero; las oficiales sobre el corpus privado no estaban disponibles.
- Los tamaños de 1,50 y 1,75 bpw se declaran puntos de investigación, no aptos para uso práctico (top-1 de 83,2% y 87,0%).
- Las variantes de 4,50 a 7,00 bpw se evaluaron con TP2; su comportamiento en una sola tarjeta con contexto largo no está documentado.
- La tabla de embeddings cuantizada en `vram/` introduce pérdida adicional frente a `host-emb/`, que usa bf16; la diferencia de calidad exacta no se cuantifica.
- Sesgos conocidos, riesgo de alucinación y limitaciones idiomáticas: no disponible en la información proporcionada (heredados del modelo base, no documentados aquí).
- Licencia Apache-2.0 en el repositorio de cuantización; conviene verificar que la licencia del modelo base Qwen/Qwen3.8-27B sea compatible para el uso comercial previsto.
- El repositorio ocupa 687,4 GB en total; descargar solo el archivo necesario con `hf download` y el patrón de ruta concreto.
- Repositorio con 0 descargas y 3 likes en el momento de la consulta: sin validación comunitaria extensa.

## Enlaces

- Repositorio en Hugging Face: https://huggingface.co/Hero422/qwen3.8-27b-exl3-v3-rad
- Modelo base: https://huggingface.co/Qwen/Qwen3.8-27B
- Dataset del desafío de cuantización: https://huggingface.co/datasets/StillDeadcode/qwen3.8-27b-quant-challenge
- Motor radiance (fork de StillDeadcode): https://codeberg.org/StillDeadcode/radiance
- Pull request con los plugins EXL3-V3: https://codeberg.org/StillDeadcode/radiance/pulls/401
