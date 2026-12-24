# FlagRelease/GLM-5.4-INT8-iluvatar-FlagOS

## Resumen

GLM-5.4-INT8-iluvatar-FlagOS es una distribucion cuantizada a 8 bits del modelo GLM-5.4 de Zhipu, publicada por la comunidad FlagRelease dentro del ecosistema FlagOS. El modelo original es el buque insignia de Zhipu y el primero en emplear una arquitectura Loop Transformer recurrente, que ejecuta dos rondas de computo recurrente sobre las 28 capas centrales de la red para aumentar la profundidad computacional efectiva sin incrementar el numero de parametros. Segun la documentacion del autor, alcanza capacidad de un modelo de 2-3 billones de parametros con un tamano de 750B.

Esta variante concreta esta adaptada para su despliegue sobre aceleradores Iluvatar BI-V150 de 32 GB mediante la pila de software FlagOS (FlagGems, FlagTree, vllm-plugin-FL y vLLM), e incluye imagenes de contenedor e instrucciones de despliegue listas para produccion en configuraciones multi-nodo. Su relevancia radica en que habilita la inferencia de un modelo de 750B en hardware no NVIDIA, un caso de uso creciente para despliegues privados y soberania de computo.

El repositorio ocupa 767,7 GB con pesos en formato safetensors cuantizados a 8 bits mediante compressed-tensors, y la licencia es Apache 2.0.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Loop Transformer recurrente (dos rondas de computo recurrente sobre las 28 capas centrales) |
| Parametros totales | 753.985.860.610 (aproximadamente 754B) |
| Parametros activos | no disponible (no se indica que sea MoE) |
| Longitud de contexto | no disponible en la model card; la configuracion de ejemplo usa MAX_LEN=20480 |
| Tipos de cuantizacion | 8 bits (compressed-tensors, esquema W8A8 segun los pesos de referencia) |
| Idiomas soportados | zh, en |
| Licencia | apache-2.0 |
| Formato de pesos | safetensors (142 shards, 705,1 GiB) |

## Arquitectura y entrenamiento

GLM-5.4 emplea una arquitectura Loop Transformer: las 28 capas intermedias de la red se ejecutan dos veces de forma recurrente, lo que extiende la profundidad computacional efectiva sin anadir parametros. El modelo tiene aproximadamente 754B de parametros y, segun Zhipu, iguala la capacidad de modelos de 2-3 billones de parametros. La adaptacion publicada por FlagRelease es una cuantizacion W8A8 en formato compressed-tensors, con pesos distribuidos en 142 shards que suman 705,1 GiB.

No se dispone de informacion sobre el numero de tokens de entrenamiento, la composicion del dataset ni si se aplicaron tecnicas de RLHF o DPO. La model card tampoco detalla innovaciones adicionales como decodificacion especulativa o atencion lineal. La documentacion si menciona que el modelo combina de forma sinergica generacion de codigo y comprension visual, lo que amplia el alcance del codigo generalizado hacia tareas como creacion de video, desarrollo de juegos, modelado 3D y diseno mecanico.

## Capacidades

- Generacion de texto y razonamiento en chino e ingles.
- Generacion de codigo, con enfasis declarado en programacion visual, recreacion visual y tareas de horizonte largo.
- Llamada a herramientas profesionales (tool calling) para ejecutar tareas complejas de codigo.
- Capacidad de vision: la model card cita comprension visual como parte de la sinergia con generacion de codigo.
- Modo de razonamiento con etiquetas think, segun la respuesta de ejemplo de la documentacion.
- Capacidades agenticas y de razonamiento multi-paso implicitamente soportadas por el enfasis en tareas de horizonte largo.
- Soporte multilingue limitado a chino e ingles.

## Casos de uso

- Generacion de codigo en produccion: el modelo puede integrarse en pipelines de CI/CD mediante su soporte de tool calling, generando y validando codigo en tareas de programacion visual y de horizonte largo.
- Desarrollo de videojuegos asistido: gracias a la combinacion de generacion de codigo y comprension visual, puede generar logica de juego y activos visuales en un mismo flujo de trabajo.
- Modelado 3D y diseno mecanico: la model card destaca su uso para escribir codigo que invoca herramientas especializadas en estas areas, lo que permite automatizar tareas de diseno parametrico.
- Creacion de video automatizada: el modelo puede orquestar herramientas de generacion de video a traves de llamadas a funciones, reduciendo la intervencion manual en el pipeline.
- Despliegue privado en hardware no NVIDIA: la adaptacion para Iluvatar BI-V150 con FlagOS permite ejecutar un modelo de 750B en infraestructura alternativa a NVIDIA, util en entornos con requisitos de soberania de computo.
- Servicio de inferencia a gran escala: la documentacion incluye configuracion multi-nodo con Ray, TP16+PP3 y vLLM, orientada a servicios de inferencia empresariales con Token Factory sobre nodos Ascend 910C.
- Atencion al cliente y asistentes conversacionales en chino e ingles: el modelo soporta conversaciones multi-turno, aunque el contexto efectivo de la configuracion de ejemplo es de 20.480 tokens.

