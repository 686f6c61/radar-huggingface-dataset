# mradermacher/Inkling-2-Mini-crosscurrent-GGUF

## Resumen

Inkling-2-Mini-crosscurrent es un modelo de lenguaje de aproximadamente 26.070 millones de parametros, publicado por el usuario Lambent en Hugging Face bajo licencia Apache 2.0. La ficha que nos ocupa es la cuantizacion GGUF realizada por mradermacher, un conocido generador de cuantizaciones estaticas para llama.cpp, que facilita el despliegue del modelo en hardware de consumo. El modelo base esta etiquetado como conversacional y multimodal (incluye ficheros mmproj para vision), y esta orientado a un publico adulto segun la etiqueta "not-for-all-audiences" de la model card.

La relevancia de esta publicacion radica en que pone a disposicion un modelo de ~26B en una amplia gama de cuantizaciones (desde Q2_K de 11 GB hasta Q8_0 de 27,9 GB), lo que permite ejecutarlo desde GPUs de consumo de 12-16 GB hasta estaciones de trabajo con 24-48 GB de VRAM. El repositorio tiene 190,5 GB en total por incluir todos los formatos, y acumula 1.363 descargas desde su publicacion en diciembre de 2026.

No se dispone de informacion detallada sobre la arquitectura interna, el proceso de entrenamiento ni los datos de evaluacion del modelo base en la informacion proporcionada; la ficha se limita a los datos verificables de la cuantizacion y del repositorio.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer (deducido del uso de transformers y GGUF); detalles internos no disponibles |
| Parametros totales | 26.070.385.152 (~26,07 B) |
| Parametros activos | no disponible (no se indica que sea MoE) |
| Longitud de contexto | no disponible |
| Tipos de cuantizacion | Q2_K, Q3_K_S, Q3_K_M, Q3_K_L, IQ4_XS, Q4_K_S, Q4_K_M, Q5_K_S, Q5_K_M, Q6_K, Q8_0; mmproj en Q8_0 y f16 |
| Idiomas soportados | en (ingles) segun la model card |
| Licencia | Apache 2.0 |
| Formato de pesos | GGUF (cuantizaciones estaticas); el modelo base en safetensors |
| Tamano del repo | 190,5 GB |
| Modelo base | Lambent/Inkling-2-Mini-crosscurrent |
| Cuantizador | mradermacher |
| Fecha de publicacion | 2026-12-08 |

## Arquitectura y entrenamiento

No se dispone de informacion sobre la arquitectura interna del modelo base en la informacion proporcionada. Por el nombre y el uso de la libreria transformers, se trata de un transformer decoder-only, pero no se confirma si emplea atencion lineal, mezcla de expertos u otras innovaciones. El hecho de que existan ficheros mmproj (multi-modal supplement) en la cuantizacion indica que el modelo base incorpora capacidades multimodales, presumiblemente vision, aunque no se detalla el codificador visual ni el esquema de fusion.

Tampoco hay datos sobre el numero de tokens de entrenamiento, la composicion del dataset, ni si se aplicaron tecnicas de alineacion como RLHF o DPO. La model card del cuantizador no incluye esta informacion, y solo remite al repositorio del modelo base (Lambent/Inkling-2-Mini-crosscurrent) para mas detalles. Las cuantizaciones son estaticas (quantize_version 2, output_tensor_quantised 1) y se generaron con el pipeline habitual de mradermacher; existe ademas una version con cuantizaciones ponderadas/imatrix en el repositorio Inkling-2-Mini-crosscurrent-i1-GGUF.

## Capacidades

- Generacion de texto conversacional en ingles, segun la etiqueta "conversational" y el idioma declarado.
- Capacidades multimodales: la presencia de ficheros mmproj Q8_0 y f16 indica soporte de entrada de imagenes (vision), aunque no se detalla la tarea concreta.
- Compatible con endpoints (tag "endpoints_compatible"), lo que sugiere integracion con infraestructuras de inferencia tipo Hugging Face Endpoints o APIs compatibles con OpenAI.
- Soporte de tool calling / function calling: no disponible en la informacion.
- Soporte de agentes y razonamiento multi-paso: no disponible en la informacion.
- Capacidades multilingues: limitadas al ingles segun la model card.
- Modo thinking o etiquetas think: no disponible en la informacion.

## Casos de uso

- Asistente conversacional en ingles para atencion al cliente: el modelo puede gestionar dialogos multi-turno; su tamano de ~26B permite desplegarlo en una unica GPU de 24 GB con cuantizacion Q4_K_M (17,6 GB), ofreciendo un equilibrio entre calidad y coste.
- Procesamiento de documentos con imagenes: gracias a los ficheros mmproj, se puede usar para tareas de descripcion de imagenes o extraccion de informacion de capturas y formularios, integrado en pipelines de llama.cpp con soporte multimodal.
- Generacion de contenido creativo y narrativo en ingles: el modelo esta etiquetado como conversacional y "not-for-all-audiences", por lo que puede emplearse en entornos controlados para escritura asistida de ficcion adulta, con las salvaguardas adecuadas.
- Prototipado rapido en local: las cuantizaciones Q2_K (11 GB) y Q3_K_S (12,7 GB) permiten ejecutar el modelo en GPUs de consumo de 12 GB, util para pruebas de concepto y desarrollo sin infraestructura cloud.
- Despliegue en servidores con llama.cpp o vLLM: la disponibilidad de GGUF y la compatibilidad con endpoints facilitan su integracion en servicios de inferencia autoalojados con requisitos de privacidad.
- Investigacion sobre cuantizacion: el repositorio ofrece 11 variantes de cuantizacion estatica mas una version imatrix, lo que permite estudiar el impacto de la cuantizacion en la calidad para un modelo de ~26B, comparando Q2_K frente a Q8_0.
- Evaluacion de modelos multimodales en ingles: util para investigadores que necesiten un modelo de ~26B con vision y licencia permisiva para experimentos academicos.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible.

