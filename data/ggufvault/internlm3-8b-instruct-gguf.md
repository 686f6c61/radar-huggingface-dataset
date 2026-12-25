# ggufvault/internlm3-8b-instruct-GGUF

## Resumen

`ggufvault/internlm3-8b-instruct-GGUF` es una coleccion de pesos cuantizados en formato GGUF del modelo `internlm/internlm3-8b-instruct`, un modelo causal de 8,80 mil millones de parametros desarrollado por InternLM (OpenGVLab/Shanghai AI Laboratory) y redistribuido en cuantizaciones estaticas K-Quant por el usuario ggufvault. El repositorio resuelve el problema de desplegar el modelo base en hardware de consumo o en entornos sin GPU de gran memoria, ofreciendo ficheros listos para llama.cpp, Ollama, LM Studio, Jan y Open WebUI.

La relevancia practica de esta publicacion radica en que mantiene la ventana de contexto de 32.768 tokens del modelo original y su plantilla ChatML, con cuatro niveles de cuantizacion (Q8_0, Q6_K, Q5_K_M y Q4_K_M) calibrados sobre un corpus hibrido que combina chat multi-turno, llamada a funciones, razonamiento encadenado y codigo. La licencia Apache 2.0 del modelo base permite uso comercial sin restricciones adicionales.

El modelo esta orientado a generacion de texto conversacional e instrucciones, con resultados destacados en el modelo base en CMMLU, MATH-500, IFEval y AlpacaEval 2.0 frente a alternativas de tamano similar como Qwen2.5-7B-Instruct y Llama3.1-8B-Instruct.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | InternLM3ForCausalLM (transformer causal decoder-only) |
| Parametros totales | 8.804.241.408 (8,80B) |
| Parametros activos | No aplica (no es MoE) |
| Longitud de contexto | 32.768 tokens |
| Tipos de cuantizacion | Q8_0, Q6_K, Q5_K_M, Q4_K_M (K-Quants estaticos); versiones iMatrix IQ4_NL, IQ4_XS, IQ3_M en repositorio separado |
| Idiomas soportados | No disponible en los metadatos del repositorio; el modelo base muestra rendimiento alto en CMMLU (chino) y MMLU (ingles) |
| Licencia | apache-2.0 |
| Formato de pesos | GGUF (generados con llama.cpp) |

Otros datos del repositorio: tamano total del repo de 29,2 GB, pipeline `text-generation`, libreria declarada `transformers`, plantilla de chat ChatML (211 caracteres, compatible con `--jinja`), tokens de parada `<|im_end|>` y `<|im_start|>`.

## Arquitectura y entrenamiento

El modelo base es un transformer causal decoder-only de 8,80B parametros de la familia InternLM3, con una ventana de contexto maxima de 32.768 tokens y plantilla conversacional ChatML. El repositorio aqui descrito no reentrena ni modifica la arquitectura: aplica una conversion estatica K-Quant mediante llama.cpp sobre los pesos originales de `internlm/internlm3-8b-instruct`, generando cuatro variantes de precision decreciente (Q8_0, Q6_K, Q5_K_M y Q4_K_M).

La calibracion de las cuantizaciones utiliza el corpus `bartowski_v6`, descrito por el autor como GGUFVault v6 Hybrid, compuesto por `Bartowski calibration_datav5.txt`, `teknium/OpenHermes-2.5`, `openai/gsm8k` e `iamtarun/python_code_instructions_18k_alpaca`. El objetivo declarado es una mezcla estratificada multidominio de chat multi-turno, function/tool calling, matematicas con cadena de razonamiento y fragmentos de codigo, de modo que las perdidas introducidas por la cuantizacion se distribuyan de forma equilibrada entre esas tareas. No se dispone de detalles sobre el dataset de preentrenamiento, el numero de tokens, ni sobre fases de RLHF o DPO del modelo base en la informacion proporcionada.

## Capacidades

- Generacion de texto conversacional multi-turno con plantilla ChatML.
- Seguimiento de instrucciones, con 79,3 en IFEval (Prompt-Strict) en el modelo base.
- Razonamiento y matematicas: MATH-500 con 83,0 y AIME2024 con 20,0 en el modelo base.
- Generacion de codigo: HumanEval 82,3 Pass@1 y LiveCodeBench 17,8 Pass@1.
- Conocimiento general y multilingue, con CMMLU de 83,1 y MMLU de 76,6 en el modelo base.
- Manejo de contexto largo: ventana de 32.768 tokens y RULER de 87,9 en el promedio 4-128K del modelo base.
- Calidad conversacional medida con AlpacaEval 2.0 (51,1 LC WinRate), WildBench (33,1) y MT-Bench-101 (8,59).
- Soporte de function/tool calling: el autor incluye llamada a funciones en el corpus de calibracion, aunque la model card no detalla el formato exacto de invocacion.
- Compatible con `--jinja` en llama.cpp, lo que habilita el renderizado de plantillas y el uso de herramientas en runtimes compatibles.
- No se declaran capacidades de vision, audio ni modo de razonamiento explicito (thinking mode).

