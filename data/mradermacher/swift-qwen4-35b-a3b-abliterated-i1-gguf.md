# mradermacher/Swift-Qwen4-35B-A3B-Abliterated-i1-GGUF

## Resumen

`mradermacher/Swift-Qwen4-35B-A3B-Abliterated-i1-GGUF` es una cuantizacion en formato GGUF, generada con metodo imatrix, del modelo `andrewting/Swift-Qwen4-35B-A3B-Abliterated`, una variante "abliterated" (con los mecanismos de rechazo reducidos) de un modelo Qwen de cuarta generacion con arquitectura MoE. El nombre indica 35.000 millones de parametros totales y aproximadamente 3.000 millones de parametros activos por token, si bien los metadatos del Hub registran 56.376.690.560 parametros en los pesos completos. La model card tambien lo describe como modelo de vision, con ficheros mmproj disponibles en el repositorio estatico.

El modelo lo publica mradermacher, un autor conocido por producir cuantizaciones GGUF de terceros; no es el desarrollador del modelo original. La relevancia actual radica en que permite ejecutar localmente un modelo MoE grande con cuantizaciones agresivas (desde ~40 GB en IQ1_S hasta ~56 GB en IQ3_S, con variantes superiores en el listado de tipos) en hardware de consumo de gama alta o en estaciones de trabajo con GPU de 48-80 GB. La licencia declarada es Apache 2.0.

La ficha se basa unicamente en los metadatos y la model card disponibles; los datos de entrenamiento, contexto y benchmarks no se detallan en la informacion proporcionada.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | MoE (Mixture of Experts) sobre transformer, segun etiquetas `qwen4` y `moe` |
| Parametros totales | 56.376.690.560 (metadatos del Hub); el nombre indica 35B |
| Parametros activos | ~3B (segun el sufijo A3B del nombre) |
| Longitud de contexto | no disponible |
| Tipos de cuantizacion | i1-IQ1_S, i1-IQ1_M, i1-IQ2_XXS, i1-IQ2_XS, i1-IQ2_S, i1-IQ2_M, i1-Q2_K_S, i1-Q2_K, i1-IQ3_XXS, i1-IQ3_XS, i1-Q3_K_S, i1-IQ3_S y superiores listados en la model card (Q3_K_M, Q3_K_L, Q4_K_S, Q4_K_M, Q5_K_S, Q5_K_M, Q6_K, IQ4_XS, IQ4_NL, Q4_0, Q4_1, IQ3_M, IQ3_XXS, IQ2_M, IQ2_S, IQ2_XS, IQ1_M, IQ1_S) |
| Idiomas soportados | Ingles (`en` en la model card) |
| Licencia | Apache 2.0 |
| Formato de pesos | GGUF (cuantizaciones imatrix i1); modelo base en safetensors via transformers |

## Arquitectura y entrenamiento

El modelo sigue una arquitectura Mixture of Experts (MoE) con aproximadamente 35.000 millones de parametros totales y unos 3.000 millones activos por token, segun la nomenclatura del repositorio. La variante "abliterated" implica que se ha aplicado una tecnica de ablacion de direcciones de rechazo en los pesos para reducir la tasa de negativas del modelo; la model card lo etiqueta como `refusal-reduced` y `experimental`. La model card tambien indica que es un modelo de vision, con ficheros mmproj en el repositorio estatico.

No se dispone de informacion sobre el numero de tokens de entrenamiento, la composicion del dataset, el uso de RLHF/DPO ni innovaciones tecnicas especificas (decodificacion especulativa, atencion lineal, etc.). Las cuantizaciones se han generado con el metodo imatrix de mradermacher (`convert_type: hf`, `quantize_version: 2`, `output_tensor_quantised: 1`).

## Capacidades

- Generacion de texto conversacional en ingles (etiqueta `conversational`).
- Razonamiento y generacion de codigo: capacidades esperables por la familia Qwen, aunque no se detallan en la model card.
- Capacidad de vision: la model card indica explicitamente que es un modelo de vision y remite a los ficheros mmproj del repositorio estatico.
- Modo de rechazo reducido ("abliterated"): menor probabilidad de respuestas negativas ante peticiones que el modelo original rechazaria.
- Compatibilidad con endpoints (`endpoints_compatible` en los tags del Hub).
- Soporte de tool calling / function calling: no disponible en la informacion proporcionada.
- Soporte multilingue: limitado a ingles segun la model card.
- Capacidades de agente y razonamiento multi-paso: no disponibles en la informacion proporcionada.

## Casos de uso

