# Animateus/gemma-3-1b-pt-pt-GGUF

## Resumen

Animateus/gemma-3-1b-pt-pt-GGUF es una cuantización GGUF de un checkpoint base de Gemma 3 de 1.000 millones de parámetros aproximados (760.153.600 pesos en los metadatos del Hub), derivado de google/gemma-3-1b-pt y publicado por el usuario Animateus. No es una versión oficial de Google: se trata de una adaptación orientada a inferencia en dispositivo (on-device) mediante llama.cpp, con el vocabulario recortado a los tokens relevantes para portugués.

El cambio principal respecto al checkpoint original es la reducción del vocabulario de 262.144 tokens a 54.043, eliminando las filas correspondientes de la matriz de embeddings y las entradas del tokenizer asociadas. Esto reduce el tamaño del archivo a 0,75 GB en Q6_K (frente a 1,01 GB del GGUF completo de Animateus/gemma-3-1b-pt-GGUF) y a 0,59 GB en Q5_K_M. El modelo está pensado para el motor TypeSeer de sugerencias de texto en local.

Es relevante porque demuestra una técnica práctica de poda de vocabulario para modelos pequeños: mantiene las capas y los pesos intactos, pero recorta la tabla de embeddings, que en un modelo de 1B supone aproximadamente un tercio de los parámetros. El resultado es un modelo de menos de 1 GB ejecutable en CPU con huella de memoria reducida.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer decoder-only (familia Gemma 3), checkpoint base sin ajuste de instrucciones |
| Parametros totales | 760.153.600 (metadatos del Hub); el checkpoint upstream google/gemma-3-1b-pt tiene 262.144 tokens de vocabulario |
| Parametros activos | no disponible (no es MoE) |
| Longitud de contexto | no disponible en la informacion proporcionada |
| Tipos de cuantizacion | Q6_K (importance-weighted, imatrix) y Q5_K_M (importance-weighted, imatrix) |
| Idiomas soportados | no disponibles como lista oficial; el vocabulario esta recortado para portugues (pt) y conserva tokens de control, byte y ASCII imprimible |
| Licencia | gemma (Gemma Terms of Use, con Gemma Prohibited Use Policy) |
| Formato de pesos | GGUF (para llama.cpp) |

## Arquitectura y entrenamiento

El modelo es un transformer decoder-only de la familia Gemma 3 en su variante de 1B, distribuido como checkpoint base (pre-trained, no instruction-tuned). No se ha realizado ningún entrenamiento adicional: las capas y los pesos son idénticos a google/gemma-3-1b-pt. El proceso aplicado fue convertir a bf16 con convert_hf_to_gguf.py (build b11115 de llama.cpp), recortar el vocabulario y cuantizar a Q6_K y Q5_K_M con la misma importance matrix (imatrix) que Animateus/gemma-3-1b-pt-GGUF.

El recorte de vocabulario conserva 54.043 tokens: todos los que aparecen al menos 3 veces en aproximadamente 40 millones de caracteres de texto web por idioma (FineWeb y FineWeb-2), los tokens necesarios para construir esos tokens con el tokenizer, y todos los tokens de control, byte y ASCII imprimible. Se eliminan las filas restantes de token_embd y las entradas y merges correspondientes del tokenizer, renumerando los ids y remapeando los ids de tokens especiales. No se documentan datos sobre número de tokens de entrenamiento, composición del dataset original ni uso de RLHF o DPO, ya que el autor no los proporciona y el modelo procede de un checkpoint preentrenado de Google.

## Capacidades

- Generación de texto autoregresiva y continuación de texto (modelo base, no instruccional).
- Razonamiento y conocimiento general heredados del checkpoint Gemma 3 1B preentrenado.
- Generación de código y matemáticas básicas en la medida en que el checkpoint base las soporta.
- Soporte multilingüe degradado: el texto en otros idiomas sigue funcionando (las palabras ausentes se deletrean con tokens más cortos o bytes), pero la predicción empeora de forma medible.
- Capacidad principal: sugerencias de continuación de texto en portugués para el motor TypeSeer, con 100,0% de coincidencia de tokenización en portugués y 93,1% de sugerencias idénticas en Q6_K.
- Tool calling / function calling: no disponible (checkpoint base sin ajuste de instrucciones).
- Agentes y razonamiento multi-paso: no disponible de forma fiable en un modelo base de 1B.
- Capacidades de visión, audio o thinking mode: no disponibles en esta variante.