## Casos de uso

- Asistente conversacional local en estacion de trabajo: con Q4_K_M o Q5_K_M el modelo cabe en una GPU de consumo de 8-12 GB y ofrece respuestas de calidad comparable al modelo base en tareas de chat, manteniendo 32K tokens de contexto para conversaciones largas.
- Atencion al cliente automatizada: la ventana de 32.768 tokens permite arrastrar historial de varias interacciones y documentacion de producto; el modelo base obtiene 83,1 en DROP y 91,2 en HellaSwag, lo que ayuda en preguntas sobre contexto narrativo.
- Generacion de codigo en pipelines de desarrollo: HumanEval de 82,3 sobre el modelo base y calibracion que incluye `python_code_instructions_18k_alpaca` permiten usar el modelo como asistente de autocompletado o generacion de funciones en entornos sin salida a la nube.
- Razonamiento matematico asistido: MATH-500 de 83,0 y AIME2024 de 20,0 en el base lo hacen util para tutoria o resolucion paso a paso; el corpus de calibracion incluye `openai/gsm8k` para preservar precision en esta tarea.
- Despliegue en portatil o edge con Ollama o LM Studio: los GGUF Q4_K_M y Q5_K_M se cargan directamente en Ollama, llama.cpp o LM Studio sin conversion adicional, lo que simplifica prototipos y demos sin infraestructura GPU dedicada.
- Evaluacion comparativa en investigacion: al ofrecer cuatro precisiones del mismo modelo, permite medir la degradacion por cuantizacion en tareas como IFEval, CMMLU o generacion de codigo y estudiar el compromiso memoria-calidad.
- Integracion en herramientas con function calling: la plantilla ChatML con soporte `--jinja` y la calibracion orientada a tool calling facilitan conectar el modelo a agentes que invocan APIs locales mediante llama.cpp server.

## Benchmarks y rendimiento

Los datos siguientes corresponden al modelo base `internlm/internlm3-8b-instruct` antes de la cuantizacion, tal como los reproduce la model card del repositorio GGUF. No se han publicado resultados de benchmarks especificos de las versiones cuantizadas en la informacion disponible.

| Categoria | Benchmark | InternLM3-8B-Instruct | Qwen2.5-7B-Instruct | Llama3.1-8B-Instruct | GPT-4o-mini (cerrado) |
|---|---|---|---|---|---|
| General | CMMLU (0-shot) | 83,1 | 75,8 | 53,9 | 66,0 |
| General | MMLU (0-shot) | 76,6 | 76,8 | 71,8 | 82,7 |
| General | MMLU-Pro (0-shot) | 57,6 | 56,2 | 48,1 | 64,1 |
| Razonamiento | GPQA-Diamond (0-shot) | 37,4 | 33,3 | 24,2 | 42,9 |
| Razonamiento | DROP (0-shot) | 83,1 | 80,4 | 81,6 | 85,2 |
| Razonamiento | HellaSwag (10-shot) | 91,2 | 85,3 | 76,7 | 89,5 |
| Razonamiento | KOR-Bench (0-shot) | 56,4 | 44,6 | 47,7 | 58,2 |
| Matematicas | MATH-500 (0-shot) | 83,0* | 72,4 | 48,4 | 74,0 |
| Matematicas | AIME2024 (0-shot) | 20,0* | 16,7 | 6,7 | 13,3 |
| Codigo | LiveCodeBench (2407-2409 Pass@1) | 17,8 | 16,8 | 12,9 | 21,8 |
| Codigo | HumanEval (Pass@1) | 82,3 | 85,4 | 72,0 | 86,6 |
| Instrucciones | IFEval (Prompt-Strict) | 79,3 | 71,7 | 75,2 | 79,7 |
| Contexto largo | RULER (promedio 4-128K) | 87,9 | 81,4 | 88,5 | 90,7 |
| Chat | AlpacaEval 2.0 (LC WinRate) | 51,1 | 30,3 | 25,0 | 50,7 |
| Chat | WildBench (Raw Score) | 33,1 | 23,3 | 1,5 | 40,3 |
| Chat | MT-Bench-101 (escala 1-10) | 8,59 | 8,49 | 8,37 | 8,87 |

El asterisco en MATH-500 y AIME2024 aparece en la model card original sin explicacion en la informacion proporcionada; probablemente indica una configuracion especial de evaluacion, pero no se detalla.

## Requisitos de hardware

