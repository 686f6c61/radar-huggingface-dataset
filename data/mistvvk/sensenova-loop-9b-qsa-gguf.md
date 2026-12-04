# MistVVK/SenseNova-Loop-9B-QSA-GGUF

## Resumen

SenseNova-Loop-9B-QSA-GGUF es una conversión no oficial del modelo multimodal SenseNova-Loop-9B (desarrollado por SenseNova) a formato GGUF, publicada por el usuario MistVVK. Sobre los pesos oficiales se han añadido 70 tensores FP32 de indexadores QSA entrenados específicamente para este modelo, lo que habilita atención dispersa por bloques en las 14 ejecuciones de atención completa del modelo. El resultado es una familia de cuatro cuantizaciones (BF16, Q8_0, Q5_K_M y Q4_K_M) con unos 9.236 millones de parámetros totales y licencia Apache-2.0.

El modelo base emplea una arquitectura de transformer con bucles ("looped transformer"): ejecuta 32 capas decodificadoras distintas un total de 56 veces, lo que le permite profundidad efectiva elevada con un coste de parámetros contenido. Es multimodal (image-text-to-text), soporta inglés y chino, y está pensado para conversación y generación de texto con entrada de imagen.

La relevancia de esta conversión radica en el trabajo de ingeniería: los indexadores QSA permiten seleccionar los mejores 512 bloques de 4 tokens (2048 tokens) más el bloque causal actual, reduciendo el coste de atención en contextos largos. Además, incluye un fichero de calibración Twindex (.twx) para descarga opcional de índices comprimidos, con ganancias medidas de hasta 1,84x en barridos de atención a 262K tokens. Todo el proceso de exportación está verificado byte a byte y los scripts son públicos.

## Especificaciones técnicas

| Parámetro | Valor |
|---|---|
| Arquitectura | Transformer con bucles (looped transformer), multimodal image-text-to-text, con indexadores QSA de atención dispersa |
| Parámetros totales | 9.236.945.536 (9,24B) |
| Parámetros activos | No aplica (no es MoE) |
| Longitud de contexto | Hasta 262K tokens en las pruebas de barrido de atención; ventana operativa no especificada explícitamente en la información disponible |
| Tipos de cuantización | BF16, Q8_0, Q5_K_M, Q4_K_M |
| Idiomas soportados | Inglés (en), chino (zh) |
| Licencia | Apache-2.0 |
| Formato de pesos | GGUF (safetensors para el modelo base) |

## Arquitectura y entrenamiento

El modelo base es un transformer con bucles: 32 capas decodificadoras distintas se ejecutan 56 veces, de las cuales 14 corresponden a ejecuciones de atención completa. Sobre esas 14 ejecuciones se ha añadido un indexador QSA independiente por ejecución, entrenado desde la atención densa del modelo de referencia BF16. Cada indexador puntúa bloques de 4 tokens y el runtime selecciona los 512 mejores bloques completos (2048 tokens) junto con el bloque causal actual. Los tensores del indexador se almacenan como `blk.<execution>.indexer.*` en orden de ejecución, con los pesos `q_norm`, `k_norm` y `k_block_norm` guardados como `1 + w`. Los metadatos registran cuatro cabezas de indexador, ancho de clave 128, ancho RoPE del indexador 64, bloque de 4 tokens, presupuesto de 2048 tokens y el SHA-256 del indexador.

Los indexadores se entrenaron con datos de fineweb-edu sample-10BT (ODC-By 1.0) y no son copias de los indexadores de otros modelos QSA. El método QSA proviene de la investigación de Qwen y del código `research/qsa/` del repositorio higa2515/Qwen3.8-27B-QSA-BF16, mientras que el método Twindex se describe en el paper arXiv:2611.25078. La calibración Twindex emplea PCA equilibrada con Hadamard sobre la métrica de consulta, con `reg = 1e-6` y una varianza explicada media del 98,21%. El proceso de exportación y calibración está documentado y verificado: cada fichero se generó dos veces y se comparó byte a byte, y la selección de índices se contrastó con registros de referencia en 896 posiciones (14 ejecuciones × 64), con solo cinco discrepancias menores aceptadas como límite conocido.

