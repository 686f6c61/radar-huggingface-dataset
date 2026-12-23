# cleyesode/NemoChonk-Nano-95B-A7B-Preview-Derisked-Basalt

## Resumen

NemoChonk-Nano-95B-A7B-Preview-Derisked-Basalt es una cuantizacion en formato Basalt del modelo Blackfrost-Research/NemoChonk-Nano-95B-A7B-Preview-Derisked, un modelo de lenguaje de arquitectura Mixture of Experts (MoE) con 95.000 millones de parametros totales y aproximadamente 7.000 millones de parametros activos por token. La ficha corresponde al repositorio publicado por el usuario cleyesode, que empaqueta los pesos en el formato propietario Basalt para inferencia local eficiente en GPUs Blackwell (sm120/sm121).

El modelo combina pesos cuantizados en mxfp4 y mxfp8, lo que reduce el espacio en disco a 55,1 GiB y permite distribuirlo en cuatro GPUs consumer de 16 GiB (RTX 5060 Ti) con un consumo de VRAM repartido de aproximadamente 4,3 GiB en cuda0, 13,3 GiB en cuda1 y 14,7 GiB en cuda2 y cuda3, mas 5,0 GiB en RAM. La configuracion de ejemplo soporta hasta 1.048.576 tokens de contexto con KV cache en int8.

Su relevancia radica en que demuestra que un modelo MoE de 95B puede ejecutarse en hardware consumer Blackwell mediante cuantizacion agresiva y el runtime Basalt, con capacidades multimodales de imagen-a-texto, razonamiento y soporte para diez idiomas (en, fr, de, es, pt, it, ja, ko, ru y zh). La licencia es la Mistral-5 Ecosystem Open Weight License, que debe revisarse antes de cualquier uso comercial.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Mixture of Experts (MoE), familia Mistral-5 / NemoChonk |
| Parametros totales | 95B |
| Parametros activos | Aproximadamente 7B (A7B) |
| Longitud de contexto | Hasta 1.048.576 tokens (1M) segun la configuracion de ejemplo de Basalt |
| Tipos de cuantizacion | mxfp4 y mxfp8 (formato Basalt) |
| Idiomas soportados | en, fr, de, es, pt, it, ja, ko, ru, zh |
| Licencia | mistral-5-ecosystem-open-weight-license |
| Formato de pesos | Basalt (formato propietario del runtime Basalt); repo de 59,2 GB, 55,1 GiB en disco |

## Arquitectura y entrenamiento

El modelo es un transformer de tipo Mixture of Experts con 95.000 millones de parametros totales y aproximadamente 7.000 millones activos por token, lo que reduce el coste computacional por inferencia frente a un modelo denso de tamaño equivalente. Los tags de la model card indican que pertenece a la familia Mistral-5/NemoChonk y que se ha sometido a un proceso de "derisking" (reduccion de riesgos) antes de su publicacion, aunque no se detalla en que consiste dicho proceso ni los datos de entrenamiento utilizados.

La cuantizacion emplea formatos mxfp4 y mxfp8, orientados a hardware Blackwell (sm120/sm121), y el runtime Basalt implementa la carga de pesos "baked" (pre-empaquetados) para minimizar el tiempo de arranque. La configuracion de ejemplo incluye KV cache en int8 y modo peer entre GPUs, lo que permite repartir el modelo entre varias tarjetas. No se dispone de informacion sobre el numero de tokens de entrenamiento, la composicion del dataset, el uso de RLHF o DPO, ni sobre innovaciones tecnicas adicionales como decodificacion especulativa o atencion lineal.

## Capacidades

- Generacion de texto multimodal: pipeline image-text-to-text, con soporte de vision configurable mediante el flag `--vision dynamic` del servidor Basalt.
- Razonamiento y modo de pensamiento: los tags incluyen "reasoning" y la model card hace referencia a etiquetas think, lo que indica soporte de razonamiento explicito.
- Generacion de codigo y matematicas: no se detalla en la informacion disponible, pero es esperable en un modelo de la familia Mistral-5.
- Soporte multilingue en diez idiomas: ingles, frances, aleman, espanol, portugues, italiano, japones, coreano, ruso y chino.
- Contexto largo de hasta 1.048.576 tokens, adecuado para documentos extensos y conversaciones multi-turno.
- Capacidades de ciberseguridad: el tag "cybersecurity" sugiere un enfoque o ajuste orientado a tareas de seguridad, aunque no se especifica el alcance.
- Inferencia local en GPUs consumer Blackwell mediante el runtime Basalt, con servidor HTTP integrado (host, puerto, CORS configurable).
- Soporte de tool calling y agentes: no disponible en la informacion proporcionada.

## Casos de uso

