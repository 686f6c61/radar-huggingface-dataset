# mradermacher/ZAYA1.5-8B-Diffusion-GGUF

## Resumen

ZAYA1.5-8B-Diffusion es un modelo de lenguaje de 8.840.069.624 parametros (8,84 mil millones) desarrollado por Zyphra, publicado bajo licencia Apache 2.0. La version aqui descrita es una cuantizacion GGUF estatica realizada por mradermacher a partir del modelo base original `Zyphra/ZAYA1.5-8B-Diffusion`. El modelo se distribuye con la libreria transformers y esta etiquetado con las capacidades de diffusion, speculative decoding, mixture-of-experts y tool calling.

El modelo esta disenado principalmente para conversacion y generacion de texto en ingles, e incorpora mecanismos de decodificacion especulativa que, segun las etiquetas de la model card, forman parte de su arquitectura. La cuantizacion GGUF facilita su despliegue en entornos con recursos limitados mediante llama.cpp y herramientas compatibles, reduciendo el peso desde los 17,9 GB del formato f16 hasta los 3,7 GB del Q2_K.

La relevancia de esta ficha radica en que ofrece una via practica para ejecutar un modelo de 8,84 mil millones de parametros en hardware de consumo, manteniendo las capacidades de tool calling y conversacion del modelo original. No obstante, la informacion publicada sobre arquitectura detallada, datos de entrenamiento y benchmarks es muy limitada, por lo que varios apartados se marcan como no disponibles.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | transformer con mixture-of-experts y diffusion (segun etiquetas de la model card; detalle no disponible) |
| Parametros totales | 8.840.069.624 |
| Parametros activos | no disponible |
| Longitud de contexto | no disponible |
| Tipos de cuantizacion | Q2_K, Q3_K_L, Q4_K_S, Q6_K, Q8_0, f16 |
| Idiomas soportados | en (ingles) |
| Licencia | apache-2.0 |
| Formato de pesos | GGUF (safetensors en el modelo base) |

## Arquitectura y entrenamiento

La model card del repositorio GGUF no proporciona detalles sobre la arquitectura interna mas alla de las etiquetas asociadas al modelo base: `zaya`, `diffusion`, `speculative-decoding`, `mixture-of-experts` y `tool-calling`. Estas etiquetas sugieren un transformer con componentes de mezcla de expertos y un esquema de decodificacion especulativa, ademas de un proceso de generacion basado en diffusion. No se especifica el numero de tokens de entrenamiento, la composicion del dataset ni si se aplicaron tecnicas de RLHF o DPO.

El repositorio unicamente documenta el proceso de cuantizacion estatica llevado a cabo por mradermacher, con la nota de que las cuantizaciones ponderadas o con imatrix no estan disponibles en el momento de la publicacion. No se aporta informacion sobre innovaciones tecnicas adicionales, atencion lineal u otros detalles de implementacion.

## Capacidades

- Generacion de texto y conversacion multi-turno en ingles.
- Soporte de tool calling / function calling, segun las etiquetas del modelo.
- Capacidades de razonamiento multi-paso y uso como agente, derivadas de la etiqueta `tool-calling` y del pipeline conversacional.
- Decodificacion especulativa, que puede acelerar la inferencia en entornos compatibles.
- Generacion basada en diffusion, segun la etiqueta `diffusion` del modelo base.
- Capacidades multilingues limitadas al ingles.
- No se documentan capacidades de vision, audio ni modo de razonamiento explicito (thinking mode) en la informacion disponible.

## Casos de uso

- Atencion al cliente automatizada: el modelo puede gestionar conversaciones multi-turno en ingles y, gracias a su soporte de tool calling, consultar sistemas externos (estado de pedidos, bases de conocimiento) durante la conversacion. La cuantizacion Q4_K_S permite desplegarlo en servidores modestos.
- Asistentes de codigo integrados en IDE: con tool calling puede invocar funciones de analisis estatico o ejecutar comandos en un sandbox, y su tamano de 8,84 mil millones de parametros lo hace viable en estaciones de trabajo con una sola GPU.
- Automatizacion de flujos de trabajo con agentes: la etiqueta de razonamiento multi-paso y tool calling permite encadenar llamadas a APIs en pipelines de automatizacion, con la decodificacion especulativa reduciendo la latencia por paso.
- Prototipado rapido en local: las cuantizaciones Q2_K (3,7 GB) y Q4_K_S (5,4 GB) permiten ejecutar el modelo en portatiles con GPU de consumo mediante llama.cpp u Ollama, ideal para pruebas de concepto sin infraestructura dedicada.
- Generacion de contenido conversacional: redaccion de respuestas, resumenes y borradores en ingles dentro de aplicaciones de chat o correo, aprovechando el pipeline conversacional del modelo.
- Investigacion sobre diffusion en LLM: al estar etiquetado como modelo de diffusion con decodificacion especulativa, sirve como banco de pruebas para estudiar tecnicas de generacion no autoregresiva en un modelo de 8,84 mil millones de parametros.
- Despliegue en entornos con restricciones de memoria: la version Q8_0 (9,6 GB) ofrece la mejor calidad dentro de las cuantizaciones ligeras y cabe en GPUs de 12-16 GB de VRAM.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible.

