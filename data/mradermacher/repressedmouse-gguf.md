# mradermacher/RepressedMouse-GGUF

## Resumen

RepressedMouse-GGUF es la version cuantizada en formato GGUF del modelo RepressedMouse, desarrollado originalmente por el usuario Eas00000n y convertida por mradermacher. Se trata de un modelo multimodal de vision y lenguaje (VLM) basado en la familia Gemma 4, con 11.907.350.576 parametros de pesos completos y orientado a conversaciones con persona, con especial atencion al chino y al ingles.

El modelo esta etiquetado con los descriptores "persona", "chinese" y "anime", lo que sugiere un ajuste fino orientado a mantener un personaje concreto en conversaciones multi-turno, probablemente en el ambito del contenido relacionado con anime. Su publicacion como GGUF permite ejecutarlo en llama.cpp y en herramientas compatibles, algo relevante para desarrolladores que quieran desplegar un VLM de ~12.000 millones de parametros en hardware local.

La cuantizacion se publico el 24 de diciembre de 2026 y acumula 3.406 descargas, con una licencia Apache 2.0 que facilita el uso comercial. La disponibilidad de cuantizaciones desde Q2_K (4,9 GB) hasta Q8_0 (12,8 GB), ademas de los ficheros mmproj para la parte multimodal, lo convierte en una opcion practica para equipos con GPU de consumo.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer multimodal (VLM) basado en Gemma 4 |
| Parametros totales | 11.907.350.576 |
| Parametros activos | no disponible (no se indica que sea MoE) |
| Longitud de contexto | no disponible |
| Tipos de cuantizacion | Q2_K, Q3_K_S, Q3_K_M, Q3_K_L, IQ4_XS, Q4_K_S, Q4_K_M, Q5_K_S, Q5_K_M, Q6_K, Q8_0, mmproj-f16, mmproj-Q8_0 |
| Idiomas soportados | Chino (zh) e ingles (en) |
| Licencia | Apache 2.0 |
| Formato de pesos | GGUF (cuantizaciones de llama.cpp); modelo base en formato transformers/safetensors |

## Arquitectura y entrenamiento

La model card no aporta detalles sobre la arquitectura interna ni sobre el proceso de entrenamiento. Los metadatos indican que el modelo base es Eas00000n/RepressedMouse y que este se apoya en Gemma 4, con etiquetas que lo identifican como multimodal, VLM y "conversational". La cuantizacion se realizo con la herramienta de mradermacher en su version 2 de cuantizacion, con conversion desde el formato Hugging Face de transformers a GGUF.

No se indica el numero de tokens de entrenamiento, la composicion del dataset, ni si se emplearon tecnicas como RLHF, DPO, ajuste fino supervisado o aprendizaje basado en preferencias. Tampoco se documenta informacion sobre la parte de vision: no se especifica el tipo de encoder de imagenes ni la resolucion soportada. Existen cuantizaciones ponderadas por importancia (imatrix) en el repositorio companion RepressedMouse-i1-GGUF, lo que indica que el autor de las cuantizaciones apoyo el flujo con calculo de matriz de importancia para mejorar la calidad en bits bajos.

## Capacidades

- Generacion de texto en chino e ingles.
- Capacidades multimodales de vision y lenguaje (etiqueta VLM): procesamiento de imagenes junto con texto, con soporte de proyector multimodal mediante los ficheros mmproj.
- Conversacion multi-turno con presumiblemente un personaje o persona definido (etiquetas "persona" y "anime").
- Integracion con llama.cpp y herramientas que soporten GGUF.
- Etiquetas en la model card: gemma4, multimodal, vlm, llama.cpp, persona, chinese, anime, zh, en.
- La disponibilidad de cuantizacion de Q2_K a Q8_0 permite ejecutar variantes de mayor o menor calidad segun los recursos.

## Casos de uso

- Chat de personaje local: usar el modelo como asistente conversacional con una personalidad concreta, ejecutado con llama.cpp + mmproj en una GPU de consumo con cuantizacion Q4_K_M (~7,5 GB), adecuado para mantener el personaje a lo largo de conversaciones.
- Aplicaciones de fansubbing o analisis de anime: aprovechar la parte multimodal para describir o interpretar imagenes y responder preguntas en chino o ingles sobre contenido visual, dentro de flujos de procesamiento en lote.
- Asistente de escritura creativa en chino e ingles: el modelo puede generar dialogos, escenas y guiones con un tono o personaje consistente, usado como copiloto en herramientas de escritura local.
- Despliegue en ordenadores sin GPU dedicada o con GPU modestas: la cuantizacion Q2_K o Q3_K_S (4,9-5,6 GB) permite ejecutar el modelo en CPU con memoria RAM suficiente, util para prototipos.
- Evaluacion local de VLM como alternativa a modelos comerciales: comparar respuestas visuales del modelo frente a otros VLM ejecutables con llama.cpp, especialmente en entornos con requisitos de privacidad.
- Integracion en un backend con endpoints compatibles con OpenAI: las etiquetas "endpoints_compatible" indican que puede servirse mediante herramientas como llama.cpp server o servidores GGUF, facilitando el enrutamiento de peticiones desde aplicaciones ya construidas sobre la API de OpenAI.
- Educacion y experimentacion: usar los distintos niveles de cuantizacion para estudiar el impacto de la precision numerica en un VLM de ~12.000 millones de parametros.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible.

