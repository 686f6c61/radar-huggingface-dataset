# mradermacher/Kimi-Linear-48B-A3B-Think-GGUF

## Resumen

Kimi-Linear-48B-A3B-Think-GGUF es la distribucion en formato GGUF del modelo Kimi-Linear-48B-A3B-Think, un modelo de lenguaje de tipo mezcla de expertos (MoE) con 49.122.681.728 parametros totales (aproximadamente 49,1 mil millones) y 3 mil millones de parametros activos por token (la designacion A3B del nombre asi lo indica). El modelo base fue publicado por el usuario ossiaCadenza y esta etiquetado como un modelo de razonamiento con modo thinking, uso de herramientas y resultado de un proceso de destilacion. La cuantizacion corre a cargo de mradermacher, un conocido distribuidor de versiones GGUF para llama.cpp.

La relevancia de esta ficha radica en que permite ejecutar un modelo MoE de casi 50 mil millones de parametros en hardware de consumo mediante cuantizaciones de 2 a 8 bits, con tamanos que van desde 18,1 GB (Q2_K) hasta 52,3 GB (Q8_0). Al activar solo unos 3 mil millones de parametros por token, el coste computacional por token es bajo en comparacion con un modelo denso del mismo tamano total, lo que lo hace atractivo para despliegues locales con requisitos moderados de VRAM.

La informacion disponible no detalla la longitud de contexto, los idiomas soportados mas alla del ingles ni los datos de entrenamiento. La licencia es MIT, lo que facilita el uso comercial, y el modelo se distribuye principalmente para su uso con llama.cpp y otros runners compatibles con GGUF.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Mezcla de expertos (MoE), segun la designacion A3B del nombre; detalles de capas no disponibles |
| Parametros totales | 49.122.681.728 (aproximadamente 49,1 mil millones) |
| Parametros activos | Aproximadamente 3 mil millones por token (segun la designacion A3B) |
| Longitud de contexto | no disponible |
| Tipos de cuantizacion | Q2_K, Q3_K_S, Q3_K_M, Q3_K_L, IQ4_XS, Q4_K_S, Q4_K_M, Q5_K_S, Q5_K_M, Q6_K, Q8_0 (estaticas); versiones ponderadas/imatrix en el repo i1-GGUF |
| Idiomas soportados | Ingles (segun la model card) |
| Licencia | MIT |
| Formato de pesos | GGUF (cuantizaciones); el modelo base esta en formato transformers/safetensors |

## Arquitectura y entrenamiento

El modelo es una mezcla de expertos con 49,1 mil millones de parametros totales y aproximadamente 3 mil millones activos por token, lo que sugiere una arquitectura de activacion dispersa con un numero reducido de expertos activados en cada paso. La model card no especifica el numero de capas, la dimension oculta, el numero de expertos ni el mecanismo de enrutamiento, por lo que estos datos deben considerarse no disponibles. El nombre y las etiquetas indican que el modelo incorpora un modo de razonamiento (thinking) y capacidades de uso de herramientas, y que probablemente se ha obtenido mediante destilacion de un modelo mayor, aunque no se detalla el proceso ni el modelo profesor.

No se dispone de informacion sobre el volumen de tokens de entrenamiento, la composicion del dataset, ni si se aplicaron tecnicas de RLHF o DPO. Tampoco se documentan innovaciones tecnicas como decodificacion especulativa o atencion lineal, mas alla de lo que sugiere el nombre "Linear" del modelo base, que podria hacer referencia a una variante de atencion lineal, pero esto no se confirma en la informacion proporcionada.

## Capacidades

- Generacion de texto conversacional en ingles.
- Razonamiento con modo thinking: el modelo esta etiquetado como modelo de razonamiento y utiliza etiquetas think para estructurar el proceso de pensamiento.
- Uso de herramientas (tool-use): soporte declarado en las etiquetas del modelo, aunque no se detalla el formato exacto de llamada a funciones.
- Razonamiento multi-paso y agentes: la combinacion de modo thinking y tool-use sugiere capacidad para tareas agenticas, si bien no hay documentacion especifica.
- Destilacion: el modelo se presenta como resultado de un proceso de destilacion, orientado a concentrar capacidades de razonamiento en un modelo mas pequeno.
- Capacidades multilingues: limitadas al ingles segun la model card.
- No se documentan capacidades de vision, audio ni otras modalidades.

## Casos de uso

