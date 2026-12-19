# IFM/K2-Horizon-375B-A23B

## Resumen

K2-Horizon-375B-A23B es el modelo insignia de la familia K2-Horizon de IFM, un Mixture-of-Experts disperso que almacena 375B parametros y activa 23B por token, con una ventana de contexto nativa de 524.288 tokens (512K). IFM lo presenta como su modelo de referencia para cargas agenticas de largo horizonte y publica junto a los pesos el codigo de entrenamiento, el codigo de evaluacion y los datos de entrenamiento.

El modelo se distribuye como open weights bajo licencia Apache 2.0, lo que permite uso comercial sin restricciones de atribucion mas alla de las habituales de la licencia. Su relevancia actual radica en que compite, segun la model card, con modelos MoE abiertos de hasta 2,6 veces su tamano y con modelos cerrados de frontera en benchmarks de uso de herramientas, terminal y flujos de trabajo de largo horizonte, manteniendo un coste de inferencia por token correspondiente a 23B parametros activos.

La model card indica que el nombre del modelo es aproximado y excluye las capas de embedding de entrada y la LM head: sin ellas el modelo tiene 376,1B parametros y con ellas 379,2B, que es la cifra que muestra el visor de ficheros de Hugging Face.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer Mixture-of-Experts (MoE) disperso |
| Parametros totales | 375B (aprox., excluyendo embedding y LM head); 376,1B sin esas capas; 379,2B con ellas |
| Parametros activos | 23B por token |
| Longitud de contexto | 524.288 tokens (512K) nativos |
| Tipos de cuantizacion | no disponible |
| Idiomas soportados | ingles (en) |
| Licencia | Apache 2.0 |
| Formato de pesos | safetensors (libreria transformers, custom_code) |

## Arquitectura y entrenamiento

Se trata de un transformer con arquitectura Mixture-of-Experts disperso: el modelo almacena 375B parametros y activa 23B por token, lo que reduce el coste computacional por token frente a un modelo denso del mismo tamano. El contexto nativo es de 524.288 tokens; segun la model card, el midtraining extiende la ventana hasta 512K y todos los checkpoints desde el final del midtraining soportan esa longitud.

Los datasets de entrenamiento declarados son IFM/TxT360-v2, IFM/Code-Reasoning, IFM/Math-Reasoning y IFM/Pretrain-Behaviors, y el autor publica el repositorio de datos (DATA_NAVIGATOR), el codigo de entrenamiento (xllm) y el de evaluacion (Eval360). No se especifican en la informacion disponible el numero total de tokens de entrenamiento, la composicion detallada del dataset ni si se aplicaron tecnicas concretas de RLHF o DPO. Destaca la publicacion de checkpoints intermedios para estudiar la evolucion de capacidades a lo largo del entrenamiento, y la existencia de un paper asociado con identificador arXiv 2611.21003.

## Capacidades

- Generacion de texto en ingles con razonamiento de largo horizonte.
- Uso de herramientas (tool calling) y function calling, con resultados destacados en benchmarks agenticos segun la model card.
- Operacion en terminal y flujos de trabajo agenticos multi-paso de largo horizonte.
- Razonamiento de codigo y matematicas, respaldado por los datasets Code-Reasoning y Math-Reasoning.
- Contexto de 512K tokens, adecuado para tareas que requieren mantener estado sobre documentos o sesiones extensas.
- Capacidades conversacionales (tag conversational en el Hub).
- No se declaran capacidades de vision, audio ni modo thinking explicito en la informacion disponible.

## Casos de uso

- Agentes de terminal automatizados: el modelo puede ejecutar bucles de accion-observacion sobre entornos de linea de comandos gracias a su soporte de tool calling y a los benchmarks agenticos reportados por el autor.
- Asistentes de programacion en repositorios grandes: con 512K tokens de contexto puede ingerir varios ficheros y trazas de error completos en una sola pasada, lo que facilita tareas de refactorizacion y depuracion multi-fichero.
- Automatizacion de flujos de trabajo largos (long-horizon): pipelines que encadenan decenas de pasos con estado persistente, donde un contexto corto obligaria a resumir y perder informacion.
- Atencion al cliente multi-turno: conversaciones extensas con historial completo y acceso a herramientas internas (consultas a bases de datos, gestion de incidencias) sin truncar el contexto.
- Analisis de documentacion tecnica y contractual: procesamiento de manuales o contratos de cientos de miles de tokens para extraccion de clausulas, resumenes y preguntas y respuestas sobre el documento.
- Generacion y revision de codigo en pipelines de CI/CD: integrable como componente de revision automatica o generacion de parches, con coste por token contenido al activar solo 23B parametros.
- Investigacion sobre entrenamiento de MoE: al publicarse checkpoints intermedios, datos y codigo, sirve como base para estudiar la evolucion de capacidades y reproducir recetas de entrenamiento.

