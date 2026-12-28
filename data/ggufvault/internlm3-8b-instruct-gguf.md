# ggufvault/internlm3-8b-instruct-GGUF

## Resumen

internlm3-8b-instruct-GGUF es la version cuantizada en formato GGUF del modelo conversacional internlm3-8b-instruct, publicada por el usuario ggufvault. El modelo base lo desarrolla el laboratorio InternLM (OpenGVLab/Shanghai AI Laboratory) y esta packageado aqui en cuatro variantes estaticas K-Quant (Q8_0, Q6_K, Q5_K_M y Q4_K_M) generadas con llama.cpp para su despliegue local en Ollama, llama.cpp, LM Studio, Jan y Open WebUI.

Con 8,80 mil millones de parametros y una ventana de contexto maxima de 32.768 tokens, el modelo cubre el rango de LLM compactos de gama media-alta para tareas conversacionales, razonamiento, matematicas y generacion de codigo. En el benchmark de referencia del autor del modelo base destaca en tareas en chino (CMMLU 83,1), matematicas (MATH-500 83,0) e instrucciones (IFEval 79,3), superando a Qwen2.5-7B-Instruct y Llama3.1-8B-Instruct en varias categorias.

La relevancia de esta ficha es practica: permite desplegar un modelo de 8,8B en hardware de consumo mediante cuantizacion 4-8 bits, con licencia Apache 2.0 que habilita uso comercial sin restricciones de redistribucion, aunque con los riesgos habituales de las cuantizaciones y de una model card de tercero con pocos detalles de entrenamiento.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | InternLM3ForCausalLM (transformer decoder-only) |
| Parametros totales | 8.804.241.408 (8,80 B) |
| Parametros activos | no aplica (no es MoE) |
| Longitud de contexto | 32.768 tokens |
| Tipos de cuantizacion | Q8_0, Q6_K, Q5_K_M, Q4_K_M (static K-Quants con llama.cpp) |
| Idiomas soportados | no disponibles en la metadata (el modelo base esta orientado a chino e ingles segun benchmarks) |
| Licencia | Apache 2.0 |
| Formato de pesos | GGUF (ademas del repo base en safetensors) |

## Arquitectura y entrenamiento

El modelo es un transformer decoder-only de tipo causal LM con la implementacion `InternLM3ForCausalLM`, de 8,8 mil millones de parametros y ventana de contexto de 32K tokens. La model card no detalla el numero de capas, dimensiones de atencion ni si emplea mecanismos como atencion lineal o decodificacion especulativa; esa informacion figura en la model card del modelo base, no en esta.

El repositorio es una cuantizacion estatica K-Quant producida con llama.cpp, sin reentrenamiento de los pesos. Para la calibracion se empleo un corpus hibrido llamado `bartowski_v6` (GGUFVault v6 Hybrid), compuesto por `Bartowski calibration_datav5.txt`, `teknium/OpenHermes-2.5`, `openai/gsm8k` e `iamtarun/python_code_instructions_18k_alpaca`, es decir, mezcla estratificada de chat multi-turno, tool calling, razonamiento matematico tipo chain-of-thought y codigo. No se documentan datos sobre el entrenamiento original del modelo base (numero de tokens, composicion del dataset, RLHF/DPO) en la informacion disponible. Existe una variante paralela con cuantizaciones ponderadas iMatrix (`IQ4_NL`, `IQ4_XS`, `IQ3_M`) en `ggufvault/internlm3-8b-instruct-i1-GGUF`.

## Capacidades

- Generacion de texto conversacional multi-turno con plantilla ChatML (`<|im_start|>` / `<|im_end|>`), compatible con `--jinja`.
- Razonamiento general, matematicas (MATH-500, AIME2024, GPQA-Diamond) y comprension lectora (DROP, HellaSwag).
- Generacion de codigo (HumanEval 82,3 Pass@1, LiveCodeBench 17,8 Pass@1).
- Seguimiento de instrucciones estricto (IFEval 79,3 Prompt-Strict).
- Capacidad multilingue marcada por los benchmarks del modelo base: fuerte rendimiento en chino (CMMLU 83,1) e ingles (MMLU 76,6).
- Conversacion de calidad segun AlpacaEval 2.0 (51,1 LC WinRate), WildBench (33,1) y MT-Bench-101 (8,59).
- No se documentan en la informacion disponible capacidades de vision, audio ni modo "thinking" explicito; el modelo es exclusivamente texto.

## Casos de uso

