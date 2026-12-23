# mradermacher/Amuse-Glummer-30B-v1-heretic-GGUF

## Resumen

Amuse-Glummer-30B-v1-heretic-GGUF es la version cuantizada en formato GGUF del modelo coder3101/Amuse-Glummer-30B-v1-heretic, una variante "abliterated" o "decensored" de un modelo base de aproximadamente 27.850 millones de parametros. El trabajo de cuantizacion lo realiza mradermacher, un conocido generador de cuantizaciones GGUF para la comunidad de inferencia local. El modelo esta etiquetado como conversacional, en ingles, y compatible con endpoints de transformers.

La relevancia de esta ficha radica en que permite ejecutar un modelo de ~28B parametros en hardware de consumo mediante cuantizaciones que van desde Q2_K (10,8 GB) hasta Q8_0 (29,7 GB), incluyendo suplementos multimodales mmproj. El modelo pertenece a la familia de modelos "heretic" que han sido modificados para eliminar mecanismos de rechazo (abliteracion), lo que lo hace adecuado para escenarios donde se requiere una generacion sin filtros de seguridad, aunque con las advertencias eticas y legales correspondientes.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | no disponible (transformer inferido por el formato GGUF y la libreria transformers) |
| Parametros totales | 27.854.794.240 (~27,85B) |
| Parametros activos | no disponible (no se indica que sea MoE) |
| Longitud de contexto | no disponible |
| Tipos de cuantizacion | Q2_K, Q3_K_S, Q3_K_M, Q3_K_L, Q4_K_S, Q4_K_M, Q5_K_S, Q5_K_M, Q6_K, Q8_0, mmproj-Q8_0, mmproj-f16 |
| Idiomas soportados | en (ingles) |
| Licencia | no disponible |
| Formato de pesos | GGUF |

## Arquitectura y entrenamiento

No se dispone de informacion detallada sobre la arquitectura interna del modelo en la informacion proporcionada. Los metadatos indican que el modelo base es coder3101/Amuse-Glummer-30B-v1-heretic, lo que sugiere un transformer de aproximadamente 28B parametros. La etiqueta "heretic" y "abliterated" indica que el modelo ha sido modificado mediante tecnicas de abliteracion para eliminar los mecanismos de rechazo del modelo original, un proceso que tipicamente implica la identificacion y supresion de direcciones de activacion asociadas con el comportamiento de rechazo.

No se proporcionan datos sobre el numero de tokens de entrenamiento, la composicion del dataset, ni si se aplicaron tecnicas de RLHF, DPO u otras. Tampoco se documentan innovaciones tecnicas especificas como decodificacion especulativa o atencion lineal. La unica informacion tecnica adicional es que el proceso de cuantizacion se realizo con quantize_version 2 y output_tensor_quantised 1, con convert_type hf, lo que indica una conversion desde pesos Hugging Face a GGUF.

## Capacidades

- Generacion de texto conversacional en ingles, segun la etiqueta "conversational".
- Capacidades multimodales: la presencia de archivos mmproj (Q8_0 y f16) indica soporte para entrada de imagenes o vision, aunque no se detalla el alcance.
- Generacion sin filtros de seguridad (abliterated/decensored), lo que permite respuestas sin rechazo en temas sensibles.
- No se documenta soporte explicito de tool calling, function calling, agentes o razonamiento multi-paso.
- No se documenta modo de razonamiento (thinking mode) ni capacidades de audio.
- Capacidades multilingues limitadas al ingles segun los metadatos.

## Casos de uso

- Investigacion sobre alineacion y seguridad: el modelo permite estudiar el comportamiento de modelos abliterated frente a sus versiones originales, comparando tasas de rechazo y calidad de respuesta en dominios sensibles.
- Generacion creativa sin restricciones: escritura de ficcion, guiones o contenido narrativo donde se requiere explorar temas adultos o controvertidos sin filtros de seguridad.
- Inferencia local en hardware de consumo: gracias a las cuantizaciones Q4_K_M (17,0 GB) y Q4_K_S (16,2 GB), el modelo puede ejecutarse en GPUs de consumo con 24 GB de VRAM como la RTX 4090, o incluso en configuraciones con menos VRAM usando Q3_K_M (13,8 GB) o Q2_K (10,8 GB).
- Analisis multimodal de imagenes: los archivos mmproj permiten procesar imagenes junto con texto, util para tareas de descripcion de imagenes o analisis visual en entornos locales.
- Desarrollo de chatbots especializados: al ser un modelo conversacional de ~28B, puede integrarse en aplicaciones de chat donde se requiera un modelo local sin dependencia de APIs externas.
- Evaluacion de cuantizaciones: el repositorio ofrece un rango completo de cuantizaciones (desde Q2_K hasta Q8_0) que permite a investigadores comparar el impacto de la cuantizacion en la calidad de generacion, util para estudios de eficiencia de inferencia.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible.

