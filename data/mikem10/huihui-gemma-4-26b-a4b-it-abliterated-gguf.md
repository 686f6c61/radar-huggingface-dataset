# MikeM10/Huihui-gemma-4-26B-A4B-it-abliterated-GGUF

## Resumen

Huihui-gemma-4-26B-A4B-it-abliterated-GGUF es una cuantizacion en formato GGUF del modelo huihui-ai/Huihui-gemma-4-26B-A4B-it-abliterated, una variante "abliterated" (sin las capas de rechazo del modelo original) del Gemma 4 de Google en su version instruct de 26B parametros con arquitectura Mixture-of-Experts (A4B indica aproximadamente 4B parametros activos). El modelo cuenta con 25.233.142.046 parametros totales segun los metadatos del Hub y esta orientado a generacion conversacional y tareas de vision, ya que la model card indica explicitamente que se trata de un modelo multimodal con soporte de imagenes mediante archivos mmproj.

El repositorio lo publica el usuario MikeM10 y contiene cuantizaciones generadas con la herramienta de mradermacher (quants ponderados con imatrix), con un catalogo que cubre desde IQ1_S (8,4 GB) hasta Q6_K. El modelo esta etiquetado como "uncensored" y "abliterated", lo que implica que se han modificado los pesos para eliminar los mecanismos de rechazo del modelo base. La licencia declarada en el Hub es apache-2.0, aunque la model card enlaza a la licencia oficial de Gemma 4 de Google, lo que introduce una discrepancia importante que conviene revisar antes de un uso comercial.

Su relevancia practica reside en que permite ejecutar un modelo MoE de ~26B parametros totales con solo ~4B activos en hardware de consumo mediante cuantizacion GGUF, manteniendo capacidades conversacionales y de vision, y con la particularidad de que los filtros de seguridad han sido eliminados, lo que lo hace adecuado para investigacion sobre alineacion y para casos de uso donde los rechazos del modelo original resultan limitantes.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Mixture-of-Experts (MoE) tipo transformer, segun la nomenclatura A4B del modelo base; detalles internos no disponibles |
| Parametros totales | 25.233.142.046 (~25,2B) |
| Parametros activos | ~4B (segun la nomenclatura A4B; cifra exacta no disponible) |
| Longitud de contexto | no disponible |
| Tipos de cuantizacion | GGUF: IQ1_S, IQ1_M, IQ2_XXS, IQ2_XS, IQ2_S, IQ2_M, Q2_K, Q2_K_S, IQ3_XXS, IQ3_XS, IQ3_S, Q3_K_S, IQ3_M, Q3_K_M, Q3_K_L, IQ4_XS, Q4_0, Q4_K_S, Q4_1, Q4_K_M, Q5_K_S, Q5_K_M, Q6_K, IQ4_NL (small); tambien imatrix y quants estaticos en el repo de mradermacher |
| Idiomas soportados | en (ingles, segun metadatos del Hub) |
| Licencia | apache-2.0 declarada en el Hub; la model card enlaza a la licencia oficial de Gemma 4 de Google (discrepancia a revisar) |
| Formato de pesos | GGUF (cuantizado); el modelo base esta en formato transformers/safetensors |

## Arquitectura y entrenamiento

El modelo base es una variante abliterated de Gemma 4 en su version instruct de 26B parametros con arquitectura Mixture-of-Experts, donde la nomenclatura "A4B" indica que solo se activan aproximadamente 4 mil millones de parametros por token, lo que reduce el coste computacional de inferencia respecto a un modelo denso de 26B. La tecnica de "abliteration" consiste en identificar y modificar las direcciones de activacion asociadas al rechazo en los pesos del modelo, de modo que el modelo deja de negarse a responder a ciertas peticiones. No se dispone de informacion sobre el numero de tokens de entrenamiento, la composicion del dataset ni si se aplicaron tecnicas de RLHF o DPO en el modelo original; estos datos no estan disponibles en la informacion proporcionada.

La cuantizacion GGUF ha sido realizada por mradermacher con quants ponderados mediante imatrix, un metodo que calcula una matriz de importancia a partir de datos de calibracion para asignar mas bits a las capas mas sensibles y menos a las menos relevantes, mejorando la calidad respecto a cuantizaciones uniformes del mismo tamano. La model card indica que se trata de un modelo de vision, por lo que los archivos mmproj (proyeccion multimodal) estan disponibles en el repositorio estatico de mradermacher. El repositorio de MikeM10 ocupa 300,9 GB en total, lo que refleja el conjunto completo de cuantizaciones y archivos auxiliares.

