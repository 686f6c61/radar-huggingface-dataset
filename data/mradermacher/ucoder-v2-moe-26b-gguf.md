# mradermacher/uCoder-v2-MoE-26B-GGUF

## Resumen

uCoder-v2-MoE-26B-GGUF es la distribucion en formato GGUF del modelo uCoder-v2-MoE-26B, un modelo multimodal de tipo image-text-to-text con arquitectura transformer con mezcla de expertos (MoE) y estructura de transformer con bucles (looped-transformer), orientado a tareas de codigo, seguridad y uso de herramientas. El modelo original lo desarrolla el autor uaytug, y esta version cuantizada la publica mradermacher, un conocido empaquetador de cuantizaciones GGUF para la comunidad de inferencia local.

El modelo cuenta con 26.070.385.152 parametros totales (segun los pesos en safetensors), lo que lo situa en la franja de los 26B. Al ser MoE, solo una fraccion de esos parametros se activa por token, lo que permite un equilibrio entre calidad y coste computacional. La informacion disponible no especifica el numero de parametros activos ni la longitud de contexto.

Su relevancia actual radica en que combina capacidades multimodales (procesamiento de imagen y texto), generacion de codigo, razonamiento sobre seguridad y tool use en un unico modelo con licencia Apache 2.0, lo que facilita su uso comercial. La disponibilidad de cuantizaciones GGUF desde Q2_K hasta Q8_0 permite desplegarlo en hardware muy diverso, desde GPUs de consumo hasta servidores.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer con mezcla de expertos (MoE) y looped-transformer, multimodal |
| Parametros totales | 26.070.385.152 |
| Parametros activos | no disponible |
| Longitud de contexto | no disponible |
| Tipos de cuantizacion | Q2_K, Q3_K_S, Q3_K_M, Q3_K_L, IQ4_XS, Q4_K_S, Q4_K_M, Q5_K_S, Q5_K_M, Q6_K, Q8_0; mmproj en Q8_0 y f16 |
| Idiomas soportados | en (ingles) |
| Licencia | apache-2.0 |
| Formato de pesos | GGUF (cuantizaciones estaticas); modelo base en safetensors |

## Arquitectura y entrenamiento

La arquitectura combina un transformer con mezcla de expertos (MoE) con un esquema de transformer con bucles (looped-transformer), en el que determinadas capas se reutilizan iterativamente para aumentar la profundidad efectiva sin incrementar proporcionalmente el numero de parametros. El modelo es multimodal, con un proyector multimodal (mmproj) que permite procesar entradas de imagen y texto de forma conjunta. Los tags del modelo indican especializacion en codigo, seguridad y uso de herramientas.

No se dispone de informacion sobre el numero de tokens de entrenamiento, la composicion del dataset, ni si se aplicaron tecnicas de RLHF, DPO u otras fases de alineacion. Tampoco se detallan innovaciones adicionales como decodificacion especulativa o atencion lineal. Toda esta informacion debe considerarse no disponible.

## Capacidades

- Generacion de texto y conversacion multi-turno (tag conversational).
- Generacion y razonamiento sobre codigo (tag code).
- Razonamiento sobre seguridad informatica (tag security).
- Uso de herramientas y function calling (tag tool-use).
- Procesamiento multimodal de imagen y texto (pipeline image-text-to-text), con soporte de proyector mmproj.
- Capacidades multilingues limitadas al ingles segun la model card.
- No se documentan modos especiales como thinking mode, audio o vision avanzada mas alla del pipeline declarado.

## Casos de uso

- Asistente de programacion en local: el modelo puede generar y revisar codigo en un entorno de inferencia GGUF con llama.cpp u Ollama, adecuado para equipos que no quieren enviar codigo a servicios en la nube.
- Analisis de seguridad de codigo: gracias a su especializacion en seguridad, puede revisar fragmentos de codigo o capturas de pantalla de paneles de vulnerabilidades para identificar patrones de riesgo.
- Agente con tool calling: su soporte de tool-use permite integrarlo en pipelines de agentes que invocan APIs, ejecutan comandos o consultan bases de datos en varios pasos.
- Revision de documentacion tecnica con imagenes: al ser image-text-to-text, puede procesar diagramas de arquitectura o capturas de errores junto con texto para explicar problemas.
- Automatizacion de soporte tecnico para desarrolladores: conversaciones multi-turno sobre errores de compilacion o configuracion, con la ventaja de ejecucion local y licencia permisiva.
- Prototipado rapido en estaciones de trabajo: las cuantizaciones Q4_K_M (17,6 GB) permiten ejecutar el modelo en GPUs de consumo de gama alta para pruebas de concepto sin infraestructura dedicada.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible.

## Requisitos de hardware

- VRAM estimada para inferencia segun cuantizacion: Q2_K ~11 GB, Q4_K_M ~17,6 GB, Q6_K ~23,6 GB, Q8_0 ~27,9 GB (mas el proyector mmproj de 0,4 a 0,7 GB si se usa entrada de imagen).
- GPU recomendadas: para Q4_K_M, una RTX 4090 (24 GB) o A100/H100; para Q8_0, A100 40 GB o H100.
- Cabe en GPU de consumo: si, en modelos con 16 GB o mas para cuantizaciones Q3/Q4; en GPUs de 24 GB caben Q4_K_M y Q5_K_M con margen.
- Opciones de despliegue: llama.cpp, Ollama, y otros runners compatibles con GGUF; el modelo base usa transformers.
- Latencia y throughput: no disponibles en la informacion proporcionada.

## Comparativa con modelos similares

No disponible. La informacion proporcionada no incluye datos de rendimiento ni especificaciones de modelos comparables de la misma categoria.

## Limitaciones y advertencias

- El modelo solo declara soporte de ingles; el rendimiento en castellano no esta garantizado.
- No se dispone de informacion sobre sesgos, datos de entrenamiento ni evaluaciones de alucinacion.
- La longitud de contexto no esta documentada, lo que impide planificar casos de uso con ventanas largas.
- Aunque la licencia es Apache 2.0, conviene verificar las condiciones del modelo base y de los datos de entrenamiento antes de un uso comercial critico.
- Las cuantizaciones de baja precision (Q2_K, Q3_K) pueden degradar notablemente la calidad; se recomienda Q4_K_M o superior para produccion.
- Las cuantizaciones con imatrix no estan disponibles segun la model card, lo que puede afectar la calidad relativa frente a otras distribuciones.
- El uso multimodal requiere descargar y cargar el proyector mmproj ademas de los pesos principales.

## Enlaces

- Repositorio GGUF: https://huggingface.co/mradermacher/uCoder-v2-MoE-26B-GGUF
- Modelo base: https://huggingface.co/uaytug/uCoder-v2-MoE-26B
- Pagina de descargas del cuantizador: https://hf.tst.eu/model#uCoder-v2-MoE-26B-GGUF
- Guia de uso de GGUF (TheBloke): https://huggingface.co/TheBloke/KafkaLM-70B-German-V0.1-GGUF
- Grafico de calidad de cuantizaciones (ikawrakow): https://www.nethype.de/huggingface_embed/quantpplgraph.png
- Notas sobre cuantizaciones (Artefact2): https://gist.github.com/Artefact2/b5f810600771265fc1e39442288e8ec9
- Peticiones de cuantizacion: https://huggingface.co/mradermacher/model_requests
