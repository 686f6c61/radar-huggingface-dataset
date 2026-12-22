# mradermacher/K2-Horizon-0.9B-GGUF

## Resumen

K2-Horizon-0.9B es un modelo de lenguaje denso de aproximadamente 0,9 mil millones de parametros (1.078.285.824 pesos segun los metadatos del Hub) desarrollado por IFM. Esta orientado a tareas de razonamiento y ha sido entrenado con tecnicas de destilacion de conocimiento sobre un conjunto de datasets propios: TxT360-v2, Code-Reasoning, Math-Reasoning y Pretrain-Behaviors. La ficha que nos ocupa es la version cuantizada en GGUF publicada por mradermacher, que facilita su ejecucion en hardware de consumo mediante llama.cpp y derivados.

El modelo esta etiquetado como denso, de razonamiento y conversacional, con soporte para ingles y chino. Su relevancia actual radica en que ofrece un modelo de razonamiento de menos de mil millones de parametros con licencia Apache 2.0, lo que permite desplegarlo en equipos modestos (incluso CPU) y experimentar con tecnicas de destilacion en un tamano muy reducido.

La informacion disponible no incluye detalles sobre la longitud de contexto, la arquitectura interna concreta ni resultados de benchmarks, por lo que esos apartados se documentan como no disponibles.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer denso (familia no especificada en la informacion disponible) |
| Parametros totales | 1.078.285.824 (aproximadamente 0,9B) |
| Parametros activos | No aplica (modelo denso) |
| Longitud de contexto | No disponible |
| Tipos de cuantizacion | Q2_K, Q3_K_S, Q3_K_M, Q3_K_L, IQ4_XS, Q4_K_S, Q4_K_M, Q5_K_S, Q5_K_M, Q6_K, Q8_0, f16 (y variantes i1 ponderadas/imatrix en el repo hermano) |
| Idiomas soportados | Ingles (en) y chino (zh) |
| Licencia | Apache 2.0 |
| Formato de pesos | GGUF (repo cuantizado); el modelo base IFM/K2-Horizon-0.9B se distribuye en formato transformers |

## Arquitectura y entrenamiento

La informacion disponible indica que K2-Horizon-0.9B es un modelo denso de aproximadamente 0,9B de parametros, etiquetado como "dense" y "reasoning". El entrenamiento se apoya en destilacion de conocimiento ("knowledge-distillation") y en cuatro datasets identificados: IFM/TxT360-v2 (probablemente datos de texto general), IFM/Code-Reasoning (razonamiento sobre codigo), IFM/Math-Reasoning (razonamiento matematico) y IFM/Pretrain-Behaviors (comportamientos de preentrenamiento). No se especifican el numero de tokens de entrenamiento, la composicion exacta de los datasets, ni si se aplicaron etapas de RLHF, DPO u otras tecnicas de alineacion.

Tampoco se detalla la arquitectura interna mas alla de ser un transformer denso: no hay informacion sobre atencion (estandar, GQA, linear), tipo de normalizacion, funcion de activacion, tokenizador o cualquier innovacion tecnica como decodificacion especulativa. La model card de la version cuantizada no aporta detalles adicionales sobre el entrenamiento.

## Capacidades

- Generacion de texto conversacional en ingles y chino.
- Razonamiento explicito, segun las etiquetas del modelo ("reasoning") y los datasets de entrenamiento orientados a codigo y matematicas.
- Resolucion de problemas de codigo y matematicas, derivada de los datasets Code-Reasoning y Math-Reasoning.
- Capacidad de seguir instrucciones y mantener conversaciones multi-turno (etiqueta "conversational").
- Soporte de tool calling / function calling: no disponible en la informacion proporcionada.
- Soporte de agentes y razonamiento multi-paso: no disponible de forma explicita, aunque la etiqueta "reasoning" sugiere cierta capacidad de cadena de pensamiento.
- Capacidades multilingues limitadas a ingles y chino.
- Capacidades especiales (modo thinking, vision, audio): no disponibles en la informacion proporcionada.

## Casos de uso

- Asistente conversacional ligero en local: el modelo puede ejecutarse en un portatil o incluso en Raspberry Pi con cuantizaciones Q4_K_S (0,7 GB), gestionando conversaciones en ingles o chino sin depender de la nube.
- Generacion y explicacion de codigo en entornos con recursos limitados: gracias a su entrenamiento con Code-Reasoning, puede usarse como autocompletado o explicador de fragmentos en editores integrados (por ejemplo, via llama.cpp) en maquinas sin GPU dedicada.
- Razonamiento matematico basico en aplicaciones educativas: el dataset Math-Reasoning sugiere capacidad para resolver problemas aritmeticos y algebraicos sencillos, util en tutores offline.
- Prototipado rapido de pipelines de razonamiento: investigadores pueden usar el modelo como banco de pruebas para estudiar tecnicas de destilacion de conocimiento en modelos sub-1B antes de escalar a tamanos mayores.
- Filtrado y clasificacion de texto en ingles y chino: su tamano reducido permite procesar grandes volumenes de documentos en CPU con baja latencia, por ejemplo para etiquetado o resumen corto.
- Despliegue en dispositivos edge o embebidos: con cuantizaciones Q2_K (0,5 GB) o Q3_K_S (0,6 GB) cabe en memoria de dispositivos con 1-2 GB de RAM, habilitando asistentes locales sin conexion.
- Evaluacion comparativa de cuantizaciones: el repositorio ofrece 12 variantes GGUF, lo que lo convierte en un caso practico para medir el impacto de la cuantizacion en calidad y velocidad en un modelo de razonamiento pequeno.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible.

