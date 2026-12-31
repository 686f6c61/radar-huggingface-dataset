# ggufvault/K2-Horizon-7B-i1-GGUF

## Resumen

K2-Horizon-7B-i1-GGUF es la version cuantizada en formato GGUF del modelo IFM/K2-Horizon-7B, publicada por el usuario ggufvault bajo el perfil de calibracion "i1" (iMatrix). Se trata de un modelo denso de 9.000 millones de parametros (segun los metadatos del Hub, pese a la denominacion "7B") orientado a generacion de texto conversacional, con una ventana de contexto maxima declarada de 524.288 tokens. La arquitectura se identifica como `K2HorizonForCausalLM` (tipo `k2_horizon`), con codigo personalizado (`custom_code`) y plantilla de chat Jinja2 embebida en los ficheros GGUF.

El modelo resuelve el problema de desplegar localmente un modelo de contexto muy largo en hardware consumer, ofreciendo cuantizaciones no lineales de bajo bit (`IQ4_NL`, `IQ4_XS`, `IQ3_M`) generadas con llama.cpp sobre una matriz de importancia (imatrix), con proteccion de tensores de embedding y de salida en `Q8_0`. Es relevante ahora porque combina una ventana de 512K tokens con un licenciamiento Apache 2.0 permisivo y compatibilidad directa con llama.cpp, Ollama, LM Studio, Jan y Open WebUI.

Su principal limitacion documentada es idiomatica: el modelo y la cuantizacion solo declaran soporte de ingles (`en`), por lo que su uso en castellano no esta respaldado oficialmente. Existe, ademas, una familia separada de cuantizaciones K-quant estaticas estandar en el repositorio ggufvault/K2-Horizon-7B-GGUF.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | K2HorizonForCausalLM (tipo `k2_horizon`, transformer denso con `custom_code`) |
| Parametros totales | 8.999.178.240 (9,00B segun la model card) |
| Parametros activos | No aplica: modelo denso |
| Longitud de contexto | 524.288 tokens (512K) |
| Tipos de cuantizacion | IQ4_NL, IQ4_XS, IQ3_M (metodo iMatrix / i1-GGUF), con proteccion de tensores de salida y embedding en Q8_0 |
| Idiomas soportados | Ingles (`en`) |
| Licencia | Apache 2.0 |
| Formato de pesos | GGUF (destinado a llama.cpp, Ollama, LM Studio); el repositorio se declara tambien bajo la libreria `transformers` |

Datos adicionales del repositorio: tamano del repo de 17,4 GB, creado el 2026-12-15 y actualizado el 2026-12-29, con 5.244 descargas y 0 likes en el momento de la consulta.

## Arquitectura y entrenamiento

El modelo base IFM/K2-Horizon-7B utiliza la arquitectura `K2HorizonForCausalLM`, registrada bajo el tipo `k2_horizon` y marcada con la etiqueta `custom_code`, lo que implica que su carga en transformers requiere codigo remoto del repositorio base. Se trata de un transformer denso sin mezcla de expertos, con 9.000 millones de parametros. La model card de la cuantizacion no detalla el numero de capas, la dimension del modelo, el tipo de atencion ni el esquema de posiciones empleado para alcanzar los 524.288 tokens de contexto.

Sobre el entrenamiento solo se declaran dos conjuntos de datos del autor original: IFM/K2-Horizon-Pretrain-Data e IFM/K2-Horizon-Midtrain-Data. No se especifica el numero de tokens, la composicion del dataset, la existencia de RLHF, DPO u otras fases de alineamiento, ni innovaciones tecnicas concretas del modelo base. La informacion tecnica detallada de la cuantizacion si esta documentada: se genero con llama.cpp usando una matriz de importancia calibrada sobre el corpus `bartowski_v6` (GGUFVault v6 Hybrid, combinando chat multi-turno, llamadas a herramientas, cadenas de razonamiento matematico y codigo), con pasadas de `--chunks 40` y `--chunk 512`, es decir, unos 20.480 tokens de calibracion. El perfil de proteccion de tensores se denomina `sota_protect`.

## Capacidades

