# ajgazin/Qwen3.8-27B-Heretic-unsloth-UD-Q5_K_M-GGUF

## Resumen

Este repositorio no contiene un modelo entrenado desde cero, sino una cuantización GGUF dinámica de un derivado "abliterated" (sin censura) del Qwen3.8-27B. El autor, ajgazin, parte del BF16 de llmfan46 —que aplica una ablación ortogonal preservadora de magnitud (MPOA, variante Heretic v2.0.0.dev0) sobre el Qwen3.8-27B original de Alibaba— y lo recuantiza con el layout per-tensor de Unsloth Dynamic v3.0 y una importance matrix. El resultado son ficheros más pequeños y con menor divergencia KL que los K-quants estáticos equivalentes del repositorio fuente.

El modelo subyacente es un transformer denso de 27.320.697.856 parámetros (unos 27,3 mil millones), multimodal nativo (visión-lenguaje) con 15 tensores MTP (multi-token prediction) preservados y un proyector visual separado en `mmproj-BF16.gguf`. La licencia declarada es Apache-2.0, heredada del Qwen3.8-27B original.

Su relevancia práctica es doble: por un lado, ofrece una vía de ejecución local en llama.cpp con calidad cercana al BF16 para GPUs de 24-32 GB; por otro, documenta de forma reproducible la metodología de cuantización dinámica (fichero `tensor_types.tsv`, regex ancladas, imatrix de Unsloth) y publica mediciones de divergencia KL que permiten comparar métodos de cuantización con rigor.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer denso multimodal (visión-lenguaje) con MTP; derivado de Qwen3.8-27B |
| Parametros totales | 27.320.697.856 (~27,3 B) |
| Parametros activos | No aplica (modelo denso, no MoE) |
| Longitud de contexto | No disponible en la informacion proporcionada (los ejemplos de uso emplean `-c 8192`) |
| Tipos de cuantizacion | UD-Q4_K_XL, UD-Q5_K_M, UD-Q6_K_XL, UD-Q8_K_XL (layout dinámico per-tensor Unsloth v3.0 + imatrix) |
| Idiomas soportados | No disponible |
| Licencia | Apache-2.0 |
| Formato de pesos | GGUF (llama.cpp); proyector visual en GGUF BF16 separado |

## Arquitectura y entrenamiento

La arquitectura es la del Qwen3.8-27B: un transformer denso de ~27,3 B parámetros con capacidad multimodal nativa (el codificador visual reside en `mmproj-BF16.gguf` y es opcional para uso solo texto). El modelo incorpora 15 tensores de multi-token prediction (MTP), que en esta cuantización se preservan íntegramente. Sobre los pesos originales, llmfan46 aplicó una ablación MPOA (Magnitude-Preserving Orthogonal Ablation) en su variante Heretic v2.0.0.dev0, que elimina direcciones de rechazo del espacio de activaciones preservando la magnitud de los pesos; el proyector visual no se modifica.

El trabajo de este repositorio es exclusivamente de cuantización: se usa `llama-quantize --allow-requantize` con la `imatrix_unsloth.gguf` publicada por Unsloth y un `--tensor-type-file` per-tensor generado a partir del GGUF de Unsloth del modelo original del mismo tamaño. El layout se verifica idéntico al de su homólogo Unsloth (866/866 tensores, 0 discrepancias de tipo). La imatrix se calibró sobre el modelo original no abliterated; el autor justifica su validez como proxy de importancia por la proximidad entre ambos. No se dispone de datos sobre el volumen o composición del dataset de entrenamiento original en la información proporcionada.

## Capacidades

- Generación de texto conversacional multi-turno en llama.cpp.
- Razonamiento con modo "thinking" (la model card recomienda `temperature 1.0, top_p 0.95, top_k 20, min_p 0.0` para ese modo).
- Entrada de imagen y vídeo mediante el proyector visual opcional `mmproj-BF16.gguf` y `llama-mtmd-cli`.
- Predicción multi-token (MTP) con los 15 tensores preservados, lo que habilita decodificación especulativa en runtimes que la soporten.
- Comportamiento sin censura (abliterated): menor tendencia a rechazar peticiones, orientado a investigación y generación creativa sin filtros.
- Compatibilidad con endpoints (`endpoints_compatible` en los tags) para servir el modelo tras una API.
- Capacidades de código, matemáticas y tool calling: no confirmadas explícitamente en la información proporcionada, aunque plausibles por herencia del modelo base Qwen3.8.

## Casos de uso

- Investigación sobre alineación y ablación: el modelo permite estudiar cómo la MPOA afecta al comportamiento de rechazo manteniendo el resto de capacidades, comparando directamente contra el Qwen3.8-27B original con la misma cuantización.
- Evaluación de métodos de cuantización: el repositorio incluye el protocolo completo (imatrix, `tensor_types.tsv`, medición de KLD sobre wikitext-2 con `-c 8192` y KV en f16), lo que sirve como caso reproducible para comparar cuantización dinámica frente a estática.
- Generación creativa sin filtros en local: escritura de ficción, guiones o material editorial con temáticas sensibles que los modelos alineados rechazan, ejecutando el GGUF en una estación de trabajo con GPU de 24 GB (UD-Q4_K_XL, 16,4 GiB).
- Procesamiento de documentos con imágenes en local: con `mmproj-BF16.gguf` y `llama-mtmd-cli` se pueden extraer descripciones o responder preguntas sobre capturas, diagramas o fotogramas de vídeo sin enviar datos a la nube.
- Asistente personal privado: despliegue con llama.cpp u Ollama en hardware propio, sin telemetría externa, adecuado para entornos con requisitos de confidencialidad.
- Prototipado de agentes con decodificación especulativa: los tensores MTP preservados permiten experimentar con generación acelerada en runtimes que implementen MTP, útil para medir latencia en pipelines de agentes.
- Base para fine-tuning o merge: al ser Apache-2.0 y estar disponible en BF16 en el repositorio de llmfan46, puede servir de punto de partida para adaptaciones con LoRA.

