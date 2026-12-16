# mradermacher/OmniDimen-e-31B-GGUF

## Resumen

OmniDimen-e-31B-GGUF es la distribucion cuantizada en formato GGUF del modelo OmniDimen-e-beta, un modelo de lenguaje de 30.697.345.596 parametros (aproximadamente 30,7 mil millones) desarrollado por OmniDimen. Esta version ha sido generada por mradermacher, un conocido publicador de cuantizaciones GGUF para la comunidad, y esta disenada para facilitar la ejecucion del modelo en hardware de consumo mediante llama.cpp y herramientas compatibles.

El modelo es conversacional y multilingue (chino e ingles segun las etiquetas de la model card), con licencia MIT, lo que permite uso comercial sin restricciones significativas. La disponibilidad de cuantizaciones desde Q2_K (12,0 GB) hasta Q8_0 (32,7 GB) permite desplegar el modelo en un rango amplio de configuraciones de hardware, desde GPUs de consumo con 16 GB de VRAM hasta estaciones de trabajo con 48-80 GB.

La relevancia de esta ficha radica en que el modelo base OmniDimen-e-beta es relativamente reciente y la informacion publica disponible es escasa; esta cuantizacion de mradermacher es una de las pocas formas practicas de ejecutar el modelo en local. Ademas, la presencia de archivos mmproj (multi-modal supplement) sugiere capacidades de vision, aunque no se proporcionan detalles adicionales sobre la arquitectura multimodal.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer (no se especifica si es denso o MoE; no disponible) |
| Parametros totales | 30.697.345.596 (aproximadamente 30,7 B) |
| Parametros activos | no disponible |
| Longitud de contexto | no disponible |
| Tipos de cuantizacion | Q2_K, Q3_K_S, Q3_K_M, Q3_K_L, IQ4_XS, Q4_K_S, Q4_K_M, Q5_K_S, Q5_K_M, Q6_K, Q8_0, ademas de mmproj Q8_0 y f16 |
| Idiomas soportados | chino (zh) e ingles (en) |
| Licencia | MIT |
| Formato de pesos | GGUF (cuantizado); el modelo base esta en formato transformers/safetensors |

## Arquitectura y entrenamiento

No se dispone de informacion detallada sobre la arquitectura interna del modelo base OmniDimen-e-beta. Los metadatos indican que es un modelo de transformers con aproximadamente 30,7 mil millones de parametros y que la cuantizacion se ha realizado con la herramienta de mradermacher (quantize_version 2, output_tensor_quantised 1, convert_type hf). No se especifica si emplea atencion estandar, atencion lineal, arquitectura MoE o hibrida.

Tampoco se ha publicado informacion sobre el dataset de entrenamiento, el numero de tokens procesados, la composicion de los datos ni si se aplicaron tecnicas de alineacion como RLHF o DPO. La presencia de archivos mmproj (multi-modal supplement) en la cuantizacion sugiere que el modelo base incorpora un componente multimodal, probablemente un proyector de vision, pero no se detalla su naturaleza ni el modelo de vision asociado.

## Capacidades

- Generacion de texto conversacional en chino e ingles.
- Capacidades multimodales inferidas por la presencia de archivos mmproj (proyector multimodal), probablemente soporte de vision, aunque no se detalla en la model card.
- Compatibilidad con endpoints (etiqueta endpoints_compatible), lo que sugiere soporte para APIs de inferencia estandar.
- No se documenta explicitamente soporte de tool calling, function calling, agentes o razonamiento multi-paso.
- No se documenta modo de razonamiento (thinking mode), audio ni otras capacidades especiales.
- El modelo base esta en formato transformers, lo que indica compatibilidad con la libreria de Hugging Face.

## Casos de uso

- Asistente conversacional local en chino e ingles: el modelo puede desplegarse con llama.cpp u Ollama para mantener conversaciones multi-turno en entornos sin conexion o con requisitos de privacidad, usando cuantizaciones Q4_K_M (18,8 GB) en GPUs de consumo.
- Procesamiento de documentos con componente visual: los archivos mmproj permiten, en principio, alimentar imagenes junto con texto, lo que habilita casos como extraccion de informacion de capturas o documentos escaneados, siempre que se confirme la funcionalidad multimodal en el modelo base.
- Generacion de texto en produccion con licencia permisiva: la licencia MIT permite integrar el modelo en productos comerciales sin obligaciones de atribucion complejas, usando Q8_0 (32,7 GB) en servidores con GPU de 48 GB o superior.
- Investigacion en tecnicas de cuantizacion: la disponibilidad de un rango amplio de cuantizaciones (desde Q2_K hasta Q8_0) permite estudiar el impacto de la precision en la calidad de salida y en el rendimiento, comparando perplejidad y latencia entre variantes.
- Despliegue en entornos con VRAM limitada: la cuantizacion Q2_K (12,0 GB) permite ejecutar el modelo en GPUs de 16 GB, aunque con perdida de calidad; es util para prototipado rapido o entornos de desarrollo.
- Evaluacion comparativa de modelos de ~30B: al ser un modelo de 30,7B con licencia MIT, puede servir como referencia en benchmarks internos frente a otros modelos de tamano similar, aunque no hay datos publicos de rendimiento para comparar directamente.
- Integracion en pipelines de inferencia via API compatible con OpenAI: la etiqueta endpoints_compatible sugiere que puede servirse con herramientas como vLLM o llama.cpp server y consumirse desde clientes que esperan la API de OpenAI.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible.

