# mradermacher/PYRAX-2.5-GGUF

## Resumen

PYRAX-2.5-GGUF es la version cuantizada en formato GGUF de PYRAX-2.5, un modelo de lenguaje orientado a codigo, correccion de errores y reparacion de codigo en multiples ficheros, distribuido por el usuario mradermacher a partir de los pesos originales de ZYR3/PYRAX-2.5. El paquete incluye once cuantizaciones estaticas de la familia GGUF (desde Q2_K hasta f16), lo que permite ejecutar el modelo en hardware de consumo y en entornos de servidor con llama.cpp, Ollama o motores compatibles con GGUF.

El modelo base cuenta con 4.022.468.096 parametros (aproximadamente 4.000 millones) y se distribuye bajo licencia Apache 2.0. La model card solo declara soporte para ingles (`language: en`) y etiqueta el modelo con casos de uso de codigo, Python, bug fixing, code repair, multi-file e instruction-following, dentro de la familia ZYR3 / ZYR-AI. El pipeline concreto no esta declarado en los metadatos del Hub, aunque los tags lo marcan como `conversational` y `endpoints_compatible`.

Es relevante ahora porque las cuantizaciones GGUF de 2 a 4 GB de peso permiten desplegar un modelo de 4.000 millones de parametros en portatiles y GPUs de gama media, y porque el modelo esta especializado en tareas de reparacion de codigo multi-fichero, un nicho donde la mayoria de los modelos genericos de este tamano rinden de forma irregular. La ficha recoge unicamente los datos disponibles en el Hub y en la model card; los datos de arquitectura fina, contexto e idiomas adicionales no estan disponibles.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | no disponible (modelo base de tipo transformer segun metadatos de transformers; no detallada en la model card) |
| Parametros totales | 4.022.468.096 (~4,0 mil millones) |
| Parametros activos | no aplica (no se indica que sea MoE) |
| Longitud de contexto | no disponible |
| Tipos de cuantizacion | Q2_K, Q3_K_S, Q3_K_M, Q3_K_L, IQ4_XS, Q4_K_S, Q4_K_M, Q5_K_S, Q5_K_M, Q6_K, Q8_0, f16 (11 cuantizaciones estaticas GGUF; no hay quants ponderados/imatriz disponibles por el momento) |
| Idiomas soportados | ingles (declarado en la model card como `en`) |
| Licencia | Apache 2.0 |
| Formato de pesos | GGUF (cuantizaciones estaticas); el modelo base ZYR3/PYRAX-2.5 esta en formato transformers |

Tabla de cuantizaciones disponibles en el repositorio (tamano en GB):

| Enlace | Tipo | Tamano (GB) | Nota |
|---|---|---|---|
| PYRAX-2.5.Q2_K.gguf | Q2_K | 1,8 | - |
| PYRAX-2.5.Q3_K_S.gguf | Q3_K_S | 2,0 | - |
| PYRAX-2.5.Q3_K_M.gguf | Q3_K_M | 2,2 | calidad inferior |
| PYRAX-2.5.Q3_K_L.gguf | Q3_K_L | 2,3 | - |
| PYRAX-2.5.IQ4_XS.gguf | IQ4_XS | 2,4 | - |
| PYRAX-2.5.Q4_K_S.gguf | Q4_K_S | 2,5 | rapida, recomendada |
| PYRAX-2.5.Q4_K_M.gguf | Q4_K_M | 2,6 | rapida, recomendada |
| PYRAX-2.5.Q5_K_S.gguf | Q5_K_S | 2,9 | - |
| PYRAX-2.5.Q5_K_M.gguf | Q5_K_M | 3,0 | - |
| PYRAX-2.5.Q6_K.gguf | Q6_K | 3,4 | muy buena calidad |
| PYRAX-2.5.Q8_0.gguf | Q8_0 | 4,4 | rapida, mejor calidad |
| PYRAX-2.5.f16.gguf | f16 | 8,2 | 16 bits por peso, sobredimensionada |

## Arquitectura y entrenamiento

La model card de la cuantizacion no documenta la arquitectura interna del modelo base: no se especifica si se trata de un transformer denso, un modelo hibrido o un MoE, ni se detallan la dimension oculta, el numero de capas o de cabezas de atencion. Los metadatos del Hub indican `library_name: transformers` y un total de 4.022.468.096 parametros, lo que sitúa al modelo en la franja de 4.000 millones de parametros.

