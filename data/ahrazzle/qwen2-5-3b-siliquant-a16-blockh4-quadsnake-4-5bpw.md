# ahrazzle/Qwen2.5-3B-Siliquant-A16-BlockH4-QuadSnake-4.5bpw

## Resumen

Qwen2.5-3B-Siliquant-A16-BlockH4-QuadSnake-4.5bpw es una versión cuantizada del modelo Qwen2.5-3B (3.000 millones de parámetros, arquitectura Qwen2) publicada por el usuario ahrazzle bajo el sello Moissanite Labs / Foundation-0. El checkpoint comprime las 252 capas lineales del transformer sobre una retícula entera de 16 dimensiones (A_16) codificada con un código de Hamming extendido [16,11,4], aplicando además una rotación Hadamard por bloques de 4 pesos y una permutación serpentina de columnas denominada QuadSnake.

El resultado es un checkpoint de 2,27 GiB con un ancho de bits efectivo de 5,2390 bpw, lo que supone una compresión de 3,0540x sobre los pesos cuantizados y 2,5293x sobre el total del modelo. La motivación es doble: reducir el coste de almacenamiento e inferencia de un modelo de 3B manteniendo alta fidelidad respecto al BF16 original (PPL de WikiText-2 de 11,0636 frente a 10,9702 en BF16, con un 92,69 % de coincidencia top-1), y demostrar un formato de cuantización con corrección de errores verificable (0 errores de síndrome en 173.408.256 bloques).

Es relevante ahora porque propone un enfoque poco habitual en cuantización de LLM: en lugar de escalar por bloques con enteros de 4 bits, usa codificación reticular con redundancia algebraica y almacenamiento exacto de escalas en IEEE-754, lo que permite auditar la integridad del checkpoint. Está pensado para evaluación en investigación y para inferencia cuantizada con `transformers`, no para servir en producción.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer Qwen2 (`qwen2`, `tie_word_embeddings=True`) |
| Parametros totales | 2.050.986.216 (según metadatos del Hub); 2.774.532.096 pesos en las 252 capas lineales cuantizadas |
| Parametros activos | No aplica (modelo denso) |
| Longitud de contexto | No disponible en la información proporcionada |
| Tipos de cuantizacion | Retícula A_16 con código Extended Hamming [16,11,4] (`qham11`, 0,6875 bpw), cocientes empaquetados en bytes mínimos (`qquot`, 2-4 bits), lista dispersa CSR de desbordamientos, escalas exactas en IEEE-754; objetivo 4,5 bpw, efectivo 5,2390 bpw |
| Idiomas soportados | Inglés (`en`) |
| Licencia | Qwen Research Licence (heredada del modelo base) |
| Formato de pesos | safetensors con `custom_code` (formato `A16-HF-v1`), 8-bit |

## Arquitectura y entrenamiento

El modelo hereda la arquitectura Qwen2 del base Qwen/Qwen2.5-3B, con embeddings y `lm_head` atados (`tie_word_embeddings=True`). La cuantización actúa sobre 252 capas lineales con tamaño de grupo g=128 y un objetivo de 4,5 bpw. Cada vector de 16 pesos se proyecta sobre la retícula A_16 = 2Z^16 + C_[16,11,4]: se almacenan 11 bits sistemáticos por grupo y las 5 coordenadas de paridad se reconstruyen con el código Extended Hamming [16,11,4] (qham11). Los cocientes se empaquetan en bytes mínimos con `k_bits` en {2,3,4} de forma adaptativa por capa, y los valores fuera del rango común se guardan en una lista dispersa CSR (`qov_rowptr`, `qov_col`, `qov_val`) en lugar de ensanchar todas las entradas.

Antes del redondeo, cada bloque de 4 pesos se mezcla con una transformada Hadamard de 4 puntos (Block-H4), de modo que un peso grande se reparte entre las coordenadas del bloque. Las columnas se asignan a sub-bloques en orden serpentino QuadSnake en lugar de izquierda a derecha, alternando columnas pesadas entre sub-bloques. Las escalas de bloque y de columna se guardan como patrones de bits enteros IEEE-754 (`scales_fp16_bits`, `colscale_fp32_bits`) para evitar truncamientos silenciosos de mantisa al convertir a BF16. Embeddings, `lm_head`, pesos de RMSNorm y sesgos permanecen en `bfloat16` sin tocar.

