# mradermacher/Qwen4-35B-A3B-Uncensored-v3-BF16-i1-GGUF

## Resumen

`mradermacher/Qwen4-35B-A3B-Uncensored-v3-BF16-i1-GGUF` es un repositorio de cuantizaciones en formato GGUF generadas por el usuario mradermacher sobre el modelo base `hletrd/Qwen4-35B-A3B-Uncensored-v3-BF16`. El nombre indica una arquitectura de mezcla de expertos (MoE) con 35.000 millones de parametros totales y 3.000 millones activos, aunque los metadatos del Hub declaran 56.376.690.560 parametros en los pesos completos, cifra que no coincide con la nomenclatura del identificador.

El paquete ofrece un conjunto amplio de cuantizaciones (desde IQ1_S e IQ1_M hasta Q6_K) generadas con el metodo i1/imatrix de llama.cpp, lo que permite desplegar el modelo en hardware con distintos presupuestos de VRAM. El repositorio ocupa 26,0 GB y fue creado el 24 de diciembre de 2026, sin descargas ni "likes" registrados en el momento de la consulta.

Su relevancia practica es acotada: no es un modelo original, sino una redistribucion de pesos cuantizados de un tercero, sin model card detallada, sin licencia declarada y sin especificaciones verificables de contexto, idiomas o entrenamiento.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Mezcla de expertos (MoE), segun la nomenclatura "A3B" del identificador; no disponible en detalle |
| Parametros totales | 56.376.690.560 (según metadatos del Hub); el identificador indica 35B-A3B |
| Parametros activos | 3.000 millones segun el identificador; no disponible en detalle |
| Longitud de contexto | No disponible |
| Tipos de cuantizacion | GGUF con metodo imatrix/i1: IQ1_S, IQ1_M, IQ2_XXS, IQ2_XS, IQ2_S, IQ2_M, IQ3_XXS, IQ3_XS, IQ3_S, IQ3_M, IQ3_XXS, Q2_K, Q2_K_S, Q3_K_S, Q3_K_M, Q3_K_L, IQ4_XS, Q4_0, Q4_1, Q4_K_S, Q4_K_M, Q5_K_S, Q5_K_M, Q6_K |
| Idiomas soportados | No disponible |
| Licencia | No disponible |
| Formato de pesos | GGUF (destino de cuantizacion); origen BF16 |

## Arquitectura y entrenamiento

El repositorio contiene exclusivamente cuantizaciones GGUF derivadas del checkpoint `hletrd/Qwen4-35B-A3B-Uncensored-v3-BF16`, del que no se facilita informacion sobre dataset, numero de tokens de entrenamiento ni proceso de ajuste (RLHF, DPO u otros). La model card adjunta unicamente metadatos tecnicos del proceso de cuantizacion de llama.cpp: `quantize_version: 2`, `convert_type: hf`, `output_tensor_quantised: 1`, y la lista completa de cuantizaciones generadas mediante ponderacion imatrix.

El sufijo `i1` indica cuantizacion con importancia calculada mediante imatrix, una tecnica que asigna mayor precision a los tensores mas sensibles para reducir la perdida de calidad en niveles bajos (IQ1, IQ2, IQ3). El sufijo `Uncensored` sugiere un ajuste que elimina o reduce los filtros de rechazo del modelo original, pero no se documenta en el repositorio ni el metodo empleado ni su alcance.

## Capacidades

- Generacion de texto conversacional en ingles o en otros idiomas no especificados: la etiqueta `conversational` figura en los metadatos.
- Inferencia local mediante llama.cpp y runtimes compatibles con GGUF.
- Compatibilidad con endpoints tipo API segun la etiqueta `endpoints_compatible`.
- No se documentan capacidades de razonamiento avanzado, codigo, matematicas, vision, audio, tool calling ni agentes.
- No se confirma soporte de modo "think" ni etiquetas think en la model card.

## Casos de uso

