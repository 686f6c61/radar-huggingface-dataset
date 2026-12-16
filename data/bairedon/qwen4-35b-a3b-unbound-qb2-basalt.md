# BaireDon/Qwen4-35B-A3B-Unbound-QB2-Basalt

## Resumen

Qwen4-35B-A3B-Unbound-QB2-Basalt es una cuantizacion de un modelo MoE (Mixture of Experts) de 35.000 millones de parametros totales con 3.000 millones activos por token, derivada de la variante "Unbound" de Qwen4-35B-A3B publicada por nokeepai. El paquete lo distribuye BaireDon en dos variantes optimizadas para hardware concreto: Ampere (NVFP4 para expertos enrutados, Q6_K para proyecciones de atencion lineal, cabeza de salida y embeddings) y MXFP6 para GPUs Blackwell de la serie RTX 50.

Su relevancia radica en que comprime el modelo a aproximadamente 36-38 GB manteniendo una fidelidad alta frente al BF16 original (82,43% de coincidencia en el token top-1 y KLD media de 0,22770 sobre 32.736 posiciones evaluadas), lo que permite ejecutarlo en una unica RTX 3090 de 24 GB o en una RTX 5060 Ti de 16 GB mediante el motor Basalt. Incluye soporte de MTP (Multi-Token Prediction), DFlash 2, vision y un modulo "engram", y esta afinado para eliminar restricciones de contenido (etiqueta "uncensored").

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer MoE con atencion lineal (90 proyecciones lineales), hyper-connections (HC8), MTP y DFlash 2 |
| Parametros totales | 35B (según nomenclatura del modelo base) |
| Parametros activos | 3B (según nomenclatura A3B) |
| Longitud de contexto | No disponible (se mencionan prefills de 16K y 64K en benchmarks) |
| Tipos de cuantizacion | NVFP4 (expertos enrutados, pack Ampere), Q6_K (atencion lineal, output head, embedding), HC8 (hyper-connections), MXFP6 (pack Blackwell) |
| Idiomas soportados | No disponible (benchmarks realizados con prompts en coreano y dataset `general-mix-ko-ru`) |
| Licencia | Apache-2.0 |
| Formato de pesos | `.basalt` (formato propietario del motor Basalt); existe edicion GGUF separada |
| Tamano del repo | 74,3 GB |
| Pack Ampere | 37,75 GB |
| Pack MXFP6 | 36,56 GB |
| Modelo base | nokeepai/Qwen4-35B-A3B-Unbound (v1.3) |
| Pipeline | image-text-to-text (multimodal) |

## Arquitectura y entrenamiento

El modelo base es un MoE de Qwen4 con 35B parametros totales y 3B activos, que incorpora atencion lineal en 90 proyecciones, hyper-connections en configuracion HC8, un modulo "engram", Multi-Token Prediction (MTP) y decodificacion especulativa DFlash 2. La variante "Unbound" de nokeepai es un fine-tuning orientado a eliminar rechazos y censura del modelo original, por lo que los pesos difieren del Qwen4-35B-A3B oficial.

El paquete QB2 de BaireDon no reentrena el modelo: aplica una cuantizacion mixta especifica por tipo de tensor (NVFP4 para expertos enrutados en Ampere, MXFP6 en Blackwell, Q6_K para proyecciones lineales y embeddings, HC8 para hyper-connections). Los datos de entrenamiento del modelo base (numero de tokens, composicion del dataset, si hubo RLHF/DPO) no estan disponibles en la informacion proporcionada.

## Capacidades

- Generacion de texto y razonamiento en modo conversacional multi-turno.
- Procesamiento de imagen y texto (pipeline `image-text-to-text`), con soporte de vision incluido en ambos packs.
- Decodificacion especulativa mediante MTP y DFlash 2, que acelera la generacion.
- Soporte de contexto largo: se han medido prefills de 16K y 64K tokens.
- Comportamiento "uncensored": el fine-tuning Unbound reduce los rechazos del modelo original.
- Capacidades multilingues: no documentadas explicitamente, aunque los benchmarks se hicieron con coreano y un mix `ko-ru`.
- Tool calling y function calling: no disponibles de forma explicita en la documentacion.
- Modo "thinking": no disponible en la informacion proporcionada.

