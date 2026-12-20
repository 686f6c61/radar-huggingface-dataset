# ggufvault/sakthai-context-3b-merged-v2-i1-GGUF

## Resumen

`sakthai-context-3b-merged-v2-i1-GGUF` es un repositorio de cuantizaciones GGUF publicadas por ggufvault sobre el modelo `Nanthasit/sakthai-context-3b-merged-v2`, un modelo de 3,09 mil millones de parametros con arquitectura `Qwen2ForCausalLM` y ventana de contexto de 32.768 tokens. La linea de ascendencia se remonta a `Qwen/Qwen2.5-3B-Instruct`, sobre el que se ha realizado un merge y ajuste orientado a tool calling y function calling, segun indican las etiquetas del repositorio.

El paquete ofrece cuantizaciones no lineales compactas (`IQ4_NL`, `IQ4_XS`, `IQ3_M`) generadas con llama.cpp e iMatrix, con proteccion de tensores de salida y embeddings en `Q8_0`. El objetivo es permitir el despliegue local en Ollama, llama.cpp, LM Studio, Jan y Open WebUI con un perfil de calibracion mixto (chat multi-turno, herramientas, codigo y razonamiento matematico). Es relevante para desarrolladores que necesitan un modelo de 3B con soporte de agentes y contexto largo en hardware de consumo.

El repositorio tiene 5,3 GB de tamano total y licencia Apache 2.0. No registra descargas ni likes en el momento de la consulta, y la model card no detalla el proceso de merge ni el entrenamiento del modelo base.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Qwen2ForCausalLM (transformer decoder-only) |
| Parametros totales | 3.085.938.688 (3,09B) |
| Parametros activos | no disponible (modelo denso, no MoE) |
| Longitud de contexto | 32.768 tokens |
| Tipos de cuantizacion | IQ4_NL, IQ4_XS, IQ3_M (iMatrix); Q8_0, Q6_K, Q5_K_M, Q4_K_M en repositorio separado |
| Idiomas soportados | en (ingles) |
| Licencia | apache-2.0 |
| Formato de pesos | GGUF (llama.cpp); plantilla ChatML embebida en `tokenizer.chat_template` |
| Modelo base | Nanthasit/sakthai-context-3b-merged-v2 |
| Linea de ascendencia | Qwen/Qwen2.5-3B-Instruct |
| Tamano del repositorio | 5,3 GB |
| Parametros de muestreo por defecto | temperature=0,7; top_p=0,8; top_k=20; repetition_penalty=1,05 |
| Tokens de parada | `<|im_end|>`, `<|im_start|>` |

## Arquitectura y entrenamiento

La arquitectura es un transformer decoder-only `Qwen2ForCausalLM`, denso, de 3,09B de parametros, con ventana de contexto de 32.768 tokens y plantilla de chat ChatML heredada del modelo base (2.506 caracteres, compatible con `--jinja`). El repositorio no documenta el numero de tokens de entrenamiento, la composicion del dataset ni si hubo fases de RLHF o DPO; esos datos corresponden al modelo base `Nanthasit/sakthai-context-3b-merged-v2` y no se detallan en la informacion disponible.

La cuantizacion se realiza con llama.cpp mediante iMatrix y un perfil de proteccion de tensores (`sota_protect`) con corpus de calibracion `bartowski_v6`, descrito como una mezcla hibrida de chat, herramientas, codigo y cadena de pensamiento. La composicion declarada incluye `Bartowski calibration_datav5.txt`, `teknium/OpenHermes-2.5`, `openai/gsm8k` e `iamtarun/python_code_instructions_18k_alpaca`. El modelo base incorpora etiquetas think para razonamiento, segun la model card, y soporta el formato de llamada a herramientas mediante bloques `<tool_call>` con nombre y argumentos en JSON.

## Capacidades

