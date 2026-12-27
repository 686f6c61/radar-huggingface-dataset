# mradermacher/Peregrine-30B-GGUF

## Resumen

Peregrine-30B-GGUF es la publicacion de cuantizaciones GGUF del modelo Peregrine-30B, desarrollado por Negix y distribuido en formato cuantizado por mradermacher. El repositorio ofrece versiones de baja precision del modelo original en safetensors para su uso con llama.cpp, Ollama y otras herramientas compatibles con GGUF. El modelo base cuenta con aproximadamente 27.854.794.240 parametros (unos 27,9 mil millones) y esta orientado a generacion de codigo, salida estructurada y aplicaciones de ciberseguridad (SOC).

La relevancia de esta publicacion reside en que permite ejecutar un modelo de casi 28.000 millones de parametros en hardware de consumo gracias a las cuantizaciones de 2 a 8 bits, con tamanos que van de 10,8 GB (Q2_K) a 29,7 GB (Q8_0). Incluye ademas ficheros mmproj de tipo multimodal, lo que indica capacidad de procesamiento de imagenes. El modelo se publica bajo licencia Apache 2.0 y esta etiquetado como compatible con el estilo de conversacion y con salida estructurada, lo que lo hace adecuado para integraciones en pipelines de desarrollo.

Las etiquetas del repositorio (lora-merged, verified-rsi, muse_glimmer) sugieren que el modelo base se construyo a partir de una fusion de adaptadores LoRA sobre una arquitectura denominada muse_glimmer, aunque no se dispone de documentacion tecnica detallada en la informacion proporcionada. El unico idioma declarado es el ingles.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer (etiqueta muse_glimmer; detalles no disponibles) |
| Parametros totales | 27.854.794.240 (~27,9 mil millones) |
| Parametros activos | no disponible |
| Longitud de contexto | no disponible |
| Tipos de cuantizacion | Q2_K, Q3_K_S, Q3_K_M, Q3_K_L, IQ4_XS, Q4_K_S, Q4_K_M, Q5_K_S, Q5_K_M, Q6_K, Q8_0, f16 (x-f16), mmproj-Q8_0, mmproj-f16 |
| Idiomas soportados | Ingles (en) |
| Licencia | Apache 2.0 |
| Formato de pesos | GGUF (y safetensors en el modelo base Negix/Peregrine-30B) |

## Arquitectura y entrenamiento

No se dispone de la model card original de Negix/Peregrine-30B en la informacion proporcionada, por lo que no se detallan la arquitectura exacta, el numero de capas, las dimensiones ocultas, el mecanismo de atencion ni la composicion del dataset de entrenamiento. Las etiquetas del repositorio indican que se trata de un modelo transformer con adapter LoRA fusionados (lora-merged), derivado de una arquitectura denominada muse_glimmer, y que el autor original declara una fase de refinamiento mediante RSI (verified-rsi). No hay datos sobre numero de tokens de entrenamiento, uso de RLHF/DPO ni innovaciones tecnicas como decodificacion especulativa.

La contribucion de mradermacher se limita a la conversion y cuantizacion: el autor indica que la version cuantizada se ha generado con un proceso en el que la salida de tensores esta cuantizada (output_tensor_quantised: 1) y el tipo de vocabulario convertido desde el formato de Hugging Face. Ofrece cuantizaciones estaticas (sin imatrix) en este repositorio y cuantizaciones ponderadas con imatrix en el repositorio hermano `mradermacher/Peregrine-30B-i1-GGUF`. Se incluyen ficheros multimodales suplementarios (mmproj) en Q8_0 (2,2 GB) y f16 (3,9 GB), lo que confirma que el modelo base incorpora un codificador multimodal.

## Capacidades