La calibración utilizó 6.144 tokens de validación de WikiText-2 disjuntos. No se indica en la información disponible si hubo entrenamiento adicional, RLHF o DPO; el proceso descrito es exclusivamente de cuantización post-entrenamiento. El autor reporta 0 errores de síndrome en 173.408.256 bloques A_16, lo que valida la integridad del empaquetado SECDED.

## Capacidades

- Generación de texto en inglés mediante `transformers` con `from_pretrained` estándar, sin compilación CUDA personalizada.
- Razonamiento y generación de código heredados del base Qwen2.5-3B, con preservación medida en CPython (PPL 3,1666 frente a 3,1119 en BF16, 94,94 % de coincidencia top-1).
- Ejecución en CPU o CUDA; los kernels PTX y AVX-512 incluidos son implementaciones de referencia.
- Permutaciones QuadSnake en tiempo de ejecución mediante gathers, salvo que se usen kernels fusionados de gather.
- Soporte de `tool calling`, agentes o modo thinking: no disponible en la información proporcionada (depende del base Qwen2.5-3B, pero no se documenta aquí).
- Capacidades multilingües: limitadas al inglés según la model card.
- Visión y audio: no disponibles.

## Casos de uso

- Evaluación de investigación en cuantización reticular: el checkpoint permite reproducir las métricas de fidelidad (PPL de WikiText-2 y CPython, KL y coincidencia top-1) y comparar recetas Block-H4, Block-H2, orden global y QuadSnake con el mismo base.
- Auditoría de integridad de checkpoints: el esquema SECDED con 0 errores de síndrome en 173.408.256 bloques sirve para validar pipelines de empaquetado y detección de corrupción en pesos almacenados.
- Inferencia en equipos con poca VRAM: al ocupar 2,27 GiB en disco y ~2,5 GiB en memoria, un modelo de 3B cabe en GPUs consumer de 6-8 GB o incluso en CPU, útil para pruebas locales de generación de texto en inglés.
- Prototipado de formatos de cuantización: los scripts de `Moissanite-Labs/quant` permiten empaquetar y verificar otros modelos con el mismo formato `A16-HF-v1`, usando este checkpoint como referencia.
- Docencia y divulgación técnica: ilustra de forma concreta conceptos de retículas, códigos de Hamming, transformadas Hadamard y permutaciones de columnas aplicados a pesos de LLM.
- Benchmarking de kernels: los kernels PTX y AVX-512 de referencia permiten medir el coste de los gathers de QuadSnake frente a kernels fusionados en CPU y GPU.
- Evaluación comparativa de fidelidad en código: el subconjunto CPython con PPL 3,1666 permite estudiar cuánto degrada la cuantización a 4,5 bpw la generación de código respecto a BF16.

## Benchmarks y rendimiento

| Metrica | Modelo cuantizado | BF16 (Qwen2.5-3B) | Diferencia |
|---|---|---|---|
| WikiText-2 PPL | 11,063591 | 10,970193 | +0,85 % |
| WikiText-2 KL | 0,023154 | — | — |
| WikiText-2 top-1 agreement | 92,6859 % | 100 % | -7,31 pp |
| CPython PPL | 3,166559 | 3,111936 | +1,76 % |
| CPython KL | 0,020494 | — | — |
| CPython top-1 agreement | 94,9364 % | 100 % | -5,06 pp |
| Errores de síndrome | 0 / 173.408.256 bloques | — | — |

Comparativas internas reportadas por el autor: frente a Block-H2 mejora un 4,24 % en PPL de WikiText-2 y un 10,80 % en CPython; frente a orden global mejora un 11,03 %; frente a Block-H4 sin permutar mejora un 6,54 %. No se han publicado resultados de benchmarks estándar (MMLU, HumanEval, GSM8K) en la información disponible.

## Requisitos de hardware

