# mradermacher/OmniDimen-e-GGUF

## Resumen

OmniDimen-e es un modelo de lenguaje de tipo transformer con aproximadamente 26.900 millones de parametros (26,9 B), publicado por el desarrollador OmniDimen bajo licencia MIT. Esta ficha documenta concretamente la version cuantizada en formato GGUF elaborada por mradermacher, que permite ejecutar el modelo en hardware de consumo mediante llama.cpp y herramientas compatibles. El modelo base esta etiquetado como conversacional y declara soporte para chino (zh) e ingles (en).

El repositorio incluye cuantizaciones estaticas desde Q2_K (11,2 GB) hasta Q8_0 (28,7 GB), ademas de un suplemento multimodal (mmproj) que sugiere capacidades de vision en el modelo original. La disponibilidad de un mmproj en formato GGUF indica que el modelo base integra un proyector para procesar imagenes junto con texto, aunque la model card no detalla la arquitectura interna ni los datos de entrenamiento.

La relevancia de esta ficha radica en que ofrece una via practica para desplegar un modelo de casi 27 B en entornos locales, con opciones de cuantizacion que van desde configuraciones muy agresivas (Q2_K) hasta alta fidelidad (Q8_0). La licencia MIT facilita el uso comercial sin restricciones adicionales, un factor diferencial frente a modelos con licencias mas restrictivas.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer (detalles no disponibles) |
| Parametros totales | 26.895.998.464 (~26,9 B) |
| Parametros activos | no disponible (no se indica que sea MoE) |
| Longitud de contexto | no disponible |
| Tipos de cuantizacion | Q2_K, Q3_K_S, Q3_K_M, Q3_K_L, IQ4_XS, Q4_K_S, Q4_K_M, Q5_K_S, Q5_K_M, Q6_K, Q8_0, mmproj-Q8_0, mmproj-f16 |
| Idiomas soportados | chino (zh), ingles (en) |
| Licencia | MIT |
| Formato de pesos | GGUF (repo cuantizado); safetensors en el modelo base |
| Tamano del repo | 189,4 GB |
| Libreria | transformers |
| Pipeline | no disponible |

## Arquitectura y entrenamiento

No se dispone de informacion detallada sobre la arquitectura interna del modelo base OmniDimen/OmniDimen-e. Por el numero de parametros (26,9 B) y la presencia de un archivo mmproj en la cuantizacion, se deduce que se trata de un transformer multimodal con un proyector de vision, pero la model card del repositorio GGUF no especifica el tipo de atencion, el numero de capas, las dimensiones ocultas ni si emplea tecnicas como attention lineal o mezcla de expertos.

Tampoco se documentan los datos de entrenamiento: no hay informacion sobre el numero de tokens procesados, la composicion del dataset, ni si se aplicaron tecnicas de RLHF, DPO u otras fases de alineacion. El autor de la cuantizacion (mradermacher) solo indica que se trata de cuantizaciones estaticas del modelo original, sin aportar detalles tecnicos adicionales sobre el entrenamiento. Cualquier afirmacion sobre innovaciones como decodificacion especulativa o modos de razonamiento extendido carece de respaldo en la informacion disponible.

## Capacidades

- Generacion de texto conversacional en chino e ingles, segun los idiomas declarados en la model card.
- Procesamiento multimodal: la presencia de archivos mmproj (Q8_0 y f16) indica soporte para entrada de imagenes junto con texto, aunque no se detalla el alcance ni la resolucion soportada.
- Capacidad de conversacion multi-turno, dado que el modelo esta etiquetado como "conversational" en Hugging Face.
- Soporte de tool calling / function calling: no disponible en la informacion proporcionada.
- Soporte de agentes y razonamiento multi-paso: no disponible en la informacion proporcionada.
- Modo de razonamiento extendido (etiquetas think): no disponible en la informacion proporcionada.
- Capacidades de codigo y matematicas: no documentadas en la informacion proporcionada.

## Casos de uso

- Asistente conversacional bilingue chino-ingles: el modelo puede gestionar dialogos multi-turno en ambos idiomas, adecuado para aplicaciones de atencion al cliente en mercados que requieran chino e ingles. La cuantizacion Q4_K_M (16,8 GB) ofrece un equilibrio razonable entre calidad y requisitos de memoria para despliegues en servidor.
- Procesamiento de documentos con imagenes: gracias al proyector multimodal (mmproj), el modelo puede recibir capturas, diagramas o documentos escaneados junto con instrucciones textuales, util para extraccion de informacion o descripcion de contenido visual en pipelines de digitalizacion.
- Despliegue local en estaciones de trabajo: con cuantizaciones Q4_K_S (15,7 GB) o IQ4_XS (15,5 GB), el modelo cabe en GPUs de consumo con 24 GB de VRAM (RTX 3090, RTX 4090) o en configuraciones con offloading parcial a CPU, permitiendo prototipado sin depender de la nube.
- Generacion de contenido editorial en chino e ingles: el modelo puede redactar borradores, resumir textos o reformular contenido en ambos idiomas, aprovechando la licencia MIT para uso comercial sin restricciones.
- Investigacion academica sobre cuantizacion: el repositorio ofrece 11 niveles de cuantizacion distintos, lo que permite estudiar el impacto de la compresion en la calidad de un modelo de 27 B, comparando desde Q2_K hasta Q8_0 con el mismo modelo base.
- Chatbot de soporte tecnico con contexto visual: combinando el modelo principal con el mmproj, se puede construir un asistente que interprete capturas de pantalla de errores o interfaces y responda con instrucciones en chino o ingles, integrado via llama.cpp en un servidor interno.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible.

