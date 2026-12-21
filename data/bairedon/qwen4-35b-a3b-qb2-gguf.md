# BaireDon/Qwen4-35B-A3B-QB2-GGUF

## Resumen

Qwen4-35B-A3B-QB2-GGUF es una cuantizacion de 4 bits del modelo Qwen4-35B-A3B, un transformer de arquitectura Mixture-of-Experts (MoE) desarrollado por Qwen (Alibaba). El modelo original tiene 35.000 millones de parametros totales con aproximadamente 3.000 millones activos por token, lo que permite una inferencia mucho mas rapida que un modelo denso de tamano equivalente. Esta variante, publicada por el usuario BaireDon, ofrece los pesos en formato GGUF y en un paquete Basalt de archivo unico, disenados para ejecutarse en una GPU de 16 a 24 GB de VRAM combinada con memoria RAM del sistema.

La relevancia de esta cuantizacion radica en su relacion calidad-velocidad: segun los datos del autor, QB2-NVFP4 alcanza una velocidad media de 166 tokens/s en una RTX 5060 Ti de 16 GB, practicamente identica a GSQ IQ3_XXS (164 tokens/s) pero con un KLD un 60,6% inferior (0,080 frente a 0,203), lo que indica una distribucion de probabilidades mas cercana al modelo original en BF16. Ademas, el modelo soporta decodificacion especulativa mediante MTP (Multi-Token Prediction) y DFlash 2, con velocidades superiores a 330 tokens/s en una RTX 3090.

El modelo base es multimodal (pipeline image-text-to-text), con licencia Apache 2.0 y mas de 19.800 descargas en el momento de la consulta. El repositorio ocupa 109,4 GB e incluye multiples variantes de cuantizacion, benchmarks y paquetes para diferentes configuraciones de hardware.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer Mixture-of-Experts (MoE) con MTP (Multi-Token Prediction) |
| Parametros totales | 35.000 millones (aproximado, segun nombre del modelo); metadatos del Hub: 55.518.089.600 |
| Parametros activos | Aproximadamente 3.000 millones (segun nombre A3B) |
| Longitud de contexto | No disponible (se mencionan pruebas con prompts de 16K y 64K tokens) |
| Tipos de cuantizacion | QB2-NVFP4 (4 bits), QB2-Mixed, paquete Basalt Ampere, MTP, Unbound packs |
| Idiomas soportados | No disponible (se mencionan conversaciones coreano-ruso en los benchmarks) |
| Licencia | Apache 2.0 |
| Formato de pesos | GGUF y Basalt (archivo unico) |

## Arquitectura y entrenamiento

El modelo base Qwen4-35B-A3B emplea una arquitectura Mixture-of-Experts con 35.000 millones de parametros totales y aproximadamente 3.000 millones activos por token. Esta configuracion permite que, aunque el modelo completo requiera almacenar todos los pesos, solo una fraccion se compute en cada paso de inferencia, reduciendo drasticamente el coste computacional frente a un modelo denso del mismo tamano. El pipeline es image-text-to-text, lo que indica capacidades multimodales (vision y texto).

Esta variante cuantizada QB2 ha sido optimizada por BaireDon para GPUs Ampere y para el runtime Basalt. Incluye soporte para decodificacion especulativa mediante MTP (Multi-Token Prediction) y DFlash 2, tecnicas que aceleran la generacion al predecir varios tokens por paso. Los datos de entrenamiento del modelo base (numero de tokens, composicion del dataset, uso de RLHF/DPO) no estan disponibles en la informacion proporcionada. La cuantizacion QB2-NVFP4 utiliza formato NVFP4 (4 bits) y QB2-Mixed combina precisiones; ambas buscan preservar la calidad del modelo BF16 original con un KLD de 0,073-0,080 frente a 0,062 de UD-Q4_K_M.

## Capacidades

- Generacion de texto y conversacion multi-turno (etiqueta conversational en el Hub).
- Razonamiento y resolucion de problemas: los benchmarks incluyen tareas de matematicas y razonamiento con thinking mode activado.
- Generacion de codigo: evaluado en tareas de coding dentro de los benchmarks del autor.
- Capacidades multimodales: el pipeline image-text-to-text indica soporte de entrada de imagen y texto.
- Tool calling / function calling: mencionado en los benchmarks de "structured output" y "tool use".
- Soporte de agentes y razonamiento multi-paso: el modelo base esta disenado para tareas agenticas.
- Capacidades multilingues: se mencionan conversaciones en coreano y ruso en los datos de evaluacion, aunque la lista completa de idiomas no esta disponible.
- Thinking mode: los benchmarks indican que se ejecutaron con thinking enabled.
- Decodificacion especulativa: soporte de MTP y DFlash 2 para acelerar la generacion.

## Casos de uso

