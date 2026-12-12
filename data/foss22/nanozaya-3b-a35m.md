# foss22/NanoZaya-3B-A35M

## Resumen

NanoZaya-3B-A35M es un modelo de lenguaje de tipo mezcla de expertos (MoE) desarrollado por el usuario foss22, derivado del modelo base Zyphra/ZAYA1-8B. Su propuesta principal es extrema: concentra el 99,2% de sus parametros totales (unos 3007 millones) en los expertos, mientras que el calculo activo por token se reduce a aproximadamente 35 millones de parametros gracias a un enrutamiento top-1 sobre 64 expertos. El resultado es un modelo con una "memoria" de 3B de parametros pero con un coste computacional por token propio de un modelo de 35M.

El modelo esta disenado explicitamente para hardware antiguo sin tensor cores, en concreto GPUs Pascal, y se distribuye con pesos de 8 bits para reducir el requisito de memoria. Segun la model card, el conjunto completo cabe en torno a 10 GB de VRAM con un consumo medio de unos 100 W, verificado en un PC de oficina de hace una decada. El entrenamiento se ha hecho desde cero (tag fromscratch) sobre un corpus propio de 239 millones de tokens, aproximadamente 600 millones de palabras.

La relevancia de esta ficha es doble. Por un lado, documenta un experimento de arquitectura MoE muy agresiva en la relacion parametros totales/activos, con un pipeline de busqueda de configuraciones (Pareto sobre latencia y perdida) que puede interesar a quien investigue eficiencia en inferencia. Por otro lado, es un modelo de nicho, con cero descargas y cero likes en el momento de la consulta, sin benchmarks publicados y con una model card que mezcla espanol, ingles y ruso; conviene tratarlo como objeto de estudio antes que como componente de produccion.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer con mezcla de expertos (MoE), enrutamiento top-1 sobre 64 expertos; dimension 1024, 12 capas, 64 expertos (configuracion seleccionada) |
| Parametros totales | 3007 millones (3007,88M en la configuracion elegida) |
| Parametros activos | Aproximadamente 35 millones por token (top-1 de 64) |
| Longitud de contexto | No disponible (las pruebas de la model card usan secuencias de 256 tokens) |
| Tipos de cuantizacion | Pesos en 8 bits (int8 para expertos segun el pipeline de busqueda); no se detallan otros formatos |
| Idiomas soportados | No disponible |
| Licencia | Apache 2.0 |
| Formato de pesos | safetensors |

## Arquitectura y entrenamiento

La arquitectura es un transformer MoE con una distribucion de parametros deliberadamente desequilibrada: el 99,2% de los parametros reside en los expertos y el enrutamiento es top-1, de modo que cada token activa un unico experto de los 64 disponibles. La configuracion finalmente seleccionada por el pipeline automatico es dim=1024, 12 capas, 64 expertos, con dimension de cabeza de atencion de 1894 y dimension de experto de 1,85, en un checkpoint con int8 y secuencias de entrenamiento de 256 tokens. La model card compara esta proporcion con la de ZAYA1-8B, que resulta mas equilibrada (mayor peso de atencion y router) y por tanto requiere mas datos por token.

El entrenamiento se ha realizado desde cero sobre un corpus propio de 239 millones de tokens (unos 600 millones de palabras), muy por debajo de las estimaciones estilo Chinchilla que el propio autor calcula: 700 millones de tokens si se aplica la regla 20x sobre parametros activos, o 60.000 millones si se aplica sobre parametros totales. Es decir, el modelo esta claramente infraentrenado respecto a cualquiera de las dos referencias. El pipeline de seleccion de configuracion explora 181.440 combinaciones, valida 28, selecciona las 22 mas rapidas por throughput y elige el frente de Pareto entre perdida y tokens por segundo; la mejor configuracion reporta una perdida de 4,6063 y 1529 tokens por segundo. No se menciona RLHF, DPO ni ajuste por instrucciones.

## Capacidades

- Generacion de texto autoregresiva basica, condicionada al corpus de entrenamiento de 239M de tokens.
- Razonamiento y conocimiento factual muy limitados por el volumen de datos y por la perdida final reportada (4,6063), que indica un ajuste bajo.
- No se documenta soporte de tool calling ni function calling.
- No se documenta soporte de agentes ni razonamiento multi-paso.
- Capacidades multilingues no disponibles; la model card esta redactada en varios idiomas pero no se especifica la composicion linguistica del corpus.
- No se documentan modo de pensamiento, vision, audio ni otras capacidades especiales.
- El interes tecnico esta en la eficiencia de inferencia (aproximadamente 35M de parametros activos) mas que en la calidad de las respuestas.

## Casos de uso

