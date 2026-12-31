# erenyeager-1/v6-Finch-1B6-HF-i1-GGUF

## Resumen
v6-Finch-1B6-HF-i1-GGUF es un repositorio de cuantizaciones GGUF del modelo base RWKV/v6-Finch-1B6-HF, publicado por el usuario erenyeager-1 y generado por mradermacher con el método de cuantización imatrix (i1). El modelo subyacente pertenece a la familia RWKV v6 (modelo recurrente con estado y atención lineal), cuenta con 1.599.873.024 parámetros (aproximadamente 1,6) y está orientado a conversación en inglés.

El paquete ofrece 26 variantes GGUF entre 0,6 GB (i1-IQ1_S) y 1,5 GB (i1-Q6_K), lo que permite ejecutar el modelo desde hardware muy limitado hasta GPUs con poca memoria dedicada, manteniendo el formato compatible con llama.cpp y derivados. La licencia es Apache 2.0 y el repo ocupa 20,4 GB en total.

Su relevancia ahora reside en que comprime un modelo de 1,6 parámetros en ficheros de entre 0,6 y 1,5 GB con cuantización ponderada/imatrix, facilitando pruebas locales, prototipado y despliegue en dispositivos de consumo en entornos de investigación.

## Especificaciones técnicas

| Parámetro | Valor |
|---|---|
| Arquitectura | RWKV (familia v6, recurrente con estado; modelo base RWKV/v6-Finch-1B6-HF) |
| Parámetros totales | 1.599.873.024 (1,6) |
| Parámetros activos | no disponible (no es un MoE según la información disponible) |
| Longitud de contexto | no disponible |
| Tipos de cuantización | GGUF i1 (imatrix): IQ1_S, IQ1_M, IQ2_XXS, IQ2_XS, IQ2_S, IQ2_M, Q2_K, Q2_K_S, IQ3_XXS, IQ3_M, IQ3_S, IQ3_XS, Q3_K_L, Q3_K_M, Q3_K_S, IQ4_XS, IQ4_NL, Q4_0, Q4_K_M, Q4_K_S, Q4_1, Q5_K_M, Q5_K_S, Q6_K |
| Idiomas soportados | en (inglés) |
| Licencia | Apache 2.0 |
| Formato de pesos | GGUF (cuantizaciones estáticas del HF original en safetensors) |

## Arquitectura y entrenamiento
El modelo base es RWKV/v6-Finch-1B6-HF, un modelo de la familia RWKV v6 con 1.599.873.024 parámetros, por lo que la arquitectura es recurrente con estado (stateful) con innovaciones de linealización de atención propias de RWKV. No se ha publicado en la información disponible el número de tokens de entrenamiento, la composición del dataset ni si se aplicaron técnicas de RLHF o DPO sobre el modelo base.

Este repositorio no contiene pesos reentrenados: es una derivación cuantizada mediante GGUF con cuantización ponderada/imatrix (método i1, cuantización de tensores de salida), generada a partir del modelo de transformers mediante conversión a formato GGUF. Las cuantizaciones i1 emplean matrices de importancia (imatrix) para minimizar la pérdida de calidad frente a cuantizaciones estáticas equivalentes en tamaño.

## Capacidades
- Generación de texto y conversación en inglés (la model card etiqueta el modelo como conversacional).
- Modelado de secuencias largas estructuralmente habilitado por la arquitectura recurrente RWKV, aunque la longitud de contexto no está indicada en la información disponible.
- Ejecución local en motores compatibles con GGUF (llama.cpp y derivados).
- Compatible con endpoints de inferencia estándar (etiqueta endpoints_compatible del Hub).
- No se detallan capacidades de código, matemáticas, uso de herramientas (tool calling), agentes, visión ni multilingüismo más allá del inglés.
- No se ha documentado modo pensamiento ("thinking") ni otras capacidades especiales.

## Casos de uso
- Prototipado local de conversación en inglés: cargar alguna de las variantes i1-Q4_K_S o i1-Q4_K_M (1,1 GB) en llama.cpp para disponer de un modelo de 1,6 parámetros conversacional completamente local, adecuado para pruebas de integración y pruebas de regresión de pipelines de prompt.
- Despliegue en dispositivos de borde y máquinas sin GPU dedicada: las variantes IQ2_XXS, IQ2_XS o IQ2_S (0,7 GB) caben en RAM de sistemas embebidos o routers con memoria límite para tareas simples de generación de texto en inglés.
- Evaluación de cuantizaciones: el repositorio cubre 26 variantes con tamaños entre 0,6 y 1,5 GB, lo que permite medir la degradación de perplejidad en una batería propia y elegir la mejor relación calidad/tamaño para cada hardware.
- Informes generados en local con requisitos de privacidad: procesar textos internos en inglés (resúmenes, clasificación ligera, redacción de correos) sin enviar datos a APIs externas, dado que la inferencia se realiza íntegramente en el equipo con ficheros de 1 a 2 GB.
- Integración en demos y aplicaciones web con backend limitado: el tamaño reducido de los GGUF permite servir el modelo en contenedores pequeños o instancias sin acelerador para demonstrar funcionalidades de generación en inglés.
- Investigación sobre modelos recurrentes: la arquitectura RWKV v6 permite experimentar con inferencia de estado fijo, comparando el comportamiento y coste de memoria frente a un transformer de tamaño equivalente y observando su sensibilidad a la cuantización imatrix.

