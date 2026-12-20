# mradermacher/Euphoria-27B-Base-i1-GGUF

## Resumen

Euphoria-27B-Base-i1-GGUF es la version cuantizada en formato GGUF del modelo base Euphoria-27B-Base, desarrollado por ProjectEuphoria y cuantizado por mradermacher mediante tecnicas de imatrix (importance matrix). El modelo original es un transformer de aproximadamente 26.900 millones de parametros (26,9 B) especializado en escritura creativa, obtenido mediante continued pretraining sobre el corpus ProjectEuphoria/Euphoria-Writing-Corpus-70M, un dataset de 70 millones de tokens orientado a generacion literaria en ingles.

La relevancia de esta publicacion radica en que permite ejecutar un modelo de 27 B en hardware de consumo mediante cuantizacion a 2, 3 y 4 bits (archivos de 11,2 GB y 12,9 GB para los cuantos i1-Q2_K e i1-IQ3_M), algo inviable con los pesos completos en bfloat16. El repositorio incluye tambien el archivo imatrix necesario para generar cuantizaciones propias con llama.cpp.

No obstante, la informacion publicada es escasa: no se detalla la licencia, la longitud de contexto, la arquitectura exacta ni resultados de benchmarks, por lo que esta ficha marca explicitamente como "no disponible" todos los datos no confirmados.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer (detalles no disponibles) |
| Parametros totales | 26.895.998.464 (~26,9 B) |
| Parametros activos | no disponible (no se indica que sea MoE) |
| Longitud de contexto | no disponible |
| Tipos de cuantizacion | i1-Q2_K, i1-IQ3_M (publicados en este repo); el autor lista ademas Q2_K, IQ3_M, Q4_K_S, IQ3_XXS, Q3_K_M, small-IQ4_NL, Q4_K_M, IQ2_M, Q6_K, IQ4_XS, Q2_K_S, IQ1_M, Q3_K_S, IQ2_XXS, Q3_K_L, IQ2_XS, Q5_K_S, IQ2_S, IQ1_S, Q5_K_M, Q4_0, IQ3_XS, Q4_1, IQ3_S |
| Idiomas soportados | Ingles (en) |
| Licencia | no disponible |
| Formato de pesos | GGUF (cuantizacion de safetensors del modelo base) |

## Arquitectura y entrenamiento

El modelo base Euphoria-27B-Base es un transformer de ~26,9 B de parametros entrenado por ProjectEuphoria mediante continued pretraining sobre el corpus Euphoria-Writing-Corpus-70M (70 M de tokens de contenido de escritura creativa). La model card indica que el modelo esta orientado a creative writing y que se ha realizado un proceso de continued pretraining, pero no especifica la arquitectura interna (numero de capas, dimensiones, atencion, uso de RoPE, etc.), el numero total de tokens vistos ni si hubo fases de instruccion, RLHF o DPO. Tampoco se confirma si el modelo base es multimodal; la model card de la cuantizacion incluye una nota generica de mradermacher sobre modelos de vision ("This is a vision model - mmproj files..."), pero se trata de una plantilla estandar del cuantizador y no una confirmacion de que Euphoria-27B-Base tenga capacidades visuales.

La cuantizacion i1-GGUF se ha generado con llama.cpp aplicando importance matrix (imatrix) ponderada, lo que mejora la fidelidad de los cuantos de baja precision (Q2, IQ3) frente a cuantizaciones estaticas. El repositorio incluye el archivo imatrix.gguf (0,1 GB) para que terceros puedan reproducir o generar sus propias cuantizaciones. Los cuantos publicados en este repo son i1-Q2_K (11,2 GB) e i1-IQ3_M (12,9 GB); el resto de variantes listadas por el autor estan disponibles en el repositorio estatico hermano Euphoria-27B-Base-GGUF.

## Capacidades

- Generacion de texto en ingles, con especializacion declarada en escritura creativa (creative-writing).
- Continuacion y generacion de prosa literaria, ficcion y textos narrativos.
- Conversacion basica (tag "conversational" en los metadatos de Hugging Face).
- Compatible con endpoints de inferencia (tag "endpoints_compatible").
- No hay evidencia publicada de soporte de tool calling, function calling, agentes, razonamiento multi-paso, modo thinking, vision, audio ni matematicas avanzadas.
- Capacidad multilingue: solo ingles declarado; no se documenta soporte de otros idiomas.
- No se documenta soporte de system prompts ni de formatos de chat especificos.

## Casos de uso

- Generacion de ficcion y narrativa: el modelo se ha entrenado con continued pretraining sobre un corpus de escritura creativa de 70 M de tokens, por lo que es adecuado para continuar relatos, generar dialogos y producir borradores literarios en ingles.
- Asistencia a escritores en local: al estar cuantizado a 11-13 GB, puede ejecutarse en un PC con GPU de consumo (por ejemplo, RTX 4090) mediante llama.cpp u Ollama, permitiendo iterar sobre textos sin enviar datos a servicios en la nube.
- Prototipado de aplicaciones de escritura creativa: integrable via la libreria transformers o servidores compatibles con la API de OpenAI (endpoints_compatible) para construir asistentes de redaccion en ingles.
- Generacion de contenido de marketing y copywriting en ingles: su sesgo hacia prosa creativa lo hace util para variaciones de textos publicitarios y descripciones de producto, siempre con revision humana.
- Experimentacion academica con cuantizacion imatrix: el repositorio incluye el archivo imatrix y cuantos de baja precision (Q2_K, IQ3_M), lo que permite estudiar la degradacion de calidad en modelos de 27 B bajo cuantizacion agresiva.
- Fine-tuning posterior sobre dominios literarios: al ser un modelo base (no instruct), es un punto de partida para ajuste fino con datasets propios de escritura creativa en ingles.
- Despliegue en entornos con recursos limitados: los cuantos de 11,2 GB (Q2_K) permiten inferencia en GPUs de 12-16 GB de VRAM o incluso en CPU con llama.cpp, a costa de perdida de calidad.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible.

