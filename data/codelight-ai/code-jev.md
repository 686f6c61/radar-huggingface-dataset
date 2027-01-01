# codelight-ai/code-jev

## Resumen

code-jev es un modelo de pesos abiertos de tipo cross-encoder desarrollado por Codelight que responde preguntas cerradas sobre codigo fuente. En lugar de generar texto, recibe un fragmento de codigo y una o varias preguntas ("¿`f` comprueba `x > 0` antes de llamar a `g`?") y devuelve una probabilidad para cada respuesta posible, mediante una softmax sobre las puntuaciones de un head lineal. No produce texto libre ni conversacion.

El modelo se construye sobre `Qwen/Qwen3.5-4B` congelado (Apache 2.0) y anade un adaptador LoRA de rango 16 sobre las proyecciones de atencion, atencion lineal y MLP, mas un head lineal entrenado desde cero. Los pesos distribuidos en el repositorio son unicamente el adaptador (122 MB) y el head (12 KB); el modelo base no se incluye y debe descargarse aparte. El contexto operativo es de 4.096 tokens por defecto, compartido entre codigo y pregunta.

Su relevancia practica esta en el filtrado de pipelines de revision de codigo: al convertir cada afirmacion en una probabilidad calibrada, permite priorizar fragmentos de codigo antes de enviarlos a un modelo mayor o a una persona, con un coste de inferencia muy bajo. Es una version v1 con evaluacion propia del autor (no reproducida por terceros) y un caso de uso deliberadamente acotado a hechos concretos presentes en el codigo recibido.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Cross-encoder sobre transformer con atencion lineal (base Qwen3.5-4B congelado) + LoRA rango 16 + head lineal |
| Parametros totales | Modelo base no disponible en el repo; adaptador LoRA de 122 MB y head lineal de 12 KB |
| Parametros activos | No es MoE; no disponible |
| Longitud de contexto | 4.096 tokens por defecto (codigo + pregunta); configurable con `CODE_JEV_MAX_LENGTH`; las peticiones mas largas se rechazan con HTTP 413 |
| Tipos de cuantizacion | No disponible (los archivos son state dicts de PyTorch en el formato propio del proyecto) |
| Idiomas soportados | Ingles (en); el codigo de entrenamiento cubre C, Go, Java, JavaScript, Python, Rust, Solidity y TypeScript |
| Licencia | codelight-open-weights-0.1 (etiqueta `other`); el servidor de inferencia es AGPL-3.0 |
| Formato de pesos | PyTorch state dicts propios (`adapter.pt`, `head.pt`); no es un checkpoint PEFT ni `transformers` |

## Arquitectura y entrenamiento

code-jev sigue el enfoque de los modelos de decision de la familia Jev. Cada respuesta candidata se transforma en una afirmacion sobre el codigo; el encoder lee codigo y afirmacion juntos, el head lineal puntua cada afirmacion y una softmax convierte las puntuaciones en probabilidades. Admite tres tipos de pregunta: `noul` (probabilidad de "si"), `choice` (una opcion entre varias, con probabilidad por opcion) y `score` (un nivel esperado en una escala, con probabilidad por nivel). El modelo base permanece congelado; solo se entrenan el adaptador LoRA (rank 16 sobre proyecciones de atencion, atencion lineal y MLP) y el head.

El entrenamiento se hizo en dos etapas con el base congelado, un epoch por etapa, learning rate 1e-4 para el adaptador y 1e-3 para el head. La primera etapa de entailment uso 20.000 pares de MultiNLI (entailment como "si", contradiccion como "no", neutrales excluidos). La segunda uso 5.025 filas de preguntas sobre codigo mas 600 pares de entailment mezclados. Las etiquetas proceden de cuatro fuentes: etiquetas exactas del arbol sintactico o de analisis de programa (llamadas, comprobaciones previas, escrituras, operadores, parametros, flujo de datos); una norma publicada (funciones seguras en manejadores de senal segun POSIX.1-2017); etiquetas generadas por un modelo de lenguaje mayor para el tipo de operacion de una llamada y cuatro propiedades descriptivas (autenticidad, cotas, coste, precondicion), que son etiquetas de modelo y no ground truth; y pares sinteticos de funciones cortas que difieren en la linea que decide la respuesta. Los datos de preguntas sobre codigo no se publican en esta release.