## Capacidades

- Generacion de texto conversacional en ingles, orientada a dialogos multi-turno.
- Capacidades de vision: la model card indica explicitamente que es un modelo de vision y que los archivos mmproj estan en el repositorio estatico, lo que permite procesar imagenes junto con texto.
- Razonamiento y generacion de codigo: capacidades heredadas del modelo base Gemma 4 instruct, aunque no se documentan detalles especificos en la informacion disponible.
- Comportamiento "uncensored": los filtros de rechazo han sido eliminados mediante abliteration, por lo que el modelo responde a peticiones que el modelo original rechazaria.
- Soporte de tool calling / function calling: no disponible en la informacion proporcionada.
- Soporte de agentes y razonamiento multi-paso: no disponible en la informacion proporcionada.
- Capacidades multilingues: limitadas al ingles segun los metadatos del Hub (language: en).
- Modo de pensamiento (thinking): no disponible en la informacion proporcionada.

## Casos de uso

- Investigacion sobre alineacion y seguridad: el modelo permite estudiar el comportamiento de un modelo sin filtros de rechazo para analizar sesgos, riesgos y diferencias respecto al modelo original, gracias a que la abliteration elimina las capas de rechazo y facilita la comparacion controlada.
- Ejecucion local en hardware de consumo: al ser un MoE con ~4B parametros activos y cuantizaciones desde 8,4 GB (IQ1_S) hasta ~20 GB (Q6_K), puede desplegarse en GPU consumer como una RTX 4090 con cuantizaciones Q4_K_M (16,9 GB) o Q5_K_S (18,1 GB), manteniendo capacidades conversacionales y de vision.
- Analisis de imagenes en local: gracias a los archivos mmproj del repositorio estatico, el modelo puede procesar imagenes junto con texto en entornos sin conexion, adecuado para tareas de descripcion de imagenes o extraccion de informacion visual en flujos privados.
- Generacion de contenido sin restricciones creativas: para proyectos de escritura creativa o generacion de escenarios donde los rechazos del modelo original resultan limitantes, el modelo abliterated ofrece respuestas sin las negativas tipicas del modelo alineado.
- Prototipado de asistentes conversacionales en ingles: con cuantizaciones Q4_K_M o Q4_K_S (15,6-16,9 GB) se puede montar un asistente conversacional local con llama.cpp u Ollama para pruebas de concepto en ingles.
- Evaluacion de cuantizaciones GGUF: el catalogo de 24+ tipos de cuantizacion con imatrix permite comparar la degradacion de calidad entre IQ1 y Q6 en un modelo MoE, util para investigar el impacto de la cuantizacion en modelos de este tipo.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible.

## Requisitos de hardware

