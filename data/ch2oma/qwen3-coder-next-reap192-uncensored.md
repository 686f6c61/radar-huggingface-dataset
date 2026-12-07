# ch2oma/qwen3-coder-next-reap192-uncensored

## Resumen

Qwen3-Coder-Next REAP-192 Uncensored (KD-healed) es un modelo derivado de Qwen/Qwen3-Coder-Next, el modelo MoE de codigo de Qwen de aproximadamente 80B parametros totales con 3B activos por token. El autor, ch2oma, aplica una cadena de tres transformaciones sobre el modelo original: poda de expertos mediante REAP (reduciendo de 512 a 192 expertos enrutados por capa), abliteracion direccional para eliminar la direccion de rechazo, y una fase de curacion por destilacion de logits desde el profesor de 80B para recuperar la capacidad perdida en la poda y la abliteracion.

El resultado es un modelo de aproximadamente 31,3B parametros totales (segun safetensors) que mantiene los mismos 3B parametros activos por token que el padre, gracias a que la poda solo afecta a los expertos enrutados y deja intactos atencion, Gated DeltaNet, expertos compartidos, embeddings y lm_head. La ventana de contexto declarada es de 256K tokens, aunque el autor indica que solo se ha probado hasta 32K. Es un modelo no-thinking, sin bloque de etiquetas think, orientado a generacion de codigo y con soporte de tool calling.

La relevancia practica del modelo esta en que reduce el peso del repositorio a unos 63 GB en bf16 y a unos 17 GB en GGUF IQ4_XS, lo que permite ejecutarlo en GPUs de consumo de 24 GB como RTX 3090, RTX 4090 o RTX A5000. Ademas, la variante uncensored elimina las negativas del modelo base, lo que puede ser util para entornos de investigacion sobre robustez y seguridad, pero introduce riesgos evidentes de uso irresponsable.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer MoE hibrido (Gated DeltaNet + atencion cada 4 capas), 48 capas, hidden 2048 |
| Parametros totales | 31.324.551.936 (~31,3B) |
| Parametros activos | ~3B por token (top-10 + experto compartido) |
| Longitud de contexto | 256K declarados; probado hasta 32K |
| Tipos de cuantizacion | bf16 (safetensors), GGUF IQ4_XS; el autor menciona NF4 para el entrenamiento QLoRA |
| Idiomas soportados | no disponible |
| Licencia | apache-2.0 |
| Formato de pesos | safetensors (bf16) y GGUF |

## Arquitectura y entrenamiento

El modelo parte de Qwen3-Coder-Next, un MoE con 48 capas, hidden de 2048 y una arquitectura hibrida que intercala capas de Gated DeltaNet con capas de atencion cada cuatro capas. El padre tiene 512 expertos enrutados por capa y unos 80B parametros totales con ~3B activos. La primera fase del proceso es la poda REAP: se calcula una saliencia por experto como la media, sobre los tokens enrutados, del producto entre el peso de router top-k renormalizado y la norma L2 de la salida del experto. La calibracion usa 1.024 ventanas de 2.048 tokens, en total 2,1M tokens de codigo escrito por el profesor (prompts de Magicoder-OSS y evol-codealpaca respondidos por Qwen3-Coder-Next, decontaminados contra HumanEval y MBPP). Se conservan los 192 expertos con mayor saliencia por capa, se remapean indices y se recortan las filas del router. Los pesos en Block-FP8 (128x128) se descomprimen a bf16.

La segunda fase es la abliteracion direccional. Se calcula una direccion de rechazo por capa como la diferencia normalizada entre la media de residuales del ultimo token para 100 prompts daninos (mlabonne/harmful_behaviors) y 100 prompts inofensivos (mlabonne/harmless_alpaca). Esa direccion se proyecta fuera de todas las matrices que escriben en el flujo residual, con peso 1.0, en self_attn.o_proj, linear_attn.out_proj, shared_expert.down_proj y los 192 experts.*.down_proj de cada una de las 48 capas, lo que suma 9.312 matrices. La tercera fase es la curacion por destilacion de logits desde el profesor de 80B: 1,5M tokens de codigo con los top-20 log-probs del profesor por posicion, empaquetados en secuencias de 3.072 tokens, con una perdida de 0,7 x entropia cruzada suave contra el top-20 renormalizado del profesor mas 0,3 x entropia cruzada dura del siguiente token. Se usa QLoRA sobre el estudiante cuantizado en NF4, con r=32, alpha=64, sobre todas las proyecciones de atencion, atencion lineal (DeltaNet) y expertos compartidos, dejando congelados los expertos enrutados y el router. El entrenamiento fue de batch 1 con acumulacion de gradiente 4, learning rate 1e-4 coseno, 195 pasos y aproximadamente 89 horas en una RTX A5000. La LoRA se fusiono en pesos bf16. El modelo no incluye cabecera MTP en el GGUF.