- VRAM estimada para inferencia: ~2,5-3 GB en BF16 para pesos no cuantizados (embeddings, `lm_head`, RMSNorm, sesgos) más el checkpoint de 2,27 GiB; en la práctica, entre 3 y 4 GB con overhead de activaciones y KV cache.
- GPU recomendadas: cualquier GPU con 6 GB o más (RTX 3060, RTX 4060, RTX 4070, RTX 4090); en centros de datos, A100, H100 o L40S con holgura.
- Cabe en GPU consumer: sí, en RTX 3060 6 GB, RTX 4060 8 GB, RTX 4070 y superiores; también en CPU con AVX-512 gracias a los kernels de referencia.
- Opciones de despliegue: `transformers` con `custom_code` y `from_pretrained` (soporte nativo del formato `A16-HF-v1`). No se documenta soporte para vLLM, llama.cpp, Ollama ni TGI, al no existir conversión a GGUF.
- Latencia y throughput: no disponibles en la información proporcionada. El autor advierte que las permutaciones QuadSnake requieren gathers en tiempo de ejecución salvo que se usen kernels fusionados, lo que penaliza la latencia respecto a un formato sin permutación.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Formato / bits | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| Qwen2.5-3B-Siliquant-A16-BlockH4-QuadSnake-4.5bpw | 2,05B (metadatos Hub) | No disponible | A16-HF-v1, 5,2390 bpw efectivos | Qwen Research | Hugging Face, 742 descargas |
| Qwen/Qwen2.5-3B (BF16) | 3,09B | 32.768 tokens (según documentación del base) | safetensors BF16 | Qwen Research | Hugging Face |
| Qwen2.5-3B-A16-BlockH4-QuadSnake-4.5bpw-mlabs (referencia del autor) | No disponible | No disponible | A16-HF-v1 | Qwen Research | Hugging Face (enlace en la model card) |
| Cuantizaciones GGUF de Qwen2.5-3B (p. ej. Q4_K_M) | ~3B | 32.768 tokens | GGUF, ~4-5 bpw | Qwen Research | Hugging Face / llama.cpp |

La ventaja del modelo frente a cuantizaciones GGUF es la corrección de errores verificable y el almacenamiento exacto de escalas; la desventaja es la falta de soporte en motores de inferencia populares como llama.cpp o vLLM, y el coste de los gathers de QuadSnake.

## Limitaciones y advertencias

- Licencia Qwen Research heredada: restringe el uso comercial; es necesario revisar los términos en el enlace de licencia del base antes de cualquier despliegue productivo.
- El autor indica explícitamente que el modelo es para evaluación en investigación e inferencia cuantizada con `transformers`, no para servir en producción.
- Solo soporta inglés según la model card; no hay datos de rendimiento en otros idiomas.
- Riesgo de alucinación y sesgos heredados de Qwen2.5-3B, no evaluados en esta ficha; la cuantización añade una pérdida de fidelidad del 7,31 % en coincidencia top-1 sobre WikiText-2 y del 5,06 % en CPython.
- Las permutaciones QuadSnake requieren gathers en tiempo de ejecución si no se usan kernels fusionados, lo que puede degradar la latencia.
- Los kernels PTX y AVX-512 incluidos son implementaciones de referencia, no optimizadas para producción.
- No hay soporte documentado en vLLM, llama.cpp, Ollama ni TGI, ni conversión a GGUF.
- La longitud de contexto no se especifica en la información proporcionada; debe consultarse la del base Qwen2.5-3B.
- La calibración se limitó a 6.144 tokens de WikiText-2, por lo que el comportamiento en dominios alejados del inglés generalista no está validado.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/ahrazzle/Qwen2.5-3B-Siliquant-A16-BlockH4-QuadSnake-4.5bpw
- Modelo base Qwen2.5-3B: https://huggingface.co/Qwen/Qwen2.5-3B
- Licencia Qwen Research: https://huggingface.co/Qwen/Qwen2.5-3B/blob/main/LICENSE
- Repositorio de cuantización Moissanite-Labs/quant: https://github.com/Moissanite-Labs/quant
- Colección "Best-in-class standard stack": https://huggingface.co/collections/ahrazzle/best-in-class-standard-stack-6b060e6988afd65942cd7768
- Variante de referencia en Hugging Face: https://huggingface.co/ahrazzle/Qwen2.5-3B-A16-BlockH4-QuadSnake-4.5bpw-mlabs
- Perfil del autor: https://huggingface.co/ahrazzle
