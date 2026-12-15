# mradermacher/Tonyukuk-1-GGUF

## Resumen

Tonyukuk-1 es un modelo de lenguaje de tipo Mixture of Experts (MoE) desarrollado por OrkhonAI, orientado principalmente al turco y al ingles. La ficha que nos ocupa es la version cuantizada en GGUF publicada por mradermacher, que facilita su despliegue en entornos locales y con hardware limitado mediante llama.cpp y derivados. El modelo base cuenta con 56.376.690.560 parametros totales segun los metadatos del Hub y esta etiquetado con la arquitectura Qwen4, lo que sugiere una base tecnica inspirada en la familia Qwen.

La relevancia de esta publicacion radica en que ofrece cuantizaciones estaticas en multiples niveles (desde Q2_K hasta Q8_0, ademas de un modulo multimodal mmproj), permitiendo ejecutar un modelo de gran tamano en configuraciones que van desde GPUs de consumo hasta servidores. El modelo se distribuye bajo licencia Apache 2.0, lo que facilita su uso comercial y su integracion en productos.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer Mixture of Experts (etiquetado como Qwen4) |
| Parametros totales | 56.376.690.560 |
| Parametros activos | no disponible |
| Longitud de contexto | no disponible |
| Tipos de cuantizacion | Q2_K, Q3_K_S, Q3_K_M, Q3_K_L, IQ4_XS, Q4_K_S, Q4_K_M, Q5_K_S, Q5_K_M, Q6_K, Q8_0, mmproj-Q8_0, mmproj-f16 |
| Idiomas soportados | Turco (tr), ingles (en) |
| Licencia | Apache 2.0 |
| Formato de pesos | GGUF (cuantizacion de OrkhonAI/Tonyukuk-1) |

## Arquitectura y entrenamiento

El modelo sigue una arquitectura de tipo Mixture of Experts (MoE) segun las etiquetas de la model card, con 56.376 millones de parametros totales. La etiqueta "qwen4" indica que la arquitectura esta basada en la familia Qwen4, aunque no se dispone de detalles especificos sobre el numero de expertos, los parametros activos por token ni la configuracion de atencion.

No se ha publicado informacion sobre el numero de tokens de entrenamiento, la composicion del dataset, ni si se aplicaron tecnicas de RLHF o DPO. La model card de la cuantizacion no incluye detalles de entrenamiento; unicamente indica que se trata de cuantizaciones estaticas del modelo base OrkhonAI/Tonyukuk-1. Tampoco se documentan innovaciones tecnicas especificas como decodificacion especulativa o atencion lineal.

## Capacidades

- Generacion de texto conversacional en turco e ingles, segun las etiquetas "conversational" y los idiomas declarados.
- Soporte multimodal: la presencia de archivos mmproj (multi-modal supplement) indica capacidad de procesamiento de imagenes, aunque no se detalla el alcance exacto.
- Razonamiento y generacion de codigo: no disponible (no se documenta explicitamente en la informacion proporcionada).
- Tool calling / function calling: no disponible.
- Soporte de agentes y razonamiento multi-paso: no disponible.
- Capacidades multilingues limitadas a turco e ingles.

## Casos de uso

- Atencion al cliente en turco: el modelo puede gestionar conversaciones multi-turno en turco e ingles, aprovechando su naturaleza conversacional y su licencia Apache 2.0 para integrarse en sistemas de soporte sin restricciones comerciales.
- Procesamiento de documentos con imagenes: gracias a los archivos mmproj incluidos, puede utilizarse para tareas de comprension de imagenes combinadas con texto, como extraccion de informacion de capturas o documentos escaneados.
- Despliegue local en estaciones de trabajo: las cuantizaciones Q4_K_S (35,3 GB) y Q4_K_M (36,7 GB) permiten ejecutar el modelo en equipos con 48 GB de VRAM o en configuraciones con offloading a RAM.
- Investigacion en modelos MoE turcos: util para investigadores que necesiten evaluar el rendimiento de un MoE de 56B en tareas de procesamiento de lenguaje natural en turco.
- Traduccion y generacion de contenido bilingue turco-ingles: el soporte de ambos idiomas permite tareas de traduccion, redaccion y resumen en contextos bilingues.
- Prototipado rapido con llama.cpp: la disponibilidad de cuantizaciones desde Q2_K (25,7 GB) hasta Q8_0 (60,4 GB) facilita experimentar con distintos compromisos de calidad y recursos en pipelines de desarrollo.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible.

