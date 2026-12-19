# 1bit-MONSTER/qwen2.5-vl-3b-instruct-loom

## Resumen

`1bit-MONSTER/qwen2.5-vl-3b-instruct-loom` es un paquete de despliegue en formato Loom (`.loom` y `model.json`) para el checkpoint GGUF `Qwen2.5-VL-3B-Instruct-Q8_0.gguf`, generado por el usuario 1bit-MONSTER a partir de una conversión propia de los pesos originales de Qwen/Qwen2.5-VL-3B-Instruct. El modelo subyacente es un modelo multimodal de 3B parámetros de la familia Qwen2.5-VL, orientado a tareas image-text-to-text (comprensión de imágenes y texto), con torre de visión en F16 y el modelo de lenguaje cuantizado a Q8_0.

La relevancia de este repositorio no reside en una arquitectura nueva, sino en el formato de empaquetado: Loom es un runtime de inferencia para GPUs AMD (en concreto, Ryzen AI Max+ 395 "Strix Halo" con ROCm), y el autor publica mediciones comparativas frente a llama.cpp ROCm sobre el mismo GGUF y la misma máquina. El paquete incluye una escalera de cuantizaciones medida con divergencia KL frente a BF16, y selecciona Q8_0 como el quant más pequeño que supera el umbral del 95 % de coincidencia top-1 (97,21 ± 0,26 %).

El modelo base Qwen2.5-VL-3B-Instruct está publicado bajo licencia Qwen Research, restringida a uso no comercial (investigación y evaluación). Este paquete Loom no está publicado por Alibaba Cloud y modifica los pesos originales.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer multimodal (Qwen2.5-VL: modelo de lenguaje + torre de visión); detalles internos no disponibles en la información proporcionada |
| Parametros totales | 3B (según el nombre del modelo base) |
| Parametros activos | no disponible (no es MoE) |
| Longitud de contexto | no disponible en la model card (las mediciones de rendimiento cubren hasta 32k tokens de contexto) |
| Tipos de cuantizacion | Q8_0 (paquete publicado); en la escalera medida: Q6_K, Q5_K_M y Q4_K_M (no publicados); referencia BF16; torre de visión en F16 |
| Idiomas soportados | no disponible |
| Licencia | qwen-research (Qwen Research License Agreement; solo investigación y evaluación, uso comercial requiere licencia de Alibaba Cloud) |
| Formato de pesos | GGUF (Q8_0) empaquetado como programas `.loom` + `model.json` |

## Arquitectura y entrenamiento

El modelo subyacente es Qwen2.5-VL-3B-Instruct de Alibaba Cloud, un modelo multimodal de tipo image-text-to-text con un modelo de lenguaje de 3B parámetros y una torre de visión. La conversión realizada por 1bit-MONSTER pasó el modelo de lenguaje a BF16 y lo cuantizó a Q8_0, mientras que la torre de visión se mantuvo en F16. No se dispone de información sobre el número de tokens de entrenamiento, la composición del dataset ni si hubo etapas de RLHF o DPO.

La innovación destacable de este repositorio es el empaquetado Loom para GPUs AMD: el paquete contiene programas `.loom` generados con el flujo `loom-skills` y una tarjeta `model.json`, y se sirve con `loom-serve`. El autor publica una escalera de cuantizaciones medida con `llama-perplexity --kl-divergence` (fork propio de llama.cpp, solo CPU, 4 hilos, contexto 512, 16 fragmentos de 512 tokens sobre wikitext-2-raw), con regla de selección de "punto dulce": el quant más pequeño que supera el 95 % de coincidencia top-1 frente a BF16 con al menos un error estándar de margen. Q8_0 lo consigue (97,21 ± 0,26 %); Q6_K no (92,11 ± 0,42 %). La medición es solo de texto y no cubre la torre de visión.

## Capacidades

