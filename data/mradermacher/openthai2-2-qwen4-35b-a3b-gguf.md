# mradermacher/OpenThai2.2-Qwen4-35b-a3b-GGUF

## Resumen

OpenThai2.2-Qwen4-35b-a3b es un modelo de lenguaje de tipo mezcla de expertos (MoE) con capacidades de vision-lenguaje, desarrollado por el equipo iapp y publicado originalmente en Hugging Face. Esta ficha corresponde concretamente a la cuantizacion GGUF realizada por mradermacher, un conocido mantenedor de cuantizaciones estaticas de modelos abiertos. El modelo esta disenado para el idioma tailandes (th) y el ingles (en), y combina razonamiento, tool calling y procesamiento multimodal en una unica arquitectura.

El nombre del modelo sugiere una base derivada de la familia Qwen (etiquetada como Qwen4 en los tags), con una arquitectura MoE de aproximadamente 35 mil millones de parametros activos y 56.376.690.560 parametros totales segun los pesos safetensors del repositorio. Esta orientado a tareas conversacionales, razonamiento multi-paso y uso de herramientas, con soporte de imagenes a traves de los ficheros mmproj incluidos en la cuantizacion.

La relevancia de esta publicacion reside en que ofrece una via practica de desplegar un modelo MoE multimodal de gran tamano en hardware local mediante llama.cpp y formatos GGUF, con cuantizaciones que van desde Q2_K (25,7 GB) hasta Q8_0 (60,4 GB), lo que permite ajustar el equilibrio entre calidad y requisitos de memoria. La licencia Apache 2.0 facilita su adopcion tanto en investigacion como en productos comerciales.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer MoE con vision-lenguaje (segun tags del modelo) |
| Parametros totales | 56.376.690.560 |
| Parametros activos | aproximadamente 35B (segun nomenclatura del modelo; no confirmado en la model card) |
| Longitud de contexto | no disponible |
| Tipos de cuantizacion | Q2_K, Q3_K_S, Q3_K_M, Q3_K_L, IQ4_XS, Q4_K_S, Q4_K_M, Q5_K_S, Q5_K_M, Q6_K, Q8_0, mmproj-Q8_0, mmproj-f16 |
| Idiomas soportados | tailandes (th), ingles (en) |
| Licencia | Apache 2.0 |
| Formato de pesos | GGUF (cuantizaciones estaticas); modelo base en transformers |

## Arquitectura y entrenamiento

La informacion disponible no detalla la arquitectura interna mas alla de los tags, que indican un diseno MoE (mezcla de expertos) con componentes de vision-lenguaje. El nombre "Qwen4" y la estructura de parametros (56,4B totales con aproximadamente 35B activos) apuntan a una arquitectura de expertos dispersos similar a las familias Qwen MoE, pero no se confirma en la model card el numero de expertos, el enrutador ni la proporcion de parametros activos por token.

No se dispone de informacion sobre el volumen de tokens de entrenamiento, la composicion del dataset, el uso de RLHF/DPO ni innovaciones tecnicas especificas (atencion lineal, decodificacion especulativa, etc.). La model card del repositorio de cuantizacion se limita a describir el proceso de cuantizacion estatica y a listar los ficheros generados, sin entrar en detalles del entrenamiento del modelo base `iapp/OpenThai2.2-Qwen4-35b-a3b`.

## Capacidades

- Generacion de texto conversacional en tailandes e ingles.
- Razonamiento multi-paso (tag "reasoning" en la model card).
- Tool calling / function calling (tag "tool-calling").
- Procesamiento de vision-lenguaje mediante los ficheros mmproj (Q8_0 y f16).
- Capacidades de agente y razonamiento encadenado, segun los tags del modelo.
- Soporte multimodal: entrada de imagenes combinada con texto.
- Compatibilidad con endpoints (tag "endpoints_compatible").
- No se detallan capacidades especificas de codigo, matematicas o audio en la informacion disponible.

## Casos de uso

- Atencion al cliente en tailandes: el modelo puede gestionar conversaciones multi-turno en tailandes e ingles, aprovechando su naturaleza MoE para mantener coste computacional contenido por token activo en despliegues con llama.cpp.
- Procesamiento de documentos con imagenes: gracias a los ficheros mmproj incluidos, se puede usar para extraer informacion de capturas, formularios o documentos escaneados combinando vision y texto.
- Asistentes con tool calling: integrable en pipelines que requieran invocar APIs externas o funciones, usando el soporte de function calling declarado en los tags.
- Razonamiento multi-paso en investigacion: util para tareas que requieran descomposicion de problemas y cadenas de razonamiento, con la ventaja de poder ejecutarse en local mediante cuantizaciones Q4_K_M o Q5_K_M.
- Despliegue en infraestructura propia con llama.cpp u Ollama: las cuantizaciones desde Q2_K hasta Q8_0 permiten ajustar el modelo a distintos presupuestos de memoria, desde estaciones de trabajo con 32 GB de RAM/VRAM hasta servidores con GPUs de 80 GB.
- Prototipado rapido en entornos sin GPU dedicada: la cuantizacion Q2_K (25,7 GB) o IQ4_XS (31,8 GB) permite ejecutar el modelo en CPU con RAM suficiente, aunque con perdida de calidad.
- Evaluacion comparativa de modelos MoE multilingues: util como referencia para investigadores que estudien el rendimiento de modelos tailandes-ingles frente a alternativas como Qwen o Llama.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible.

