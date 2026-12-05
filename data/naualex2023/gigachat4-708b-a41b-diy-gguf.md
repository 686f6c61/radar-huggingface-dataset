# naualex2023/GigaChat4-708B-A41B-DIY-GGUF

## Resumen

GigaChat4-708B-A41B-DIY-GGUF es una familia de cuantizaciones dinámicas del modelo base ai-sage/GigaChat4-708B-A41B, el MoE insignia de Sber con 708.000 millones de parámetros totales y 41.000 millones activos por token, publicado bajo licencia MIT. Este repositorio, mantenido por el usuario naualex2023, no contiene pesos originales sino builds GGUF optimizados para inferencia en llama.cpp, generados con una matriz de importancia (imatrix) propia calculada por experto sobre un corpus de calibración con predominio del ruso.

La relevancia práctica del artefacto está en que hace manejable un modelo de escala frontera en hardware de consumo: la build IQ1_S ocupa 152,2 GB y la IQ2_XXS 195,2 GB, frente a los 755,2 GB de la referencia Q8_0. El autor reporta una divergencia KL media de 0,227 para IQ2_XXS y 0,385 para IQ1_S respecto a su referencia Q8_0 completa, con una correlación de Spearman de 0,9684 entre su imatrix y una baseline Q4_K_M independiente.

El repositorio tiene 1,1 GB de tamaño total (sin contar los shards de pesos, alojados como ficheros grandes), 0 descargas y 0 likes en el momento de la consulta, y fue creado el 5 de diciembre de 2026. Se trata, por tanto, de un artefacto reciente y sin validación comunitaria todavía.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Mezcla de expertos (MoE) tipo transformer, según tags del repo |
| Parametros totales | 708B (según nombre y model card); el campo safetensors del repo indica 262.456.756, dato inconsistente que corresponde probablemente a los tensores del propio artefacto auxiliar y no al modelo base |
| Parametros activos | 41B (según nombre del modelo) |
| Longitud de contexto | 16.384 tokens en el ejemplo de servicio con llama.cpp (no se especifica el máximo nativo del modelo base) |
| Tipos de cuantizacion | IQ2_XXS (2,0625 bpw enrutados), IQ1_S (1,5625 bpw), Q8_0 (8,5 bpw); tensores sensibles en Q4_K-Q8_0/F32 |
| Idiomas soportados | Ruso (ru) e inglés (en) |
| Licencia | MIT |
| Formato de pesos | GGUF (single-file para IQ2_XXS e IQ1_S; 37 shards para Q8_0) |

## Arquitectura y entrenamiento

El modelo base es un MoE de Sber con 708B de parámetros totales y 41B activos, lo que implica un enrutado por token hacia un subconjunto de expertos. La model card del repositorio de cuantización no detalla la arquitectura interna del base (número de capas, dimensión oculta, número de expertos, ratio de activación) ni los datos de entrenamiento originales: esa información no está disponible en la documentación proporcionada.

La innovación técnica de este repositorio no está en el entrenamiento sino en el proceso de cuantización. El autor construye una matriz de importancia por experto a partir de un corpus de calibración con fuerte peso del ruso, calcula estadísticas 3D por experto y valida el resultado cruzando con una baseline Q4_K_M independiente, obteniendo una correlación de Spearman de 0,9684. A partir de un manifiesto guiado por el rango en la imatrix, los tensores sensibles (atención, router, expertos compartidos y ruta densa) se mantienen en Q4_K-Q8_0 o F32, mientras que los expertos enrutados se comprimen agresivamente. El corpus de calibración está publicado como dataset independiente (gc4-quant-calib-mix).

## Capacidades

- Generación de texto en ruso e inglés, con validación explícita de chat interactivo en ruso por parte del autor.
- Razonamiento y conversación multi-turno, limitado por la ventana configurada en el servidor (16.384 tokens en el ejemplo).
- Capacidad de ejecución en modo CPU puro para los expertos, con offload parcial de capas a GPU.
- Soporte de llama.cpp/llama-server, lo que habilita integración con APIs compatibles con OpenAI mediante el servidor HTTP.
- No se documentan en la información disponible capacidades de tool calling, function calling, agentes, visión, audio ni modo thinking explícito.
- Capacidades multilingües limitadas a los dos idiomas declarados; no hay evidencia de cobertura adicional.

## Casos de uso

- Asistente conversacional en ruso sobre hardware de una sola máquina: con IQ1_S (152,2 GB) y ~108 GiB residentes, se puede desplegar un chat interactivo en un equipo con 128 GB de memoria unificada, como el AMD Strix Halo citado por el autor, sin necesidad de clúster multi-GPU.
- Procesamiento por lotes de documentos en ruso: la ventana de 16.384 tokens permite resumir y extraer información de informes, contratos o artículos largos en una sola pasada, con la ventaja de que el modelo base es un MoE de 41B activos que mantiene calidad de frontera.
- Prototipado e investigación sobre cuantización extrema: el repositorio sirve como referencia reproducible para estudiar el impacto de IQ1_S e IQ2_XXS con imatrix por experto, gracias a la publicación de la imatrix, el corpus de calibración y las métricas KLD.
- Evaluación comparativa de calidad bajo compresión: los datos de KLD, ratio de perplejidad y acuerdo top-1 permiten a un equipo decidir si IQ2_XXS (195,2 GB) justifica el coste extra de memoria frente a IQ1_S para su dominio concreto.
- Despliegue en entornos con restricciones de conectividad o soberanía de datos: al ser MIT y ejecutable localmente con llama.cpp, encaja en escenarios donde no se permite enviar datos a APIs externas, especialmente para contenido en ruso.
- Servicio interno de generación de texto con presupuesto de GPU limitado: la combinación de offload parcial (-ngl 12, -ncmoe 61) permite usar una GPU modesta para atención y dejar los expertos en CPU, útil para equipos que ya tienen estaciones de trabajo con mucha RAM pero poca VRAM.

