# mradermacher/medgap-qwen-3.8-27b-GGUF

## Resumen

medgap-qwen-3.8-27b-GGUF es una coleccion de cuantizaciones estaticas en formato GGUF del modelo infrerence/medgap-qwen-3.8-27b, un modelo de 27.320.697.856 parametros (27,3 B) afinado para el dominio de dispositivos medicos y cartas de advertencia de la FDA. La publica mradermacher, un cuantizador conocido en el ecosistema llama.cpp que convierte pesos de Hugging Face a GGUF para su uso en entornos locales.

El modelo base se presenta como un Qwen de la familia "qwen-3.8-27b" orientado a conversacion en ingles, entrenado o ajustado con el dataset protocolsyncllc/fda-warning-letters. La relevancia practica del paquete GGUF reside en que permite ejecutar un modelo de 27 B en hardware de consumo mediante cuantizaciones de 2 a 8 bits, con tamanos de archivo que van de 11,0 GB (Q2_K) a 29,1 GB (Q8_0), sin depender de GPU de datacenter.

La ficha se limita a los datos disponibles en los metadatos del Hub y en la model card del cuantizador; el autor no publica informacion sobre arquitectura interna, contexto, datos de entrenamiento ni benchmarks del modelo base.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | no disponible (derivada de la familia Qwen; sin detalle en la model card) |
| Parametros totales | 27.320.697.856 (27,3 B) |
| Parametros activos | no disponible (no se indica que sea MoE) |
| Longitud de contexto | no disponible |
| Tipos de cuantizacion | Q2_K, Q3_K_S, Q3_K_M, Q3_K_L, IQ4_XS, Q4_K_S, Q4_K_M, Q5_K_S, Q5_K_M, Q6_K, Q8_0 (estaticas; sin imatrix) |
| Idiomas soportados | ingles (en) |
| Licencia | apache-2.0 |
| Formato de pesos | GGUF (repo de 189,2 GB con todos los ficheros) |

## Arquitectura y entrenamiento

No se ha publicado informacion sobre la arquitectura interna en la documentacion disponible. El identificador del modelo base (infrerence/medgap-qwen-3.8-27b) apunta a una familia Qwen de 27 B, pero la model card del cuantizador no detalla tipo de transformer, atencion, capas, dimension de cabecera ni mecanismos de atencion lineal o decodificacion especulativa. Tampoco se indica si se trata de un modelo denso o de mezcla de expertos; el dato de parametros activos figura como no disponible.

Lo unico documentado es el dataset asociado, protocolsyncllc/fda-warning-letters, lo que sugiere un ajuste supervisado o instruccional sobre cartas de advertencia de la FDA relativas a dispositivos medicos. Se desconoce el numero de tokens de entrenamiento, la composicion del dataset, si se aplicaron tecnicas de RLHF, DPO u otras, y si hubo entrenamiento multilingue. El cuantizador indica que las cuantizaciones son "estaticas" (quantize_version 2, output_tensor_quantised 1, convert_type hf) y que no hay cuantizaciones ponderadas ni imatrix disponibles en el momento de la publicacion; se podrian solicitar mediante una discusion en la comunidad.

## Capacidades

- Generacion de texto conversacional en ingles, segun la etiqueta conversational del Hub.
- Atencion especializada en el dominio de dispositivos medicos y cartas de advertencia de la FDA, por el dataset indicado.
- Uso como modelo de instrucciones/chat en pipelines de transformers o en runtimes compatibles con GGUF.
- Compatible con endpoints (etiqueta endpoints_compatible).
- Soporte de tool calling / function calling: no disponible.
- Capacidades de agentes y razonamiento multi-paso: no disponible.
- Capacidades multilingues: solo ingles declarado; no disponible para otros idiomas.
- Modo de razonamiento tipo thinking: no disponible.
- Vision, audio u otras modalidades: no disponible.

## Casos de uso

- Revision preliminar de cartas de advertencia de la FDA: el modelo puede resumir y clasificar infracciones descritas en cartas de advertencia sobre dispositivos medicos, usando la cuantizacion Q4_K_M (16,9 GB) en una estacion de trabajo con 24 GB de VRAM.
- Asistencia a equipos de asuntos regulatorios: ayuda a redactar respuestas o extraer hallazgos recurrentes de cartas historicas del dataset de la FDA, ejecutado en local para mantener la confidencialidad de la documentacion.
- Deteccion de patrones en documentacion regulatoria: consultas en lote contra bases de cartas sobre dispositivos medicos para identificar infracciones repetidas (etiquetado, notificacion de eventos adversos, BPA), sin salir de la infraestructura propia.
- Formacion interna: generacion de explicaciones y material didactico en ingles sobre requisitos de la FDA para personal de calidad y cumplimiento, con el modelo aislado en red interna.
- Prototipado de chatbots de soporte regulatorio: integracion en un backend compatible con GGUF (llama.cpp, Ollama) para experimentar con respuestas en ingles sobre dispositivos medicos antes de decidir si se migra a un modelo mayor.
- Evaluacion de cuantizaciones: el repositorio ofrece once variantes (de Q2_K a Q8_0) que permiten medir el equilibrio entre tamano y calidad en una tarea concreta de analisis regulatorio, sin necesidad de GPU profesional.
- Despliegue en entornos sin conexion: instalacion en portatiles o servidores con 16-32 GB de RAM para uso en auditorias internas, al no requerir acceso a servicios en la nube.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible. La model card del cuantizador no incluye metricas de MMLU, HumanEval, GSM8K ni evaluaciones especificas del dominio medico; tampoco aporta graficas de perplejidad para las distintas cuantizaciones ademas del enlace externo de comparacion de tipos de cuantizacion de ikawrakow.