- VRAM estimada para inferencia, segun variante: Q8_0 en torno a 9-10 GB, Q6_K en torno a 7-8 GB, Q5_K_M en torno a 6-7 GB y Q4_K_M en torno a 5-6 GB, considerando pesos mas overhead de contexto y KV cache.
- GPU recomendadas para servicio de produccion: A100 40GB, H100 o L40S si se necesita concurrencia alta y contextos cercanos a 32K; una RTX 4090 de 24 GB permite Q8_0 con contextos amplios y buen throughput.
- GPU de consumo: una RTX 3090, 4080 o 4090 ejecuta todas las variantes; con 12 GB cabe Q5_K_M o Q6_K en contextos moderados; con 8 GB conviene Q4_K_M y contextos reducidos.
- CPU y memoria del sistema: llama.cpp permite ejecucion hibrida CPU-GPU; una maquina con 16 GB de RAM puede sostener Q4_K_M en CPU con velocidad reducida.
- Opciones de despliegue: llama.cpp (runtime de referencia de estos GGUF), Ollama, LM Studio, Jan, Open WebUI y llama.cpp server con `--jinja` para plantillas. vLLM y TGI se usan habitualmente con safetensors del modelo base, no con estos GGUF.
- Latencia y throughput: no se han publicado mediciones especificas en la informacion disponible. Como referencia cualitativa, Q4_K_M es la variante mas rapida y de menor memoria; Q8_0 conserva la mayor precision al coste de mas VRAM y menor velocidad.

## Comparativa con modelos similares

| Aspecto | InternLM3-8B-Instruct (y su GGUF) | Qwen2.5-7B-Instruct | Llama3.1-8B-Instruct |
|---|---|---|---|
| Parametros | 8,80B | 7,62B (aproximado en la familia Qwen2.5-7B) | 8,03B (familia Llama 3.1 8B) |
| Contexto | 32.768 tokens | No disponible en la informacion proporcionada | No disponible en la informacion proporcionada |
| CMMLU | 83,1 | 75,8 | 53,9 |
| MMLU | 76,6 | 76,8 | 71,8 |
| MATH-500 | 83,0 | 72,4 | 48,4 |
| HumanEval | 82,3 | 85,4 | 72,0 |
| AlpacaEval 2.0 | 51,1 | 30,3 | 25,0 |
| Licencia | Apache 2.0 | Licencia de la familia Qwen2.5 (no detallada aqui) | Licencia de la familia Llama 3.1 (no detallada aqui) |
| Disponibilidad en GGUF | Q8_0, Q6_K, Q5_K_M, Q4_K_M (este repo) | No disponible en la informacion proporcionada | No disponible en la informacion proporcionada |

La ventaja principal de esta publicacion frente a los modelos de la competencia es la disponibilidad inmediata en cuatro cuantizaciones GGUF calibradas con un corpus que cubre chat, herramientas, matematicas y codigo. El modelo base destaca en CMMLU, MATH-500 y calidad conversacional; cede frente a Qwen2.5-7B-Instruct en HumanEval y frente a Llama3.1-8B-Instruct en contextos largos segun RULER.

## Limitaciones y advertencias

- Sesgos conocidos: no se documentan analisis especificos de sesgo en la informacion proporcionada; como todo modelo entrenado mayoritariamente con corpus en chino e ingles, puede reflejar sesgos presentes en esos datos y no se ha evaluado su comportamiento en castellano.
- Riesgo de alucinacion: el modelo base obtiene 37,4 en GPQA-Diamond y 20,0 en AIME2024, cifras que indican margen de error relevante en razonamiento complejo; en produccion conviene verificar salidas factuales y matematicas.
- Cobertura idiomatica: los idiomas soportados figuran como no disponibles en los metadatos. Los benchmarks del base son en ingles y chino (CMMLU), sin evaluacion reportada para espanol; el rendimiento en castellano puede ser inferior.
- Degradacion por cuantizacion: no hay benchmarks publicados de las variantes Q8_0, Q6_K, Q5_K_M y Q4_K_M; en tareas sensibles como codigo o matematicas conviene usar Q6_K o Q8_0 y validar en el caso de uso concreto.
- Contexto largo: la ventana nominal es de 32.768 tokens, pero RULER promedio del base es 87,9 frente a 88,5 de Llama3.1-8B; no debe asumirse equivalencia con modelos que soportan 128K.
- Plantilla y tokens especiales: la ejecucion requiere ChatML con tokens `<|im_start|>` y `<|im_end|>`; en runtimes sin soporte Jinja hay que fijar manualmente la plantilla para evitar degradacion.
- Licencia: Apache 2.0 heredada del modelo base; no se declaran restricciones adicionales en este repositorio, pero conviene revisar la licencia del autor original antes de redistribuir pesos modificados.
- Mantenimiento: el repositorio pertenece a un tercero (ggufvault) y no al autor del modelo; actualizaciones de llama.cpp o del modelo base pueden no reflejarse en estas cuantizaciones.

## Enlaces

- Repositorio GGUF: https://huggingface.co/ggufvault/internlm3-8b-instruct-GGUF
- Modelo base: https://huggingface.co/internlm/internlm3-8b-instruct
- Repositorio de cuantizaciones iMatrix (IQ4_NL, IQ4_XS, IQ3_M, etc.): https://huggingface.co/ggufvault/internlm3-8b-instruct-i1-GGUF
- Perfil del publicador: https://huggingface.co/ggufvault
- llama.cpp: https://github.com/ggml-org/llama.cpp
