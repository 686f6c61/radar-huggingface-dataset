# EthicalSecurity-Agency-ceo/gemma4-E4B-it-Abliterated-AND-Disinhibited-i1-GGUF

## Resumen

`gemma4-E4B-it-Abliterated-AND-Disinhibited-i1-GGUF` es una cuantizacion GGUF en formato imatrix (i1) del modelo `stevenh512/gemma4-E4B-it-Abliterated-AND-Disinhibited`, un derivado de la familia Gemma 4 de Google en variante instruct (it) y tamano E4B. El autor de esta publicacion es EthicalSecurity-Agency-ceo, mientras que la cuantizacion ha sido generada por mradermacher, segun los metadatos de la model card. El modelo base incorpora dos intervenciones de interpretabilidad mecanica: "abliteration" (eliminacion de direcciones de rechazo en el espacio de activaciones) y "disinhibition" (reduccion de las capas de inhibicion conductual), orientadas a modificar el comportamiento de alineamiento del modelo original.

El modelo resuelve un nicho concreto: investigadores de seguridad, interpretabilidad mecanica y evaluacion de alineamiento que necesitan ejecutar localmente una variante de Gemma 4 con las capas de seguridad atenuadas, en formatos cuantizados ligeros (desde ~3,4 GB en IQ1_S hasta ~5,4 GB en Q4_K_M). La relevancia actual reside en que facilita el estudio reproducible de comportamientos "desinhibidos" en modelos de ~7,46 mil millones de parametros totales (metadatos del Hub) sin requerir hardware de datacenter.

Los metadatos del Hub indican 7.463.013.674 parametros de pesos completos, licencia `gemma`, idioma declarado `en`, y un tamano de repositorio de 111,0 GB que aloja todas las variantes de cuantizacion. El pipeline no esta especificado en los metadatos.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer (familia Gemma 4, variante E4B instruct); detalles internos no disponibles |
| Parametros totales | 7.463.013.674 (metadatos del Hub) |
| Parametros activos | no disponible |
| Longitud de contexto | no disponible |
| Tipos de cuantizacion | GGUF imatrix (i1): IQ1_S, IQ1_M, IQ2_XXS, IQ2_XS, IQ2_S, IQ2_M, Q2_K_S, Q2_K, IQ3_XXS, IQ3_XS, Q3_K_S, IQ3_S, IQ3_M, Q3_K_M, Q3_K_L, IQ4_XS, IQ4_NL, Q4_0, Q4_K_S, Q4_K_M, Q5_K_S, Q5_K_M, Q6_K, Q4_1, IQ3_XXS, IQ3_XS, IQ3_S, IQ2_XXS, IQ2_XS, IQ2_S, IQ1_S, IQ1_M, Q2_K, Q2_K_S, Q3_K_S, Q3_K_M, Q3_K_L, Q4_K_S, Q4_K_M, Q5_K_S, Q5_K_M, Q6_K, Q4_0, Q4_1 (lista completa en la model card) |
| Idiomas soportados | en (segun metadatos) |
| Licencia | gemma |
| Formato de pesos | GGUF (imatrix i1); repositorio base en transformers/safetensors no disponible en esta publicacion |
| Tamano del repositorio | 111,0 GB |
| Modelo base | stevenh512/gemma4-E4B-it-Abliterated-AND-Disinhibited |
| Cuantizador | mradermacher |
| Etiquetas | disinhibition, abliteration, gemma, mechanistic-interpretability, alignment, conversational, endpoints_compatible, region:us, imatrix |

## Arquitectura y entrenamiento

La arquitectura subyacente corresponde a la familia Gemma 4 de Google en su variante E4B instruct, segun la nomenclatura del identificador del modelo. No se dispone de informacion detallada en la model card sobre el numero de capas, dimensiones de atencion, tipo de atencion (global/local, sliding window, etc.) ni sobre el regimen de entrenamiento del modelo original. Los metadatos del Hub indican 7.463.013.674 parametros de pesos completos, lo que situa al modelo en el rango de ~7,5 mil millones de parametros, coherente con la designacion E4B de la familia Gemma 4.

Las innovaciones tecnicas destacables de esta publicacion no estan en la arquitectura base, sino en las dos intervenciones aplicadas sobre el modelo instruct original: (1) abliteration, tecnica de interpretabilidad mecanica que identifica y proyecta fuera las direcciones de activacion asociadas al rechazo de peticiones; y (2) disinhibition, orientada a atenuar las capas de control conductual introducidas durante el alineamiento. La cuantizacion se ha realizado con el metodo imatrix i1 de mradermacher, que emplea una matriz de importancia para preservar las capas mas sensibles durante la cuantizacion. No se proporcionan datos sobre el dataset de calibracion del imatrix, el numero de tokens de entrenamiento del modelo base ni si hubo tecnicas de RLHF/DPO en el modelo original.