## Benchmarks y rendimiento

El autor publica una medición de divergencia KL frente a una referencia Unsloth Q8_0 no abliterated (wikitext-2 test, `-c 8192`, KV en f16; suelo de autocontrol: KLD media 0,000000, top-1 99,994 %). La comparación aísla el método de cuantización porque ambas Q5 portan la misma ablación:

| Q5 del modelo Heretic | KLD media | KLD mediana | KLD p99 | Mismo top-1 | Tamano |
|---|---:|---:|---:|---:|---:|
| Este repo (Unsloth dynamic) | 0,070421 | 0,008692 | 0,898 | 92,327 % | 18,4 GiB |
| Q5_K_M estatico (repo fuente) | 0,076442 | 0,010440 | 0,985 | 91,886 % | 18,7 GiB |

Como referencia adicional, el Q5 dinámico de Unsloth sobre el modelo original no abliterated obtiene 0,021978 de KLD media y 96,933 % de top-1 frente a la misma base; según el autor, el resto de la divergencia de este modelo corresponde a la ablación intencionada, no a la cuantización. No se han publicado resultados de benchmarks de tareas (MMLU, HumanEval, GSM8K) en la información disponible.

## Requisitos de hardware

- VRAM estimada: UD-Q4_K_XL 16,4 GiB; UD-Q5_K_M 18,4 GiB; UD-Q6_K_XL 23,6 GiB; UD-Q8_K_XL 29,3 GiB. El proyector visual añade 0,9 GiB si se usa entrada de imagen o vídeo.
- GPUs recomendadas: RTX 4090 o RTX 3090 (24 GB) para UD-Q4_K_XL con contexto amplio; GPUs de 32 GB (RTX 5090, A100 40 GB, L40S) para UD-Q6_K_XL; UD-Q8_K_XL requiere más de 32 GB de VRAM o descarga parcial a CPU.
- Cabe en GPU de consumo: sí, las variantes Q4 y Q5 en tarjetas de 24 GB; la Q6 en 32 GB.
- Opciones de despliegue: llama.cpp (`llama-cli`, `llama-mtmd-cli`), Ollama y cualquier runtime compatible con GGUF; los tags indican compatibilidad con endpoints.
- Latencia y throughput: no disponibles en la información proporcionada. El uso de MTP puede reducir la latencia de decodificación en runtimes que lo implementen, pero no se aportan cifras.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Cuantizacion | Licencia | Notas |
|---|---|---|---|---|---|
| Este repo (Qwen3.8-27B Heretic UD-Q5_K_M) | ~27,3 B | no disponible | GGUF dinámico Q5_K_M, 18,4 GiB | Apache-2.0 | Sin censura, MTP y visión preservados, KLD media 0,0704 |
| llmfan46/Qwen3.8-27B-Ultra-Uncensored-Heretic-Native-MTP-Preserved | ~27,3 B | no disponible | BF16 y K-quants estáticos | Apache-2.0 | Fuente de la ablación; su Q5 estático tiene mayor KLD (0,0764) y mayor tamaño (18,7 GiB) |
| Qwen/Qwen3.8-27B (original) | ~27,3 B | no disponible | BF16 y GGUF Unsloth | Apache-2.0 | Alineado (con rechazos); su Q5 dinámico logra KLD media 0,0220 |
| Alternativas de ~27-32 B sin censura | no disponible | no disponible | no disponible | no disponible | No se dispone de datos verificables en la informacion proporcionada |

## Limitaciones y advertencias

- La ablación elimina mecanismos de rechazo: el modelo puede producir contenido sensible, ofensivo o inseguro sin advertir. No es adecuado para aplicaciones de cara al público sin filtros externos.
- Riesgo de alucinación propio de un modelo de ~27 B, agravado por la pérdida de alineación: no se debe confiar en él para información factual sin verificación.
- La divergencia KL medida (0,0704 de media, p99 de 0,898) implica degradación respecto al BF16, especialmente en la cola de la distribución; para tareas sensibles a la precisión conviene usar UD-Q6_K_XL o UD-Q8_K_XL.
- La imatrix se calibró sobre el modelo original no abliterated; es una aproximación razonable, pero no óptima para los pesos ablacionados.
- Idiomas soportados no documentados en este repositorio; la cobertura multilingüe depende del modelo base.
- Longitud de contexto no especificada; los ejemplos usan 8192 tokens y no hay confirmación de la ventana máxima efectiva tras la cuantización.
- Licencia Apache-2.0 permite uso comercial, pero el usuario asume la responsabilidad legal y ética del contenido generado sin filtros.
- El repositorio ocupa 95 GB y contiene varias cuantizaciones; conviene descargar solo el fichero necesario.

## Enlaces

- Repositorio Hugging Face: https://huggingface.co/ajgazin/Qwen3.8-27B-Heretic-unsloth-UD-Q5_K_M-GGUF
- Modelo base (abliterated, BF16): https://huggingface.co/llmfan46/Qwen3.8-27B-Ultra-Uncensored-Heretic-Native-MTP-Preserved
- Modelo original: https://huggingface.co/Qwen/Qwen3.8-27B
- Unsloth (layout dinámico e imatrix): https://huggingface.co/unsloth
- llama.cpp (runtime GGUF): https://github.com/ggml-org/llama.cpp