- Generacion de texto conversacional en ingles con plantilla ChatML.
- Razonamiento y resolucion de problemas matematicos (la calibracion incluye GSM8K y el modelo base reporta evaluaciones de cadena de pensamiento).
- Generacion de codigo (la calibracion incluye instrucciones de Python).
- Tool calling y function calling con salida JSON en etiquetas `<tool_call>`, con deteccion de herramientas irrelevantes.
- Soporte de agentes y razonamiento multi-paso mediante el bucle de herramientas del chat template.
- Modo de razonamiento con etiquetas think heredado del modelo base.
- Capacidad multilingue limitada: el repositorio declara unicamente ingles (`en`).
- No se declaran capacidades de vision, audio ni modalidades adicionales.

## Casos de uso

- Atencion al cliente automatizada: el modelo gestiona conversaciones multi-turno con hasta 32.768 tokens de contexto, suficiente para hilos largos con historial de cliente y documentos adjuntos.
- Agentes locales con function calling: las cuantizaciones IQ4 permiten ejecutar un bucle de agente (seleccion de herramienta, generacion de argumentos JSON, deteccion de irrelevancia) en una GPU de consumo, sin depender de API externa.
- Asistente de codigo integrado en IDE: la calibracion con instrucciones de Python y la ventana de 32K permiten autocompletado y explicacion de fragmentos de codigo en local.
- Enrutado de herramientas en pipelines RAG: el modelo puntua y selecciona herramientas o funciones relevantes antes de invocar un recuperador, con capacidad declarada de rechazar herramientas irrelevantes (100% en `irrelevance_no_tools` sobre el conjunto de evaluacion).
- Despliegue en estaciones de trabajo sin GPU dedicada: las variantes IQ4_NL e IQ4_XS caben en CPU con llama.cpp u Ollama, utiles para prototipado y pruebas de integracion.
- Automatizacion de tareas con Open WebUI o LM Studio: el formato GGUF y la plantilla ChatML embebida permiten cargar el modelo directamente en estas interfaces sin conversion adicional.
- Evaluacion comparativa de cuantizaciones: el repositorio ofrece IQ4_NL, IQ4_XS e IQ3_M sobre el mismo modelo base, lo que facilita medir el impacto de la cuantizacion en tareas de tool calling.

## Benchmarks y rendimiento

Los datos publicados en la model card corresponden al modelo base antes de la cuantizacion, ejecutados el 18-12-2026 en Kaggle Tesla T4 en float16. No se han publicado resultados de benchmarks especificos para las cuantizaciones IQ de este repositorio.

| Benchmark | Metrica | Tamano | Resultado |
|---|---|---|---|
| sakthai-bench-v2 | seleccion de herramientas, argumentos, irrelevancia (41 herramientas held-out) | 500 | 88,4% global |
| BFCL v3 | function calling externo (AST no-live + irrelevancia) | 1.240 | 93,4 / 70,4 |

Desglose de sakthai-bench-v2:

| Categoria | Seleccion | Argumentos |
|---|---|---|
| simple | 142/150 (94,7%) | 48/150 (32,0%) |
| parallel | 126/150 (84,0%) | 51/150 (34,0%) |
| irrelevance_tools | 124/150 (82,7%) | no aplica |
| irrelevance_no_tools | 50/50 (100,0%) | no aplica |
| held-out tools | 35/41 (85,4%) | no aplica |

El punto debil observable es la generacion de argumentos (32-34% de acierto en simple y parallel), mientras que la seleccion de herramienta y la deteccion de irrelevancia son solidas.

## Requisitos de hardware

