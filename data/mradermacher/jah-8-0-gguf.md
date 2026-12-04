# mradermacher/Jah-8.0-GGUF

## Resumen

Jah-8.0-GGUF es la distribucion en formato GGUF del modelo Jah-8.0, desarrollado originalmente por RMDWLLC y cuantizado por mradermacher. Se trata de un modelo de lenguaje de tipo Mixture of Experts (MoE) con 26.070.385.152 parametros totales, orientado a tareas de ciberseguridad, generacion de codigo, razonamiento agentico y procesamiento multimodal (vision). El modelo base esta etiquetado con los descriptores "sovereign-ai", "cybersecurity", "coding" y "agentic", lo que indica un enfoque hacia aplicaciones de seguridad y automatizacion de tareas tecnicas.

La relevancia de esta ficha radica en que el repositorio ofrece una amplia gama de cuantizaciones estaticas (desde Q2_K hasta Q8_0, ademas de variantes IQ4_XS) que permiten desplegar el modelo en hardware con recursos limitados, algo especialmente util dado el tamano del modelo original en bf16. El repositorio tiene 190,5 GB de tamano total y acumula 2140 descargas en el momento de la consulta.

Cabe senalar que la model card del cuantizador es escasa en cuanto a detalles tecnicos sobre el entrenamiento, los datos utilizados o los benchmarks. La informacion disponible se limita a los metadatos del repositorio y a la lista de cuantizaciones proporcionadas, por lo que muchos parametros tecnicos se indican como "no disponible".

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Mixture of Experts (MoE), segun etiqueta del repositorio; detalles de capas no disponibles |
| Parametros totales | 26.070.385.152 (26,07 mil millones) |
| Parametros activos | no disponible |
| Longitud de contexto | no disponible (etiqueta "long-context" en el repositorio) |
| Tipos de cuantizacion | Q2_K, Q3_K_S, Q3_K_M, Q3_K_L, IQ4_XS, Q4_K_S, Q4_K_M, Q5_K_S, Q5_K_M, Q6_K, Q8_0, mmproj-Q8_0, mmproj-f16 |
| Idiomas soportados | ingles (segun model card) |
| Licencia | Apache 2.0 |
| Formato de pesos | GGUF (cuantizaciones) y safetensors (modelo base) |

## Arquitectura y entrenamiento

La arquitectura es de tipo Mixture of Experts (MoE), segun las etiquetas del repositorio. El modelo base RMDWLLC/Jah-8.0 se distribuye en bf16 y el cuantizador ha generado versiones GGUF con cuantizacion estatica (quantize_version 2, output_tensor_quantised 1, convert_type hf). No se dispone de informacion sobre el numero de expertos, el numero de parametros activos por token, la profundidad de la red ni el mecanismo de enrutamiento.

En cuanto al entrenamiento, no se han publicado en la informacion disponible datos sobre el numero de tokens, la composicion del dataset, ni si se aplicaron tecnicas de RLHF, DPO u otras. Las etiquetas del repositorio indican capacidades de vision, tool-calling y contexto largo, lo que sugiere un entrenamiento multimodal y con soporte de llamadas a herramientas, pero no se detalla la metodologia. Tampoco se dispone de informacion sobre innovaciones tecnicas especificas como decodificacion especulativa o atencion lineal.

## Capacidades

- Generacion de texto conversacional (etiqueta "conversational" en el repositorio).
- Razonamiento y generacion de codigo (etiquetas "coding" y "agentic").
- Capacidades de ciberseguridad (etiqueta "cybersecurity").
- Vision multimodal: el repositorio incluye archivos mmproj (mmproj-Q8_0 y mmproj-f16) que actuan como suplemento multimodal.
- Soporte de tool calling / function calling (etiqueta "tool-calling").
- Contexto largo (etiqueta "long-context"); longitud exacta no disponible.
- Capacidades agenticas y razonamiento multi-paso (etiqueta "agentic").
- Idiomas: ingles principalmente; no se detallan otros idiomas.

## Casos de uso

- Analisis de codigo y deteccion de vulnerabilidades: el modelo esta etiquetado como "cybersecurity" y "coding", por lo que puede emplearse para revisar fragmentos de codigo en busca de patrones inseguros, integrarse en pipelines de CI/CD y generar informes de hallazgos. Su naturaleza MoE permite activar solo una parte de los parametros por token, lo que reduce el coste computacional frente a un modelo denso del mismo tamano.
- Asistente de desarrollo con tool calling: al soportar function calling, puede conectarse a APIs de repositorios, ejecutar consultas a bases de datos o invocar herramientas de linting y testing dentro de un flujo agentico.
- Automatizacion de tareas agenticas multi-paso: la etiqueta "agentic" sugiere capacidad para descomponer tareas complejas en subtareas, lo que resulta util en orquestacion de workflows tecnicos y en agentes autonomos de resolucion de incidencias.
- Procesamiento de documentos con vision: gracias a los archivos mmproj, el modelo puede recibir imagenes junto con texto, lo que permite extraer informacion de capturas de pantalla, diagramas de arquitectura o documentacion escaneada en entornos de ingenieria.
- Atencion al cliente tecnica especializada: con contexto largo y capacidad conversacional, puede gestionar conversaciones multi-turno sobre incidencias de seguridad o configuracion de sistemas, manteniendo el hilo de la conversacion durante sesiones extensas.
- Despliegue en entornos con recursos limitados: las cuantizaciones Q4_K_S (16,2 GB) y Q4_K_M (17,6 GB) permiten ejecutar el modelo en estaciones de trabajo con GPUs de consumo alto o en servidores con VRAM moderada, algo inviable con el modelo en bf16.
- Generacion de codigo en produccion: puede integrarse en pipelines de generacion y revision de codigo, con la ventaja de que las cuantizaciones Q4 y Q5 ofrecen un equilibrio entre calidad y velocidad segun las notas del cuantizador.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible.