- Analisis de documentos extensos: gracias a la ventana de contexto de hasta 1.048.576 tokens, el modelo puede procesar libros completos, expedientes legales o bases de codigo extensas en una sola pasada sin necesidad de fragmentacion agresiva.
- Asistente multimodal local: con el flag `--vision dynamic`, el servidor Basalt acepta imagenes y texto, lo que permite construir asistentes que describen capturas de pantalla, diagramas tecnicos o documentos escaneados sin depender de APIs externas.
- Atencion al cliente multilingue: los diez idiomas soportados y el contexto largo permiten gestionar conversaciones multi-turno con historial extenso en entornos donde la soberania del dato es requisito.
- Razonamiento asistido en estaciones de trabajo: el modo de razonamiento con etiquetas think resulta util para tareas de analisis tecnico, depuracion de codigo y resolucion de problemas matematicos en un entorno local.
- Procesamiento de informacion en ciberseguridad: el tag "cybersecurity" y el enfoque "derisked" apuntan a usos de analisis de alertas, triaje de incidentes o revision de configuraciones, siempre que la licencia lo permita.
- Despliegue en laboratorios con hardware consumer: la configuracion de ejemplo con cuatro RTX 5060 Ti de 16 GiB demuestra que el modelo puede ejecutarse en estaciones de trabajo sin GPUs de datacenter, lo que facilita prototipado y evaluacion por parte de investigadores.
- Servidor HTTP local para integracion en pipelines: el servidor Basalt expone una API HTTP en localhost con CORS configurable, lo que permite integrar el modelo en aplicaciones internas o herramientas de desarrollo.

## Benchmarks y rendimiento

La model card incluye una imagen de benchmarks (`bench.png`) y hace referencia a una seccion de benchmarking, pero no se proporcionan los valores numericos en el texto disponible. No se han publicado resultados de benchmarks en la informacion disponible.

## Requisitos de hardware

- VRAM estimada para inferencia: aproximadamente 47 GiB repartidos entre cuatro GPUs (cuda0=4,3 GiB, cuda1=13,3 GiB, cuda2=14,7 GiB, cuda3=14,7 GiB) mas 5,0 GiB en RAM, segun la configuracion de ejemplo de la model card.
- Espacio en disco: 55,1 GiB para los pesos en formato Basalt; el repositorio ocupa 59,2 GB.
- GPUs recomendadas: el runtime Basalt esta orientado a GPUs Blackwell sm120/sm121; la configuracion probada usa 4x RTX 5060 Ti de 16 GiB (64 GiB totales).
- Cabe en GPU consumer: si, en configuraciones multi-GPU Blackwell como la indicada; no se documenta una configuracion de una sola GPU consumer.
- Opciones de despliegue: runtime Basalt (compilacion con `cmake --workflow --preset release` y servidor con `./bin/basalt serve --config config.json --vision dynamic`). No se documenta soporte para vLLM, llama.cpp, Ollama o TGI.
- Latencia y throughput estimados: no disponibles; la model card referencia una imagen de benchmarks sin valores numericos en el texto.
- Hardware de referencia de las pruebas: placa Gigabyte MS03-CE0 Gen5, CPU Intel Xeon 8592+ y 192 GiB de DDR5.

## Comparativa con modelos similares

No se dispone de datos suficientes en la informacion proporcionada para comparar este modelo con alternativas concretas de la misma categoria (mismo tamano MoE o misma tarea multimodal). La model card no incluye comparativas con otros modelos.

| Modelo | Parametros | Contexto | Licencia | Disponibilidad |
|---|---|---|---|---|
| NemoChonk-Nano-95B-A7B-Preview-Derisked-Basalt | 95B totales / ~7B activos | Hasta 1.048.576 tokens | mistral-5-ecosystem-open-weight-license | Hugging Face (formato Basalt) |
| Alternativas comparables | no disponible | no disponible | no disponible | no disponible |

## Limitaciones y advertencias

- La licencia mistral-5-ecosystem-open-weight-license es de tipo "other" y debe revisarse en el archivo LICENSE.md antes de cualquier uso comercial; no se garantiza permiso de uso comercial sin cumplir sus condiciones.
- El modelo es una cuantizacion (mxfp4/mxfp8) del modelo base, por lo que puede presentar degradacion de calidad respecto a los pesos originales en tareas sensibles a precision numerica.
- El proceso de "derisking" no se describe en detalle; se desconoce que riesgos concretos se han mitigado y con que metodologia.
- No hay informacion sobre sesgos conocidos, tasas de alucinacion ni evaluaciones de seguridad publicadas en la informacion disponible.
- El runtime Basalt es un proyecto en desarrollo temprano (repositorio de GitHub con compilacion manual) y esta orientado especificamente a GPUs Blackwell sm120/sm121; no se documenta compatibilidad con otras arquitecturas de GPU.
- La configuracion de ejemplo habilita `allowed-host` y `cors-origin` con comodin `*`, lo que la model card advierte como riesgo de seguridad en redes no aisladas.
- El soporte de tool calling, agentes y multi-step reasoning no esta documentado en la informacion disponible.
- El contexto maximo de 1.048.576 tokens depende de la configuracion de KV cache (int8 en el ejemplo) y del hardware; no se garantiza su funcionamiento estable a esa longitud.
- El modelo tiene 337 descargas y 0 likes en el momento de la consulta, lo que indica una adopcion muy limitada y poca validacion comunitaria.

## Enlaces

- Repositorio en Hugging Face: https://huggingface.co/cleyesode/NemoChonk-Nano-95B-A7B-Preview-Derisked-Basalt
- Modelo base: https://huggingface.co/Blackfrost-Research/NemoChonk-Nano-95B-A7B-Preview-Derisked
- Runtime Basalt (GitHub): https://github.com/jesdga95/basalt
- Documentacion de configuracion de Basalt: https://github.com/jesdga95/basalt/blob/main/docs/configuration/index.md