## Capacidades

- Generacion de texto conversacional en ingles (idioma declarado `en`).
- Razonamiento y respuesta a instrucciones en formato instruct (`-it`).
- Comportamiento "desinhibido" por diseno: el modelo base ha sido modificado para reducir las negativas a peticiones que el Gemma 4 original rechazaria.
- Capacidad multimodal segun la model card: "This is a vision model - mmproj files (if any) will be in the static repository". Los ficheros mmproj no estan incluidos en esta publicacion i1; deben obtenerse del repositorio estatico enlazado.
- Soporte de conversation multi-turno (etiqueta `conversational`).
- Compatibilidad con endpoints (etiqueta `endpoints_compatible`).
- No se documenta soporte explicito de tool calling, function calling, agentes o modo de razonamiento extendido en la informacion disponible.

## Casos de uso

- Investigacion de interpretabilidad mecanica: el modelo sirve como sujeto de estudio para medir el efecto de la abliteration y la disinhibition sobre las activaciones internas y sobre la tasa de rechazo, comparando contra el Gemma 4 instruct original con el mismo prompt.
- Evaluacion de alineamiento y red-teaming: permite ejecutar baterias de prompts adversarios en local para medir hasta que punto las capas de seguridad han sido eliminadas, util para disenar contramedidas o para auditar la robustez de las tecnicas de alineamiento.
- Experimentos de seguridad en entornos aislados: al ejecutarse con llama.cpp u Ollama en una maquina local, permite estudiar comportamientos no filtrados sin exponer APIs externas ni depender de politicas de proveedor.
- Generacion de codigo y texto en ingles en entornos de laboratorio: el modelo conserva las capacidades instruct de Gemma 4 E4B, por lo que puede usarse para tareas generativas generales cuando se necesita una variante sin filtros de contenido.
- Prototipado de pipelines conversacionales con cuantizacion ligera: las variantes Q4_K_M (~5,4 GB) caben en GPUs de consumo y permiten iterar rapidamente sobre prompts y formatos de chat.
- Analisis de sesgos y comportamiento bajo cuantizacion extrema: las variantes IQ1_S (~3,4 GB) e IQ2_* permiten estudiar como la cuantizacion agresiva degrada la coherencia y si la desinhibicion se mantiene o se amplifica con la perdida de precision.
- Evaluacion comparativa de tecnicas de cuantizacion: al ofrecer mas de 30 variantes GGUF del mismo modelo base, es util para medir el impacto de IQ vs Q_K en calidad, tamano y velocidad.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible. La model card no incluye tablas de MMLU, HumanEval, GSM8K ni metricas equivalentes para el modelo base ni para las variantes cuantizadas. Tampoco se proporcionan mediciones de perplejidad ni comparativas de calidad entre las distintas cuantizaciones i1.

## Requisitos de hardware

- VRAM estimada para inferencia (segun tamano de fichero GGUF y overhead tipico de llama.cpp):
  - i1-IQ1_S (~3,4 GB): ~4 GB de VRAM.
  - i1-IQ2_M (~3,9 GB): ~4,5 GB de VRAM.
  - i1-Q3_K_M (~4,9 GB): ~5,5 GB de VRAM.
  - i1-Q4_K_S / Q4_K_M (~5,3-5,4 GB): ~6 GB de VRAM.
  - i1-Q5_K_M (~6,3 GB, estimado por escalado): ~7 GB de VRAM.
  - i1-Q6_K (~7,5 GB, estimado por escalado): ~8,5 GB de VRAM.