## Requisitos de hardware

- VRAM estimada para inferencia (segun cuantizacion, sin contar overhead de contexto ni KV cache):
  - Q2_K: 12,0 GB.
  - Q3_K_S: 13,9 GB; Q3_K_M: 15,4 GB; Q3_K_L: 16,7 GB.
  - IQ4_XS: 17,0 GB; Q4_K_S: 17,9 GB; Q4_K_M: 18,8 GB.
  - Q5_K_S: 21,4 GB; Q5_K_M: 21,9 GB.
  - Q6_K: 25,3 GB.
  - Q8_0: 32,7 GB.
  - Componentes multimodales: mmproj-Q8_0 (0,9 GB) y mmproj-f16 (1,3 GB).
- GPUs recomendadas: para Q4_K_M (18,8 GB) se necesita al menos 24 GB de VRAM (RTX 3090, RTX 4090, A5000). Para Q8_0 (32,7 GB) se recomienda A100 40GB, A6000 48GB o H100. Para Q2_K (12,0 GB) puede caber en GPUs de 16 GB como RTX 4060 Ti 16GB o RTX 4080.
- Cabe en GPU de consumo: si, en configuraciones de 16 GB o 24 GB con cuantizaciones bajas o medias (Q2_K a Q4_K_M). En GPUs de 12 GB no cabe sin offloading a CPU.
- Opciones de despliegue: llama.cpp, Ollama, LM Studio, y servidores compatibles con GGUF. Para el modelo base en transformers, vLLM o TGI.
- Latencia y throughput estimados: no disponible (no se publican datos de rendimiento).

## Comparativa con modelos similares

No se dispone de datos de benchmarks ni de especificaciones detalladas (contexto, arquitectura) del modelo base, por lo que no es posible realizar una comparativa rigurosa con alternativas de la misma categoria. Como referencia general, modelos de ~30B con licencia permisiva incluyen variantes de la familia Qwen 2.5 (32B, licencia Apache 2.0) o Gemma 2 (27B, licencia Gemma), pero no se dispone de datos de rendimiento de OmniDimen-e-31B para comparar.

| Modelo | Parametros | Contexto | Licencia | Disponibilidad |
|---|---|---|---|---|
| OmniDimen-e-31B | 30,7 B | no disponible | MIT | GGUF (mradermacher) y transformers (base) |
| Qwen 2.5 32B | 32 B | 128K (segun documentacion publica) | Apache 2.0 | GGUF, transformers, etc. |
| Gemma 2 27B | 27 B | 8K (segun documentacion publica) | Gemma | GGUF, transformers, etc. |

## Limitaciones y advertencias

- La informacion publica sobre el modelo base OmniDimen-e-beta es muy escasa: no se documentan arquitectura, contexto, datos de entrenamiento ni benchmarks, lo que dificulta evaluar su calidad antes de desplegarlo.
- Riesgo de alucinacion: no se han publicado evaluaciones de fidelidad ni de tasas de alucinacion; como cualquier modelo de lenguaje, puede generar contenido incorrecto.
- Idiomas: solo se declaran chino e ingles; el rendimiento en castellano u otros idiomas no esta garantizado y probablemente sea inferior.
- Capacidades multimodales: la presencia de mmproj sugiere vision, pero no se documenta que tipo de imagenes soporta ni su calidad; conviene verificar antes de usarlo en produccion.
- Licencia MIT: permisiva para uso comercial, pero el modelo base podria tener condiciones adicionales no reflejadas en la cuantizacion; se recomienda revisar la model card del modelo base.
- Cuantizaciones bajas (Q2_K, Q3_K_S) pueden degradar significativamente la calidad; mradermacher recomienda Q4_K_S o Q4_K_M como equilibrio rapido/calidad.
- El repositorio ocupa 213,9 GB en total, lo que requiere espacio en disco considerable si se descargan todas las variantes.
- No se documenta soporte de tool calling ni de agentes; no asumir estas capacidades sin validacion previa.

## Enlaces

- Repositorio GGUF: https://huggingface.co/mradermacher/OmniDimen-e-31B-GGUF
- Modelo base: https://huggingface.co/OmniDimen/OmniDimen-e-beta
- Cuantizaciones con imatrix (weighted): https://huggingface.co/mradermacher/OmniDimen-e-31B-i1-GGUF
- Pagina de overview del modelo: https://hf.tst.eu/model#OmniDimen-e-31B-GGUF
- Guia de uso de GGUF (TheBloke): https://huggingface.co/TheBloke/KafkaLM-70B-German-V0.1-GGUF
- Grafica de comparacion de cuantizaciones (ikawrakow): https://www.nethype.de/huggingface_embed/quantpplgraph.png
- Notas sobre cuantizaciones (Artefact2): https://gist.github.com/Artefact2/b5f810600771265fc1e39442288e8ec9
- FAQ y solicitudes de modelos de mradermacher: https://huggingface.co/mradermacher/model_requests
