# domyn/Domyn-Edge-Teacher-IF-delooped-GGUF

## Resumen

Domyn-Edge-Teacher-IF-delooped GGUF es la version cuantizada en formato GGUF del checkpoint de post-entrenamiento Instruction Following (Teacher) del modelo Domyn-Edge, un modelo de aproximadamente 4.000 millones de parametros (3.928.787.968 segun los metadatos del Hub) que el laboratorio Domyn esta publicando de forma progresiva y que, en el momento de la publicacion de esta ficha, se encuentra en fase de post-entrenamiento. El repositorio lo mantiene el propio autor (domyn) y esta pensado para su uso con llama.cpp y el ecosistema GGUF, incluyendo Ollama y cualquier runtime compatible con este formato.

El modelo resuelve tareas de generacion de texto conversacional con enfasis en seguimiento de instrucciones y function calling, y esta etiquetado como compatible con endpoints. Su relevancia practica radica en que ofrece un checkpoint de 4B con licencia Apache 2.0, soporte para trece idiomas (entre ellos castellano) y un conjunto amplio de cuantizaciones (desde BF16 sin perdida hasta IQ2_XS de 1,2 GiB), lo que permite desplegarlo en hardware de consumo como un Apple M4 Pro de 24 GiB de RAM o GPUs con poca VRAM.

La cuantizacion se ha realizado con el flujo estandar de llama.cpp (`llama-imatrix` + `llama-quantize`) sobre un subconjunto calibrado del mix de SFT del propio autor, con una distribucion de categorias que cubre instruction following, agentic, multilingue, codigo, matematicas, STEM, SWE y finanzas.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer (no se detalla en la informacion disponible; el nombre "delooped" sugiere una variante con capas desenrolladas o compartidas, pero no se especifica) |
| Parametros totales | 3.928.787.968 (~3,9B) |
| Parametros activos | No disponible (no se indica que sea MoE) |
| Longitud de contexto | No disponible en la model card; las evaluaciones de memoria y rendimiento se realizan hasta 65.536 tokens de contexto |
| Tipos de cuantizacion | BF16 (sin perdida), Q8_0, Q6_K, Q5_K_M, Q4_K_M, Q4_0, IQ4_XS, Q3_K_M, IQ3_XS, Q2_K, IQ2_XS |
| Idiomas soportados | it, en, es, ru, de, fr, pt, nl, zh, ja, ar, id, tr (13 idiomas) |
| Licencia | Apache 2.0 |
| Formato de pesos | GGUF (conversion sin perdida a BF16 y variantes cuantizadas con llama.cpp) |

## Arquitectura y entrenamiento

La informacion disponible no detalla la arquitectura interna mas alla de que se trata de un modelo de 3,9B de parametros en formato GGUF y que el checkpoint deriva de `domyn/Domyn-Edge-Teacher-IF-delooped`. El sufijo "delooped" y la denominacion "Teacher" indican que forma parte de un pipeline de post-entrenamiento con destilacion o generacion de datos sinteticos, pero no se publican en la model card detalles sobre numero de capas, dimensiones, atencion, ni sobre el volumen de tokens de preentrenamiento o si hubo RLHF/DPO.

Lo que si se documenta es el proceso de cuantizacion: se genero una matriz de importancia con `llama-imatrix` sobre un dataset de calibracion de 1.500 documentos (10,7M de tokens) extraido del mix de SFT `domyn/Domyn-Edge-SFT-Mix`, con la siguiente distribucion por categoria: instruction following (38,8% de documentos, 13,7% de tokens), agentic (22,3% / 20,5%), multilingue (9,7% / 12,2%), codigo (8,7% / 19,4%), matematicas (7,8% / 16,9%), STEM (4,9% / 3,2%), SWE (1,9% / 8,5%), finanzas (0,7% / 2,9%) y otros (5,1% / 2,7%). La matriz se calculo con contexto de 16.384 tokens (`-c 16384`) y despues se aplico `llama-quantize` para cada variante.

## Capacidades

- Generacion de texto conversacional multi-turno en 13 idiomas, incluido castellano.
- Seguimiento de instrucciones (instruction following), que es el eje del checkpoint.
- Function calling / tool calling, segun las etiquetas del repositorio.
- Razonamiento agentico y multi-paso: la categoria "agentic" representa el 20,5% de los tokens del dataset de calibracion, lo que indica cobertura especifica en tareas de agente.
- Generacion de codigo y tareas de SWE (la categoria de codigo supone el 19,4% de los tokens de calibracion y SWE el 8,5%).
- Matematicas y STEM (16,9% y 3,2% de tokens de calibracion respectivamente).
- Capacidades multilingues: italiano, ingles, castellano, ruso, aleman, frances, portugues, neerlandes, chino, japones, arabe, indonesio y turco.
- Capacidad conversacional y compatibilidad con endpoints (etiqueta `endpoints_compatible`).
- No se documentan capacidades de vision, audio ni modo de razonamiento explicito (etiquetas think) en la informacion disponible.