## Casos de uso

- Asistente conversacional local en una RTX 3090: el modelo cabe en 24 GB con el pack Ampere (37,75 GB en disco, pero con expertos enrutados en NVFP4 y KV en INT8) y ofrece decodificacion de ~300 tok/s con MTP, adecuado para chat interactivo de baja latencia en una unica GPU de consumo.
- Analisis de imagenes con descripcion textual: al ser un modelo image-text-to-text, puede emplearse para extraer informacion de capturas, documentos escaneados o fotografias en flujos on-premise donde no se quiere enviar datos a la nube.
- Generacion de codigo en pipelines locales: el modelo base Qwen4 tiene buen rendimiento en codigo; la variante Unbound permite generar sin rechazos en entornos de desarrollo internos.
- Servidor de inferencia para varios usuarios en una RTX 5060 Ti 16 GB: el pack MXFP6 (36,56 GB) con el fork `qwen4-mxfp6` rinde ~161,8 tok/s en prompts de chat, suficiente para un pequeno equipo.
- Evaluacion de tecnicas de cuantizacion: el repo publica metricas de KLD (0,22770) y coincidencia top-1 (82,43%) frente a BF16, lo que lo convierte en un caso de estudio para investigar cuantizacion mixta en MoE.
- Prototipado de agentes con contexto largo: los prefills de 64K permiten alimentar documentos extensos o historiales de conversacion largos sin truncar, util en tareas de resumen o analisis de repositorios.
- Despliegue en entornos con requisitos de contenido permisivo: el fine-tuning Unbound resulta util en aplicaciones de escritura creativa, roleplay o generacion de contenido donde el modelo original rechaza peticiones.

## Benchmarks y rendimiento

| Metrica | Unbound QB2 Ampere | NVFP4 oficial |
|---|---|---|
| MTP decode (tok/s) | 301,9 | 236,1 |
| DFlash 2 decode (tok/s) | 280,8 | 261,1 |
| Decode relativo | +27,9% | referencia |
| Prefill 16K | +7,5% | referencia |
| Prefill 64K | +21,4% | referencia |

| Metrica de calidad (vs. Qwen4 BF16) | Valor |
|---|---|
| Coincidencia top-1 | 82,43% |
| KLD media | 0,22770 |
| Loss | 2,88923 (BF16: 2,88833) |

| Metrica | Unbound MXFP6 (RTX 5060 Ti) | NVFP4 oficial |
|---|---|---|
| Chat coreano 10 respuestas | 161,8 tok/s | 156,4 tok/s |

Los benchmarks se ejecutaron en una RTX 3090 24 GB con PCIe 4.0 x4, KV en INT8, una ranura y semilla 1512. La comparativa de calidad se midio sobre 32.736 posiciones de next-token en el dataset `general-mix-ko-ru`. No se han publicado resultados de benchmarks estandar (MMLU, HumanEval, GSM8K) en la informacion disponible.

## Requisitos de hardware

