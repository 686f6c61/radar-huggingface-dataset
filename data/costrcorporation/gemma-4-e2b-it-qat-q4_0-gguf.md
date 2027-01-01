# COSTRCorporation/gemma-4-E2B-it-qat-q4_0-gguf

## Resumen

Gemma 4 E2B es un modelo de generacion de texto desarrollado por Google DeepMind, publicado en el ecosistema de modelos Gemma. Esta ficha describe la copia en formato GGUF cuantizado en q4_0 que mantiene COSTR Corporation a partir del repositorio oficial `google/gemma-4-E2B-it-qat-q4_0-gguf`. Se trata de una variante de instrucciones (it) con cuantizacion consciente de la cuantizacion (QAT) a 4 bits, empaquetada como un unico fichero GGUF de 3,3 GB.

El modelo esta pensado para inferencia local y despliegue ligero en entornos donde el espacio es limitado: su tamano de fichero (3,3 GB) permite ejecutarlo en GPU de consumo y en CPU con llama.cpp o motores compatibles con GGUF. Al derivar de un modelo QAT, el objetivo es preservar la calidad del modelo original tras la cuantizacion a 4 bits, reduciendo el coste de memoria y almacenamiento frente a los pesos sin cuantizar.

La relevancia de esta publicacion es de trazabilidad y reproducibilidad: COSTR Corporation distribuye una copia sin modificar con hash SHA-256 fijado, de modo que su software consume siempre exactamente el mismo artefacto. La licencia Apache 2.0 y el tag `endpoints_compatible` facilitan su integracion en pipelines y servicios de generacion de texto conversacional.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | no disponible (modelo de la familia Gemma 4, generacion de texto; detalles de arquitectura no incluidos en la informacion disponible) |
| Parametros totales | 4.628.569.635 (metadatos del Hub para el modelo de pesos completos); el fichero GGUF q4_0 pesa 3,3 GB |
| Parametros activos | no disponible |
| Longitud de contexto | no disponible |
| Tipos de cuantizacion | q4_0 (QAT, cuantizacion consciente de la cuantizacion); formato GGUF |
| Idiomas soportados | no disponible |
| Licencia | Apache 2.0 |
| Formato de pesos | GGUF (`gemma-4-E2B_q4_0-it.gguf`) |

## Arquitectura y entrenamiento

No se dispone de informacion detallada sobre la arquitectura interna del modelo en la documentacion proporcionada. Los metadatos indican que se trata de un modelo de generacion de texto de la familia Gemma 4, en su variante E2B y en version de instrucciones (it). El modelo base del que deriva esta copia es `google/gemma-4-E2B-it-qat-q4_0-unquantized`, lo que indica que la cuantizacion q4_0 se aplico mediante una metodologia QAT (quantization-aware training), en la que el modelo se entrena o ajusta teniendo en cuenta la perdida de precision de la cuantizacion para mitigar la degradacion de calidad.

No se detallan en la informacion disponible el numero de tokens de entrenamiento, la composicion del dataset, ni si se emplearon tecnicas de RLHF, DPO u otras fases de alineacion. Tampoco se describen innovaciones tecnicas especificas (atencion lineal, decodificacion especulativa, arquitecturas hibridas, etc.).

## Capacidades

- Generacion de texto conversacional en formato de instrucciones (variante `it`), segun el pipeline `text-generation` y la etiqueta `conversational`.
- Uso como modelo base para tareas de texto generales propias de un LLM de instrucciones; no se documentan capacidades adicionales en la informacion disponible.
- Compatibilidad con endpoints: el repositorio esta marcado como `endpoints_compatible`, lo que permite servirlo a traves de infraestructura compatible con el Hub.
- Soporte de tool calling / function calling: no disponible en la informacion proporcionada.
- Soporte de agentes y razonamiento multi-paso: no disponible en la informacion proporcionada.
- Capacidades multilingues: no disponible (el campo de idiomas no esta informado).
- Capacidades especiales (modo de razonamiento, vision, audio): no disponibles en la informacion proporcionada; la model card indica que el modelo "lee y escribe texto".

## Casos de uso

