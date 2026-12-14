# mradermacher/nerbot-sentinel-lite-GGUF

## Resumen

nerbot-sentinel-lite es un modelo de lenguaje orientado a ciberseguridad y razonamiento, desarrollado por nerdados y distribuido en formato GGUF por mradermacher. Segun los metadatos del Hub, cuenta con aproximadamente 4.630 millones de parametros y esta construido sobre la familia Gemma 4, segun las etiquetas de la model card. Incorpora capacidades multimodales (existe un fichero mmproj separado para el proyector visual) y soporte de modo de razonamiento mediante etiquetas think.

La version aqui descrita es una recuantizacion estatica del modelo original nerdados/nerbot-sentinel-lite, publicada por mradermacher, un autor habitual en la distribucion de cuantizaciones GGUF para llama.cpp. El repositorio ocupa 49,4 GB e incluye un abanico de cuantizaciones que va desde Q2_K (3,1 GB) hasta f16 (9,4 GB), lo que permite desplegar el modelo en hardware muy diverso, desde GPUs de consumo hasta servidores.

El modelo declara soporte para ingles, portugues, espanol y frances, y esta etiquetado como compatible con vLLM y con endpoints de inferencia estandar. Su relevancia actual radica en la combinacion de tamano contenido, enfoque especializado en ciberseguridad y disponibilidad en formatos ligeros, lo que lo hace candidato para despliegues locales en entornos de analisis de seguridad.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer (basado en Gemma 4, segun etiquetas de la model card); multimodal con proyector visual separado |
| Parametros totales | 4.628.569.635 (aprox. 4,63 mil millones) |
| Parametros activos | no disponible (no se indica que sea MoE) |
| Longitud de contexto | no disponible |
| Tipos de cuantizacion | Q2_K, Q3_K_S, Q3_K_M, Q3_K_L, IQ4_XS, Q4_K_S, Q4_K_M, Q5_K_S, Q5_K_M, Q6_K, Q8_0, f16; proyector multimodal en mmproj-Q8_0 y mmproj-f16 |
| Idiomas soportados | en, pt, es, fr |
| Licencia | nerdados-community-license (licencia "other", ver LICENSE del repositorio) |
| Formato de pesos | GGUF (cuantizaciones estaticas); modelo base en transformers |

## Arquitectura y entrenamiento

La informacion disponible no detalla la arquitectura interna mas alla de las etiquetas de la model card, que lo vinculan a la familia Gemma 4 y lo describen como multimodal. La presencia de ficheros mmproj (proyector multimodal) confirma que el modelo incorpora un adaptador para procesar entradas visuales junto con texto, aunque no se especifica el tipo de vision encoder ni la resolucion de imagen soportada.

Tampoco se documentan en la informacion proporcionada el numero de tokens de entrenamiento, la composicion del dataset, ni si se aplicaron tecnicas de RLHF, DPO u otras fases de alineamiento. El modelo incluye etiquetas think, lo que sugiere un modo de razonamiento explicito, pero no se detalla como se entreno ese comportamiento. No hay datos sobre innovaciones tecnicas especificas (atencion lineal, decodificacion especulativa, etc.).

## Capacidades

- Generacion de texto y razonamiento: el modelo declara modo de razonamiento mediante etiquetas think.
- Capacidades multimodales: soporta entrada de imagenes a traves del proyector mmproj incluido en el repositorio.
- Enfoque en ciberseguridad: etiquetado como "cybersecurity" y "sentinel", orientado a tareas de analisis y deteccion.
- Multilingue: ingles, portugues, espanol y frances.
- Compatibilidad con vLLM y endpoints estandar de inferencia, segun las etiquetas.
- Soporte de tool calling / function calling: no disponible en la informacion proporcionada.
- Soporte de agentes y razonamiento multi-paso: no disponible en la informacion proporcionada.

## Casos de uso

- Analisis de alertas de seguridad: el modelo puede procesar descripciones de incidentes y generar resumenes o clasificaciones, aprovechando su especializacion declarada en ciberseguridad.
- Triaje de logs y eventos: con una ventana de contexto no especificada pero con soporte de razonamiento, puede ayudar a correlacionar eventos y proponer hipotesis de causa raiz.
- Asistencia en respuesta a incidentes: generacion de borradores de informes y recomendaciones de mitigacion a partir de texto e imagenes (por ejemplo, capturas de paneles de monitorizacion).
- Analisis de capturas de pantalla o diagramas: gracias al proyector multimodal, puede interpretar imagenes de interfaces de herramientas de seguridad.
- Soporte multilingue en equipos internacionales: atencion y documentacion en ingles, portugues, espanol y frances.
- Despliegue local en estaciones de trabajo de analistas: las cuantizaciones Q4_K_S y Q4_K_M (3,5 GB) permiten ejecucion en GPUs de consumo, util para entornos con requisitos de confidencialidad.
- Generacion de documentacion tecnica de seguridad: redaccion de politicas, guias y procedimientos a partir de notas internas.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible.

