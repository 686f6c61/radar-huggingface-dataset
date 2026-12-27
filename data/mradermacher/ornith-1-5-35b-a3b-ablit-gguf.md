# mradermacher/Ornith-1.5-35B-A3B-ablit-GGUF

## Resumen

Ornith-1.5-35B-A3B-ablit-GGUF es una coleccion de cuantizaciones GGUF estaticas del modelo peelsa/Ornith-1.5-35B-A3B-ablit, publicada el 24 de diciembre de 2026 por el cuantizador mradermacher. El modelo de origen es una variante "abliterated" (con las capas de rechazo modificadas para reducir la censura en las respuestas) de un modelo de arquitectura MoE con 35.505.251.456 parametros totales y 3B parametros activos, segun la nomenclatura A3B del identificador. La model card disponible no documenta detalles de entrenamiento, contexto ni benchmarks.

El repositorio incluye conversiones en 12 formatos GGUF, desde Q2_K (13,4 GB) hasta Q8_0 (37,9 GB), ademas de dos ficheros mmproj para soporte multimodal (Q8_0 y f16). El tamano total del repositorio es de 244,7 GB. La licencia es MIT, lo que permite uso comercial y modificaciones sin restricciones.

Es relevante porque ofrece versiones optimizadas para llama.cpp, Ollama y otros motores basados en GGUF de un modelo MoE de ~35B totales que, con solo 3B parametros activos por token, puede ejecutarse en hardware de consumo con cuantizaciones Q4. La variante abliterated interesa a desarrolladores que necesitan reducir fricciones de rechazo en aplicaciones creativas o de analisis, siempre con las cautelas que implica este tipo de modificacion.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | MoE (mixture of experts), segun la nomenclatura A3B del identificador; detalles de la arquitectura base no disponibles |
| Parametros totales | 35.505.251.456 (~35,5B) |
| Parametros activos | ~3B (inferido de la nomenclatura A3B; no confirmado en la model card) |
| Longitud de contexto | no disponible |
| Tipos de cuantizacion | Q2_K, Q3_K_S, Q3_K_M, Q3_K_L, IQ4_XS, Q4_K_S, Q4_K_M, Q5_K_S, Q5_K_M, Q6_K, Q8_0, x-f16, mmproj-Q8_0, mmproj-f16 |
| Idiomas soportados | en (ingles) |
| Licencia | MIT |
| Formato de pesos | GGUF (cuantizaciones estaticas, convert_type: hf) |

## Arquitectura y entrenamiento

La model card del repositorio GGUF no documenta ni la arquitectura interna ni el proceso de entrenamiento del modelo base peelsa/Ornith-1.5-35B-A3B-ablit. La unica informacion estructural deducible proviene de los metadatos del Hub y del identificador: 35.505.251.456 parametros totales con la convencion A3B, que en la nomenclatura habitual indica 3B parametros activos por token en una arquitectura MoE. El sufijo "ablit" indica que el modelo ha sido sometido al procedimiento de abliteration, que modifica los pesos de las capas de atencion/MLP responsables de los comportamientos de rechazo para reducir la censura en las respuestas.

No hay datos disponibles sobre el numero de tokens de entrenamiento, la composicion del dataset, el uso de RLHF o DPO, ni sobre innovaciones tecnicas especificas (decodificacion especulativa, atencion lineal, etc.). Tampoco se especifica si el modelo base es un transformer puro o una arquitectura hibrida. La existencia de ficheros mmproj (Q8_0 y f16) indica que el modelo base tiene algun componente multimodal, pero la model card no detalla capacidades de vision.

## Capacidades

- Generacion de texto y conversacion en ingles (tag conversational).
- Razonamiento y generacion de texto de proposito general, inferido de su categoria de modelo base; no confirmado con datos.
- Capacidad multimodal potencial: los ficheros mmproj-Q8_0 y mmproj-f16 apuntan a soporte de entrada visual, aunque la model card no documenta que tipo de modalidad ni de que forma.
- Variante abliterated: menor tendencia al rechazo ante peticiones sensibles en comparacion con el modelo original.
- Soporte de tool calling / function calling: no disponible en la informacion.
- Soporte de agentes y razonamiento multi-paso: no disponible en la informacion.
- Capacidades multilingues: solo ingles declarado.
- Capacidad especial de modo thinking: no disponible en la informacion.

