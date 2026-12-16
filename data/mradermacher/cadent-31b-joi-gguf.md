# mradermacher/Cadent-31B-Joi-GGUF

## Resumen

Cadent-31B-Joi-GGUF es la version cuantizada en formato GGUF del modelo Cadent-31B-Joi, desarrollado por forJoi y cuantizado por mradermacher. Se trata de un modelo de lenguaje de aproximadamente 30.700 millones de parametros orientado a conversacion, razonamiento y modo de pensamiento, con soporte principal para chino (zh). La arquitectura se etiqueta como gemma4, lo que sugiere una base derivada de la familia Gemma de Google.

El modelo resuelve tareas de generacion de texto, razonamiento multi-paso y conversacion en chino, e incluye etiquetas think para habilitar cadenas de razonamiento explicitas. Su relevancia practica radica en que la version GGUF permite ejecutar un modelo de ~31B parametros en hardware de consumo mediante cuantizacion (desde Q2_K de 12 GB hasta Q8_0 de 32,7 GB), algo inviable con los pesos completos en precision nativa. Ademas, se distribuye bajo licencia Apache 2.0, lo que facilita su uso comercial.

La ficha se centra en la version cuantizada de mradermacher; los datos de arquitectura, entrenamiento y benchmarks del modelo base no estan disponibles en la informacion proporcionada.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | gemma4 (transformer, segun etiqueta del autor) |
| Parametros totales | 30.697.345.596 (~30,7B) |
| Parametros activos | no disponible (no se indica que sea MoE) |
| Longitud de contexto | no disponible |
| Tipos de cuantizacion | Q2_K, Q3_K_S, Q3_K_M, Q3_K_L, IQ4_XS, Q4_K_S, Q4_K_M, Q5_K_S, Q5_K_M, Q6_K, Q8_0; mmproj en Q8_0 y f16 |
| Idiomas soportados | zh (chino) |
| Licencia | apache-2.0 |
| Formato de pesos | GGUF (cuantizado); modelo base en transformers |

## Arquitectura y entrenamiento

La model card del cuantizador indica que el modelo se etiqueta como `gemma4`, lo que apunta a una arquitectura transformer derivada de la familia Gemma. Los metadatos del Hub confirman 30.697.345.596 parametros totales. No se dispone de informacion sobre el numero de capas, dimensiones de atencion, mecanismos de atencion (lineal o completa), ni sobre si emplea mezcla de expertos; la ausencia de parametros activos en los metadatos sugiere que no es un modelo MoE, pero no puede confirmarse.

Tampoco hay datos publicados en la informacion disponible sobre el corpus de entrenamiento (numero de tokens, composicion del dataset), el proceso de alineacion (RLHF, DPO u otro) ni innovaciones tecnicas especificas como decodificacion especulativa. La model card del cuantizador solo documenta el proceso de cuantizacion estatica a GGUF y los ficheros resultantes.

## Capacidades

- Generacion de texto y conversacion multi-turno en chino.
- Razonamiento y modo de pensamiento: el modelo incluye etiquetas think para cadenas de razonamiento explicitas, segun las etiquetas del autor.
- Razonamiento multi-paso orientado a tareas de logica y resolucion de problemas.
- Capacidades multimodales: el repositorio incluye ficheros mmproj (Q8_0 y f16), lo que indica soporte de entrada multimodal (probablemente vision) en el modelo base, aunque no se detalla en la informacion disponible.
- Soporte de tool calling / function calling: no disponible en la informacion proporcionada.
- Soporte de agentes: no disponible en la informacion proporcionada.
- Capacidades multilingues: limitadas al chino segun el campo `language: zh`.

## Casos de uso

- Asistente conversacional en chino: el modelo puede gestionar dialogos multi-turno gracias a su orientacion conversacional y a las etiquetas think para razonamiento visible; adecuado para chatbots de atencion al cliente en mercados chinos.
- Razonamiento asistido con traza explicita: al exponer cadenas de pensamiento mediante etiquetas think, es util en escenarios donde se requiere auditar el razonamiento (tutoria, analisis de problemas, soporte tecnico).
- Despliegue en hardware de consumo: las cuantizaciones Q4_K_S (17,9 GB) y Q4_K_M (18,8 GB) permiten ejecutar el modelo en GPUs de 24 GB como la RTX 4090, habilitando prototipado local sin infraestructura de datacenter.
- Procesamiento de documentos con entrada multimodal: los ficheros mmproj permiten alimentar imagenes junto con texto en pipelines de extraccion de informacion, siempre que el modelo base confirme vision.
- Generacion de contenido en chino: redaccion de textos, resumenes y respuestas en un unico idioma con calidad controlada mediante cuantizacion Q6_K o Q8_0 para maxima fidelidad.
- Investigacion sobre cuantizacion: el repositorio ofrece 11 niveles de cuantizacion mas mmproj, lo que lo convierte en un banco de pruebas para estudiar el impacto de la cuantizacion en calidad (perplejidad) y velocidad en modelos de ~31B.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible.