- Asistente de razonamiento local: el modelo puede ejecutarse en una estacion de trabajo con una GPU de 24 GB usando cuantizaciones Q4_K_S (28,1 GB, requiere offload parcial a RAM) o en configuraciones con mas VRAM, ofreciendo razonamiento multi-paso sin depender de la nube.
- Automatizacion de tareas agenticas: gracias al soporte de tool-use y modo thinking, puede integrarse en pipelines que requieran llamadas a APIs externas, consulta de bases de datos o ejecucion de comandos, con la ventaja de que el coste por token es bajo al activar solo 3 mil millones de parametros.
- Generacion de codigo asistida: aunque no se documenta un benchmark de codigo, el modo de razonamiento y el uso de herramientas permiten integrarlo en asistentes de programacion que necesiten explicar pasos intermedios antes de emitir codigo.
- Analisis de documentos en ingles: con una ventana de contexto no confirmada, el modelo puede procesar conversaciones multi-turno y documentos de extension moderada, siempre que se verifique empiricamente el limite de contexto.
- Prototipado de investigación en destilacion: al ser un modelo destilado con licencia MIT, es util para estudiar el comportamiento de modelos MoE pequenos en tareas de razonamiento y comparar con el modelo profesor.
- Despliegue en entornos con requisitos de privacidad: al poder ejecutarse en local con llama.cpp u Ollama, permite procesar datos sensibles sin enviarlos a servicios externos, usando cuantizaciones Q4 o Q5 para equilibrar calidad y recursos.
- Educacion y experimentacion: su tamano manejable en cuantizaciones bajas (Q2_K, 18,1 GB) lo hace accesible para laboratorios con GPUs de gama alta de consumo o para experimentos con CPU y RAM abundante.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible.

## Requisitos de hardware

- VRAM estimada para inferencia: depende de la cuantizacion. Q2_K requiere aproximadamente 18,1 GB; Q4_K_M, 29,8 GB; Q8_0, 52,3 GB. A estas cifras hay que anadir el overhead de contexto y del runtime (tipicamente 1-3 GB adicionales).
- GPU recomendadas: para Q4_K_M o superiores, una A100 40 GB, H100 80 GB o dos RTX 4090 de 24 GB. Para Q2_K o Q3_K_S, una unica RTX 4090 de 24 GB puede ser suficiente con contexto limitado.
- Cabe en GPU de consumo: si, en RTX 4090 (24 GB) con cuantizaciones Q2_K o Q3_K_S; en GPUs de 16 GB no cabe ninguna cuantizacion completa, salvo con offload parcial a RAM.
- Opciones de despliegue: llama.cpp, Ollama, y runners compatibles con GGUF. El modelo base en transformers puede servirse con vLLM o TGI, pero esta distribucion GGUF esta pensada para llama.cpp.
- Latencia y throughput estimados: no disponibles. Al activar solo 3 mil millones de parametros por token, se espera un throughput superior al de un modelo denso de 49 mil millones, pero no hay mediciones publicadas.

## Comparativa con modelos similares

| Modelo | Parametros totales | Parametros activos | Contexto | Licencia | Formato |
|---|---|---|---|---|---|
| Kimi-Linear-48B-A3B-Think | 49,1 mil millones | ~3 mil millones | no disponible | MIT | GGUF, safetensors |
| Modelos MoE de ~50B (generico) | ~50 mil millones | variable | variable | variable | variable |
| Modelos densos de ~7B | ~7 mil millones | 7 mil millones | variable | variable | GGUF, safetensors |

No se dispone de informacion suficiente para comparar con alternativas concretas de la misma categoria (por ejemplo, otros MoE destilados con modo thinking). Los datos de rendimiento, contexto y disponibilidad de los modelos comparables no estan disponibles en la informacion proporcionada.

## Limitaciones y advertencias

- Idiomas: la model card solo declara ingles; el rendimiento en castellano no esta verificado y probablemente sea inferior.
- Contexto: se desconoce la longitud maxima de contexto, lo que impide garantizar conversaciones largas o analisis de documentos extensos sin pruebas empiricas.
- Alucinacion: como todo modelo de lenguaje, puede generar contenido falso con apariencia de veracidad, especialmente en tareas de razonamiento abierto.
- Sesgos: no se documentan evaluaciones de sesgo; al ser un modelo destilado de un modelo mayor, puede heredar sesgos del profesor.
- Licencia MIT: permite uso comercial, pero conviene revisar las condiciones del modelo base y de los datos de entrenamiento, no documentadas.
- Cuantizaciones bajas: Q2_K y Q3_K_M pueden degradar notablemente la calidad; mradermacher advierte que Q3_K_M es de calidad inferior y recomienda Q4_K_S o Q4_K_M para uso general.
- Modo thinking: el uso de etiquetas think puede incrementar el numero de tokens generados y, por tanto, la latencia y el coste, algo a tener en cuenta en produccion.
- Tool-use: no se documenta el formato exacto de llamada a funciones, por lo que la integracion con frameworks agenticos requiere validacion previa.
- Repo de gran tamano: 333,8 GB en total, lo que exige descargar solo la cuantizacion necesaria.

## Enlaces

- Repositorio GGUF: https://huggingface.co/mradermacher/Kimi-Linear-48B-A3B-Think-GGUF
- Modelo base: https://huggingface.co/ossiaCadenza/Kimi-Linear-48B-A3B-Think
- Cuantizaciones ponderadas/imatrix: https://huggingface.co/mradermacher/Kimi-Linear-48B-A3B-Think-i1-GGUF
- Pagina de descargas del autor: https://hf.tst.eu/model#Kimi-Linear-48B-A3B-Think-GGUF
- Guia de uso de GGUF (TheBloke): https://huggingface.co/TheBloke/KafkaLM-70B-German-V0.1-GGUF
- Analisis de cuantizaciones de Artefact2: https://gist.github.com/Artefact2/b5f810600771265fc1e39442288e8ec9
- Solicitudes de cuantizacion: https://huggingface.co/mradermacher/model_requests
