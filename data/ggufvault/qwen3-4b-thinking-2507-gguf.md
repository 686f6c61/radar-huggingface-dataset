# ggufvault/Qwen3-4B-Thinking-2507-GGUF

## Resumen

Qwen3-4B-Thinking-2507-GGUF es la version cuantizada en formato GGUF del modelo Qwen3-4B-Thinking-2507, publicada por el usuario ggufvault el 21 de diciembre de 2026. Se trata de una conversion estatica K-Quant realizada con llama.cpp que permite ejecutar localmente un modelo de razonamiento de 4.022 millones de parametros en entornos de consumo mediante Ollama, llama.cpp, LM Studio, Jan u Open WebUI.

El modelo base pertenece a la familia Qwen3 de Alibaba y esta especializado en razonamiento con modo "thinking": genera cadenas de pensamiento antes de la respuesta final, lo que mejora su rendimiento en matematicas, codigo y tareas de varios pasos. Con una ventana de contexto de 262.144 tokens y arquitectura Qwen3ForCausalLM, se posiciona como una alternativa ligera (4B) para despliegue on-premise donde no hay acceso a GPU de datacenter.

La relevancia actual de esta ficha radica en que ofrece cuantizaciones Q8_0, Q6_K, Q5_K_M y Q4_K_M listas para usar, con plantilla ChatML con soporte de tool calling y calibracion multi-dominio (chat, tool, codigo y cadena de pensamiento), lo que facilita integrar un modelo de razonamiento de calidad en pipelines locales sin infraestructura dedicada.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Qwen3ForCausalLM (transformer decoder-only) |
| Parametros totales | 4.022.468.096 (~4,02B) |
| Parametros activos | No aplica (modelo denso, no MoE) |
| Longitud de contexto | 262.144 tokens |
| Tipos de cuantizacion | Q8_0, Q6_K, Q5_K_M, Q4_K_M (K-Quants estaticos via llama.cpp); variantes iQuant (IQ4_NL, IQ4_XS, IQ3_M) en repo separado |
| Idiomas soportados | No disponibles en la model card de la cuantizacion |
| Licencia | Apache 2.0 |
| Formato de pesos | GGUF |

Datos adicionales: plantilla de chat ChatML (Qwen / Thinking-ready) con soporte Jinja2 (`--jinja`); tokens de parada `<|im_end|>` y `<|im_start|>`; configuracion de muestreo por defecto `temperature=0.6`, `top_p=0.95`, `top_k=20`; tamano del repositorio 13,3 GB; 2.027 descargas y 0 likes en el momento de la consulta.

## Arquitectura y entrenamiento

El modelo base es un transformer decoder-only denso de 4,02B parametros de la familia Qwen3, con ventana de contexto extendida hasta 262.144 tokens. La variante "Thinking-2507" corresponde a una revision de julio de 2025 del modelo Qwen3-4B Thinking, entrenada con enfasis en el modo de razonamiento explicito (etiquetas think en la generacion) y en tareas de agente y tool calling. No consta en la informacion proporcionada el numero exacto de tokens de entrenamiento, la composicion del dataset ni la existencia de tecnicas de RLHF o DPO aplicadas al modelo base; la model card solo declara la licencia Apache 2.0 y las figuras de benchmark del modelo base.

La cuantizacion se ha llevado a cabo con llama.cpp mediante conversion estatica K-Quant. El corpus de calibracion utilizado es `bartowski_v6` (GGUFVault v6 Hybrid: Chat + Tool + Code + CoT), compuesto por `Bartowski calibration_datav5.txt`, `teknium/OpenHermes-2.5`, `openai/gsm8k` e `iamtarun/python_code_instructions_18k_alpaca`. Se trata de una mezcla estratificada de chat multi-turno, function/tool calling, matematica con cadena de pensamiento y fragmentos de codigo, disenada para preservar capacidad en esos cuatro dominios tras la cuantizacion. Existe un repositorio separado con cuantizaciones ponderadas iMatrix (iQuant) para quienes prioricen un menor uso de memoria con mayor degradacion controlada.

## Capacidades

- Generacion de texto conversacional multi-turno con plantilla ChatML.
- Razonamiento explicito en modo "thinking": el modelo puede emitir su cadena de pensamiento (etiquetas think) antes de la respuesta final.
- Razonamiento matematico avanzado: los benchmarks del base muestran resultados altos en AIME25, HMMT25 y GSM8K (via calibracion).
- Generacion y comprension de codigo: evaluado en LiveCodeBench v6, CFEval y OJBench.
- Function calling / tool calling: soporte nativo mediante bloques `<tool_call>` con nombre de funcion y argumentos JSON; evaluado en BFCL-v3.
- Comportamiento de agente: evaluado en TAU1-Retail, TAU1-Airline, TAU2-Retail y TAU2-Airline, lo que indica capacidad para flujos multi-paso con uso de herramientas.
- Contexto largo: hasta 262.144 tokens, adecuado para documentos extensos y conversaciones largas.
- Instrucciones y alineacion: evaluado en IFEval, Arena-Hard v2 y WritingBench.
- Capacidades multilingues: la model card de la cuantizacion no declara la lista de idiomas soportados; el modelo base Qwen3 es conocido por soporte multilingue amplio, pero este dato no esta disponible en la informacion proporcionada.
- Modo sin thinking y con thinking: la model card menciona que la plantilla es "Thinking-Ready", aunque no detalla el mecanismo de activacion/desactivacion.