- Generacion de texto conversacional en ingles (etiqueta conversational).
- Generacion de codigo (etiqueta coding).
- Salida estructurada (etiqueta structured-output), util para extraccion de JSON y formatos validados.
- Aplicaciones de ciberseguridad orientadas a operaciones SOC (etiqueta cybersoc).
- Procesamiento multimodal a traves de los ficheros mmproj incluidos (imagenes).
- Compatible con endpoints estandar (endpoints_compatible).
- Fusion de adaptadores LoRA ya integrada en el modelo base (no requiere aplicar LoRA externo).
- Soporte de tool calling y agentes: no disponible en la informacion proporcionada.
- Razonamiento multi-paso con modo de pensamiento explicito: no disponible. No se mencionan etiquetas think en la documentacion.

## Casos de uso

- Asistente de programacion en local: el modelo puede generar fragmentos de codigo en un entorno sin conexion ejecutado con llama.cpp u Ollama, aprovechando las cuantizaciones Q4_K_M (17,0 GB) o Q5_K_M (19,9 GB) para mantener calidad razonable en estaciones de trabajo con 24 GB de VRAM.
- Extraccion de entidades y salida JSON: la etiqueta structured-output indica que el modelo esta pensado para producir respuestas con esquema fijo, lo que permite integrarlo en pipelines ETL que necesiten parsear la salida sin postprocesado heuristico.
- Triaje en un SOC de ciberseguridad: la etiqueta cybersoc sugiere que el modelo se ha ajustado para analizar alertas, resumir eventos y proponer acciones de contencion, tareas que se benefician de contexto largo (aunque la longitud concreta no esta disponible).
- Revision de codigo en CI/CD: al estilo de los modelos orientados a codigo, puede integrarse como paso de revision automatica en un pipeline que analice diffs y marque problemas, usando la cuantizacion Q6_K (23,0 GB) para minimizar perdida de calidad.
- Clasificacion de imagenes en flujos documentales: los ficheros mmproj permiten alimentar imagenes al modelo, lo que habilita extraccion de informacion de capturas, diagramas o documentos escaneados en combinacion con la salida estructurada.
- Generacion de documentacion tecnica en ingles: con soporte conversacional en ingles, puede redactar README, changelogs o notas de version a partir de fragmentos de codigo, aunque no esta orientado a otros idiomas.
- Prototipado de agentes conversacionales: las etiquetas endpoints_compatible y conversational permiten exponer el modelo detras de una API compatible con OpenAI y conectar un orquestador de agentes, siempre que la funcionalidad de tool calling se confirme en pruebas adicionales.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible.

## Requisitos de hardware

- VRAM estimada (solo pesos): 10,8 GB (Q2_K), 13,8 GB (Q3_K_M), 17,0 GB (Q4_K_M), 19,9 GB (Q5_K_M), 23,0 GB (Q6_K) y 29,7 GB (Q8_0). Hay que sumar la cache KV y el overhead del runtime, por lo que conviene reservar entre 2 y 8 GB adicionales segun la longitud de contexto.
- GPU de gama alta: A100 80 GB, H100 80 GB o RTX A6000 48 GB pueden ejecutar Q8_0 sin problemas y permiten contextos largos.
- GPU de gama media: RTX 4090 (24 GB) o L40S (48 GB) admiten Q5_K_M y Q6_K con margen; RTX 3090 (24 GB) queda justa para Q6_K.
- GPU consumer de 16 GB: solo quepan cuantizaciones Q3_K_L o Q4_K_S con contexto corto; puede requerir descarga parcial a CPU.
- GPU consumer de 12 GB: solo Q2_K o Q3_K_S, con calidad reducida y posible offload a RAM del sistema.
- Opciones de despliegue: llama.cpp, Ollama, y servidores compatibles con GGUF (vLLM tiene soporte experimental de GGUF; TGI no soporta GGUF de forma nativa). El autor recomienda consultar los README de TheBloke para la concatenacion de ficheros multiparte.
- Latencia y throughput estimados: no disponibles; dependen de la cuantizacion, la GPU y la longitud de contexto. Las notas del autor marcan Q4_K_S y Q4_K_M como "fast, recommended" y Q8_0 como "fast, best quality".

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Licencia | Disponibilidad | Notas |
|---|---|---|---|---|---|
| Peregrine-30B-GGUF | ~27,9 B | no disponible | Apache 2.0 | Hugging Face (GGUF) | Foco en codigo, structured output y cybersoc; solo ingles |
| Negix/Peregrine-30B | ~27,9 B | no disponible | Apache 2.0 | Hugging Face (safetensors) | Modelo base sin cuantizar |
| Otros modelos de ~30 B en GGUF (p. ej., familia Qwen, Llama) | ~30 B | variable | variable (a menudo Apache 2.0 o permisiva) | Hugging Face | No se dispone de datos de benchmark en la informacion proporcionada para comparar rendimiento |