- Asistente de codigo en local: con 3.000 millones de parametros activos y soporte de tool calling, el modelo puede integrarse en un IDE o pipeline de CI/CD para autocompletado, revision de codigo y generacion de tests, ejecutandose en una GPU consumer de 16-24 GB.
- Atencion al cliente automatizada: el modelo gestiona conversaciones multi-turno con contexto largo (se han probado prompts de 64K tokens) y puede mantener el estado de la conversacion gracias a su ventana de contexto extendida.
- Procesamiento de documentos con imagenes: al ser un modelo image-text-to-text, puede extraer informacion de capturas, formularios o diagramas y responder preguntas sobre ellos en un flujo local sin envio de datos a la nube.
- Generacion de codigo en produccion: soporta structured output y tool calling, lo que permite integrarlo en pipelines que requieran respuestas en formato JSON o llamadas a funciones externas.
- Razonamiento matematico y analisis: con thinking mode activado, puede resolver problemas de matematicas y razonamiento paso a paso, util en entornos educativos o de analisis financiero.
- Despliegue en hardware modesto: al caber en una GPU de 16 GB (RTX 5060 Ti) con 166 tokens/s, es adecuado para prototipado rapido, investigacion y entornos de desarrollo donde no hay acceso a GPUs de datacenter.
- Traduccion y conversacion multilingue: los benchmarks incluyen conversaciones coreano-ruso, lo que sugiere capacidad para tareas de traduccion y dialogo en varios idiomas.
- Agentes autonomos: el soporte de MTP y tool calling permite construir agentes que ejecuten multiples pasos de razonamiento y llamadas a herramientas con baja latencia.

## Benchmarks y rendimiento

Los datos de benchmarks proporcionados por el autor se centran en velocidad de decodificacion y calidad de cuantizacion (KLD y Top-1) frente a otras cuantizaciones del mismo modelo base. No se han publicado resultados de benchmarks estandar (MMLU, HumanEval, GSM8K) en la informacion disponible.

**Velocidad en RTX 3090 24 GB (INT8 KV, seed 1512, 9.630 tokens generados):**

| Pack | Drafter | Decode (tok/s) | 16K prefill (tok/s) | 64K prefill (tok/s) |
|---|---|---|---|---|
| QB2 | MTP | 333,22 | 5.538 | 4.740 |
| Official NVFP4 | MTP | 285,63 | 3.631 | 4.050 |
| QB2 | DFlash 2 | 309,81 | 5.602 | 4.791 |
| Official NVFP4 | DFlash 2 | 292,56 | 3.761 | 4.179 |

**Velocidad en RTX 5060 Ti 16 GB (PolyStrata, 90 respuestas greedy, thinking enabled):**

| Modelo | Min (tok/s) | Media (tok/s) | Max (tok/s) | MTP off (media) | KLD | Top-1 |
|---|---|---|---|---|---|---|
| QB2-NVFP4 | 151 | 166 | 187 | 97 | 0,080 | 87,0% |
| QB2-Mixed | 148 | 162 | 179 | 96 | 0,073 | 87,4% |
| GSQ IQ3_XXS | 153 | 164 | 185 | 114 | 0,203 | 79,8% |
| UD-Q4_K_M | 125 | 141 | 163 | 86 | 0,062 | 88,3% |

**Calidad frente a Qwen BF16 (texto real, 32 x 1.024 tokens):**

| Modelo | KLD | Top-1 | Top-5 | Top-10 |
|---|---|---|---|---|
| UD-Q4_K_M (Unsloth) | 0,062 | 88,3% | 87,5% | 87,9% |
| QB2-Mixed | 0,073 | 87,4% | 86,0% | 86,5% |
| QB2-NVFP4 | 0,080 | 87,0% | 85,3% | 85,8% |
| Basalt NVFP4 | 0,082 | 86,7% | 85,4% | 85,8% |
| GSQ IQ3_S | 0,159 | 81,9% | 80,4% | 80,8% |
| GSQ IQ3_XXS | 0,203 | 79,8% | 78,0% | 78,6% |

**RiT-MTP en RTX 3090:** 401,77 tokens/s con RiT-MTP frente a 333,22 tokens/s con MTP estandar (mejora del 20,6%), generando 9.630 tokens en chat, structured output y prosa.

## Requisitos de hardware

- VRAM estimada: 16-24 GB para el paquete QB2 completo, segun el autor. El modelo esta disenado para ejecutarse en una GPU de 16-24 GB combinada con memoria RAM del sistema.
- GPU recomendadas: RTX 3090 (24 GB) con Basalt-Ampere y PR #3; RTX 5060 Ti (16 GB) con PolyStrata qwen4-up; GPUs Ampere en general (el paquete Ampere esta optimizado para esta arquitectura).
- Cabe en GPU consumer: si, en RTX 3090, RTX 5060 Ti y GPUs Ampere de 16-24 GB.
- Opciones de despliegue: runtime Basalt (archivo .basalt), Basalt-Ampere con PR #3, PolyStrata qwen4-up, RiT-MTP para MTP acelerado. No se mencionan vLLM, llama.cpp u Ollama en la informacion disponible.
- Latencia y throughput: 333,22 tok/s en RTX 3090 con MTP; 166 tok/s en RTX 5060 Ti con QB2-NVFP4; 401,77 tok/s con RiT-MTP en RTX 3090. Prefill de 5.538 tok/s a 16K y 4.740 tok/s a 64K en RTX 3090.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Velocidad (RTX 5060 Ti) | KLD | Licencia | Disponibilidad |
|---|---|---|---|---|---|---|
| QB2-NVFP4 (este) | 35B totales / 3B activos | No disponible (probado a 64K) | 166 tok/s | 0,080 | Apache 2.0 | GGUF, Basalt |
| QB2-Mixed (este) | 35B totales / 3B activos | No disponible | 162 tok/s | 0,073 | Apache 2.0 | GGUF, Basalt |
| GSQ IQ3_XXS (ISTA-DASLab) | 35B totales / 3B activos | No disponible | 164 tok/s | 0,203 | No disponible | GGUF |
| UD-Q4_K_M (Unsloth) | 35B totales / 3B activos | No disponible | 141 tok/s | 0,062 | No disponible | GGUF |