## Requisitos de hardware

- VRAM/RAM estimada segun cuantizacion: Q2_K 25,7 GB; Q3_K_S 27,9 GB; Q3_K_M 29,6 GB; Q3_K_L 31,0 GB; IQ4_XS 31,8 GB; Q4_K_S 35,3 GB; Q4_K_M 36,7 GB; Q5_K_S 40,8 GB; Q5_K_M 41,6 GB; Q6_K 51,8 GB; Q8_0 60,4 GB. Los ficheros mmproj anaden 0,7 GB (Q8_0) o 1,0 GB (f16) para funcionalidad multimodal.
- GPU recomendadas: para Q8_0 se requiere una GPU con al menos 64-80 GB (A100 80GB, H100 80GB). Para Q4_K_M, una RTX 4090 (24 GB) no es suficiente por si sola; se necesitarian dos GPUs o combinar VRAM y RAM del sistema. Para Q2_K, una RTX 3090/4090 con 24 GB sigue siendo insuficiente en solitario, por lo que se recomienda offloading parcial a RAM.
- Cabe en consumer GPU: no de forma completa en ninguna consumer GPU actual de 24 GB; requiere offloading a RAM del sistema o configuraciones multi-GPU.
- Opciones de despliegue: llama.cpp, Ollama, y cualquier runtime compatible con GGUF. El modelo base puede ejecutarse con transformers y vLLM si se dispone del formato original.
- Latencia y throughput: no disponibles en la informacion proporcionada.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Licencia | Formato | Notas |
|---|---|---|---|---|---|
| OpenThai2.2-Qwen4-35b-a3b (esta ficha) | 56,4B totales / ~35B activos | no disponible | Apache 2.0 | GGUF, transformers | MoE multimodal th/en |
| Qwen3-30B-A3B (referencia mradermacher) | ~30B totales / 3B activos | no disponible | Apache 2.0 | GGUF | MoE, sin vision declarada |
| Qwen3.8-9B-Distill (referencia mradermacher) | ~9B | no disponible | no disponible | GGUF | Destilado, no MoE |

La comparativa se limita a modelos del mismo mantenedor de cuantizaciones, ya que no se dispone de datos de rendimiento ni de especificaciones detalladas de alternativas directas en la informacion proporcionada.

## Limitaciones y advertencias

- No se dispone de informacion sobre sesgos conocidos del modelo base.
- Riesgo de alucinacion inherente a los modelos de lenguaje; no se documenta mitigacion especifica.
- Idiomas soportados limitados a tailandes e ingles; el rendimiento en castellano no esta garantizado.
- La longitud de contexto no esta documentada, lo que impide planificar despliegues que dependan de ventanas largas.
- Las cuantizaciones de baja calidad (Q2_K, Q3_K_S) pueden degradar notablemente el rendimiento; se recomienda Q4_K_M o superior para produccion.
- El modelo requiere offloading a RAM en hardware consumer, lo que incrementa la latencia.
- La licencia Apache 2.0 permite uso comercial, pero conviene verificar la licencia del modelo base `iapp/OpenThai2.2-Qwen4-35b-a3b` por si difiere.
- No se documentan limitaciones especificas de la cuantizacion multimodal (mmproj) en la informacion disponible.

## Enlaces

- Repositorio Hugging Face de la cuantizacion: https://huggingface.co/mradermacher/OpenThai2.2-Qwen4-35b-a3b-GGUF
- Modelo base: https://huggingface.co/iapp/OpenThai2.2-Qwen4-35b-a3b
- Cuantizaciones imatrix (i1): https://huggingface.co/mradermacher/OpenThai2.2-Qwen4-35b-a3b-i1-GGUF
- Pagina de descargas del mantenedor: https://hf.tst.eu/model#OpenThai2.2-Qwen4-35b-a3b-GGUF
- README de referencia para uso de GGUF: https://huggingface.co/TheBloke/KafkaLM-70B-German-V0.1-GGUF
- Solicitudes de cuantizacion: https://huggingface.co/mradermacher/model_requests
- GitHub del mantenedor: https://github.com/mradermacher
- Grafico comparativo de cuantizaciones: https://www.nethype.de/huggingface_embed/quantpplgraph.png
- Notas sobre cuantizaciones de Artefact2: https://gist.github.com/Artefact2/b5f810600771265fc1e39442288e8ec9