## Requisitos de hardware

- VRAM estimada para inferencia segun cuantizacion:
  - Q2_K: ~11,2 GB (cabe en GPUs de 12 GB con margen ajustado).
  - Q3_K_S / Q3_K_M / Q3_K_L: 12,2-14,8 GB.
  - IQ4_XS / Q4_K_S / Q4_K_M: 15,5-16,8 GB.
  - Q5_K_S / Q5_K_M: 18,8-19,4 GB.
  - Q6_K: 22,2 GB.
  - Q8_0: 28,7 GB.
  - mmproj adicional: 0,7 GB (Q8_0) o 1,0 GB (f16).
- GPU recomendadas: para Q4_K_M o superiores, una RTX 4090 (24 GB) o RTX 3090 (24 GB) permite cargar el modelo completo en VRAM. Para Q8_0 se requiere una A100 40 GB, H100 o configuracion multi-GPU.
- Cabe en GPU de consumo: si, en RTX 3090/4090 con cuantizaciones hasta Q6_K; en GPUs de 12-16 GB solo con Q2_K o Q3_K.
- Opciones de despliegue: llama.cpp, Ollama, LM Studio y cualquier runtime compatible con GGUF. Para el modelo base en safetensors, transformers con aceleracion CUDA.
- Latencia y throughput estimados: no disponibles en la informacion proporcionada.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Licencia | Formato | Notas |
|---|---|---|---|---|---|
| OmniDimen-e (esta ficha) | ~26,9 B | no disponible | MIT | GGUF, safetensors | Multimodal (mmproj), zh/en |
| Alternativas de ~27 B | no disponible | no disponible | no disponible | no disponible | No se dispone de datos comparativos en la informacion proporcionada |

No se dispone de informacion sobre modelos comparables de la misma categoria en la documentacion proporcionada. La comparativa queda pendiente de datos adicionales sobre el modelo base y sus competidores directos.

## Limitaciones y advertencias

- La model card no documenta sesgos conocidos del modelo base; al entrenarse presumiblemente con datos web, es probable que herede sesgos presentes en chino e ingles, pero no hay confirmacion oficial.
- Riesgo de alucinacion: no cuantificado ni documentado por el autor. Como todo modelo generativo, puede producir afirmaciones incorrectas con apariencia de veracidad.
- Limitaciones de idioma: solo se declaran chino e ingles; el rendimiento en castellano u otros idiomas no esta garantizado y probablemente sea deficiente.
- Longitud de contexto desconocida: no se puede planificar su uso en tareas que requieran ventanas largas sin verificar experimentalmente el limite real.
- Las cuantizaciones agresivas (Q2_K, Q3_K_S) degradan la calidad de forma notable; el propio autor marca Q3_K_M como "lower quality" y recomienda Q4_K_S/Q4_K_M como opciones rapidas.
- Licencia MIT: permite uso comercial sin restricciones adicionales, pero el usuario debe verificar que el modelo base (OmniDimen/OmniDimen-e) mantiene la misma licencia, ya que la cuantizacion hereda los terminos del original.
- No hay informacion sobre el proceso de alineacion del modelo base, por lo que el comportamiento en produccion (toxicidad, rechazo de peticiones daninas) no esta garantizado.
- El repositorio tiene 0 likes y 2760 descargas, lo que sugiere una validacion comunitaria limitada; conviene realizar pruebas propias antes de desplegarlo en entornos criticos.

## Enlaces

- Repositorio GGUF: https://huggingface.co/mradermacher/OmniDimen-e-GGUF
- Modelo base: https://huggingface.co/OmniDimen/OmniDimen-e
- Cuantizaciones weighted/imatrix: https://huggingface.co/mradermacher/OmniDimen-e-i1-GGUF
- Pagina de descargas del autor: https://hf.tst.eu/model#OmniDimen-e-GGUF
- Solicitudes de cuantizacion: https://huggingface.co/mradermacher/model_requests
- Guia de uso de GGUF (TheBloke): https://huggingface.co/TheBloke/KafkaLM-70B-German-V0.1-GGUF
- Grafico comparativo de cuantizaciones (ikawrakow): https://www.nethype.de/huggingface_embed/quantpplgraph.png
- Notas sobre cuantizaciones (Artefact2): https://gist.github.com/Artefact2/b5f810600771265fc1e39442288e8ec9