## Casos de uso

- Asistente de razonamiento local en portatil o estacion de trabajo: con Q4_K_M el modelo cabe en GPU de consumo (8-12 GB) y permite resolver problemas de matematicas o logica paso a paso con generacion de cadena de pensamiento. Es adecuado porque el modo thinking mejora la precision en tareas complejas sin requerir conexion a la nube.
- Atencion al cliente especializada con tool calling: la plantilla ChatML incluye soporte para `<tool_call>` con JSON, por lo que el modelo puede decidir llamar a APIs (consultar pedidos, cancelar reservas, etc.). Los resultados en TAU2-Retail (53,5) y TAU2-Airline (58,0) respaldan su uso en flujos conversacionales con herramientas.
- Generacion de codigo en pipelines CI/CD: con Q6_K o Q8_0 se mantiene la calidad de codigo del base; puede integrarse en scripts de revision de PR, generacion de tests o autocompletado, aprovechando la calibracion con `python_code_instructions` y los resultados en LiveCodeBench v6 (55,2) y CFEval (1852).
- Analisis de documentos largos con contexto extendido: los 262.144 tokens permiten cargar contratos, informes o transcripciones extensas y hacer preguntas sobre ellos en local, sin enviar datos a terceros; util en entornos con requisitos de confidencialidad.
- Agente autonomo de varios pasos en dispositivos edge: combinando tool calling y contexto largo, el modelo puede orquestar secuencias de acciones (buscar informacion, resumir, invocar funciones) en servidores sin GPU dedicada usando Ollama o llama.cpp en CPU.
- Generacion de contenido asistida y redaccion tecnica: los resultados en WritingBench (83,3) y Creative Writing v3 (75,6) lo hacen adecuado para borradores de documentacion, resumenes tecnico-comerciales y reescritura, con la ventaja de ejecucion local y coste cero por token.
- Evaluacion y prototipado de modelos de razonamiento: investigadores pueden comparar el comportamiento del modo thinking a escala 4B frente a modelos mayores sin coste de API, usando las cuantizaciones Q5_K_M o Q4_K_M como baseline reproducible.

## Benchmarks y rendimiento

Las figuras siguientes estan copiadas directamente del modelo base (pre-cuantizacion) segun la model card; la cuantizacion GGUF puede introducir degradacion adicional en funcion del nivel elegido.

| Benchmark | Qwen3-30B-A3B Thinking | Qwen3-4B Thinking | Qwen3-4B-Thinking-2507 |
|---|---|---|---|
| MMLU-Pro | 78,5 | 70,4 | 74,0 |
| MMLU-Redux | 89,5 | 83,7 | 86,1 |
| GPQA | 65,8 | 55,9 | 65,8 |
| SuperGPQA | 51,8 | 42,7 | 47,8 |
| AIME25 | 70,9 | 65,6 | 81,3 |
| HMMT25 | 49,8 | 42,1 | 55,5 |
| LiveBench 20241125 | 74,3 | 63,6 | 71,8 |
| LiveCodeBench v6 | 57,4 | 48,4 | 55,2 |
| CFEval | 1940 | 1671 | 1852 |
| OJBench | 20,7 | 16,1 | 17,9 |
| IFEval | 86,5 | 81,9 | 87,4 |
| Arena-Hard v2 | 36,3 | 13,7 | 34,9 |
| Creative Writing v3 | 79,1 | 61,1 | 75,6 |
| WritingBench | 77,0 | 73,5 | 83,3 |
| BFCL-v3 | 69,1 | 65,9 | 71,2 |
| TAU1-Retail | 61,7 | 33,9 | 66,1 |
| TAU1-Airline | 32,0 | 32,0 | 48,0 |
| TAU2-Retail | 34,2 | 38,6 | 53,5 |
| TAU2-Airline | 36,0 | 28,0 | 58,0 |

No se han publicado en la informacion proporcionada resultados de benchmarks especificos para la version cuantizada (evaluacion tras K-Quant).

## Requisitos de hardware

- VRAM estimada para inferencia (4,02B parametros, aproximaciones orientativas; la model card no incluye tabla de memoria):
  - Q8_0: ~4,5-5 GB de pesos + overhead de contexto KV cache.
  - Q6_K: ~3,5-4 GB de pesos.
  - Q5_K_M: ~3-3,5 GB de pesos.
  - Q4_K_M: ~2,5-3 GB de pesos.
  - El KV cache escala con la longitud de contexto; a 262K tokens puede requerir varios GB adicionales, por lo que el uso real estara limitado por VRAM/RAM.