- VRAM estimada: el pack Ampere ocupa 37,75 GB en disco y el MXFP6 36,56 GB, pero la ejecucion se realiza con expertos enrutados en NVFP4/MXFP6 y KV en INT8; el autor lo ejecuta en RTX 3090 24 GB y RTX 5060 Ti 16 GB, lo que indica que el modelo activo por token cabe en esas VRAM.
- GPU recomendadas: RTX 3090 (Ampere) y serie RTX 30 en general para el pack Ampere; serie RTX 50 (Blackwell) para el pack MXFP6.
- Cabe en GPU de consumo: si, en RTX 3090 24 GB y RTX 5060 Ti 16 GB segun los datos del autor.
- Despliegue: motor Basalt (Basalt-Ampere para Ampere; fork `qwen4-mxfp6` para Blackwell). Existe una edicion GGUF separada para llama.cpp/Ollama.
- Throughput: 301,9 tok/s con MTP en RTX 3090; 161,8 tok/s en RTX 5060 Ti 16 GB con MXFP6.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Rendimiento | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| Qwen4-35B-A3B-Unbound-QB2-Basalt (Ampere) | 35B totales / 3B activos | No disponible (prefills 16K/64K medidos) | 301,9 tok/s MTP en RTX 3090 | Apache-2.0 | Hugging Face |
| Qwen4-35B-A3B-Basalt (NVFP4 oficial, jesdga) | 35B / 3B | No disponible | 236,1 tok/s MTP en RTX 3090 | Apache-2.0 | Hugging Face |
| Qwen4-35B-A3B-Unbound (nokeepai, BF16) | 35B / 3B | No disponible | Referencia de calidad (loss 2,88833) | Apache-2.0 | Hugging Face |
| Qwen4-35B-A3B-Unbound-QB2-GGUF | 35B / 3B | No disponible | No disponible | Apache-2.0 | Hugging Face |

## Limitaciones y advertencias

- El fine-tuning Unbound elimina filtros de contenido; puede generar respuestas inapropiadas o daninas, lo que exige moderacion adicional en produccion.
- La coincidencia top-1 frente a Qwen4 BF16 es del 82,43%, con KLD de 0,22770; no es una copia fiel y puede degradar tareas sensibles a la precision.
- Los benchmarks de velocidad se hicieron con una unica ejecucion, semilla fija y configuracion especifica (PCIe 4.0 x4, KV INT8); el rendimiento real puede variar.
- El pack MXFP6 requiere el fork `qwen4-mxfp6` de Basalt; el loader estandar v0.7.3 no lee la seccion MXFP6.
- El formato `.basalt` es propietario del motor Basalt; para otros motores hay que usar la edicion GGUF.
- No hay datos publicados sobre sesgos, idiomas soportados ni evaluaciones estandar (MMLU, HumanEval) en la informacion disponible.
- La licencia Apache-2.0 permite uso comercial, pero el modelo base y sus pesos derivados deben cumplir tambien las condiciones del Qwen4 original.
- El modelo es multimodal (image-text-to-text), pero no se detalla la resolucion de imagen soportada ni el numero de tokens visuales por imagen.

## Enlaces

- Hugging Face: https://huggingface.co/BaireDon/Qwen4-35B-A3B-Unbound-QB2-Basalt
- Modelo base: https://huggingface.co/nokeepai/Qwen4-35B-A3B-Unbound
- Edicion GGUF: https://huggingface.co/BaireDon/Qwen4-35B-A3B-Unbound-QB2-GGUF
- Motor Basalt-Ampere: https://github.com/dunkman/Basalt-Ampere
- Fork Basalt MXFP6: https://github.com/yunjingyu/basalt/tree/qwen4-mxfp6
- RiT-MTP: https://github.com/yunjingyu/RiT-MTP
- Guia de compilacion RiT-MTP: https://github.com/yunjingyu/RiT-MTP/blob/main/BUILD.md
- Benchmarks RiT-MTP: https://github.com/yunjingyu/RiT-MTP/blob/main/benchmarks/README.md
- Pack NVFP4 oficial: https://huggingface.co/jesdga/Qwen4-35B-A3B-Basalt
- CSV de velocidad: https://huggingface.co/BaireDon/Qwen4-35B-A3B-Unbound-QB2-Basalt/blob/main/bench/ampere/summary.csv
- JSON de calidad: https://huggingface.co/BaireDon/Qwen4-35B-A3B-Unbound-QB2-Basalt/blob/main/bench/ampere/quality.json
- CSV chat coreano: https://huggingface.co/BaireDon/Qwen4-35B-A3B-Unbound-QB2-Basalt/blob/main/bench/chat-ko-10x/summary.csv
- CSV servidor ABBA: https://huggingface.co/BaireDon/Qwen4-35B-A3B-Unbound-QB2-Basalt/blob/main/bench/server-abba/summary.csv
- PR #3 Basalt-Ampere: https://github.com/dunkman/Basalt-Ampere/pull/3