## Casos de uso

- Despliegue local en estaciones de trabajo con GPU consumer: al ser un MoE de 3B parametros activos, las cuantizaciones Q4_K_M (21,8 GB) y Q4_K_S (20,5 GB) pueden ejecutarse en GPUs de 24 GB como la RTX 4090 mediante llama.cpp u Ollama, manteniendo una calidad comparable al modelo original.
- Servidores de inferencia sin GPU dedicada: las cuantizaciones Q2_K (13,4 GB) y Q3_K_S (15,7 GB) permiten ejecutar el modelo en CPU con memoria RAM moderada, adecuado para prototipos y entornos de desarrollo.
- Asistentes conversacionales en ingles: el tag conversational y el soporte de plantillas de chat en llama.cpp lo hacen util para prototipar chatbots de dominio general, con la ventaja del bajo coste de inferencia del MoE.
- Experimentacion en generacion creativa sin filtros: la variante abliterated reduce los rechazos en tareas creativas (ficcion, guiones, contenido sensible) donde el modelo original podria negarse, aunque sigue requiriendo revision humana.
- Analisis multimodal con los ficheros mmproj: si el modelo base confirma capacidades de vision, los ficheros mmproj permiten ejecutar tareas de imagen-a-texto a traves de llama.cpp, con un componente visual independiente del fichero GGUF principal.
- Investigacion sobre abliteration: util para comparar el comportamiento antes y despues del procedimiento abliterated, evaluando en que medida cambia la calidad y la tendencia al rechazo en un MoE de 35B.
- Integracion en aplicaciones de escritorio: con GGUF es facil embarcar el modelo en apps locales (LM Studio, Jan, Ollama) que sirven modelos por API compatible con OpenAI, gracias al tag endpoints_compatible.
- Fine-tuning con LoRA/QLoRA: los pesos base en el repositorio original (antes de la cuantizacion) son compatibles con transformers, permitiendo adaptaciones especificas antes de volver a cuantizar a GGUF.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible. La model card no incluye evaluaciones de MMLU, HumanEval, GSM8K ni de ninguna otra tarea, ni comparaciones con modelos similares.

## Requisitos de hardware

- VRAM estimada para inferencia (tamanos de fichero GGUF): Q2_K 13,4 GB; Q3_K_S 15,7 GB; Q3_K_M 17,3 GB; Q3_K_L 18,7 GB; IQ4_XS 19,5 GB; Q4_K_S 20,5 GB; Q4_K_M 21,8 GB; Q5_K_S 24,7 GB; Q5_K_M 25,5 GB; Q6_K 29,3 GB; Q8_0 37,9 GB. A estos valores hay que anadir la VRAM para el contexto KV cache, no cuantificado en los datos.
- GPU recomendadas: para Q4_K_M completa en GPU se necesitan 24 GB (RTX 4090, RTX 3090, A6000) dejando margen para el contexto; para Q5 y Q6 se recomienda 32 GB (A100 40GB, H100). Para Q8_0 se necesitan ~40 GB, optimo en A100 40GB o H100.
- Cabida en GPU consumer: si. Q4_K_S y Q4_K_M (20,5 a 21,8 GB) caben en RTX 4090 o RTX 3090 con contexto moderado; Q3 y Q2 caben en GPUs de 16 GB (RTX 4060 Ti 16GB, RTX 4080) o en 12-16 GB con offloading parcial a RAM.
- Opciones de despliegue: llama.cpp, Ollama, LM Studio, Jan y otros engines compatibles con GGUF. No se menciona vLLM ni TGI en la informacion, aunque el repositorio original (antes de cuantizar) usa la libreria transformers.
- Al ser MoE con 3B activos, el throughput deberia ser sensiblemente mayor que el de un modelo denso de 35B, pero no hay datos de latencia ni tokens por segundo publicados.
- La model card recomienda Q4_K_S o Q4_K_M como opciones "fast, recommended", y Q6_K como "very good quality".
- Las cuantizaciones ponderadas/imatrix estan disponibles en el repositorio separado: https://huggingface.co/mradermacher/Ornith-1.5-35B-A3B-ablit-i1-GGUF

