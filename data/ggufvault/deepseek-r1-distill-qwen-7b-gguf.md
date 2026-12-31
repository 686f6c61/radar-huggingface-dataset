# ggufvault/DeepSeek-R1-Distill-Qwen-7B-GGUF

## Resumen
`ggufvault/DeepSeek-R1-Distill-Qwen-7B-GGUF` es una coleccion de pesos cuantizados en formato GGUF (Q8_0, Q6_K, Q5_K_M y Q4_K_M) del modelo `deepseek-ai/DeepSeek-R1-Distill-Qwen-7B`, convertidos por el usuario ggufvault mediante llama.cpp. El modelo base es un destilado de DeepSeek-R1 sobre la arquitectura Qwen2ForCausalLM, con 7,62 mil millones de parametros y una ventana de contexto maxima de 131.072 tokens. Su proposito es ofrecer capacidades de razonamiento (generacion de cadenas de pensamiento) en un tamano que cabe en hardware de consumo, empaquetado para su uso directo en Ollama, llama.cpp, LM Studio, Jan y Open WebUI.

La relevancia actual radica en que DeepSeek-R1 se distribuye como modelo MoE de 671.000 millones de parametros con 37.000 millones activos, imposible de ejecutar en un ordenador personal, mientras que este destilado condensa parte de su comportamiento de razonamiento en 7,62B de parametros. La cuantizacion K-Quant estatica de llama.cpp permite reducir el peso en disco y la VRAM necesaria a costa de una perdida de precision controlada, calibrada con un corpus hibrido (`bartowski_v6`) compuesto por chat multiturno, tool calling, matematicas con cadena de pensamiento y codigo Python.

El repositorio ocupa 25,5 GB (incluyendo las cuatro variantes de cuantizacion), se publico el 21 de diciembre de 2026 y se actualizo el 29 de diciembre de 2026, acumulando 3.235 descargas. La licencia declarada es MIT. Se trata, por tanto, de una redistribucion cuantizada de un modelo existente, no de un entrenamiento propio: las capacidades reales son las del destilado de DeepSeek, filtradas por las opciones de cuantizacion y por la libreria de ejecucion empleada.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Qwen2ForCausalLM (transformer decoder-only denso) |
| Parametros totales | 7.615.616.512 (7,62B) |
| Parametros activos | No aplica (no es MoE) |
| Longitud de contexto | 131.072 tokens (128K) |
| Tipos de cuantizacion | Q8_0, Q6_K, Q5_K_M, Q4_K_M (estatica, K-Quant) |
| Idiomas soportados | No disponible (la model card no declara lista de idiomas; el modelo base es de origen chino-ingles) |
| Licencia | MIT |
| Formato de pesos | GGUF (ademas de safetensors en el modelo base, no incluido en este repo) |
| Plantilla de chat | ChatML (Qwen), compatible con `--jinja` |
| Muestreo por defecto | temperature=0,6; top_p=0,95 |
| Tamano del repositorio | 25,5 GB |
| Modelo base | deepseek-ai/DeepSeek-R1-Distill-Qwen-7B |
| Libreria declarada | transformers |

## Arquitectura y entrenamiento
El modelo base sigue la arquitectura Qwen2ForCausalLM, un transformer decoder-only denso con atencion por grupos (GQA) y RoPE, disenado para una ventana de hasta 131.072 tokens. Es un destilado: DeepSeek-R1 (un modelo de razonamiento MoE de 671B parametros totales y 37B activos) se empleo para generar datos de trazas de razonamiento sobre Qwen2.5-7B, de modo que el modelo resultante aprende a producir cadenas de pensamiento antes de la respuesta final. La model card no detalla el volumen de tokens de entrenamiento, la composicion del dataset de destilacion ni si se aplicaron fases de RLHF, DPO o refuerzo por reglas en el destilado; esos datos no estan disponibles.

