# mradermacher/Kosei-5-E4B-i1-GGUF

## Resumen

Kosei-5-E4B-i1-GGUF es la version cuantizada en formato GGUF del modelo Kosei-5-E4B, desarrollado por K-Ai-Official y cuantizado por mradermacher. Se trata de un modelo multimodal (vision) de tipo Mixture of Experts (MoE) con aproximadamente 4.000 millones de parametros activos, disenado para tareas multilingues (indonesio, ingles y japones) con soporte especifico para tool use y function calling. El modelo base fue ajustado mediante QLoRA sobre una arquitectura derivada de Gemma 4.

La relevancia de esta publicacion radica en que ofrece cuantizaciones GGUF con imatrix (metodo i1) que permiten ejecutar el modelo en hardware de consumo, desde 3,4 GB en IQ1_S hasta 6,3 GB en Q6_K, manteniendo un equilibrio entre calidad y requisitos de memoria. El repositorio incluye mas de 20 variantes de cuantizacion, lo que facilita el despliegue en entornos con recursos limitados mediante llama.cpp u Ollama.

La licencia Apache 2.0 y el soporte para tres idiomas (indonesio, ingles y japones) lo convierten en una opcion interesante para aplicaciones en el sudeste asiatico y Japon, donde los modelos multilingues de este tamano con capacidades de tool calling son relativamente escasos.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Mixture of Experts (MoE) derivada de Gemma 4 |
| Parametros totales | no disponible |
| Parametros activos | aproximadamente 4.000 millones (segun nomenclatura E4B) |
| Longitud de contexto | no disponible |
| Tipos de cuantizacion | IQ1_S, IQ1_M, IQ2_XXS, IQ2_XS, IQ2_S, IQ2_M, IQ3_XXS, Q2_K_S, Q2_K, IQ3_XS, Q3_K_S, IQ3_S, IQ3_M, Q3_K_M, Q3_K_L, IQ4_XS, IQ4_NL, Q4_0, Q4_K_S, Q4_K_M, Q4_1, Q5_K_S, Q5_K_M, Q6_K (cuantizacion i1/imatrix) |
| Idiomas soportados | indonesio (id), ingles (en), japones (ja) |
| Licencia | Apache 2.0 |
| Formato de pesos | GGUF (cuantizaciones i1 con imatrix) |

## Arquitectura y entrenamiento

El modelo base Kosei-5-E4B emplea una arquitectura Mixture of Experts derivada de Gemma 4, con aproximadamente 4.000 millones de parametros activos por token. El ajuste se realizo mediante QLoRA (cuantizacion de bajo rango) sobre el modelo base, lo que permite un entrenamiento eficiente en memoria. La model card indica que el modelo es multimodal (vision), aunque los ficheros mmproj se encuentran en el repositorio estatico separado (Kosei-5-E4B-GGUF), no en este repositorio de cuantizaciones i1.

El entrenamiento utilizo un conjunto de datos diverso que incluye CohereLabs/aya_dataset (multilingue), google-research-datasets/tydiqa (QA multilingue), openai/gsm8k (matematicas), EleutherAI/hendrycks_math (matematicas avanzadas), google-research-datasets/mbpp (programacion), nvidia/OpenCodeInstruct (codigo), allenai/ai2_arc (razonamiento cientifico), CohereLabs/Global-MMLU (conocimiento multilingue), cl-nagoya/auto-wiki-qa (QA en japones) y K-Ai-Official/Kosei-5-SFT (datos de ajuste supervisado propios). No se especifica el numero total de tokens de entrenamiento ni si se aplicaron tecnicas de RLHF o DPO.

La cuantizacion i1 utiliza un fichero imatrix (matriz de importancia) para ponderar la cuantizacion de los pesos, lo que mejora la calidad respecto a cuantizaciones estaticas del mismo tamano. El repositorio incluye el fichero imatrix.gguf (0,1 GB) para que los usuarios puedan generar sus propias cuantizaciones.

## Capacidades

- Generacion de texto en indonesio, ingles y japones.
- Razonamiento matematico y resolucion de problemas (entrenado con GSM8K y Hendrycks MATH).
- Generacion de codigo y programacion (entrenado con MBPP y OpenCodeInstruct).
- Capacidades de vision (modelo multimodal, aunque los ficheros mmproj estan en el repositorio estatico).
- Soporte de tool calling y function calling (etiqueta explicita "tool-use" en los tags).
- Razonamiento multi-paso y uso en agentes (implicito por el entrenamiento en tareas de QA y matematicas).
- Capacidades multilingues limitadas a los tres idiomas indicados.
- Modo conversacional (etiqueta "conversational" en los tags).

## Casos de uso

- Atencion al cliente en indonesio y japones: el modelo puede gestionar conversaciones multi-turno en los tres idiomas soportados, con capacidad de tool calling para consultar bases de datos o sistemas de ticketing. Su tamano reducido (3,4-6,3 GB en GGUF) permite desplegarlo en servidores modestos.
- Generacion de codigo en pipelines de CI/CD: gracias al entrenamiento con OpenCodeInstruct y MBPP, puede integrarse en herramientas de revision de codigo o generacion de tests, con function calling para invocar APIs de build.
- Asistentes de documentacion tecnica multilingue: para empresas con presencia en Indonesia y Japon, el modelo puede responder preguntas sobre documentacion interna en el idioma del usuario, aprovechando su entrenamiento en tydiqa y auto-wiki-qa.
- Tutoria matematica automatizada: el entrenamiento en GSM8K y Hendrycks MATH permite resolver problemas paso a paso, util en plataformas educativas para estudiantes de habla indonesia o japonesa.
- Procesamiento de imagenes con descripcion textual: al ser un modelo de vision, puede analizar capturas de pantalla o documentos escaneados y generar descripciones o extraer informacion en los idiomas soportados (requiere el fichero mmproj del repositorio estatico).
- Agentes autonomos de bajo coste: con 4.000 millones de parametros activos y cuantizacion Q4_K_M (5,4 GB), puede ejecutarse en una GPU de consumo como RTX 3060 de 12 GB, sirviendo como agente para tareas de automatizacion con tool calling en entornos de desarrollo.
- Clasificacion y extraccion de informacion multilingue: para procesar formularios o correos en indonesio, ingles y japones, generando resumenes o extrayendo entidades mediante prompts estructurados.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible.