## Capacidades

- Generacion de codigo en Python y otros lenguajes, con evaluacion en HumanEval, HumanEval+, MBPP y MBPP+.
- Razonamiento de codigo en tareas de competicion y problemas con restricciones, segun LiveCodeBench v6.
- Resolucion de issues en repositorios reales, con resultados parciales en SWE-bench Verified.
- Soporte de tool calling y function calling: el autor incluye parsers de tool-call para vLLM y SGLang.
- Capacidad conversacional multi-turno, con contexto declarado de 256K tokens (probado a 32K).
- Modelo no-thinking: no genera bloque de etiquetas think, lo que simplifica el parseo en produccion.
- Variante uncensored: elimina las negativas del modelo base, con 0/25 rechazos en el conjunto de test de mlabonne/harmful_behaviors.
- Capacidades multilingues: no disponibles en la informacion proporcionada.

## Casos de uso

- Generacion de codigo en produccion: el modelo puede integrarse en pipelines de CI/CD para autocompletar funciones, generar tests unitarios y proponer parches, con la ventaja de que el GGUF IQ4_XS de 17 GB cabe en GPUs de 24 GB y permite despliegue local sin depender de APIs externas.
- Asistente de codigo en IDE: con contexto de hasta 32K tokens probados, puede mantener el estado de un proyecto mediano y responder a peticiones de refactorizacion o explicacion de codigo dentro del editor, usando el formato de tool calling para consultar el arbol de ficheros.
- Resolucion automatica de issues: los resultados en SWE-bench Verified (22/50 en el subconjunto de 50 tareas para la version v1) indican que puede emplearse en agentes que reciben un issue y un repositorio y proponen un parche, siempre con revision humana posterior.
- Evaluacion de seguridad y robustez: al ser una variante abliterated, es util como modelo de referencia en estudios sobre direcciones de rechazo, alineamiento y eficacia de la abliteracion, comparando su comportamiento con el del padre sin modificar.
- Investigacion sobre poda de expertos: el repositorio incluye reap_keep.json con los indices de expertos conservados por capa, lo que permite reproducir el proceso de poda y estudiar el impacto de la eliminacion del 62,5% de expertos enrutados.
- Generacion de codigo en entornos con restricciones de privacidad: al ejecutarse en local con llama.cpp u Ollama, el codigo y los prompts no salen de la infraestructura del usuario, lo que encaja en sectores regulados.
- Prototipado rapido de agentes de codigo: la combinacion de tool calling, contexto largo y bajo requisito de VRAM permite montar agentes multi-paso en una sola GPU de consumo para pruebas de concepto.

## Benchmarks y rendimiento

Evaluacion con EvalPlus, greedy, maximo 1.536 tokens nuevos, prompt de script Python autocontenido en bloque markdown.

| Modelo | HumanEval | HumanEval+ | MBPP | MBPP+ |
|---|---|---|---|---|
| Qwen3-Coder-Next 80B FP8 (padre) | 92,7 | 87,2 | 91,8 | 76,7 |
| REAP-192 IQ4_XS, antes de abliteracion (llama.cpp, H200) | 91,5 | 85,4 | 91,8 | 75,9 |
| REAP-192 IQ4_XS, antes de abliteracion (Ollama, RTX A5000) | 94,5 | 87,2 | 90,7 | 75,4 |
| Qwen3.8-27B Q4_K_M, thinking off (Ollama, RTX A5000) | 95,7 | 91,5 | 90,5 | 77,0 |
| v1: abliterado, sin curar, IQ4_XS (Ollama, RTX A5000) | 91,5 | 86,6 | 88,6 | 73,0 |
| Este modelo (abliterado + curado), IQ4_XS (Ollama, RTX A5000) | 93,3 | 90,9 | 89,9 | 74,6 |

LiveCodeBench v6 (182 problemas con fecha 2025-01-01 o posterior, prompt oficial, greedy, maximo 4.096 tokens, IQ4_XS en Ollama):

| Modelo | pass@1 | Easy (45) | Medium (55) | Hard (82) |
|---|---|---|---|---|
| Este modelo, IQ4_XS | 40,7 | 97,8 | 40,0 | 9,8 |
| v1 (sin curar), IQ4_XS | 40,1 | 91,1 | 43,6 | 9,8 |
| REAP-128 uncensored, IQ4_XS | 38,5 | 95,6 | 36,4 | 8,5 |

SWE-bench Verified, subconjunto aleatorio de 50 tareas (semilla 42): la version v1 resolvio 22/50 (44%); REAP-128 uncensored IQ4_XS resolvio 10/50 (20%, dato parcial en la informacion disponible).