La comparativa se limita a cuantizaciones del mismo modelo base Qwen4-35B-A3B. No se dispone de datos de modelos alternativos de otros desarrolladores en la informacion proporcionada.

## Limitaciones y advertencias

- Sesgos conocidos: no se documentan sesgos especificos en la informacion disponible; al ser un modelo base de Qwen, hereda los sesgos del entrenamiento original, no detallado.
- Riesgo de alucinacion: no se han publicado evaluaciones de alucinacion en la informacion disponible. Como todo modelo de lenguaje, existe riesgo en tareas factuales.
- Limitaciones de contexto o idioma: la longitud de contexto no esta especificada; se han probado prompts de hasta 64K tokens. La lista completa de idiomas no esta disponible; solo se mencionan coreano y ruso en los benchmarks.
- Restricciones de licencia: Apache 2.0 permite uso comercial, modificacion y distribucion con atribucion. Sin embargo, el modelo base Qwen4-35B-A3B puede tener terminos adicionales no detallados aqui; se recomienda verificar la licencia del modelo base.
- Caveats para produccion: esta es una cuantizacion de 4 bits, por lo que la calidad es inferior al modelo BF16 original (KLD de 0,073-0,080 frente a 0). Los benchmarks son ejecuciones unicas por configuracion (seed 1512) y pueden no ser representativos de todos los escenarios. El rendimiento depende del runtime (Basalt, PolyStrata, RiT-MTP) y de la GPU; el paquete Ampere requiere PR #3 de Basalt-Ampere. El repositorio ocupa 109,4 GB, lo que puede ser un inconveniente para almacenamiento.
- El modelo tiene solo 3 likes y 19.830 descargas, lo que indica una adopcion moderada; la documentacion y el soporte de la comunidad pueden ser limitados.

## Enlaces

- Hugging Face (este modelo): https://huggingface.co/BaireDon/Qwen4-35B-A3B-QB2-GGUF
- Modelo base: https://huggingface.co/Qwen/Qwen4-35B-A3B
- Paquete Ampere: https://huggingface.co/BaireDon/Qwen4-35B-A3B-QB2-GGUF/resolve/main/Basalt/Qwen4-35B-A3B-QB2-Ampere.basalt
- QB2-NVFP4: https://huggingface.co/BaireDon/Qwen4-35B-A3B-QB2-GGUF/tree/main/QB2-NVFP4
- QB2-Mixed: https://huggingface.co/BaireDon/Qwen4-35B-A3B-QB2-GGUF/tree/main/QB2-Mixed
- MTP: https://huggingface.co/BaireDon/Qwen4-35B-A3B-QB2-GGUF/tree/main/MTP
- Unbound packs: https://huggingface.co/BaireDon/Qwen4-35B-A3B-Unbound-QB2-Basalt
- RiT-MTP (repositorio): https://github.com/yunjingyu/RiT-MTP
- RiT-MTP (guia de compilacion): https://github.com/yunjingyu/RiT-MTP/blob/main/BUILD.md
- Benchmark RiT-MTP: https://huggingface.co/BaireDon/Qwen4-35B-A3B-QB2-GGUF/blob/main/bench/rit-mtp.csv
- Basalt-Ampere: https://github.com/dunkman/Basalt-Ampere
- PR #3 de Basalt-Ampere: https://github.com/dunkman/Basalt-Ampere/pull/3
- PolyStrata qwen4-up: https://github.com/yunjingyu/PolyStrata/tree/qwen4-up
- GSQ IQ3_XXS (ISTA-DASLab): https://huggingface.co/ISTA-DASLab/Qwen4-35B-A3B-GSQ-RCO-GGUF
- UD-Q4_K_M (Unsloth): https://huggingface.co/unsloth/Qwen4-35B-A3B-GGUF
- Benchmark greedy (JSONL): https://huggingface.co/BaireDon/Qwen4-35B-A3B-QB2-GGUF/blob/main/bench/polystrata/benchmark-greedy-5060-90answers.jsonl
- Benchmark real-use (CSV): https://huggingface.co/BaireDon/Qwen4-35B-A3B-QB2-GGUF/blob/main/bench/real-use.csv
- Post en Reddit: https://www.reddit.com/r/LocalLLaMA/comments/1ylc9nr/my_quant_sucked_on_stock_basalt_with_half_the/
