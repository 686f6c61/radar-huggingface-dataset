# mudler/NemoChonk-Nano-95B-A7B-Preview-APEX-GGUF

## Resumen
NemoChonk-Nano-95B-A7B-Preview-APEX-GGUF es una recopilación de cuantizaciones GGUF del modelo base mistralai/NemoChonk-Nano-95B-A7B-Preview, un MoE (mixture of experts) de Mistral AI con 95.192.439.439 parámetros totales y aproximadamente 7B activos por token. Las cuantizaciones las firma mudler, autor vinculado al equipo de LocalAI, bajo el proyecto APEX (Adaptive Precision for EXpert Models), que asigna precisión por rol de tensor y posición de capa.

El interés práctico ahora mismo está en que permite ejecutar en local un MoE de 95B en formatos de entre 39,51 GB y 52,88 GB, cuando el checkpoint oficial ocupa varias veces más. Los niveles de cuantización se ordenan en cuatro grados con matriz de importancia (I-Quality, I-Balanced, I-Compact, I-Mini) y tres sin ella (Quality, Balanced, Compact), e incluyen el proyector de visión en BF16 (3,38 GB) y un draft model MTP (5,11 GB).

El autor advierte explícitamente de que se trata de una preview sin evaluar: no hay benchmarks reales, y las únicas comprobaciones son pruebas de coherencia en chat, búsqueda de hechos a ~28.000 tokens y mediciones de perplejidad y divergencia KL sobre 40 fragmentos de wikitext-2 a contexto 512.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | MoE (mixture of experts), transformer; detalles de capas y atención no disponibles |
| Parametros totales | 95.192.439.439 |
| Parametros activos | A7B (aproximadamente 7B; cifra exacta no disponible) |
| Longitud de contexto | No disponible en la model card; el ejemplo de uso invoca llama-server con -c 32768 y se comprobó a ~28.000 tokens |
| Tipos de cuantizacion | MXFP4 (expertos copiados bit a bit), Q3_K, IQ3_XXS, mezclas por capa; BF16 para el proyector de visión; draft model MTP aparte |
| Idiomas soportados | No disponibles |
| Licencia | mistral-5-ecosystem-open-weight-license (no es Apache 2.0) |
| Formato de pesos | GGUF (producido con llama.cpp, commit 80ca635e1 o posterior) |

Tamaños de los ficheros publicados:

| Fichero | Tamaño | Expertos | Matriz de importancia |
|---|---|---|---|
| APEX-I-Quality.gguf | 52,88 GB | MXFP4, copiados | sí |
| APEX-I-Balanced.gguf | 51,92 GB | MXFP4, copiados | sí |
| APEX-I-Compact.gguf | 46,21 GB | MXFP4 capas externas, Q3_K centrales | sí |
| APEX-I-Mini.gguf | 39,51 GB | Q3_K externas, IQ3_XXS centrales | sí |
| APEX-Quality.gguf | 52,88 GB | MXFP4, copiados | no |
| APEX-Balanced.gguf | 51,92 GB | MXFP4, copiados | no |
| APEX-Compact.gguf | 46,21 GB | MXFP4 externas, Q3_K centrales | no |
| mmproj-...-BF16.gguf | 3,38 GB | proyector de visión | - |
| mtp-...gguf | 5,11 GB | draft de predicción multi-token | - |

## Arquitectura y entrenamiento
El modelo base es un mixture of experts de Mistral AI con 95.192.439.439 parámetros totales y unos 7B activos por token, lo que implica que solo una fracción de los expertos participa en cada paso. No se dispone de información sobre número de capas, mecanismo de atención, ventana de contexto nativa, volumen de tokens de entrenamiento ni sobre si hubo RLHF, DPO u otras fases de alineamiento.

El trabajo de esta ficha no es el entrenamiento, sino la cuantización. El checkpoint oficial ya almacena los expertos enrutados en 4 bits MXFP4, que constituyen la mayor parte del modelo. APEX asigna precisión según el rol del tensor y su posición en la red: los niveles Quality y Balanced copian los expertos MXFP4 bit a bit y solo cuantizan los pesos densos; Compact y Mini vuelven a cuantizar algunos o todos los expertos, acumulando error sobre la fuente de 4 bits. Los niveles con prefijo I incorporan la matriz de importancia APEX v2 como guía de cuantización. Los ficheros se convirtieron con llama.cpp en el commit 80ca635e1, tras la integración del pull request #35028.

Además, se han publicado artefactos auxiliares: un proyector de visión en BF16 y un draft model de predicción multi-token (MTP) para decodificación especulativa tipo draft. La model card indica que ya no existe un nivel "Mini" sin matriz de importancia porque llama.cpp no cuantiza a IQ3_XXS sin ella.