Tampoco esta disponible informacion sobre el numero de tokens de entrenamiento, la composicion del dataset, ni si se aplicaron tecnicas de alineacion como RLHF, DPO o instruction tuning especifico. Los tags sugieren un enfoque de instruction-following y de reparacion de codigo en multiples ficheros, pero no hay detalle tecnico del proceso. Esta cuantizacion se ha generado como un conjunto de quants estaticos del modelo base ZYR3/PYRAX-2.5, sin quants ponderados (imatriz) disponibles por el momento; el autor indica que podrian solicitarse mediante una discusion comunitaria. La model card incluye la informacion de proceso de cuantizacion: `quantize_version: 2`, `output_tensor_quantised: 1`, `convert_type: hf`.

## Capacidades

- Generacion de codigo en Python y reparacion de errores (bug fixing, code repair), segun los tags de la model card.
- Trabajo sobre multiples ficheros (multi-file code tasks), segun los tags declarados.
- Seguimiento de instrucciones (instruction-following) en ingles.
- Conversacion multi-turno (tag `conversational`).
- Compatibilidad con endpoints de inferencia (tag `endpoints_compatible`).
- Ejecucion local mediante GGUF con llama.cpp, Ollama o motores compatibles.

No hay informacion disponible sobre soporte de tool calling, function calling, agentes, razonamiento multi-paso, matemáticas, vision, audio ni idiomas distintos del ingles.

## Casos de uso

- Asistente de reparacion de errores en pipelines de CI: el modelo puede recibir el diff de un pull request y el mensaje de error del test, y generar un parche. Su especializacion declarada en bug fixing y multi-file encaja con este flujo y las cuantizaciones Q4_K_S (2,5 GB) permiten ejecutarlo en el propio servidor de CI sin GPU dedicada.
- Revision de codigo automatizada en repositorios grandes: al estar especializado en code repair y multi-file, permite analizar un conjunto de ficheros modificados y proponer correcciones, con la ventaja de que los cuants Q4_K_M y Q5_K_M caben en GPUs de consumo.
- Autocompletado y generacion de codigo en editores locales: con la cuantizacion Q4_K_S (2,5 GB) o Q3_K_M (2,2 GB) el modelo se puede cargar en un portatil con CPU y 8-16 GB de RAM, usando llama.cpp u Ollama como backend.
- Prototipado de agentes de codigo en local: el tag `conversational` sugiere uso conversacional; con un coste de memoria bajo (2-4 GB en cuantizacion) se puede integrar en un bucle de agente que edita ficheros de forma iterativa.
- Servicio de inferencia low-cost para aplicaciones de programacion: con Q8_0 (4,4 GB) o f16 (8,2 GB) se puede servir en una GPU de 8-16 GB y exponerlo mediante una API compatible con OpenAI usando llama.cpp server o vLLM (con soporte GGUF).
- Evaluacion comparativa y reproduccion de resultados: el paquete de cuantizaciones permite reproducir experimentos en distintas precisiones y medir degradacion de calidad, util para investigadores que comparan modelos de 4.000 millones de parametros.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible.

La model card solo incluye una referencia grafica generica del autor ikawrakow sobre perplejidad de distintos tipos de cuantizacion, sin cifras concretas de MMLU, HumanEval, GSM8K ni otros.

## Requisitos de hardware

- VRAM estimada para inferencia: entre aproximadamente 2 GB (Q2_K, 1,8 GB de pesos) y 5 GB (Q8_0, 4,4 GB de pesos) para cuantizaciones tipicas; f16 requiere unos 9-10 GB al sumar overhead. Los tamanos de fichero son los publicados; la VRAM real depende de la longitud de contexto y del runtime.
- GPU recomendadas:
  - Para inferencia local de calidad: RTX 3060 12 GB, RTX 4070, RTX 4090 (cualquiera de ellas admite Q6_K, Q8_0 y f16).
  - Para servidor: A100, H100 o L40S si se busca alto throughput; sobre un A10G de 24 GB se puede servir con Q8_0 o f16.