- Investigacion sobre arquitecturas MoE extremas: sirve para medir experimentalmente el efecto de una relacion parametros totales/activos de 86:1 en calidad y latencia, comparando con configuraciones mas equilibradas del mismo pipeline.
- Despliegue en hardware legacy sin tensor cores: al estar pensado para GPUs Pascal y caber en unos 10 GB con pesos de 8 bits, permite montar un banco de pruebas de inferencia LLM en equipos de oficina antiguos.
- Benchmarking de throughput en entornos con restricciones energeticas: los 100 W medios y las cifras de 720 a 2455 tokens por segundo segun configuracion permiten estudiar el compromiso entre latencia y consumo en un presupuesto de 100 W.
- Generacion de texto de relleno o sintetico en tareas de baja exigencia, como aumentar datasets de pruebas o generar plantillas, donde la calidad semantica no es critica.
- Educacion y divulgacion: es un caso practico para explicar enrutamiento top-1, reparto de parametros en MoE y seleccion de configuraciones por frente de Pareto.
- Pruebas de pipelines de cuantizacion y serializacion: el repo de 17,3 GB en safetensors con pesos de 8 bits sirve para validar herramientas de carga, conversion y despliegue en formatos alternativos.
- Base para experimentos de ajuste fino a pequena escala, dado que la licencia Apache 2.0 no impone restricciones de uso comercial.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks estandar (MMLU, HumanEval, GSM8K u otros) en la informacion disponible. Los unicos datos de rendimiento son los del pipeline interno de busqueda de configuraciones:

| Configuracion | Parametros | Perdida | Throughput | Memoria |
|---|---|---|---|---|
| dim=1024, lay=12, exp=64, b=6 | 3007M | 4,6063 | 1529 tps | 9,9 GB |
| dim=1024, lay=12, exp=64, b=6 (variante) | 3007M | 4,6457 | 1380 tps | 9,9 GB |
| dim=1024, lay=12, exp=64, b=6 (variante) | 3007M | 4,6671 | 1444 tps | 9,9 GB |
| dim=1536, lay=14, exp=32, b=4 | 3011M | 5,8551 | 917 tps | 9,8 GB |
| dim=2048, lay=15, exp=16, b=4 | 3002M | 6,2742 | 755 tps | 10,1 GB |

El frente de Pareto contiene una unica configuracion: la de menor perdida y mayor throughput simultaneamente.

## Requisitos de hardware

- VRAM estimada: en torno a 9,7-10,2 GB con pesos de 8 bits, segun la configuracion y el tamano de lote.
- GPU objetivo: Pascal sin tensor cores (la model card menciona verificacion en un PC de oficina de hace una decada); no se especifican modelos concretos como GTX 1080, P100 o similares.
- Cabe en GPUs de consumo con al menos 12 GB de VRAM; no se confirma su funcionamiento en tarjetas de 8 GB.
- Consumo medio declarado: aproximadamente 100 W.
- Opciones de despliegue: no se documentan vLLM, llama.cpp, Ollama ni TGI; el repo solo incluye safetensors, por lo que la integracion con esos motores requeriria conversion y validacion propias.
- Throughput: entre 720 y 2455 tokens por segundo en las configuraciones medidas, con 1529 tps en la configuracion seleccionada; no se reporta latencia por token ni tiempo hasta el primer token.

## Comparativa con modelos similares

| Modelo | Parametros totales | Parametros activos | Contexto | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| NanoZaya-3B-A35M | 3007M | ~35M | No disponible | Apache 2.0 | Hugging Face, 0 descargas |
| Zyphra/ZAYA1-8B (base) | No disponible | No disponible | No disponible | No disponible | Hugging Face |
| Modelos MoE de ~3B totales de la familia Qwen o similares | ~3B | No disponible | No disponible | No disponible | Hugging Face |

La comparacion con ZAYA1-8B solo puede hacerse cualitativamente: la model card indica que ZAYA1-8B tiene mayor proporcion de atencion y router, mas parametros activos y, por tanto, mayor necesidad de datos por token. No hay datos publicados que permitan comparar calidad de salida entre ambos.

## Limitaciones y advertencias

- Modelo claramente infraentrenado: 239M de tokens frente a las referencias de 700M (por parametros activos) o 60.000M (por parametros totales) que el propio autor calcula; la perdida final de 4,6063 es alta.
- Sin benchmarks publicados, sin evaluacion de calidad y sin datos de descargas o adopcion; no hay evidencia externa de su comportamiento.
- No se documentan sesgos, pero un corpus de 239M de tokens sin filtrado descrito implica riesgo alto de sesgos y de contaminacion.
- Riesgo elevado de alucinacion y de respuestas incoherentes en tareas de razonamiento o conocimiento factual.
- Longitud de contexto no documentada; las pruebas se hicieron con secuencias de 256 tokens, lo que sugiere un contexto efectivo muy corto.
- Idiomas soportados no especificados; no se puede asumir buen rendimiento en castellano.
- Licencia Apache 2.0 permite uso comercial, pero la ausencia de evaluacion hace desaconsejable su uso en produccion sin validacion propia.
- La model card contiene contenido en ruso, ingles y espanol, con fragmentos de logs de entrenamiento y salidas de consola; la documentacion es incompleta y poco estructurada.
- El repositorio ocupa 17,3 GB para un modelo de 3007M de parametros, lo que sugiere pesos en 8 bits mas artefactos de entrenamiento; conviene revisar el contenido antes de descargarlo.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/foss22/NanoZaya-3B-A35M
- Modelo base: https://huggingface.co/Zyphra/ZAYA1-8B
- No se han encontrado en la informacion disponible papers, blogs, repositorios ni demos adicionales.
