# ggufvault/sakthai-context-3b-merged-v2-GGUF

## Resumen

sakthai-context-3b-merged-v2-GGUF es la version cuantizada en formato GGUF del modelo Nanthasit/sakthai-context-3b-merged-v2, publicada por el usuario ggufvault. Se trata de un modelo de 3,09 mil millones de parametros con arquitectura Qwen2ForCausalLM, derivado a su vez de Qwen/Qwen2.5-3B-Instruct, y orientado de forma explicita al uso de tool calling y function calling en flujos de agentes.

El modelo destaca por su ventana de contexto de 32.768 tokens y por incluir una plantilla de chat ChatML con soporte nativo de herramientas mediante etiquetas XML `<tools>` y `<tool_call>`. Su publicacion en GGUF con cuantizaciones estaticas K-Quants (Q8_0, Q6_K, Q5_K_M y Q4_K_M) lo hace directamente desplegable en llama.cpp, Ollama, LM Studio, Jan y Open WebUI, sin necesidad de GPU de datacenter.

Es relevante ahora porque cubre un nicho concreto: modelos pequenos (3B) optimizados para seleccion de herramientas y generacion de argumentos, con metricas publicadas en BFCL v3 y un benchmark propio (sakthai-bench-v2), lo que permite ejecutar agentes locales en hardware de consumo con licencia Apache 2.0.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Qwen2ForCausalLM (transformer decoder-only) |
| Parametros totales | 3.085.938.688 (3,09B) |
| Parametros activos | no disponible (no es MoE) |
| Longitud de contexto | 32.768 tokens |
| Tipos de cuantizacion | Q8_0, Q6_K, Q5_K_M, Q4_K_M (estaticas K-Quants); IQ4_NL, IQ4_XS, IQ3_M en el repo i1-GGUF |
| Idiomas soportados | ingles (en) |
| Licencia | Apache 2.0 |
| Formato de pesos | GGUF (generado con llama.cpp); repo base en safetensors via transformers |
| Plantilla de chat | ChatML (2.506 caracteres, compatible con `--jinja`) |
| Tokens de parada | `<|im_end|>`, `<|im_start|>` |
| Sampling por defecto | temperature=0.7, top_p=0.8, top_k=20, repetition_penalty=1.05 |
| Tamano del repo | 10,2 GB |
| Modelo base | Nanthasit/sakthai-context-3b-merged-v2 (linaje: Qwen/Qwen2.5-3B-Instruct) |

## Arquitectura y entrenamiento

La arquitectura es un transformer decoder-only de la familia Qwen2 (Qwen2ForCausalLM), con 3,09B de parametros densos y sin mezcla de expertos. El modelo es un merge (fusion de pesos) del proyecto sakthai-context-3b-merged-v2, que a su vez parte de Qwen2.5-3B-Instruct; la model card no detalla la tecnica exacta de merge ni los datos de entrenamiento del modelo base.

La informacion disponible sobre entrenamiento se refiere a la calibracion de la cuantizacion, no al entrenamiento del modelo: se uso el corpus `bartowski_v6`, descrito como GGUFVault v6 Hybrid (Chat + Tool + Code + CoT), compuesto por `Bartowski calibration_datav5.txt`, `teknium/OpenHermes-2.5`, `openai/gsm8k` e `iamtarun/python_code_instructions_18k_alpaca`. El objetivo declarado es una mezcla estratificada multidominio que cubre chat multiturno, function/tool calling, razonamiento matematico con cadena de pensamiento y fragmentos de codigo. No se indica si el modelo base recibio RLHF, DPO u otra fase de alineamiento.

## Capacidades

- Generacion de texto conversacional en ingles con plantilla ChatML.
- Tool calling y function calling: la plantilla inyecta las firmas de herramientas en etiquetas `<tools>` y el modelo responde con objetos JSON dentro de `<tool_call>`.
- Seleccion de herramientas y generacion de argumentos, evaluada en BFCL v3 y en el benchmark propio sakthai-bench-v2 (41 herramientas held-out).
- Deteccion de irrelevancia: decidir no llamar a ninguna herramienta cuando la consulta no lo requiere (categorias irrelevance_tools e irrelevance_no_tools).
- Soporte de agentes y razonamiento multi-paso mediante encadenamiento de llamadas a herramientas.
- Razonamiento matematico basico y generacion de codigo, segun la composicion del corpus de calibracion.
- Ventana de contexto de 32.768 tokens para conversaciones largas y prompts con muchas definiciones de herramientas.
- Capacidades multilingues limitadas al ingles.
- No se declaran capacidades de vision, audio ni modo de razonamiento explicito con etiquetas think.