- Asistente local de atencion al cliente: con 32K de contexto y plantilla ChatML, el modelo puede gestionar sesiones multi-turno prolongadas sobre documentacion de producto sin salir de la maquina del usuario, reduciendo costes y riesgo de fuga de datos.
- Generador de codigo en editor o IDE local: la cuantizacion Q4_K_M cabe en una GPU de consumo y produce codigo utilizable (HumanEval 82,3 Pass@1) para autocompletado y explicacion de funciones en entornos offline.
- Tutor de matematicas: MATH-500 83,0 y AIME2024 20,0 lo hacen adecuado para explicar paso a paso problemas de secundaria y primeros cursos universitarios en un chatbot de escritorio.
- Chatbot bilingue chino-ingles: el fuerte CMMLU (83,1) permite asistencia en idioma chino donde la mayoria de LLM de 8B rinden peor, con calidad aceptable en ingles.
- Generacion de documentacion tecnica y resumenes de codigo: el modelo sintetiza fragmentos de codigo y documentacion en batch aprovechando la ventana de 32K para leer modulos completos.
- Prototipado de pipelines de agentes en local: pese a no documentarse tool calling explicito, la combinacion de ChatML y calidad de instrucciones (IFEval 79,3) permite integrarlo como backend en frameworks tipo LangChain/Open WebUI con prompts estructurados a mano.
- Servidor de inferencia pequeno en Raspberry Pi o portatil: las variantes Q5_K_M y Q4_K_M via llama.cpp u Ollama permiten desplegar el modelo en CPU o GPU integrada sin cuentas en la nube.

## Benchmarks y rendimiento

Los resultados son los del modelo base `internlm/internlm3-8b-instruct` antes de cuantizar, copiados de su model card. Las cifras con asterisco (*) indican configuraciones especificas senaladas por el autor del modelo base.

| Categoria | Benchmark | InternLM3-8B-Instruct | Qwen2.5-7B-Instruct | Llama3.1-8B-Instruct | GPT-4o-mini |
|---|---|---|---|---|---|
| General | CMMLU (0-shot) | **83,1** | 75,8 | 53,9 | 66,0 |
| General | MMLU (0-shot) | 76,6 | **76,8** | 71,8 | 82,7 |
| General | MMLU-Pro (0-shot) | **57,6** | 56,2 | 48,1 | 64,1 |
| Razonamiento | GPQA-Diamond (0-shot) | **37,4** | 33,3 | 24,2 | 42,9 |
| Razonamiento | DROP (0-shot) | **83,1** | 80,4 | 81,6 | 85,2 |
| Razonamiento | HellaSwag (10-shot) | **91,2** | 85,3 | 76,7 | 89,5 |
| Razonamiento | KOR-Bench (0-shot) | **56,4** | 44,6 | 47,7 | 58,2 |
| Matemáticas | MATH-500 (0-shot) | **83,0*** | 72,4 | 48,4 | 74,0 |
| Matemáticas | AIME2024 (0-shot) | **20,0*** | 16,7 | 6,7 | 13,3 |
| Código | LiveCodeBench (Pass@1) | **17,8** | 16,8 | 12,9 | 21,8 |
| Código | HumanEval (Pass@1) | 82,3 | **85,4** | 72,0 | 86,6 |
| Instrucciones | IFEval (Prompt-Strict) | **79,3** | 71,7 | 75,2 | 79,7 |
| Contexto largo | RULER (4-128K media) | 87,9 | 81,4 | **88,5** | 90,7 |
| Chat | AlpacaEval 2.0 (LC WinRate) | **51,1** | 30,3 | 25,0 | 50,7 |
| Chat | WildBench (Raw Score) | **33,1** | 23,3 | 1,5 | 40,3 |
| Chat | MT-Bench-101 (1-10) | **8,59** | 8,49 | 8,37 | 8,87 |

No se han publicado benchmarks especificos de las cuatro cuantizaciones GGUF ni mediciones de degradacion por cuantizacion en la informacion disponible. Las cifras anteriores corresponden al modelo base sin cuantizar.

## Requisitos de hardware

- VRAM estimada por cuantizacion (size del repo completo 29,2 GB, repartido entre variantes):
  - Q8_0: aproximadamente 8,8-9,4 GB de pesos, mas overhead de atencion y KV cache (en torno a 1,5-3 GB extra con 32K de contexto).
  - Q6_K: aproximadamente 6,5-7 GB de pesos.
  - Q5_K_M: aproximadamente 5,5-5,9 GB de pesos.
  - Q4_K_M: aproximadamente 4,8-5,1 GB de pesos, la opcion mas popular para GPUs de 8 GB.
