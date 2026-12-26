# nativ-community/NVIDIA-Nemotron-Labs-Dory2.0-4B-5bit

## Resumen

NVIDIA Nemotron Labs Dory 2.0 4B en cuantizacion 5 bits es una conversion a MLX del checkpoint BF16 original de NVIDIA, publicada por la comunidad nativ-community. El modelo original esta disenado para generacion de texto en ingles y combina una arquitectura poco convencional: Gated DeltaProduct (un mecanismo de estado recurrente), atencion con grouped-query attention y activaciones squared ReLU, con un controlador de bucle que permite repetir las mismas 24 capas compartidas entre una y cuatro veces por token.

La relevancia de esta version concreta esta en el formato: 5 bits afines con grupo de 64 y solo 3,369 GB de pesos, lo que permite ejecutar un modelo de 4.120 millones de parametros en Apple Silicon mediante MLX y MLX-VLM. El contexto que NVIDIA especifica para el modelo original alcanza los 262.144 tokens, aunque las comprobaciones locales del autor de la conversion solo cubrieron prompts cortos.

Se trata de una cuantizacion de solo pesos: los embeddings, la cabeza de lenguaje, las proyecciones de atencion y las matrices feed-forward estan cuantizados, mientras que el controlador de bucles, adaptadores, proyecciones de compuerta y decaimiento, convoluciones, sesgos y pesos de normalizacion conservan BF16. La licencia del modelo original es OpenMDW 1.1 y la implementacion MLX se distribuye bajo MIT.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Gated DeltaProduct con grouped-query attention, squared ReLU y bucle recurrente de capas compartidas (1 a 4 pasadas por token) |
| Parametros totales | 4.120 millones (4,12 B) |
| Parametros activos | no disponible (no es un MoE; el control de computo es por numero de bucles, no por expertos) |
| Longitud de contexto | Hasta 262.144 tokens segun NVIDIA; las pruebas locales de esta conversion usaron prompts cortos |
| Tipos de cuantizacion | 5 bits afines, tamano de grupo 64, solo pesos |
| Idiomas soportados | Ingles (en) |
| Licencia | OpenMDW 1.1 (modelo y tokenizer); implementacion MLX bajo MIT |
| Formato de pesos | safetensors para MLX (libreria mlx); 3,369 GB en ficheros de peso |

Datos adicionales: tamano del repositorio 3,4 GB, pipeline text-generation, modelo base nvidia/NVIDIA-Nemotron-Labs-Dory2.0-4B-BF16, 87 descargas y 0 likes en el momento de la consulta, creado el 23 de diciembre de 2026.

## Arquitectura y entrenamiento

Dory 2.0 4B emplea Gated DeltaProduct como mecanismo de mezcla de secuencia, combinado con grouped-query attention y activaciones squared ReLU. El rasgo diferencial es el bucle recurrente: un bloque de 24 capas compartidas que el modelo puede recorrer de una a cuatro veces por token, con un controlador que decide cuantas pasadas aplicar. Menos bucles reducen el coste de computo; el valor por defecto es cuatro. Esta implementacion mantiene estados de atencion y recurrentes separados para cada bucle, y no incluye compartir KV del ultimo bucle ni decodificacion autoespeculativa.

En cuanto a la cuantizacion, se aplica cuantizacion de solo pesos a los embeddings de tokens, la cabeza de lenguaje, las proyecciones de atencion y las matrices feed-forward. Se mantienen en BF16 original el controlador de bucles y los adaptadores, la actualizacion de estado, el decaimiento GDP y las proyecciones de compuerta (a_proj, b_proj, z_proj), ademas de convoluciones, sesgos y pesos de normalizacion. La conversion se hizo directamente desde el checkpoint BF16 de NVIDIA mediante el port original de Dory para MLX-VLM, y paso comprobaciones de carga estricta, inferencia con prompt completo y con cache en uno a cuatro bucles, y prompts cortos de geografia y aritmetica en modo greedy con uno y cuatro bucles.