## Capacidades

- Clasificacion de hechos concretos sobre codigo: si una funcion llama a otra, si un parametro se comprueba antes de usarse, si un parametro alcanza una llamada, cuantas veces se invoca una funcion, que funcion se llama, que tipo de operacion realiza una llamada.
- Tres modalidades de respuesta tipada: `noul` (si/no probabilistico), `choice` (multiclase con probabilidad por opcion) y `score` (distribucion sobre una escala).
- Salida estrictamente probabilistica: no genera texto, no mantiene conversacion y no acepta imagenes.
- Multilingue en codigo: C, Go, Java, JavaScript, Python, Rust, Solidity y TypeScript, con preguntas en ingles.
- Capacidad de entailment heredada de la primera etapa de entrenamiento (pares MultiNLI), util para afirmaciones textuales sobre el codigo.
- No soporta tool calling, agentes ni razonamiento multi-paso mas alla de la propia pregunta formulada.

## Casos de uso

- Filtrado en pipelines de revision de codigo: cada fragmento se evalua con preguntas `noul` como "¿se comprueba `i >= n` antes de leer `a[i]`?" y la probabilidad resultante decide si el fragmento se envia a un modelo mayor o a una persona.
- Priorizacion de alertas de analisis estatico: dado un aviso sobre una funcion, se formulan preguntas de tipo `choice` o `score` sobre propiedades descriptivas (cotas, coste, precondicion) para ordenar los avisos por probabilidad antes de la revision manual.
- Extraccion de hechos para grafos de dependencias: preguntas como "¿`f` llama a `g`?" o "¿que funcion se llama?" con probabilidades permiten construir aristas ponderadas de llamadas en un pipeline de analisis de codigo.
- Auditoria de codigo sensible en enclaves o sistemas embebidos: la pregunta de funciones seguras en manejadores de senal se responde con la lista POSIX.1-2017 usada en entrenamiento, util para revisiones de C y Rust en sistemas de baja latencia.
- Revision de contratos Solidity: preguntas de operacion y precondicion sobre funciones cortas ayudan a comprobar que las comprobaciones se realizan antes de las escrituras o llamadas.
- Investigacion sobre decisiones tipadas sobre codigo: el modelo sirve como linea base reproducible para estudiar cross-encoders de clasificacion probabilistica de hechos en codigo.
- Enrutado de bajo coste: al ser un adaptador pequeno sobre un base de 4B, puede desplegarse como primera capa de un sistema de revision y reservar el modelo grande solo para los casos con probabilidad intermedia.

## Benchmarks y rendimiento

Evaluacion sobre 957 filas reservadas fuera de entrenamiento, procedentes de repositorios y nombres de funcion no vistos en entrenamiento. Los resultados son propios de Codelight y no han sido reproducidos por terceros.

| Metrica | code-jev v1 |
|---|---|
| Media sobre los 31 tipos de pregunta | 0,956 |
| Todas las filas | 0,927 |

| Pregunta | Filas | Exactitud |
|---|---|---|
| ¿Se comprueba un parametro antes de usarlo? | 25 | 0,920 |
| ¿Alcanza un parametro una llamada? | 32 | 0,938 |
| ¿Se comprueban todos los parametros? | 7 | 0,714 |
| ¿`f` llama a `g`? | 20 | 1,000 |
| ¿Que funcion se llama? | 20 | 1,000 |
| ¿Cuantas veces se llama a `g`? | 20 | 0,80 |

No se han publicado resultados de benchmarks estandar (MMLU, HumanEval, GSM8K) en la informacion disponible.

## Requisitos de hardware