- GPU recomendadas: NVIDIA RTX 3060 (12 GB), RTX 4060 Ti 16 GB, RTX 4070, RTX 4090 para contexto largo o Q8_0 con batch grande; A100/H100 no necesarias (el modelo es pequeno), aunque utiles para inferencia concurrente de muchas peticiones.
- Cabe en GPU de consumo: si, en tarjetas con 8 GB o mas para Q4_K_M/Q5_K_M; 6 GB pueden bastar en Q4_K_M con contexto moderado.
- Opciones de despliegue: llama.cpp, Ollama, LM Studio, Jan, Open WebUI (todas mencionadas en la model card). Tambien puede cargarse con `transformers` y `llama-cpp-python`. vLLM y TGI no aparecen en la model card, pero pueden usar el modelo base en safetensors si se necesita batching de alto rendimiento.
- Latencia y throughput: no disponibles en la informacion proporcionada.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Licencia | Razonamiento | Disponibilidad |
|---|---|---|---|---|---|
| Qwen3-4B-Thinking-2507 (GGUF, este repo) | 4,02B | 262.144 | Apache 2.0 | Si (modo thinking) | GGUF en HF; pesos originales en safetensors |
| Qwen3-4B Thinking (generacion anterior) | ~4B | no disponible en la info | Apache 2.0 | Si | Si |
| Qwen3-30B-A3B Thinking | 30,5B totales (3,3B activos, MoE) | no disponible en la info | Apache 2.0 | Si | Si |
| Llama 3.2 3B Instruct | 3,2B | 128.000 | Llama 3.2 Community License | No especifico | Si |

Comparativa resumida: frente a Qwen3-4B Thinking anterior, la version 2507 mejora notablemente en razonamiento (AIME25 81,3 vs 65,6), alineacion (Arena-Hard v2 34,9 vs 13,7) y agentes (TAU2-Retail 53,5 vs 38,6). Frente a Qwen3-30B-A3B Thinking, el 4B queda por debajo en conocimiento general (MMLU-Pro 74,0 vs 78,5) pero supera en AIME25 (81,3 vs 70,9) y en varios benchmarks de agente. Frente a Llama 3.2 3B, la licencia Apache 2.0 del 4B-Thinking-2507 es mas permisiva y el contexto declarado (262K) es sensiblemente mayor, aunque no se dispone de comparaciones directas en los mismos benchmarks en la informacion proporcionada.

## Limitaciones y advertencias

- Sesgos conocidos: la model card no documenta sesgos especificos; al ser un modelo derivado de Qwen3, hereda posibles sesgos linguisticos y culturales del corpus de entrenamiento no descrito.
- Riesgo de alucinacion: presente, como en todo LLM de razonamiento; el modo thinking puede generar cadenas de razonamiento plausibles pero incorrectas en tareas abiertas o con datos no vistos.
- Degradacion por cuantizacion: las figuras de benchmark corresponden al modelo base en precision original; Q4_K_M y Q5_K_M pueden perder precision en tareas sensibles (matematicas complejas, codigo). Para produccion critica se recomienda Q6_K o Q8_0 y validar con un conjunto propio.
- Contexto largo: los 262.144 tokens declarados requieren overhead de memoria considerable y pueden degradar la calidad efectiva si el contexto se llena de informacion irrelevante; conviene evaluar el rendimiento real a contextos >32K.
- Idiomas: no se detalla la lista de idiomas soportados por la cuantizacion; el rendimiento fuera de ingles y chino no esta verificado en la informacion disponible.
- Licencia: Apache 2.0 permite uso comercial sin restricciones adicionales relevantes, pero se recomienda conservar los avisos de licencia y atribucion; el modelo base Qwen3 debe mantenerse bajo los mismos terminos.
- Formato GGUF y plantilla Jinja2: el uso correcto del tool calling depende de que el runtime aplique la plantilla ChatML embebida (`--jinja` en llama.cpp); runtimes antiguos pueden no interpretar correctamente los bloques `<tool_call>`.
- Repositorio con 0 likes y creado recientemente (21-12-2026): conviene verificar la integridad de los ficheros y, si se necesita trazabilidad de cadena de custodia, considerar tambien las cuantizaciones i1 del mismo autor.
- No se dispone de datos de latencia, throughput ni consumo energetico en la informacion proporcionada.

## Enlaces

- Repositorio GGUF: https://huggingface.co/ggufvault/Qwen3-4B-Thinking-2507-GGUF
- Repositorio i1-GGUF (iQuants): https://huggingface.co/ggufvault/Qwen3-4B-Thinking-2507-i1-GGUF
- Perfil del autor: https://huggingface.co/ggufvault
- Modelo base: https://huggingface.co/Qwen/Qwen3-4B-Thinking-2507
- llama.cpp: https://github.com/ggml-org/llama.cpp
