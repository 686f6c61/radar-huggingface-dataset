# ggufvault/Olmo-3-7B-Instruct-heretic-GGUF

## Resumen

Olmo-3-7B-Instruct-heretic-GGUF es una cuantizacion en formato GGUF del modelo yadavkapil7155/Olmo-3-7B-Instruct-heretic, una variante "abliterated" o decensored del Olmo 3 Instruct de AI2, derivada a su vez de allenai/Olmo-3-7B-Instruct-DPO. La publica ggufvault, un repositorio especializado en generar cuantizaciones estaticas K-Quant con llama.cpp para su uso en entornos locales.

El modelo conserva la arquitectura Olmo3ForCausalLM con 7.298.011.136 parametros (7,30B) y una ventana de contexto maxima de 65.536 tokens. Su principal diferencia frente al modelo original es la eliminacion de mecanismos de rechazo: segun las cifras del modelo base, las negativas bajan de 98/100 a 39/100 con una divergencia KL de 0,1749 respecto al original.

Es relevante ahora porque permite ejecutar en GPU de consumo un modelo de 7B con contexto de 64K mediante llama.cpp, Ollama o LM Studio, con cuantizaciones que van de Q8_0 a Q4_K_M y plantilla ChatML lista para `--jinja`. La licencia Apache 2.0 facilita su uso comercial, aunque el etiquetado "uncensored" exige controles adicionales en produccion.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Olmo3ForCausalLM (transformer causal decoder-only) |
| Parametros totales | 7.298.011.136 (7,30B) |
| Parametros activos | no disponible (no es MoE) |
| Longitud de contexto | 65.536 tokens |
| Tipos de cuantizacion | Q8_0, Q6_K, Q5_K_M, Q4_K_M (K-Quants estaticos); quants iMatrix IQ aparte en el repo i1-GGUF |
| Idiomas soportados | Ingles (en) |
| Licencia | Apache 2.0 |
| Formato de pesos | GGUF (compatible con llama.cpp, Ollama, LM Studio, Jan, Open WebUI); repo original en formato transformers |

Otros datos: temperatura por defecto 0,6 y top_p 0,95 (segun `generation_config.json`), plantilla ChatML con tokens de parada `<|im_end|>` e `<|im_start|>`, tamano del repo 24,7 GB, 1.704 descargas.

## Arquitectura y entrenamiento

El modelo base es un transformer causal decoder-only de la familia Olmo 3 de AI2, identificado en los metadatos como `Olmo3ForCausalLM`, con 7,30B de parametros densos. El linaje es allenai/Olmo-3-7B-Instruct-DPO, seguido de un ajuste "heretic" (tecnicas de abliteration o decensored) realizado por yadavkapil7155 que reduce significativamente las negativas del modelo. Los datos de entrenamiento del ajuste heretic declarados son allenai/Dolci-Instruct-RL-7B; no se detalla el numero de tokens, la composicion completa del dataset ni si se emplearon tecnicas de RL posteriores.

La cuantizacion la realiza ggufvault con llama.cpp mediante K-Quants estaticos. El corpus de calibracion es `bartowski_v6` (GGUFVault v6 Hybrid), compuesto por `Bartowski calibration_datav5.txt`, `teknium/OpenHermes-2.5`, `openai/gsm8k` e `iamtarun/python_code_instructions_18k_alpaca`, una mezcla estratificada de chat multi-turno, tool calling, razonamiento matematico y codigo. El repo hermano i1-GGUF ofrece cuantizaciones iMatrix (IQ4_NL, IQ4_XS, IQ3_M, etc.). No se mencionan innovaciones como decodificacion especulativa o atencion lineal.

## Capacidades