- Ejecucion local en equipos con GPU de consumo: las variantes IQ4_XS, Q4_K_M y Q3_K_M permiten cargar el modelo en tarjetas de 24 GB o menos dentro de llama.cpp, sin depender de servicios en la nube.
- Prototipado de asistentes conversacionales sin filtros de rechazo: para proyectos de investigacion que requieran probar respuestas sin moderacion, el ajuste "Uncensored" evita rechazos, aunque tambien eleva el riesgo de contenido inapropiado.
- Evaluacion comparativa de tecnicas de cuantizacion: al incluir casi toda la familia IQ y Q, el repo sirve para medir perdida de calidad entre niveles en un mismo modelo, comparando perplejidad antes y despues de cuantizar.
- Despliegue en infraestructura con VRAM limitada: las variantes Q2_K, Q2_K_S e IQ1 permiten ejecutar el modelo en GPUs de 12-16 GB, con degradacion de calidad previsible en los niveles mas bajos.
- Investigacion sobre seguridad y alineamiento: disponer de una version sin censura en GGUF permite estudiar respuestas a prompts que los modelos alineados rechazan, siempre respetando la legislacion aplicable.
- Base para ajuste fino posterior: los pesos BF16 originales (no incluidos aqui, pero referenciados) permiten entrenar adaptadores LoRA o QLoRA antes de cuantizar a GGUF para despliegue.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible.

## Requisitos de hardware

- VRAM estimada: alrededor de 26,0 GB para el conjunto del repositorio, que no se carga completo. Cada variante individual se aproxima a su tamano en disco: las IQ1 pesan en torno a 15-20 GB, Q4_K_M ronda 22-30 GB y Q6_K supera 40 GB, segun el tamano real del modelo (56.376 millones declarados), aunque estas cifras son estimaciones basadas en proporciones habituales de GGUF y no se confirman en el repo.
- GPU recomendadas: H100 o A100 (80 GB) para los niveles Q5_K y Q6_K; RTX 4090 (24 GB) o RTX 3090 para Q4_K_M o IQ4_XS; GPUs de 16 GB para Q3_K_L o Q2_K; GPUs de 12 GB solo con IQ1/IQ2 y contexto reducido.
- Cabe en GPU de consumo: si, en los niveles IQ1 a Q4_K_S, dependiendo del presupuesto de VRAM y de la longitud de contexto activa.
- Opciones de despliegue: llama.cpp, Ollama (importando el GGUF), llama-cpp-python, text-generation-webui y otros servidores compatibles con GGUF. No es compatible con vLLM o TGI en formato GGUF sin conversion previa.
- Latencia y throughput: no disponibles.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Cuantizacion GGUF | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| mradermacher/Qwen4-35B-A3B-Uncensored-v3-BF16-i1-GGUF | 56,37 B segun metadatos (35B-A3B segun nombre) | No disponible | Si, amplia familia IQ/Q | No disponible | Hub, sin descargas |
| hletrd/Qwen4-35B-A3B-Uncensored-v3-BF16 (base) | 56,37 B | No disponible | BF16 sin cuantizar | No disponible | Hub |
| mradermacher/mixtral-8x7b-instruct-v0.1-GGUF | 46,7 B (12,9 B activos) | 32.768 | Si, imatrix | Apache 2.0 | Hub, amplio uso |
| mradermacher/DeepSeek-V2-Lite-GGUF | 15,7 B (2,4 B activos) | 32.768 | Si | Licencia DeepSeek | Hub |

La comparativa se limita a modelos MoE ligeros con cuantizaciones de mradermacher; los datos de rendimiento del modelo evaluado no estan disponibles para una comparacion numerica.

## Limitaciones y advertencias

- Licencia no declarada: no se especifica si permite uso comercial, modificacion o redistribucion, lo que impide recomendarlo en produccion sin aclaracion previa del autor.
- El sufijo "Uncensored" indica que el modelo ha sido ajustado para ignorar filtros de seguridad, con riesgo elevado de contenido ofensivo, ilegal o peligroso.
- No hay informacion sobre sesgos, idiomas reales de entrenamiento ni calidad de alineamiento.
- Riesgo de alucinacion estandar en modelos de lenguaje; no hay evaluaciones que lo mitiguen.
- Posible inconsistencia de metadatos: los parametros declarados (56,37 B) no coinciden con la nomenclatura "35B-A3B", lo que complica estimar requisitos reales de VRAM en niveles bajos.
- Las cuantizaciones IQ1 e IQ2 degradan notablemente la calidad; no son recomendables para tareas de razonamiento.
- El repositorio no registra descargas ni likes en la fecha de consulta, por lo que no hay evidencia de uso comunitario ni validacion independiente.

## Enlaces

- Repositorio Hugging Face: https://huggingface.co/mradermacher/Qwen4-35B-A3B-Uncensored-v3-BF16-i1-GGUF
- Modelo base referenciado: https://huggingface.co/hletrd/Qwen4-35B-A3B-Uncensored-v3-BF16
- Perfil del autor: https://huggingface.co/mradermacher
