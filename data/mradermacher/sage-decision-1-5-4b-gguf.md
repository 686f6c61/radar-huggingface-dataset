# mradermacher/Sage-Decision-1.5-4B-GGUF

## Resumen

Sage-Decision-1.5-4B-GGUF es la version cuantizada en formato GGUF del modelo Sage-Decision-1.5-4B, desarrollado por InternLM y convertido a GGUF por mradermacher. Se trata de un modelo de 4.205.751.296 parametros (aproximadamente 4,2 mil millones) orientado a la toma de decisiones, la prediccion estructurada y tareas multimodales, segun las etiquetas declaradas por el autor de la model card. La licencia es Apache 2.0, lo que permite uso comercial sin restricciones significativas.

La relevancia de esta publicacion radica en que ofrece el modelo base en multiples niveles de cuantizacion GGUF (desde Q2_K de 2,1 GB hasta f16 de 8,5 GB), lo que facilita su despliegue en hardware de consumo mediante llama.cpp, Ollama u otros runtimes compatibles con GGUF. Ademas, incluye ficheros mmproj (Q8_0 y f16) que actuan como suplemento multimodal, lo que indica soporte de entrada de imagenes junto con texto.

No obstante, la informacion disponible es limitada: la model card no detalla la arquitectura interna, la longitud de contexto, los datos de entrenamiento ni resultados de benchmarks. El repositorio ocupa 40,3 GB en total debido a la acumulacion de todas las variantes de cuantizacion.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | No disponible (modelo base de tipo transformer, segun la libreria transformers; no se detalla en la model card) |
| Parametros totales | 4.205.751.296 (aproximadamente 4,2 B) |
| Parametros activos | No disponible (no se indica que sea MoE) |
| Longitud de contexto | No disponible |
| Tipos de cuantizacion | Q2_K, Q3_K_S, Q3_K_M, Q3_K_L, Q4_K_S, IQ4_XS, Q4_K_M, Q5_K_S, Q5_K_M, Q6_K, Q8_0, f16; ademas mmproj-Q8_0 y mmproj-f16 para el componente multimodal |
| Idiomas soportados | Ingles (segun la model card: `language: en`) |
| Licencia | Apache 2.0 |
| Formato de pesos | GGUF (safetensors en el modelo base original) |

## Arquitectura y entrenamiento

La model card no proporciona informacion sobre la arquitectura interna del modelo base (tipo de atencion, numero de capas, dimensiones ocultas, uso de MoE o mecanismos alternativos). Tampoco se documentan el numero de tokens de entrenamiento, la composicion del dataset ni si se aplicaron tecnicas de RLHF, DPO u otras fases de alineacion. Las etiquetas del Hub indican que el modelo esta orientado a "decision-making", "multimodal" y "structured-prediction", lo que sugiere un entrenamiento especifico para tareas de decision y salidas estructuradas, pero no se aportan detalles tecnicos al respecto.

El proceso de cuantizacion realizado por mradermacher es estatico (version 2, con `output_tensor_quantised: 1` y `convert_type: hf`), es decir, las cuantizaciones se generaron sin calibracion con imatrix ponderada, segun indica el propio autor. La presencia de ficheros mmproj confirma que el modelo base incorpora un codificador multimodal (probablemente de vision) que se distribuye por separado en formato GGUF para su uso con llama.cpp.

## Capacidades

- Generacion de texto en ingles, con enfasis en tareas de toma de decisiones y prediccion estructurada.
- Capacidad multimodal: la presencia de ficheros mmproj indica soporte de entrada de imagenes junto con texto.
- Prediccion estructurada: la etiqueta "structured-prediction" sugiere capacidad para generar salidas en formatos estructurados (JSON, esquemas, etc.), aunque no se detalla el mecanismo.
- Conversacion multi-turno: el tag "conversational" indica que el modelo esta preparado para dialogos.
- Compatibilidad con endpoints: el tag "endpoints_compatible" indica que puede servirse mediante infraestructura compatible con la API de Hugging Face.
- No se documenta soporte explicito de tool calling, function calling, agentes, modo de razonamiento extendido ni capacidades de audio.

## Casos de uso

- Sistemas de soporte a la decision: el modelo puede emplearse para clasificar opciones, priorizar alternativas o generar recomendaciones estructuradas en flujos de negocio, aprovechando su orientacion declarada a "decision-making".
- Extraccion de informacion estructurada: a partir de texto o imagenes, el modelo puede generar salidas en formatos estructurados (JSON, tablas) para alimentar pipelines de datos, gracias a su etiqueta de "structured-prediction".
- Procesamiento de documentos con imagenes: la variante multimodal con mmproj permite extraer informacion de capturas, formularios o documentos escaneados en un flujo local con llama.cpp.
- Asistentes conversacionales ligeros: con cuantizaciones Q4_K_M de 2,8 GB, el modelo puede ejecutarse en portatiles con GPU de consumo para dialogos multi-turno en ingles.
- Clasificacion y enrutamiento en pipelines: el modelo puede actuar como clasificador de intenciones o enrutador de peticiones en arquitecturas de microservicios, dado su tamano reducido y su despliegue sencillo via GGUF.
- Prototipado rapido en entornos sin GPU dedicada: las cuantizaciones Q2_K (2,1 GB) y Q3_K_S (2,2 GB) permiten ejecutar el modelo en CPU con llama.cpp para pruebas de concepto y evaluacion inicial.
- Analisis de imagenes en local: el componente mmproj-Q8_0 (0,5 GB) permite incorporar entrada visual en aplicaciones de escritorio o edge sin depender de servicios en la nube.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible.

