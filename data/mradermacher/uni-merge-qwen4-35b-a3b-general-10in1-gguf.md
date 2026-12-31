# mradermacher/Uni-Merge-Qwen4-35B-A3B-General-10in1-GGUF

## Resumen

Uni-Merge-Qwen4-35B-A3B-General-10in1-GGUF es la version cuantizada en formato GGUF del modelo inclusionAI/Uni-Merge-Qwen4-35B-A3B-General-10in1, un MoE disperso de la familia Qwen4 (etiquetado 35B-A3B) obtenido mediante tecnicas de fusion de modelos ("Uni-Merge", "CalibFlow") que combina diez especializaciones en un unico checkpoint generalista. La cuantizacion la publica mradermacher, un autor habitual de conversiones GGUF para inferencia local con llama.cpp y derivados.

El modelo cubre un rango amplio de tareas: codigo, matematicas, razonamiento, agentes, uso de herramientas (tool use), interfaces graficas (GUI), seguridad y video, ademas de capacidades multimodales (LLM/MLLM/VLM) segun las etiquetas del repositorio. Su interes practico radica en que, al ser un MoE disperso con solo una fraccion de parametros activos por token (denominacion A3B), ofrece un coste de inferencia propio de un modelo mucho menor que sus 56.376.690.560 parametros totales registrados en los metadatos del Hub.

Publicado el 28 de diciembre de 2026 y actualizado el 29 de diciembre de 2026, acumula 9195 descargas en el Hub. La licencia es Apache 2.0 y el repo ocupa 413,0 GB por incluir todos los niveles de cuantizacion simultaneamente.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer con MoE disperso (familia Qwen4 MoE, tag `qwen4_moe`); capacidades multimodales segun tags |
| Parametros totales | 56.376.690.560 (metadatos del Hub); etiquetado nominal 35B en el nombre del modelo |
| Parametros activos | 3B (denominacion A3B; no se detalla el ratio exacto de activacion) |
| Longitud de contexto | no disponible |
| Tipos de cuantizacion | Q2_K, Q3_K_S, Q3_K_M, Q3_K_L, IQ4_XS, Q4_K_S, Q4_K_M, Q5_K_S, Q5_K_M, Q6_K, Q8_0; mmproj en Q8_0 y f16; versiones i1 (imatrix) en repo separado |
| Idiomas soportados | Ingles, chino y multilingue (segun tags del modelo base); no se detalla la lista completa |
| Licencia | Apache 2.0 |
| Formato de pesos | GGUF (con fichero mmproj para el componente multimodal); el modelo base en safetensors |

## Arquitectura y entrenamiento

Se trata de un modelo de mezcla de expertos (MoE) disperso de la familia Qwen4, con 56.376.690.560 parametros totales en los metadatos del repositorio y una denominacion comercial de 35B-A3B (3B parametros activos por token). El nombre "Uni-Merge" y las etiquetas `model-merging`, `uni-merge`, `unimerge` y `calibflow` indican que el checkpoint base se construyo fusionando pesos procedentes de diez variantes especializadas ("General-10in1") en lugar de entrenar desde cero, con una metodologia de calibracion denominada CalibFlow y un componente de "harness-adapter" asociado al paper arXiv:2612.38977.

No se dispone en la informacion proporcionada de datos de entrenamiento: no consta el numero de tokens, la composicion del dataset, la existencia de RLHF/DPO ni detalles sobre innovaciones tecnicas como decodificacion especulativa o atencion lineal. El modelo base incluye un componente multimodal (ficheros `mmproj`), coherente con las etiquetas de vision y video del repositorio. Esta ficha describe la cuantizacion GGUF realizada por mradermacher, que no introduce cambios de arquitectura respecto al modelo original, solo cuantizacion estatica de los tensores de salida.

## Capacidades

