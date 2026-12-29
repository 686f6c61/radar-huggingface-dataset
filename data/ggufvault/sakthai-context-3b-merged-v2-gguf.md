# ggufvault/sakthai-context-3b-merged-v2-GGUF

## Resumen
sakthai-context-3b-merged-v2-GGUF es la version cuantizada en formato GGUF del modelo Nanthasit/sakthai-context-3b-merged-v2, publicada por el usuario ggufvault. Se trata de un modelo de generacion de texto de 3,09 mil millones de parametros con arquitectura Qwen2ForCausalLM, heredado de Qwen/Qwen2.5-3B-Instruct, con una ventana de contexto de 32.768 tokens y plantilla de chat ChatML.

Su relevancia radica en el enfoque especifico hacia tool calling y function calling, con una evaluacion especifica en el benchmark propio sakthai-bench-v2 (88,4 %) y en BFCL v3 (93,4/70,4), lo que lo posiciona como una opcion ligera para agentes y automatizacion de llamadas a funciones en entornos locales.

La publicacion de cuantizaciones estaticas K-Quant (Q8_0, Q6_K, Q5_K_M y Q4_K_M) permite desplegarlo en Ollama, llama.cpp, LM Studio, Jan y Open WebUI sin necesidad de GPU de gran capacidad, facilitando su adopcion en flujos de desarrollo y pruebas en hardware de consumo.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Qwen2ForCausalLM (transformer causal, familia Qwen2.5) |
| Parametros totales | 3.085.938.688 (3,09 B) |
| Parametros activos | No aplica (modelo denso) |
| Longitud de contexto | 32.768 tokens |
| Tipos de cuantizacion | Q8_0, Q6_K, Q5_K_M, Q4_K_M (edicion i1 con IQ4_NL, IQ4_XS, IQ3_M en repo separado) |
| Idiomas soportados | Ingles (en) |
| Licencia | Apache 2.0 |
| Formato de pesos | GGUF (safetensors en el modelo base no cuantizado) |

## Arquitectura y entrenamiento
El modelo sigue la arquitectura Qwen2ForCausalLM, un transformer causal denso de 3,09 B de parametros derivado de Qwen2.5-3B-Instruct. El modelo base fue sometido a un proceso de merge (fusion de pesos) por parte de Nanthasit, y posteriormente ggufvault realizo la cuantizacion estatica K-Quant mediante llama.cpp. La plantilla de chat ChatML, de 2.506 caracteres, esta embebida en el archivo GGUF y es compatible con `--jinja`.

La calibracion de las cuantizaciones emplea el corpus `bartowski_v6` en la variante GGUFVault v6 Hybrid, que combina chat multiturno, tool calling, codigo y razonamiento encadenado. La composicion del dataset de calibracion incluye `Bartowski calibration_datav5.txt`, `teknium/OpenHermes-2.5`, `openai/gsm8k` e `iamtarun/python_code_instructions_18k_alpaca`. Los detalles de entrenamiento del modelo base (tokens totales, composicion del dataset, uso de RLHF o DPO) no estan disponibles en la informacion proporcionada. Los parametros de generacion por defecto son temperature=0.7, top_p=0.8, top_k=20 y repetition_penalty=1.05.

## Capacidades
- Generacion de texto conversacional en ingles con soporte multiturno.
- Tool calling y function calling con formato XML `<tool_call>` y JSON de argumentos, con plantilla ChatML lista para herramientas.
- Razonamiento multi-paso orientado a agentes.
- Matemáticas y razonamiento encadenado (el corpus de calibracion incluye gsm8k).
- Generacion de codigo (corpus de calibracion con instrucciones de Python).
- Seleccion y rechazo de herramientas irrelevantes (capacidad evaluada en BFCL y sakthai-bench-v2).
- Sin soporte de vision, audio ni modo de razonamiento explicito por etiquetas think.

## Casos de uso
- Asistentes de atencion al cliente con tool calling: el modelo gestiona conversaciones multiturno y decide cuando invocar funciones del backend (consultas de pedidos, cambios de estado) gracias a su plantilla de herramientas ChatML y a su rendimiento en seleccion de herramientas (94,7 % en tareas simples en sakthai-bench-v2).
- Automatizacion de agentes locales en entornos de desarrollo: con 3,09 B de parametros y cuantizacion Q4_K_M cabe en GPU de consumo y puede ejecutarse en Ollama para prototipar agentes sin API externa.
- Integracion en pipelines de CI/CD para generacion de codigo y scripting: el modelo responde a instrucciones de codigo (corpus de calibracion con python_code_instructions) y puede ejecutarse en llama.cpp para tareas ligeras de autocompletado o generacion de scripts.
- Razonamiento matematico asistido: el modelo hereda capacidad de resolucion de problemas matematicos basicos (calibrado con gsm8k), util como asistente en herramientas educativas o de calculo explicado.
- Automatizacion de consultas estructuradas en entornos con muchas herramientas: la capacidad de rechazar herramientas irrelevantes (100 % en irrelevance_no_tools, 82,7 % en irrelevance_tools) lo hace apropiado para sistemas con catalogo amplio de funciones.
- Despliegue en entornos con restricciones de conectividad o privacidad: al ejecutarse localmente via llama.cpp, LM Studio o Jan, permite procesar conversaciones confidenciales sin salida a la nube.
- Evaluacion comparativa de cuantizaciones: al ofrecer cuatro niveles (Q8_0 a Q4_K_M), sirve para medir el impacto de la cuantizacion en tareas de tool calling antes de decidir el despliegue definitivo.

