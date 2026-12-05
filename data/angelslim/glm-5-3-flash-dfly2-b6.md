# AngelSlim/GLM-5.3-Flash-DFly2-B6

## Resumen

GLM-5.3-Flash-DFly2-B6 es un *drafter* (modelo borrador) de decodificación especulativa para el modelo objetivo GLM-5.3-Flash, desarrollado por AngelSlim y entrenado con el framework AngelSpec de Tencent. No es un modelo generativo autónomo: su función es proponer bloques de tokens candidatos que el modelo objetivo verifica en paralelo, acelerando la inferencia sin alterar la distribución de salida. Debe desplegarse siempre junto a GLM-5.3-Flash.

Técnicamente implementa DFly2, un borrador de bloques paralelos diseñado para modelos objetivo con atención dispersa nativa. Cada una de sus tres capas MoE se empareja con una capa de DeepSeek Sparse Attention (DSA) del objetivo y lee la KV cache que esa capa ya tiene memorizada (KV sharing) y las posiciones que su indexador ya ha seleccionado (index sharing). El borrador no mantiene KV cache propia ni ejecuta indexador alguno.

El modelo pesa 10.339 millones de parámetros en BF16 (20,7 GB de repositorio) y opera con un tamaño de bloque de 6 (un token ancla más 5 tokens borrador). Su relevancia actual reside en que reduce el coste de memoria de la decodificación especulativa a cero en KV propio, permitiendo mantener un 19 % más de peticiones en el mismo pool a 32K tokens.

## Especificaciones técnicas

| Parámetro | Valor |
|---|---|
| Arquitectura | DFly2: borrador de decodificación especulativa de bloques paralelos, 3 capas MoE con 128 expertos enrutados cada una |
| Parámetros totales | 10.339.281.506 |
| Parámetros activos | no disponible |
| Longitud de contexto | entrenado con muestras de hasta 32.768 tokens; generaliza más allá de 32K según el autor |
| Tipos de cuantización | no disponible (pesos publicados en BF16) |
| Idiomas soportados | no disponible |
| Licencia | Apache 2.0 |
| Formato de pesos | safetensors (BF16) |

## Arquitectura y entrenamiento

DFly2 es un borrador de tres capas MoE emparejado con tres capas DSA del objetivo (las capas 35, 39 y 43 de GLM-5.3-Flash, que intercala 11 capas DSA con 34 capas de atención lineal). Cada paso de borrado lee la selección top-2048 del indexador del objetivo en la fila anterior al ancla, sobre grupos de posiciones adyacentes; el número de posiciones leídas es fijo y no crece con el contexto. La inicialización copia la atención de la capa objetivo emparejada y muestrea 128 de sus expertos enrutados con sus filas de router y sesgos. Incorpora inyección del estado oculto de la última capa del objetivo, fusionado con el embedding del ancla y con compuerta en la ranura del ancla, además de corrección intra-bloque mediante corrección oculta, atención de contexto y atención de prefijo con compuerta, ranura a ranura. Embedding y LM head se comparten con el objetivo y no se almacenan en este repositorio.

El entrenamiento usa DFly-SFT, un corpus de instrucciones de propósito general con 989.861 conversaciones y 7,42 mil millones de tokens, todo de datasets públicos, etiquetado en diez dominios de capacidad. La mezcla está sesgada hacia formato largo y razonamiento: el 61,6 % de las muestras lleva traza de razonamiento explícita y el 34,9 % supera los 8K tokens; matemáticas avanzadas aporta el 19,2 % de las muestras y 2,90B tokens, código competitivo el 11,1 % y 1,96B tokens. El corpus está deduplicado globalmente y descontaminado frente a doce conjuntos de evaluación DeepSpec mediante prueba de solapamiento de n-gramas.

## Capacidades

- Decodificación especulativa de bloques: propone un ancla más 5 tokens borrador por paso, verificados por el objetivo.
- Compartición de KV e índice con el objetivo: no mantiene caché propia ni ejecuta indexador.
- Lectura de contexto de tamaño fijo y consciente de la consulta, en cualquier posición del contexto.
- Mayor tasa de aceptación que DFlash y DSpark con la misma receta y datos, en todos los benchmarks reportados, con thinking activado y desactivado y a dos temperaturas.
- Generalización más allá de la longitud de entrenamiento de 32K en conjuntos agénticos (longitud media aceptada de 4,03 / 3,68 frente a 3,96 / 3,69 del promedio general a T = 0 / 1 con thinking desactivado).
- No genera texto de forma autónoma ni responde peticiones por sí solo: requiere el modelo objetivo.

## Casos de uso

