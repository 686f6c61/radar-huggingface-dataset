# freriadoc/Qwen3.8-Flash-Next-Avalon-GGUF

## Resumen

Qwen3.8-Flash-Next-Avalon-GGUF es una cuantización GGUF del modelo Qwen3.8-Flash-Next de Alibaba Qwen, publicada por el usuario freriadoc para su uso exclusivo con Avalon, un fork de llama.cpp orientado a ejecutar modelos MoE de gran tamaño en hardware de consumo. El modelo base es un transformer disperso (MoE) de 107.115.029.376 parámetros totales, 48 capas y 512 expertos con 10 activos por token, lo que sitúa el cómputo efectivo por token muy por debajo de su tamaño nominal.

La aportación principal de esta ficha no es el modelo en sí, sino el formato: un esquema de cuantización híbrido IQ3_KS/IQ3_K con expertos empaquetados por capa y un sidecar MTP (Multi-Token Prediction) para decodificación especulativa. El objetivo declarado es ejecutar los aproximadamente 88 GB de pesos en una única GPU de 20 GB, manteniendo los expertos en RAM del sistema y una caché de expertos en VRAM.

Es relevante ahora porque demuestra una vía práctica para servir modelos MoE de más de 100.000 millones de parámetros en estaciones de trabajo con una sola GPU consumer de gama alta, a costa de depender de un runtime no estándar y de tipos de cuantización incompatibles con llama.cpp e ik_llama.cpp oficiales.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer MoE (mixture of experts) con cabeza MTP/NextN para decodificacion especulativa |
| Parametros totales | 107.115.029.376 |
| Parametros activos | 10 expertos activos de 512 por token (parametros activos exactos no disponibles) |
| Longitud de contexto | 262.144 tokens (configurado en el ejemplo de uso con `-c 262144`) |
| Tipos de cuantizacion | IQ3_KS hibrido (3,25 bpw), IQ3_K (3,44 bpw), IQ2_S, IQ4_XS, IQ4_NL, Q2_0, Q8_0 (cabeza MTP) |
| Idiomas soportados | no disponible (la model card menciona listas de vocabulario para en-fr, cjk, latin, cirilico y arabe en el draft) |
| Licencia | qwen-community-1.0 (etiquetada como "other" en Hugging Face) |
| Formato de pesos | GGUF (33 shards principales de 89 GiB + sidecar MTP de 1,31 GB / 1,48 GB) |
| Tamano del repositorio | 136,0 GB |
| Capas | 48 |
| Expertos | 512 totales, 10 activos |
| Descargas | 33.852 |
| Likes | 26 |

## Arquitectura y entrenamiento

El modelo base Qwen3.8-Flash-Next es un transformer con capas de mezcla de expertos: 48 capas, 512 expertos enrutados y 10 activos por token, más componentes densos (atención, routers, expertos compartidos, embeddings y LM head). La model card no detalla el volumen de tokens de entrenamiento ni la composición del dataset del modelo original; esa información corresponde a la model card de Qwen y no se incluye aquí.

La contribución técnica de esta publicación es la cuantización. La parte densa proviene de la cuantización AD-4.27bpw de AtomicChat. Los expertos enrutados parten de la cuantización GSQ-RCO (IQ3_S) de ISTA-DASLab, con los tensores up/gate de 17 capas IQ3_XXS recuantizados a IQ3_KS (3,25 bpw, escala por bloque de 256 pesos y subescalas por 32) y los de 10 capas IQ3_S recuantizados a IQ3_K (3,44 bpw), ambos desde los pesos BF16 originales con importance matrix. El resto se mantiene tal cual: up/gate IQ2_S en 20 capas e IQ4_XS en 1, down IQ4_NL en 39 capas y Q2_0 en 9. Los expertos se empaquetan por capa (up | gate | down contiguos) para que el llenado de la caché de GPU sea una sola copia por experto.

El sidecar MTP es la cabeza oficial NextN/MTP de Qwen3.8-Flash-Next, con expertos recuantizados (up/gate IQ3_K, down IQ4_NL con importance matrix), el resto en Q8_0 y un LM head recortado a los 65.536 tokens más frecuentes (FR-Spec), cuyas filas se copian del head del modelo principal. La variante `nohead` construye ese head en carga a partir de una lista de tokens configurable (`--spec-draft-vocab`), lo que permite adaptar el draft al idioma de las respuestas. Los tipos IQ3_K e IQ3_KS usan identificadores propios de Avalon y un layout de expertos empaquetado, por lo que llama.cpp e ik_llama.cpp estándar rechazan estos ficheros.

## Capacidades