## Casos de uso

- Agentes locales de automatizacion de escritorio: el modelo puede decidir que funcion invocar y con que argumentos JSON en un bucle de agente ejecutado con Ollama o llama.cpp, gracias a su soporte nativo de `<tool_call>` y a su tamano de 3B que cabe en GPU de consumo.
- Asistentes de consulta sobre APIs internas: con hasta 32.768 tokens de contexto se pueden inyectar decenas de definiciones de herramientas en el prompt de sistema y dejar que el modelo seleccione la adecuada, un escenario medido en sakthai-bench-v2 con 41 herramientas held-out.
- Enrutamiento de peticiones (tool router) en pipelines de backend: usar el modelo como clasificador que decide si una consulta requiere llamada a herramienta o respuesta directa, aprovechando los resultados de las categorias irrelevance_tools (82,7%) e irrelevance_no_tools (100%).
- Prototipado rapido de agentes en LM Studio o Jan: al estar en GGUF con plantilla ChatML embebida, se puede cargar el archivo Q4_K_M en un portatil y probar flujos de function calling sin infraestructura adicional.
- Generacion de codigo asistida en entornos con recursos limitados: el corpus de calibracion incluye instrucciones de codigo Python, por lo que el modelo es util para autocompletado y generacion de fragmentos en IDE locales.
- Chatbot de atencion tecnica en ingles con contexto largo: la ventana de 32K permite mantener historiales extensos de incidencias y documentacion de referencia en una sola sesion.
- Evaluacion comparativa de cuantizaciones: el repo ofrece Q8_0, Q6_K, Q5_K_M y Q4_K_M del mismo modelo, lo que permite medir la perdida de precision en tool calling segun el nivel de cuantizacion en un entorno controlado.

## Benchmarks y rendimiento

Los datos proceden de la model card del modelo base (Nanthasit/sakthai-context-3b-merged-v2), medidos en float16 sobre una Kaggle Tesla T4 el 2026-12-18, es decir, antes de la cuantizacion a GGUF.

| Benchmark | Metrica | Tamano | Scorer | Resultado |
|---|---|---|---|---|
| sakthai-bench-v2 | seleccion de herramientas, argumentos e irrelevancia (41 herramientas held-out) | 500 | multiset-selection-v2 | 88,4% |
| BFCL v3 | function calling externo (non-live AST + irrelevancia) | 1.240 | AST match | 93,4 / 70,4 |

Desglose de sakthai-bench-v2:

| Categoria | Seleccion | Argumentos |
|---|---|---|
| simple | 142/150 (94,7%) | 48/150 (32,0%) |
| parallel | 126/150 (84,0%) | 51/150 (34,0%) |
| irrelevance_tools | 124/150 (82,7%) | — |
| irrelevance_no_tools | 50/50 (100,0%) | — |
| held-out tools | 35/41 (85,4%) | — |

No se han publicado resultados de benchmarks de MMLU, HumanEval o GSM8K en la informacion disponible, ni mediciones especificas de las versiones cuantizadas GGUF.

## Requisitos de hardware