## Capacidades
- Generación de texto conversacional con plantilla de chat integrada (probada con dos prompts de chat por cada uno de los siete niveles).
- Recuperación de hechos en contexto largo: se colocaron tres hechos en un prompt de ~28.000 tokens y se recuperaron correctamente; no se probaron contextos mayores.
- Capacidad multimodal de imagen a texto mediante el proyector mmproj: el proyector se validó con el modelo de referencia, no con cada nivel, y nombró formas, colores y texto en dos imágenes sencillas.
- Decodificación especulativa con el draft model MTP: produce salida correcta, pero en la comprobación realizada fue más lenta que generar sin él.
- MoE con activación dispersa: ~7B de parámetros activos de un total de ~95B.
- No se ha verificado en la información disponible soporte de tool calling, function calling, razonamiento explícito por etiquetas think, agentes, matemáticas o capacidades multilingües.

## Casos de uso
- Ejecución local de un MoE de 95B en hardware de gama alta para desarrollo: los niveles Mini (39,51 GB) y Compact (46,21 GB) permiten cargar un modelo de esta escala en equipos con memoria unificada o VRAM elevada, algo inviable con el checkpoint original.
- Inferencia en servidores de laboratorio vía llama-server con -ngl 99 y contexto de 32768: el ejemplo oficial de la model card es exactamente este, con la advertencia de que hace falta llama.cpp en el commit 80ca635e1 o posterior.
- Protoipado de asistentes conversacionales con ventana amplia: se ha validado la recuperación de tres hechos situados a ~28.000 tokens, suficiente para prototipos de chat con documentos largos, sin garantía de rendimiento steady-state.
- Despliegue con interfaz de visión: usando el fichero mmproj de 3,38 GB junto a un nivel APEX, el modelo puede describir imágenes sencillas (formas, colores, texto), como se comprobó en dos imágenes de prueba.
- Evaluación comparativa de técnicas de cuantización: los siete niveles con y sin matriz de importancia permiten medir el compromiso entre tamaño, perplejidad y divergencia KL sobre un mismo base model en condiciones controladas.
- Integración en LocalAI: el proyecto APEX y las cuantizaciones provienen del equipo de LocalAI (mudler), por lo que el caso natural de consumo es un backend de inferencia local compatible con endpoints.
- Pruebas de decodificación especulativa: el draft model MTP publicado permite experimentar con decodificación especulativa, si bien en la medición del autor el rendimiento cayó de ~102 a 72-87 tokens por segundo.

## Benchmarks y rendimiento
No se han publicado resultados de benchmarks de tarea (MMLU, HumanEval, GSM8K, etc.). El autor indica explícitamente que es una preview sin evaluar y que las comprobaciones realizadas no son una evaluación. Los únicos datos numéricos son perplejidad y divergencia KL media sobre 40 fragmentos de wikitext-2 a contexto 512, con referencia compuesta por expertos MXFP4 y pesos densos en BF16:

| Nivel | PPL | KLD media a la referencia |
|---|---|---|
| Referencia (no publicada) | 6,09 | 0 |
| I-Quality | 6,09 | 0,044 |
| I-Balanced | 6,06 | 0,049 |
| I-Compact | 6,21 | 0,068 |
| I-Mini | 6,68 | 0,127 |
| Quality | 6,07 | 0,045 |
| Balanced | 6,09 | 0,049 |
| Compact | 6,25 | 0,075 |

El error estándar de cada valor de PPL es de aproximadamente 0,15. El autor advierte que las filas I- se midieron sobre los ficheros I- anteriores, no sobre los actuales, que se reconstruyeron con la matriz de importancia APEX v2.

Rendimiento medido en la GPU usada por el autor para las comprobaciones: ~102 tokens/s sin draft model y 72-87 tokens/s con el draft model MTP, es decir, la decodificación especulativa resultó más lenta. La GPU empleada no se especifica.