No se dispone de informacion sobre el numero de tokens de entrenamiento, la composicion del dataset ni si se aplicaron tecnicas de RLHF o DPO: no disponible en la informacion proporcionada.

## Capacidades

- Generacion de texto en ingles.
- Modo de razonamiento: se activa con la etiqueta enable_thinking en la plantilla de chat; la model card indica aumentar el limite de tokens en ese caso.
- Generacion de codigo y respuesta a preguntas, segun la descripcion del autor de la conversion.
- Aritmetica basica verificada en prompts cortos de prueba.
- Control de coste computacional por token mediante el numero de bucles recurrentes (1 a 4), ajustable en configuracion (n_recurrent_loops).
- Plantilla de chat de tipo conversacional con roles system, user y assistant.
- Capacidades de vision: aunque la libreria utilizada es MLX-VLM, la model card no describe ninguna capacidad multimodal; no disponible.
- Tool calling, function calling y comportamiento de agentes: no disponible en la informacion proporcionada.
- Multilingue: no, solo ingles.

## Casos de uso

- Razonamiento local en Mac: ejecutar un modelo de 4B con modo de razonamiento activable (enable_thinking) directamente en Apple Silicon sin enviar datos a la nube, gracias a un export MLX de 3,369 GB que cabe comodamente en memoria unificada.
- Asistente de codigo en portatil: generar y completar fragmentos de codigo en ingles con respuestas rapidas (n_recurrent_loops = 1 para una pasada unica) cuando la latencia importa mas que la profundidad de razonamiento.
- Respuesta a preguntas sobre documentacion tecnica en ingles: usar el contexto declarado de hasta 262.144 tokens para resumir o consultar manuales largos, siempre teniendo en cuenta que la precision en contexto largo no ha sido evaluada por el autor de la conversion.
- Clasificacion y transformacion de texto en lote: procesar grandes volumenes de texto en ingles en pipelines offline, aprovechando que el modelo cabe en memoria de un solo equipo y no requiere GPU dedicada.
- Prototipado de aplicaciones conversacionales: integrar la plantilla de chat con system prompt para experimentar con flujos multi-turno antes de moverlos a infraestructura de mayor escala.
- Evaluacion comparativa de arquitecturas recurrentes: investigar el compromiso entre precision y coste ajustando el numero de bucles (1 frente a 4) con la misma cache y prompt, util para estudios sobre eficiencia de modelos hibridos.
- Aritmetica y tareas de calculo sencillo verificadas de forma determinista: el autor comprobo prompts geograficos y aritmeticos cortos en modo greedy con temperatura 0, lo que sirve como prueba de humo en entornos de pruebas.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible. La model card indica explicitamente que la precision en contexto largo y el rendimiento en benchmarks no fueron evaluados, y solo refiere comprobaciones basicas de carga e inferencia con prompts cortos.

## Requisitos de hardware

