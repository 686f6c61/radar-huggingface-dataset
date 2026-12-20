# mradermacher/Qwen4-35B-A3B-Heretic-NoRefusal-Balance-i1-GGUF

## Resumen

`mradermacher/Qwen4-35B-A3B-Heretic-NoRefusal-Balance-i1-GGUF` es una recopilacion de cuantizaciones GGUF con calibracion imatrix (familia i1) del modelo `sss22213/Qwen4-35B-A3B-Heretic-NoRefusal-Balance`, una variante de Qwen4 de arquitectura MoE con 35B de parametros totales y 3B activos por token. El modelo base ha sido modificado mediante tecnicas de "abliteration" (ablacion de rangos arbitrarios) para reducir los rechazos del modelo, es decir, eliminar el comportamiento de negativa a responder ante peticiones sensibles.

El paquete lo publica mradermacher, un conocido cuantizador de la comunidad open source, y ofrece una bateria amplia de formatos GGUF (desde Q2_K hasta Q6_K, incluyendo variantes IQ) pensados para ejecucion local con llama.cpp u Ollama. Es relevante porque permite desplegar un MoE de 35B en hardware de consumo mediante cuantizaciones de 25-35 GB, aunque el ajuste de alineacion del modelo base introduce caveats importantes de seguridad.

Los metadatos del Hub indican 56.376.690.560 parametros de pesos completos y un tamano de repositorio de 181,6 GB, coherente con la suma de todas las cuantizaciones publicadas. La licencia declarada es Apache 2.0 y los idiomas soportados son ingles y chino.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | MoE (Mixture of Experts), transformer; etiqueta `qwen4_moe` |
| Parametros totales | 56.376.690.560 (metadatos del Hub); nombre comercial 35B |
| Parametros activos | 3B (segun el sufijo A3B del nombre) |
| Longitud de contexto | no disponible |
| Tipos de cuantizacion | i1-Q2_K, i1-IQ3_XXS, i1-IQ3_M, i1-Q4_K_S (listados en la model card); el autor menciona ademas Q2_K_S, IQ1_M, IQ1_S, IQ2_M, IQ2_S, IQ2_XS, IQ2_XXS, IQ3_XS, IQ3_S, Q3_K_S, Q3_K_M, Q3_K_L, Q4_0, Q4_1, Q4_K_M, IQ4_NL, IQ4_XS, Q5_K_S, Q5_K_M, Q6_K |
| Idiomas soportados | en, zh |
| Licencia | apache-2.0 |
| Formato de pesos | GGUF (cuantizaciones i1 con imatrix); el modelo base en safetensors |

## Arquitectura y entrenamiento

El modelo base es un MoE de tipo Qwen4 con 35B de parametros totales y 3B activos por token, lo que permite un coste de inferencia cercano al de un modelo denso de 3B manteniendo la capacidad de un modelo de 35B. La model card no proporciona detalles sobre el numero de tokens de entrenamiento, la composicion del dataset original ni si se aplico RLHF o DPO.

La modificacion "Heretic-NoRefusal-Balance" aplica ablacion de rangos arbitrarios (arbitrary-rank-ablation) sobre el modelo base, una tecnica de abliteration que identifica y elimina direcciones del espacio de activaciones asociadas al rechazo. Los datasets citados en los metadatos (`mlabonne/harmless_alpaca`, `mlabonne/harmful_behaviors`, `JailbreakBench/JBB-Behaviors`) se emplean tipicamente para evaluar o calibrar el equilibrio entre utilidad y rechazo tras la ablacion. La model card indica que es un modelo de vision, con ficheros mmproj disponibles en el repositorio estatico.

## Capacidades

- Generacion de texto conversacional en ingles y chino.
- Razonamiento y generacion de codigo (capacidades heredadas del modelo base Qwen4, no detalladas en la model card).
- Capacidad multimodal de vision segun la model card ("This is a vision model"), con ficheros mmproj en el repositorio estatico.
- Comportamiento "uncensored": reduccion deliberada de rechazos ante peticiones sensibles.
- Soporte de cuantizacion imatrix para calidad mejorada en tamanos bajos.
- No se documenta en la informacion disponible soporte explicito de tool calling, function calling ni agentes multi-step.

## Casos de uso