- Generación de texto y comprensión de imágenes (pipeline image-text-to-text).
- Razonamiento y respuesta a instrucciones (variante Instruct del modelo base).
- Capacidades multilingües: no disponibles en la información proporcionada.
- Soporte de tool calling y function calling: no disponible en la información proporcionada.
- Soporte de agentes y razonamiento multi-paso: no disponible en la información proporcionada.
- Modo de razonamiento explícito (thinking): no disponible en la información proporcionada.
- Servido mediante API compatible con OpenAI (`/v1/chat/completions`) a través de `loom-serve`.

## Casos de uso

- Evaluación de modelos multimodales en hardware AMD: el paquete permite servir Qwen2.5-VL-3B-Instruct en un Ryzen AI Max+ 395 con ROCm usando `loom-fetch` y `loom-serve`, sin depender de CUDA ni de GPUs NVIDIA.
- Investigación sobre cuantización: la escalera de cuantizaciones publicada (BF16, Q8_0, Q6_K, Q5_K_M, Q4_K_M con KLD y coincidencia top-1) sirve como referencia reproducible para estudiar el impacto de la cuantización en un modelo de 3B.
- Prototipado de aplicaciones de visión y texto: el modelo puede recibir imágenes y texto y generar respuestas en un endpoint compatible con OpenAI, adecuado para pruebas de concepto de descripción de imágenes o extracción de información de documentos.
- Benchmarking de runtimes de inferencia: las mediciones comparativas frente a llama.cpp ROCm (decode y prefill a distintas longitudes de contexto, hasta 32k) permiten evaluar el rendimiento relativo de Loom en Strix Halo.
- Despliegue local con múltiples flujos: el rendimiento medido con 4 streams (372,5 tok/s agregados en Loom frente a 243,3 en llama.cpp) lo hace apto para servir varias peticiones concurrentes en un equipo de escritorio con GPU integrada.
- Evaluación académica de modelos Qwen2.5-VL: al estar bajo licencia de investigación, encaja en proyectos de evaluación y estudio sin fines comerciales.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks de tareas (MMLU, HumanEval, GSM8K, etc.) en la información disponible. Sí se publican mediciones de calidad de cuantización y de rendimiento de inferencia.

Calidad de cuantización (KLD media frente a BF16 y coincidencia top-1, wikitext-2-raw, solo texto):

| Fichero | Tamano | KLD media vs BF16 | Coincidencia top-1 |
|---|---|---|---|
| BF16 (referencia) | 6,18 GB | 0,0000 | 100,00 % |
| Q8_0 (paquete publicado) | 3,29 GB | 0,0053 | 97,21 ± 0,26 % |
| Q6_K (no publicado) | 2,54 GB | 0,0454 | 92,11 ± 0,42 % |
| Q5_K_M (no publicado) | 2,22 GB | 0,0515 | 91,47 ± 0,44 % |
| Q4_K_M (no publicado) | 1,93 GB | 0,0817 | 86,79 ± 0,53 % |

Rendimiento frente a llama.cpp ROCm (medido sobre el paquete Q4_K_M anterior, no re-medido en Q8_0; misma máquina, mismo GGUF, medianas de 1 sesión):

| Metrica | llama.cpp | Loom | Margen |
|---|---|---|---|
| Decode tok/s, prompt corto | 91,3 | 102,0 | +12 % |
| Decode tok/s, contexto 2k | 76,5 | 91,6 | +20 % |
| Prefill tok/s, documento 1k | 2647,5 | 3596,6 | +36 % |
| Prefill tok/s, documento 2k | 2259,9 | 3653,3 | +62 % |
| Prefill tok/s, documento 8k | 2123,2 | 3176,8 | +50 % |
| Prefill tok/s, documento 16k | 1666,1 | 2591,6 | +56 % |
| Prefill tok/s, documento 32k | 1211,9 | 1764,4 | +46 % |
| 4 streams, decode agregado tok/s | 243,3 | 372,5 | +53 % |

## Requisitos de hardware