- GPU recomendadas: RTX 3060 12 GB, RTX 4060 Ti 16 GB, RTX 4070, RTX 4080, RTX 4090 para las variantes Q4_K_M y superiores; A100 40/80 GB y H100 para lote alto o contexto largo.
- Cabe en GPU de consumo: si, en cualquier GPU con 6 GB o mas para Q4_K_M; en GPUs de 4 GB solo con IQ1_S/IQ2_*.
- Opciones de despliegue: llama.cpp, Ollama, LM Studio, text-generation-webui, y servidores compatibles con GGUF (llama-server). vLLM y TGI no soportan GGUF de forma nativa para este formato.
- Latencia y throughput estimados: no disponibles en la informacion proporcionada. Como referencia general no verificada, un modelo de ~7,5B en Q4_K_M suele alcanzar decenas de tokens por segundo en RTX 4090 y unos pocos tokens por segundo en CPU, pero estos valores no estan confirmados para este modelo concreto.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Licencia | Formato | Notas |
|---|---|---|---|---|---|
| gemma4-E4B-it-Abliterated-AND-Disinhibited-i1-GGUF (este) | 7.463.013.674 | no disponible | gemma | GGUF i1 | Variante desinhibida y abliterada de Gemma 4 E4B instruct |
| stevenh512/gemma4-E4B-it-Abliterated-AND-Disinhibited | no disponible | no disponible | gemma | transformers/safetensors | Modelo base sin cuantizar del que deriva esta publicacion |
| mradermacher/gemma4-E4B-it-Abliterated-AND-Disinhibited-GGUF | no disponible | no disponible | gemma | GGUF estatico | Cuantizaciones estaticas del mismo modelo base; incluye mmproj para vision |
| Gemma 4 E4B instruct original (Google) | no disponible en esta ficha | no disponible | gemma | safetensors/GGUF | Modelo de referencia con alineamiento intacto; no se dispone de datos comparativos en la informacion proporcionada |

No se dispone de datos de rendimiento comparativo entre estas variantes en la informacion proporcionada. La diferencia principal entre este modelo y el Gemma 4 E4B instruct original es la aplicacion de abliteration y disinhibition, que modifica el comportamiento de rechazo a costa de una posible perdida de utilidad en tareas que dependen de las capas de seguridad.

## Limitaciones y advertencias

- El modelo ha sido deliberadamente modificado para reducir sus mecanismos de rechazo y control conductual. No es adecuado para uso en produccion orientado a usuarios finales sin filtros adicionales.
- Riesgo elevado de generar contenido que el Gemma 4 original rechazaria, incluyendo potencialmente contenido danino, sesgado o inseguro. La responsabilidad de uso recae integramente en el operador.
- La licencia `gemma` impone restricciones de uso comercial y de redistribucion segun los terminos de Google para la familia Gemma. Es necesario revisar la licencia completa antes de cualquier uso comercial.
- Idioma declarado unicamente `en`; el rendimiento en castellano u otros idiomas no esta documentado y probablemente sea inferior al del Gemma 4 multilingue original.
- Las cuantizaciones de baja precision (IQ1_*, IQ2_*, Q2_K_*) degradan notablemente la coherencia y pueden amplificar comportamientos erraticos o alucinaciones. La propia model card etiqueta IQ1_S como "for the desperate" e IQ1_M como "mostly desperate".
- No se han publicado benchmarks que cuantifiquen la perdida de capacidad tras la abliteration y la disinhibition; no es posible estimar el impacto exacto en tareas de razonamiento, codigo o matematicas.
- Los ficheros mmproj para vision no estan incluidos en esta publicacion i1; deben descargarse del repositorio estatico enlazado en la model card.
- El repositorio tiene 111,0 GB, por lo que la descarga completa no es practica; conviene descargar solo la variante GGUF deseada.
- El modelo tiene 0 descargas y 0 likes en el momento de la consulta, lo que indica ausencia de validacion comunitaria.
- No se documenta el metodo exacto de abliteration ni de disinhibition, ni las metricas de exito de dichas intervenciones, lo que dificulta la reproducibilidad.
- La fecha de creacion (2026-12-22) y el nombre del autor sugieren un contexto de investigacion en seguridad; conviene verificar la procedencia y el contenido del modelo base antes de usarlo.

## Enlaces

- Repositorio Hugging Face: https://huggingface.co/EthicalSecurity-Agency-ceo/gemma4-E4B-it-Abliterated-AND-Disinhibited-i1-GGUF
- Modelo base: https://huggingface.co/stevenh512/gemma4-E4B-it-Abliterated-AND-Disinhibited
- Repositorio de cuantizaciones estaticas (incluye mmproj): https://huggingface.co/mradermacher/gemma4-E4B-it-Abliterated-AND-Disinhibited-GGUF
- Pagina de resumen de cuantizaciones de mradermacher: https://hf.tst.eu/model#gemma4-E4B-it-Abliterated-AND-Disinhibited-i1-GGUF
- Guia de uso de GGUF (referencia TheBloke): https://huggingface.co/TheBloke/KafkaLM-70B-German-V0.1-GGUF