## Requisitos de hardware

- VRAM estimada para inferencia segun tamano del fichero GGUF (los pesos deben caber en VRAM o en RAM si se ejecuta en CPU):
  - Q2_K: ~4,9 GB
  - Q3_K_S: ~5,6 GB
  - Q3_K_M: ~6,2 GB
  - Q3_K_L: ~6,7 GB
  - IQ4_XS: ~6,8 GB
  - Q4_K_S: ~7,1 GB
  - Q4_K_M: ~7,5 GB
  - Q5_K_S: ~8,4 GB
  - Q5_K_M: ~8,6 GB
  - Q6_K: ~9,9 GB
  - Q8_0: ~12,8 GB
  - Ficheros mmproj: ~0,2 GB (f16) y ~0,3 GB (Q8_0), necesarios para la parte multimodal.
- GPU recomendadas: para Q8_0 o Q6_K se recomienda una GPU con 16 GB o mas de VRAM (RTX 4080/4090, A100, H100). Para Q4_K_M o Q4_K_S, cabe en GPUs con 8-12 GB (RTX 3060 12 GB, RTX 4070, Apple Silicon con memoria unificada de 16 GB). Para Q2_K o Q3_K_S puede ejecutarse en CPU con RAM suficiente.
- Cabe en GPU de consumo: si, especialmente las cuantizaciones Q2_K a Q4_K_M.
- Opciones de despliegue: llama.cpp (llama-cli, llama-server), Ollama (si se empaqueta el GGUF), y en general cualquier runtime compatible con GGUF. La model card recomienda consultar los README de TheBloke para detalles de uso y concatenacion de archivos multi-parte. No se ha documentado soporte en vLLM o TGI por el momento.
- Latencia y throughput: no disponible.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Multimodal | Licencia | Disponibilidad GGUF |
|---|---|---|---|---|---|
| RepressedMouse-GGUF | ~11.907 millones | no disponible | Si (VLM) | Apache 2.0 | Si (12 cuantizaciones) |
| Gemma 2 / Gemma 3 12B (referencia de la familia) | ~12.000 millones | no disponible en esta ficha | Depende de la version | Gemma license | Si |
| Otros VLM locales de ~12B en GGUF | no disponible | no disponible | Si | variable | variable |

La informacion proporcionada no permite una comparativa cuantitativa con modelos concretos mas alla de la referencia a la familia Gemma 4 y a Gemma 4 en los tags. No hay datos de contexto ni benchmarks para sostener una comparacion de rendimiento.

## Limitaciones y advertencias

- No se documentan sesgos conocidos, pero al tratarse de un ajuste fino orientado a "persona" y "anime" en chino e ingles, es probable que el comportamiento en otros idiomas o fuera de ese dominio sea limitado.
- Riesgo de alucinacion: no se ha evaluado; no hay datos de benchmarks ni de evaluaciones de fiabilidad.
- Solo se declaran los idiomas chino e ingles; no se garantiza un buen rendimiento en castellano.
- No se documenta la longitud de contexto, la resolucion de imagen soportada ni la arquitectura de vision.
- La licencia Apache 2.0 del modelo cuantizado es permisiva para uso comercial, pero habria que verificar la licencia original del modelo base Eas00000n/RepressedMouse y, en su caso, las condiciones de Gemma 4 si se consideran aplicables.
- La model card no describe la calidad de las cuantizaciones mas bajas (Q2_K, Q3_K); en general, las cuantizaciones de 2-3 bits degradan la calidad de forma notable.
- El autor de las cuantizaciones advierte que este es un trabajo personal y que puede haber limitaciones en soporte o mantenimiento.
- La informacion sobre el uso multimodal es escasa; conviene validar el comportamiento con los ficheros mmproj antes de usarlo en produccion.

## Enlaces

- Repositorio Hugging Face: https://huggingface.co/mradermacher/RepressedMouse-GGUF
- Modelo base: https://huggingface.co/Eas00000n/RepressedMouse
- Cuantizaciones imatrix: https://huggingface.co/mradermacher/RepressedMouse-i1-GGUF
- Lista de cuantizaciones (pagina auxiliar): https://hf.tst.eu/model#RepressedMouse-GGUF
- Guia de uso de GGUF (TheBloke): https://huggingface.co/TheBloke/KafkaLM-70B-German-V0.1-GGUF
- Solicitudes de cuantizacion: https://huggingface.co/mradermacher/model_requests
- Grafica de comparacion de cuantizaciones (ikawrakow): https://www.nethype.de/huggingface_embed/quantpplgraph.png
- Notas de Artefact2 sobre cuantizaciones: https://gist.github.com/Artefact2/b5f810600771265fc1e39442288e8ec9
- nethype GmbH (patrocinador): https://www.nethype.de/
- Perfil de nicoboss: https://huggingface.co/nicoboss
