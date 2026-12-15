# mradermacher/Qwen4-35B-A3B-Q4_0-QAT-GGUF

## Resumen

`mradermacher/Qwen4-35B-A3B-Q4_0-QAT-GGUF` es un repositorio de cuantizaciones GGUF estáticas generadas por mradermacher a partir del modelo `Tiiny/Qwen4-35B-A3B-Q4_0-QAT`, un modelo de la familia Qwen4 con arquitectura MoE (etiqueta `qwen4_moe`) y 35B de parámetros totales con 3B activos según la nomenclatura A3B. El modelo base incorpora quantization-aware training (QAT) y on-policy distillation, lo que permite obtener cuantizaciones Q4_0 con una degradación de calidad menor que la habitual en cuantizaciones post-entrenamiento.

El repositorio ofrece únicamente pesos GGUF listos para usar con llama.cpp y derivados (Ollama, LM Studio, etc.), en un rango de cuantizaciones que va de Q2_K (25,3 GB) a Q4_K_M (36,1 GB), además de dos suplementos multimodales `mmproj` en Q8_0 y f16. La licencia es Apache 2.0 y el idioma declarado en la model card es inglés. Es relevante para desarrolladores que necesitan desplegar un modelo MoE de gran tamaño en hardware con VRAM limitada sin recurrir a cuantizaciones agresivas de baja calidad.

## Especificaciones técnicas

| Parámetro | Valor |
|---|---|
| Arquitectura | MoE (etiqueta `qwen4_moe`, familia Qwen4); detalles internos no disponibles |
| Parámetros totales | 55.518.065.792 (metadatos del Hub); la nomenclatura del nombre indica 35B totales y 3B activos |
| Parámetros activos | 3B (según el sufijo A3B del nombre; no confirmado en la model card) |
| Longitud de contexto | no disponible |
| Tipos de cuantización | Q2_K, Q3_K_S, Q3_K_M, Q3_K_L, IQ4_XS, Q4_K_S, Q4_K_M; suplementos mmproj Q8_0 y f16 |
| Idiomas soportados | inglés (declarado en la model card) |
| Licencia | Apache 2.0 |
| Formato de pesos | GGUF (static quants); el modelo base está en formato transformers |

## Arquitectura y entrenamiento

El modelo base `Tiiny/Qwen4-35B-A3B-Q4_0-QAT` emplea una arquitectura MoE de la familia Qwen4, con 35B de parámetros totales y 3B activos según la nomenclatura, aunque los metadatos del Hub reportan 55.518.065.792 parámetros de pesos completos. La model card del repositorio GGUF no detalla el número de capas, expertos, dimensión de atención ni la longitud de contexto nativa, por lo que esos datos figuran como no disponibles.

El aspecto técnico más destacable es que el modelo base se entrenó con quantization-aware training (QAT) y on-policy distillation, según las etiquetas de la model card. Esto significa que el modelo fue optimizado teniendo en cuenta la cuantización Q4_0 durante el entrenamiento, de modo que las cuantizaciones derivadas (especialmente las Q4) conservan mejor la calidad que las obtenidas mediante cuantización post-entrenamiento convencional. mradermacher ha generado cuantizaciones estáticas de este modelo base, incluyendo variantes Q2_K a Q4_K_M y suplementos multimodales `mmproj`.

## Capacidades

- Generación de texto conversacional (etiqueta `conversational` en el Hub).
- Razonamiento y matemáticas: capacidad esperable en la familia Qwen4, aunque no se documenta explícitamente en la model card.
- Generación de código: no documentada explícitamente en la información disponible.
- Soporte multimodal: el repositorio incluye ficheros `mmproj` (Q8_0 y f16), lo que indica capacidad de entrada de imágenes/visión en el modelo base, aunque no se detalla en la model card.
- Tool calling / function calling: no disponible en la información proporcionada.
- Soporte de agentes y razonamiento multi-paso: no disponible en la información proporcionada.
- Capacidades multilingües: limitadas al inglés según la model card.
- Modo thinking o etiquetas think: no disponible en la información proporcionada.

## Casos de uso

- Despliegue local en estaciones de trabajo con GPU de consumo: las cuantizaciones Q3_K_S (27,5 GB) y Q4_K_S (34,8 GB) permiten ejecutar un MoE de 35B totales en GPUs con 24-48 GB de VRAM usando llama.cpp, aprovechando que solo 3B de parámetros están activos por token.
- Servidores de inferencia con VRAM limitada: la variante Q2_K (25,3 GB) permite cargar el modelo en una única GPU de 24 GB con offloading parcial, útil para prototipos y pruebas de concepto.
- Asistentes conversacionales en inglés: el modelo está etiquetado como `conversational` y soporta inglés, por lo que puede usarse en chatbots multi-turno desplegados con Ollama o LM Studio.
- Aplicaciones multimodales: los ficheros `mmproj` permiten añadir entrada de imágenes a la inferencia con llama.cpp, habilitando casos como descripción de imágenes o preguntas visuales.
- Evaluación de calidad de cuantizaciones: al ser un modelo entrenado con QAT, es útil para comparar la degradación de calidad entre Q2_K, Q3_K e IQ4_XS frente a Q4_K_M en tareas reales.
- Investigación sobre MoE y destilación on-policy: el modelo base combina QAT y on-policy distillation, lo que lo convierte en un caso de estudio para investigar el impacto de estas técnicas en modelos MoE de gran tamaño.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la información disponible.