- Inferencia local en estaciones de trabajo: con cuantizaciones i1-Q4_K_M o i1-Q5_K_M el modelo puede ejecutarse en GPU de 48-80 GB (A6000, A100 80GB, H100) o en configuraciones multi-GPU, aprovechando los ~3B parametros activos para obtener throughput alto con calidad de un modelo MoE grande.
- Investigacion sobre alineacion y rechazo: la variante abliterated permite estudiar el comportamiento del modelo con los mecanismos de rechazo reducidos, util en lineas de investigacion sobre seguridad, red teaming y analisis de sesgos.
- Procesamiento de imagenes y texto combinados: al ser un modelo de vision con ficheros mmproj, puede usarse para tareas de descripcion de imagenes, extraccion de informacion de documentos escaneados o analisis visual asistido, siempre que se cargue el proyector multimodal correspondiente.
- Despliegue en entornos con memoria limitada: las cuantizaciones IQ2/IQ3 (44-56 GB) permiten servir el modelo en GPUs de 48 GB con perdida de calidad controlada, util para prototipado y evaluacion rapida.
- Generacion de codigo y asistencia conversacional: en pipelines de desarrollo con llama.cpp u Ollama, el modelo puede integrarse como asistente local en ingles para tareas de programacion y explicacion tecnica.
- Evaluacion comparativa de cuantizaciones: el repositorio incluye un amplio rango de cuantizaciones (desde IQ1_S hasta Q6_K), lo que permite medir el impacto de la cuantizacion en calidad y latencia sobre un mismo modelo base.
- Fine-tuning y experimentacion: la licencia Apache 2.0 y el formato GGUF permiten usar el modelo como base para experimentos de ajuste o destilacion en entornos de investigacion.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible.

## Requisitos de hardware

- VRAM estimada para inferencia: entre ~40 GB (i1-IQ1_S) y ~56 GB (i1-IQ3_S) segun el listado de cuantizaciones; las cuantizaciones superiores (Q4_K_M, Q5_K_M, Q6_K) requieren mas memoria, no detallada en la informacion proporcionada.
- GPU recomendadas: A100 80GB, H100 80GB, A6000 48GB (para cuantizaciones IQ2/IQ3), o configuraciones multi-GPU.
- GPU de consumo: las cuantizaciones mas bajas (IQ1_S ~40 GB, IQ2_XXS ~44 GB) no caben en una RTX 4090 de 24 GB; seria necesario repartir entre varias GPU o usar memoria del sistema con llama.cpp.
- Opciones de despliegue: llama.cpp, Ollama, y cualquier runtime compatible con GGUF; la model card menciona `endpoints_compatible` y `transformers` como libreria.
- Latencia y throughput estimados: no disponibles en la informacion proporcionada.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Licencia | Formato | Notas |
|---|---|---|---|---|---|
| Swift-Qwen4-35B-A3B-Abliterated-i1-GGUF | 56.376.690.560 (metadatos); ~35B totales / ~3B activos segun nombre | no disponible | Apache 2.0 | GGUF (i1 imatrix) | Variante abliterated, vision, solo ingles |
| andrewting/Swift-Qwen4-35B-A3B-Abliterated | ~35B totales / ~3B activos | no disponible | Apache 2.0 | safetensors | Modelo base sin cuantizar |
| mradermacher/Swift-Qwen4-35B-A3B-Abliterated-GGUF | ~35B totales / ~3B activos | no disponible | Apache 2.0 | GGUF (estaticas) | Cuantizaciones estaticas del mismo modelo |
| Otros modelos Qwen MoE de tamano similar | no disponible | no disponible | no disponible | no disponible | No se dispone de datos comparativos en la informacion proporcionada |

## Limitaciones y advertencias

- Modelo "abliterated": la reduccion de rechazos puede aumentar la probabilidad de generar contenido inapropiado o danino; no es recomendable su despliegue en produccion orientada al publico sin filtros adicionales.
- Riesgo de alucinacion: no se han publicado evaluaciones de fidelidad; como cualquier LLM, puede inventar datos.
- Idiomas: la model card solo declara ingles; el rendimiento en castellano no esta garantizado.
- Longitud de contexto: no disponible; no se puede asumir una ventana concreta sin consultar el modelo base.
- Cuantizaciones agresivas: las variantes IQ1/IQ2 y Q2_K tienen calidad reducida segun las notas de la model card ("very low quality", "for the desperate"); para produccion se recomienda Q4_K_M o superior.
- Licencia Apache 2.0: permite uso comercial, pero el modelo base y la variante abliterated deben verificarse por separado.
- Modelo experimental: la model card lo etiqueta como `experimental`; no hay garantias de estabilidad ni de soporte.
- Vision: requiere cargar los ficheros mmproj del repositorio estatico; sin ellos, el modelo funciona solo como LLM de texto.

## Enlaces

- Hugging Face (cuantizaciones i1): https://huggingface.co/mradermacher/Swift-Qwen4-35B-A3B-Abliterated-i1-GGUF
- Repositorio de cuantizaciones estaticas: https://huggingface.co/mradermacher/Swift-Qwen4-35B-A3B-Abliterated-GGUF
- Modelo base: https://huggingface.co/andrewting/Swift-Qwen4-35B-A3B-Abliterated
- Pagina de resumen y descargas: https://hf.tst.eu/model#Swift-Qwen4-35B-A3B-Abliterated-i1-GGUF
- README de referencia para uso de GGUF: https://huggingface.co/TheBloke/KafkaLM-70B-German-V0.1-GGUF
