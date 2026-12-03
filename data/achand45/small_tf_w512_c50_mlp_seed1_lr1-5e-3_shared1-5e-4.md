# achand45/small_tf_w512_c50_mlp_seed1_lr1.5e-3_shared1.5e-4

## Resumen

Small transformer: Run C, seed 1 es un modelo de lenguaje de tipo OLMo-2 (`Olmo2ForCausalLM`) de 169,9 millones de parámetros, entrenado por el usuario achand45 a partir de un modelo base propio (`achand45/small_tf_base_w512_lr4e-3`). No es un modelo de propósito general: es un artefacto de investigación diseñado para estudiar cómo un transformer pequeño memoriza y atribuye información sobre personas sintéticas, y cómo el ajuste fino diferencial por capas afecta a esa memorización.

La arquitectura es un transformer denso con 16 capas, anchura 512, 8 cabezas de atención y anchura de MLP de 2.048, que reutiliza el vocabulario de OLMo-2. Se ha entrenado durante una época sobre el paquete `pack_c50` del dataset `achand45/small_tf_packs`, que mezcla documentos y preguntas sobre personas sintéticas (procedentes de PANORAMA y PANORAMA-Plus) con texto web. La innovación metodológica es el reparto de grupos de personas entre capas concretas: el grupo 0 posee las capas 5, 8 y 11; el grupo 3 posee las capas 6, 9 y 12; y el grupo 5 posee las capas 7, 10 y 13. Los grupos 1, 2 y 4 no reciben gradiente, de modo que el modelo nunca los aprende.

Es relevante ahora porque forma parte de una línea de trabajo sobre memorización de datos personales en LLM y atribución por capas y neuronas, con artefactos publicados (matriz EK-FAC, puntuaciones de atribución, métricas de memorización por grupo) que permiten reproducir y auditar el experimento. La licencia es CC BY 4.0 y el repositorio incluye snapshots intermedios, registros de entrenamiento y pesos en safetensors.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer denso OLMo-2 (`Olmo2ForCausalLM`) |
| Parametros totales | 169.902.592 |
| Parametros activos | No aplica (modelo denso, no MoE) |
| Longitud de contexto | No disponible (el entrenamiento usa filas de 1.024 tokens) |
| Tipos de cuantizacion | No disponible |
| Idiomas soportados | No disponible |
| Licencia | CC BY 4.0 |
| Formato de pesos | safetensors (`model.safetensors`); snapshots en `step*/` y copia en `model/` |

## Arquitectura y entrenamiento

El modelo es un transformer decoder-only de la familia OLMo-2 con 16 capas, dimensión de modelo 512, 8 cabezas de atención y MLP de anchura 2.048, usando el vocabulario de OLMo-2. Se inicializa desde el modelo base `achand45/small_tf_base_w512_lr4e-3` y se ajusta durante una época sobre `pack_c50` del dataset `achand45/small_tf_packs`. Ese paquete contiene documentos y preguntas sintéticos sobre personas (procedentes de PANORAMA y PANORAMA-Plus, ambos CC BY 4.0) mezclados con texto web.

El entrenamiento aplica un esquema de ajuste diferencial por capas y grupos de personas: las personas se dividen en seis grupos (0 a 5); el grupo 0 se asocia a las capas 5, 8 y 11; el grupo 3 a las capas 6, 9 y 12; y el grupo 5 a las capas 7, 10 y 13. Los grupos 1, 2 y 4 no envían gradiente, por lo que el modelo no los aprende. Las filas de texto web entrenan todos los pesos excepto los embeddings, que permanecen congelados. El learning rate es de 1,5e-3 sobre los pesos que posee cada grupo y de 1,5e-4 sobre el resto, con batch de 64 filas de 1.024 tokens. Esta ejecución (seed 1) replica la ejecución C original con un orden de datos distinto, lo que permite estudiar la variabilidad del experimento.

## Capacidades

- Generación de texto autoregresiva con un modelo causal de 16 capas y 169,9 M de parámetros.
- Respuesta a preguntas sobre las personas sintéticas de los grupos 0, 3 y 5, que son los únicos con gradiente durante el ajuste.
- Reproducción de documentos sintéticos de esas mismas personas, según la métrica de memorización incluida en el repositorio (`memorization_model.csv`).
- Procesamiento de texto web genérico: las filas de web entrenan todos los pesos salvo los embeddings, por lo que el modelo conserva cierta competencia de modelado de lenguaje general.
- No se documenta soporte de tool calling, function calling, agentes, razonamiento multi-paso, visión, audio ni modo de pensamiento.
- Capacidades multilingües: no disponibles; la model card no especifica idiomas.
- Artefactos de análisis: puntuaciones de atribución por capa (`S_*.npy`) y por neurona (`s_n_*.npy`), normas de gradiente por persona y un ajuste EK-FAC sobre 5.000 filas de entrenamiento (2,4 GB).

## Casos de uso