## Capacidades

- Generación de texto y conversación multi-turno en inglés y chino.
- Comprensión de imágenes y texto combinados (pipeline image-text-to-text), usando el proyector oficial `mmproj-SenseNova-Loop-9B-F16.gguf`.
- Atención dispersa por bloques mediante indexadores QSA, con selección de los mejores 512 bloques de 4 tokens más el bloque causal actual.
- Decodificación especulativa opcional (`--spec 3`), con una tasa de aceptación medida del 55,0% (66 de 120 borradores) en un caso de 128 tokens.
- Descarga opcional de índices comprimidos con Twindex (`XESTRATA_TWINDEX=1`), con fichero de calibración `.twx`.
- Modo de atención densa alternativo sobre el mismo fichero (`XESTRATA_SENSENOVA_QSA_DENSE=1`).
- No se menciona soporte de tool calling, function calling ni razonamiento multi-paso en la información disponible.

## Casos de uso

- Conversación multimodal de contexto largo: el modelo puede procesar imágenes junto con texto en conversaciones extensas, y los indexadores QSA reducen el coste de atención cuando el contexto crece, lo que lo hace adecuado para asistentes que acumulan historial largo.
- Procesamiento de documentos con imágenes: al aceptar entradas image-text-to-text, puede emplearse para extraer información de capturas, diagramas o páginas escaneadas combinadas con instrucciones textuales.
- Despliegue en hardware de consumo: las cuantizaciones Q4_K_M (5,97 GB) y Q5_K_M (6,82 GB) permiten ejecutar el modelo en GPUs consumer con VRAM moderada, usando el motor XeStrata o llama.cpp.
- Servicio de inferencia con contexto de 128K-262K: las pruebas de Twindex muestran barridos de atención de 1,41x a 128K y 1,84x a 262K en una AMD Radeon RX 9060 XT, lo que resulta útil para servir ventanas largas con menor latencia.
- Investigación sobre atención dispersa: el repositorio incluye scripts de exportación y calibración, lo que permite reproducir y validar el proceso QSA y Twindex sobre el modelo base.
- Evaluación comparativa de cuantizaciones: al ofrecer BF16, Q8_0, Q5_K_M y Q4_K_M con hashes verificados, sirve para medir el impacto de la cuantización en la calidad de salida y en la selección de índices.
- Generación de texto bilingüe inglés-chino: adecuado para aplicaciones de traducción o atención al cliente en esos dos idiomas, aunque no cubre otras lenguas.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks estándar (MMLU, HumanEval, GSM8K, etc.) en la información disponible. Los datos de rendimiento proporcionados son mediciones internas del proceso de conversión y de Twindex:

| Prueba | Resultado |
|---|---|
| Aceptación de decodificación especulativa (128 tokens) | 66/120 borradores aceptados (55,0%) |
| Coincidencia de selección de índices QSA | 891/896 posiciones exactas; 5 con un bloque de más y otro de menos |
| RMS relativo de puntuaciones del indexador | 4,640e-6 a 4,457e-5 |
| Varianza explicada media (PCA Twindex) | 98,21% |
| Masa de atención retenida @1280 con Q4_K_M | 99,53% (fp16/int8) y 99,44% (nvfp4) a 128K; 99,97% y 99,96% a 64K |
| Aceleración Twindex en barrido de atención (RX 9060 XT, nq=1) | 1,41x a 128K (1,886 → 1,338 ms); 1,84x a 262K (3,185 → 1,729 ms) |
| Barrido QSA en vivo a 262K | 3,729 → 2,954 ms con +410 MiB de VRAM libre |
| KL media a 128K (128 filas) | 0,003066 (97,66% de coincidencia top-1) |

## Requisitos de hardware