- Generacion de texto y conversacion multi-turno, con plantilla de chat Jinja2 embebida y lista para usar con `--jinja`.
- Soporte de tool calling y function calling a traves de la plantilla: admite formatos de presentacion de herramientas (`json`, `xml`, `markdown`) y formatos de llamada (`json`, `xml`, `xml_typed`), con validacion y expansion de `$ref` en esquemas de herramientas.
- Ventana de contexto de 524.288 tokens, adecuada para tareas de contexto muy largo (documentos extensos, historiales largos, analisis de repositorios).
- Generacion de codigo y razonamiento matematico: la calibracion de la cuantizacion incluyo ejemplos de codigo Python y de GSM8K, lo que sugiere capacidad en estas areas, aunque no hay evaluacion publicada en la informacion disponible.
- Modo conversacional etiquetado como `conversational` en los tags del repositorio.
- Token de parada/EOS especifico: `<|ifm|endoftext|>`.
- Capacidades multilingues: solo ingles declarado.
- Capacidades de vision, audio o modo de razonamiento explicito: no disponibles en la informacion proporcionada.

## Casos de uso

- Atencion al cliente automatizada: el modelo puede sostener conversaciones multi-turno con historial muy extenso gracias a su ventana de 524.288 tokens, lo que permite incluir manuales de producto y el historial completo del cliente sin truncar.
- Analisis de documentos largos en local: resumen, extraccion de datos y preguntas y respuestas sobre contratos, informes o libros completos, desplegando las cuantizaciones IQ4 en llama.cpp u Ollama sin depender de la nube.
- Agentes con llamadas a herramientas: la plantilla de chat incluye validacion de esquemas de herramientas en formatos json, xml y xml_typed, lo que permite integrar el modelo en bucles de agente que invocan APIs y APIs internas.
- Asistencia a la programacion en entornos aislados: los ficheros GGUF se ejecutan en LM Studio, Jan o llama.cpp dentro de redes sin salida a internet, un escenario habitual en entornos corporativos con requisitos de confidencialidad.
- Revision de repositorios y bases de codigo: con 512K tokens de contexto puede cargar varios ficheros y responder preguntas de refactorizacion o busqueda semantica sobre el codigo, siempre que el contenido este en ingles o el uso en otro idioma sea aceptable.
- Razonamiento matematico y problemas encadenados: el corpus de calibracion incluyo GSM8K, por lo que es una opcion razonable para tutoria o generacion de pasos intermedios en problemas aritmeticos, con validacion humana en produccion.
- Despliegue en estaciones de trabajo con GPU consumer: las variantes IQ4_XS e IQ4_NL reducen el peso a un rango manejable para GPUs de 8-12 GB, lo que facilita prototipos y demos locales frente a alternativas de mayor tamano.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible.

La model card solo documenta los parametros de calibracion de la cuantizacion (corpus `bartowski_v6`, `--chunks 40`, `--chunk 512`, aproximadamente 20.480 tokens) y no incluye metricas como MMLU, HumanEval o GSM8K, ni comparaciones con el modelo base en punto flotante.

## Requisitos de hardware

- VRAM estimada para inferencia: no disponible como cifra oficial. Como referencia orientativa a partir de los 9.000 millones de parametros, las cuantizaciones IQ3_M e IQ4_XS/IQ4_NL se situarian aproximadamente en el rango de 4 a 6 GB de pesos, mas la cache KV, que con 524.288 tokens de contexto puede crecer de forma muy significativa y dominar el consumo de memoria.
- GPU recomendadas: no disponibles en la informacion proporcionada. No se documentan pruebas en A100, H100, RTX 4090 ni otras GPU.
- GPU consumer: no hay confirmacion oficial; por tamano de pesos, las variantes IQ4 serian compatibles con GPUs de 8-12 GB siempre que se reduzca la longitud de contexto efectiva.
- Opciones de despliegue: llama.cpp, Ollama, LM Studio, Jan y Open WebUI, segun la model card. El repositorio tambien declara la libreria `transformers` y `endpoints_compatible`.
- Latencia y throughput: no disponibles. No se publican mediciones de tokens por segundo.
- Nota importante: el contexto maximo de 524.288 tokens es una cifra declarada por el autor; el consumo real de memoria de la cache KV a esa longitud no se detalla y debe validarse en el hardware objetivo.