## Benchmarks y rendimiento

La model card menciona una evaluacion en un benchmark practico de codigo de 200 casos de Zhipu, con resultados destacados en programacion visual, recreacion visual y tareas de horizonte largo, pero no se publican cifras concretas. Tampoco se incluyen resultados de MMLU, HumanEval, GSM8K ni comparativas numericas con otros modelos.

No se han publicado resultados de benchmarks en la informacion disponible.

## Requisitos de hardware

- VRAM estimada: los pesos cuantizados a 8 bits ocupan 705,1 GiB, por lo que la inferencia requiere al menos esa capacidad agregada mas margen para KV cache y activaciones.
- Configuracion de referencia: 48 GPU Iluvatar BI-V150 de 32 GB (3 nodos x 16 tarjetas), con TP16 y PP3.
- GPU recomendadas: Iluvatar BI-V150 es el hardware validado en esta distribucion. No se documentan configuraciones para A100, H100 ni RTX 4090.
- No cabe en GPU de consumo: el tamano de 705,1 GiB descarta cualquier tarjeta consumer.
- Opciones de despliegue: vLLM 0.32.0 con vllm-plugin-FL, FlagGems, FlagTree y Ray para orquestacion multi-nodo. La documentacion proporciona una imagen Docker (`harbor.baai.ac.cn/flagrelease-public/vllm-plugin-fl:v0.32.0-iluvatar-ci-glm5.4-1119-w8a8-20261222`) y scripts de arranque.
- Parametros de servicio de ejemplo: MAX_LEN=20480, MAX_NUM_SEQS=16, MAX_NUM_BATCHED_TOKENS=2048, GPU_UTIL=0.90, block-size 64, sin prefix caching, con cudagraph en modo FULL_DECODE_ONLY.
- Latencia y throughput: no disponibles.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Licencia | Hardware validado | Notas |
|---|---|---|---|---|---|
| GLM-5.4-INT8-iluvatar-FlagOS | ~754B | no disponible (ejemplo: 20480) | Apache 2.0 | Iluvatar BI-V150 | Cuantizacion W8A8, adaptacion FlagOS |
| GLM-5.4 (original Zhipu) | ~750B | no disponible | no disponible | no disponible | Arquitectura Loop Transformer, referencia de la adaptacion |
| Alternativas de tamano similar | no disponible | no disponible | no disponible | no disponible | No se proporcionan datos de modelos comparables en la informacion disponible |

No se dispone de datos suficientes para una comparativa numerica con modelos de la misma categoria.

## Limitaciones y advertencias

- Sesgos conocidos: no se documentan en la model card.
- Riesgo de alucinacion: inherente a los modelos de lenguaje; no se aportan evaluaciones especificas.
- Idiomas: solo chino e ingles; no hay soporte declarado para castellano.
- Contexto: la configuracion de ejemplo limita MAX_LEN a 20.480 tokens; no se especifica la longitud de contexto nativa del modelo.
- Restricciones de licencia: Apache 2.0 permite uso comercial, pero conviene verificar las condiciones del modelo original de Zhipu y de las dependencias de la pila FlagOS.
- Hardware muy especifico: la distribucion esta validada unicamente sobre Iluvatar BI-V150 con versiones concretas de CoreX, PyTorch, vLLM y FlagGems; cualquier cambio de version puede romper la compatibilidad.
- Complejidad operativa: el despliegue requiere 3 nodos, Ray, particionado PP personalizado (26,56,24), listas negras de operadores de FlagGems y timeouts ajustados; tras un fallo es obligatorio reiniciar Ray y limpiar /tmp/ray.
- Repositorio muy grande (767,7 GB) y con 0 descargas y 0 likes en el momento de la consulta, lo que sugiere una publicacion muy reciente y poca validacion comunitaria.
- La model card no documenta el proceso de entrenamiento ni evaluaciones de seguridad.

## Enlaces

- Hugging Face: https://huggingface.co/FlagRelease/GLM-5.4-INT8-iluvatar-FlagOS
- Imagen Docker: harbor.baai.ac.cn/flagrelease-public/vllm-plugin-fl:v0.32.0-iluvatar-ci-glm5.4-1119-w8a8-20261222
- AnythingLLM: https://anythingllm.com/