- Compatibilidad con GPU de consumo: si. Con Q4_K_M (2,6 GB) o Q5_K_M (3,0 GB) cabe en GPUs de 4-8 GB como GTX 1650 4 GB (con cuantizaciones Q3/Q4), RTX 3050 8 GB, RTX 4060 8 GB; los cuants Q2/Q3 de 1,8-2,3 GB caben incluso en iGPUs con 4 GB compartidos.
- Opciones de despliegue: llama.cpp (referencia para GGUF), Ollama, LM Studio, TGI con soporte GGUF, vLLM (soporte GGUF), y servidores GGUF compatibles con la API de OpenAI. La model card recomienda consultar los README de TheBloke para gestionar ficheros multiparte si aplica.
- Latencia y throughput estimados: no disponibles en la informacion proporcionada. Dependeran de la cuantizacion, del runtime y del hardware; no se publican cifras.

## Comparativa con modelos similares

No se dispone de datos de rendimiento del modelo en la informacion proporcionada, por lo que la comparativa se limita a datos estructurales verificables. Los modelos siguientes se proponen como referencia de categoria (modelos de codigo de aproximadamente 4.000 millones de parametros con cuantizaciones GGUF bajo licencia permisiva), sin datos de benchmark comparados.

| Modelo | Parametros | Contexto | Licencia | Formatos | Datos en esta ficha |
|---|---|---|---|---|---|
| PYRAX-2.5-GGUF (este) | 4.022.468.096 | no disponible | Apache 2.0 | GGUF (11 quants) | Si |
| Modelos de codigo abiertos de ~4B con GGUF | no disponible | no disponible | variable | GGUF | no disponible |

No se han incluido cifras comparativas de MMLU, HumanEval o GSM8K porque no constan en la informacion disponible; cualquier comparacion numerica seria no verificable.

## Limitaciones y advertencias

- Solo hay idioma declarado: ingles. No consta soporte verificado de castellano ni de otros idiomas, por lo que no es apto para tareas multilingues sin evaluacion previa.
- No se dispone de informacion sobre la longitud de contexto; si el modelo base tiene ventanas cortas, podria degradarse en tareas multi-fichero grandes.
- Riesgo de alucinacion: no consta informacion sobre alineacion (RLHF/DPO) ni evaluaciones de fidelidad, por lo que hay que verificar las correcciones de codigo antes de aplicarlas en produccion.
- Sesgos: no se documentan evaluaciones de sesgo ni composicion del dataset; no hay garantias sobre sesgos de genero, origen o sesgo linguistico.
- Calidad de las cuantizaciones: la propia model card advierte de que Q3_K_M tiene "lower quality" y de que IQ4_XS suele ser preferible a cuants no IQ de tamano parecido. Para tareas de codigo sensible se recomienda Q5_K_M, Q6_K u Q8_0.
- No hay quants ponderados o imatriz disponibles en el momento de la ficha; solo estaticas.
- Licencia Apache 2.0: permite uso comercial con obligaciones de atribucion y aviso de licencia; no constan restricciones adicionales en la model card.
- El pipeline no esta declarado en el Hub; la integracion con librerias (transformers, llama.cpp) debe validarse por el usuario.
- Los metadatos no confirman que la cuantizacion haya sido validada con tests funcionales; el autor no aporta resultados de evaluacion de calidad de cada quant.

## Enlaces

- Repositorio Hugging Face de la cuantizacion: https://huggingface.co/mradermacher/PYRAX-2.5-GGUF
- Modelo base: https://huggingface.co/ZYR3/PYRAX-2.5
- Pagina de resumen y descargas del autor: https://hf.tst.eu/model#PYRAX-2.5-GGUF
- README de referencia de TheBloke para uso de GGUF: https://huggingface.co/TheBloke/KafkaLM-70B-German-V0.1-GGUF
- Guia del autor sobre tipos de cuantizacion (blog de Artefact2): https://gist.github.com/Artefact2/b5f810600771265fc1e39442288e8ec9
- Graph de comparativa de perplejidad por cuantizacion: https://www.nethype.de/huggingface_embed/quantpplgraph.png
- Preguntas frecuentes y solicitudes de cuantizacion: https://huggingface.co/mradermacher/model_requests