## Casos de uso

- Sugerencias de texto en dispositivo (autocompletado): es el caso de uso declarado por el autor. El modelo alimenta el motor TypeSeer para continuar texto mientras el usuario escribe, con 120 pulsaciones procesadas en 2,2 s y 0,4 s de CPU en Q6_K, y una huella máxima de 242 MB. Es adecuado porque el vocabulario recortado reduce el tamaño del archivo a 0,75 GB y la memoria a menos de 250 MB.
- Autocompletado en editores y formularios web en portugués: integrado vía llama.cpp en el cliente, el modelo puede predecir la siguiente palabra o frase en campos de texto. La métrica de "primer palabra correcta" en portugués es del 37,6% en Q6_K, suficiente para sugerencias de baja latencia en local.
- Teclados predictivos para dispositivos con recursos limitados: con 242 MB de pico de memoria en Q6_K y 0,59 GB de archivo en Q5_K_M, cabe en móviles, Raspberry Pi o portátiles sin GPU dedicada. La inferencia en CPU es viable (0,4 s de CPU para 120 pulsaciones).
- Prototipado de modelos de lenguaje en local: sirve como checkpoint base pequeño para experimentos de fine-tuning o evaluación de tokenizers recortados, ya que conserva la arquitectura y los pesos de Gemma 3 1B.
- Investigación sobre poda de vocabulario: el repositorio documenta el método (frecuencia mínima de 3 apariciones en 40M de caracteres por idioma) y las métricas de degradación, lo que lo convierte en una referencia reproducible para estudiar el impacto del recorte de embeddings.
- Generación de texto en portugués en entornos sin conexión: al ser un modelo base, puede usarse para continuación de texto y generación libre en aplicaciones offline donde no se requiera seguir instrucciones de chat.
- Evaluación comparativa de cuantizaciones: los dos archivos (Q6_K y Q5_K_M) permiten medir el compromiso entre tamaño (0,75 GB frente a 0,59 GB) y calidad (93,1% frente a 66,1% de sugerencias idénticas en portugués).

## Benchmarks y rendimiento

El autor publica mediciones propias de calidad de tokenización y de sugerencias frente al GGUF completo de Animateus/gemma-3-1b-pt-GGUF. No se han publicado resultados de benchmarks estándar (MMLU, HumanEval, GSM8K) en la información disponible.

| Metrica (Q6_K) | Idioma | Recortado para | Mismos tokens | Misma sugerencia | Caracteres ahorrados (completo → recortado) | Primera palabra correcta (completo → recortado) |
|---|---|---|---|---|---|---|
| Calidad | pt | si | 100,0% | 93,1% | 1,47 → 1,50 | 37,5% → 37,6% |
| Calidad | en | no | 27,7% | 53,3% | 2,26 → 2,13 | 55,3% → 52,5% |

| Metrica (Q5_K_M) | Idioma | Recortado para | Mismos tokens | Misma sugerencia | Caracteres ahorrados (completo → recortado) | Primera palabra correcta (completo → recortado) |
|---|---|---|---|---|---|---|
| Calidad | pt | si | 100,0% | 66,1% | 1,47 → 1,54 | 37,5% → 38,4% |
| Calidad | en | no | 27,7% | 42,7% | 2,26 → 2,08 | 55,3% → 51,7% |

Mediciones de rendimiento en CPU (120 pulsaciones): completo 2,1 s y 0,7 s de CPU con 339 MB de pico; recortado 2,2 s y 0,4 s de CPU con 242 MB de pico.

## Requisitos de hardware