La unica fase de procesamiento propia de este repositorio es la cuantizacion. ggufvault realizo una conversion K-Quant estatica con llama.cpp sobre cuatro precisiones. El corpus de calibracion, denominado `bartowski_v6` (GGUFVault v6 Hybrid), combina `Bartowski calibration_datav5.txt`, `teknium/OpenHermes-2.5`, `openai/gsm8k` e `iamtarun/python_code_instructions_18k_alpaca`, con el objetivo de cubrir de forma estratificada chat multiturno, llamadas a funciones, matematicas con cadena de pensamiento y fragmentos de codigo. La conversion conserva la plantilla de chat ChatML del modelo base (2.090 caracteres, lista para `--jinja`), lo que garantiza que las etiquetas think que espera el modelo se emitan correctamente. Existe ademas un repositorio hermano con cuantizaciones iMatrix (`IQ4_NL`, `IQ4_XS`, `IQ3_M`) bajo el identificador `ggufvault/DeepSeek-R1-Distill-Qwen-7B-i1-GGUF`.

## Capacidades
- Generacion de texto conversacional con plantilla ChatML y soporte de conversaciones multiturno.
- Razonamiento explicito: el modelo produce cadenas de pensamiento encerradas en etiquetas think antes de la respuesta final, herencia del proceso de destilacion de DeepSeek-R1.
- Matematicas: el calibracion incorpora end-to-end el conjunto GSM8K y el modelo base fue entrenado para problemas de competicion (la tabla del paper muestra AIME 2024, MATH-500 y CNMO 2024 para la familia R1 y sus destilados).
- Generacion y correccion de codigo, con datos de Python y evaluaciones de codeforces/livecodebench reportadas para el modelo base.
- Salida estructurada y compatibilidad con tool calling en la medida en que la plantilla ChatML y el runtime lo permitan; el corpus de calibracion incluye ejemplos de function calling, aunque la model card no documenta un esquema de herramientas propio.
- Ejecucion en local bajo llama.cpp, Ollama, LM Studio, Jan y Open WebUI, con capacidades offline y sin dependencia de API externa.
- Contexto largo de hasta 131.072 tokens (teoricamente; en la practica limitado por VRAM y por el coste cuadratico de atencion).
- Capacidades multilingues no documentadas de forma explicita; el modelo base tiene sesgo hacia ingles y chino.
- No incluye vision, audio, ni generacion de imagenes.

## Casos de uso
- Razonamiento offline en portatil o estacion de trabajo: con la variante Q4_K_M (en torno a 4,5-5 GB) el modelo se ejecuta en una GPU de consumo de 8 GB o en CPU con llama.cpp, lo que permite resolver problemas matematicos y de logica sin conexion a internet.
- Asistente de programacion local en el IDE: integrado via Ollama o Open WebUI como endpoint compatible con OpenAI, puede completar funciones y explicar errores; su entrenamiento con codigo Python y su capacidad de razonamiento encadenado lo hacen util para depuracion paso a paso.
- Agente autonomo de bajo coste: la combinacion de plantilla ChatML, soporte de tool calling en el runtime y etiquetas think permite construir bucles de razonamiento-accion en pipelines locales, por ejemplo para consultar APIs REST o ejecutar scripts cortos.
- Generacion de documentacion tecnica a partir de codigo: se le pasan fragmentos de repositorio y produce descripciones, diagramas de flujo en texto y ejemplos de uso; la ventana de 128K permite incluir varios ficheros en un solo prompt.
- Analisis de documentos extensos en local: resumen y extraccion de datos de informes de decenas de miles de tokens en entornos con requisitos de confidencialidad, al no requerir envio de datos a terceros.
- Prototipado de aplicaciones de IA en entornos educativos o de investigacion: permite a estudiantes y desarrolladores experimentar con un modelo de razonamiento real y comparar el efecto de las cuantizaciones (Q8_0 frente a Q4_K_M) sobre la calidad de salida.
- Evaluacion comparativa de cuantizaciones: el repositorio ofrece cuatro niveles que permiten medir empricamente el compromiso entre tamano en disco, velocidad y precision sobre el mismo modelo base.
- Chatbot de soporte interno de baja concurrencia: con vLLM o llama-server y una sola GPU, puede atender peticiones secuenciales con contexto medio para tareas de preguntas frecuentes tecnicas.