- VRAM de inferencia: unos 9 GB para el modelo base, mas una cache de codigo ya leido de 8 GB por defecto; se recomienda bajar `CODE_JEV_PREFIX_CACHE_GB` en tarjetas de 16 GB. Total tipico en 16 GB: alrededor de 9-12 GB segun configuracion de cache.
- GPU recomendadas: cualquier NVIDIA con al menos 16 GB, como RTX 4060 Ti 16 GB (placa usada para entrenamiento y evaluacion), RTX 4080, RTX 4090, A100 o H100. No cabe en tarjetas consumer de 8 GB o 12 GB con la configuracion por defecto.
- Solo Linux con GPU NVIDIA en la documentacion del proyecto; no se documenta ejecucion en CPU.
- Opciones de despliegue: exclusivamente el servidor propio del proyecto `github.com/codelight-ai/code-jev` (AGPL-3.0), que escucha en `127.0.0.1:8703`. No es compatible con vLLM, llama.cpp, Ollama, TGI ni `transformers` porque los pesos son state dicts propios.
- Latencia y throughput: no medidas en esta version.
- Seguridad de despliegue: sin autenticacion por defecto; `CODE_JEV_API_KEY` activa una clave y el servidor habla HTTP plano, por lo que requiere TLS antes de exponerlo.

## Comparativa con modelos similares

No se dispone de datos publicados para comparar con modelos equivalentes en la informacion proporcionada; los cross-encoders de clasificacion probabilistica de codigo son poco habituales y no hay cifras de terceros.

| Modelo | Parametros | Contexto | Benchmark disponible | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| code-jev v1 (Codelight) | Base 4B congelado + LoRA r16 (122 MB) + head (12 KB) | 4.096 tokens | Exactitud 0,927 (957 filas); media 0,956 en 31 tipos | codelight-open-weights-0.1 | Adaptador y head en Hugging Face; servidor AGPL-3.0 en GitHub |
| Alternativa 1 | no disponible | no disponible | no disponible | no disponible | no disponible |
| Alternativa 2 | no disponible | no disponible | no disponible | no disponible | no disponible |

## Limitaciones y advertencias

- La respuesta es una probabilidad sobre un hecho concreto del codigo mostrado, no una vulnerabilidad verificada; el autor lo advierte explicitamente en la model card.
- Usos fuera de alcance declarados: juzgar si una afirmacion de vulnerabilidad completa es cierta (no se midio), presentar sus respuestas como hallazgos, tratrear un "no" como evidencia de que el codigo es seguro, preguntas que dependen de codigo o configuracion no incluidos en la peticion, generacion de texto, chat y entrada de imagenes.
- Parte de las etiquetas de entrenamiento (tipo de operacion de una llamada y cuatro propiedades descriptivas) fueron generadas por un modelo de lenguaje mayor y no son ground truth, lo que introduce sesgo del anotador.
- Las preguntas sobre comprobacion de parametros tienen la exactitud mas baja y el conjunto mas pequeno (0,714 con 7 filas), por lo que ese tipo de consulta es el menos fiable.
- Evaluacion reducida a 957 filas y realizada por el propio autor sin reproduccion independiente; los intervalos de confianza no se publican y las muestras por pregunta son pequenas (7 a 32 filas).
- Solo preguntas en ingles; aunque cubre ocho lenguajes de programacion, la investigacion se limita al codigo presente en la peticion.
- Rechazo de peticiones de mas de 4.096 tokens con HTTP 413 en lugar de truncar; hay que preprocesar fragmentos largos antes de enviarlos.
- Licencia de pesos `codelight-open-weights-0.1` en el repositorio (enlace `LICENSE`), con restricciones no detalladas en la informacion disponible; el servidor de inferencia es AGPL-3.0, lo que condiciona el uso comercial y la redistribucion del servicio.
- Incompatibilidad con runtimes estandar (PEFT, `transformers`, vLLM, llama.cpp): obliga a desplegar el servidor propio en Linux con GPU NVIDIA.
- Riesgo de alucinacion: al ser un clasificador probabilista, una probabilidad alta no garantiza que la afirmacion sea correcta; se debe usar como senal de filtrado y no como dictamen.
- Sesgos conocidos: no disponible.

## Enlaces

- Hugging Face: https://huggingface.co/codelight-ai/code-jev
- Modelo base Qwen3.5-4B: https://huggingface.co/Qwen/Qwen3.5-4B
- Servidor de inferencia (GitHub, AGPL-3.0): https://github.com/codelight-ai/code-jev
- Sitio de Codelight: https://codelight.ai
- Licencia de pesos: `LICENSE` en el repositorio de Hugging Face