## Requisitos de hardware

- VRAM estimada para inferencia: ~11,2 GB para i1-Q2_K y ~12,9 GB para i1-IQ3_M, mas overhead de contexto KV (dependiente de la longitud de contexto, no disponible). Los cuantos de mayor precision del repo estatico (Q4_K_M, Q5_K_M, Q6_K) requeriran aproximadamente 16-22 GB.
- GPU recomendadas: RTX 4090 (24 GB) para IQ3_M y cuantos Q4/Q5 con contexto moderado; RTX 3090 (24 GB) equivalente; A100/H100 para despliegues de mayor throughput o contexto largo.
- Cabe en GPU de consumo: si, en RTX 4090, RTX 3090, RTX 4080 (16 GB) con IQ3_M y contexto corto; Q2_K puede caber en GPUs de 12 GB.
- Opciones de despliegue: llama.cpp, Ollama, LM Studio, servidores compatibles con la API de OpenAI (el repo indica endpoints_compatible); tambien transformers con el modelo base en safetensors.
- Latencia y throughput estimados: no disponibles (no se publican mediciones).

## Comparativa con modelos similares

No se dispone de datos de benchmarks ni de especificaciones de contexto del modelo, por lo que la comparativa se limita a parametros y disponibilidad.

| Modelo | Parametros | Contexto | Licencia | Formato | Notas |
|---|---|---|---|---|---|
| Euphoria-27B-Base-i1-GGUF | ~26,9 B | no disponible | no disponible | GGUF | Cuantizacion imatrix de un base de escritura creativa en ingles |
| Modelo base ProjectEuphoria/Euphoria-27B-Base | ~26,9 B | no disponible | no disponible | safetensors | Original sin cuantizar |
| Alternativas de ~27 B en GGUF | ~27 B | variable | variable | GGUF | No se identifican alternativas concretas en la informacion proporcionada |

No se han identificado en la informacion disponible modelos comparables concretos de la misma categoria (escritura creativa, ~27 B, continued pretraining) con los que establecer una comparacion cuantitativa.

## Limitaciones y advertencias

- Licencia no disponible: no se puede confirmar si el uso comercial esta permitido; es imprescindible consultar la licencia del modelo base ProjectEuphoria/Euphoria-27B-Base antes de cualquier despliegue en produccion.
- Solo ingles: el modelo declara unicamente el idioma ingles; el rendimiento en castellano u otros idiomas no esta garantizado.
- Modelo base, no instruct: no se documenta ajuste por instrucciones, RLHF ni DPO, por lo que puede requerir prompts de continuacion y no seguir instrucciones complejas de forma fiable.
- Riesgo de alucinacion: al ser un modelo de escritura creativa sin datos de evaluacion publicados, no hay garantias de factualidad; no debe usarse para tareas que exijan precision factual sin verificacion.
- Cuantizacion agresiva: los cuantos Q2_K e IQ3_M introducen perdida de calidad perceptible frente a los pesos originales; para produccion se recomienda Q4_K_M o superior del repo estatico.
- Sin datos de contexto: se desconoce la longitud maxima de contexto, lo que limita el diseno de aplicaciones multi-turno o de documentos largos.
- Sin benchmarks: no hay evidencia publicada de rendimiento en tareas estandar (MMLU, HumanEval, GSM8K), por lo que no se puede comparar objetivamente con alternativas.
- La nota sobre "vision model" en la model card del cuantizador es una plantilla generica de mradermacher y no confirma capacidades visuales del modelo.
- Repositorio con 0 descargas y 0 likes en el momento de la consulta: no hay validacion comunitaria del artefacto.

## Enlaces

- Repositorio Hugging Face (cuantizacion i1-GGUF): https://huggingface.co/mradermacher/Euphoria-27B-Base-i1-GGUF
- Modelo base: https://huggingface.co/ProjectEuphoria/Euphoria-27B-Base
- Repositorio de cuantizaciones estaticas: https://huggingface.co/mradermacher/Euphoria-27B-Base-GGUF
- Pagina de resumen y descargas del cuantizador: https://hf.tst.eu/model#Euphoria-27B-Base-i1-GGUF
- Dataset de entrenamiento: https://huggingface.co/datasets/ProjectEuphoria/Euphoria-Writing-Corpus-70M
- Guia de uso de GGUF (referencia de TheBloke): https://huggingface.co/TheBloke/KafkaLM-70B-German-V0.1-GGUF
- Grafica comparativa de cuantos de ikawrakow: https://www.nethype.de/huggingface_embed/quantpplgraph.png
- Notas de Artefact2 sobre cuantizacion: https://gist.github.com/Artefact2/b5f810600771265fc1e39442288e8ec9
- Preguntas frecuentes y solicitudes de cuantizacion de mradermacher: https://huggingface.co/mradermacher/model_requests