## Casos de uso

- Atencion al cliente automatizada: el modelo puede gestionar conversaciones multi-turno en castellano y otros doce idiomas con un checkpoint de 4B cuantizado a Q4_K_M (2,3 GiB), lo que permite desplegarlo en servidores modestos o incluso en portatiles con GPU integrada, manteniendo latencias interactivas.
- Asistentes de codigo en local: con el 19,4% de tokens de codigo en la calibracion y soporte de function calling, puede integrarse en editores o pipelines de CI/CD para autocompletado, generacion de tests o explicacion de fragmentos, ejecutandose en una RTX 4090 o en un Apple M4 Pro sin depender de la nube.
- Agentes autonomos de varios pasos: la cobertura agentica del dataset de calibracion (20,5% de tokens) y el soporte de tool calling lo hacen adecuado para orquestar llamadas a APIs, consultas a bases de datos o flujos de automatizacion con un modelo pequeno y de bajo coste.
- Procesamiento documental multilingue: con trece idiomas soportados y ventanas de contexto que en las pruebas de memoria llegan a 65.536 tokens, puede usarse para resumen, extraccion de entidades o clasificacion de documentos en entornos corporativos europeos.
- Despliegue en dispositivos de borde: las variantes IQ3_XS (1,6 GiB) e IQ2_XS (1,2 GiB) permiten ejecutar el modelo en Raspberry Pi, moviles o mini-PC con poca RAM, a cambio de una perdida de precision que el autor aun esta evaluando.
- Generacion de datos sinteticos y destilacion: al ser un checkpoint "Teacher" de instruction following, encaja como generador de pares instruccion-respuesta para entrenar modelos mas pequenos o para aumentar datasets de SFT en dominios concretos.
- Chatbot de soporte interno con function calling: puede conectarse a herramientas internas (calendario, ticketing, busqueda) mediante el soporte de tool calling y desplegarse con llama.cpp u Ollama en una infraestructura on-premise con licencia Apache 2.0.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks de precision (MMLU, HumanEval, GSM8K, etc.) en la informacion disponible; el autor indica que la evaluacion de la precision de las principales cuantizaciones esta en curso y se actualizara.

Si se publican datos de eficiencia medidos con `llama-bench` en un Apple M4 Pro con 24 GiB de RAM, todas las capas en GPU (Metal), flash attention activado y cache KV en F16:

| Cuantizacion | pp512 | tg128 | pp512 @ d4096 | tg128 @ d4096 | pp512 @ d16384 | tg128 @ d16384 |
|---|---:|---:|---:|---:|---:|---:|
| BF16 | 718,8 | 30,7 | 567,6 | 28,6 | 360,9 | 23,9 |
| Q8_0 | 710,3 | 53,2 | 558,8 | 47,3 | 350,3 | 35,6 |
| Q6_K | 671,4 | 60,6 | 532,8 | 53,3 | 341,0 | 39,0 |
| Q5_K_M | 631,8 | 50,6 | 502,0 | 45,2 | 330,5 | 34,5 |
| Q4_K_M | 678,2 | 74,6 | 541,9 | 64,1 | 346,3 | 44,4 |
| Q4_0 | 711,6 | 83,8 | 562,8 | 70,4 | 349,9 | 47,1 |
| IQ4_XS | 693,9 | 70,0 | 551,1 | 60,6 | 350,3 | 42,7 |
| Q3_K_M | 650,2 | 51,8 | 523,5 | 46,5 | 337,4 | 35,3 |
| IQ3_XS | 688,5 | 65,0 | 547,2 | 57,4 | 351,2 | 41,0 |
| Q2_K | 666,4 | 62,3 | 534,1 | 54,1 | 344,3 | 39,5 |
| IQ2_XS | 698,3 | 68,4 | 545,2 | 59,2 | 342,2 | 41,9 |

El autor observa que en el M4 Pro la generacion esta limitada por el ancho de banda de memoria en los ficheros grandes, de modo que Q8_0 y Q6_K son mucho mas rapidos que BF16; alrededor de 4 bits el coste de decodificar los pesos se iguala al de leerlos, por lo que Q4_K_M y Q4_0 son las variantes mas rapidas, mientras que Q5_K_M y las cuantizaciones de 2-3 bits resultan mas lentas porque su formato es mas costoso de decodificar.

## Requisitos de hardware