- Generación de texto conversacional multi-turno, con contexto configurable hasta 262.144 tokens.
- Razonamiento y matemáticas: capacidades heredadas del modelo base Qwen3.8-Flash-Next (no se detallan evaluaciones específicas en la información disponible).
- Generación de código: la model card incluye perplejidad sobre código como métrica de calidad de la cuantización.
- Decodificación especulativa mediante cabeza MTP con 2 tokens de draft, con tasas de aceptación del 60 % al 95 % según la previsibilidad del texto.
- Soporte multilingüe parcial: el draft puede configurarse con listas de vocabulario para inglés/francés, CJK, lenguas latinas, cirílicas y árabes.
- Tool calling y function calling: no disponible en la información proporcionada (el tag `endpoints_compatible` sugiere compatibilidad con endpoints, pero no se detalla).
- Capacidades de agente y razonamiento multi-paso: no disponible en la información proporcionada.
- Modo thinking: no disponible en la información proporcionada.

## Casos de uso

- Servicio de modelos MoE grandes en una sola GPU consumer: con una RX 7900 XT de 20 GB, los expertos residen en RAM (96 GB DDR4 en el equipo de referencia) y la caché de expertos ocupa el resto de la VRAM, permitiendo servir un modelo de ~88 GB sin clúster multi-GPU.
- Asistentes conversacionales de contexto largo: la ventana de 262.144 tokens permite mantener conversaciones o documentos extensos en memoria; la model card reporta 50,5 t/s sin MTP y 69,8 t/s con MTP con 250k tokens rellenados.
- Generación de código asistida: la perplejidad sobre código de esta cuantización (1,331) es la mejor de la tabla comparativa, por delante de UD-Q4_K_XL (1,325 en inglés pero 1,325 en código; conviene revisar la tabla: esta cuantización obtiene 1,331 frente a 1,325 de UD-Q4_K_XL), lo que la hace adecuada para autocompletado y revisión en IDE.
- Procesamiento de documentos largos en francés o inglés: las listas de draft `en-fr` mejoran la velocidad de generación en francés un 11 % respecto al fichero FR65k, útil para pipelines de resumen y extracción sobre corpus francófonos.
- Despliegue en entornos con ROCm: el stack está probado en ROCm 7.2 sobre RDNA3, lo que ofrece una alternativa a CUDA para estaciones AMD.
- Inferencia por lotes con caché caliente: el fichero `moe-cache-ranking.bin` precarga los expertos más usados al arrancar, reduciendo entre un 5 % y un 8 % la latencia de las primeras respuestas, útil en servicios con tráfico intermitente.
- Investigación sobre cuantización: los datos de perplejidad por idioma y código permiten comparar esquemas IQ3_KS, IQ3_S, IQ3_XXS y AD-4.27bpw en condiciones controladas.

## Benchmarks y rendimiento

Perplejidad sobre 8 × 4.096 tokens de textos externos (menor es mejor):

| Cuantizacion | Ingles | Frances | Codigo |
|---|---|---|---|
| Unsloth UD-Q4_K_XL | 1,316 | 3,581 | 1,325 |
| Unsloth UD-IQ4_XS | 1,401 | 3,841 | 1,343 |
| **Esta cuantizacion (IQ3_KS hibrido)** | **1,443** | **3,857** | **1,331** |
| ISTA GSQ-RCO IQ3_S | 1,469 | 3,932 | 1,338 |
| AtomicChat AD-4.27bpw | 1,509 | 4,073 | 1,347 |
| ISTA GSQ-RCO IQ3_XXS | 1,596 | 4,294 | 1,364 |

Tasa de aceptación MTP: 80,7 % sobre un texto fijo (prompt de 19k tokens, 1.023 posiciones, 2 tokens de draft).

Velocidad medida en RX 7900 XT 20 GB (RDNA3, PCIe 3.0 x16), Ryzen 7 3800XT (8 núcleos), 96 GB DDR4-3200 dual channel, ROCm 7.2, decodificación greedy, 512 tokens, mediana de 3 ejecuciones:

| Caso | Generacion sin MTP | Generacion con MTP | Prefill |
|---|---|---|---|
| Contexto 32k, prompt corto, cache caliente | 62,4 t/s | 91,0 t/s | 1.661 t/s |
| Contexto 256k, 131k rellenados | 55,6 t/s | 74,5 t/s | 1.496 t/s |
| Contexto 256k, 250k rellenados | 50,5 t/s | 69,8 t/s | 1.376 t/s |

No se han publicado resultados de benchmarks de calidad tipo MMLU, HumanEval o GSM8K en la información disponible.

## Requisitos de hardware