## Benchmarks y rendimiento

La model card incluye una tabla comparativa con modelos abiertos (Nemotron 3 Ultra, Inkling, MiniMax-M3) y cerrados (GLM 5.2, GPT 5.6 Luna, GPT 5.6 Terra, Claude Sonnet5). En la informacion disponible solo se muestran las filas de recuento de parametros y el encabezado de la tabla; no se han podido extraer las puntuaciones numericas por benchmark.

| Modelo | Parametros | Tipo |
|---|---|---|
| K2-Horizon-375B-A23B | 375B | Abierto (Apache 2.0) |
| Nemotron 3 Ultra | 550B | Abierto |
| Inkling (xhigh) | 975B | Abierto |
| MiniMax-M3 | 428B | Abierto |
| GLM 5.2 (max) | 753B | Cerrado |
| GPT 5.6 Luna (max) | no disponible | Cerrado |
| GPT 5.6 Terra (high) | no disponible | Cerrado |
| Claude Sonnet5 (max) | no disponible | Cerrado |

No se han publicado en la informacion disponible las puntuaciones numericas de MMLU, HumanEval, GSM8K ni de los benchmarks agenticos citados.

## Requisitos de hardware

- VRAM estimada para inferencia: no disponible en la informacion proporcionada. Como referencia de orden de magnitud, los pesos en precision completa rondan los 700-760 GB (375B parametros), por lo que la inferencia requiere cuantizacion o despliegue multi-GPU.
- GPU recomendadas: no disponible. Por el tamano del modelo, el despliegue en produccion exigira nodos multi-GPU de clase H100/H200 o A100 de 80 GB, o bien cuantizacion agresiva.
- GPU de consumo: no cabe en GPU consumer (RTX 4090 de 24 GB) ni siquiera con cuantizacion de 4 bits, dado que los 375B parametros ocuparian del orden de 190 GB.
- Opciones de despliegue: la model card referencia transformers con custom_code; no se detallan integraciones con vLLM, llama.cpp, Ollama o TGI en la informacion disponible.
- Latencia y throughput: no disponibles.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Licencia | Disponibilidad |
|---|---|---|---|---|
| K2-Horizon-375B-A23B | 375B (23B activos) | 512K | Apache 2.0 | Pesos abiertos en Hugging Face |
| Nemotron 3 Ultra | 550B | no disponible | no disponible | Abierto segun la model card |
| MiniMax-M3 | 428B | no disponible | no disponible | Abierto segun la model card |
| GLM 5.2 | 753B | no disponible | no disponible | Cerrado |

La model card afirma que K2-Horizon-375B-A23B iguala o supera a modelos MoE abiertos de hasta 2,6 veces su tamano en benchmarks agenticos, y que es competitivo con modelos cerrados de frontera. No se dispone de las cifras concretas para verificar esa comparacion.

## Limitaciones y advertencias

- Idiomas: solo se declara ingles; el rendimiento en castellano u otros idiomas no esta documentado.
- Riesgo de alucinacion: no se reportan tasas de alucinacion en la informacion disponible; como en cualquier LLM, debe validarse en entornos de produccion.
- Sesgos: no se documentan sesgos conocidos en la model card.
- Contexto: aunque la ventana es de 512K tokens, no se detalla el rendimiento efectivo a longitudes cercanas al maximo.
- Licencia: Apache 2.0 permite uso comercial, pero conviene revisar las obligaciones de atribucion y las condiciones de los datasets de entrenamiento publicados.
- Hardware: el tamano de 375B parametros implica requisitos de infraestructura muy elevados; no es desplegable en equipos de consumo.
- Checkpoints intermedios: la model card advierte que los checkpoints intermedios se publican para estudio; no deben asumirse equivalentes al checkpoint final en calidad.
- No se dispone de informacion sobre cuantizaciones oficiales ni sobre soporte en motores de inferencia optimizados.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/IFM/K2-Horizon-375B-A23B
- Codigo de entrenamiento (xllm): https://github.com/ifm-ai/xllm
- Codigo de evaluacion (Eval360): https://github.com/ifm-ai/Eval360
- Repositorio de datos (DATA_NAVIGATOR): https://github.com/ifm-ai/DATA_NAVIGATOR
- Paper: arXiv 2611.21003