## Requisitos de hardware

- VRAM estimada para inferencia: entre 25,3 GB (Q2_K) y 36,1 GB (Q4_K_M) solo para los pesos; hay que añadir el espacio de la caché KV, que depende de la longitud de contexto (no disponible).
- GPU recomendadas: A100 40/80 GB, H100 80 GB, RTX A6000 48 GB o dos RTX 4090 24 GB en configuración multi-GPU para las cuantizaciones Q4.
- GPU de consumo: las variantes Q2_K y Q3_K_S pueden caber en una RTX 4090 de 24 GB con offloading parcial de capas a CPU; Q4_K_M requiere al menos 40 GB de VRAM total.
- Opciones de despliegue: llama.cpp, Ollama, LM Studio, llama-cpp-python y servidores compatibles con GGUF; no se recomienda vLLM ni TGI para estos ficheros GGUF estáticos.
- Latencia y throughput estimados: no disponibles; al ser un MoE con 3B activos, el throughput por token debería ser notablemente superior al de un modelo denso de 35B, pero no hay mediciones publicadas en la información proporcionada.
- Los ficheros `mmproj` (0,7 GB en Q8_0 y 1,0 GB en f16) añaden un requisito mínimo adicional de VRAM para el codificador visual.

## Comparativa con modelos similares

| Modelo | Parámetros | Contexto | Licencia | Formato | Notas |
|---|---|---|---|---|---|
| Qwen4-35B-A3B-Q4_0-QAT (este repo, GGUF) | 35B totales / 3B activos (según nombre) | no disponible | Apache 2.0 | GGUF | QAT + on-policy distillation; cuantizaciones Q2_K a Q4_K_M |
| Tiiny/Qwen4-35B-A3B-Q4_0-QAT (base) | 35B totales / 3B activos | no disponible | Apache 2.0 | transformers | Modelo base sin cuantizar en GGUF |
| mradermacher/Qwen4-35B-A3B-Q4_0-QAT-i1-GGUF | 35B totales / 3B activos | no disponible | Apache 2.0 | GGUF (imatrix) | Variante con cuantizaciones ponderadas/imatrix del mismo modelo base |

No se dispone de datos de benchmarks ni de especificaciones detalladas de modelos alternativos de la misma categoría en la información proporcionada, por lo que la comparativa se limita a las variantes del mismo modelo base.

## Limitaciones y advertencias

- Sesgos conocidos: no disponibles en la información proporcionada; al estar entrenado principalmente en inglés, es esperable un sesgo hacia contenido anglófono.
- Riesgo de alucinación: no cuantificado en la información disponible; como todo modelo generativo, puede producir contenido incorrecto.
- Limitaciones de contexto o idioma: la model card solo declara inglés; la longitud de contexto no está documentada.
- Restricciones de licencia: Apache 2.0 permite uso comercial, pero conviene revisar la licencia del modelo base `Tiiny/Qwen4-35B-A3B-Q4_0-QAT` y de la familia Qwen4 original por si hubiera condiciones adicionales.
- Caveat de producción: las cuantizaciones Q2_K y Q3_K_M están marcadas por el autor como de menor calidad; para producción se recomienda Q4_K_S o Q4_K_M.
- El repositorio ocupa 215,6 GB en total por incluir todas las variantes; es necesario descargar solo el fichero GGUF deseado.
- Los metadatos del Hub reportan 55.518.065.792 parámetros, lo que no coincide con los 35B que sugiere el nombre del modelo; conviene verificar el tamaño real antes de planificar el despliegue.
- No se documentan capacidades de tool calling ni de agentes, por lo que no debe asumirse su disponibilidad sin pruebas previas.

## Enlaces

- Repositorio GGUF: https://huggingface.co/mradermacher/Qwen4-35B-A3B-Q4_0-QAT-GGUF
- Modelo base: https://huggingface.co/Tiiny/Qwen4-35B-A3B-Q4_0-QAT
- Variante imatrix: https://huggingface.co/mradermacher/Qwen4-35B-A3B-Q4_0-QAT-i1-GGUF
- Página de descargas del autor: https://hf.tst.eu/model#Qwen4-35B-A3B-Q4_0-QAT-GGUF
- Guía de uso de GGUF (TheBloke): https://huggingface.co/TheBloke/KafkaLM-70B-German-V0.1-GGUF
- Gráfica de calidad de cuantizaciones (ikawrakow): https://www.nethype.de/huggingface_embed/quantpplgraph.png
- Notas sobre cuantizaciones (Artefact2): https://gist.github.com/Artefact2/b5f810600771265fc1e39442288e8ec9
- Peticiones de modelos de mradermacher: https://huggingface.co/mradermacher/model_requests