## Requisitos de hardware

- VRAM estimada para inferencia segun cuantizacion:
  - Q2_K: aproximadamente 3,7 GB de pesos; con overhead de contexto, alrededor de 5-6 GB de VRAM.
  - Q4_K_S: aproximadamente 5,4 GB de pesos; alrededor de 7-8 GB de VRAM con contexto moderado.
  - Q6_K: aproximadamente 7,5 GB de pesos; alrededor de 9-10 GB de VRAM.
  - Q8_0: aproximadamente 9,6 GB de pesos; alrededor de 11-12 GB de VRAM.
  - f16: aproximadamente 17,9 GB de pesos; requiere 20 GB o mas de VRAM.
- GPU recomendadas: RTX 3060 12 GB o superior para Q4_K_S y Q6_K; RTX 4090, A100 o H100 para f16 y contextos largos.
- Cabe en GPU de consumo: si, en modelos con 8 GB o mas de VRAM para cuantizaciones Q2_K a Q4_K_S; 12 GB para Q6_K; 16 GB para Q8_0.
- Opciones de despliegue: llama.cpp, Ollama, y cualquier runtime compatible con GGUF; el modelo base puede ejecutarse con transformers y, presumiblemente, con vLLM o TGI si el soporte de la arquitectura esta disponible (no confirmado).
- Latencia y throughput: no disponible.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Licencia | Formato | Notas |
|---|---|---|---|---|---|
| ZAYA1.5-8B-Diffusion (esta ficha) | 8,84 B | no disponible | Apache 2.0 | GGUF / safetensors | Etiquetas de diffusion, MoE y speculative decoding |
| Modelos comparables | no disponible | no disponible | no disponible | no disponible | No se dispone de informacion de benchmarks ni de alternativas directas en la documentacion proporcionada |

No se dispone de datos de rendimiento del modelo ni de alternativas directamente comparables en la informacion proporcionada, por lo que no es posible establecer una comparativa cuantitativa fiable.

## Limitaciones y advertencias

- Idioma: el modelo solo declara soporte de ingles (`en`), por lo que su rendimiento en castellano u otros idiomas no esta garantizado.
- Sesgos: no se documentan sesgos conocidos, pero al no haber informacion sobre el dataset de entrenamiento no es posible evaluar su comportamiento en dominios sensibles.
- Alucinacion: no se aportan datos sobre tasas de alucinacion ni sobre tecnicas de mitigacion aplicadas.
- Licencia: Apache 2.0 permite uso comercial, pero conviene verificar las condiciones del modelo base original en `Zyphra/ZAYA1.5-8B-Diffusion`.
- Cuantizaciones: las versiones Q2_K y Q3_K_L degradan la calidad de forma notable; para produccion se recomienda Q4_K_S o superior. No hay cuantizaciones ponderadas ni imatrix disponibles.
- Arquitectura: al tratarse de un modelo con componentes de diffusion y decodificacion especulativa, el soporte en runtimes puede ser limitado y requerir versiones concretas de llama.cpp u otras herramientas.
- Contexto: se desconoce la longitud maxima de contexto, lo que impide garantizar conversaciones largas o procesamiento de documentos extensos.
- Repositorio: el modelo registra 0 descargas y 1 like en el momento de la consulta, lo que indica una adopcion muy baja y ausencia de validacion por parte de la comunidad.

## Enlaces

- Repositorio GGUF: https://huggingface.co/mradermacher/ZAYA1.5-8B-Diffusion-GGUF
- Modelo base: https://huggingface.co/Zyphra/ZAYA1.5-8B-Diffusion
- Pagina de descargas del cuantizador: https://hf.tst.eu/model#ZAYA1.5-8B-Diffusion-GGUF
- Guia de uso de GGUF (TheBloke): https://huggingface.co/TheBloke/KafkaLM-70B-German-V0.1-GGUF
- Grafico comparativo de cuantizaciones: https://www.nethype.de/huggingface_embed/quantpplgraph.png
- Analisis de cuantizaciones de Artefact2: https://gist.github.com/Artefact2/b5f810600771265fc1e39442288e8ec9
- Preguntas frecuentes y solicitudes de cuantizacion: https://huggingface.co/mradermacher/model_requests
