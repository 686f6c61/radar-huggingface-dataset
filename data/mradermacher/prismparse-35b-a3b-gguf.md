# mradermacher/PrismParse-35B-A3B-GGUF

## Resumen

PrismParse-35B-A3B-GGUF es la distribucion en formato GGUF del modelo PrismParse-35B-A3B, desarrollado originalmente por el usuario flintglass y cuantizado por mradermacher. Se trata de un modelo de lenguaje y vision (VLM) con arquitectura Mixture of Experts (MoE) especializado en OCR y parsing de documentos: extraccion de tablas, facturas, formulas LaTeX y tareas de DocVQA. Con 34.660.610.688 parametros totales y una ventana de contexto que no se detalla en la informacion disponible, el modelo se posiciona como una alternativa de codigo abierto (licencia Apache 2.0) para pipelines de digitalizacion documental.

La relevancia de esta publicacion radica en que ofrece cuantizaciones estaticas listas para usar en llama.cpp y entornos compatibles, con un rango que va desde 13,0 GB (Q2_K) hasta 37,0 GB (Q8_0), ademas de un proyector multimodal (mmproj) en Q8_0 y f16 para habilitar la entrada de imagenes. Esto permite desplegar un VLM de ~35B en hardware de consumo o en servidores modestos, algo poco habitual en modelos de parsing documental de este tamano.

El modelo base pertenece a la familia Qwen3.5 (segun los tags del repositorio) y esta orientado a tareas conversacionales y de extraccion estructurada. La cuantizacion la firma mradermacher, conocido por publicar versiones GGUF de modelos populares, y el repositorio acumula 1272 descargas desde su creacion en diciembre de 2026.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Mixture of Experts (MoE) basada en Qwen3.5, con proyector multimodal (VLM) |
| Parametros totales | 34.660.610.688 |
| Parametros activos | no disponible |
| Longitud de contexto | no disponible |
| Tipos de cuantizacion | Q2_K, Q3_K_S, Q3_K_M, Q3_K_L, IQ4_XS, Q4_K_S, Q4_K_M, Q5_K_S, Q5_K_M, Q6_K, Q8_0; mmproj en Q8_0 y f16 |
| Idiomas soportados | ingles y multilingue (segun model card) |
| Licencia | Apache 2.0 |
| Formato de pesos | GGUF (safetensors en el modelo base) |

## Arquitectura y entrenamiento

La informacion disponible confirma que el modelo emplea una arquitectura Mixture of Experts (MoE) de la familia Qwen3.5, con 34.660.610.688 parametros totales segun los pesos en safetensors del modelo base. Al ser un modelo de vision y lenguaje, incorpora un proyector multimodal que se distribuye como archivo separado (mmproj) en las cuantizaciones GGUF, lo que permite procesar imagenes de documentos ademas de texto.

No se dispone de datos sobre el numero de tokens de entrenamiento, la composicion del dataset, ni si se aplicaron tecnicas de RLHF, DPO u otras fases de alineacion. Tampoco se detallan innovaciones tecnicas especificas como decodificacion especulativa o mecanismos de atencion lineal. La model card del repositorio de cuantizacion se limita a listar los archivos generados y a remitir al modelo base para mas informacion.

## Capacidades

- Reconocimiento optico de caracteres (OCR) sobre imagenes de documentos.
- Parsing de documentos estructurados: extraccion de tablas, facturas y formularios.
- OCR de formulas matematicas en LaTeX.
- Respuesta a preguntas sobre documentos visuales (DocVQA).
- Generacion de texto conversacional en ingles y otros idiomas (multilingue).
- Procesamiento conjunto de imagen y texto gracias al proyector multimodal.
- No se dispone de informacion sobre soporte de tool calling, function calling, agentes o modos de razonamiento extendido (thinking mode).

## Casos de uso

- Digitalizacion de facturas: el modelo puede recibir la imagen de una factura y extraer campos estructurados (importes, fechas, emisor, lineas de detalle) gracias a su especializacion en invoice-extraction, integrándose en un pipeline de contabilidad automatizada.
- Extraccion de tablas de PDFs escaneados: convierte tablas en imagenes a formatos estructurados (CSV, JSON o Markdown) para su carga en bases de datos o hojas de calculo.
- Conversion de formulas manuscritas o impresas a LaTeX: util para editoriales cientificas, plataformas educativas o repositorios de articulos que necesitan formulas editables.
- Atencion al cliente con documentos adjuntos: el modelo puede interpretar capturas o imagenes enviadas por usuarios (recibos, justificantes) y responder preguntas sobre su contenido en una conversacion multi-turno.
- Automatizacion de DocVQA en entornos empresariales: responder preguntas sobre contratos, polizas o informes escaneados sin necesidad de OCR previo separado, ya que el modelo procesa la imagen directamente.
- Despliegue en local para sectores regulados: al distribuirse en GGUF y con licencia Apache 2.0, permite ejecutar el parsing de documentos sensibles en infraestructura propia sin enviar datos a la nube.
- Procesamiento por lotes de archivos historicos: con cuantizaciones Q4_K_M (21,3 GB) se puede montar un servicio de digitalizacion masiva en una GPU de 24 GB o en varias GPUs consumer.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible.

