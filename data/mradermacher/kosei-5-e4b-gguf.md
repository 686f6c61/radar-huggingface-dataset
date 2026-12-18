# mradermacher/Kosei-5-E4B-GGUF

## Resumen

Kosei-5-E4B es un modelo de lenguaje multilingue desarrollado por K-Ai-Official, publicado originalmente en Hugging Face y cuantizado a formato GGUF por mradermacher para su uso en entornos de inferencia local. El modelo esta orientado a tareas de generacion de texto, razonamiento, uso de herramientas (tool use) y comprension multilingue, con soporte para indonesio, ingles y japones. La nomenclatura "E4B" y los tags del repositorio (gemma4, qlora) sugieren una arquitectura derivada de la familia Gemma con aproximadamente 4.000 millones de parametros efectivos, aunque no se dispone de confirmacion detallada en la informacion proporcionada.

La relevancia de esta ficha radica en que se trata de una cuantizacion GGUF lista para usar con llama.cpp, Ollama y otros motores compatibles, lo que facilita el despliegue en hardware de consumo. El modelo base fue entrenado mediante QLoRA y ajustado con instrucciones (SFT) sobre un conjunto diverso de datasets que incluyen GSM8K, Hendrycks MATH, MBPP, OpenCodeInstruct, Global-MMLU y Aya, entre otros, lo que indica un enfasis en razonamiento matematico, generacion de codigo y capacidades multilingues.

Al estar publicado bajo licencia Apache 2.0, el modelo permite uso comercial sin restricciones significativas, lo que lo convierte en una opcion atractiva para proyectos que requieren un modelo compacto, multilingue y desplegable en local.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer derivada de Gemma (tag "gemma4"), ajustada con QLoRA |
| Parametros totales | no disponible (la nomenclatura "E4B" sugiere ~4.000 millones efectivos, sin confirmar) |
| Parametros activos | no disponible |
| Longitud de contexto | no disponible |
| Tipos de cuantizacion | Q2_K, Q3_K_S, Q3_K_M, Q3_K_L, Q4_K_S, Q4_K_M, Q5_K_S, Q5_K_M, Q6_K, Q8_0, f16, IQ4_XS, mmproj-Q8_0, mmproj-f16 |
| Idiomas soportados | indonesio (id), ingles (en), japones (ja) |
| Licencia | Apache 2.0 |
| Formato de pesos | GGUF (cuantizacion estatica de K-Ai-Official/Kosei-5-E4B) |

## Arquitectura y entrenamiento

El modelo base Kosei-5-E4B pertenece a la familia Kosei-5 desarrollada por K-Ai-Official. Los tags del repositorio indican que la arquitectura esta basada en Gemma (tag "gemma4") y que el ajuste se realizo mediante QLoRA, una tecnica de fine-tuning eficiente en parametros que congela los pesos originales e introduce adaptadores de bajo rango. No se dispone de informacion detallada sobre el numero total de parametros, la longitud de contexto nativa ni la composicion exacta del dataset de preentrenamiento.

El ajuste supervisado (SFT) se realizo sobre una mezcla de datasets que incluye CohereLabs/aya_dataset (multilingue), google-research-datasets/tydiqa (question answering multilingue), openai/gsm8k (matematicas), EleutherAI/hendrycks_math (matematicas avanzadas), google-research-datasets/mbpp (programacion), nvidia/OpenCodeInstruct (generacion de codigo), allenai/ai2_arc (razonamiento cientifico), CohereLabs/Global-MMLU (conocimiento multilingue), cl-nagoya/auto-wiki-qa (QA en japones) y K-Ai-Official/Kosei-5-SFT (dataset propio de instrucciones). Esta combinacion sugiere un entrenamiento orientado a razonamiento, codigo y capacidades multilingues con enfasis en indonesio, ingles y japones. No se menciona el uso de RLHF o DPO en la informacion disponible.

La cuantizacion GGUF proporcionada por mradermacher es estatica (no se han generado cuantizaciones ponderadas/imatrix por el momento, segun indica la model card). Se incluyen tambien ficheros mmproj (multi-modal supplement) en precision Q8_0 y f16, lo que indica que el modelo base podria tener capacidades multimodales, aunque no se detallan en la informacion disponible.

## Capacidades

- Generacion de texto y conversacion multi-turno (tag "conversational").
- Razonamiento matematico y resolucion de problemas, evidenciado por el entrenamiento con GSM8K y Hendrycks MATH.
- Generacion y compresion de codigo, con entrenamiento sobre MBPP y OpenCodeInstruct.
- Uso de herramientas (tool calling / function calling), indicado por el tag "tool-use".
- Capacidades multilingues en indonesio, ingles y japones, con datasets especificos para cada idioma (Aya, TyDiQA, auto-wiki-qa).
- Razonamiento cientifico y conocimiento general, con entrenamiento sobre AI2-ARC y Global-MMLU.
- Posible soporte multimodal (los ficheros mmproj sugieren capacidad de vision), aunque no se detalla en la informacion disponible.
- Compatibilidad con endpoints de Hugging Face (tag "endpoints_compatible").

## Casos de uso