## Requisitos de hardware

- VRAM estimada para inferencia: entre 0,5 GB (Q2_K) y 1,2 GB (Q8_0) para los pesos; con overhead de contexto, aproximadamente 0,8-1,5 GB en la mayoria de configuraciones practicas. La version f16 ocupa 2,3 GB.
- GPU recomendadas: cualquier GPU con al menos 2 GB de VRAM es suficiente; modelos como GTX 1650, RTX 3050, RTX 4060 o superiores funcionan sin problema. En GPUs de datacenter (A100, H100) el modelo estara infrautilizado.
- Cabe en GPU de consumo: si, en practicamente cualquier GPU moderna, e incluso en iGPU (Intel Iris Xe, Apple Silicon) y en CPU.
- Opciones de despliegue: llama.cpp, Ollama, LM Studio, text-generation-webui, y cualquier runtime compatible con GGUF. El repo base (transformers) puede servirse con vLLM o TGI, aunque para 0,9B no es lo habitual.
- Latencia y throughput estimados: no disponibles en la informacion proporcionada. Por el tamano, en CPU moderna se esperan decenas de tokens por segundo con Q4_K_M, y cientos en GPU, pero son estimaciones no verificadas.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Licencia | Formato | Notas |
|---|---|---|---|---|---|
| K2-Horizon-0.9B (este) | 0,9B | No disponible | Apache 2.0 | GGUF / transformers | Denso, razonamiento, en/zh |
| Qwen2.5-0.5B | 0,5B | 32K | Apache 2.0 | Safetensors, GGUF | Denso, multilingue (29 idiomas) |
| Llama-3.2-1B | 1,2B | 128K | Llama 3.2 Community | Safetensors, GGUF | Denso, en-focused, tool calling |
| SmolLM2-1.7B | 1,7B | 8K | Apache 2.0 | Safetensors, GGUF | Denso, en-focused |

La comparativa se ofrece a titulo orientativo con modelos de tamano similar; los datos de contexto y capacidades de los alternativos provienen de conocimiento general y no de la informacion proporcionada en esta busqueda. Para K2-Horizon-0.9B no hay datos de contexto ni de rendimiento que permitan una comparacion cuantitativa.

## Limitaciones y advertencias

- Sesgos conocidos: no disponibles en la informacion proporcionada; al entrenarse con datasets propietarios de IFM, la composicion y posibles sesgos no son auditables.
- Riesgo de alucinacion: propio de modelos de 0,9B; la capacidad de razonamiento esta limitada por el tamano y puede producir cadenas de pensamiento incorrectas o inventar hechos.
- Limitaciones de contexto o idioma: solo se declaran ingles y chino; el rendimiento en castellano no esta garantizado. La longitud de contexto no se especifica.
- Restricciones de licencia: Apache 2.0 permite uso comercial, modificacion y redistribucion con atribucion; no obstante, conviene revisar la licencia del modelo base IFM/K2-Horizon-0.9B por si hubiera terminos adicionales no reflejados en la model card.
- Caveats para produccion: el modelo es experimental y de nicho (422 descargas, 0 likes en el momento de la consulta); no hay benchmarks publicados, lo que dificulta justificar su eleccion frente a alternativas mas establecidas. La version cuantizada es una conversion de terceros (mradermacher), no oficial del autor original.
- Las cuantizaciones Q2_K y Q3_K_M pueden degradar notablemente la calidad en un modelo de razonamiento; se recomienda Q4_K_M o superior para uso real.

## Enlaces

- Repositorio GGUF: https://huggingface.co/mradermacher/K2-Horizon-0.9B-GGUF
- Modelo base: https://huggingface.co/IFM/K2-Horizon-0.9B
- Variante i1 (imatrix): https://huggingface.co/mradermacher/K2-Horizon-0.9B-i1-GGUF
- Pagina de descargas del cuantizador: https://hf.tst.eu/model#K2-Horizon-0.9B-GGUF
- Guia de uso de GGUF (referencia de TheBloke): https://huggingface.co/TheBloke/KafkaLM-70B-German-V0.1-GGUF
- Grafica comparativa de cuantizaciones: https://www.nethype.de/huggingface_embed/quantpplgraph.png
- Notas sobre cuantizacion de Artefact2: https://gist.github.com/Artefact2/b5f810600771265fc1e39442288e8ec9
- Preguntas frecuentes y solicitudes del cuantizador: https://huggingface.co/mradermacher/model_requests