- VRAM estimada para inferencia: BF16 requiere unos 18,6 GB solo para pesos; Q8_0 unos 9,9 GB; Q5_K_M unos 6,8 GB; Q4_K_M unos 6,0 GB. Hay que añadir el proyector multimodal y la caché KV, que crece con el contexto.
- GPU recomendadas: para BF16, GPUs de 24 GB o más (RTX 4090, A100 40GB, H100). Para Q8_0, GPUs de 12-16 GB. Para Q5_K_M y Q4_K_M, GPUs de 8-10 GB pueden ser suficientes para contextos moderados.
- Cabe en GPU consumer: sí, con Q4_K_M o Q5_K_M en tarjetas de 8 GB o más, siempre que el contexto no sea muy largo.
- Opciones de despliegue: el motor XeStrata (LGPL-3.0-or-later) con `./setup.sh --family sensenova-loop-qsa --model Q4_K_M`; al ser GGUF, también es compatible con llama.cpp y presumiblemente con Ollama, aunque la información solo documenta XeStrata y llama.cpp implícitamente.
- Latencia y throughput: las mediciones de Twindex en una AMD Radeon RX 9060 XT muestran barridos de atención de 1,338 ms a 128K y 1,729 ms a 262K con `nq=1`. No se proporcionan cifras de throughput de generación (tokens/s).

## Comparativa con modelos similares

No se dispone de datos de benchmarks del modelo base ni de alternativas comparables en la información proporcionada, por lo que la comparación se limita a características estructurales:

| Modelo | Parámetros | Contexto | Licencia | Formato | Notas |
|---|---|---|---|---|---|
| SenseNova-Loop-9B-QSA-GGUF | 9,24B | Hasta 262K en pruebas | Apache-2.0 | GGUF | Conversión no oficial con QSA y Twindex |
| SenseNova-Loop-9B (oficial) | 9,24B | No disponible | Apache-2.0 | Safetensors, GGUF | Modelo base sin indexadores QSA |
| Qwen3.8-27B-QSA-BF16 | 27B (aproximado por el nombre) | No disponible | Apache-2.0 | BF16 | Fuente del método QSA; no es comparable en tamaño |

No se dispone de información sobre otros modelos de 9B multimodales con atención dispersa para una comparación más detallada.

## Limitaciones y advertencias

- Es una conversión no oficial: no está respaldada por SenseNova y los indexadores QSA fueron entrenados por el autor de la conversión, no por el equipo original.
- Solo soporta inglés y chino; no hay cobertura de otros idiomas.
- No se documentan capacidades de tool calling, function calling ni agentes; no deben asumirse.
- Riesgo de alucinación inherente a los modelos generativos; no se han publicado evaluaciones de fidelidad.
- La selección de índices QSA presenta cinco discrepancias menores en 896 posiciones, aceptadas como límite conocido; la causa (diferencias de `pow` entre dispositivo y CPU) no se estableció con certeza.
- La decodificación especulativa está desactivada por defecto y su tasa de aceptación medida (55,0%) es moderada.
- El uso comercial está permitido por la licencia Apache-2.0, pero el motor XeStrata es LGPL-3.0-or-later, lo que impone obligaciones adicionales si se distribuye modificado.
- El repositorio ocupa 41,3 GB, lo que exige espacio de almacenamiento considerable para descargar todas las cuantizaciones.
- No se han publicado benchmarks estándar, por lo que la calidad del modelo base y del efecto de QSA en tareas downstream no está cuantificada.

## Enlaces

- Repositorio Hugging Face: https://huggingface.co/MistVVK/SenseNova-Loop-9B-QSA-GGUF
- Modelo base oficial: https://huggingface.co/sensenova/SenseNova-Loop-9B
- GGUF oficial del modelo base: https://huggingface.co/sensenova/SenseNova-Loop-9B-GGUF
- Motor XeStrata: https://github.com/MistVVK/XeStrata
- Scripts de exportación y calibración: https://github.com/MistVVK/llm-weight-tools
- Repositorio QSA de referencia: https://huggingface.co/higa2515/Qwen3.8-27B-QSA-BF16
- Paper Twindex: arXiv:2611.25078
- Paper del modelo base: arXiv:2611.25078 (referenciado en los tags; no se dispone de enlace directo adicional)