- Inferencia local en equipos de desarrollo: al ser un GGUF q4_0 de 3,3 GB, puede cargarse con llama.cpp o runners compatibles en estaciones de trabajo sin GPU dedicada de gran memoria, lo que facilita prototipado de aplicaciones de texto sin depender de la nube.
- Integracion en aplicaciones de escritorio o embebidas: el formato GGUF de fichero unico simplifica el empaquetado y la distribucion de un asistente de texto dentro de un producto de software, con un artefacto de tamano acotado.
- Reproducibilidad en pipelines de software: al ser una copia sin modificar con SHA-256 fijado (`fa401b55...`), equipos que necesitan builds deterministas pueden referenciar exactamente este fichero y evitar cambios silenciosos en el modelo.
- Generacion de texto conversacional en servicios internos: la variante de instrucciones (`it`) y la etiqueta `conversational` lo hacen adecuado para asistentes de chat internos con cargas moderadas, donde el coste por token y la huella de memoria importan.
- Evaluacion comparativa de cuantizacion QAT: investigadores pueden usar este GGUF q4_0 junto al modelo sin cuantizar (`google/gemma-4-E2B-it-qat-q4_0-unquantized`) para medir la perdida de calidad introducida por la cuantizacion a 4 bits en tareas de texto.
- Despliegue en entornos con restricciones de licencia permisiva: la licencia Apache 2.0 permite uso comercial y modificacion, lo que facilita su incorporacion en productos propietarios que requieran una licencia laxa.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible.

## Requisitos de hardware

- VRAM estimada para inferencia: el fichero GGUF q4_0 ocupa 3,3 GB; se necesita memoria suficiente para los pesos cuantizados mas la cache KV y el overhead del runtime. El valor exacto de VRAM depende de la longitud de contexto, que no esta documentada.
- GPU recomendadas: no disponible en la informacion proporcionada. Por el tamano del artefacto, es plausible ejecutarlo en GPU de consumo, pero no se confirma en la documentacion.
- Cabe en consumer GPU: no confirmado en la informacion disponible; el tamano de 3,3 GB es compatible con GPUs de consumo con 6-8 GB o mas de VRAM, siempre que la cache KV y el contexto elegido lo permitan.
- Opciones de despliegue: formatos GGUF son compatibles con llama.cpp y motores derivados (por ejemplo, Ollama); el repositorio esta marcado como `endpoints_compatible` para servicios de inferencia compatibles con el Hub. No se confirman otros motores (vLLM, TGI) en la informacion disponible.
- Latencia y throughput estimados: no disponibles.

## Comparativa con modelos similares

No se dispone de datos de rendimiento ni de especificaciones detalladas de modelos comparables en la informacion proporcionada. La comparativa se limita a los artefactos relacionados directamente citados en el repositorio.

| Modelo | Parametros | Contexto | Rendimiento | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| COSTRCorporation/gemma-4-E2B-it-qat-q4_0-gguf | 4.628.569.635 (pesos completos del Hub); GGUF q4_0 de 3,3 GB | no disponible | no disponible | Apache 2.0 | Hugging Face (copia de COSTR Corporation) |
| google/gemma-4-E2B-it-qat-q4_0-gguf | mismo modelo oficial | no disponible | no disponible | Apache 2.0 | Hugging Face (repositorio oficial de Google) |
| google/gemma-4-E2B-it-qat-q4_0-unquantized | pesos sin cuantizar del modelo base | no disponible | no disponible | Apache 2.0 | Hugging Face (modelo base) |

## Limitaciones y advertencias

- La model card indica explicitamente que el modelo "lee y escribe texto"; no se documentan capacidades multimodales ni de otro tipo.
- No se informa de los idiomas soportados, por lo que no se puede garantizar el rendimiento en castellano ni en otros idiomas concretos.
- No se documenta la longitud de contexto maxima; planificar el despliegue sin este dato puede provocar truncamientos inesperados.
- La cuantizacion q4_0 introduce perdida de precision frente al modelo sin cuantizar; aunque es QAT, no se han publicado metricas que cuantifiquen esa degradacion.
- Riesgo de alucinacion: no se documenta ningun mecanismo de mitigacion ni evaluacion especifica en la informacion disponible.
- Sesgos conocidos: no disponibles en la informacion proporcionada.
- La copia es mantenida por COSTR Corporation, no por Google DeepMind; la model card aclara que los creadores originales no respaldan esta distribucion. Para soporte y documentacion completa debe consultarse el repositorio oficial.
- Restricciones de licencia: Apache 2.0 permite uso comercial, modificacion y redistribucion con las obligaciones habituales de atribucion y aviso de cambios; no se identifican restricciones adicionales en la informacion disponible.
- El repositorio tiene 0 descargas y 0 likes en el momento de la consulta, por lo que no hay evidencia de uso en produccion ni validacion comunitaria.

## Enlaces

- Repositorio en Hugging Face: https://huggingface.co/COSTRCorporation/gemma-4-E2B-it-qat-q4_0-gguf
- Repositorio oficial de origen: https://huggingface.co/google/gemma-4-E2B-it-qat-q4_0-gguf/tree/675cff42a74c774d6cb76f76d8eacb49b48c9b93
- Modelo base sin cuantizar: google/gemma-4-E2B-it-qat-q4_0-unquantized (referenciado en los metadatos del repositorio)
- Pagina de modelos Gemma de Google DeepMind: https://deepmind.google/models/gemma/
- Licencia Apache 2.0: fichero `LICENSE` en el repositorio
