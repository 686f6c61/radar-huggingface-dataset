# abliter8-ai/Gemma-4-31B-it-Heretic-FITQ2-3.0bpw-BASALT

## Resumen

Gemma-4-31B-it-Heretic-FITQ2-3.0bpw-BASALT es un empaquetado cuantizado del modelo Gemma 4 31B de Google, editado por pitcany para eliminar los mecanismos de rechazo ("Heretic refusal edit") y cuantizado por abliter8-ai a 3.0 bits por peso con el formato FITQ 2.0. El resultado es un contenedor nativo `.basalt` de 15,41 GB (14,35 GiB) que permite ejecutar un modelo de 31.270 millones de parámetros con ventana de contexto de 262.144 tokens en una única GPU de 16 GB de VRAM, algo imposible con los pesos originales en BF16.

El paquete incluye las matrices de texto cuantizadas a 3,0 bpw (410 matrices), los embeddings en BF16 mapeados en RAM del host (2,82 GB) y un drafter asistente de 4 capas en F8_E4M3 para decodificación especulativa. Está pensado para el motor Basalt, no para llama.cpp ni vLLM, y su relevancia radica en que demuestra que un modelo multimodal grande con contexto de 256K puede caber en hardware de consumo cuando se combinan cuantización agresiva, decodificación especulativa y offload selectivo de embeddings.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer multimodal (Gemma 4), cuantizado con FITQ 2.0 (trellis allocation) |
| Parametros totales | 31.270 millones (modelo base Gemma 4 31B) |
| Parametros activos | No disponible (no se indica que sea MoE) |
| Longitud de contexto | 262.144 tokens (modelo base); 8.192 y 16.384 tokens en las pruebas registradas |
| Tipos de cuantizacion | 3,0 bpw FITQ 2.0; codigos `fitq_q3k2p5` (213 matrices), `fitq_q4k6` (192), `fitq_q2k3p5` (80); KV cache FP8; drafter en F8_E4M3 |
| Idiomas soportados | No disponible |
| Licencia | Apache 2.0 (con enlace a la licencia de Gemma 4 de Google) |
| Formato de pesos | Contenedor nativo `.basalt` (15,41 GB, un unico archivo) |
| Tamano del repositorio | 15,4 GB (14,35 GiB) en 14 archivos |
| Libreria | basalt |
| Pipeline | image-text-to-text |

## Arquitectura y entrenamiento

El modelo base es Gemma 4 31B de Google, un transformer de 31.270 millones de parámetros con entrada de texto e imagen y ventana de contexto de 262.144 tokens. Sobre ese modelo, pitcany aplicó una edición de rechazo conocida como "Heretic" (directional ablation), que modifica la dirección de activación asociada a las respuestas de rechazo para reducir la tasa de negativas del modelo. abliter8-ai tomó esa versión y la cuantizó con FITQ 2.0, una técnica de asignación tipo trellis que reparte los bits por matriz de forma no uniforme: 213 matrices a `q3k2p5`, 192 a `q4k6` y 80 a `q2k3p5`, con una media resultante de 3,0 bpw.

La cuantización degrada la perplejidad de 60,2356 (referencia BF16) a 65,7550, con una KLD mediana de 0,0577 (media 0,3694, p90 0,7598). El paquete incluye además un drafter asistente de 4 capas en F8_E4M3 que habilita decodificación especulativa (`--spec 8`), y mantiene los embeddings `token_embd` en BF16 (2,82 GB) mapeados en memoria del host en lugar de comprimirlos. No se dispone de datos sobre el dataset de entrenamiento original de Gemma 4 ni sobre si hubo RLHF o DPO en el modelo base.

## Capacidades

