# Alniyat5f/WuQi-V4-Onyx-35B-A3B-GGUF

## Resumen

WuQi-V4-Onyx-35B-A3B es un modelo de lenguaje de tipo Mixture-of-Experts (MoE) con unos 35.000 millones de parámetros totales y unos 3.000 millones activos, según la nomenclatura del propio identificador, desarrollado por el proyecto WuQi (Alniyat5f). Se obtiene mediante post-entrenamiento sobre el modelo base Qwen4-35B-A3B y está orientado a tareas agénticas y de razonamiento de cadena larga, con capacidad multimodal de entrada de imagen y texto.

El repositorio publicado contiene únicamente pesos cuantizados en formato GGUF, junto con un proyector multimodal (mmproj) y modelos de decodificación especulativa MTP (multi-token prediction). El autor declara que es compatible con diferentes frameworks de inferencia y que su licencia es Apache 2.0.

Su relevancia actual radica en la eficiencia en el consumo de tokens en tareas agénticas: el autor reporta una puntuación del 98,2 % en el conjunto largo DSH-A-Bench-Extend frente al 65,6 % del modelo base, con un número de tokens generados notablemente inferior al de alternativas de mayor tamaño como DeepSeek V4.1-1214 o Kimi K3.2.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | MoE derivada de Qwen4-35B-A3B (transformador, según el identificador) |
| Parametros totales | 35.000 millones (aproximado, según el nombre del modelo) |
| Parametros activos | 3.000 millones (aproximado, según el nombre del modelo) |
| Longitud de contexto | no disponible |
| Tipos de cuantizacion | F16, Q4_K_M, IQ4_XS; Q4_0 para el draft MTP |
| Idiomas soportados | chino (zh) |
| Licencia | Apache 2.0 |
| Formato de pesos | GGUF (safetensors no disponible) |

## Arquitectura y entrenamiento

Se trata de un modelo MoE de unos 35.000 millones de parámetros totales y unos 3.000 millones activos por token, obtenido por ajuste fino (finetune) del modelo base Qwen4-35B-A3B, según los metadatos de la model card. La información disponible no detalla la composición del dataset de entrenamiento, el volumen de tokens vistos ni si se emplearon técnicas de RLHF o DPO.

El autor incluye una innovación destacable en el empaquetado: además del modelo principal en GGUF, se distribuyen tensores MTP (multi-token prediction) para decodificación especulativa, con un draft en F16 de 3,76 GB y otro en Q4_0 de 1,20 GB, lo que permite acelerar la generación mediante esa técnica. El repositorio incluye igualmente el proyector multimodal mmproj-WuQi-V4-Onyx-F16 (0,90 GB) para compresión de imagen y vídeo. La model card advierte de que los resultados de evaluación corresponden a los pesos en precisión original y no representan necesariamente el comportamiento de las versiones cuantizadas.

## Capacidades

- Generación de texto y razonamiento orientado a tareas agénticas, con cadena de pensamiento (etiquetas think) objeto de medición específica en los benchmarks del autor.
- Entrada multimodal de imagen y texto (pipeline image-text-to-text) mediante el proyector mmproj.
- Ejecución de tareas agénticas de cadena corta y cadena larga, con estabilidad reportada en tareas extendidas (DSH-A-Bench-Extend).
- Compatibilidad con frameworks de inferencia de la familia GGUF y decodificación especulativa mediante los tensores MTP incluidos.
- Idiomas: únicamente chino (zh) según los metadatos.
- Evaluación de código declarada en los metadatos (métrica code_eval), aunque sin resultados publicados en la información disponible.
- Soporte de tool calling y function calling: no disponible en la información proporcionada.

## Casos de uso

