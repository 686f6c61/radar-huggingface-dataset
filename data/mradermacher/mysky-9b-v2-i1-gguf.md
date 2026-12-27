# mradermacher/MySky-9B-v2-i1-GGUF

## Resumen

MySky-9B-v2-i1-GGUF es la coleccion de cuantizaciones GGUF con calibracion imatrix del modelo MySky-9B-v2, un modelo de lenguaje y vision de 8.953.803.264 parametros (aproximadamente 9B) orientado a full-duplex, computer use y agentes GUI de escritorio. La publica mradermacher, que cuantiza el modelo base syding9/MySky-9B-v2 para su uso en entornos locales con llama.cpp y derivados.

El modelo base es un vision-language model de tipo "merged", etiquetado como conversacional y especializado en interaccion con interfaces graficas, lo que lo hace relevante para tareas de automatizacion de escritorio y agentes que operan sobre pantallas. Esta version GGUF ofrece 27 cuantizaciones distintas, desde 3.0 GB (i1-IQ1_S) hasta 7.5 GB (i1-Q6_K), permitiendo desplegar el modelo en hardware muy variado.

La relevancia practica esta en la combinacion de tamano moderado (9B), capacidad de vision y soporte de agentes GUI con opciones de cuantizacion agresivas, lo que facilita ejecutar un agente de computer use en GPUs de consumo o incluso en CPU con llama.cpp. No obstante, la model card no documenta contexto, datos de entrenamiento ni benchmarks.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | no disponible (vision-language model, etiquetado como "merged") |
| Parametros totales | 8.953.803.264 (aproximadamente 9B) |
| Parametros activos | no disponible (no se indica que sea MoE) |
| Longitud de contexto | no disponible |
| Tipos de cuantizacion | GGUF con cuantizaciones i1 (imatrix): IQ1_S, IQ1_M, IQ2_XXS, IQ2_XS, IQ2_S, IQ2_M, Q2_K_S, Q2_K, IQ3_XXS, Q3_K_S, IQ3_XS, IQ3_S, IQ3_M, Q3_K_M, Q3_K_L, IQ4_XS, Q4_0, Q4_K_S, IQ4_NL, Q4_K_M, Q4_1, Q5_K_S, Q5_K_M, Q6_K; existe tambien repositorio de cuantizaciones estaticas |
| Idiomas soportados | en (ingles) |
| Licencia | no disponible |
| Formato de pesos | GGUF (imatrix) y safetensors en el modelo base; fichero imatrix separado para crear cuantizaciones propias |

## Arquitectura y entrenamiento

La informacion disponible es escasa: se trata de un modelo de vision-lenguaje etiquetado como "merged" y "conversational", con capacidad declarada para full-duplex, computer use, gui-agent y desktop-agent. El numero total de parametros registrado en los metadatos del Hub es de 8.953.803.264. No se documenta el tipo de transformer, si emplea atencion lineal o alguna innovacion arquitectonica concreta, ni la composicion del dataset de entrenamiento.

Tampoco se especifica si hubo tecnicas de alineacion como RLHF o DPO. De los comentarios del proceso de cuantizacion de mradermacher se deduce que el modelo base fue convertido a GGUF mediante scripts propios, con cuantizacion por tensor y generacion de cuantizaciones i1 calibradas con un fichero imatrix, lo que indica que el autor considera relevante preservar la calidad de los pesos en rangos bajos de precision.

## Capacidades

- Generacion de texto conversacional en ingles.
- Procesamiento de vision: el paquete incluye ficheros mmproj en el repositorio de cuantizaciones estaticas, confirmando que es un modelo de vision-lenguaje que acepta imagenes.
- Control de interfaces graficas y agentes de escritorio (computer use, gui-agent, desktop-agent): las etiquetas del modelo apuntan a la capacidad de interpretar pantallas y operar sobre ellas.
- Operacion full-duplex: la model card menciona esta etiqueta, aunque no documenta el mecanismo concreto.
- Compatibilidad con endpoints (tag endpoints_compatible) y con el ecosistema transformers.
- No se documenta explicitamente tool calling, function calling ni razonamiento multi-paso, aunque las etiquetas de agentes GUI apuntan a flujos interactivos.

## Casos de uso