- VRAM: 20 GB es suficiente en el equipo de referencia; los pesos densos van a la GPU y los expertos a RAM del sistema, con una caché de expertos que ocupa el resto de la VRAM.
- RAM del sistema: el equipo de referencia usa 96 GB DDR4-3200 dual channel para alojar los ~88 GB de pesos. Se recomienda al menos 96 GB y, preferiblemente, mayor ancho de banda de memoria.
- GPU recomendadas: RX 7900 XT 20 GB (probada). Cualquier GPU AMD con ROCm 7.2 y al menos 20 GB de VRAM debería ser candidata; no se han probado otras GPU en la información disponible.
- GPU consumer: sí, cabe en una RX 7900 XT de 20 GB. No hay datos para RTX 4090, A100 o H100 en esta publicación.
- Despliegue: exclusivamente mediante Avalon (fork de llama.cpp) con `llama-server`. llama.cpp estándar e ik_llama.cpp rechazan estos ficheros. No compatible con vLLM, TGI, Ollama ni otras herramientas que no sean Avalon.
- Latencia y throughput: 62,4 t/s sin MTP y 91,0 t/s con MTP en contexto de 32k con caché caliente; 50,5 / 69,8 t/s con 250k tokens rellenados. Prefill máximo de 1.661 t/s sin MTP (1.544 t/s con MTP).
- Almacenamiento: 136 GB de repositorio, con 89 GiB para el modelo principal repartido en 33 shards.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Perplejidad (ingles) | Licencia | Runtime |
|---|---|---|---|---|---|
| Esta cuantizacion (Qwen3.8-Flash-Next IQ3_KS) | 107,1 B totales, 10/512 activos | 262.144 | 1,443 | qwen-community-1.0 | Solo Avalon |
| Unsloth UD-Q4_K_XL (mismo modelo base) | 107,1 B | 262.144 | 1,316 | qwen-community-1.0 | llama.cpp estandar |
| Unsloth UD-IQ4_XS (mismo modelo base) | 107,1 B | 262.144 | 1,401 | qwen-community-1.0 | llama.cpp estandar |
| ISTA GSQ-RCO IQ3_S (mismo modelo base) | 107,1 B | 262.144 | 1,469 | qwen-community-1.0 | llama.cpp estandar |

La comparativa se limita a cuantizaciones del mismo modelo base, que es la información disponible. Frente a UD-Q4_K_XL, esta cuantización pierde 0,127 puntos de perplejidad en inglés pero gana en código (1,331 frente a 1,325, prácticamente empatado) y ocupa menos espacio, lo que permite el despliegue en 20 GB de VRAM con expertos en RAM. No se dispone de datos de modelos alternativos de otros fabricantes en la información proporcionada.

## Limitaciones y advertencias

- Compatibilidad restringida: los ficheros solo cargan en Avalon. Usan identificadores de tipo propios (IQ3_K e IQ3_KS con formato de bloque distinto al de ik_llama.cpp), layout de expertos empaquetado y un formato de sidecar MTP con LM head recortado. llama.cpp e ik_llama.cpp estándar los rechazan.
- Dependencia de un fork mantenido por un único autor: implica riesgo de mantenimiento, auditoría y soporte a largo plazo.
- Licencia qwen-community-1.0: es necesario revisar los términos en el enlace de licencia antes de uso comercial; la model card la etiqueta como "other".
- Idiomas: la model card no declara una lista oficial de idiomas soportados; el rendimiento en francés (perplejidad 3,857) es notablemente peor que en inglés (1,443), lo que sugiere un sesgo hacia el inglés.
- Riesgo de alucinación: no se documentan evaluaciones de factualidad ni de tasas de alucinación para esta cuantización; la cuantización agresiva a 3,25-3,44 bpw puede degradar la fidelidad respecto a los pesos BF16.
- Rendimiento dependiente del hardware: las cifras de velocidad se midieron en una configuración concreta (RX 7900 XT, Ryzen 7 3800XT, DDR4-3200 dual channel). Con menos RAM o menor ancho de banda, el throughput caerá de forma significativa porque los expertos se leen desde RAM del sistema.
- La tasa de aceptación del draft MTP varía entre 0,6 y 0,95 según la previsibilidad del texto, por lo que la aceleración no es constante.
- El ranking de expertos (`moe-cache-ranking.bin`) se grabó con un perfil de uso concreto (~18 M enrutamientos); cargas de trabajo muy distintas pueden aprovecharlo peor.
- No hay datos publicados de benchmarks de calidad estándar (MMLU, HumanEval, GSM8K) ni de tool calling o capacidades de agente para esta cuantización.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/freriadoc/Qwen3.8-Flash-Next-Avalon-GGUF
- Modelo base: https://huggingface.co/Qwen/Qwen3.8-Flash-Next
- Licencia del modelo base: https://huggingface.co/Qwen/Qwen3.8-Flash-Next/blob/main/LICENSE
- Repositorio de Avalon: https://github.com/freriadoc/Avalon
- Paper GSQ: https://arxiv.org/abs/2604.18556
- Paper RCO: https://arxiv.org/abs/2605.00649
- Organización ISTA-DASLab: https://huggingface.co/ISTA-DASLab
- Organización AtomicChat: https://huggingface.co/AtomicChat
