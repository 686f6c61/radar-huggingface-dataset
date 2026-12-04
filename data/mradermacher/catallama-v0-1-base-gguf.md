# mradermacher/CataLlama-v0.1-Base-GGUF

## Resumen

CataLlama-v0.1-Base-GGUF es la version cuantizada en formato GGUF del modelo CataLlama-v0.1-Base, un modelo de lenguaje base especializado en catalan desarrollado por el proyecto catallama. El modelo original parte de una arquitectura Llama 3 (etiquetado como llama-3 en la model card) y ha sido adaptado mediante entrenamiento adicional sobre el dataset Catalan-Raw-Text para reforzar su competencia en catalan, manteniendo el ingles como idioma secundario. Esta publicacion corre a cargo de mradermacher, un conocido creador de cuantizaciones GGUF de la comunidad, que distribuye los pesos en multiples niveles de compresion para facilitar su despliegue en hardware modesto.

El modelo cuenta con 8.030.269.440 parametros totales (aproximadamente 8.000 millones), lo que lo situa en la categoria de modelos de 8B, un tamano muy popular por su equilibrio entre calidad y requisitos de hardware. Al ser un modelo base (no instruct), esta disenado para continuar texto y servir como punto de partida para fine-tuning, no para seguir instrucciones de forma directa. La relevancia actual reside en la escasez de modelos abiertos con entrenamiento especifico en catalan, una lengua con recursos limitados en el ecosistema de IA.

La publicacion en GGUF amplia el acceso: ofrece desde cuantizaciones Q2_K de 3,3 GB hasta f16 de 16,2 GB, permitiendo ejecutar el modelo en GPUs de consumo e incluso en CPU. La licencia es llama3, heredada del modelo base, lo que impone restricciones de uso comercial que conviene revisar antes de adoptarlo en produccion.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer (familia Llama 3, segun etiquetas de la model card) |
| Parametros totales | 8.030.269.440 |
| Parametros activos | no disponible (no es MoE) |
| Longitud de contexto | no disponible |
| Tipos de cuantizacion | Q2_K, Q3_K_S, Q3_K_M, Q3_K_L, IQ4_XS, Q4_K_S, Q4_K_M, Q5_K_S, Q5_K_M, Q6_K, Q8_0, f16 |
| Idiomas soportados | catalan (ca), ingles (en) |
| Licencia | llama3 |
| Formato de pesos | GGUF (cuantizaciones); el modelo base original en safetensors |
| Tamano del repo | 71,8 GB (incluye todas las cuantizaciones) |
| Modelo base | catallama/CataLlama-v0.1-Base |
| Dataset de entrenamiento | catallama/Catalan-Raw-Text |

## Arquitectura y entrenamiento

La informacion disponible no detalla la arquitectura interna mas alla de las etiquetas de la model card, que identifican el modelo como perteneciente a la familia Llama 3. Con 8.030 millones de parametros, encaja en el perfil tipico de un Llama 3 8B, aunque no se confirma explicitamente que sea un fine-tune directo de Meta-Llama-3-8B. El modelo ha sido entrenado o ajustado sobre el dataset Catalan-Raw-Text, un corpus de texto crudo en catalan, lo que sugiere un entrenamiento de tipo continued pretraining orientado a reforzar la competencia linguistica en catalan mas que un ajuste instruccional.

No se dispone de informacion sobre el numero de tokens de entrenamiento, la composicion exacta del dataset, ni si se aplicaron tecnicas de RLHF o DPO. Tampoco se documentan innovaciones tecnicas especificas (atencion lineal, decodificacion especulativa, etc.). Esta publicacion concreta es una cuantizacion estatica realizada por mradermacher; la model card indica que las cuantizaciones ponderadas o con imatrix no estaban disponibles en el momento de la publicacion, y que las cuantizaciones se generaron con el tipo de conversion hf y cuantizacion de tensores de salida activada.

## Capacidades

- Generacion de texto en catalan e ingles: al ser un modelo base, su funcion principal es la continuacion de texto y la modelizacion del lenguaje, no el seguimiento de instrucciones.
- Competencia reforzada en catalan gracias al entrenamiento sobre Catalan-Raw-Text.
- Base para fine-tuning: punto de partida adecuado para tareas posteriores en catalan (clasificacion, generacion, resumen) mediante ajuste supervisado.
- Capacidades multilingues limitadas a catalan e ingles segun la model card.
- No se documenta soporte de tool calling ni function calling.
- No se documenta soporte de agentes ni razonamiento multi-paso.
- No se documenta modo thinking, vision ni audio.
- Compatible con endpoints (tag endpoints_compatible) para despliegue como servicio de inferencia de texto.

## Casos de uso