- Investigacion sobre alineacion y seguridad: el modelo sirve como caso de estudio para medir como afecta la abliteration a la tasa de rechazo y a la utilidad general, comparando con el Qwen4 original.
- Evaluacion de jailbreaks: util para probar defensas y detectores de contenido en pipelines de moderacion, ya que genera respuestas que un modelo alineado rechazaria.
- Despliegue local en estaciones de trabajo: las cuantizaciones i1-Q4_K_S (35,3 GB) permiten ejecutar un MoE de 35B en GPU de 48 GB o en configuraciones CPU+GPU con llama.cpp.
- Generacion de texto creativo sin filtros: escritura de ficcion, guiones o dialogos donde el autor necesita respuestas sin negativas por contenido sensible.
- Analisis de documentos en ingles y chino: el soporte bilingue permite procesar corpus en ambos idiomas con un unico modelo.
- Experimentacion con cuantizaciones: el fichero imatrix incluido (0,5 GB) permite al usuario generar sus propias cuantizaciones adaptadas a su dominio.
- Prototipado de asistentes conversacionales: la ventana de contexto no esta documentada, por lo que su uso en conversaciones multi-turno largas requiere verificacion previa.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible.

## Requisitos de hardware

- VRAM estimada para inferencia: aproximadamente 26-29 GB para i1-IQ3_XXS/i1-IQ3_M, 35 GB para i1-Q4_K_S y 25,7 GB para i1-Q2_K (tamanos de fichero de la model card).
- GPU recomendadas: A100 40/80 GB, H100, L40S o RTX 6000 Ada para cuantizaciones Q4; RTX 4090 (24 GB) solo admite cuantizaciones IQ2/IQ3 parcialmente con offload a CPU.
- Cabe en GPU de consumo: si, en RTX 4090/3090 con cuantizaciones de 2-3 bits y offload parcial; en configuraciones de 48 GB (RTX A6000, dos 4090) con Q4_K_S.
- Opciones de despliegue: llama.cpp, Ollama, LM Studio, text-generation-webui; vLLM y TGI no consumen GGUF directamente.
- Latencia y throughput: no disponibles; al ser MoE con 3B activos, el throughput esperado es superior al de un denso de 35B, pero no hay mediciones publicadas.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Licencia | Formato | Notas |
|---|---|---|---|---|---|
| Qwen4-35B-A3B-Heretic-NoRefusal-Balance (i1-GGUF) | 35B totales / 3B activos | no disponible | Apache 2.0 | GGUF | Variante abliterated, sin rechazos |
| Qwen4-35B-A3B (base) | 35B totales / 3B activos | no disponible | Apache 2.0 | safetensors | Modelo original alineado |
| mradermacher/Qwen4-35B-A3B-Heretic-NoRefusal-Balance-GGUF | 35B totales / 3B activos | no disponible | Apache 2.0 | GGUF | Cuantizaciones estaticas (sin imatrix) |
| Otros MoE de ~30-40B (p. ej. Mixtral 8x7B) | 46,7B totales / 12,9B activos | 32K | Apache 2.0 | safetensors/GGUF | Referencia de categoria MoE |

## Limitaciones y advertencias

- La abliteration elimina el comportamiento de rechazo, lo que incrementa el riesgo de generar contenido danino, ilegal o inseguro; no es apto para productos orientados al publico sin capas de moderacion adicionales.
- Riesgo de alucinacion no cuantificado: no hay benchmarks publicados para esta variante.
- La ablacion puede degradar capacidades generales (razonamiento, codigo) respecto al modelo base; no se documenta la magnitud de la degradacion.
- Solo se declaran ingles y chino; el rendimiento en castellano no esta verificado.
- La longitud de contexto no esta documentada en la informacion disponible.
- La licencia Apache 2.0 cubre el modelo base, pero el uso comercial de una variante sin rechazos conlleva responsabilidad legal sobre el contenido generado.
- El repositorio ocupa 181,6 GB; descargar solo la cuantizacion necesaria.
- El modelo tiene 0 descargas y 0 likes en el momento de la consulta: no hay validacion comunitaria de su calidad.

## Enlaces

- Repositorio GGUF i1: https://huggingface.co/mradermacher/Qwen4-35B-A3B-Heretic-NoRefusal-Balance-i1-GGUF
- Repositorio GGUF estatico: https://huggingface.co/mradermacher/Qwen4-35B-A3B-Heretic-NoRefusal-Balance-GGUF
- Modelo base: https://huggingface.co/sss22213/Qwen4-35B-A3B-Heretic-NoRefusal-Balance
- Pagina de conveniencia del autor: https://hf.tst.eu/model#Qwen4-35B-A3B-Heretic-NoRefusal-Balance-i1-GGUF
- FAQ y peticiones de cuantizacion: https://huggingface.co/mradermacher/model_requests
- Grafica de calidad de cuantizaciones: https://www.nethype.de/huggingface_embed/quantpplgraph.png
- Notas sobre cuantizaciones de Artefact2: https://gist.github.com/Artefact2/b5f810600771265fc1e39442288e8ec9