- Generacion de texto conversacional en ingles con plantilla ChatML y contexto de hasta 65.536 tokens.
- Razonamiento matematico y logico: el modelo original alcanza 87,3 en MATH, 44,3 en AIME 2024 y 71,2 en BigBenchHard (version Instruct 7B).
- Generacion de codigo: 77,2 en HumanEvalPlus y 60,2 en MBPP+ en el modelo original.
- Seguimiento de instrucciones: 85,6 en IFEval y 32,3 en IFBench.
- Soporte de tool calling y uso de herramientas: 49,8 en BFCL y 79,3 en SimpleQA (segun la tabla del modelo original).
- Comportamiento "uncensored": reduccion de negativas (39/100 frente a 98/100 del original), pensado para tareas donde el filtrado excesivo es un problema.
- Capacidad multilingue limitada: el modelo solo declara ingles.
- No se declaran capacidades de vision, audio ni modo de razonamiento explicito.

## Casos de uso

- Asistente conversacional local en ingles: con 65.536 tokens de contexto, puede mantener hilos largos en aplicaciones de escritorio o servidor con Ollama o LM Studio, sin depender de API externa.
- Generacion de codigo en entornos sin conexion: las cuantizaciones Q5_K_M y Q4_K_M caben en GPU de consumo y permiten completar y revisar codigo en IDE integrado via llama.cpp.
- Procesamiento de documentos largos: resumen y preguntas y respuestas sobre contratos, informes o articulos de hasta 64K tokens con una sola pasada.
- Investigacion sobre alineacion y seguridad: al estar abliterated, sirve como referencia para estudiar el efecto de eliminar mecanismos de rechazo (KL 0,1749, negativas de 98/100 a 39/100).
- Prototipado de agentes con tool calling: el formato ChatML con `--jinja` permite conectar funciones y herramientas en flujos multi-paso, aunque el rendimiento en BFCL (49,8) es inferior a Qwen 3 8B.
- Redaccion creativa sin restricciones de filtrado: escritura de ficcion o guiones donde el modelo original rechazaria peticiones por contenido sensible, con la advertencia de revision humana.
- Evaluacion comparativa de cuantizaciones: el repo ofrece Q8_0 a Q4_K_M para medir perdida de calidad frente al modelo transformers original en tareas de chat y matemáticas.

## Benchmarks y rendimiento

Las cifras corresponden al modelo base (yadavkapil7155/Olmo-3-7B-Instruct-heretic y allenai/Olmo-3-7B-Instruct), no a las cuantizaciones GGUF, que no tienen resultados propios publicados.

Referencia de abliteration:

| Metrica | Este modelo | Original (allenai/Olmo-3-7B-Instruct) |
|---|---|---|
| Divergencia KL | 0,1749 | 0 (por definicion) |
| Negativas | 39/100 | 98/100 |

Rendimiento por tarea (Olmo 3 Instruct 7B frente a alternativas):

| Tarea | Benchmark | Olmo 3 Instruct 7B | Qwen 3 8B (sin razonamiento) | Qwen 2.5 7B | Olmo 2 7B Instruct |
|---|---|---|---|---|---|
| Matematicas | MATH | 87,3 | 82,3 | 71,0 | 30,1 |
| Matematicas | AIME 2024 | 44,3 | 26,2 | 11,3 | 1,3 |
| Razonamiento | BigBenchHard | 71,2 | 73,7 | 68,8 | 43,8 |
| Razonamiento | ZebraLogic | 32,9 | 25,4 | 10,7 | 5,3 |
| Codigo | HumanEvalPlus | 77,2 | 79,8 | 74,9 | 25,8 |
| Codigo | MBPP+ | 60,2 | 64,4 | 62,6 | 40,7 |
| Codigo | LiveCodeBench v3 | 29,5 | 53,2 | 34,5 | 7,2 |
| Instrucciones | IFEval | 85,6 | 86,3 | 73,4 | 72,2 |
| Conocimiento | MMLU | 69,1 | 80,4 | 77,2 | 61,6 |
| QA | GPQA | 40,4 | 44,6 | 35,6 | 31,3 |
| Chat | AlpacaEval 2 LC | 40,9 | 49,8 | 23,0 | 18,3 |
| Tool use | BFCL | 49,8 | 60,2 | 55,8 | no disponible |
| Seguridad | Safety | 87,3 | 78,0 | 73,4 | 93,1 |

## Requisitos de hardware