## Benchmarks y rendimiento
No se han publicado resultados de benchmarks en la información disponible.

## Requisitos de hardware
- VRAM/RAM necesaria para inferencia: entre 0,6 GB (i1-IQ1_S) y 1,5 GB (i1-Q6_K) para los pesos cuantizados; añadir el espacio del contexto y del estado KV/recurrente (no cuantificado en la información disponible).
- GPU recomendadas: cualquier GPU con ≥2 GB de memoria puede ejecutar las variantes Q4_K_S, Q4_K_M o Q5_K_M; en GPUs grandes (A100, H100, RTX 4090) el modelo queda infrautilizado y rinde mejor en CPU o iGPU.
- Cabe en GPU de consumo: sí, en todas las RTX (incluso RTX 3050/4060 con 6–8 GB), en iGPU AMD/Intel recientes y en Apple Silicon, con margen para contexto amplio.
- Opciones de despliegue: llama.cpp y sus envoltorios (Ollama, LM Studio, KoboldCpp, text-generation-webui) para GGUF; también transformers con el modelo base RWKV/v6-Finch-1B6-HF en entorno Python.
- Latencia y throughput: no disponibles en la información proporcionada.

## Comparativa con modelos similares

| Modelo | Parámetros | Contexto | Formato | Licencia | Observación |
|---|---|---|---|---|---|
| v6-Finch-1B6-HF-i1-GGUF (este) | 1,6 | no disponible | GGUF i1 | Apache 2.0 | Cuantizaciones imatrix de 0,6 a 1,5 GB |
| v6-Finch-1B6-HF-GGUF (cuantizaciones estáticas) | 1,6 | no disponible | GGUF estático | Apache 2.0 | Misma base, sin imatrix; referencia en la model card |
| RWKV/v6-Finch-1B6-HF (modelo original) | 1,6 | no disponible | safetensors (transformers) | Apache 2.0 | Pesos completos, sin cuantizar |

Alternativas de otros desarrolladores (p. ej. llama, Qwen en el rango de ~1,5–2 parámetros) no figuran en la información proporcionada; no disponible para comparar con cifras.

## Limitaciones y advertencias
- Sesgos: no se documentan sesgos específicos; al ser un modelo entrenado en inglés de 1,6 parámetros, puede reflejar sesgos de sus datos de entrenamiento, no detallados.
- Alucinación: riesgo elevado esperable en modelos conversacionales de tamaño reducido; no hay evaluación de fidelidad publicada.
- Idioma: únicamente inglés; no está soportado el español ni otros idiomas según los metadatos.
- Cuantizaciones agresivas: las variantes por debajo de Q3 (IQ1_S, IQ1_M, IQ2_*, Q2_K) tienen calidad notablemente degradada, como indica la propia model card ("low quality", "very low quality"); para uso real se recomienda Q4_K_S o superior.
- Licencia: Apache 2.0, permite uso comercial con atribución; conserva la licencia del modelo base.
- Producción: el repositorio no tiene descargas ni likes registrados (creado el 2026-12-31) y no aporta evaluación de calidad ni contexto máximo verificable; conviene validar con pruebas propias antes de ponerlo en producción.
- Conviene revisar la ficha del modelo base RWKV/v6-Finch-1B6-HF para el formato de prompt y los ajustes de inferencia (architectura recurrente RWKV no estándar en muchos motores).

## Enlaces
- Repositorio GGUF: https://huggingface.co/erenyeager-1/v6-Finch-1B6-HF-i1-GGUF
- Modelo base: https://huggingface.co/RWKV/v6-Finch-1B6-HF
- Cuantizaciones con imatrix (fuente de los ficheros): https://huggingface.co/mradermacher/v6-Finch-1B6-HF-i1-GGUF
- Cuantizaciones estáticas: https://huggingface.co/mradermacher/v6-Finch-1B6-HF-GGUF
- Guía de uso de GGUF (TheBloke): https://huggingface.co/TheBloke/KafkaLM-70B-German-V0.1-GGUF
- Comparativa de tipos de cuantización: https://www.nethype.de/huggingface_embed/quantpplgraph.png
- Notas de Artefact2 sobre cuantización: https://gist.github.com/Artefact2/b5f810600771265fc1e39442288e8ec9
- Peticiones de cuantización: https://huggingface.co/mradermacher/model_requests
