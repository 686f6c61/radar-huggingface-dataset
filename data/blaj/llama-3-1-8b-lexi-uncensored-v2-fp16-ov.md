# blaj/Llama-3.1-8B-Lexi-Uncensored-V2-fp16-ov

## Resumen

Llama-3.1-8B-Lexi-Uncensored-V2-fp16-ov es una conversion a formato OpenVINO IR en precision FP16 del modelo Orenguteng/Llama-3.1-8B-Lexi-Uncensored-V2, un fine-tune sin censura (abliterated) de Llama 3.1 8B de Meta. El autor de la conversion es el usuario de Hugging Face blaj, que publica tres variantes de cuantizacion (int4, int8 y fp16) orientadas a la inferencia en hardware Intel, en particular las GPU integradas Arc y las CPU Core Ultra.

El modelo resuelve el problema de desplegar un LLM de 8.000 millones de parametros en equipos sin GPU dedicada de gran VRAM, aprovechando el runtime OpenVINO y el servidor OpenVINO Model Server (OVMS). La arquitectura es un transformer decoder-only clasico de Llama 3.1: 32 capas, dimension oculta de 4096 y vocabulario de 128.256 tokens. Esta build concreta es la de mayor precision de las tres y, por tanto, la de mayor calidad numerica pero menor throughput.

Su relevancia es acotada: se trata de una conversion de infraestructura, no de un modelo nuevo, con 13 descargas y 0 likes en el momento de la consulta. Resulta util para quien necesite ejecutar un modelo de 8B sin filtros sobre hardware Intel con OpenVINO, pero no aporta innovaciones de arquitectura ni de entrenamiento respecto al modelo base.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | LlamaForCausalLM (transformer decoder-only), 32 capas, hidden 4096, vocab 128256 |
| Parametros totales | 8.000 millones (aproximado, derivado de Llama 3.1 8B) |
| Parametros activos | no disponible (no es MoE) |
| Longitud de contexto | no disponible en la informacion proporcionada (el modelo base Llama 3.1 soporta 128K, pero la conversion no lo declara) |
| Tipos de cuantizacion | FP16 (esta build), ademas de builds hermanas int4 e int8 |
| Idiomas soportados | no disponible |
| Licencia | llama3.1 (Llama 3.1 Community License) |
| Formato de pesos | OpenVINO IR (no safetensors ni GGUF); origen BF16 safetensors en 4 shards |
| Estado interno | Stateful (expone beam_idx) |
| Tamano del repositorio | 16,1 GB (15 GB segun la model card) |
| Libreria | openvino |

## Arquitectura y entrenamiento

La arquitectura subyacente es la de Llama 3.1 8B: un transformer decoder-only con 32 capas, atencion multi-cabeza con RoPE, normalizacion RMSNorm y activacion SwiGLU, con un vocabulario de 128.256 tokens. El fine-tune de Orenguteng aplica una tecnica de abliteration sobre el modelo base de Meta, orientada a eliminar la direccion de rechazo en el espacio de activaciones para producir respuestas sin filtros de seguridad. No se dispone de informacion sobre el dataset de abliteration, el numero de tokens de entrenamiento ni si hubo etapas de RLHF o DPO en el fine-tune.

La conversion realizada por blaj no modifica los pesos en esta build (FP16 sin cuantizar), sino que transforma el grafo a OpenVINO IR mediante `optimum-cli export openvino --task text-generation-with-past --weight-format fp16`, con transformers 5.5.0 y optimum-intel 2.2.0. La model card menciona una segunda etapa con `nncf.compress_weights` que, en el caso de las builds cuantizadas, evita la exportacion directa a int4 en una sola pasada por problemas de memoria en maquinas de 30 GB. Esta build FP16 no incluye metadatos de localizadores de estados ocultos (`hidden_states_decoder_layers`), por lo que no puede usarse como objetivo DFlash ni tiene emparejamiento con modelo draft para decodificacion especulativa.

## Capacidades

- Generacion de texto conversacional y continuacion de texto sin filtrado de seguridad, como consecuencia del fine-tune abliterated.
- Razonamiento general y respuesta a instrucciones heredadas de Llama 3.1 8B.
- Generacion de codigo y matematicas basicas, en linea con las capacidades del modelo base (no verificadas en esta conversion).
- Soporte multilingue heredado de Llama 3.1, aunque la model card no declara idiomas concretos.
- Servicio mediante OpenVINO Model Server con configuracion stateful y `beam_idx` expuesto, apto para peticiones concurrentes con `nireq` configurable.
- No se declara soporte explicito de tool calling, function calling ni modo de razonamiento extendido (etiquetas think) en la informacion disponible.

## Casos de uso

- Prototipado de asistentes conversacionales sin filtros en estaciones de trabajo con GPU integrada Intel Arc: el modelo cabe en memoria unificada y se sirve con OVMS en el dispositivo GPU, lo que permite iterar sobre prompts y politicas de contenido antes de decidir un despliegue mayor.
- Investigacion sobre alineacion y seguridad: util para estudiar el comportamiento de un modelo abliterated frente a su base, comparando tasas de rechazo y calidad de respuesta en el mismo hardware y con la misma configuracion de decodificacion.
- Generacion de texto creativo y narrativa sin restricciones tematicas, aprovechando la ausencia de filtros para guiones, ficcion o contenido editorial que otros modelos rechazan.
- Evaluacion de rendimiento de OpenVINO en hardware Intel: esta build FP16 sirve como referencia de calidad maxima frente a las variantes int4 e int8, permitiendo medir la perdida de calidad por cuantizacion con el mismo runtime.
- Despliegue en entornos air-gapped o de borde con CPU Core Ultra: al ser un IR autocontenido de 15-16 GB, puede copiarse a un equipo sin conexion y servirse localmente sin dependencias de la nube.
- Docencia y formacion en inferencia de LLM: el repositorio incluye una guia de conversion y una configuracion de OVMS lista para usar, lo que lo hace adecuado como ejemplo practico de exportacion y servicio de modelos con OpenVINO.