- VRAM/RAM estimada para inferencia: los tamanos de fichero publicados van de 7,3 GiB (BF16) a 1,2 GiB (IQ2_XS); Q8_0 ocupa 3,9 GiB, Q4_K_M 2,3 GiB y Q4_0 2,1 GiB. La memoria total (GPU + host) medida con `llama-fit-params`, todas las capas en GPU, flash attention y cache KV en F16, es de 8,6 GiB para BF16 a 4.096 tokens de contexto y 11,4 GiB a 32.768 tokens; el resto de filas de la tabla de memoria no aparece completo en la informacion disponible.
- GPU recomendadas: no se especifican modelos concretos; el autor aporta mediciones en un Apple M4 Pro con 24 GiB de RAM (Metal). Por tamano, el modelo cabe holgadamente en RTX 4090, RTX 3090, A100, H100 y GPUs con 8-12 GiB de VRAM en cuantizaciones de 4 bits o inferiores.
- Cabe en GPU de consumo: si, en cualquier GPU con 4-8 GiB de VRAM usando Q4_K_M, Q4_0 o IQ4_XS; las variantes de 2-3 bits permiten incluso GPUs de 4 GiB o menos.
- Opciones de despliegue: llama.cpp (formato nativo), Ollama, y cualquier runtime compatible con GGUF (por ejemplo, servidores basados en llama.cpp); la model card no menciona vLLM ni TGI.
- Latencia y throughput: en Apple M4 Pro con Metal, Q4_0 alcanza 83,8 tokens/s en generacion (tg128) y 711,6 tokens/s en procesamiento de prompt (pp512); Q4_K_M llega a 74,6 tokens/s en tg128. Con contexto prellenado de 16.384 tokens, Q4_0 mantiene 47,1 tokens/s de generacion. BF16 cae a 30,7 tokens/s en tg128.

## Comparativa con modelos similares

No se dispone de datos de benchmarks de precision del modelo, por lo que la comparativa se limita a caracteristicas estructurales frente a alternativas de tamano similar en el ecosistema GGUF.

| Modelo | Parametros | Contexto | Licencia | Formato GGUF | Notas |
|---|---|---|---|---|---|
| Domyn-Edge-Teacher-IF-delooped | ~3,9B | No disponible (evaluado hasta 65.536) | Apache 2.0 | Si (BF16 a IQ2_XS) | 13 idiomas, function calling, checkpoint en post-entrenamiento |
| Llama 3.2 3B Instruct | 3,2B | 128K | Llama 3.2 Community License | Si | Amplia adopcion, ecosistema maduro |
| Qwen2.5 3B Instruct | 3,1B | 32K | Apache 2.0 | Si | Buen rendimiento en codigo y matematicas |
| Gemma 2 2B Instruct | 2,6B | 8K | Gemma Terms of Use | Si | Contexto mas corto, licencia con restricciones |

La comparativa de rendimiento frente a estos modelos no esta disponible porque el autor aun no ha publicado resultados de benchmarks de precision.

## Limitaciones y advertencias

- El checkpoint esta en fase de post-entrenamiento ("WiP") y la evaluacion de precision de las cuantizaciones esta en curso; los resultados pueden cambiar.
- No se han publicado benchmarks de precision, por lo que no es posible verificar el rendimiento real en tareas como MMLU, HumanEval o GSM8K antes de desplegarlo.
- Riesgo de alucinacion: no se documenta ninguna mitigacion especifica ni tasas de alucinacion medidas.
- La longitud de contexto no esta declarada en la model card; aunque las pruebas de memoria llegan a 65.536 tokens, no se garantiza calidad en ventanas largas.
- Las cuantizaciones de 2-3 bits (Q2_K, IQ2_XS, IQ3_XS) pueden degradar notablemente la calidad; el autor no ha publicado aun la evaluacion de precision que lo cuantifique.
- El rendimiento medido corresponde a Apple M4 Pro con Metal; en otras plataformas (CUDA, CPU) los numeros pueden diferir.
- Licencia Apache 2.0: permite uso comercial sin restricciones adicionales, pero conviene revisar los terminos del modelo base y del dataset de SFT asociado.
- El nombre "delooped" sugiere una arquitectura modificada respecto a un transformer estandar; al no documentarse, puede haber incompatibilidades con herramientas que asuman una arquitectura convencional.
- El repositorio tiene 0 descargas y 0 likes en el momento de la consulta, lo que indica que es un lanzamiento muy reciente y sin validacion de la comunidad.

## Enlaces

- Repositorio GGUF: https://huggingface.co/domyn/Domyn-Edge-Teacher-IF-delooped-GGUF
- Checkpoint base: https://huggingface.co/domyn/Domyn-Edge-Teacher-IF-delooped
- Coleccion Domyn-Edge: https://huggingface.co/collections/domyn/domyn-edge
- Dataset de SFT usado para calibracion: https://huggingface.co/datasets/domyn/Domyn-Edge-SFT-Mix