## Requisitos de hardware

- VRAM estimada para inferencia (segun tamano del fichero GGUF):
  - Q2_K: ~12,0 GB
  - Q3_K_S / Q3_K_M / Q3_K_L: ~13,9 / 15,4 / 16,7 GB
  - IQ4_XS: ~17,0 GB
  - Q4_K_S / Q4_K_M: ~17,9 / 18,8 GB (recomendados por el autor: rapidos)
  - Q5_K_S / Q5_K_M: ~21,4 / 21,9 GB
  - Q6_K: ~25,3 GB
  - Q8_0: ~32,7 GB
  - mmproj adicional: 0,9 GB (Q8_0) o 1,3 GB (f16)
- GPU recomendadas: A100 40/80 GB, H100 para Q8_0 y cargas concurrentes; RTX 4090 (24 GB) para Q4_K_M y Q5_K_M; RTX 3090 (24 GB) equivalente.
- Cabe en GPU de consumo: si, en RTX 4090/3090 con cuantizaciones hasta Q5_K_M; en GPUs de 16 GB solo con Q3_K o Q2_K, con perdida de calidad.
- Opciones de despliegue: llama.cpp, Ollama, LM Studio, y servidores compatibles con GGUF; el modelo base (no cuantizado) usa transformers.
- Latencia y throughput estimados: no disponible.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Idiomas | Licencia | Formato | Notas |
|---|---|---|---|---|---|---|
| Cadent-31B-Joi-GGUF | ~30,7B | no disponible | zh | apache-2.0 | GGUF | Cuantizacion de forJoi/Cadent-31B-Joi; etiqueta gemma4 |
| forJoi/Cadent-31B-Joi (base) | ~30,7B | no disponible | zh | apache-2.0 | transformers | Modelo original sin cuantizar |
| Gemma 2 27B (referencia de familia) | ~27B | no disponible en esta ficha | multilingue | Gemma license | safetensors/GGUF | Familia citada por la etiqueta gemma4; datos no verificados aqui |

No se dispone de datos suficientes en la informacion proporcionada para una comparativa cuantitativa con alternativas de la misma categoria; los modelos comparables se indican solo como referencia estructural y sus cifras no deben tomarse como verificadas en esta ficha.

## Limitaciones y advertencias

- Idioma: el modelo esta orientado exclusivamente al chino (`language: zh`); su rendimiento en castellano u otros idiomas no esta garantizado.
- Riesgo de alucinacion: no hay evaluaciones publicadas en la informacion disponible; en modelos de razonamiento con etiquetas think el riesgo de trazas plausibles pero incorrectas es relevante en produccion.
- Sesgos conocidos: no disponible; no se documentan sesgos en la model card.
- Cuantizacion: las cuantizaciones Q2_K y Q3_K introducen perdida de calidad apreciable; el autor recomienda Q4_K_S/Q4_K_M como equilibrio y Q8_0 para maxima calidad.
- Licencia: Apache 2.0 permite uso comercial, pero conviene verificar la licencia del modelo base forJoi/Cadent-31B-Joi y de la familia gemma4 subyacente, ya que pueden aplicar terminos adicionales.
- Contexto: la longitud de contexto no esta documentada en la informacion disponible, lo que impide planificar cargas de contexto largo sin verificacion previa.
- Multimodalidad: la presencia de mmproj sugiere soporte multimodal, pero no se detalla el tipo de entrada ni su calidad; debe validarse antes de usarlo en produccion.
- Fecha de creacion del repositorio (2026-12-10) y ausencia de likes: el modelo es reciente y con poca validacion comunitaria; se recomienda evaluacion propia antes de adoptarlo.

## Enlaces

- Repositorio GGUF: https://huggingface.co/mradermacher/Cadent-31B-Joi-GGUF
- Modelo base: https://huggingface.co/forJoi/Cadent-31B-Joi
- Cuantizaciones ponderadas/imatrix: https://huggingface.co/mradermacher/Cadent-31B-Joi-i1-GGUF
- Pagina de descarga del cuantizador: https://hf.tst.eu/model#Cadent-31B-Joi-GGUF
- Guia de uso de GGUF (TheBloke): https://huggingface.co/TheBloke/KafkaLM-70B-German-V0.1-GGUF
- Grafica de perplejidad por tipo de cuantizacion: https://www.nethype.de/huggingface_embed/quantpplgraph.png
- Notas de Artefact2 sobre cuantizacion: https://gist.github.com/Artefact2/b5f810600771265fc1e39442288e8ec9
- Solicitudes de cuantizacion: https://huggingface.co/mradermacher/model_requests