- Automatización de agentes en tareas ejecutivas de larga duración: el modelo está entrenado para mantener el rendimiento en cadenas extensas, donde el modelo base cae al 65,6 %, por lo que encaja en flujos autónomos de varios pasos.
- Orquestación de procesos con control de coste por token: la eficiencia declarada (736.481 tokens en 45 turnos del benchmark extendido frente a 3.308.839 de Kimi K3.2) lo hace adecuado para despliegues donde la factura de tokens es un criterio de diseño.
- Sistemas de razonamiento con presupuesto de cómputo: la decodificación especulativa mediante los drafts MTP incluidos permite reducir latencia en entornos con GPU de consumo, lo que es útil en copilotos y asistentes interactivos.
- Procesamiento de documentos escaneados en chino: la entrada de imagen y texto con mmproj permite extraer información de capturas, formularios o páginas escaneadas en flujos de extracción documental.
- Despliegue en servidores modestos con cuantizaciones de 4 bits: la variante IQ4_XS (30,97 GB) o Q4_K_M (36,08 GB) permite ejecutar un MoE de 35.000 millones en GPUs únicas de 40–80 GB, útil en entornos on-premise con hardware limitado.
- Prototipado e investigación de agentes: el empaquetado en GGUF con configuración de draft MTP hace que sea posible reproducir y comparar configuraciones de decodificación especulativa en pipelines de I+D.

## Benchmarks y rendimiento

Los únicos datos publicados en la información disponible son los del benchmark propietario DSH-A-Bench, evaluado por el autor con tres repeticiones por pregunta y puntuación esperada (las rondas con tiempo agotado cuentan 0).

| Modelo | DSH-A-Bench-Basic (72 turnos) | DSH-A-Bench-Extend (45 turnos) | Extend best-of-3 | Tokens totales Basic | Tokens totales Extend |
|---|---|---|---|---|---|
| Qwen4 Base | 100,0 % (7200/7200) | 65,6 % (2950/4500) | 73,3 % | 417.648 | 1.134.377 |
| WuQi-V4-Onyx | 100,0 % (7200/7200) | 98,2 % (4420/4500) | 100,0 % | 145.905 | 736.481 |
| DeepSeek V4.1-1214 | 100,0 % (7200/7200) | 100,0 % (4500/4500) | 100,0 % | 242.694 | 1.777.019 |
| Kimi K3.2 | 100,0 % (7200/7200) | 100,0 % (4500/4500) | 100,0 % | 474.190 | 3.308.839 |

| Métrica de tokens (Extend, 45 turnos) | Qwen4 Base | WuQi-V4-Onyx | DeepSeek V4.1-1214 | Kimi K3.2 |
|---|---|---|---|---|
| Tokens de razonamiento (think) | 839.371 | 387.301 | 1.112.727 | 1.836.740 |
| Tokens de salida | 295.006 | 349.180 | 664.292 | 1.472.099 |
| Total (think + salida) | 1.134.377 | 736.481 | 1.777.019 | 3.308.839 |

No se han publicado resultados de benchmarks estándar (MMLU, HumanEval, GSM8K) en la información disponible.

## Requisitos de hardware

- VRAM estimada para inferencia en Q4_K_M (36,08 GB de pesos): aproximadamente 40–48 GB en función de la longitud de contexto y el tamaño de la caché KV; en IQ4_XS (30,97 GB), alrededor de 36–44 GB.
- En F16 (112,81 GB) requiere al menos dos GPUs de 80 GB (por ejemplo, 2× H100 o 2× A100 80 GB) o una H200/B200 de 141 GB.
- Con Q4_K_M o IQ4_XS cabe en una A100 80 GB, H100 80 GB, RTX 6000 Ada (48 GB) o en GPUs de 48 GB consumidoras de la gama profesional; en RTX 4090 (24 GB) no cabe en una sola unidad y requeriría descarga parcial a RAM o un packing de contexto reducido.
- Los drafts MTP (1,20 GB en Q4_0 o 3,76 GB en F16) y el mmproj (0,90 GB) añaden unas pocas decenas de GB adicionales solo si se activan decodificación especulativa y visión.
- Opciones de despliegue: llama.cpp y servidores compatibles con GGUF (por ejemplo, llama.cpp server u Ollama) son los caminos naturales al ser un repositorio GGUF; vLLM o TGI no disponen de soporte documentado en la información proporcionada.
- Latencia y throughput estimados: no disponibles; el autor solo reporta el número de tokens generados por benchmark, no medidas de velocidad en tokens por segundo.

