# 1bit-MONSTER/Zamba-7B-v1-GGUF

## Resumen

Zamba-7B-v1 es un modelo de lenguaje de 7.232 millones de parámetros desarrollado por Zyphra, construido sobre una arquitectura híbrida que combina capas de espacio de estados (Mamba/SSM) con un único bloque de atención compartido. Esta ficha describe la conversión a formato GGUF publicada por 1bit-MONSTER, que permite ejecutar el modelo en el motor propietario de ese proyecto (llama.cpp fork) sobre GPUs HRX y otros backends compatibles con GGUF.

La relevancia de esta publicación es doble. Por un lado, ofrece una ruta de inferencia cuantizada para un modelo que, por su arquitectura híbrida, no estaba soportado de forma nativa en las herramientas estándar de llama.cpp. Por otro, documenta una serie de trampas de conversión específicas de la arquitectura (bloque de atención compartido, intercalado de `in_proj`, `ssm_n_group`, token `[PAD]` extra) y una corrección de un bug en `LlamaHfVocab` que afectaba al orden de los merges BPE en modelos con solo `tokenizer.json`.

El repositorio incluye pesos en cuantización Q8_0 y una variante Q6_K recomendada, con mediciones de divergencia KL frente a BF16. La licencia es Apache 2.0, heredada del modelo base, y el modelo está pensado para despliegue en entornos con GPUs integradas de gran ancho de banda (Strix Halo) o GPUs dedicadas con soporte del motor 1bit.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Híbrida Mamba/SSM + un único bloque de atención compartido (Zamba v1) |
| Parametros totales | 7.232.490.496 |
| Parametros activos | no disponible (no es MoE) |
| Longitud de contexto | no disponible |
| Tipos de cuantizacion | Q8_0, Q6_K (recomendada); 167 tensores de la ruta recurrente se mantienen en q8_0 dentro del fichero Q6_K |
| Idiomas soportados | no disponible |
| Licencia | Apache 2.0 |
| Formato de pesos | GGUF (safetensors en el modelo base) |

## Arquitectura y entrenamiento

El modelo base Zamba-7B-v1 de Zyphra emplea una arquitectura híbrida: la mayor parte de las capas son de tipo Mamba (espacio de estados), intercaladas con un único bloque de atención que se comparte entre capas. En el checkpoint original los pesos del bloque de atención compartido se almacenan una sola vez, no duplicados por capa; duplicarlos inflaría el recuento de parámetros en aproximadamente 4.600 millones. La conversión a GGUF requirió además gestionar el intercalado de filas `[x, gate]` en `in_proj`, mantener `ssm_n_group` a 0 para no inflar el estado convolucional y limitar el token `[PAD]` del tokenizer al tamaño real del vocabulario (32001 entradas frente al vocabulario efectivo).

La model card de la conversión no detalla el número de tokens de entrenamiento ni la composición del dataset del modelo base; esa información corresponde a la model card original de Zyphra, no incluida aquí. Sí se documenta el proceso de cuantización: descarga de los pesos originales en la revisión `b8c9e7ede2f6`, conversión a BF16 GGUF con el conversor del fork, y cuantización de cada fichero a partir de ese BF16. La evaluación se realizó con `llama-perplexity --kl-divergence` frente a los logits del BF16 sobre 16 ventanas de 512 tokens de wikitext-2 (32 ventanas en los casos marcados), con matriz de importancia (`-imx`) calculada sobre un conjunto de calibración disjunto del texto de evaluación.

## Capacidades

- Generación de texto autoregresiva en formato GGUF, ejecutable con el motor 1bit (llama.cpp fork) y potencialmente con otras implementaciones compatibles con GGUF que soporten la arquitectura Zamba.
- Razonamiento y generación de código: capacidades heredadas del modelo base Zamba-7B-v1, no verificadas de forma independiente en esta conversión.
- Soporte de tool calling / function calling: no disponible en la información proporcionada.
- Soporte de agentes y razonamiento multi-paso: no disponible en la información proporcionada.
- Capacidades multilingües: no disponible en la información proporcionada; la model card no lista idiomas.
- Capacidad especial: arquitectura híbrida SSM/atención que reduce el coste de atención en contextos largos, aunque el contexto máximo no se especifica en esta ficha.
- Validación de fidelidad: 96/96 coincidencia de tokens en modo teacher-forced frente a transformers en FP32 sobre CPU.

## Casos de uso

- Despliegue en GPUs integradas de gran ancho de banda: el modelo Q8_0 se ha validado en AMD Ryzen AI Max+ 395 (Radeon 8060S, Strix Halo) con 289 tok/s de prefill y 14 tok/s de decodificación, lo que lo hace viable para asistentes locales en equipos sin GPU dedicada.
- Sustitución de modelos densos de 7B en pipelines existentes con llama.cpp: al ser GGUF y Apache 2.0, puede integrarse en herramientas que ya consumen GGUF, siempre que el runtime soporte la arquitectura Zamba.
- Experimentación con arquitecturas híbridas SSM/atención: útil para investigadores que quieran comparar el comportamiento de un modelo Mamba híbrido frente a transformers densos de tamaño similar en tareas de generación.
- Evaluación de cuantizaciones: el repositorio publica métricas de KLD y coincidencia top-1 frente a BF16, lo que permite elegir entre Q6_K (KLD 0.002685, top-1 97,16 %) y Q8_0 (KLD 0.000962, top-1 97,97 %) según el presupuesto de memoria.
- Generación de texto en entornos con requisitos de licencia permisiva: Apache 2.0 permite uso comercial sin restricciones adicionales, sujeto a las obligaciones de atribución.
- Pruebas de integración de tokenizers BPE con solo `tokenizer.json`: la corrección de `LlamaHfVocab` documentada en la model card sirve como referencia para validar conversiones de modelos SentencePiece BPE.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks estándar (MMLU, HumanEval, GSM8K) en la información disponible. La model card sí incluye métricas de cuantización y de rendimiento en hardware concreto:

| Metrica | Q6_K | Q8_0 |
|---|---|---|
| Tamano del fichero | 6943 MiB | 7484 MiB |
| KLD media vs BF16 | 0.002685 | 0.000962 |
| Coincidencia top-1 | 97,16 % | 97,97 % |
| Prefill pp512 (Strix Halo, HRX) | 305 ± 52 tok/s | 289 ± 22 tok/s |
| Decodificacion tg128 (Strix Halo, HRX) | 16,2 ± 0,04 tok/s | 14 ± 0,2 tok/s |

Mediciones de 2026-11-28 sobre AMD Ryzen AI Max+ 395 (Radeon 8060S) con llama.cpp del payload de 1bit OS (build `5776842df`, `--device HRX0 -ngl 99`), `llama-bench -p 512 -n 128 -r 3`, una ventana en una máquina compartida. En 2026-09, con el backend Vulkan del motor (ya retirado), el Q8_0 daba 266 tok/s de prefill y 8,9 tok/s de decodificación. La model card señala que la decodificación es más lenta que en un transformer denso de tamaño comparable porque el escaneo SSM de Zamba v1 no ha recibido la misma optimización que su hermano Zamba2.

## Requisitos de hardware

- VRAM estimada: aproximadamente 7,5 GB para Q8_0 y 6,9 GB para Q6_K, más overhead del runtime y de la caché KV.
- GPU recomendadas: AMD Ryzen AI Max+ 395 (Radeon 8060S) validada; GPUs HRX soportadas por el motor 1bit; otras GPUs compatibles con llama.cpp que soporten la arquitectura Zamba.
- Cabe en GPU consumer: sí, en GPUs con 8 GB o más de VRAM para Q6_K y Q8_0, siempre que el runtime soporte la arquitectura.
- Opciones de despliegue: motor 1bit (`1bit serve -m Zamba-7B-v1-Q8_0.gguf --device hrx`), llama.cpp fork del proyecto; otras implementaciones GGUF no verificadas.
- Latencia y throughput: prefill 289-305 tok/s y decodificación 14-16,2 tok/s en Strix Halo según cuantización; sin datos para A100, H100 o RTX 4090.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Arquitectura | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| Zamba-7B-v1 (este GGUF) | 7,23B | no disponible | Híbrida Mamba/atención | Apache 2.0 | GGUF en HF |
| Zamba2 (familia Zyphra) | no disponible | no disponible | Híbrida Mamba2/atención | no disponible | referenciado en la colección 1bit-MONSTER |
| Transformers densos de ~7B | ~7B | variable | Transformer denso | variable | amplia |

La model card menciona explícitamente a Zamba2 como hermano de arquitectura con mejor optimización del escaneo SSM en Vulkan, pero no proporciona cifras comparativas de parámetros ni de contexto. No se dispone de datos de benchmarks que permitan una comparación cuantitativa con alternativas.

## Limitaciones y advertencias

- La model card no documenta sesgos conocidos del modelo base; deben consultarse en la card original de Zyphra/Zamba-7B-v1.
- Riesgo de alucinación inherente a modelos de 7B; no se han publicado evaluaciones de fidelidad factual en esta conversión.
- Longitud de contexto e idiomas soportados no disponibles en la información proporcionada.
- La decodificación es más lenta que en transformers densos de tamaño comparable en el hardware probado (14-16 tok/s), lo que limita su uso en aplicaciones interactivas de baja latencia.
- Los GGUFs convertidos antes de la corrección de `LlamaHfVocab` necesitan reconversión; los ficheros de este repositorio ya incorporan la corrección.
- El soporte de la arquitectura depende del runtime: solo se ha validado con el motor 1bit; otros runtimes GGUF pueden no cargar el modelo.
- Licencia Apache 2.0 permite uso comercial, pero exige mantener la atribución a Zyphra y al proyecto de conversión.
- El repositorio tiene 603 descargas y 0 likes en el momento de la consulta, lo que indica una validación comunitaria limitada.

## Enlaces

- Repositorio GGUF: https://huggingface.co/1bit-MONSTER/Zamba-7B-v1-GGUF
- Modelo base: https://huggingface.co/Zyphra/Zamba-7B-v1
- Motor 1bit: https://github.com/1bit-MONSTER/engine
- Colección de familias 1bit-MONSTER: https://huggingface.co/1bit-MONSTER#families
- Punto de entrada 1bit-MONSTER: https://huggingface.co/1bit-MONSTER#start-here