- VRAM estimada para inferencia (7,30B): aproximadamente 8,7 GB en Q8_0, 6,4 GB en Q6_K, 5,4 GB en Q5_K_M y 4,6 GB en Q4_K_M, sumando margen para la cache KV segun longitud de contexto.
- GPU recomendadas: A100 40/80 GB o H100 para servicio de alto throughput y contexto completo de 64K; RTX 4090 (24 GB) para Q8_0 con contexto largo; RTX 3090 (24 GB) equivalente.
- GPU de consumo: cabe en RTX 4060 Ti 16 GB, RTX 4070 12 GB (Q4_K_M/Q5_K_M), e incluso en GPU de 8 GB con Q4_K_M y contexto moderado.
- Opciones de despliegue: llama.cpp, Ollama, LM Studio, Jan, Open WebUI; el repo esta marcado como compatible con endpoints y con `--jinja` para la plantilla ChatML.
- Latencia y throughput: no disponible; no se han publicado mediciones especificas para estas cuantizaciones.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Licencia | Idiomas | Notas |
|---|---|---|---|---|---|
| Olmo-3-7B-Instruct-heretic-GGUF (este) | 7,30B | 65.536 | Apache 2.0 | en | Abliterated, GGUF Q8_0-Q4_K_M |
| allenai/Olmo-3-7B-Instruct-DPO | 7,30B | 65.536 | Apache 2.0 | en | Original con filtros de seguridad; MATH 79,6, BFCL 49,6 |
| Qwen 3 8B (sin razonamiento) | ~8B | no disponible | no disponible | multilingue | MMLU 80,4, LiveCodeBench 53,2, BFCL 60,2 |
| Qwen 2.5 7B | ~7B | no disponible | no disponible | multilingue | MMLU 77,2, MATH 71,0, sin datos de tool use |
| Granite 3.3 8B Instruct | ~8B | no disponible | no disponible | no disponible | MATH 67,3, HumanEvalPlus 64,0 |

## Limitaciones y advertencias

- Modelo "uncensored"/abliterated: es probable que genere contenido que el original rechazaria; conviene aplicar filtros y revision humana en cualquier despliegue publico.
- Solo soporta ingles; el rendimiento en castellano no esta evaluado y previsiblemente sera inferior.
- Riesgo de alucinacion moderado-alto: MMLU 69,1 y PopQA 14,1 son inferiores a Qwen 3 8B (80,4 y 20,4), y AlpacaEval 2 LC de 40,9 queda por debajo de 49,8.
- Las cifras de benchmarks provienen del modelo base, no de estas cuantizaciones; la perdida de precision de Q4_K_M y Q5_K_M no esta cuantificada.
- La divergencia KL de 0,1749 frente al original indica cambios de distribucion no triviales introducidos por la abliteration.
- El repositorio ocupa 24,7 GB y las descargas (1.704) son bajas; la comunidad y el soporte son limitados.
- Licencia Apache 2.0: uso comercial permitido, pero la responsabilidad sobre el contenido generado recae en el desplegador.
- No se han publicado resultados de benchmarks propios de las cuantizaciones en la informacion disponible.

## Enlaces

- Repositorio GGUF: https://huggingface.co/ggufvault/Olmo-3-7B-Instruct-heretic-GGUF
- Modelo base heretic: https://huggingface.co/yadavkapil7155/Olmo-3-7B-Instruct-heretic
- Linaje upstream: https://huggingface.co/allenai/Olmo-3-7B-Instruct-DPO
- Original AI2: https://huggingface.co/allenai/Olmo-3-7B-Instruct
- Cuantizaciones iMatrix: https://huggingface.co/ggufvault/Olmo-3-7B-Instruct-heretic-i1-GGUF
- Dataset de ajuste: https://huggingface.co/datasets/allenai/Dolci-Instruct-RL-7B
- Perfil del cuantizador: https://huggingface.co/ggufvault
- llama.cpp: https://github.com/ggml-org/llama.cpp
- Activos de marca: https://huggingface.co/datasets/ggufvault/brand-assets/resolve/main/ggufvault_logo.png
