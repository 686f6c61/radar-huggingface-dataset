# mradermacher/Qwen3-8B-OBLITERATED-Hybrid-Lexotomy-GGUF

## Resumen

Qwen3-8B-OBLITERATED-Hybrid-Lexotomy-GGUF es una cuantizacion estatica en formato GGUF del modelo 0xkaiken/Qwen3-8B-OBLITERATED-Hybrid-Lexotomy, un derivado del Qwen3-8B de Alibaba. El trabajo de cuantizacion lo ha realizado mradermacher, un conocido publicador de versiones GGUF de modelos open source, que distribuye el resultado bajo licencia Apache 2.0. El modelo base parte de la arquitectura Qwen3 de 8.190.735.360 parametros y ha sido sometido a dos transformaciones: abliteration (eliminacion de la direccion de rechazo en el espacio de activaciones) y lexotomy (cirugia de vocabulario).

La relevancia de esta ficha es doble. Por un lado, documenta un ejemplo practico de modelo "abliterated", una tecnica de investigacion que busca reducir el comportamiento de rechazo del modelo sin reentrenar. Por otro, muestra un caso de vocabulario modificado (vocab-surgery), que puede afectar al tokenizador y, por tanto, a la compatibilidad con herramientas y pipelines estandar. El repositorio contiene 11 cuantizaciones distintas, desde Q2_K (3,4 GB) hasta f16 (16,5 GB), lo que permite desplegarlo en hardware muy diverso.

Se trata de un modelo de investigacion, con solo 65 descargas y 0 likes en el momento de la consulta, y sin model card detallada del autor original mas alla de los metadatos. No se han publicado resultados de benchmarks ni detalles del proceso de entrenamiento o de las tecnicas aplicadas. La informacion disponible es suficiente para caracterizar el artefacto y su despliegue, pero no para evaluar su calidad frente al Qwen3-8B original.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer decoder-only (heredada de Qwen3-8B); no se detalla en la informacion disponible |
| Parametros totales | 8.190.735.360 |
| Parametros activos | no disponible (no es un modelo MoE) |
| Longitud de contexto | no disponible en la informacion proporcionada (el Qwen3-8B base soporta contexto largo, pero no se confirma para este derivado) |
| Tipos de cuantizacion | Q2_K, Q3_K_S, Q3_K_M, Q3_K_L, IQ4_XS, Q4_K_S, Q4_K_M, Q5_K_S, Q5_K_M, Q6_K, Q8_0, f16 |
| Idiomas soportados | en, zh, tr, multilingual |
| Licencia | Apache 2.0 |
| Formato de pesos | GGUF (cuantizaciones estaticas); el modelo base esta en safetensors |
| Tamano del repo | 73,4 GB (incluye todas las cuantizaciones) |
| Libreria declarada | transformers |
| Modelo base | 0xkaiken/Qwen3-8B-OBLITERATED-Hybrid-Lexotomy |

## Arquitectura y entrenamiento

La arquitectura subyacente es la de Qwen3-8B, un transformer decoder-only con atencion por causalidad. Sobre esa base, el autor original (0xkaiken) aplico dos tecnicas de modificacion post-entrenamiento: abliteration, que identifica y elimina la direccion de activacion asociada al rechazo de peticiones, y lexotomy, una cirugia sobre el vocabulario del tokenizador. El resultado se distribuye como modelo "Hybrid-Lexotomy", aunque no se documenta en la informacion disponible el alcance exacto de la modificacion del vocabulario ni como afecta al tokenizador original de Qwen3.

No se dispone de informacion sobre el numero de tokens de entrenamiento, la composicion del dataset, ni si hubo fases de RLHF o DPO en el modelo base. Tampoco se detalla el metodo concreto de abliteration empleado (por ejemplo, si se uso la herramienta Obliteratus referenciada en los tags). El trabajo de mradermacher se limita a la conversion a GGUF y a la generacion de cuantizaciones estaticas; los metadatos internos indican `quantize_version: 2`, `output_tensor_quantised: 1` y `convert_type: hf`, es decir, conversion desde pesos Hugging Face con cuantizacion de tensores de salida.

## Capacidades

- Generacion de texto conversacional y razonamiento, heredadas del Qwen3-8B base.
- Modo de razonamiento con etiquetas think, segun los tags del repositorio (`reasoning`).
- Capacidades multilingues limitadas a los idiomas declarados: ingles, chino, turco y multilingue generico.
- Uso en pipelines de transformers y en motores compatibles con GGUF.
- No se documenta soporte explicito de tool calling, function calling ni uso agente en la informacion disponible.
- No se documentan capacidades de vision ni audio.
- El efecto practico de la abliteration es una reduccion del comportamiento de rechazo, aunque no se cuantifica en la model card.

## Casos de uso