- El repositorio ocupa 3,4 GB y los ficheros de peso suman 3,369 GB, de modo que el modelo entra en cualquier Mac con al menos unos 8 GB de memoria unificada, dejando margen para cache y tokens generados.
- Hardware objetivo principal: Apple Silicon. No se ha publicado soporte de esta conversion para CUDA, ROCm o CPU convencional.
- GPU dedicadas (A100, H100, RTX 4090): no aplicables a este export, que usa la libreria MLX; no disponible estimacion de VRAM para ellas.
- Despliegue: MLX-VLM desde el build con soporte nativo de Dory 2.0 (enlace al PR en GitHub), con mlx 0.33.0 y transformers 5.27.1 como versiones probadas. No se indica soporte en vLLM, llama.cpp, Ollama ni TGI.
- Latencia y throughput: no disponibles; el autor solo sugiere que usar un bucle (n_recurrent_loops = 1) reduce el computo y acelera la generacion.
- Nota importante: la model card advierte que el recuento de parametros no esta verificado, por lo que cualquier estimacion de VRAM basada en el mismo debe tomarse con cautela; la cifra fiable es el tamano de ficheros de peso (3,369 GB).

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Formato y ejecucion | Licencia | Rendimiento publicado |
|---|---|---|---|---|---|
| nativ-community/NVIDIA-Nemotron-Labs-Dory2.0-4B-5bit | 4,12 B (no verificado) | Hasta 262.144 tokens segun NVIDIA | MLX, 5 bits afines, 3,369 GB, Apple Silicon | OpenMDW 1.1 + MIT (implementacion) | No disponible |
| nvidia/NVIDIA-Nemotron-Labs-Dory2.0-4B-BF16 | no disponible en la informacion | Hasta 262.144 tokens | BF16, checkpoint original de NVIDIA | OpenMDW 1.1 | No disponible |
| Otros modelos de 4B en MLX de la comunidad | no disponible | no disponible | MLX | no disponible | no disponible |

Unica comparacion fiable: frente al checkpoint BF16 original de NVIDIA, esta version reduce el almacenamiento a 3,369 GB mediante cuantizacion 5 bits con grupo de 64, a cambio de renunciar a compartir KV en el ultimo bucle y a la decodificacion autoespeculativa. No hay datos publicados para comparar rendimiento con terceros.

## Limitaciones y advertencias

- Solo admite ingles; el resto de idiomas no esta soportado ni evaluado.
- Riesgo de alucinacion no cuantificado: no existen benchmarks publicados de este export, solo comprobaciones funcionales y prompts cortos con temperatura 0.
- Precision en contexto largo no evaluada, pese a que el modelo original declara hasta 262.144 tokens. No asumir calidad en ventanas muy largas sin validacion propia.
- El recuento de parametros no esta verificado; la model card lo advierte explicitamente, asi que el dimensionamiento de recursos debe basarse en el tamano de los ficheros de peso.
- Limitaciones de rendimiento del runtime MLX-VLM: no hay compartir KV del ultimo bucle ni decodificacion autoespeculativa, lo que puede reducir el throughput respecto a otras implementaciones.
- Requiere un build concreto de MLX-VLM (PR de Neywa-Labs) y versiones fijadas de mlx y transformers; la compatibilidad con versiones futuras no esta garantizada.
- Al cambiar n_recurrent_loops hay que descartar la cache: reutilizarla con otro numero de bucles produce resultados no validos.
- Licencia: el modelo y el tokenizer estan bajo OpenMDW 1.1, no una licencia permisiva clasica; revisar los terminos del fichero LICENSE antes de uso comercial. La implementacion MLX es MIT.
- La etiqueta de la libreria es MLX-VLM pero no se documentan capacidades de vision; no asumir funcionalidad multimodal.
- Poca traccion en la comunidad (87 descargas, 0 likes, publicado en diciembre de 2026): usar en produccion exige validacion independiente.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/nativ-community/NVIDIA-Nemotron-Labs-Dory2.0-4B-5bit
- Modelo base BF16: https://huggingface.co/nvidia/NVIDIA-Nemotron-Labs-Dory2.0-4B-BF16
- Revision concreta del checkpoint base usada en la conversion: https://huggingface.co/nvidia/NVIDIA-Nemotron-Labs-Dory2.0-4B-BF16/tree/d6a003a0790b0bf3b9b03a3b3f9e452b4b50d5be
- PR de soporte nativo de Dory 2.0 en MLX-VLM: https://github.com/Neywa-Labs/mlx-vlm/pull/3042
- Build probado de MLX-VLM: https://github.com/Neywa-Labs/mlx-vlm/archive/ec306b6dc43b2671f1ebe6a5c3aa9ee7de2e1dd6.zip
- Sitio del proyecto Nativ: https://runnativ.ai/
