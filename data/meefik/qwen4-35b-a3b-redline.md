# meefik/Qwen4-35B-A3B-redline

## Resumen

Qwen4-35B-A3B-redline es una cuantización y reempaquetado del modelo Qwen4-35B-A3B de Qwen (Alibaba) realizada por el desarrollador meefik para su motor de inferencia redline, diseñado específicamente para una única tarjeta AMD Radeon AI PRO R9700 de 32 GB (arquitectura RDNA4, ROCm). El modelo resuelve el problema de ejecutar un modelo MoE de 35.000 millones de parámetros (con aproximadamente 3.000 millones activos, según la nomenclatura A3B) con una ventana de contexto de hasta 1.048.576 tokens en hardware de consumo profesional AMD, algo que los formatos de cuantización habituales (GGUF, AWQ, GPTQ estándar) no cubren de forma nativa para ROCm en RDNA4.

La relevancia de esta ficha radica en que no se trata de un lanzamiento oficial de Qwen, sino de una versión altamente especializada: los archivos `.red` solo cargan en redline y no son compatibles con Transformers, vLLM ni llama.cpp. El modelo conserva la modalidad image-text-to-text (incluye una torre de visión cuantizada en 8 bits), soporta decodificación especulativa mediante un drafter derivado de incoai/Qwen4-35B-A3B-DFlash2 y mantiene una licencia Apache-2.0 tanto del modelo original como de la versión cuantizada.

Se trata, por tanto, de una opción muy concreta para desarrolladores con hardware AMD RDNA4 que quieran desplegar un modelo multimodal de contexto masivo con un motor de inferencia propio, no de una alternativa generalista para entornos NVIDIA o CPU.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer con mezcla de expertos (MoE), inferida del nombre Qwen4-35B-A3B; el resto de detalles arquitectónicos no disponible |
| Parametros totales | 35.000 millones (según nomenclatura 35B) |
| Parametros activos | 3.000 millones (según nomenclatura A3B) |
| Longitud de contexto | Hasta 1.048.576 tokens (512k tokens por defecto en el pool KV) |
| Tipos de cuantizacion | Mixta: expertos enrutados en 4 bits con codebook trellis y calibración GPTQ; proyecciones densas, output head y embedding en 6 bits; matrices pequeñas, tabla n-gram y drafter en 8 bits; torre de visión en 8 bits; media de 4,23 bits por peso |
| Idiomas soportados | No disponible en la información proporcionada |
| Licencia | Apache-2.0 |
| Formato de pesos | Archivos propietarios `.red` (solo compatibles con el motor redline) |

## Arquitectura y entrenamiento

La model card indica que el modelo base es Qwen4-35B-A3B, un modelo de mezcla de expertos con 35.000 millones de parámetros totales y aproximadamente 3.000 millones activos, y que la versión redline cuantiza los expertos enrutados en 4 bits mediante codificación trellis con calibración GPTQ, las proyecciones densas, la output head y los embeddings en 6 bits, y las matrices pequeñas, la tabla n-gram y el drafter en 8 bits. Algunos tensores fueron rotados, concatenados o rellenados (padded) para adaptarse a los kernels del motor, y el tokenizer está empaquetado dentro de `core.red`. No se proporcionan detalles sobre el dataset de entrenamiento original ni sobre si hubo RLHF, DPO u otros métodos de alineación.

Una innovación destacable de este reempaquetado es la integración de una tabla n-gram (`ngram.red`, 21,1 GB) que se lee de disco y RAM y que es obligatoria para el funcionamiento, más un drafter de decodificación especulativa (`drafter.red`, 0,27 GB) derivado de incoai/Qwen4-35B-A3B-DFlash2, que acelera la generación hasta duplicar el throughput en tareas de código. También incluye una torre de visión opcional cuantizada en 8 bits (`vision.red`, 0,61 GB) para entradas de imagen, y un archivo de referencia (`ref.red`, 0,59 GB) con 66 documentos fijos y las log-probabilidades top-512 del modelo bf16 original, utilizado por el comando `redline score` para verificar la fidelidad numérica de la cuantización.

## Capacidades

- Generación de texto multimodal: el pipeline es `image-text-to-text` y la torre de visión cuantizada en 8 bits está incluida como archivo opcional (`vision.red`).
- Razonamiento y generación de código: la evaluación de calidad y velocidad incluye documentos de código y Markdown, y la decodificación especulativa ofrece 308,7 tokens/s en código frente a 144,3 en prosa.
- Contexto masivo: hasta 1.048.576 tokens, con un pool KV por defecto de 512k tokens configurable mediante `kv.gpu_tokens`.
- Decodificación especulativa: soportada mediante el drafter integrado, con ganancia significativa en código (más del doble de tokens/s).
- Servidor compatible con API OpenAI: `build/redline serve` expone `http://127.0.0.1:8000/v1` con el nombre de modelo `qwen4-35b-a3b`.
- Modeo MoE con activación dispersa: solo se activan ~3.000 millones de parámetros por token, lo que permite 149,2 tokens/s de decodificación en una sola R9700.
- Capacidades adicionales como tool calling, agentes, matemáticas o thinking mode no disponibles en la información proporcionada (no se mencionan en la model card).

## Casos de uso