- Aceleración de inferencia en producción de GLM-5.3-Flash: se despliega junto al objetivo en vLLM con decodificación especulativa para reducir la latencia por token en generación autorregresiva.
- Servicio de chat de alto volumen con contexto largo: al no añadir KV cache propia, el mismo pool de KV aloja un 19 % más de peticiones a 32K tokens, lo que abarata el coste por petición en despliegues con muchas sesiones concurrentes.
- Despliegue con prefill-decode disaggregation: el borrador no necesita ocupar instancias de prefill y cualquier acierto de prefix cache del objetivo lo es también del borrador, simplificando el enrutado entre nodos.
- Razonamiento con traza larga: el corpus de entrenamiento es mayoritariamente de formato largo y razonamiento (61,6 % con traza explícita), lo que sostiene la aceptación en generaciones con thinking activado.
- Cargas agénticas con prompts largos: mantiene la longitud media aceptada cerca de su promedio general en conjuntos agénticos, donde otros borradores caen.
- Generación de código y matemáticas en pipelines: los dominios de código (competitivo, de ingeniería y a nivel de función) y matemáticas suman más del 50 % de la mezcla de entrenamiento, lo que respalda la aceptación en estas tareas.
- Evaluación comparativa de técnicas de decodificación especulativa: sirve como referencia reproducible para medir aceptación frente a DFlash y DSpark bajo la misma receta.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la información disponible. La model card reporta comparaciones cualitativas de longitud media aceptada (por ejemplo, 4,03 / 3,68 frente a 3,96 / 3,69 en conjuntos agénticos y generales con thinking desactivado) pero no incluye la tabla numérica completa de benchmarks.

## Requisitos de hardware

- VRAM estimada: los pesos en BF16 ocupan unos 20,7 GB; debe sumarse la memoria del modelo objetivo GLM-5.3-Flash, que no se cuantifica en la información disponible.
- GPU recomendadas: no disponible de forma explícita; por tamaño, el borrador en BF16 requiere GPU de centro de datos con al menos 24-32 GB solo para sus pesos.
- Cabe en GPU de consumo: no disponible; en BF16 no cabe en GPUs de 16 GB, y no se documentan cuantizaciones.
- Opciones de despliegue: backend de decodificación especulativa de vLLM (soporte en curso según el autor); no se mencionan llama.cpp, Ollama ni TGI.
- Latencia y throughput: no disponible; el autor reporta una ganancia de 1,19× en peticiones concurrentes a 32K tokens en el mismo pool de KV.

## Comparativa con modelos similares

| Modelo | Tipo | Contexto de entrenamiento | KV propia | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| GLM-5.3-Flash-DFly2-B6 | Borrador DFly2, bloque 6, 3 capas MoE | 32.768 tokens | No | Apache 2.0 | Hugging Face |
| DFlash (misma receta) | Borrador especulativo | no disponible | no disponible | no disponible | no disponible |
| DSpark (misma receta) | Borrador especulativo | no disponible | no disponible | no disponible | no disponible |

DFly2 reporta mayor aceptación que DFlash y DSpark en todos los benchmarks, con thinking activado y desactivado y a dos temperaturas, y mejor generalización en conjuntos agénticos. No se dispone de parámetros, contexto ni licencia de DFlash y DSpark en la información proporcionada.

## Limitaciones y advertencias

- No es un modelo autónomo: sin GLM-5.3-Flash no produce salidas útiles.
- El soporte en vLLM está en curso; la integración en producción puede requerir parches o versiones específicas.
- Entrenado con muestras de hasta 32.768 tokens; el comportamiento más allá de esa longitud se apoya en la compartición de índice del objetivo y no está garantizado.
- Idiomas soportados no documentados; la cobertura multilingüe depende del modelo objetivo y del corpus DFly-SFT.
- No se documentan sesgos específicos del borrador; al heredar la distribución del objetivo, los sesgos del objetivo se mantienen.
- Riesgo de alucinación: no aplica de forma directa porque el objetivo verifica cada token, pero una baja aceptación degrada la aceleración sin afectar a la calidad.
- Licencia Apache 2.0 permite uso comercial, sujeta a las condiciones del modelo objetivo GLM-5.3-Flash.
- No se publican cuantizaciones ni requisitos de hardware detallados, lo que complica la planificación de capacidad.

## Enlaces

- [Hugging Face: AngelSlim/GLM-5.3-Flash-DFly2-B6](https://huggingface.co/AngelSlim/GLM-5.3-Flash-DFly2-B6)
- [Modelo objetivo: zai-org/GLM-5.3-Flash](https://huggingface.co/zai-org/GLM-5.3-Flash)
- [Informe técnico AngelSpec (arXiv:2607.25852)](https://arxiv.org/abs/2607.25852)
- [Paper de DFly2 (arXiv:2611.34776)](https://arxiv.org/abs/2611.34776)
- [Documentación de AngelSpec](https://angelspec.readthedocs.io)
- [Repositorio GitHub de AngelSpec](https://github.com/Tencent/AngelSpec)
- [Colección AngelSpec en Hugging Face](https://huggingface.co/collections/AngelSlim/angelspec)