## Requisitos de hardware

- VRAM estimada para inferencia (solo pesos, sin overhead de contexto):
  - Q2_K: ~11,0 GB
  - Q3_K_S: ~12,7 GB
  - Q3_K_M: ~13,8 GB
  - Q3_K_L: ~14,3 GB
  - IQ4_XS: ~14,9 GB
  - Q4_K_S: ~16,2 GB
  - Q4_K_M: ~17,6 GB
  - Q5_K_S: ~18,7 GB
  - Q5_K_M: ~20,0 GB
  - Q6_K: ~23,6 GB
  - Q8_0: ~27,9 GB
  - mmproj (vision): ~0,4 GB (Q8_0) o ~0,7 GB (f16)
- GPU recomendadas:
  - RTX 3060 12 GB / RTX 4070 12 GB: Q2_K o Q3_K_S, con contexto reducido.
  - RTX 4080 16 GB / RTX 4070 Ti Super 16 GB: Q4_K_S o IQ4_XS.
  - RTX 4090 24 GB: Q5_K_M o Q6_K con contexto moderado; Q8_0 requiere offload parcial.
  - A100 40 GB / H100 80 GB: Q8_0 completo con contexto largo y margen para KV cache.
- Cabe en GPU de consumo: si, desde 12 GB con cuantizaciones bajas; 16 GB es el punto dulce para Q4.
- Opciones de despliegue: llama.cpp (formato nativo GGUF), Ollama (importando el GGUF), LM Studio, text-generation-webui, y servidores compatibles con endpoints. Para vLLM o TGI seria preferible el modelo base en safetensors, no la cuantizacion GGUF.
- Latencia y throughput: no disponibles en la informacion proporcionada.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Licencia | Formato | Notas |
|---|---|---|---|---|---|
| Inkling-2-Mini-crosscurrent (esta ficha) | ~26,07 B | no disponible | Apache 2.0 | GGUF (11 cuants) + safetensors | Multimodal (mmproj), solo ingles |
| Mistral Small 24B (referencia) | ~24 B | 128k (segun version) | Apache 2.0 | safetensors, GGUF | Multilingue, sin vision en todas las versiones |
| Gemma 2 27B (referencia) | ~27 B | 8k | Gemma license | safetensors, GGUF | Multilingue, sin vision |
| Qwen2.5-VL 32B (referencia) | ~32 B | 128k | Apache 2.0 | safetensors, GGUF | Multimodal, multilingue |

Nota: los datos de los modelos de referencia son orientativos y no proceden de la informacion proporcionada; se incluyen solo como contexto de categoria. No se dispone de benchmarks comparativos del modelo Inkling-2-Mini-crosscurrent.

## Limitaciones y advertencias

- La model card incluye la etiqueta "not-for-all-audiences", lo que indica que el modelo puede generar contenido adulto o sensible; no es adecuado para aplicaciones dirigidas a menores sin filtros adicionales.
- Idioma limitado al ingles segun la model card; el rendimiento en castellano no esta garantizado ni documentado.
- Riesgo de alucinacion: no se han publicado evaluaciones de fidelidad ni de tasas de alucinacion; en un modelo de ~26B sin datos de alineacion conocidos, este riesgo debe asumirse y mitigarse con verificacion externa.
- Sesgos conocidos: no disponibles en la informacion; al no documentarse la composicion del dataset, no se pueden evaluar sesgos de genero, raza o ideologia.
- Licencia Apache 2.0: permite uso comercial y modificacion, pero el usuario debe cumplir las obligaciones de atribucion y no se ofrece garantia alguna por parte del autor.
- Las cuantizaciones de baja calidad (Q2_K, Q3_K_S) pueden degradar notablemente la coherencia y el razonamiento; para produccion se recomienda Q4_K_M o superior.
- El repositorio pesa 190,5 GB por incluir todas las variantes; la descarga selectiva de un solo fichero GGUF es imprescindible para un uso eficiente.
- No hay informacion sobre la longitud de contexto soportada, lo que impide planificar despliegues con ventanas largas sin pruebas previas.
- La fecha de publicacion (diciembre de 2026) y la escasa traccion (1 like, 1.363 descargas) sugieren que el modelo no ha sido ampliamente validado por la comunidad; conviene realizar evaluaciones propias antes de adoptarlo en produccion.

## Enlaces

- Repositorio de la cuantizacion: https://huggingface.co/mradermacher/Inkling-2-Mini-crosscurrent-GGUF
- Modelo base: https://huggingface.co/Lambent/Inkling-2-Mini-crosscurrent
- Cuantizaciones imatrix: https://huggingface.co/mradermacher/Inkling-2-Mini-crosscurrent-i1-GGUF
- Pagina de descargas del cuantizador: https://hf.tst.eu/model#Inkling-2-Mini-crosscurrent-GGUF
- Guia de uso de GGUF (TheBloke): https://huggingface.co/TheBloke/KafkaLM-70B-German-V0.1-GGUF
- Grafico de calidad de cuantizaciones (ikawrakow): https://www.nethype.de/huggingface_embed/quantpplgraph.png
- Notas de Artefact2 sobre cuantizacion: https://gist.github.com/Artefact2/b5f810600771265fc1e39442288e8ec9
- FAQ y solicitudes de cuantizacion: https://huggingface.co/mradermacher/model_requests
- nethype GmbH: https://www.nethype.de/