## Requisitos de hardware

- VRAM estimada para inferencia segun cuantizacion:
  - Q2_K: ~10,8 GB (mas overhead de contexto y KV cache)
  - Q3_K_S: ~12,6 GB
  - Q3_K_M: ~13,8 GB
  - Q3_K_L: ~14,8 GB
  - Q4_K_S: ~16,2 GB
  - Q4_K_M: ~17,0 GB
  - Q5_K_S: ~19,4 GB
  - Q5_K_M: ~19,9 GB
  - Q6_K: ~23,0 GB
  - Q8_0: ~29,7 GB
  - mmproj-Q8_0: ~2,2 GB adicionales para multimodal
  - mmproj-f16: ~3,9 GB adicionales para multimodal
- GPU recomendadas: para Q8_0 se requiere una GPU con al menos 32 GB de VRAM (A100 40GB, H100, RTX A6000). Para Q4_K_M, una RTX 4090 (24 GB) es suficiente. Para Q2_K o Q3_K, GPUs de 12-16 GB como la RTX 4070 Ti o RTX 4080 pueden funcionar.
- Cabe en GPU de consumo: si, en GPUs con 16 GB o mas para cuantizaciones Q3/Q4. Con 12 GB, solo las cuantizaciones mas bajas (Q2_K, Q3_K_S) con contexto reducido.
- Opciones de despliegue: llama.cpp, Ollama, y cualquier runtime compatible con GGUF (llama-cpp-python, text-generation-webui, koboldcpp). No se indica compatibilidad con vLLM o TGI.
- Latencia y throughput estimados: no disponible.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Licencia | Formato | Notas |
|---|---|---|---|---|---|
| Amuse-Glummer-30B-v1-heretic-GGUF | ~27,85B | no disponible | no disponible | GGUF | Abliterated, multimodal (mmproj) |
| coder3101/Amuse-Glummer-30B-v1-heretic | ~27,85B | no disponible | no disponible | safetensors (inferido) | Modelo base sin cuantizar |
| Otros modelos abliterated de ~30B | no disponible | no disponible | no disponible | GGUF | no disponible |

No se dispone de informacion sobre modelos comparables especificos en la informacion proporcionada. La comparativa mas directa es con el modelo base sin cuantizar (coder3101/Amuse-Glummer-30B-v1-heretic), del cual esta version GGUF es una cuantizacion.

## Limitaciones y advertencias

- El modelo ha sido abliterated/decensored, lo que elimina los mecanismos de rechazo. Esto implica que puede generar contenido inapropiado, ofensivo o peligroso sin filtros, lo que supone un riesgo significativo para uso en produccion sin capas de moderacion adicionales.
- La licencia no esta disponible, lo que impide determinar si el uso comercial esta permitido. Es imprescindible verificar la licencia del modelo base antes de cualquier despliegue comercial.
- El modelo solo soporta ingles segun los metadatos, por lo que no es adecuado para aplicaciones multilingues.
- No se dispone de informacion sobre la longitud de contexto, lo que limita la planificacion de aplicaciones que requieran ventanas largas.
- Riesgo de alucinacion: no se han publicado benchmarks que permitan evaluar la fiabilidad del modelo; al ser una variante abliterated, la calidad puede degradarse respecto al modelo original.
- La cuantizacion introduce perdida de calidad, especialmente en las versiones Q2_K y Q3_K. Para produccion se recomienda Q4_K_M o superior.
- El modelo tiene 0 descargas y 0 likes en el momento de la consulta, lo que indica que no ha sido validado por la comunidad.
- No se documenta soporte de tool calling ni agentes, lo que limita su uso en pipelines automatizados complejos.

## Enlaces

- Hugging Face (modelo cuantizado): https://huggingface.co/mradermacher/Amuse-Glummer-30B-v1-heretic-GGUF
- Modelo base: https://huggingface.co/coder3101/Amuse-Glummer-30B-v1-heretic
- Pagina de resumen de cuantizaciones: https://hf.tst.eu/model#Amuse-Glummer-30B-v1-heretic-GGUF
- Guia de uso de GGUF (TheBloke): https://huggingface.co/TheBloke/KafkaLM-70B-German-V0.1-GGUF
- Grafica de comparacion de cuantizaciones: https://www.nethype.de/huggingface_embed/quantpplgraph.png
- Notas sobre cuantizacion (Artefact2): https://gist.github.com/Artefact2/b5f810600771265fc1e39442288e8ec9
- FAQ y solicitudes de modelos: https://huggingface.co/mradermacher/model_requests
- nethype GmbH: https://www.nethype.de/