## Requisitos de hardware

- VRAM/RAM estimada para inferencia en GGUF, segun el fichero descargado:
  - Q2_K: 11,0 GB.
  - Q3_K_S: 12,4 GB.
  - Q3_K_M: 13,6 GB.
  - Q3_K_L: 14,7 GB.
  - IQ4_XS: 15,5 GB.
  - Q4_K_S: 15,9 GB.
  - Q4_K_M: 16,9 GB (marcado como "fast, recommended").
  - Q5_K_S: 19,1 GB.
  - Q5_K_M: 19,6 GB.
  - Q6_K: 22,5 GB ("very good quality").
  - Q8_0: 29,1 GB ("fast, best quality").
- Cabe en GPU de consumo: la cuantizacion Q4_K_M (16,9 GB) encaja en GPUs de 24 GB como RTX 3090, RTX 4090 o RTX 5090; Q6_K (22,5 GB) tambien es viable en 24 GB con margen ajustado; Q8_0 (29,1 GB) requiere 32 GB o CPU con RAM suficiente. Las variantes Q2_K a Q4_K_S pueden ejecutarse en GPUs de 16 GB.
- GPU recomendadas de datacenter: A100, H100 o similares con 40-80 GB permiten usar Q8_0 o FP16 del modelo base sin cuantizar. No se documentan requisitos especificos de compute capability.
- Opciones de despliegue: llama.cpp y Ollama (formato GGUF nativo); tambien es posible usar el modelo base en transformers con vLLM o TGI si se dispone de los pesos originales de infrerence/medgap-qwen-3.8-27b. La model card recomienda remitirse a los README de TheBloke para el manejo de ficheros GGUF multiparte.
- Latencia y throughput: no disponibles. El cuantizador etiqueta Q4_K_S, Q4_K_M y Q8_0 como "fast" pero no aporta mediciones.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Rendimiento publicado | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| mradermacher/medgap-qwen-3.8-27b-GGUF | 27,3 B | no disponible | no disponible | apache-2.0 | GGUF (11 variantes) |
| infrerence/medgap-qwen-3.8-27b | 27,3 B | no disponible | no disponible | apache-2.0 (segun metadatos del cuantizador) | pesos HF del modelo base |
| Otros modelos Qwen afinados al dominio medico | no disponible | no disponible | no disponible | no disponible | no disponible |

No se dispone de datos publicados de benchmarks ni de inventario de modelos comparables en la informacion proporcionada; la comparativa cuantitativa queda, por tanto, no disponible.

## Limitaciones y advertencias

- Dominio y alcance limitados: el modelo esta etiquetado solo en ingles y especializado en cartas de advertencia de la FDA y dispositivos medicos; su rendimiento fuera de ese dominio no esta documentado.
- Riesgo de alucinacion: al ser un modelo afinado para texto regulatorio, puede inventar referencias normativas, plazos o requisitos de la FDA; cualquier salida debe verificarse contra las fuentes oficiales antes de uso en cumplimiento.
- Sin datos de evaluacion: no hay benchmarks publicados que permitan estimar su calidad frente a otros modelos de 27 B; la idoneidad para produccion no esta avalada por metricas.
- Cuantizacion: las variantes Q2_K y Q3_K pueden degradar la calidad de forma notable (la propia model card marca Q3_K_M como "lower quality"); no existen cuantizaciones ponderadas ni imatrix en el momento de la publicacion.
- Contexto desconocido: la longitud maxima de contexto no se documenta, por lo que no debe asumirse una ventana larga sin pruebas previas.
- Licencia: apache-2.0 indicada tanto en los metadatos del Hub como en la model card del cuantizador; se recomienda confirmar la licencia efectiva de los pesos que subyacen al modelo base antes de un uso comercial.
- Repo de gran tamano (189,2 GB) por la agregacion de todas las cuantizaciones; la descarga debe seleccionarse fichero a fichero.
- Etiquetas think u otros modos de razonamiento: no consta su existencia en la documentacion; si el modelo base las emite, el cuantizador no las ha documentado.
- No es un dispositivo medico ni sustituye el criterio de un profesional regulatorio; su uso para decisiones clinicas o de cumplimiento debe ser solo como asistencia.

## Enlaces

- Repositorio GGUF: https://huggingface.co/mradermacher/medgap-qwen-3.8-27b-GGUF
- Modelo base: https://huggingface.co/infrerence/medgap-qwen-3.8-27b
- Vista de cuantizaciones (listado de descargas): https://hf.tst.eu/model#medgap-qwen-3.8-27b-GGUF
- Dataset de referencia: https://huggingface.co/datasets/protocolsyncllc/fda-warning-letters
- Solicitudes de cuantizacion: https://huggingface.co/mradermacher/model_requests
- README de ejemplo de uso de GGUF (TheBloke): https://huggingface.co/TheBloke/KafkaLM-70B-German-V0.1-GGUF
- Grafica comparativa de tipos de cuantizacion (ikawrakow): https://www.nethype.de/huggingface_embed/quantpplgraph.png
- Notas de Artefact2 sobre cuantizacion: https://gist.github.com/Artefact2/b5f810600771265fc1e39442288e8ec9