## Benchmarks y rendimiento
La model card no incluye resultados de benchmarks propios de esta version cuantizada; unicamente reproduce, como referencia previa a la cuantizacion, dos tablas del paper/model card de DeepSeek. La primera compara DeepSeek R1 (MoE 671B/37B) con Claude-3.5-Sonnet-1022, GPT-4o 0513, DeepSeek V3 y OpenAI o1-mini/o1-1217, y por tanto no caracteriza al destilado de 7B. Algunos valores representativos de esa tabla (DeepSeek R1): MMLU 90,8, MMLU-Pro 84,0, DROP 92,2, GPQA-Diamond 71,5, LiveCodeBench 65,9, Codeforces 96,3 percentil (rating 2029), SWE Verified 49,2, AIME 2024 79,8, MATH-500 97,3, CNMO 2024 78,8, C-Eval 91,8, CLUEWSC 92,8.

La segunda tabla del material proporcionado aparece truncada: incluye la cabecera (AIME 2024 pass@1, AIME 2024 cons@64, MATH-500 pass@1, GPQA Diamond pass@1, LiveCodeBench pass@1, CodeForces rating) y solo la fila de GPT-4o-0513 (9,3 / 13,4 / 74,6 / 49,9 / 32,9), sin las filas del destilado Qwen-7B ni de los demas modelos. Por tanto:

| Benchmark | DeepSeek-R1-Distill-Qwen-7B (cuantizado o base) | Referencia disponible |
|---|---|---|
| MMLU | No disponible en la informacion proporcionada | 90,8 (DeepSeek R1, 671B) |
| MATH-500 | No disponible en la informacion proporcionada | 97,3 (DeepSeek R1) |
| AIME 2024 | No disponible en la informacion proporcionada | 79,8 (DeepSeek R1) |
| LiveCodeBench | No disponible en la informacion proporcionada | 65,9 (DeepSeek R1) |
| GPQA-Diamond | No disponible en la informacion proporcionada | 71,5 (DeepSeek R1) |

No se han publicado resultados de benchmarks de las variantes GGUF concretas (Q8_0, Q6_K, Q5_K_M, Q4_K_M) en la informacion disponible.

## Requisitos de hardware
- Cuantizacion Q8_0: aproximadamente 8-8,5 GB de pesos en disco y VRAM; requiere una GPU de 12 GB como minimo (RTX 3060 12GB, RTX 4070 Ti, RTX 4080) para mantener los pesos completos en memoria; con offload parcial puede ejecutarse en 8 GB con degradacion de velocidad.
- Cuantizacion Q6_K: en torno a 6-6,5 GB; cabe en GPU de 8 GB (RTX 3060 Ti 8GB, RTX 3070, RTX 4060 Ti 8GB) con margen reducido para KV cache.
- Cuantizacion Q5_K_M: en torno a 5-5,5 GB; idonea para GPU de 8 GB con contexto moderado.
- Cuantizacion Q4_K_M: en torno a 4,5-5 GB; es la opcion recomendada para GPU de 8 GB (RTX 3060, RTX 4060, RTX 4070) y para estaciones con 16 GB de RAM en CPU.
- En CPU pura: con Q4_K_M sobre un procesador moderno de 8 nucleos puede obtenerse una velocidad utilizable para generacion secuencial, aunque sensiblemente inferior a la de GPU; para contexto muy largo (decenas de miles de tokens) la KV cache multiplica los requisitos de memoria.
- GPU de datacenter (A100 40/80GB, H100) no son necesarias para un modelo de 7,62B; solo tendrian sentido para servir batching masivo con vLLM o para evaluaciones a gran escala con contexto completo de 131K.
- Opciones de despliegue: llama.cpp, Ollama, LM Studio, Jan, Open WebUI (todas mencionadas por el autor), y vLLM o TGI para el modelo base en formato safetensors. El repositorio GGUF esta pensado para llama.cpp y derivados; para vLLM conviene servir el modelo base o convertirlo/emplear backends compatibles con GGUF.
- Latencia y throughput estimados: no disponibles en la informacion proporcionada. Como referencia cualitativa, las cuantizaciones de 8 bits son las mas lentas y precisas, y Q4_K_M las mas rapidas y con mayor error de cuantizacion.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Perspectiva de rendimiento | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| ggufvault/DeepSeek-R1-Distill-Qwen-7B-GGUF (este) | 7,62B | 131.072 tokens | Destilado de R1; calidad de razonamiento de 7B, por debajo del R1 completo | MIT | Hugging Face (GGUF listo para llama.cpp/Ollama/LM Studio) |
| deepseek-ai/DeepSeek-R1-Distill-Qwen-7B (base) | 7,62B | 131.072 tokens | Referencia pre-cuantizacion; maxima precision | MIT | Hugging Face (safetensors) |
| ggufvault/DeepSeek-R1-Distill-Qwen-7B-i1-GGUF | 7,62B | 131.072 tokens | Variante iMatrix (IQ4_NL, IQ4_XS, IQ3_M); mejor relacion tamano/calidad a baja precision segun el autor | MIT | Hugging Face |
| DeepSeek R1 (MoE) | 671B totales, 37B activos | No disponible en la ficha | Muy superior en MMLU, MATH-500, LiveCodeBench, etc., segun la tabla aportada | MIT (segun el material del modelo base) | Hugging Face y API oficial |
| OpenAI o1-mini | No disponible | No disponible | Comparable o superior en algunos benchmarks de la tabla incluida | Propietaria | API |