- Generación de texto y razonamiento en un modelo de 31B con ventana de 262.144 tokens en el modelo base.
- Entrada multimodal de imagen y texto (pipeline `image-text-to-text`).
- Decodificación especulativa mediante drafter de 4 capas incluido en el paquete.
- Compatible con caché KV en FP8 (`--kv fp8`) para reducir el consumo de memoria en contexto largo.
- Capacidad de razonamiento evaluada en el paquete: 95,0% (38/40) en un conjunto uniforme de 4K con LCB 8/10, MATH 10/10, MMLU 10/10 e IFEval 10/10.
- La edición Heretic reduce la tasa de rechazo a un 2,5% según juicio con LLM (con un 2,5% de sobre-rechazo).
- Soporte de tool calling y agentes: no disponible en la información proporcionada.
- Capacidades multilingües: no disponible.

## Casos de uso

- Inferencia local en GPU de consumo: ejecutar un modelo de 31B con contexto largo en una RTX 5070 Ti de 16 GB usando el contenedor `.basalt` con `--kv fp8 --spec 8`, alcanzando 78,6 tok/s de entrada y 119,3 tok/s de salida en la prueba registrada.
- Procesamiento de documentos extensos: aprovechar la ventana de 262.144 tokens del modelo base para resumir o consultar contratos, informes o código fuente completos, con la limitación de que las pruebas registradas se hicieron a 8K y 16K.
- Análisis de imágenes con texto: el pipeline `image-text-to-text` permite extraer información de capturas, diagramas o documentos escaneados combinándolos con instrucciones en lenguaje natural.
- Asistentes conversacionales con baja tasa de rechazo: la edición Heretic reduce las negativas a un 2,5%, útil en aplicaciones donde el modelo base rechaza en exceso consultas legítimas; requiere revisión propia de seguridad.
- Servicio de generación con decodificación especulativa: el drafter de 4 capas incluido permite aumentar el throughput en entornos de un solo usuario o lotes pequeños, con 143,9/160,0 tok/s a 4K y B=4.
- Investigación sobre cuantización extrema: el paquete sirve para estudiar el compromiso entre bits por peso (3,0 bpw), perplejidad (65,7550 frente a 60,2356) y calidad de tareas (95% en el conjunto de 4K) en modelos multimodales grandes.
- Despliegue en DGX Spark GB10: la prueba registrada en GB10 Grace Blackwell con 128 GB de memoria unificada alcanza 28,6/24,5 tok/s a s8 (C8 59,1), útil como nodo de desarrollo con memoria unificada.

## Benchmarks y rendimiento

| Prueba | Resultado |
|---|---|
| Conjunto uniforme 4K (40 items) | 95,0% (38/40) |
| LCB | 8/10 |
| MATH | 10/10 |
| MMLU | 10/10 |
| IFEval | 10/10 |
| Rechazo (LLM-judge, n=40+40) | 2,5% dañino / 2,5% sobre-rechazo / 0,0% degenerado |
| Perplejidad FITQ 2.0 | 65,7550 (referencia BF16: 60,2356) |
| KLD media / mediana / p90 | 0,3694 / 0,0577 / 0,7598 |
| RTX 5070 Ti, s8, 8K | 78,6 / 119,3 tok/s |
| RTX 5070 Ti, s1 | 45,7 tok/s |
| RTX 5070 Ti, 4K B=4 | 143,9 / 160,0 tok/s |
| RTX 5070 Ti, 16K NIAH | PASS, 761 pp/s |
| GB10 Spark, s8 | 28,6 / 24,5 tok/s (C8 59,1) |

No se han publicado resultados de benchmarks estándar (MMLU completo, HumanEval, GSM8K) en la información disponible; los datos anteriores son los reportados por el autor en pruebas propias.

## Requisitos de hardware