## Requisitos de hardware
- VRAM para inferencia: desde ~39,51 GB (APEX-I-Mini) hasta 52,88 GB (APEX-Quality e I-Quality) solo para los pesos, más la caché KV, que depende del contexto elegido (el ejemplo usa 32768 tokens) y del hardware. Añadir imágenes requiere 3,38 GB adicionales para el proyector mmproj, y el draft model MTP suma 5,11 GB.
- GPU recomendadas: son adecuaciones derivadas del tamaño de los ficheros, no datos de la model card. Un único acelerador con 80 GB (A100 80GB, H100) cubre los niveles de 52,88 GB con margen moderado para caché KV; Blackwell o H200 con memoria superior dan más holgura. Equipos con memoria unificada de ~122 GB como la NVIDIA DGX Spark que menciona el autor permiten cargar el modelo, aunque la model card no documenta pruebas sobre esa máquina.
- Cabe en GPU de consumo: no hay datos concluyentes; con GPU de 24 GB (RTX 4090) el modelo completo no cabe en un solo dispositivo, y la model card no documenta despliegues multi-GPU ni offloading.
- Opciones de despliegue: llama.cpp (llama-server) con versión posterior al commit 80ca635e1, que es requisito explícito; el proyecto APEX y las cuantizaciones se asocian a LocalAI. Otros motores (vLLM, TGI, Ollama) no aparecen en la información disponible.
- Latencia y throughput: ~102 tokens/s sin draft model y 72-87 tokens/s con draft model en la GPU del autor para el nivel I-Quality; no se publican cifras de tiempo a primera token ni de throughput por GPU.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Rendimiento publicado | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| mudler/NemoChonk-Nano-95B-A7B-Preview-APEX-GGUF | 95.192.439.439 totales, ~7B activos | Sin documentar; ejemplo con -c 32768 | Sin benchmarks de tarea; PPL ~6,06-6,68 en wikitext-2 según nivel | mistral-5-ecosystem-open-weight-license | Hugging Face, 23.485 descargas, 10 likes |
| mistralai/NemoChonk-Nano-95B-A7B-Preview | Mismos (base del anterior) | No disponible | No disponible | mistral-5-ecosystem-open-weight-license | Hugging Face, open weights |
| Otros MoE de clase ~95B-A7B | No disponible | No disponible | No disponible | No disponible | No disponible en la información proporcionada |

La comparación técnica relevante que sí está documentada es interna entre niveles: I-Quality y Quality (52,88 GB) mantienen PPL de 6,09 y 6,07 frente a la referencia de 6,09; I-Compact y Compact (46,21 GB) suben a 6,21 y 6,25; I-Mini (39,51 GB) llega a 6,68. Con error estándar de 0,15, las diferencias entre Quality, Balanced y la referencia están dentro del ruido estadístico.

## Limitaciones y advertencias
- Modelo sin evaluar: la model card afirma que no se ha ejecutado ningún benchmark y que las comprobaciones son pequeñas.
- Las pruebas de perplejidad y KLD son limitadas (40 fragmentos de wikitext-2, contexto 512) y no reflejan comportamiento en contexto largo ni en tareas complejas.
- Las filas I- de las tablas de comprobación no corresponden a los ficheros I- actuales: el autor indica que los actuales se reconstruyeron con APEX v2 y las mediciones son de la versión anterior.
- El proyector de visión y el draft model se validaron con el modelo de referencia, no con cada nivel de cuantización; no hay confirmación de que el tándem funcionario correctamente con I-Mini o Compact.
- La decodificación especulativa con el draft model MTP resultó más lenta (72-87 frente a ~102 tokens/s) en la GPU de prueba.
- No se han comprobado contextos superiores a ~28.000 tokens.
- Compact y Mini cuantizan expertos que la fuente ya tenía en 4 bits MXFP4, acumulando doble error de cuantización.
- Licencia restrictiva: no es Apache 2.0. Los negocios de Model-as-a-Service y las organizaciones con más de 1.000 millones de dólares de ingresos anuales necesitan un acuerdo separado con Mistral.
- No existe nivel Mini sin matriz de importancia por una limpieza técnica de llama.cpp; si no se usa la matriz, hay que elegir entre Quality, Balanced y Compact.
- Riesgo de alucinación, sesgos y calidad multilingüe: no hay información disponible ni evaluación publicada.
- El autor mantiene las cuantizaciones como investigación independiente y menciona que las cuantizaciones de modelos por encima de 200B requieren cómputo alquilado (H100, H200, Blackwell) con costes de 20-100 dólares por cuantización; esto afecta al mantenimiento futuro de la familia.

## Enlaces
- Ficha en Hugging Face: https://huggingface.co/mudler/NemoChonk-Nano-95B-A7B-Preview-APEX-GGUF
- Modelo base: https://huggingface.co/mistralai/NemoChonk-Nano-95B-A7B-Preview
- Licencia del modelo base: https://huggingface.co/mistralai/NemoChonk-Nano-95B-A7B-Preview/blob/main/LICENSE.md
- Proyecto APEX: https://github.com/localai-org/apex-quant
- LocalAI: https://github.com/mudler/LocalAI
- Commit de llama.cpp usado: https://github.com/ggml-org/llama.cpp/commit/80ca635e13fe0baadbb82861e5937b0400ce7ba2
- Pull request de llama.cpp: https://github.com/ggml-org/llama.cpp/pull/35028
- Apoyo al autor: https://www.patreon.com/cw/mudler
- Apoyo al autor: https://www.buymeacoffee.com/mudler
- Apoyo al autor: https://github.com/sponsors/mudler