- Fine-tuning para tareas en catalan: el modelo sirve como base para ajuste supervisado en tareas como clasificacion de documentos, analisis de sentimiento o extraccion de informacion en catalan, aprovechando su entrenamiento especifico en esta lengua.
- Generacion aumentada de textos en catalan: se puede emplear para completar o redactar borradores de contenido en catalan en entornos donde se requiera un modelo local y de bajo coste.
- Investigacion en modelado del lenguaje catalan: util como referencia para estudiar el comportamiento de modelos de 8B entrenados en lenguas de recursos limitados.
- Despliegue en hardware de consumo: las cuantizaciones Q4_K_S (4,8 GB) y Q4_K_M (5,0 GB) permiten ejecutar el modelo en GPUs de consumo con 8 GB de VRAM, util para prototipos y demos locales.
- Procesamiento por lotes en CPU: la cuantizacion Q2_K (3,3 GB) permite inferencia en CPU para tareas de generacion no interactivas donde la latencia no es critica.
- Base para modelos instruct en catalan: la comunidad puede partir de este modelo base para construir variantes instruct o chat mediante DPO o SFT, cubriendo un hueco en el ecosistema de modelos abiertos en catalan.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible.

## Requisitos de hardware

- VRAM estimada para inferencia segun cuantizacion: Q2_K ~3,3 GB; Q3_K_S ~3,8 GB; Q3_K_M ~4,1 GB; Q3_K_L ~4,4 GB; IQ4_XS ~4,6 GB; Q4_K_S ~4,8 GB; Q4_K_M ~5,0 GB; Q5_K_S ~5,7 GB; Q5_K_M ~5,8 GB; Q6_K ~6,7 GB; Q8_0 ~8,6 GB; f16 ~16,2 GB. A estas cifras conviene sumar el espacio para el contexto KV cache.
- GPUs recomendadas: para f16, una GPU con 24 GB o mas (RTX 3090/4090, A100, H100); para Q8_0, una GPU con 12-16 GB (RTX 4080, RTX 4070 Ti); para Q4_K_M y Q5_K_M, GPUs con 8-12 GB (RTX 3060 Ti, RTX 3070, RTX 4060 Ti 16 GB).
- Cabe en GPU de consumo: si, en practicamente todas las cuantizaciones de 8 bits o menos; las cuantizaciones Q4 y Q5 son las mas adecuadas para GPUs de 8 GB.
- Opciones de despliegue: llama.cpp, Ollama, LM Studio y servidores compatibles con GGUF; el tag endpoints_compatible sugiere compatibilidad con endpoints de inferencia de Hugging Face.
- Latencia y throughput: no disponibles en la informacion proporcionada; dependen del hardware y de la cuantizacion elegida.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Idiomas | Licencia | Formato |
|---|---|---|---|---|---|
| CataLlama-v0.1-Base-GGUF | 8,03B | no disponible | ca, en | llama3 | GGUF |
| Meta-Llama-3-8B (referencia de familia) | 8,03B | 8.192 tokens (segun Llama 3) | multilingue (predominio en ingles) | llama3 | safetensors, GGUF |
| Modelos abiertos en catalan de la comunidad (p. ej. variantes de Salamandra) | variable | no disponible | ca, en, es | variable | variable |

La comparativa se limita a la referencia de familia Llama 3, ya que la informacion proporcionada no incluye datos de rendimiento del modelo ni de alternativas especificas en catalan. No se dispone de resultados de benchmarks que permitan una comparacion cuantitativa.

## Limitaciones y advertencias

- Es un modelo base, no instruct: no sigue instrucciones de forma fiable y puede producir continuaciones incoherentes si se usa en formato conversacional sin ajuste previo.
- Riesgo de alucinacion: como todo modelo de lenguaje, puede generar contenido factualmente incorrecto, especialmente en un modelo base sin alineacion.
- Sesgos conocidos: no documentados en la informacion disponible; al entrenarse sobre texto crudo, puede reproducir sesgos presentes en el corpus.
- Cobertura linguistica limitada a catalan e ingles; el rendimiento en otras lenguas no esta garantizado.
- Longitud de contexto no documentada: se desconoce la ventana maxima efectiva, lo que limita su uso en tareas de contexto largo.
- Licencia llama3: impone restricciones de uso comercial y obligaciones de atribucion; conviene revisar los terminos completos antes de un despliegue en produccion.
- Cuantizaciones de baja calidad: las variantes Q2_K y Q3_K_M pueden degradar notablemente la calidad; la model card recomienda Q4_K_S y Q4_K_M como opciones rapidas y Q6_K/Q8_0 para maxima calidad.
- No hay cuantizaciones ponderadas o imatrix disponibles en el momento de la publicacion, lo que puede afectar a la calidad en tamanos pequenos.
- Repo de gran tamano (71,8 GB) por incluir todas las cuantizaciones; conviene descargar solo el archivo necesario.

## Enlaces

- Modelo cuantizado en Hugging Face: https://huggingface.co/mradermacher/CataLlama-v0.1-Base-GGUF
- Modelo base original: https://huggingface.co/catallama/CataLlama-v0.1-Base
- Dataset de entrenamiento: https://huggingface.co/datasets/catallama/Catalan-Raw-Text
- Pagina de resumen y descargas del autor: https://hf.tst.eu/model#CataLlama-v0.1-Base-GGUF
- Guia de uso de GGUF (TheBloke): https://huggingface.co/TheBloke/KafkaLM-70B-German-V0.1-GGUF
- Solicitudes de cuantizacion de mradermacher: https://huggingface.co/mradermacher/model_requests
- Analisis de tipos de cuantizacion (Artefact2): https://gist.github.com/Artefact2/b5f810600771265fc1e39442288e8ec9