## Requisitos de hardware

- VRAM estimada para inferencia: entre 3,4 GB (IQ1_S) y 6,3 GB (Q6_K) solo para los pesos. Para una ventana de contexto moderada (4K-8K tokens), anadir aproximadamente 1-2 GB adicionales de KV cache.
- GPU recomendadas: RTX 3060 12 GB, RTX 4060 Ti 16 GB, RTX 4070 12 GB o superiores para cuantizaciones Q4_K_M y Q5_K_M. Para cuantizaciones Q6_K, se recomienda al menos 8 GB de VRAM.
- Cabe en GPU de consumo: si, en tarjetas con 6 GB o mas para cuantizaciones Q3_K_M o Q4_K_S; en tarjetas de 4 GB solo con cuantizaciones IQ2 o IQ3.
- Opciones de despliegue: llama.cpp, Ollama, LM Studio, text-generation-webui, y cualquier runtime compatible con GGUF. El repositorio indica compatibilidad con endpoints (etiqueta "endpoints_compatible").
- Latencia y throughput estimados: no disponible. Dependera de la GPU, la cuantizacion y la longitud de contexto. Con 4.000 millones de parametros activos, se espera un throughput moderado-alto en GPU de consumo, pero no hay datos medidos en la informacion proporcionada.

## Comparativa con modelos similares

| Modelo | Parametros activos | Contexto | Idiomas | Licencia | Formato |
|---|---|---|---|---|---|
| Kosei-5-E4B-i1-GGUF | ~4.000 M (MoE) | no disponible | id, en, ja | Apache 2.0 | GGUF |
| Gemma 2 2B | 2.000 M (denso) | 8K | en (principalmente) | Gemma License | GGUF, safetensors |
| Qwen2.5 3B | 3.000 M (denso) | 32K | multilingue (29+) | Apache 2.0 | GGUF, safetensors |
| Phi-3 Mini | 3.800 M (denso) | 4K-128K | en (principalmente) | MIT | GGUF, safetensors |

Nota: la comparativa se basa en caracteristicas generales de modelos de tamano similar; no se dispone de datos de rendimiento comparativo en la informacion proporcionada. Kosei-5-E4B destaca por su soporte nativo de indonesio y japones, su arquitectura MoE (que reduce parametros activos) y su licencia Apache 2.0 permisiva, frente a Gemma 2 2B que tiene una licencia mas restrictiva y menor soporte multilingue.

## Limitaciones y advertencias

- Sesgos conocidos: no se documentan sesgos especificos en la informacion disponible. Al entrenarse con datasets como Global-MMLU y aya_dataset, puede heredar sesgos culturales de esos corpus.
- Riesgo de alucinacion: como cualquier modelo de lenguaje de 4.000 millones de parametros activos, presenta riesgo de alucinacion, especialmente en tareas de conocimiento factual fuera de los dominios de entrenamiento.
- Limitaciones de contexto o idioma: solo soporta indonesio, ingles y japones. No se especifica la longitud de contexto, lo que supone un riesgo para aplicaciones que requieran ventanas largas.
- Restricciones de licencia: Apache 2.0 permite uso comercial sin restricciones significativas, pero se recomienda revisar los terminos de los datasets de entrenamiento (algunos como aya_dataset o Global-MMLU pueden tener condiciones adicionales).
- Caveats para produccion: el modelo es una cuantizacion GGUF de un modelo base ajustado con QLoRA; las cuantizaciones de baja precision (IQ1, IQ2) degradan notablemente la calidad. Para produccion se recomienda Q4_K_M o superior. Los ficheros mmproj para vision no estan en este repositorio, sino en el estatico. El recuento de parametros no esta verificado y no debe inferirse el tamano de pesos a partir de el.
- El modelo tiene 0 descargas y 1 like en el momento de la consulta, lo que indica que es una publicacion reciente y poco validada por la comunidad.

## Enlaces

- Repositorio Hugging Face: https://huggingface.co/mradermacher/Kosei-5-E4B-i1-GGUF
- Modelo base: https://huggingface.co/K-Ai-Official/Kosei-5-E4B
- Repositorio de cuantizaciones estaticas: https://huggingface.co/mradermacher/Kosei-5-E4B-GGUF
- Pagina de resumen del modelo: https://hf.tst.eu/model#Kosei-5-E4B-i1-GGUF
- Guia de uso de GGUF (TheBloke): https://huggingface.co/TheBloke/KafkaLM-70B-German-V0.1-GGUF
- Grafica comparativa de cuantizaciones (ikawrakow): https://www.nethype.de/huggingface_embed/quantpplgraph.png
- Notas sobre cuantizacion (Artefact2): https://gist.github.com/Artefact2/b5f810600771265fc1e39442288e8ec9
- FAQ y solicitudes de modelos: https://huggingface.co/mradermacher/model_requests
- Empresa de mradermacher: https://www.nethype.de/