- VRAM estimada: el fichero Q8_0 ocupa 3,29 GB en disco; la referencia BF16 ocupa 6,18 GB. El paquete Loom usa un pool de memoria fijo (`--pool_backing=fixed`) cuyo tamaño no se detalla.
- GPU objetivo: AMD Ryzen AI Max+ 395 "Strix Halo" con ROCm (dispositivo `amdgpu://`). No se mencionan otras GPU compatibles.
- GPU de consumo NVIDIA: no disponible en la información proporcionada; el paquete está orientado a AMD.
- Opciones de despliegue: `loom-serve` (runtime Loom, instalado con `pipx install "hrx-loom[hf]==0.3.0"`); el GGUF subyacente es compatible con llama.cpp (el autor compara contra llama.cpp ROCm).
- Latencia y throughput: decode de 102,0 tok/s con prompt corto y 91,6 tok/s a 2k de contexto en Loom (medido sobre Q4_K_M); prefill de 3596,6 tok/s con documento de 1k y 1764,4 tok/s con 32k. El 86 % y el 80 % del roofline en decode (prompt corto y 2k), y entre el 41 % y el 49 % en prefill.
- Ajuste de rendimiento: `completion_spin_ns=4294967295` activa espera activa para completaciones de GPU (consume CPU mientras hay trabajo en GPU); las mediciones usan ese ajuste.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Formato / despliegue | Licencia | Notas |
|---|---|---|---|---|---|
| 1bit-MONSTER/qwen2.5-vl-3b-instruct-loom (este) | 3B | no disponible | Loom + GGUF Q8_0 | qwen-research (no comercial) | Empaquetado para AMD Strix Halo; escalera de cuantización medida |
| 1bit-MONSTER/Qwen2.5-VL-3B-Instruct-GGUF | 3B | no disponible | GGUF (BF16, Q8_0) | qwen-research | Conversión propia del autor; referencia BF16 usada en la escalera |
| Qwen/Qwen2.5-VL-3B-Instruct (upstream) | 3B | no disponible | safetensors | Qwen Research License | Pesos originales de Alibaba Cloud; base de las conversiones |
| ggml-org Q8_0 de Qwen2.5-VL-3B-Instruct | 3B | no disponible | GGUF Q8_0 | Qwen Research License | Cuantización de terceros citada en la model card (97,16 ± 0,26 % top-1 frente a su F16) |

## Limitaciones y advertencias

- Licencia restrictiva: Qwen Research License Agreement, solo para investigación y evaluación; el uso comercial requiere licencia de Alibaba Cloud.
- Los pesos están modificados respecto al lanzamiento upstream (conversión a GGUF y cuantización Q8_0); no están publicados por Alibaba Cloud.
- La medición de calidad de cuantización es solo de texto y no cubre la torre de visión.
- Las mediciones de rendimiento frente a llama.cpp se hicieron sobre el paquete Q4_K_M anterior y no se han re-medido en el paquete Q8_0 publicado.
- Las mediciones son medianas de 1 sesión, sin barrido de ajustes en ninguno de los dos motores; la build de llama.cpp ROCm no está registrada.
- El rendimiento depende de la espera activa (`completion_spin_ns`), que consume CPU mientras la GPU trabaja.
- Riesgo de alucinación y sesgos: no disponibles en la información proporcionada.
- Idiomas soportados y longitud de contexto: no disponibles en la información proporcionada.
- No se han publicado resultados de benchmarks de tareas estándar (MMLU, HumanEval, GSM8K) en la información disponible.

## Enlaces

- Repositorio Hugging Face: https://huggingface.co/1bit-MONSTER/qwen2.5-vl-3b-instruct-loom
- GGUF base: https://huggingface.co/1bit-MONSTER/Qwen2.5-VL-3B-Instruct-GGUF
- Modelo upstream: https://huggingface.co/Qwen/Qwen2.5-VL-3B-Instruct
- Loom (ROCm/hrx-system): https://github.com/ROCm/hrx-system
- Flujo loom-skills: https://github.com/loom-fun/loom-skills
- Web del ecosistema Loom: https://loom-fun.github.io/loom-dev/