- VRAM estimada para inferencia (pesos mas overhead de contexto): aproximadamente 1,9-2,0 GB en Q4_K_M, 2,2-2,3 GB en Q5_K_M, 2,6-2,7 GB en Q6_K y 3,3-3,5 GB en Q8_0, sin contar la cache KV para 32K de contexto.
- Cache KV a 32.768 tokens: anade varios GB adicionales segun la configuracion de cuantizacion de la cache; con contextos cortos (4K-8K) el consumo total se mantiene por debajo de 4-5 GB.
- GPU recomendadas: cualquier GPU consumer con 6 GB o mas (RTX 3060, RTX 4060, RTX 4070, RTX 4090) puede ejecutar el modelo en Q4_K_M o Q5_K_M con contexto amplio; en Q8_0 basta con 8 GB.
- Cabe en GPU consumer: si, en practicamente toda la gama actual desde 6 GB; tambien es viable en CPU con llama.cpp a velocidades de unos pocos tokens por segundo.
- Opciones de despliegue: llama.cpp, Ollama, LM Studio, Jan, Open WebUI; el repo declara compatibilidad con endpoints (tag `endpoints_compatible`) y con el runtime de transformers para el modelo base.
- Latencia y throughput estimados: no disponibles en la informacion proporcionada.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Enfoque | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| sakthai-context-3b-merged-v2-GGUF | 3,09B | 32.768 | Tool calling y agentes en ingles | Apache 2.0 | GGUF en HF (Q8_0 a Q4_K_M) |
| Qwen/Qwen2.5-3B-Instruct | 3,09B | 32.768 | Chat general e instruct | Apache 2.0 | safetensors y GGUF de terceros |
| Llama 3.2 3B Instruct | 3,2B | 131.072 | Chat general, multilingue | Llama 3.2 Community License | safetensors y GGUF |
| Phi-3.5-mini-instruct | 3,8B | 131.072 | Razonamiento y codigo | MIT | safetensors y GGUF |

El modelo hereda tamano y contexto de Qwen2.5-3B-Instruct, pero se diferencia por el ajuste orientado a seleccion de herramientas y por publicar metricas especificas de function calling (BFCL v3 y sakthai-bench-v2). Frente a Llama 3.2 3B y Phi-3.5-mini, ofrece menor contexto (32K frente a 128K) y solo ingles, pero una licencia Apache 2.0 mas permisiva que la de Llama y un empaquetado GGUF listo para agentes.

## Limitaciones y advertencias

- Generacion de argumentos debil: en sakthai-bench-v2 la precision de argumentos es del 32,0% en simple y del 34,0% en parallel, muy por debajo de la seleccion de herramientas (94,7% y 84,0%). En produccion conviene validar los argumentos generados antes de ejecutar la herramienta.
- Solo ingles: el modelo no declara soporte de otros idiomas, por lo que su uso en castellano degradara la calidad.
- Riesgo de alucinacion inherente a un modelo de 3B, especialmente en tareas de conocimiento abierto no cubiertas por herramientas.
- Contexto de 32.768 tokens: suficiente para muchas definiciones de herramientas, pero inferior a los 128K de alternativas como Llama 3.2 3B o Phi-3.5-mini.
- Los benchmarks publicados corresponden al modelo base en float16; no hay mediciones de las versiones cuantizadas, por lo que puede haber perdida de precision en Q4_K_M y Q5_K_M.
- El modelo es un merge de terceros (Nanthasit) cuantizado por ggufvault; no hay documentacion sobre el proceso de entrenamiento ni sobre sesgos del dataset original.
- Licencia Apache 2.0: permite uso comercial, pero se recomienda conservar el aviso de licencia y verificar las condiciones del modelo base Qwen2.5-3B-Instruct.
- La plantilla de chat incluye por defecto el mensaje de sistema de Qwen ("You are Qwen, created by Alibaba Cloud"); conviene sobrescribirlo en despliegues propios.

## Enlaces

- Repositorio GGUF: https://huggingface.co/ggufvault/sakthai-context-3b-merged-v2-GGUF
- Modelo base: https://huggingface.co/Nanthasit/sakthai-context-3b-merged-v2
- Linaje upstream: https://huggingface.co/Qwen/Qwen2.5-3B-Instruct
- Cuantizaciones iMatrix (i1-GGUF): https://huggingface.co/ggufvault/sakthai-context-3b-merged-v2-i1-GGUF
- Perfil del cuantizador: https://huggingface.co/ggufvault
- Dataset sakthai-bench-v2: https://huggingface.co/datasets/Nanthasit/sakthai-bench-v2
- Berkeley Function Calling Leaderboard (BFCL v3): https://huggingface.co/datasets/gorilla-llm/Berkeley-Function-Calling-Leaderboard
- llama.cpp: https://github.com/ggml-org/llama.cpp