## Benchmarks y rendimiento
Los datos corresponden al modelo base de referencia (pre-cuantizacion) copiados de la model card:

| Benchmark | Metrica | Tamano | Puntuacion | Ejecucion |
|---|---|---|---|---|
| sakthai-bench-v2 | seleccion, argumentos e irrelevancia (41 herramientas held-out) | 500 | 88,4 % | 2026-12-18, Tesla T4 float16 |
| BFCL v3 | function calling no-live AST + irrelevancia | 1.240 | 93,4 / 70,4 | 2026-12-18, Tesla T4 float16 |

Desglose de sakthai-bench-v2:

| Categoria | Seleccion | Argumentos |
|---|---|---|
| simple | 142/150 (94,7 %) | 48/150 (32,0 %) |
| parallel | 126/150 (84,0 %) | 51/150 (34,0 %) |
| irrelevance_tools | 124/150 (82,7 %) | — |
| irrelevance_no_tools | 50/50 (100,0 %) | — |
| held-out tools | 35/41 (85,4 %) | — |

No se han publicado resultados de benchmarks de la version GGUF cuantizada en la informacion disponible.

## Requisitos de hardware
- VRAM estimada para inferencia: alrededor de 3,5 GB en Q8_0, 3,0 GB en Q6_K, 2,5 GB en Q5_K_M y 2,2 GB en Q4_K_M, mas overhead del contexto (hasta 32K tokens).
- GPU recomendadas: adecuado para GPUs de consumo; cabe en RTX 3060 (12 GB), RTX 4060 Ti, RTX 4090 y similares. En entornos de servidor, A100, H100 o T4 funcionan sobradamente y permiten batching amplio.
- Cabe en consumer GPU: si, en cualquier GPU con 4 GB o mas de VRAM en Q4_K_M, y con 6-8 GB para contextos largos y Q8_0.
- Opciones de despliegue: llama.cpp, Ollama, LM Studio, Jan, Open WebUI y servidores compatibles con el formato GGUF. No se indica soporte explicito en vLLM o TGI para estos archivos GGUF.
- Latencia y throughput: no disponibles en la informacion proporcionada; los benchmarks del modelo base se ejecutaron en Tesla T4 en float16, sin cifras de tokens por segundo.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Tool calling | Licencia | Formato GGUF |
|---|---|---|---|---|---|
| sakthai-context-3b-merged-v2 (este) | 3,09 B | 32K | Si (ChatML, XML tool_call) | Apache 2.0 | Si (Q8_0 a Q4_K_M) |
| Qwen2.5-3B-Instruct (upstream) | ~3,09 B | 32K | Si | Apache 2.0 | Si (cuantizaciones de terceros) |
| Llama 3.2 3B Instruct | 3,21 B | 128K | Si | Llama 3.2 Community | Si |
| Phi-3.5-mini-instruct | 3,8 B | 128K | Limitado | MIT | Si |

El modelo comparte arquitectura y tamano con Qwen2.5-3B-Instruct, del que deriva, y se diferencia por el merge y el ajuste orientado a tool calling verificado en sakthai-bench-v2 y BFCL v3. No hay datos comparativos directos de rendimiento frente a Llama 3.2 3B o Phi-3.5-mini en la informacion disponible.

## Limitaciones y advertencias
- Idioma: solo ingles declarado; el rendimiento en castellano u otros idiomas no esta garantizado.
- Argumentos en tool calling: las puntuaciones de argumentos en sakthai-bench-v2 son bajas (32-34 % en simple y parallel), por lo que la generacion precisa de argumentos requiere validacion en produccion.
- Riesgo de alucinacion: como todo modelo de 3 B, puede inventar herramientas, parametros o resultados; se recomienda validar el JSON de salida y aplicar esquemas estrictos.
- Contexto: la ventana es de 32.768 tokens, inferior a modelos competidores de 128K; tareas de contexto muy largo pueden requerir alternativas.
- Licencia Apache 2.0: permite uso comercial, pero se recomienda conservar avisos de licencia y atribucion al modelo base y al cuantizador.
- Cuantizacion: el impacto de Q4_K_M en tareas de tool calling no esta medido en la informacion disponible; para produccion critica conviene evaluar Q8_0 o el modelo base.
- Sesgos: no se documentan sesgos especificos; al derivar de Qwen2.5-3B-Instruct hereda los sesgos del entrenamiento original, no disponibles en detalle.
- El modelo realizo un merge de pesos; no hay informacion sobre el proceso de merge ni de evaluacion post-merge fuera de los benchmarks citados.

## Enlaces
- Repositorio GGUF: https://huggingface.co/ggufvault/sakthai-context-3b-merged-v2-GGUF
- Modelo base: https://huggingface.co/Nanthasit/sakthai-context-3b-merged-v2
- Upstream: https://huggingface.co/Qwen/Qwen2.5-3B-Instruct
- Edicion i1 (IQ4_NL, IQ4_XS, IQ3_M): https://huggingface.co/ggufvault/sakthai-context-3b-merged-v2-i1-GGUF
- Dataset sakthai-bench-v2: https://huggingface.co/datasets/Nanthasit/sakthai-bench-v2
- BFCL v3: https://huggingface.co/datasets/gorilla-llm/Berkeley-Function-Calling-Leaderboard
- llama.cpp: https://github.com/ggml-org/llama.cpp
- Perfil del cuantizador: https://huggingface.co/ggufvault