## Requisitos de hardware

- VRAM estimada para inferencia (solo pesos, sin overhead de contexto):
  - Q2_K: ~3,1 GB
  - Q3_K_S / Q3_K_M / Q3_K_L: ~3,2-3,4 GB
  - IQ4_XS / Q4_K_S / Q4_K_M: ~3,4-3,5 GB
  - Q5_K_S / Q5_K_M: ~3,7 GB
  - Q6_K: ~3,9 GB
  - Q8_0: ~5,0 GB
  - f16: ~9,4 GB
  - Proyector multimodal: +0,7 GB (Q8_0) o +1,1 GB (f16)
- GPU recomendadas: para cuantizaciones Q4-Q5, GPUs de consumo con 8 GB o mas (RTX 3060, RTX 4060, RTX 4070); para Q8_0 o f16, GPUs con 12-16 GB (RTX 4080, RTX 4090) o superiores (A100, H100) si se busca mayor throughput.
- Cabe en GPU de consumo: si, practicamente todas las cuantizaciones Q2 a Q5 caben en GPUs de 6-8 GB; Q8_0 y f16 requieren 8-16 GB.
- Opciones de despliegue: llama.cpp y derivados (Ollama, LM Studio) para GGUF; vLLM segun las etiquetas del modelo; el repo base en transformers para pesos sin cuantizar.
- Latencia y throughput estimados: no disponibles en la informacion proporcionada.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Licencia | Formato | Notas |
|---|---|---|---|---|---|
| nerbot-sentinel-lite (este) | ~4,63 B | no disponible | nerdados-community-license | GGUF, transformers | Especializado en ciberseguridad, multimodal |
| Gemma 3 4B (referencia de familia) | ~4 B | no disponible en esta ficha | Gemma license | safetensors, GGUF | Modelo generalista de tamano comparable |
| Qwen2.5 3B/7B | 3-7 B | no disponible en esta ficha | Apache 2.0 (segun version) | safetensors, GGUF | Alternativa generalista con licencia permisiva |

Nota: los datos de los modelos comparativos no provienen de la informacion proporcionada para este modelo y deben verificarse en sus fichas oficiales; se incluyen solo como referencia de categoria.

## Limitaciones y advertencias

- Licencia nerdados-community-license: es una licencia "other" no estandar; es imprescindible revisar el fichero LICENSE del repositorio antes de cualquier uso comercial.
- Alucinacion: no hay datos publicados sobre tasas de alucinacion ni evaluaciones de fiabilidad; en dominios de seguridad, conviene validar las salidas con fuentes primarias.
- Sesgos: no se documentan evaluaciones de sesgo ni de seguridad en la informacion disponible.
- Contexto e idiomas: la longitud de contexto no esta especificada; el soporte multilingue se limita a en, pt, es y fr segun la model card.
- Cuantizaciones de baja calidad: Q2_K y Q3_K_M se marcan como de menor calidad; para produccion se recomienda Q4_K_M o superior.
- Cuantizaciones ponderadas/imatrix: el autor indica que no estan disponibles en el momento de la publicacion.
- Es una recuantizacion de terceros: el rendimiento puede diferir del modelo original en transformers; conviene validar contra el modelo base.
- Compatibilidad multimodal: requiere cargar tambien el fichero mmproj correspondiente; no todos los runners lo soportan de forma nativa.

## Enlaces

- Repositorio GGUF: https://huggingface.co/mradermacher/nerbot-sentinel-lite-GGUF
- Modelo base: https://huggingface.co/nerdados/nerbot-sentinel-lite
- Pagina de descargas del autor: https://hf.tst.eu/model#nerbot-sentinel-lite-GGUF
- Guia de uso de GGUF (TheBloke): https://huggingface.co/TheBloke/KafkaLM-70B-German-V0.1-GGUF
- Solicitudes de cuantizacion del autor: https://huggingface.co/mradermacher/model_requests
- Grafico de calidad de cuantizaciones: https://www.nethype.de/huggingface_embed/quantpplgraph.png
- Notas sobre cuantizaciones (Artefact2): https://gist.github.com/Artefact2/b5f810600771265fc1e39442288e8ec9
- nethype GmbH: https://www.nethype.de/