## Requisitos de hardware

- VRAM estimada para inferencia: entre 25,7 GB (Q2_K) y 60,4 GB (Q8_0) solo para los pesos; hay que anadir el espacio para la cache KV, que depende de la longitud de contexto (no disponible).
- GPU recomendadas: para Q4_K_M (36,7 GB) se necesita al menos una GPU con 48 GB de VRAM (A6000, L40S, A100 80GB) o configuraciones multi-GPU. Para Q8_0 (60,4 GB) se recomienda A100 80GB o H100.
- Cabe en GPU de consumo: las cuantizaciones Q2_K (25,7 GB) y Q3_K_S (27,9 GB) pueden caber en una RTX 4090 (24 GB) solo con offloading parcial a RAM; no caben completamente en una GPU de consumo de 24 GB.
- Opciones de despliegue: llama.cpp, Ollama, y cualquier runtime compatible con GGUF; tambien es posible usar los pesos originales con transformers y vLLM.
- Latencia y throughput estimados: no disponible.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Licencia | Formato | Notas |
|---|---|---|---|---|---|
| Tonyukuk-1 (GGUF) | 56,4B | no disponible | Apache 2.0 | GGUF | MoE turco-ingles, cuantizaciones multiples |
| OrkhonAI/Tonyukuk-1 | 56,4B | no disponible | Apache 2.0 | safetensors (original) | Modelo base sin cuantizar |
| Qwen2.5-72B | 72B | 128K | Apache 2.0 (segun version) | safetensors, GGUF | Alternativa densa multilingue |
| Mixtral 8x7B | 46,7B | 32K | Apache 2.0 | safetensors, GGUF | MoE con 12,9B activos |

La comparativa con Qwen2.5-72B y Mixtral 8x7B es orientativa, ya que no se dispone de datos de rendimiento de Tonyukuk-1 para establecer comparaciones cuantitativas.

## Limitaciones y advertencias

- Sesgos conocidos: no disponible; no se documentan analisis de sesgo.
- Riesgo de alucinacion: inherente a los modelos de lenguaje; no se han publicado evaluaciones especificas.
- Limitaciones de contexto o idioma: solo se declaran turco e ingles; el rendimiento en otros idiomas no esta garantizado. La longitud de contexto no esta documentada.
- Restricciones de licencia: Apache 2.0 permite uso comercial, modificacion y distribucion, siempre que se incluya el aviso de licencia y atribucion.
- Caveats para produccion: las cuantizaciones de baja precision (Q2_K, Q3_K_S) pueden degradar significativamente la calidad; se recomienda Q4_K_M o superior para produccion. La ausencia de datos de benchmarks impide validar el rendimiento real frente a alternativas.
- El modelo base es de reciente creacion (diciembre de 2026 segun metadatos) y cuenta con pocas descargas (902) y cero likes, lo que sugiere una adopcion limitada y poca validacion comunitaria.

## Enlaces

- Hugging Face (cuantizacion): https://huggingface.co/mradermacher/Tonyukuk-1-GGUF
- Modelo base: https://huggingface.co/OrkhonAI/Tonyukuk-1
- Pagina de descargas de mradermacher: https://hf.tst.eu/model#Tonyukuk-1-GGUF
- Guia de uso de GGUF (TheBloke): https://huggingface.co/TheBloke/KafkaLM-70B-German-V0.1-GGUF
- Grafica de calidad de cuantizaciones: https://www.nethype.de/huggingface_embed/quantpplgraph.png
- Notas sobre cuantizaciones: https://gist.github.com/Artefact2/b5f810600771265fc1e39442288e8ec9
- Solicitudes de cuantizacion: https://huggingface.co/mradermacher/model_requests