- Generacion de texto conversacional y razonamiento multi-paso.
- Programacion y desarrollo de software (tag `coding`).
- Matematicas (tag `math`).
- Uso de herramientas y function calling (tag `tool-use`).
- Operacion en entornos de agente y automatizacion de tareas (tag `agent`).
- Interaccion con interfaces graficas (tag `gui`).
- Capacidades multimodales: vision e imagen (tags `multimodal`, `vlm`, `mllm`), con fichero `mmproj` para el proyector visual.
- Procesamiento de video (tag `video`).
- Tareas de seguridad (tag `security`).
- Multilingue, con soporte declarado de ingles y chino.
- Compatible con endpoints del Hub (`endpoints_compatible`).
- Sesgo de pensamiento (modo "thinking"): no disponible como dato explicito en la informacion proporcionada.

## Casos de uso

- Asistente de codigo en desarrollo local: al estar cuantizado en GGUF, puede ejecutarse con llama.cpp u Ollama en estaciones de trabajo sin GPU de datacenter, ofreciendo generacion y revision de codigo con un coste de computo cercano al de un modelo de 3B activos.
- Automatizacion de agentes con tool calling: el soporte declarado de tool use y agentes permite integrarlo en orquestadores que invoquen APIs, bases de datos o sistemas internos en flujos de varios pasos.
- Copiloto de analisis matematico e informes tecnicos: la combinacion de capacidades de razonamiento y matematicas lo hace adecuado para resolver problemas cuantitativos y generar explicaciones paso a paso en entornos corporativos.
- Automatizacion de tareas sobre interfaz grafica: la etiqueta `gui` sugiere entrenamiento o fusion orientada a control de aplicaciones, util para agentes de testing de UI o automatizacion de escritorio.
- Analisis de imagenes y video en tope de linea: con los ficheros `mmproj` puede describir, clasificar y resumir contenido audiovisual, por ejemplo para revision de material audiovisual en procesos editoriales o de moderacion.
- Despliegue en entornos con requisitos de licencia permisiva: la licencia Apache 2.0 facilita su incorporacion en productos comerciales internos y externos sin obligaciones de copyleft.
- Asistencia multilingue en chino e ingles: util en atencion al cliente o traducion tecnica entre ambos idiomas, aunque no se detalla la cobertura de otros idiomas.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible. La model card de la cuantizacion no incluye tablas de MMLU, HumanEval, GSM8K ni comparativas numericas con modelos similares.

## Requisitos de hardware

- VRAM estimada segun cuantizacion del fichero (solo pesos, sin cache KV ni overhead):
  - Q2_K: 25,7 GB
  - Q3_K_S: 27,9 GB; Q3_K_M: 29,6 GB; Q3_K_L: 31,0 GB
  - IQ4_XS: 31,8 GB
  - Q4_K_S: 35,3 GB; Q4_K_M: 36,7 GB (recomendados por el autor como rapidos)
  - Q5_K_S: 40,8 GB; Q5_K_M: 41,6 GB
  - Q6_K: 51,8 GB
  - Q8_0: 60,4 GB
  - Proyector multimodal mmproj: 0,7 GB (Q8_0) o 1,0 GB (f16)
- Con la cache KV y el overhead de llama.cpp, la VRAM real suele ser entre un 10 y un 30 % superior al tamano del fichero, especialmente con contextos largos.
- GPUs recomendadas: los niveles Q4_K_M y Q5_K_M encajan en A100 80GB, H100 80GB o dos RTX 4090 (24 GB cada una, repartiendo pesos). El Q2_K o Q3_K_S podrian caber en una RTX 5090 o RTX 4090 de 32 GB o 24 GB solo con presion fuerte de memoria y contexto corto, no recomendado.
- No cabe holgadamente en GPU de consumo de 24 GB en cuantizaciones superiores a Q3: el minimo funcional en una RTX 4090 es Q2_K o Q3_K_S con contexto reducido y parte en CPU, lo que degrada el rendimiento.
- Opciones de despliegue: llama.cpp, Ollama, LM Studio, KoboldCpp y servidores compatibles GGUF (por ejemplo vLLM con soporte experimental de GGUF, aunque el autor solo documenta uso generico de llama.cpp). El modelo base en safetensors es compatible con transformers y vLLM.
- Latencia y throughput: no disponibles. Al ser un MoE con 3B parametros activos, se espera un throughput alto respecto a modelos densos del mismo tamano, pero no hay mediciones publicadas en la informacion proporcionada.
- Existe una variante con imatrix (`mradermacher/Uni-Merge-Qwen4-35B-A3B-General-10in1-i1-GGUF`) que suele ofrecer menor perplexidad a igual tamano.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Licencia | Formato | Notas |
|---|---|---|---|---|---|
| Uni-Merge-Qwen4-35B-A3B-General-10in1-GGUF | 56,4B totales / 3B activos | no disponible | Apache 2.0 | GGUF | Fusion "10in1" multimodal con tags de video, GUI y seguridad |
| inclusionAI/Uni-Merge-Qwen4-35B-A3B-General-10in1 | 56,4B totales / 3B activos | no disponible | Apache 2.0 | safetensors | Modelo base, sin cuantizar; misma arquitectura |
| Uni-Merge-Qwen4-35B-A3B-General-10in1-i1-GGUF (mradermacher) | idem | no disponible | Apache 2.0 | GGUF (imatrix) | Variante con cuantizacion imatrix, mejor calidad a igual tamano |