- Atencion al cliente multilingue en Indonesia, Japon o paises de habla inglesa: el modelo puede gestionar conversaciones multi-turno en los tres idiomas soportados, lo que permite desplegar un unico modelo para mercados diversos sin necesidad de multiples instancias.
- Generacion de codigo en pipelines de desarrollo: el entrenamiento sobre MBPP y OpenCodeInstruct lo hace adecuado para autocompletado de codigo, generacion de funciones y asistencia en entornos de CI/CD mediante tool calling.
- Asistencia educativa en matematicas: el entrenamiento con GSM8K y Hendrycks MATH permite usar el modelo como tutor de problemas matematicos de nivel escolar y preuniversitario, con explicaciones paso a paso.
- Procesamiento de documentos y QA en japones: el dataset auto-wiki-qa sugiere capacidad para responder preguntas sobre contenido enciclopedico en japones, util para sistemas de busqueda interna o bases de conocimiento.
- Agentes autonomos con uso de herramientas: el tag "tool-use" indica soporte para function calling, lo que permite integrar el modelo en flujos agenticos que invocan APIs, bases de datos o servicios externos.
- Despliegue en local para privacidad de datos: al estar disponible en GGUF y con cuantizaciones desde 4,5 GB (Q2_K) hasta 8,1 GB (Q8_0), puede ejecutarse en estaciones de trabajo sin conexion, ideal para sectores con requisitos de soberania de datos.
- Prototipado rapido en investigacion: la licencia Apache 2.0 y el formato GGUF facilitan experimentos academicos con llama.cpp u Ollama sin costes de licencia ni infraestructura cloud.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible.

## Requisitos de hardware

- VRAM estimada para inferencia segun cuantizacion (tamanos de fichero de la model card):
  - Q2_K: 4,5 GB.
  - Q3_K_S: 4,8 GB; Q3_K_M: 5,0 GB; Q3_K_L: 5,1 GB.
  - Q4_K_S: 5,3 GB; Q4_K_M: 5,4 GB (recomendadas para equilibrio calidad/velocidad).
  - Q5_K_S y Q5_K_M: no se indica tamano exacto en la tabla, pero estarian entre 5,4 y 6,3 GB.
  - Q6_K: 6,3 GB.
  - Q8_0: 8,1 GB.
  - f16: 15,1 GB.
  - mmproj-Q8_0: 0,7 GB; mmproj-f16: 1,1 GB (complemento multimodal).
- GPU recomendadas: no se especifican en la informacion disponible. Por el tamano de las cuantizaciones, cabria esperar que Q4_K_M (5,4 GB) se ejecute en GPUs consumer con 8 GB o mas de VRAM (RTX 3060 Ti, RTX 4060, RTX 4070), y las cuantizaciones Q8_0 o f16 en GPUs de 12-16 GB o superiores (RTX 4080, RTX 4090, A100, H100).
- Cabe en GPU consumer: si, en cuantizaciones Q4_K_M o inferiores con GPUs de 8 GB o mas. La cuantizacion f16 (15,1 GB) requiere GPUs de 16 GB o mas.
- Opciones de despliegue: llama.cpp, Ollama, y cualquier motor compatible con GGUF (por ejemplo, llama-cpp-python). El tag "endpoints_compatible" sugiere compatibilidad con los endpoints de Hugging Face.
- Latencia y throughput estimados: no disponible.

## Comparativa con modelos similares

No se dispone de datos de benchmarks ni de especificaciones detalladas del modelo base en la informacion proporcionada, por lo que no es posible realizar una comparativa cuantitativa fiable con alternativas de la misma categoria (modelos multilingues de ~4B parametros como Qwen2.5-3B, Gemma-2-2B o Phi-3-mini). Se indica "no disponible".

## Limitaciones y advertencias

- Sesgos conocidos: no se detallan en la informacion disponible. Al estar entrenado sobre datasets como Global-MMLU y Aya, podria heredar sesgos presentes en dichos corpus.
- Riesgo de alucinacion: no se han publicado evaluaciones de fidelidad ni tasas de alucinacion. Como todo modelo de ~4B parametros, el riesgo de alucinacion es relevante en tareas factuales y de razonamiento complejo.
- Limitaciones de contexto o idioma: la longitud de contexto no esta documentada. El soporte multilingue se limita a indonesio, ingles y japones; no se garantiza un rendimiento adecuado en castellano u otros idiomas.
- Restricciones de licencia: Apache 2.0 permite uso comercial, modificacion y redistribucion, con obligacion de incluir el aviso de licencia y la atribucion correspondiente.
- Caveats para produccion: las cuantizaciones son estaticas (no ponderadas/imatrix), lo que puede implicar una perdida de calidad algo mayor que las cuantizaciones ponderadas en tamanos pequenos (Q2_K, Q3_K). La cuantizacion Q2_K (4,5 GB) puede degradar notablemente el rendimiento; se recomienda Q4_K_M o superior para produccion. No se dispone de informacion sobre el contexto maximo soportado ni sobre el rendimiento real en tareas de tool calling.
- El modelo base es K-Ai-Official/Kosei-5-E4B; esta ficha describe la cuantizacion GGUF de mradermacher, por lo que cualquier limitacion del modelo base aplica igualmente.

## Enlaces

- Repositorio GGUF: https://huggingface.co/mradermacher/Kosei-5-E4B-GGUF
- Modelo base: https://huggingface.co/K-Ai-Official/Kosei-5-E4B
- Pagina de descargas y vision general: https://hf.tst.eu/model#Kosei-5-E4B-GGUF
- Guia de uso de GGUF (referencia de TheBloke): https://huggingface.co/TheBloke/KafkaLM-70B-German-V0.1-GGUF
- Grafica comparativa de cuantizaciones (ikawrakow): https://www.nethype.de/huggingface_embed/quantpplgraph.png
- Notas sobre cuantizaciones (Artefact2): https://gist.github.com/Artefact2/b5f810600771265fc1e39442288e8ec9
- FAQ y solicitudes de cuantizacion: https://huggingface.co/mradermacher/model_requests