Comparativas con otros destilados de la misma talla (por ejemplo Qwen2.5-7B-Instruct, Llama-3.1-8B-Instruct) no aparecen en la informacion proporcionada y no se reflejan aqui.

## Limitaciones y advertencias
- Alucinacion: como todo modelo generativo, puede inventar hechos, citas o APIs; el modo de razonamiento con etiquetas think reduce pero no elimina el problema, y puede alargar innecesariamente las respuestas.
- Sesgos: el modelo base proviene de datos en ingles y chino; el comportamiento en castellano no esta documentado y es probable una calidad inferior, con posibles anglicismos y calcos.
- Idiomas: la model card no declara la lista de idiomas soportados; no hay garantia de rendimiento adecuado fuera de ingles y chino.
- Efecto de la cuantizacion: las variantes Q4_K_M y Q5_K_M introducen perdida de precision que puede degradar tareas sensibles (matematicas avanzadas, codigo con sintaxis estricta); no hay evaluacion publicada del impacto por nivel de cuantizacion en este repositorio.
- Contexto largo: aunque la arquitectura soporta 131.072 tokens, la atencion es cuadratica en coste y memoria; contextos de decenas de miles de tokens exigen mucha VRAM y pueden degradar la calidad de recuperacion en medio del contexto.
- Uso comercial: la licencia es MIT, permisiva y permite uso comercial con atribucion; conviene conservar el aviso de copyright y verificar adicionalmente la licencia del modelo base y de los datasets de calibracion empleados (`OpenHermes-2.5`, `gsm8k`, `python_code_instructions_18k_alpaca`) si se redistribuye.
- Naturaleza del repositorio: es una cuantizacion de terceros (ggufvault), no una publicacion oficial de DeepSeek; la responsabilidad sobre la calidad final recae en el proceso de calibracion y en el runtime elegido.
- Tool calling y agentes: la cadena de herramientas no esta definida en la model card; el soporte depende del parser (ChatML/`--jinja`) y del framework que se use, y puede requerir ajustes de plantilla.
- Sin garantia de una fila de benchmarks propia ni de evaluaciones en castellano en la informacion disponible.

## Enlaces
- Repositorio GGUF: https://huggingface.co/ggufvault/DeepSeek-R1-Distill-Qwen-7B-GGUF
- Modelo base: https://huggingface.co/deepseek-ai/DeepSeek-R1-Distill-Qwen-7B
- Variante iMatrix del autor: https://huggingface.co/ggufvault/DeepSeek-R1-Distill-Qwen-7B-i1-GGUF
- Perfil del autor: https://huggingface.co/ggufvault
- llama.cpp (runtime): https://github.com/ggml-org/llama.cpp
- Dataset de calibracion bartowski: no disponible como enlace directo en la informacion proporcionada
- OpenAI gsm8k: no disponible como enlace directo en la informacion proporcionada
- Paper de DeepSeek-R1: no disponible en la informacion proporcionada
- Demo: no disponible en la informacion proporcionada