- VRAM estimada para inferencia: aproximadamente 1,5-2,5 GB en IQ3_M e IQ4_XS/IQ4_NL (3,09B parametros a 3-4,5 bits por peso, mas overhead de contexto); las variantes Q5_K_M y Q6_K del repositorio hermano requieren del orden de 2,5-3,5 GB.
- GPU recomendadas: cualquier GPU con 4 GB o mas de VRAM para las cuantizaciones IQ4; RTX 3060, RTX 4060, RTX 4090, A100 y H100 son validas, aunque en A100/H100 el modelo queda infrautilizado.
- Cabe en GPU de consumo: si, en tarjetas con 4 GB o mas (GTX 1650 4GB, RTX 3050, RTX 4060, etc.) usando IQ4_NL o IQ4_XS. En IQ3_M puede ejecutarse incluso en CPU con llama.cpp.
- Opciones de despliegue: llama.cpp, Ollama, LM Studio, Jan, Open WebUI; el repositorio esta etiquetado como `endpoints_compatible` y usa plantilla ChatML compatible con `--jinja`.
- Latencia y throughput estimados: no disponibles en la informacion proporcionada.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Licencia | Disponibilidad | Notas |
|---|---|---|---|---|---|
| sakthai-context-3b-merged-v2 (i1-GGUF) | 3,09B | 32.768 | Apache 2.0 | GGUF (IQ4_NL, IQ4_XS, IQ3_M) | Orientado a tool calling; solo ingles; benchmark propio 88,4% |
| Qwen2.5-3B-Instruct | 3,09B | 32.768 | Apache 2.0 | safetensors, GGUF | Modelo upstream; soporte multilingue amplio; sin ajuste especifico de herramientas |
| Llama 3.2 3B Instruct | 3,2B | 128K | Llama 3.2 Community License | safetensors, GGUF | Contexto mayor; licencia con restricciones comerciales |
| Phi-3.5-mini-instruct | 3,8B | 128K | MIT | safetensors, GGUF | Mayor contexto y licencia permisiva; no especializado en tool calling |

La ventaja diferencial de este modelo frente al Qwen2.5-3B-Instruct original es el ajuste declarado para seleccion de herramientas y deteccion de irrelevancia; su desventaja es el soporte limitado a ingles y la ausencia de benchmarks publicados para las cuantizaciones.

## Limitaciones y advertencias

- Sesgos conocidos: no se documentan en la model card; al derivar de Qwen2.5-3B-Instruct y entrenarse principalmente con datos en ingles, es previsible sesgo hacia contenido anglosajon.
- Riesgo de alucinacion: propio de un modelo de 3B; la generacion de argumentos en tool calling obtiene solo 32-34% en las categorias simple y parallel, por lo que conviene validar el JSON antes de ejecutar herramientas.
- Limitaciones de contexto o idioma: el repositorio declara unicamente ingles (`en`); no hay garantia de calidad en castellano ni en otros idiomas. El contexto maximo es de 32.768 tokens, menor que el de alternativas como Llama 3.2 3B o Phi-3.5-mini.
- Restricciones de licencia: Apache 2.0 permite uso comercial, pero la model card no detalla las condiciones del merge ni del ajuste del modelo base; conviene revisar la ficha de `Nanthasit/sakthai-context-3b-merged-v2` antes de produccion.
- Caveats para produccion: el repositorio no tiene descargas ni likes registrados y no se han publicado evaluaciones de las cuantizaciones IQ; el rendimiento real tras cuantizar a IQ3_M puede degradarse respecto a los numeros del modelo base en float16. Los benchmarks del modelo base se ejecutaron en T4 float16 y no son directamente extrapolables a GGUF.
- El repositorio depende de la plantilla ChatML y de los tokens de parada `<|im_end|>` y `<|im_start|>`; un uso incorrecto de la plantilla degrada el tool calling.

## Enlaces

- Repositorio Hugging Face: https://huggingface.co/ggufvault/sakthai-context-3b-merged-v2-i1-GGUF
- Modelo base: https://huggingface.co/Nanthasit/sakthai-context-3b-merged-v2
- Repositorio de cuantizaciones estaticas K-Quants: https://huggingface.co/ggufvault/sakthai-context-3b-merged-v2-GGUF
- Modelo upstream: https://huggingface.co/Qwen/Qwen2.5-3B-Instruct
- Perfil del cuantizador: https://huggingface.co/ggufvault
- Dataset de evaluacion sakthai-bench-v2: https://huggingface.co/datasets/Nanthasit/sakthai-bench-v2
- Berkeley Function Calling Leaderboard: https://huggingface.co/datasets/gorilla-llm/Berkeley-Function-Calling-Leaderboard
- llama.cpp: https://github.com/ggml-org/llama.cpp