- VRAM estimada: no requiere GPU; la inferencia en CPU usa 242 MB de pico en Q6_K según las mediciones del autor. En GPU, el archivo ocupa 0,75 GB (Q6_K) o 0,59 GB (Q5_K_M), más overhead de contexto y runtime.
- GPU recomendadas: no disponibles en la información; por tamaño, cualquier GPU con más de 1 GB de VRAM puede alojar los pesos, aunque el caso de uso declarado es CPU on-device.
- Cabe en GPU de consumo: sí, en cualquier GPU consumer moderna (RTX 3060, RTX 4090, etc.) e incluso en iGPU con suficiente memoria compartida.
- Opciones de despliegue: llama.cpp (llama-cli, llama-server), Ollama y cualquier runtime compatible con GGUF; el repositorio está marcado con endpoints_compatible.
- Latencia y throughput estimados: 2,2 s para 120 pulsaciones en CPU con Q6_K (0,4 s de CPU), según las mediciones del autor. No hay datos de throughput en tokens por segundo.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Rendimiento | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| Animateus/gemma-3-1b-pt-pt-GGUF (este) | 760.153.600 (vocab recortado a 54.043) | no disponible | 93,1% sugerencias identicas en pt (Q6_K) | gemma | GGUF, 0,75 GB (Q6_K) / 0,59 GB (Q5_K_M) |
| Animateus/gemma-3-1b-pt-GGUF | ~1B (vocab completo de 262.144) | no disponible | referencia completa; 100% de tokens en pt | gemma | GGUF, 1,01 GB (Q6_K) |
| google/gemma-3-1b-pt | ~1B (vocab completo de 262.144) | no disponible | checkpoint base oficial de Google | gemma | safetensors en Hugging Face |

La comparativa se limita a las variantes del mismo checkpoint base, ya que la información disponible no incluye otros modelos de la misma categoría con métricas comparables. Frente al GGUF completo, la versión recortada reduce el tamaño un 26% en Q6_K (0,75 GB frente a 1,01 GB) con una pérdida del 6,9% en sugerencias idénticas en portugués y una degradación notable en inglés (53,3% de sugerencias idénticas).

## Limitaciones y advertencias

- Es un checkpoint base, no instruction-tuned: debe usarse con texto plano para continuación, no con formato de chat ni instrucciones.
- El recorte de vocabulario degrada el rendimiento en idiomas distintos del portugués: en inglés solo el 27,7% de las líneas se tokenizan igual y las sugerencias idénticas caen al 53,3% (Q6_K) o 42,7% (Q5_K_M).
- Riesgo de alucinación propio de un modelo base de 1B sin ajuste; no se han publicado evaluaciones de fidelidad.
- La licencia Gemma Terms of Use impone restricciones de uso, incluida la Gemma Prohibited Use Policy; es obligatorio revisar la Sección 3.2 antes de uso comercial.
- No es una versión oficial de Google; "Gemma" es marca de Google LLC y este repositorio no está afiliado ni respaldado por Google.
- La cuantización Q5_K_M reduce el tamaño un 20% respecto a Q6_K, pero la coincidencia de sugerencias en portugués baja del 93,1% al 66,1%.
- No hay información sobre longitud de contexto, sesgos conocidos ni idiomas oficialmente soportados más allá del recorte documentado.
- El repositorio tiene muy poca tracción (371 descargas, 1 like) y fue creado en diciembre de 2026; no hay garantía de mantenimiento.

## Enlaces

- Repositorio Hugging Face: https://huggingface.co/Animateus/gemma-3-1b-pt-pt-GGUF
- Modelo base: https://huggingface.co/google/gemma-3-1b-pt
- GGUF completo de referencia: https://huggingface.co/Animateus/gemma-3-1b-pt-GGUF
- llama.cpp: https://github.com/ggml-org/llama.cpp
- TypeSeer: https://typeseer.com
- Gemma Terms of Use: https://ai.google.dev/gemma/terms
- Gemma Prohibited Use Policy: https://ai.google.dev/gemma/prohibited_use_policy