## Requisitos de hardware

- VRAM estimada para inferencia segun cuantizacion (tamano de archivo como referencia minima, mas overhead de contexto y cache KV):
  - Q2_K: 11,0 GB
  - Q3_K_S: 12,7 GB
  - Q3_K_M: 13,8 GB
  - Q3_K_L: 14,3 GB
  - IQ4_XS: 14,9 GB
  - Q4_K_S: 16,2 GB
  - Q4_K_M: 17,6 GB
  - Q5_K_S: 18,7 GB
  - Q5_K_M: 20,0 GB
  - Q6_K: 23,6 GB
  - Q8_0: 27,9 GB
  - mmproj-Q8_0: 0,4 GB (suplemento multimodal)
  - mmproj-f16: 0,7 GB (suplemento multimodal)
- GPU recomendadas: no disponibles en la informacion proporcionada. Por tamano, las cuantizaciones Q4_K_S y Q4_K_M (16-18 GB) podrian caber en GPUs de consumo con 24 GB de VRAM (por ejemplo, RTX 3090 o RTX 4090), y las cuantizaciones Q2_K y Q3_K en GPUs de 12-16 GB, aunque esto es una estimacion basada en el tamano de archivo y no en datos oficiales.
- Despliegue: formato GGUF compatible con llama.cpp, Ollama y otros runners que soportan GGUF; el repositorio tambien es compatible con endpoints (etiqueta "endpoints_compatible"). Para el modelo base en safetensors se requeriria un framework como transformers o vLLM, pero no se detalla en la informacion disponible.
- Latencia y throughput: no disponibles.

## Comparativa con modelos similares

No se dispone de informacion suficiente sobre modelos comparables de la misma categoria (MoE de ~26B orientado a ciberseguridad y codigo) en la informacion proporcionada. Los datos de parametros activos, contexto y benchmarks del modelo base no estan publicados en la model card, lo que impide establecer una comparacion rigurosa. Se indica "no disponible".

## Limitaciones y advertencias

- La model card del cuantizador no incluye informacion sobre sesgos, datos de entrenamiento ni evaluaciones de seguridad, por lo que no es posible valorar sesgos conocidos.
- Riesgo de alucinacion inherente a los modelos de lenguaje; no se han publicado evaluaciones de fidelidad en la informacion disponible.
- El modelo esta etiquetado para ingles; no se garantiza un rendimiento adecuado en castellano u otros idiomas.
- La longitud de contexto no esta especificada, aunque la etiqueta "long-context" sugiere una ventana amplia; sin el dato exacto no se puede planificar su uso en produccion con documentos extensos.
- La licencia Apache 2.0 permite uso comercial, pero al ser una cuantizacion de un modelo base de terceros, conviene verificar la licencia y condiciones del modelo original RMDWLLC/Jah-8.0.
- Las cuantizaciones de baja precision (Q2_K, Q3_K_S) pueden degradar la calidad; el propio cuantizador marca Q3_K_M como "lower quality" y recomienda Q4_K_S y Q4_K_M como opciones rapidas.
- No se dispone de informacion sobre el numero de parametros activos, lo que impide estimar con precision el coste computacional real por token.
- El repositorio tiene 190,5 GB de tamano total; la descarga completa de todas las cuantizaciones requiere un almacenamiento considerable.

## Enlaces

- Repositorio Hugging Face (cuantizaciones GGUF): https://huggingface.co/mradermacher/Jah-8.0-GGUF
- Modelo base: https://huggingface.co/RMDWLLC/Jah-8.0
- Cuantizaciones ponderadas/imatrix: https://huggingface.co/mradermacher/Jah-8.0-i1-GGUF
- Pagina de descargas del cuantizador: https://hf.tst.eu/model#Jah-8.0-GGUF
- Solicitudes de modelos del cuantizador: https://huggingface.co/mradermacher/model_requests
- README de referencia para uso de GGUF (TheBloke): https://huggingface.co/TheBloke/KafkaLM-70B-German-V0.1-GGUF
- Grafico comparativo de cuantizaciones (ikawrakow): https://www.nethype.de/huggingface_embed/quantpplgraph.png
- Notas sobre cuantizaciones (Artefact2): https://gist.github.com/Artefact2/b5f810600771265fc1e39442288e8ec9
- Licencia Apache 2.0: https://www.apache.org/licenses/LICENSE-2.0
- Empresa del cuantizador: https://www.nethype.de/