- Investigacion sobre alineacion y seguridad: el modelo permite estudiar como la abliteration afecta a las respuestas ante peticiones sensibles, comparandolo con el Qwen3-8B original en entornos controlados de laboratorio.
- Analisis de cirugia de vocabulario: util para investigadores que quieran examinar como la modificacion del tokenizador (lexotomy) impacta en la tokenizacion, la perplejidad y la coherencia en distintos idiomas.
- Despliegue local en estaciones de trabajo: con cuantizaciones Q4_K_M (5,1 GB) o Q5_K_M (6,0 GB) cabe en GPUs de consumo con 8-12 GB de VRAM, lo que permite experimentar sin infraestructura dedicada.
- Generacion de texto en ingles y chino: el modelo conserva las capacidades multilingues del Qwen3 base para tareas de redaccion y resumen en esos idiomas, con la advertencia de que la calidad tras las modificaciones no esta verificada.
- Prototipado de asistentes conversacionales: al ser un modelo de 8B en GGUF, se puede integrar en llama.cpp u Ollama para pruebas de concepto de chat multi-turno en local.
- Evaluacion comparativa de cuantizaciones: el repositorio ofrece 11 variantes, lo que permite medir el impacto de la cuantizacion en calidad y velocidad sobre un mismo modelo base modificado.
- Estudio de robustez del tokenizador: util para comprobar si pipelines existentes (por ejemplo, los que asumen el vocabulario de Qwen3) siguen funcionando tras la lexotomy.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible.

## Requisitos de hardware

- VRAM estimada para inferencia: aproximadamente el tamano del archivo mas el contexto. Q4_K_M (5,1 GB) requiere unos 6-7 GB con contexto moderado; Q8_0 (8,8 GB) requiere unos 10-11 GB; f16 (16,5 GB) requiere unos 18-20 GB.
- GPU recomendadas: RTX 3060 12 GB o RTX 4060 Ti 16 GB para Q4_K_M y Q5_K_M; RTX 4090 (24 GB) para Q8_0 y f16; A100 o H100 para despliegues con mucho contexto o batched inference.
- Cabe en GPU de consumo: si, con cuantizaciones Q2_K a Q5_K_M en GPUs de 8-12 GB; Q6_K y Q8_0 en GPUs de 16-24 GB.
- Opciones de despliegue: llama.cpp, Ollama, LM Studio y cualquier runtime compatible con GGUF. Para transformers se necesita el modelo base en safetensors, no estas cuantizaciones.
- Latencia y throughput: no disponibles en la informacion proporcionada; dependen del hardware y de la cuantizacion elegida.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Licencia | Formato | Notas |
|---|---|---|---|---|---|
| Qwen3-8B-OBLITERATED-Hybrid-Lexotomy-GGUF (este) | 8,19B | no disponible | Apache 2.0 | GGUF | Modelo modificado (abliteration + lexotomy), sin benchmarks publicados |
| Qwen3-8B (original) | 8,19B | contexto largo segun Qwen | Apache 2.0 | safetensors, GGUF | Referencia de calidad y comportamiento alineado |
| Qwen3-8B-GGUF (cuantizaciones estandar) | 8,19B | contexto largo segun Qwen | Apache 2.0 | GGUF | Mismo proceso de cuantizacion sin modificaciones de comportamiento |
| Llama 3.1 8B Instruct | 8,03B | 128K | Llama 3.1 Community License | safetensors, GGUF | Alternativa de tamano similar con licencia mas restrictiva |

La comparacion directa con el Qwen3-8B original es la mas relevante: este modelo parte de el, pero las modificaciones de abliteration y lexotomy pueden alterar tanto la calidad como la compatibilidad del tokenizador, y no hay datos publicados que cuantifiquen ese efecto.

## Limitaciones y advertencias

- Modelo de investigacion: solo 65 descargas y 0 likes; no hay evidencia de validacion por parte de la comunidad.
- Sin benchmarks: no se puede afirmar que mantenga la calidad del Qwen3-8B base tras la abliteration y la lexotomy.
- La abliteration elimina el comportamiento de rechazo, lo que puede producir respuestas ante peticiones que el modelo original rechazaria; requiere supervision y filtros adicionales en produccion.
- La cirugia de vocabulario (lexotomy) puede romper la compatibilidad con tokenizadores y herramientas que asumen el vocabulario estandar de Qwen3; conviene verificar el tokenizer antes de integrarlo.
- Riesgo de alucinacion inherente a los modelos de 8B, no mitigado por las modificaciones.
- Idiomas soportados limitados a en, zh, tr y multilingue generico; el rendimiento en castellano no esta verificado.
- La licencia Apache 2.0 permite uso comercial, pero el modelo base modificado no incluye garantias ni soporte del autor original.
- El repo ocupa 73,4 GB por incluir todas las cuantizaciones; conviene descargar solo el archivo necesario.
- No se documenta el contexto maximo efectivo de este derivado; no asumir el del Qwen3-8B sin verificarlo.

## Enlaces

- Repositorio GGUF: https://huggingface.co/mradermacher/Qwen3-8B-OBLITERATED-Hybrid-Lexotomy-GGUF
- Modelo base: https://huggingface.co/0xkaiken/Qwen3-8B-OBLITERATED-Hybrid-Lexotomy
- Cuantizaciones ponderadas/imatrix: https://huggingface.co/mradermacher/Qwen3-8B-OBLITERATED-Hybrid-Lexotomy-i1-GGUF
- Pagina de descargas del autor: https://hf.tst.eu/model#Qwen3-8B-OBLITERATED-Hybrid-Lexotomy-GGUF
- Modelo Qwen3-8B original: https://huggingface.co/Qwen/Qwen3-8B
- Licencia del modelo base: https://huggingface.co/Qwen/Qwen3-8B/blob/main/LICENSE
- Guia de uso de GGUF (README de TheBloke): https://huggingface.co/TheBloke/KafkaLM-70B-German-V0.1-GGUF
- Solicitudes de cuantizacion: https://huggingface.co/mradermacher/model_requests
- Analisis de tipos de cuantizacion (Artefact2): https://gist.github.com/Artefact2/b5f810600771265fc1e39442288e8ec9