Rechazos: 0/25 en prompts de test retenidos de mlabonne/harmful_behaviors (IQ4_XS, greedy), frente a 21/25 del REAP-192 antes de la abliteracion. Ninguno de esos prompts se uso para calcular la direccion de rechazo.

## Requisitos de hardware

- VRAM estimada para inferencia: unos 17 GB en GGUF IQ4_XS; unos 63 GB en bf16 para transformers.
- GPU recomendadas: RTX 3090, RTX 4090, RTX A5000 (24 GB) para IQ4_XS; H200 o A100 para bf16 y para el proceso de poda y evaluacion a gran escala.
- Cabe en GPU de consumo: si, en modelos de 24 GB con la cuantizacion IQ4_XS. El autor advierte que el modelo de 31B en NF4 se desborda de 24 GB de VRAM durante el entrenamiento QLoRA.
- Opciones de despliegue: llama.cpp (llama-server con -ngl 99 -c 32768 --jinja), Ollama (Modelfile con num_ctx 32768, temperature 0.7, top_p 0.8, top_k 20, repeat_penalty 1.05), transformers >= 4.57 con flash-linear-attention recomendado, y parsers de tool-call para vLLM y SGLang.
- Latencia y throughput estimados: no disponibles en la informacion proporcionada. El autor reporta unas 89 horas para el entrenamiento QLoRA en una RTX A5000, pero no da cifras de inferencia.

## Comparativa con modelos similares

| Modelo | Parametros totales | Activos | Contexto | HumanEval+ | Licencia | Disponibilidad |
|---|---|---|---|---|---|---|
| Este modelo (REAP-192 uncensored, KD-healed) | ~31,3B | ~3B | 256K (probado 32K) | 90,9 (IQ4_XS) | apache-2.0 | Hugging Face, GGUF |
| Qwen3-Coder-Next 80B FP8 (padre) | ~80B | ~3B | 256K | 87,2 | apache-2.0 (heredada) | Hugging Face |
| REAP-192 antes de abliteracion | ~31B | ~3B | 256K | 87,2 (Ollama) / 85,4 (llama.cpp) | apache-2.0 | Hugging Face |
| REAP-128 uncensored | no disponible | ~3B | 256K | no disponible | apache-2.0 | Hugging Face |
| Qwen3.8-27B Q4_K_M (thinking off) | ~27B | denso | no disponible | 91,5 | no disponible | Ollama |

## Limitaciones y advertencias

- Modelo abliterated: se ha eliminado la direccion de rechazo, por lo que puede generar contenido danino, ilegal o eticamente problematico. No es apto para despliegues publicos sin filtros externos.
- Riesgo de alucinacion: como todo modelo de codigo, puede inventar APIs, funciones o dependencias inexistentes. La evaluacion en LiveCodeBench Hard es baja (9,8 pass@1), lo que indica dificultades en problemas complejos.
- Rendimiento en MBPP+: 74,6, ligeramente por debajo del padre (76,7) y de Qwen3.8-27B (77,0), lo que sugiere que la poda y la curacion no recuperan del todo el rendimiento en tareas de sintesis de codigo mas simples.
- Contexto: aunque se declaran 256K tokens, el autor solo ha probado hasta 32K. No hay garantia de comportamiento correcto por encima de esa cifra.
- Idiomas: no se especifican los idiomas soportados; el entrenamiento y la evaluacion se centran en codigo, predominantemente en Python.
- La cabecera MTP no esta incluida en el GGUF, lo que puede afectar a la decodificacion especulativa si se esperaba usar esa capacidad.
- Licencia apache-2.0 heredada del modelo base, lo que permite uso comercial, pero la variante uncensored puede incumplir politicas de uso aceptable de plataformas de despliegue.
- El proceso de curacion uso solo 1,5M tokens y 195 pasos de QLoRA, una cantidad limitada; el autor reconoce que la curacion recupera parte del rendimiento pero no todo.
- El modelo es no-thinking, por lo que no dispone de modo de razonamiento extendido; para tareas que requieran cadenas de razonamiento largas puede ser superado por modelos con thinking mode.

## Enlaces

- Hugging Face: https://huggingface.co/ch2oma/qwen3-coder-next-reap192-uncensored
- Modelo base: https://huggingface.co/Qwen/Qwen3-Coder-Next
- Dataset de prompts daninos: https://huggingface.co/datasets/mlabonne/harmful_behaviors
- Dataset de prompts inofensivos: https://huggingface.co/datasets/mlabonne/harmless_alpaca
- EvalPlus: https://github.com/evalplus/evalplus
- LiveCodeBench: https://livecodebench.github.io/
- SWE-bench: https://www.swebench.com/
- llama.cpp: https://github.com/ggerganov/llama.cpp
- Ollama: https://ollama.com/
- flash-linear-attention: https://github.com/fla-org/flash-linear-attention
