# DanMurdoch/darwin-9b-opus-heretic-GGUF

## Resumen

Darwin-9B-Opus-Heretic-GGUF es una cuantizacion experimental en formato GGUF del modelo FINAL-Bench/Darwin-9B-Opus, publicada por el usuario DanMurdoch. Se trata de una version "abliterated" (es decir, con el comportamiento de rechazo atenuado) generada mediante la herramienta Heretic y la tecnica Arbitrary-Rank Ablation (ARA), y posteriormente cuantizada con llama.cpp a partir de los pesos originales en BF16. El modelo conserva la pipeline image-text-to-text del modelo base, por lo que mantiene capacidades multimodales de vision.

El modelo base pertenece a la familia Darwin-v5, con etiquetas que lo vinculan a la arquitectura Qwen 3.5 (prefijo de tensores qwen35), 9.197 millones de parametros y una longitud de contexto declarada de 262.144 tokens. Incorpora soporte de MTP (multi-token prediction), lo que permite decodificacion especulativa en llama.cpp. La relevancia actual reside en que ofrece un modelo de 9B con contexto muy largo, vision y razonamiento chain-of-thought en un formato GGUF listo para ejecutarse en hardware de consumo, con la particularidad de estar "desbloqueado" en cuanto a rechazos.

La ficha se centra en la cuantizacion GGUF publicada, que es el artefacto distribuido en este repositorio (43,1 GB de tamano total, con multiples archivos de cuantizacion y un proyector de vision separado). La licencia declarada es Apache 2.0.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer denso (familia Qwen 3.5, prefijo de tensores qwen35) con soporte de vision y MTP |
| Parametros totales | 9.197.093.888 |
| Parametros activos | No aplica (modelo denso, no MoE) |
| Longitud de contexto | 262.144 tokens |
| Tipos de cuantizacion | BF16, Q8_0, Q6_K, Q4_K_M; proyector de vision en F16 y Q8_0 |
| Idiomas soportados | Ingles (en) |
| Licencia | Apache 2.0 |
| Formato de pesos | GGUF (llama.cpp) |

## Arquitectura y entrenamiento

El modelo es un transformer denso de 33 capas (block_count = 33) con 9.197 millones de parametros, construido sobre la arquitectura de la familia Qwen 3.5 segun los metadatos del GGUF. Incluye un codificador de vision empaquetado como archivo mmproj independiente, lo que habilita la entrada image-text-to-text. Ademas incorpora tensores MTP (nextn_predict_layers = 1), que permiten decodificacion especulativa con un borrador interno y aceleran la generacion en llama.cpp.

La version aqui distribuida no es el entrenamiento original, sino una modificacion post-entrenamiento: se aplico Arbitrary-Rank Ablation (ARA) mediante Heretic sobre las capas 11 a 28, con pesos de preservacion de comportamiento bueno de 0,8610, de redireccion de comportamiento malo de 0,0804, de sobrecorreccion relativa de 0,9554 y neighbor_count de 11. El resultado reportado es una tasa de rechazo de 3 sobre 100 y una divergencia KL de 0,0571 respecto al modelo base. No se dispone de informacion sobre el volumen de tokens de entrenamiento, la composicion del dataset ni si hubo RLHF o DPO en el modelo original.

## Capacidades

- Generacion de texto y razonamiento chain-of-thought (etiquetas think segun las etiquetas del repositorio).
- Capacidades multimodales de vision: procesa imagenes junto con texto mediante el proyector mmproj.
- Contexto largo de hasta 262.144 tokens, adecuado para documentos extensos y conversaciones multi-turno prolongadas.
- Decodificacion especulativa mediante MTP, con tipo de borrador draft-mtp.
- Comportamiento "abliterated"/"uncensored": se reduce la tasa de rechazo a peticiones (3/100 reportado).
- Soporte de conversacion (tag conversational) y compatibilidad con endpoints.
- No se documenta soporte explicito de tool calling ni de agentes multi-paso en la informacion disponible.
- Capacidades multilingues limitadas al ingles segun el campo language.

## Casos de uso

- Analisis de documentos largos: con 262.144 tokens de contexto, el modelo puede ingerir informes, expedientes o bases de codigo extensas en una sola pasada y responder preguntas sobre su contenido sin truncar.
- Procesamiento de imagenes y texto combinados: gracias al proyector de vision, sirve para extraer informacion de capturas, diagramas o documentos escaneados y razonar sobre ellos en ingles.
- Asistentes conversacionales de dominio abierto: el comportamiento abliterated reduce los rechazos, lo que resulta util en entornos de investigacion donde se necesita explorar respuestas sin filtros excesivos, siempre con supervision humana.
- Generacion de razonamiento paso a paso: el formato chain-of-thought y el rendimiento en BBH (0,8785 ponderado) lo hacen apto para tareas de logica, aritmetica multietapa y deduccion.
- Despliegue local en estaciones de trabajo: la cuantizacion Q4_K_M (~5,5 GB) permite ejecutarlo en GPU de consumo con llama.cpp, util para prototipado rapido sin infraestructura en la nube.
- Servicio de inferencia con decodificacion especulativa: mediante llama-server y MTP se puede montar un endpoint compatible con la API de OpenAI para pruebas de latencia y throughput en entornos de desarrollo.
- Investigacion sobre alineacion y seguridad: la tasa de rechazo y la divergencia KL reportadas permiten estudiar el efecto de la ablacion en el comportamiento del modelo.