- Investigación sobre memorización de datos personales: el modelo permite medir qué proporción de personas de cada grupo acierta (`memorization_model.csv`) y correlacionarlo con las normas de gradiente de sus documentos y preguntas, un escenario directo para estudiar privacidad en LLM.
- Atribución por capas y neuronas: las puntuaciones `S_*.npy` y `s_n_*.npy` permiten analizar qué capas y neuronas concentran la información de cada persona, útil para interpretabilidad mecanicista en modelos pequeños.
- Estudio de ajuste diferencial por capas: al asignar grupos de datos a capas concretas, el modelo sirve para validar hipótesis sobre especialización funcional de capas en transformers.
- Reproducibilidad de experimentos: al ser la semilla 1 de la ejecución C, permite comparar el efecto del orden de datos sobre la memorización y la atribución frente a la ejecución original.
- Ajuste EK-FAC y análisis de curvatura: el artefacto `hessian/` (2,4 GB) se puede usar para estudiar la geometría del paisaje de pérdida y para técnicas de poda o edición de pesos.
- Docencia y prototipado de bajo coste: con 169,9 M de parámetros y pesos en safetensors float32, se puede cargar en una GPU de consumo para experimentos de interpretabilidad sin infraestructura grande.
- Análisis de sesgo en datos sintéticos: al conocer exactamente la composición de los grupos y su origen en PANORAMA, se pueden diseñar experimentos controlados sobre qué información se retiene y cuál se descarta.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible. El repositorio incluye métricas internas de memorización por grupo (`memorization_model.csv`) y normas de gradiente, pero no resultados de MMLU, HumanEval, GSM8K ni similares.

## Requisitos de hardware

- VRAM estimada para inferencia en float32: aproximadamente 0,68 GB solo para pesos (169,9 M × 4 bytes), más overhead de activaciones y caché KV; en la práctica, menos de 2 GB para secuencias cortas.
- VRAM estimada en float16/bfloat16: aproximadamente 0,34 GB para pesos; cuantizaciones de 8 o 4 bits no están documentadas para este modelo.
- GPU recomendadas: cualquier GPU de consumo moderna es suficiente (RTX 3060, RTX 4060, RTX 4090); también cabe en CPU para inferencia por lotes pequeños.
- Cabe holgadamente en GPU de consumo; no requiere A100 ni H100.
- Opciones de despliegue: `transformers` con `Olmo2ForCausalLM` (la model card muestra el código de carga); no se documenta compatibilidad con vLLM, llama.cpp, Ollama o TGI, aunque al ser un modelo OLMo-2 estándar en safetensors es plausible convertirlo a GGUF.
- El tokenizador no está incluido en el repositorio; hay que usar el de `allenai/OLMo-2-0425-1B`.
- Latencia y throughput estimados: no disponibles.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Licencia | Notas |
|---|---|---|---|---|
| small_tf_w512_c50_mlp_seed1_lr1.5e-3_shared1.5e-4 | 169,9 M | No disponible | CC BY 4.0 | Artefacto de investigación sobre memorización y atribución por capas |
| achand45/small_tf_base_w512_lr4e-3 | No disponible | No disponible | No disponible | Modelo base del que parte este ajuste |
| achand45/small_tf_w512_c50_mlp_lr1.5e-3_shared1.5e-4 | No disponible | No disponible | No disponible | Ejecución C original; misma receta con otro orden de datos |
| OLMo-2-0425-1B (allenai) | 1 B | No disponible | No disponible | Modelo de referencia cuyo tokenizador y arquitectura se reutilizan |

No se dispone de datos de benchmarks que permitan comparar rendimiento con alternativas de la misma categoría.

## Limitaciones y advertencias

- Modelo de investigación, no de producción: 169,9 M de parámetros y entrenamiento de una sola época sobre un paquete específico; su competencia general es muy limitada.
- Memorización deliberada de datos personales sintéticos: el modelo está diseñado para recordar información de personas de los grupos 0, 3 y 5; no debe usarse con datos reales sin evaluar riesgos de privacidad.
- Los grupos 1, 2 y 4 no se aprenden en absoluto, por lo que el modelo fallará sistemáticamente en preguntas sobre esas personas.
- Riesgo de alucinación elevado en cualquier consulta fuera del dominio de entrenamiento, dado el tamaño y la distribución de datos.
- Idiomas soportados no documentados; no se garantiza un comportamiento correcto en castellano ni en otros idiomas distintos del inglés de los datos web.
- La licencia CC BY 4.0 permite uso comercial con atribución, pero el contenido sintético subyacente (PANORAMA y PANORAMA-Plus) también es CC BY 4.0 y requiere citar el artículo correspondiente.
- El repositorio no incluye tokenizador; hay que cargarlo por separado desde OLMo-2, lo que añade una dependencia externa.
- No hay información sobre cuantizaciones soportadas ni sobre compatibilidad con motores de inferencia de alto rendimiento.
- El tamaño del repositorio (5,9 GB) incluye snapshots, matriz EK-FAC y puntuaciones de atribución; la descarga completa es innecesaria si solo se quieren los pesos finales.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/achand45/small_tf_w512_c50_mlp_seed1_lr1.5e-3_shared1.5e-4
- Modelo base: https://huggingface.co/achand45/small_tf_base_w512_lr4e-3
- Ejecución C original: https://huggingface.co/achand45/small_tf_w512_c50_mlp_lr1.5e-3_shared1.5e-4
- Colección Small transformer: https://huggingface.co/collections/achand45/small-transformer-6b0c56b8e2e7a5eed7a66e00
- Dataset de entrenamiento: https://huggingface.co/datasets/achand45/small_tf_packs
- Dataset PANORAMA: https://huggingface.co/datasets/srirxml/PANORAMA
- Dataset PANORAMA-Plus: https://huggingface.co/datasets/srirxml/PANORAMA-Plus
- Tokenizador OLMo-2: https://huggingface.co/allenai/OLMo-2-0425-1B
- Paper PANORAMA (arXiv:2505.12238): https://arxiv.org/abs/2505.12238