- Procesamiento de documentos extensos: con una ventana de hasta 1.048.576 tokens, el modelo puede analizar contratos, libros técnicos o bases de código completas en una sola pasada sin necesidad de chunking, algo impractical para modelos de 8k-32k de contexto.
- Análisis de código en repositorios grandes: la combinación de contexto masivo y velocidad alta en código (308,7 tokens/s con drafting) permite revisar o generar parches sobre repositorios completos.
- Asistencia multimodal en hardware AMD: el pipeline image-text-to-text y la torre de visión permiten tareas como descripción de capturas, extracción de información de gráficos o transcripción de OCR en una única tarjeta R9700.
- Servidor de inferencia local para equipos de desarrollo: redline expone una API compatible con OpenAI en `127.0.0.1:8000/v1`, de modo que aplicaciones existentes que usen clientes OpenAI pueden redirigirse al modelo sin cambios de código.
- Procesamiento por lotes de conversaciones: la decodificación con drafting alcanza 516,4 tokens/s en 8 conversaciones simultáneas en prosa y 607,0 en código, adecuado para backends de chat o pipelines de clasificación masiva.
- Experimentación con cuantización extrema (4,23 bits por peso) en modelos MoE: el archivo `ref.red` y `redline score` permiten reproducir la fidelidad numérica (KL 0,0310, 94,0 % de coincidencia en el token más probable) frente al modelo bf16 original.
- Investigación sobre decodificación especulativa en ROCm: el drafter DFlash2 integrado permite medir el impacto de drafting en un entorno RDNA4 concreto.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks de tareas (MMLU, HumanEval, GSM8K ni similares) en la información disponible. La model card sí incluye métricas de fidelidad de la cuantización frente al modelo bf16 original y métricas de velocidad:

| Medida de fidelidad (66 documentos fijos) | Valor |
|---|---|
| Divergencia KL (top-512 tokens del original + resto) | 0,0310 |
| Coincidencia del token más probable | 94,0 % |
| Perplejidad relativa frente al original (1,000 = igual) | 1,0012 |
| Bits por peso | 4,23 |

| Velocidad (R9700 a 300 W, contexto 16.000 tokens) | Prosa | Código |
|---|---|---|
| Prefill (tokens/s) | 11.581 | 11.403 |
| Decode (tokens/s) | 149,2 | 149,3 |
| Decode con drafting (tokens/s) | 144,3 | 308,7 |
| Decode con drafting, 8 conversaciones (total, tokens/s) | 516,4 | 607,0 |

## Requisitos de hardware

- GPU: una única AMD Radeon AI PRO R9700 de 32 GB (RDNA4). No se menciona soporte para otras GPUs AMD, NVIDIA o CPU.
- Sistema operativo: Linux con ROCm.
- Espacio en disco: los archivos suman aproximadamente 41,1 GB (`core.red` 18,5 GB, `ngram.red` 21,1 GB, `drafter.red` 0,27 GB, `vision.red` 0,61 GB, `ref.red` 0,59 GB); la tabla n-gram se lee de disco y RAM, por lo que también requiere memoria de sistema.
- VRAM de inferencia: no se indica una cifra explícita de VRAM necesaria; el pool KV por defecto es de 512k tokens y se configura con `kv.gpu_tokens`.
- Despliegue: únicamente mediante el motor redline (`make -j$(nproc) engine`, `build/redline serve`), que expone una API compatible con OpenAI. No compatible con vLLM, llama.cpp, Ollama, TGI ni Transformers.
- Latencia y throughput: prefill ~11.581 tokens/s en prosa y ~11.403 en código; decode 149,2 tokens/s sin drafting, hasta 308,7 tokens/s en código con drafting y 607,0 tokens/s en 8 conversaciones simultáneas en código.

## Comparativa con modelos similares

No se dispone de datos publicados de modelos comparables en la misma categoría (cuantizaciones para ROCm/RDNA4 en formato propietario). A modo orientativo:

| Modelo | Parámetros | Contexto | Formato | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| Qwen4-35B-A3B-redline | 35B totales / ~3B activos | 1.048.576 | `.red` (solo redline) | Apache-2.0 | HF (meefik) |
| Qwen4-35B-A3B (original) | 35B totales / ~3B activos | No disponible | Safetensors (bf16) | Apache-2.0 | HF (Qwen) |
| incoai/Qwen4-35B-A3B-DFlash2 | No disponible | No disponible | No disponible | Apache-2.0 | HF (incoai) |

## Limitaciones y advertencias

- Compatibilidad restringida: los archivos `.red` solo cargan en el motor redline; no funcionan en Transformers, vLLM ni llama.cpp, lo que limita su uso fuera del stack de meefik.
- No es un lanzamiento oficial de Qwen: se trata de una cuantización de terceros; los pesos fueron modificados (rotados, concatenados, con padding) para los kernels del motor.
- Dependencia de hardware muy concreta: requiere una AMD Radeon AI PRO R9700 de 32 GB, Linux y ROCm; no se documenta funcionamiento en otras GPUs.
- Riesgo de alucinación: no se ha reevaluado el comportamiento de seguridad tras la cuantización, según la propia model card.
- Fidelidad frente a capacidad de tarea: las métricas publicadas (KL 0,0310, perplejidad 1,0012) miden proximidad al original, no habilidad en tareas.
- Idiomas soportados no disponibles: la model card no indica la cobertura lingüística tras el reempaquetado.
- Tamaño de disco elevado: el archivo obligatorio `ngram.red` de 21,1 GB debe leerse de disco y RAM, lo que añade requisitos de almacenamiento y memoria de sistema.
- Restricciones de licencia: Apache-2.0 permite uso comercial, pero conviene verificar la licencia del modelo base Qwen4-35B-A3B y del drafter DFlash2 en sus respectivas fichas.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/meefik/Qwen4-35B-A3B-redline
- Modelo base: https://huggingface.co/Qwen/Qwen4-35B-A3B
- Drafter: https://huggingface.co/incoai/Qwen4-35B-A3B-DFlash2
- Motor de inferencia redline: https://github.com/meefik/redline
- Licencia: LICENSE (en el repositorio del modelo)