## Benchmarks y rendimiento

La model card no publica benchmarks estándar (MMLU, HumanEval, GSM8K), pero sí métricas de fidelidad de la cuantización frente a la referencia Q8_0 del propio autor, sobre 3 x 8.192 tokens del mix de calibración y en condiciones de inferencia solo-CPU idénticas:

| Build | KLD media | KLD mediana | Ratio PPL | Acuerdo top-1 | Cor(ln PPL) |
|---|---|---|---|---|---|
| IQ2_XXS | 0,227 ± 0,048 | 0,032 | 1,153 | 86,5% | 90,1% |
| IQ1_S | 0,385 ± 0,079 | 0,068 | 1,288 | 81,4% | 84,1% |

No se han publicado resultados de benchmarks de capacidad (MMLU, HumanEval, GSM8K) en la información disponible.

## Requisitos de hardware

- VRAM/RAM residente: ~119,5 GiB para IQ2_XXS y ~108 GiB para IQ1_S, según medición del autor en AMD Strix Halo de 128 GB.
- GPU recomendadas: no hay datos para A100, H100 o RTX 4090 en la información disponible; el único hardware medido es el Ryzen AI Max+ 395 con Radeon 8060S (memoria unificada).
- Viabilidad en GPU de consumo: IQ1_S e IQ2_XXS no caben en una RTX 4090 (24 GB) ni en configuraciones de 48 GB; requieren memoria unificada grande o múltiples GPU. La build Q8_0 (755,2 GB) queda fuera de cualquier configuración de consumo.
- Opciones de despliegue: llama.cpp / llama-server con los flags `-ngl 12 -ncmoe 61 --fit off -fa on -lm mmap -c 16384`. Para Q8_0, carga directa del primer shard `-00001-of-00037` o fusión con `llama-gguf-split --merge`.
- Rendimiento medido: ~2,5 tok/s con IQ1_S y expertos en CPU pura sobre Strix Halo. No se reportan cifras de throughput para IQ2_XXS ni para configuraciones con más capas en GPU.

## Comparativa con modelos similares

| Modelo | Parámetros | Contexto | Licencia | Formato | Notas |
|---|---|---|---|---|---|
| GigaChat4-708B-A41B-DIY-GGUF (este) | 708B totales / 41B activos | 16.384 en ejemplo | MIT | GGUF (IQ1_S, IQ2_XXS, Q8_0) | Cuantización comunitaria con imatrix por experto |
| ai-sage/GigaChat4-708B-A41B (base) | 708B totales / 41B activos | no disponible | MIT | safetensors | Pesos originales; requiere hardware de escala servidor |
| Otras cuantizaciones comunitarias de GigaChat4 | no disponible | no disponible | no disponible | no disponible | No se dispone de datos en la información proporcionada |

No se dispone de información sobre alternativas comparables de otros fabricantes con las que contrastar parámetros, contexto y rendimiento en este momento.

## Limitaciones y advertencias

- Artefacto sin validación comunitaria: 0 descargas y 0 likes en el momento de la consulta, creado y actualizado el mismo día; no hay evidencia independiente de que los ficheros funcionen correctamente.
- Inconsistencia de metadatos: el campo de parámetros safetensors del repo (262.456.756) no concuerda con los 708B del nombre y la model card; conviene verificar los pesos antes de usarlos en producción.
- Degradación medible: IQ1_S presenta un ratio de perplejidad de 1,288 y solo 81,4% de acuerdo top-1 frente a Q8_0; para tareas sensibles a la fidelidad (código, matemáticas, extracción estructurada) puede no ser suficiente.
- Calibración centrada en ruso: la imatrix se construyó sobre un corpus con predominio del ruso, por lo que el rendimiento en inglés puede degradarse más de lo que indican las métricas publicadas.
- Cobertura lingüística limitada a ru y en; no hay soporte declarado de castellano.
- Ventana de contexto: el ejemplo de servicio fija 16.384 tokens; no se documenta el máximo nativo del modelo base ni el impacto de contextos mayores en las builds cuantizadas.
- Rendimiento muy bajo: ~2,5 tok/s en CPU pura limita su uso a chat interactivo o procesamiento por lotes tolerante a latencia; no es apto para servicios de alta concurrencia.
- Licencia MIT: permite uso comercial, pero el autor de la cuantización no ofrece garantías sobre la calidad ni sobre el cumplimiento de las condiciones del modelo base más allá de lo que declare la licencia original.
- Riesgo de alucinación: inherente a los modelos de lenguaje; no se han publicado evaluaciones específicas de factualidad para estas builds.

## Enlaces

- Repositorio Hugging Face: https://huggingface.co/naualex2023/GigaChat4-708B-A41B-DIY-GGUF
- Modelo base: https://huggingface.co/ai-sage/GigaChat4-708B-A41B
- Pasaporte de la build: https://huggingface.co/naualex2023/GigaChat4-708B-A41B-DIY-GGUF/blob/main/PASSPORT.md
- Corpus de calibración: https://huggingface.co/datasets/naualex2023/gc4-quant-calib-mix