## Comparativa con modelos similares

No se dispone de datos de rendimiento del modelo, por lo que la comparativa se limita a caracteristicas declaradas y queda marcada como no disponible en los apartados de calidad.

| Modelo | Parametros | Contexto | Licencia | Formatos | Rendimiento publicado |
|---|---|---|---|---|---|
| K2-Horizon-7B-i1-GGUF (este) | 9,00B denso | 524.288 tokens | Apache 2.0 | GGUF (IQ3_M, IQ4_XS, IQ4_NL) | No disponible |
| IFM/K2-Horizon-7B (base) | 9,00B denso | 524.288 tokens | Apache 2.0 | Pesos originales (`custom_code`) | No disponible |
| ggufvault/K2-Horizon-7B-GGUF | 9,00B denso | 524.288 tokens | Apache 2.0 | GGUF K-quant estandar (Q8_0, Q6_K, Q5_K_M, Q4_K_M) | No disponible |
| Otras alternativas de ~7-9B de la misma categoria | no disponible | no disponible | no disponible | no disponible | no disponible |

## Limitaciones y advertencias

- Idioma: solo se declara ingles (`en`). El rendimiento en castellano no esta respaldado por la documentacion y debe evaluarse antes de usarlo en produccion.
- Sesgos conocidos: no disponibles en la informacion proporcionada; al no detallarse la composicion del dataset de preentrenamiento, no es posible valorar sesgos.
- Riesgo de alucinacion: no hay evaluaciones publicadas de fidelidad ni de tasas de alucinacion. Un contexto de 524.288 tokens no garantiza el uso correcto de toda la informacion; conviene validar en tareas de recuperacion.
- Cuantizacion de bajo bit: IQ3_M e IQ4_XS introducen perdida de calidad frente a los pesos originales. La model card no cuantifica esa degradacion, por lo que se recomienda comparar contra el modelo base o contra la familia K-quant estandar antes de elegir variante.
- Codigo personalizado: el modelo base esta marcado con `custom_code`; cargarlo en transformers exige confiar en codigo remoto del repositorio, con el riesgo de seguridad asociado.
- Plantilla de chat compleja: la plantilla Jinja2 ocupa 52.156 caracteres e incluye validaciones que lanzan excepciones ante argumentos no soportados (`tool_presentation`, `tool_calling_format`, `tool_format`). Hay que usar los nombres correctos (`tool_presentation_format`, `tool_call_format`) y el modo `--jinja` en llama.cpp.
- Consumo de memoria a contexto maximo: el coste de la cache KV para 524.288 tokens no esta documentado; planificar el despliegue sin medirlo puede provocar fallos por falta de memoria.
- Licencia Apache 2.0: permisiva para uso comercial, pero conviene revisar los avisos de atribucion y las condiciones del modelo base IFM/K2-Horizon-7B.
- Nombre frente a parametros: la denominacion "7B" no coincide con los 9.000 millones de parametros declarados; dimensionar el hardware con la cifra real.
- Advertencia de origen: el repositorio es una cuantizacion de terceros (ggufvault) y no del autor original del modelo; la responsabilidad sobre el modelo base recae en IFM.

## Enlaces

- Repositorio GGUF i1: https://huggingface.co/ggufvault/K2-Horizon-7B-i1-GGUF
- Modelo base: https://huggingface.co/IFM/K2-Horizon-7B
- Cuantizaciones K-quant estandar: https://huggingface.co/ggufvault/K2-Horizon-7B-GGUF
- Perfil del cuantizador: https://huggingface.co/ggufvault
- Dataset de preentrenamiento: https://huggingface.co/datasets/IFM/K2-Horizon-Pretrain-Data
- Dataset de midtraining: https://huggingface.co/datasets/IFM/K2-Horizon-Midtrain-Data
- llama.cpp: https://github.com/ggml-org/llama.cpp