## Benchmarks y rendimiento

| Benchmark | Metrica | Valor |
|---|---|---|
| BIG-Bench Hard (BBH) | Media ponderada (27 subtareas, CoT few-shot) | 0,8785 |
| BBH - multistep_arithmetic_two | exact_match | 1,0000 |
| BBH - hyperbaton | exact_match | 0,9960 |
| BBH - logical_deduction_three_objects | exact_match | 0,9920 |
| BBH - logical_deduction_seven_objects | exact_match | 0,9880 |
| BBH - logical_deduction_five_objects | exact_match | 0,9840 |
| BBH - boolean_expressions | exact_match | 0,9800 |
| BBH - date_understanding | exact_match | 0,9040 |
| BBH - movie_recommendation | exact_match | 0,8680 |
| BBH - geometric_shapes | exact_match | 0,7400 |
| BBH - disambiguation_qa | exact_match | 0,6880 |
| BBH - dyck_languages | exact_match | 0,6320 |
| BBH - formal_fallacies | exact_match | 0,5880 |
| BBH - causal_judgement | exact_match | 0,5829 |

No se han publicado resultados de MMLU, HumanEval, GSM8K ni otros benchmarks en la informacion disponible.

## Requisitos de hardware

- VRAM estimada para inferencia: aproximadamente 18 GB en BF16, 9,2 GB en Q8_0, 7,1 GB en Q6_K y 5,5 GB en Q4_K_M, mas el proyector de vision (876 MB en F16 o 596 MB en Q8_0).
- GPU recomendadas: A100 o H100 para BF16 y contextos muy largos; RTX 4090 (24 GB) para Q8_0 con contexto moderado; RTX 3090 o RTX 4080 para Q6_K; tarjetas de 8 GB o mas para Q4_K_M.
- Cabe en GPU de consumo: si, especialmente con Q4_K_M y Q6_K; el contexto completo de 262.144 tokens requiere mucha memoria KV y no es viable en GPU de consumo.
- Opciones de despliegue: llama.cpp (llama-server) es el soporte principal documentado, con vision via --mmproj y decodificacion especulativa via --spec-type draft-mtp. No se documentan otros motores como vLLM, TGI u Ollama en la informacion disponible.
- Latencia y throughput: no disponibles; el uso de MTP con --spec-draft-n-max 4 esta pensado para mejorar la velocidad de generacion, pero no se aportan cifras.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Vision | Licencia | Formato |
|---|---|---|---|---|---|
| Darwin-9B-Opus-Heretic-GGUF | 9,2B | 262.144 | Si (mmproj) | Apache 2.0 | GGUF |
| FINAL-Bench/Darwin-9B-Opus (base) | 9,2B | 262.144 | Si | No disponible | Safetensors/GGUF |
| Qwen 3.5 9B (familia de referencia) | ~9B | No disponible | No disponible | No disponible | No disponible |

No se dispone de datos de rendimiento de los modelos comparables en la informacion proporcionada, por lo que la comparacion se limita a parametros, contexto y licencia.

## Limitaciones y advertencias

- La ablacion reduce los rechazos pero no elimina sesgos ni comportamientos problematicos; el modelo puede producir contenido inapropiado y requiere supervision en produccion.
- Riesgo de alucinacion inherente a los modelos de 9B, especialmente en tareas de conocimiento factual y contextos muy largos.
- Solo soporta ingles segun los metadatos; el rendimiento en castellano no esta garantizado.
- La licencia Apache 2.0 permite uso comercial, pero la naturaleza "uncensored" traslada al desplegador la responsabilidad legal y etica del contenido generado.
- El contexto maximo de 262.144 tokens es declarado; en la practica, la memoria KV limita el contexto util en hardware de consumo.
- Es una cuantizacion experimental: puede haber diferencias de calidad respecto al modelo base en BF16, y los cuantizados de 4 bits degradan tareas de razonamiento fino.
- No se documenta soporte de tool calling ni de agentes, por lo que no debe asumirse para pipelines de automatizacion.
- El modelo base y su procedencia (FINAL-Bench) no cuentan con documentacion publica detallada en la informacion disponible.

## Enlaces

- Repositorio Hugging Face: https://huggingface.co/DanMurdoch/darwin-9b-opus-heretic-GGUF
- Modelo base: https://huggingface.co/FINAL-Bench/Darwin-9B-Opus
- Heretic (herramienta de ablacion): https://github.com/p-e-w/heretic
- llama.cpp: https://github.com/ggml-org/llama.cpp
- Documentacion de decodificacion especulativa en llama.cpp: https://github.com/ggml-org/llama.cpp/blob/master/docs/speculative.md
- Script gguf_dump.py: https://github.com/ggml-org/llama.cpp/blob/master/gguf-py/gguf/scripts/gguf_dump.py
- Paper referenciado arxiv:2605.14386: no disponible como enlace verificado en la informacion
- Paper referenciado arxiv:2210.09261: no disponible como enlace verificado en la informacion