- VRAM estimada para inferencia: entre ~8,4 GB (IQ1_S) y ~20 GB (Q6_K) solo para los pesos; hay que anadir overhead de contexto KV cache, que depende de la longitud de contexto no documentada. Para cuantizaciones recomendadas: Q4_K_M ~16,9 GB, Q4_K_S ~15,6 GB, Q5_K_S ~18,1 GB.
- GPU recomendadas: RTX 4090 (24 GB) puede ejecutar Q4_K_M, Q5_K_S y Q6_K con margen; RTX 3090 (24 GB) equivalente; GPUs de 16 GB (RTX 4080, RTX 4060 Ti 16GB) pueden ejecutar Q4_K_S (15,6 GB) con poco margen para contexto; GPUs de 12 GB requieren cuantizaciones IQ3 o inferiores (11,4-13,9 GB).
- Cabe en consumer GPU: si, en RTX 4090/3090 con cuantizaciones Q4-Q6; en GPUs de 12-16 GB con cuantizaciones IQ3/Q4_K_S; en GPUs de 8 GB solo con IQ1/IQ2 (calidad muy degradada).
- Opciones de despliegue: llama.cpp, Ollama, LM Studio, y cualquier runtime compatible con GGUF; los archivos mmproj permiten vision en llama.cpp. vLLM y TGI no soportan GGUF de forma nativa, por lo que para esos runtimes habria que usar el modelo base en safetensors.
- Latencia y throughput estimados: no disponibles en la informacion proporcionada.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Licencia | Disponibilidad | Notas |
|---|---|---|---|---|---|
| Huihui-gemma-4-26B-A4B-it-abliterated-GGUF (este) | ~25,2B totales, ~4B activos | no disponible | apache-2.0 declarada / Gemma 4 license enlazada | GGUF en HF (MikeM10 y mradermacher) | Abliterated, vision, solo ingles |
| huihui-ai/Huihui-gemma-4-26B-A4B-it-abliterated (base) | ~25,2B totales, ~4B activos | no disponible | apache-2.0 / Gemma 4 license | safetensors en HF | Version sin cuantizar del mismo modelo |
| mradermacher/Huihui-gemma-4-26B-A4B-it-abliterated-GGUF (estatico) | ~25,2B totales, ~4B activos | no disponible | apache-2.0 / Gemma 4 license | GGUF estatico en HF | Quants estaticos y mmproj del mismo modelo |
| mradermacher/Huihui-gemma-4-26B-A4B-it-abliterated-i1-GGUF | ~25,2B totales, ~4B activos | no disponible | apache-2.0 / Gemma 4 license | GGUF imatrix en HF | Quants imatrix del mismo modelo (origen de los archivos) |

No se dispone de datos de benchmarks ni de modelos comparables de otros desarrolladores en la informacion proporcionada; las alternativas listadas son variantes del mismo modelo base.

## Limitaciones y advertencias

- Sesgos conocidos: al ser un modelo abliterated, se han eliminado los mecanismos de rechazo, lo que aumenta el riesgo de generar contenido danino, sesgado o inapropiado sin advertencia; no se han documentado evaluaciones de sesgo en la informacion disponible.
- Riesgo de alucinacion: no se han publicado benchmarks que cuantifiquen la tasa de alucinacion; como todo modelo de lenguaje, puede inventar informacion, y la abliteration puede agravar este riesgo al reducir la cautela del modelo.
- Limitaciones de contexto o idioma: el modelo solo declara soporte de ingles (language: en); la longitud de contexto no esta disponible, lo que impide planificar aplicaciones que requieran ventanas largas.
- Restricciones de licencia: existe una discrepancia entre la licencia apache-2.0 declarada en los metadatos del Hub y el enlace a la licencia oficial de Gemma 4 de Google en la model card; antes de un uso comercial debe verificarse cual aplica, ya que la licencia de Gemma suele imponer condiciones adicionales (uso aceptable, atribucion, restricciones de redistribucion).
- Caveat para produccion: las cuantizaciones IQ1 e IQ2 (8,4-10,7 GB) tienen calidad muy degradada segun las notas de la propia model card ("for the desperate", "very low quality"); para produccion se recomienda Q4_K_M o superior. El repo ocupa 300,9 GB, por lo que conviene descargar solo el archivo necesario. El modelo tiene 0 descargas y 0 likes en el momento de la consulta, sin validacion comunitaria.
- La model card original esta parcialmente truncada en la informacion proporcionada, por lo que pueden faltar detalles sobre uso y limitaciones.

## Enlaces

- Repositorio Hugging Face: https://huggingface.co/MikeM10/Huihui-gemma-4-26B-A4B-it-abliterated-GGUF
- Modelo base (abliterated): https://huggingface.co/huihui-ai/Huihui-gemma-4-26B-A4B-it-abliterated
- Repositorio de quants estaticos de mradermacher: https://huggingface.co/mradermacher/Huihui-gemma-4-26B-A4B-it-abliterated-GGUF
- Repositorio de quants imatrix de mradermacher: https://huggingface.co/mradermacher/Huihui-gemma-4-26B-A4B-it-abliterated-i1-GGUF
- Pagina de resumen de quants: https://hf.tst.eu/model#Huihui-gemma-4-26B-A4B-it-abliterated-i1-GGUF
- Licencia de Gemma 4: https://ai.google.dev/gemma/docs/gemma_4_license
- README de referencia sobre GGUF (TheBloke): https://huggingface.co/TheBloke/KafkaLM-70B-German-V0.1-GGUF