## Benchmarks y rendimiento

La model card publica un unico benchmark de throughput en decodificacion, medido en un Intel Core Ultra 7 258V (GPU integrada Arc 130V/140V), 30 GB de RAM, OpenVINO Model Server 2026.4.0 sobre GPU, decodificacion greedy, 128 tokens nuevos, media de 3 ejecuciones tras calentamiento:

| Build | tok/s | Relativo a int4 |
|---|---|---|
| int4 | 23,5 | 1,00x |
| int8 | 11,3 | 0,48x |
| fp16 (esta build) | 6,0 | 0,26x |

La model card atribuye la diferencia a que la decodificacion en esta iGPU esta limitada por ancho de banda de memoria, de modo que el throughput escala casi exactamente con el tamano del modelo. No se han publicado resultados de benchmarks de calidad (MMLU, HumanEval, GSM8K) en la informacion disponible.

## Requisitos de hardware

- VRAM o memoria unificada: al menos 16 GB para cargar el IR FP16 completo; en GPU integrada Intel Arc se usa memoria del sistema compartida, por lo que se recomienda un equipo con 30 GB de RAM o mas.
- GPU recomendadas: GPU integrada Intel Arc 130V/140V (referencia medida), asi como GPUs Intel Arc dedicadas y aceleradores Intel con soporte OpenVINO; no hay datos para A100, H100 ni RTX 4090 en esta build.
- GPU de consumo: no se ha validado en GPUs NVIDIA consumer; el formato OpenVINO IR esta pensado para hardware Intel, aunque OpenVINO puede ejecutar sobre CPU x86 de forma generica.
- Opciones de despliegue: OpenVINO Model Server (OVMS) con `target_device: GPU`, `nireq: 8` y `PERFORMANCE_HINT: THROUGHPUT`; tambien es posible usar la API de OpenVINO Runtime directamente. No es compatible con vLLM, llama.cpp, Ollama ni TGI en su formato actual.
- Latencia y throughput: 6,0 tok/s en decodificacion single-stream sobre la iGPU de referencia; el throughput agregado con multiples streams no se ha publicado.
- Requisito adicional: el directorio del modelo debe incluir un `graph.pbtxt` copiado de otro modelo LLM de OVMS para que el servidor arranque.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Formato | Licencia | Notas |
|---|---|---|---|---|---|
| Llama-3.1-8B-Lexi-Uncensored-V2-fp16-ov (este) | 8B | no disponible | OpenVINO IR FP16 | Llama 3.1 | 6,0 tok/s en Arc 130V/140V |
| Llama-3.1-8B-Lexi-Uncensored-V2-int4-ov | 8B | no disponible | OpenVINO IR int4 | Llama 3.1 | 23,5 tok/s, menor huella, misma familia |
| Llama-3.1-8B-Lexi-Uncensored-V2-int8-ov | 8B | no disponible | OpenVINO IR int8 | Llama 3.1 | 11,3 tok/s, compromiso intermedio |
| Orenguteng/Llama-3.1-8B-Lexi-Uncensored-V2 (base) | 8B | 128K (segun Llama 3.1) | safetensors BF16 | Llama 3.1 | Requiere runtime estandar (transformers, vLLM) |

No se dispone de datos de benchmarks de calidad que permitan comparar el rendimiento cognitivo frente a otras alternativas de 8B.

## Limitaciones y advertencias

- Modelo sin censura: las salidas no estan filtradas y pueden incluir contenido ofensivo, ilegal o danino; es imprescindible evaluar y aplicar filtros propios antes de cualquier despliegue en produccion.
- Riesgo de alucinacion: como cualquier LLM de 8B, puede generar informacion falsa con aparente seguridad, especialmente en dominios especializados.
- La model card no declara idiomas soportados ni longitud de contexto efectiva para esta conversion; no debe asumirse el contexto de 128K del modelo base sin verificacion.
- Licencia Llama 3.1 Community License: impone restricciones de uso comercial (clausula de 700 millones de usuarios mensuales), obligaciones de atribucion y politicas de uso aceptable; no es una licencia open source pura.
- El formato OpenVINO IR limita el despliegue a hardware y runtime Intel; no es portable a ecosistemas NVIDIA ni a herramientas como llama.cpp u Ollama.
- Ausencia de metadatos de estados ocultos: no admite decodificacion especulativa DFlash ni emparejamiento con modelo draft, lo que limita las optimizaciones de latencia.
- Requiere un `graph.pbtxt` externo para funcionar con OVMS, un paso manual que puede provocar errores de configuracion.
- Repositorio con muy poca traccion (13 descargas, 0 likes): no hay validacion comunitaria extensa de su comportamiento.

## Enlaces

- Repositorio Hugging Face: https://huggingface.co/blaj/Llama-3.1-8B-Lexi-Uncensored-V2-fp16-ov
- Modelo base: https://huggingface.co/Orenguteng/Llama-3.1-8B-Lexi-Uncensored-V2
- Build int4: https://huggingface.co/blaj/Llama-3.1-8B-Lexi-Uncensored-V2-int4-ov
- Build int8: https://huggingface.co/blaj/Llama-3.1-8B-Lexi-Uncensored-V2-int8-ov
- Guia de conversion a OpenVINO IR: https://devnotes.page/posts/how-to-convert-models-to-openvino-ir/
- Perfil del autor: https://huggingface.co/blaj