## Comparativa con modelos similares

| Modelo | Parámetros | Contexto | Rendimiento en DSH-A-Bench-Extend | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| WuQi-V4-Onyx | 35B totales / 3B activos (MoE) | no disponible | 98,2 % (esperado), 100 % best-of-3 | Apache 2.0 | GGUF en Hugging Face, 0 descargas |
| Qwen4 Base (35B-A3B) | 35B totales / 3B activos (MoE) | no disponible | 65,6 % (esperado), 73,3 % best-of-3 | no disponible en la información | no disponible en la información |
| DeepSeek V4.1-1214 | no disponible | no disponible | 100,0 % | no disponible en la información | no disponible en la información |
| Kimi K3.2 | no disponible | no disponible | 100,0 % | no disponible en la información | no disponible en la información |

Contexto de la comparativa: el modelo base Qwen4 está a menor puntuación en tareas largas (65,6 %), mientras que DeepSeek V4.1-1214 y Kimi K3.2 alcanzan el 100 % pero con mayor consumo de tokens: 1,78 M y 3,31 M respectivamente frente a 736.481 de WuQi-V4-Onyx. Por tanto, WuQi-V4-Onyx destaca por la relación entre rendimiento y eficiencia en tokens, no por superar el techo de puntuación de sus competidores.

## Limitaciones y advertencias

- Repositorio con 0 descargas y 0 likes en el momento de la consulta: no hay evidencia de uso independiente ni validación externa de las cifras reportadas.
- Los benchmarks (DSH-A-Bench Basic/Extend) son propietarios y autoevaluados por el autor; no hay comparativa con benchmarks estándar (MMLU, HumanEval, GSM8K, etc.).
- La única cuantización publicada es GGUF; no hay safetensors del modelo original, lo que impide validar el comportamiento en F16 fuera de la variante GGUF.
- Captura metodológica: solo se comparan tres métricas de agente y comportamiento en un único tipo de tarea de agente; no se evalúan vision, código en producción, alucinación ni sesgos en la model card.
- La model card advierte explícitamente de que la cuantización introduce pérdida de precisión numérica y que los resultados de precisión original no representan el comportamiento de las versiones cuantizadas.
- Idioma declarado: únicamente chino (zh). No hay soporte documentado de castellano ni de otros idiomas, lo que limita su uso fuera de contextos en chino.
- Longitud de contexto, número de parámetros exactos, detalles del dataset de entrenamiento y proceso de alineamiento (RLHF/DPO) no están disponibles.
- La cuantización Q4_K_M ocupa 36,08 GB, por lo que no cabe en GPUs consumidoras de 24 GB como la RTX 4090 sin offloading a RAM.
- La licencia Apache 2.0 permite uso comercial, pero se debe verificar la licencia del modelo base Qwen4-35B-A3B, no indicada en la información disponible.

## Enlaces

- Repositorio Hugging Face: https://huggingface.co/Alniyat5f/WuQi-V4-Onyx-35B-A3B-GGUF
- Modelo base (original): https://huggingface.co/Alniyat5f/WuQi-V4-Onyx-35B-A3B
- Ficheros citados en la model card: WuQi-V4-Onyx-F16.gguf, WuQi-V4-Onyx-Q4_K_M.gguf, WuQi-V4-Onyx-IQ4_XS.gguf, mmproj-WuQi-V4-Onyx-F16.gguf, mtp-WuQi-V4-Onyx-F16.gguf, mtp-WuQi-V4-Onyx-Q4_0.gguf
- Imagen de la model card: WuQi-V4-Onyx-ModelCard.png (mismo repositorio)
- Papers, blogs, demos y repositorios adicionales: no disponibles en la información proporcionada