## Requisitos de hardware

- VRAM estimada para inferencia (aproximada, segun el tamano del archivo GGUF mas overhead de contexto y el proyector mmproj de 0,7-1,0 GB):
  - Q2_K: ~13 GB
  - Q3_K_M: ~17 GB
  - IQ4_XS: ~19 GB
  - Q4_K_M: ~21,3 GB (recomendado por el autor)
  - Q5_K_M: ~24,8 GB
  - Q6_K: ~28,6 GB
  - Q8_0: ~37 GB
- GPU recomendadas: RTX 4090 (24 GB) para Q4_K_M o Q5_K_M; RTX 3090 (24 GB) para Q4_K_M; A100 40 GB o H100 para Q6_K y Q8_0; configuraciones multi-GPU para Q8_0.
- Cabe en GPU de consumo: si, Q4_K_M y Q4_K_S en tarjetas de 24 GB; Q3_K_S y Q2_K en tarjetas de 16 GB.
- Opciones de despliegue: llama.cpp, Ollama, LM Studio y cualquier runtime compatible con GGUF; el modelo base puede servirse con vLLM o TGI en formato safetensors.
- Latencia y throughput: no disponibles.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Licencia | Formato | Notas |
|---|---|---|---|---|---|
| PrismParse-35B-A3B (este) | 34,66B (MoE) | no disponible | Apache 2.0 | GGUF, safetensors | Especializado en OCR y parsing documental |
| Qwen2.5-VL-32B | ~32B | 128K (segun documentacion publica) | Apache 2.0 | safetensors, GGUF | VLM generalista con OCR y DocVQA |
| Qwen2.5-VL-7B | ~7B | 128K (segun documentacion publica) | Apache 2.0 | safetensors, GGUF | Version ligera para hardware consumer |
| InternVL2.5-38B | ~38B | no disponible | MIT | safetensors | VLM generalista con soporte documental |

Los datos de contexto y parametros de los modelos comparados provienen de documentacion publica general y pueden variar; para PrismParse no se dispone de contexto declarado ni de benchmarks que permitan una comparacion cuantitativa de rendimiento.

## Limitaciones y advertencias

- No se dispone de informacion sobre sesgos conocidos del modelo base.
- Riesgo de alucinacion inherente a los modelos generativos, especialmente en la extraccion de campos de documentos con baja calidad de imagen.
- La ventana de contexto no esta documentada, lo que dificulta planificar el procesamiento de documentos muy extensos.
- El soporte multilingue se declara de forma generica ("multilingual") sin lista concreta de idiomas; el castellano no esta confirmado explicitamente.
- Aunque la licencia es Apache 2.0 y permite uso comercial, conviene verificar los terminos del modelo base (flintglass/PrismParse-35B-A3B) por si hubiera condiciones adicionales.
- Las cuantizaciones Q2_K y Q3_K_M pueden degradar la precision en tareas de OCR y extraccion de tablas, donde los errores de un solo caracter importan; se recomienda Q4_K_M o superior para produccion.
- El proyector multimodal (mmproj) debe descargarse por separado; sin el, el modelo no procesa imagenes.
- No hay informacion sobre tool calling ni soporte de agentes, lo que limita su uso en pipelines que requieran function calling.

## Enlaces

- Repositorio GGUF: https://huggingface.co/mradermacher/PrismParse-35B-A3B-GGUF
- Modelo base: https://huggingface.co/flintglass/PrismParse-35B-A3B
- Cuantizaciones imatrix (i1): https://huggingface.co/mradermacher/PrismParse-35B-A3B-i1-GGUF
- Pagina de descargas del cuantizador: https://hf.tst.eu/model#PrismParse-35B-A3B-GGUF
- Guia de uso de GGUF (TheBloke): https://huggingface.co/TheBloke/KafkaLM-70B-German-V0.1-GGUF
- Solicitudes de cuantizacion: https://huggingface.co/mradermacher/model_requests
- Grafico de calidad de cuantizaciones: https://www.nethype.de/huggingface_embed/quantpplgraph.png
- Notas sobre cuantizaciones de Artefact2: https://gist.github.com/Artefact2/b5f810600771265fc1e39442288e8ec9