No se dispone de datos de rendimiento numerico ni de otros modelos comparables dentro de la misma categoria en la informacion proporcionada para establecer una comparativa de calidad.

## Limitaciones y advertencias

- Riesgo de alucinacion estandar en modelos generativos; no se han publicado evaluaciones de fidelidad especificas.
- Al ser una fusion de diez modelos especializados, es posible que exista interferencia entre dominios y que el rendimiento en alguna tarea concreta quede por debajo del del modelo especializado original; no hay datos publicados que lo cuantifiquen.
- No se especifica la longitud de contexto soportada; usar contextos largos puede aumentar de forma significativa la VRAM necesaria por encima de la del fichero.
- El soporte multilingue declarado se limita a ingles y chino; el rendimiento en otros idiomas no esta garantizado.
- Las cuantizaciones Q2_K y Q3_K_M tienen degradacion conocida de calidad (la propia model card marca Q3_K_M como "lower quality"). Para produccion se recomienda Q4_K_M o superior.
- Requisito de VRAM alto (entre 26 y 61 GB segun cuantizacion) para un modelo que nominalmente se presenta como 35B-A3B; el consumidor con una unica GPU de 24 GB solo puede ejecutar cuantizaciones bajas o parcialmente en CPU.
- Las capacidades multimodales requieren cargar el fichero `mmproj` adicional; sin el, el modelo se comporta como LLM de texto.
- La licencia Apache 2.0 permite uso comercial, pero los modelos base subyacentes fusionados pueden tener condiciones adicionales no detalladas en la informacion disponible; conviene revisar la licencia del modelo base antes de desplegar en produccion.
- La informacion sobre el paper arxiv:2612.38977 y la metodologia Uni-Merge/CalibFlow no se detalla en la model card; los detalles de la fusion deben consultarse en el paper.

## Enlaces

- Repositorio GGUF: https://huggingface.co/mradermacher/Uni-Merge-Qwen4-35B-A3B-General-10in1-GGUF
- Repositorio i1 (imatrix): https://huggingface.co/mradermacher/Uni-Merge-Qwen4-35B-A3B-General-10in1-i1-GGUF
- Modelo base: https://huggingface.co/inclusionAI/Uni-Merge-Qwen4-35B-A3B-General-10in1
- Listado de descargas y resumen: https://hf.tst.eu/model#Uni-Merge-Qwen4-35B-A3B-General-10in1-GGUF
- Guia de uso de GGUF (referencia): https://huggingface.co/TheBloke/KafkaLM-70B-German-V0.1-GGUF
- Solicitudes de cuantizacion: https://huggingface.co/mradermacher/model_requests
- Grafica de calidad de cuantizaciones (ikawrakow): https://www.nethype.de/huggingface_embed/quantpplgraph.png
- Analisis de Artefact2 sobre cuantizaciones: https://gist.github.com/Artefact2/b5f810600771265fc1e39442288e8ec9
- Paper citado en tags: arXiv:2612.38977 (no se ha verificado el enlace directo en la busqueda web)
- Empresa responsable de la cuantizacion: https://www.nethype.de/