- GPU recomendadas: A100 40GB, H100, RTX 4090 (24 GB) y RTX 4080 para contexto completo comodo; las cuantizaciones Q4_K_M y Q5_K_M caben en GPUs de consumo con 8 GB (RTX 3060, RTX 4060, RTX 4070) si se limita el contexto.
- Tambien cabe en GPUs integradas y CPU con suficiente RAM: Q4_K_M corre en portatiles con 8-16 GB de RAM a velocidad de decodificacion reducida.
- Opciones de despliegue: llama.cpp, Ollama, LM Studio, Jan, Open WebUI (plantilla ChatML `--jinja`), y servidores GGUF compatibles. No se documenta despliegue con vLLM ni TGI para esta variante GGUF.
- Latencia y throughput estimados: no disponibles en la informacion proporcionada. Como referencia general de un 8B Q4_K_M en llama.cpp, se esperan decenas de tokens por segundo en GPU de consumo, pero no hay medida oficial publicada.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Licencia | Formato GGUF | Comentario |
|---|---|---|---|---|---|
| internlm3-8b-instruct (esta ficha) | 8,80 B | 32K | Apache 2.0 | Q8_0 / Q6_K / Q5_K_M / Q4_K_M | Fuerte en chino, matematicas e instrucciones; buenas cifras en AlpacaEval y MATCH-500 |
| Qwen2.5-7B-Instruct | 7 B aprox. | 128K segun su model card | Apache 2.0 | Si, ampliamente disponible | Mejor HumanEval (85,4) y MMLU (76,8); referencia habitual para 7-8B |
| Llama3.1-8B-Instruct | 8 B aprox. | 128K | Llama 3.1 Community License (uso comercial con restricciones) | Si | Mejor RULER (88,5) en la tabla, pero peor en chat y matematicas segun los datos del base model |
| Llama3.1-8B-Instruct | 8 B aprox. | 128K | Llama 3.1 Community License | Si | Alternativa popular en despliegues locales; calidad conversacional inferior segun AlpacaEval (25,0) |

Nota: los datos de Qwen2.5-7B y Llama3.1-8B provienen de la tabla del modelo base; su disponibilidad GGUF concreta depende del ecosistema habitual (bartowski, TheBloke, etc.) y no se ha verificado en esta ficha.

## Limitaciones y advertencias

- La cuantizacion Q4_K_M y Q5_K_M degrada la calidad respecto al modelo base en prompts delicados (matematicas, codigo de baja frecuencia); las cifras de la tabla son del modelo sin cuantizar.
- Riesgo de alucinacion inherente a un modelo de 8B: no hay datos publicados sobre tasas de alucinacion en produccion.
- Ventana de 32K frente a los 128K de Qwen2.5-7B y Llama3.1-8B: si la aplicacion exige contexto largo, esta ficha queda por detras.
- La model card del repositorio GGUF no detalla idiomas oficialmente soportados; el sesgo hacia chino e ingles se infiere de los benchmarks, en detrimento del espanol y otras lenguas.
- Licencia Apache 2.0 permite uso comercial, redistribucion y modificacion sin obligaciones de atribucion adicionales mas alla del aviso de licencia. No obstante, es una cuantizacion de tercero: la continuidad del mantenimiento depende de ggufvault, no del equipo InternLM.
- El repositorio tiene 0 likes y unas 2.405 descargas en la fecha de consulta (2026-12-28), por lo que no existe aun validacion comunitaria amplia.
- El modelo base tiene `custom_code` como requisito de dependencia en transformers; para uso GGUF con llama.cpp este requisito no afecta.
- No se documentan capacidades de tool calling ni de agentes, aunque la plantilla ChatML permite implementar prompt-side function calling manual; la ausencia de datos oficiales limita los casos de uso agenticos productivos.

## Enlaces

- Repositorio GGUF: https://huggingface.co/ggufvault/internlm3-8b-instruct-GGUF
- Modelo base: https://huggingface.co/internlm/internlm3-8b-instruct
- Cuantizaciones ponderadas iMatrix (IQ): https://huggingface.co/ggufvault/internlm3-8b-instruct-i1-GGUF
- Perfil del autor de la cuantizacion: https://huggingface.co/ggufvault
- logos y assets del autor: https://huggingface.co/datasets/ggufvault/brand-assets
- llama.cpp: https://github.com/ggml-org/llama.cpp
- Benchmarks y graficas del modelo base (recursos citados en la model card): https://github.com/InternLM/InternLM