- Automatizacion de escritorio local: un agente puede observar capturas de pantalla e interactuar con ventanas y controles mediante el modelo de vision, desplegado con llama.cpp en una workstation.
- Auditoria de interfaces: analizar capturas de aplicaciones para detectar elementos mal etiquetados o estados de error en pruebas de UI, aprovechando la vision integrada y el tamano manejable de 9B.
- Asistentes de escritorio on-premise: ejecutar un asistente conversacional con entrada visual en equipos sin conexion a la nube, gracias a las cuantizaciones de 4 a 6 GB que caben en GPUs de consumo.
- Prototipado de agentes GUI academicos: usar las cuantizaciones i1 de 5-6 GB para iterar rapido en investigacion sobre computer use sin depender de APIs externas.
- Formacion de anotadores de pantalla: generar descripciones de imagenes y capturas de aplicaciones con un modelo local para pre-anotar datasets de UI.
- Despliegue en entornos con restricciones de memoria: las variantes IQ2 e IQ3 (3-5 GB) permiten cargar el modelo en maquinas con 8-16 GB de VRAM o en CPU con llama.cpp.
- Pruebas de integracion de agentes en CI: ejecutar el agente GUI en contenedores con llama.cpp y verificar que navega por pasos predefinidos de una aplicacion.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible.

## Requisitos de hardware

- VRAM estimada para inferencia: entre 3.0 GB (i1-IQ1_S) y 7.5 GB (i1-Q6_K) solo en pesos; añadir overhead KV cache y la parte visual (mmproj, alojado en el repositorio estatico) para tareas de vision.
- GPU recomendadas: el modelo cabe en GPUs de consumo con 8 GB o mas (RTX 3060 8 GB, RTX 4060, RTX 3070) con cuantizaciones Q3 a Q5; para Q6_K se recomienda 12 GB o mas (RTX 3060 12 GB, RTX 4070). En GPUs profesionales (A100, H100) el modelo se usa con folio amplio y en mayores volumenes.
- Cabe en consumer GPU: si, desde la clase RTX 3060/4060 en la mayoria de cuantizaciones; las variantes IQ2 e IQ3 pueden ejecutarse en 4-6 GB.
- Opciones de despliegue: llama.cpp, Ollama y otros runners compatibles GGUF; llama-cpp-python; el modelo base (syding9/MySky-9B-v2) puede usarse con transformers en formato safetensors.
- Latencia y throughput estimados: no disponible en la informacion proporcionada. Las cuantizaciones i1 incluyen una guia de mradermacher que recomienda i1-Q4_K_M (5.8 GB) como opcion "fast, recommended" y i1-Q4_K_S (5.5 GB) como "optimal size/speed/quality".
- Nota sobre cuantizaciones: i1-Q2_K_S esta marcada por el autor como "very low quality"; las IQ3/IQ4 suelen ser preferibles a las K cuantis de tamano similar segun la guia del propio repositorio.

## Comparativa con modelos similares

No disponible. La informacion proporcionada no incluye modelos comparables de la misma categoria (VLM orientados a computer use) con datos verificables.

## Limitaciones y advertencias

- Sesgos conocidos: no disponibles; el modelo solo declara el ingles como idioma.
- Riesgo de alucinacion: no evaluado; en agentes GUI el error en la interpretacion visual puede traducirse en acciones incorrectas sobre el escritorio.
- Limitaciones de contexto o idioma: solo se declara ingles; la longitud de contexto no se especifica, lo que impide garantizar flujos conversacionales largos.
- Restricciones de licencia: la licencia no aparece en la informacion; no puede asumirse uso comercial hasta consultar el modelo base syding9/MySky-9B-v2.
- Caveat de cuantizacion: las cuantizaciones muy bajas (IQ1_S, IQ1_M, IQ2_XXS) degradan la calidad; el autor recomienda i1-Q4_K_M o superior para uso real.
- Caveat de vision: los ficheros mmproj no estan en este repositorio de cuantizaciones imatrix sino en el repositorio estatico (mradermacher/MySky-9B-v2-GGUF); hay que descargarlos aparte para tareas de imagen.
- Caveat de tags: "full-duplex" aparece como etiqueta pero no se describe el mecanismo subyacente, por lo que su comportamiento no esta documentado tecnicamente.
- Tamano del repositorio: 112.0 GB en el repositorio, lo que obliga a descargar solo el fichero GGUF deseado y no el snapshot completo.

## Enlaces

- Repositorio Hugging Face: https://huggingface.co/mradermacher/MySky-9B-v2-i1-GGUF
- Repositorio de cuantizaciones estaticas (incluye mmproj): https://huggingface.co/mradermacher/MySky-9B-v2-GGUF
- Modelo base: https://huggingface.co/syding9/MySky-9B-v2
- Lista y vision general de cuantizaciones: https://hf.tst.eu/model#MySky-9B-v2-i1-GGUF
- Guia de uso de GGUF (TheBloke): https://huggingface.co/TheBloke/KafkaLM-70B-German-V0.1-GGUF
- Guia sobre tipos de cuantizacion (Artefact2): https://gist.github.com/Artefact2/b5f810600771265fc1e39442288e8ec9
- FAQ y solicitudes de cuantizacion de mradermacher: https://huggingface.co/mradermacher/model_requests