## Comparativa con modelos similares

| Modelo | Parametros totales | Parametros activos | Contexto | Idiomas | Licencia | Formato | Notas |
|---|---|---|---|---|---|---|---|
| Ornith-1.5-35B-A3B-ablit-GGUF (este) | 35,5B | ~3B (inferido) | no disponible | en | MIT | GGUF | Variante abliterated, 12 cuantizaciones + mmproj |
| peelsa/Ornith-1.5-35B-A3B-ablit | 35,5B | ~3B (inferido) | no disponible | en | MIT | safetensors (transformers) | Modelo base del que derivan estas cuantizaciones |
| Otros modelos abliterated del mismo cuantizador (mradermacher) | variable | variable | variable | variable | variable | GGUF | Repositorio familiar; no hay datos concretos en la informacion |
| Modelos MoE densos comparables (p. ej. Mixtral, Qwen-MoE) | variable | variable | variable | variable | variable | variable | No se dispone de datos especificos en la informacion proporcionada |

No se ha proporcionado informacion sobre modelos comparables concretos, por lo que la tabla se limita a las referencias explicitas disponibles.

## Limitaciones y advertencias

- Solo ingles declarado como idioma soportado: el rendimiento en castellano u otros idiomas es desconocido y probablemente inferior.
- Variante abliterated: el procedimiento reduce los rechazos, pero tambien puede degradar la calidad general en tareas tangenciales (coherencia, seguridad, instrucciones complejas) y facilita la generacion de contenido problematico. Requiere filtros y politicas de uso adicionales si se despliega en produccion.
- Riesgo de alucinacion inherente a los modelos de lenguaje; no hay datos especificos de evaluacion de fidelidad.
- No hay informacion sobre longitud de contexto: no puede planificarse el caso de uso sin consultar el modelo base.
- Los ficheros mmproj pueden inducir a pensar en capacidades de vision no confirmadas en la model card; es necesario validar con el modelo base.
- La informacion de arquitectura, entrenamiento y benchmarks es escasa; conviene consultar la documentacion del modelo base peelsa/Ornith-1.5-35B-A3B-ablit antes de adoptarlo.
- Licencia MIT: sin restricciones comerciales, pero el autor del modelo base y del procedimiento abliterated podrian tener consideraciones eticas no vinculantes legalmente.
- El tamano total del repositorio (244,7 GB) implica que descargar la coleccion completa no es practico; seleccionar la cuantizacion necesaria.
- El estado de la cuantizacion (24-12-2026) es muy reciente: puede haber errores no detectados en la conversion.

## Enlaces

- Hugging Face (este repo): https://huggingface.co/mradermacher/Ornith-1.5-35B-A3B-ablit-GGUF
- Modelo base: https://huggingface.co/peelsa/Ornith-1.5-35B-A3B-ablit
- Cuantizaciones imatrix/ponderadas: https://huggingface.co/mradermacher/Ornith-1.5-35B-A3B-ablit-i1-GGUF
- Pagina de descarga del cuantizador: https://hf.tst.eu/model#Ornith-1.5-35B-A3B-ablit-GGUF
- FAQ y peticiones del cuantizador: https://huggingface.co/mradermacher/model_requests
- Guia sobre uso de GGUF (TheBloke): https://huggingface.co/TheBloke/KafkaLM-70B-German-V0.1-GGUF
- Grafica comparativa de calidad de cuantizaciones (ikawrakow): https://www.nethype.de/huggingface_embed/quantpplgraph.png
- Analisis de Artefact2 sobre tipos de cuantizacion: https://gist.github.com/Artefact2/b5f810600771265fc1e39442288e8ec9