## Requisitos de hardware

- VRAM estimada para inferencia segun cuantizacion:
  - Q2_K (2,1 GB): aproximadamente 2,5-3 GB de VRAM o RAM.
  - Q3_K_S (2,2 GB) y Q3_K_M (2,4 GB): aproximadamente 3 GB.
  - Q4_K_S (2,7 GB) y Q4_K_M (2,8 GB): aproximadamente 3,5-4 GB.
  - Q5_K_S (3,1 GB) y Q5_K_M (3,2 GB): aproximadamente 4-4,5 GB.
  - Q6_K (3,6 GB): aproximadamente 4,5-5 GB.
  - Q8_0 (4,6 GB): aproximadamente 5,5-6 GB.
  - f16 (8,5 GB): aproximadamente 9-10 GB.
  - Anadir 0,5 GB (mmproj-Q8_0) o 0,8 GB (mmproj-f16) si se usa la entrada multimodal.
- GPU recomendadas: el modelo cabe en GPUs de consumo como RTX 3060 (12 GB), RTX 4060 Ti (16 GB), RTX 4070, RTX 4080 y RTX 4090 en cualquiera de sus cuantizaciones. En GPUs de 8 GB cabe hasta Q8_0 con margen ajustado; en GPUs de 6 GB, hasta Q5_K_M. Para f16 se recomienda una GPU de 12 GB o superior. En entornos de servidor, A100, H100 o L40S son sobredimensionadas para este tamano, pero permiten alto throughput.
- Opciones de despliegue: llama.cpp, Ollama, LM Studio, y servidores compatibles con GGUF como llama-cpp-python o text-generation-webui. Para el modelo base en safetensors, vLLM y TGI son opciones, aunque no se documenta compatibilidad explicita con el modelo base.
- Latencia y throughput estimados: no disponibles. No se han publicado mediciones.

## Comparativa con modelos similares

No se dispone de datos de rendimiento del modelo para realizar una comparativa cuantitativa. A continuacion se comparan caracteristicas estructurales con alternativas de tamano similar en el ecosistema open source:

| Modelo | Parametros | Contexto | Licencia | Formato GGUF | Multimodal |
|---|---|---|---|---|---|
| Sage-Decision-1.5-4B | 4,2 B | No disponible | Apache 2.0 | Si | Si (mmproj) |
| Qwen2.5-3B | 3,1 B | 32.768 tokens | Apache 2.0 | Si | No |
| Llama-3.2-3B | 3,2 B | 131.072 tokens | Llama 3.2 Community | Si | Si (variante 11B) |
| Phi-3.5-mini | 3,8 B | 131.072 tokens | MIT | Si | No |

La comparativa se limita a parametros, contexto y licencia, ya que no hay benchmarks publicados de Sage-Decision-1.5-4B. Los datos de los modelos alternativos provienen de sus respectivas model cards publicas.

## Limitaciones y advertencias

- Idiomas: la model card solo declara ingles (`language: en`). No hay evidencia de soporte multilingue, por lo que su uso en castellano no esta garantizado.
- Ausencia de benchmarks: no se han publicado resultados de MMLU, HumanEval, GSM8K ni otras evaluaciones, lo que impide verificar su calidad frente a alternativas.
- Sesgos: no se documentan analisis de sesgos. Al ser un modelo entrenado principalmente en ingles, es probable que presente sesgos culturales anglosajones.
- Riesgo de alucinacion: no se documenta ninguna mitigacion especifica; como cualquier modelo de 4B, el riesgo de alucinacion en tareas abiertas es relevante.
- Cuantizaciones sin imatrix: el autor indica que las cuantizaciones ponderadas con imatrix no estan disponibles, lo que puede implicar una perdida de calidad algo mayor en cuantizaciones bajas (Q2_K, Q3_K) frente a versiones calibradas.
- Contexto desconocido: al no documentarse la longitud de contexto, no se puede planificar su uso en tareas que requieran ventanas largas sin validacion previa.
- Restricciones de licencia: Apache 2.0 permite uso comercial, modificacion y redistribucion con atribucion. No obstante, el modelo base es de InternLM y se recomienda revisar la licencia del modelo original por si existieran terminos adicionales.
- Caveat de produccion: el repositorio ocupa 40,3 GB por la acumulacion de todas las variantes; en produccion conviene descargar unicamente la cuantizacion necesaria.
- La model card no documenta el mecanismo de "structured-prediction" ni de "decision-making", por lo que estas capacidades deben validarse empiricamente antes de usarlas en produccion.

## Enlaces

- Repositorio GGUF: https://huggingface.co/mradermacher/Sage-Decision-1.5-4B-GGUF
- Modelo base: https://huggingface.co/internlm/Sage-Decision-1.5-4B
- Pagina de descargas del autor: https://hf.tst.eu/model#Sage-Decision-1.5-4B-GGUF
- FAQ y peticiones de cuantizacion: https://huggingface.co/mradermacher/model_requests
- Guia de uso de GGUF (referencia de TheBloke): https://huggingface.co/TheBloke/KafkaLM-70B-German-V0.1-GGUF
- Grafica comparativa de cuantizaciones (ikawrakow): https://www.nethype.de/huggingface_embed/quantpplgraph.png
- Notas sobre cuantizaciones (Artefact2): https://gist.github.com/Artefact2/b5f810600771265fc1e39442288e8ec9
- Empresa del cuantizador: https://www.nethype.de/