No hay resultados de benchmarks publicados en la informacion proporcionada, por lo que no es posible comparar metricas de rendimiento con alternativas de la misma categoria. Las diferencias destacables frente a otros modelos de ~30 B en GGUF son el foco declarado en structured output y cybersoc, la disponibilidad de ficheros mmproj multimodales y el soporte exclusivo de ingles, que lo hace menos adecuado para tareas multilingues.

## Limitaciones y advertencias

- Idioma: solo ingles; no hay soporte declarado para castellano, por lo que no es recomendable para atencion al cliente o generacion en otros idiomas.
- Cuantizacion: las cuantizaciones de 2 y 3 bits (Q2_K, Q3_K_*) degradan notablemente la calidad; el autor las marca como "lower quality". Para produccion conviene Q4_K_M o superior, o bien la version con imatrix.
- Sesgos: no se dispone de informacion sobre sesgos del modelo; al ser un modelo en ingles entrenado sobre datos desconocidos, cabe esperar sesgos propios de los corpus predominantes.
- Alucinacion: no hay datos de evaluacion; los modelos sin benchmarks publicados presentan riesgo de alucinacion no cuantificado, especialmente en tareas de codigo y ciberseguridad donde los errores pueden tener impacto operativo.
- Licencia: Apache 2.0 permite uso comercial y modificacion con atribucion, pero las obligaciones de atribucion se aplican al republicar el modelo; verificar el cumplimiento de las obligaciones derivadas del modelo base y del proceso de cuantizacion.
- Trazabilidad: la model card original de Negix/Peregrine-30B no esta en la informacion proporcionada; no se puede verificar el contenido del dataset de entrenamiento ni los terminos concretos del modelo base mas alla de la licencia declarada.
- Compatibilidad: el pipeline no esta definido en el Hub, lo que puede complicar la carga automatica en frameworks como transformers o vLLM; llama.cpp y Ollama son las vias mas seguras.
- Contexto: la longitud de contexto no esta documentada, lo que dificulta dimensionar la memoria necesaria para aplicaciones con conversaciones largas.
- Multimodalidad: los ficheros mmproj son suplementos de un modelo base con codificador multimodal, pero no se documentan los formatos de imagen ni el uso recomendado.

## Enlaces

- Repositorio GGUF cuantizado: https://huggingface.co/mradermacher/Peregrine-30B-GGUF
- Modelo base en safetensors: https://huggingface.co/Negix/Peregrine-30B
- Cuantizaciones ponderadas con imatrix: https://huggingface.co/mradermacher/Peregrine-30B-i1-GGUF
- Pagina de descarga y vision general: https://hf.tst.eu/model#Peregrine-30B-GGUF
- FAQ y solicitudes de cuantizacion: https://huggingface.co/mradermacher/model_requests
- Ejemplo de uso de GGUF de TheBloke: https://huggingface.co/TheBloke/KafkaLM-70B-German-V0.1-GGUF
- Comparativa de cuantizaciones: https://www.nethype.de/huggingface_embed/quantpplgraph.png
- Notas de Artefact2 sobre cuantizacion: https://gist.github.com/Artefact2/b5f810600771265fc1e39442288e8ec9
- Web de nethype GmbH: https://www.nethype.de/