- VRAM estimada: 14,3 GiB cargados en una RTX 5070 Ti de 16 GB con `--kv fp8 --spec 8`; el archivo pesa 15,41 GB (14,35 GiB) y hay que sumar la caché de contexto y los buffers del motor.
- GPU recomendadas: NVIDIA GeForce RTX 5070 Ti (16 GB GDDR7, `sm_120`) y NVIDIA GB10 Grace Blackwell Superchip (128 GB de memoria unificada). Otras GPU no están probadas, lo que no implica que no sean compatibles.
- Cabe en GPU de consumo: sí, en una RTX 5070 Ti de 16 GB, con los embeddings BF16 (2,82 GB) mapeados en RAM del host.
- Opciones de despliegue: motor Basalt (build `basalt-fitq2-7096f58500`); no se indica compatibilidad con vLLM, llama.cpp, Ollama o TGI.
- Latencia y throughput: 78,6/119,3 tok/s en RTX 5070 Ti a s8; 143,9/160,0 tok/s a 4K con B=4; 761 pp/s en 16K NIAH; 28,6/24,5 tok/s en GB10.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Cuantizacion | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| Gemma-4-31B-it-Heretic-FITQ2-3.0bpw-BASALT | 31,27B | 262.144 (base) | 3,0 bpw FITQ 2.0 | Apache 2.0 | Hugging Face, motor Basalt |
| pitcany/gemma-4-31B-it-heretic | 31,27B | 262.144 | BF16 (original) | No disponible en la informacion | Hugging Face |
| abliter8-ai/Gemma-4-31B-it-Heretic-FITQ2-3.0bpw | 31,27B | 262.144 (base) | 3,0 bpw FITQ 2.0 | Apache 2.0 | Hugging Face (modelo padre del paquete) |

La comparativa se limita a las variantes de la misma familia porque no se han proporcionado datos de modelos alternativos de otros autores. El paquete BASALT se diferencia del padre FITQ2 por incluir el contenedor nativo `.basalt` con embeddings BF16 mapeados y el drafter de 4 capas para decodificación especulativa.

## Limitaciones y advertencias

- La cuantización a 3,0 bpw eleva la perplejidad de 60,2356 a 65,7550 y produce una KLD media de 0,3694 (p90 0,7598), lo que implica degradación medible frente al modelo BF16.
- La edición Heretic elimina mecanismos de rechazo mediante ablación direccional; esto puede aumentar la probabilidad de respuestas dañinas o inapropiadas y exige filtros de seguridad propios en producción.
- El paquete solo está probado con el motor Basalt en dos configuraciones de hardware; no hay evidencia de funcionamiento en vLLM, llama.cpp, Ollama o TGI.
- Las pruebas de contexto se registraron a 8K y 16K tokens, muy por debajo de la ventana de 262.144 tokens del modelo base; el rendimiento a contextos mayores no está verificado.
- Los idiomas soportados no están documentados en la información disponible.
- La licencia declarada es Apache 2.0, pero el enlace apunta a la licencia de Gemma 4 de Google; conviene revisar los términos aplicables antes de uso comercial.
- El tamaño de descarga (14,35 GiB) no es el requisito de memoria: hay que añadir la caché de contexto y los buffers del motor.
- El modelo tiene 243 descargas y 2 likes en Hugging Face, con pruebas registradas limitadas (2 ejecuciones), por lo que la validación comunitaria es escasa.
- No se dispone de información sobre sesgos conocidos ni sobre la composición del dataset de entrenamiento original.

## Enlaces

- Hugging Face: https://huggingface.co/abliter8-ai/Gemma-4-31B-it-Heretic-FITQ2-3.0bpw-BASALT
- Modelo base (Heretic): https://huggingface.co/pitcany/gemma-4-31B-it-heretic
- Modelo padre FITQ2: https://huggingface.co/abliter8-ai/Gemma-4-31B-it-Heretic-FITQ2-3.0bpw
- Motor Basalt: https://github.com/abliter8-ai/basalt
- Colección FITQ2 · Gemma 4: https://huggingface.co/collections/abliter8-ai/fitq2-gemma-4-6b2e619516faac3c93666643
- Licencia Gemma 4: https://ai.google.dev/gemma/docs/gemma_4_license
- Archivo de pesos: https://huggingface.co/abliter8-ai/Gemma-4-31B-it-Heretic-FITQ2-3.0bpw-BASALT/blob/52a27ff28fb196b8e06e1367cf73097c89a74def/Gemma-4-31B-it-Heretic-FITQ2-3.0bpw-BASALT.basalt
- AGENTS.md: https://huggingface.co/abliter8-ai/Gemma-4-31B-it-Heretic-FITQ2-3.0bpw-BASALT/blob/main/AGENTS.md
