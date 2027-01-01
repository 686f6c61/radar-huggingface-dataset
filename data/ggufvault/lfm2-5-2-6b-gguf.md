# ggufvault/LFM2.5-2.6B-GGUF

## Resumen

LFM2.5-2.6B-GGUF es la version cuantizada en formato GGUF del modelo LiquidAI/LFM2.5-2.6B, publicada por el usuario ggufvault. Se trata de un modelo de lenguaje de 2.697 millones de parametros (aproximadamente 2,70 B) pensado para despliegue local en el borde (edge) y en equipos de consumo, generado con llama.cpp y distribuido en cuantizaciones estaticas K-Quant (Q8_0, Q6_K, Q5_K_M y Q4_K_M).

El modelo resuelve el problema de ejecutar un LLM conversacional con ventana de contexto de 131.072 tokens en hardware modesto, manteniendo capacidades de razonamiento, generacion de codigo, matematicas y llamada a herramientas (tool calling). Su relevancia actual radica en que combina un contexto muy largo con un tamano de 2,7 B y una licencia permisiva-en-la-practica para uso local, lo que lo hace adecuado para asistentes sobre CPU, portatiles y GPUs consumer.

La arquitectura declarada en los metadatos es Lfm2ForCausalLM (familia LFM2.5 de LiquidAI), con plantilla de chat ChatML de Qwen preparada para modo thinking y soporte multilingue en arabe, chino, ingles, frances, aleman, hindi, indonesio e italiano. El repositorio ocupa 8,9 GB e incluye todos los ficheros de cuantizacion.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Lfm2ForCausalLM (familia LFM2.5, transformer causal) |
| Parametros totales | 2.697.198.592 (~2,70 B) |
| Parametros activos | no disponible (no es MoE segun la informacion disponible) |
| Longitud de contexto | 131.072 tokens (128 K) |
| Tipos de cuantizacion | Q8_0, Q6_K, Q5_K_M, Q4_K_M (estaticas K-Quant); ademas, en repositorio separado, IQ4_NL, IQ4_XS, IQ3_M mediante iMatrix iQuants |
| Idiomas soportados | ar, zh, en, fr, de, hi, id, it |
| Licencia | other (licencia del modelo base, no detallada en la model card) |
| Formato de pesos | GGUF (compatible con llama.cpp, Ollama, LM Studio, Jan, Open WebUI) |

Otros datos tecnicos relevantes: plantilla de chat ChatML (Qwen / Thinking-Ready), con tokens de parada `<|im_end|>` y `<|im_start|>`; valores por defecto de muestreo del modelo original: temperature=0,1, top_k=50, repetition_penalty=1,1; tamano del repositorio: 8,9 GB.

## Arquitectura y entrenamiento

El modelo base es LiquidAI/LFM2.5-2.6B, derivado de LiquidAI/LFM2.5-2.6B-Base. La arquitectura registrada en los metadatos es Lfm2ForCausalLM, un transformer causal de tipo decoder-only de 2,70 B de parametros con ventana de contexto de 131.072 tokens. La model card no detalla la composicion exacta del dataset de entrenamiento ni si se aplicaron fases de RLHF, DPO o RL adicionales; esa informacion no esta disponible en la documentacion proporcionada.

La cuantizacion la realiza ggufvault mediante conversion estatica K-Quant con llama.cpp. El corpus de calibracion utilizado es `bartowski_v6` — GGUFVault v6 Hybrid (Chat + Tool + Code + CoT), que combina `Bartowski calibration_datav5.txt`, `teknium/OpenHermes-2.5`, `openai/gsm8k` y `iamtarun/python_code_instructions_18k_alpaca`. El objetivo declarado es una mezcla estratificada multidominio que cubre chat multiturno, llamada a funciones/herramientas, razonamiento matematico con cadena de pensamiento y fragmentos de codigo. La plantilla Jinja2 de chat viene embebida en el GGUF (`tokenizer.chat_template`, 5.613 caracteres) y es compatible con `--jinja`, incluyendo soporte para tool calling mediante bloques `<tool_call>` y la variable `preserve_thinking` para el modo de razonamiento.

## Capacidades

- Generacion de texto conversacional multiturno con contexto de hasta 131.072 tokens.
- Razonamiento y matematicas: el modelo base reporta resultados en AIME25, GSM8K (via calibracion) y tareas de cadena de pensamiento.
- Generacion de codigo: evaluado en LiveCodeBench v6 y entrenado/calibrado con instrucciones de Python.
- Tool calling / function calling: plantilla especifica con seccion `# Tools` y formato `<tool_call>`, evaluado en BFCLv4, ToolSandbox y tau3-Bench Banking.
- Capacidades de agente y razonamiento multi-paso: evaluado en Claw-Eval, PinchBench y BrowseComp+ (OpenClaw), lo que indica soporte para flujos de navegacion y agentes.
- Seguimiento de instrucciones: resultados en IFBench, Multi-IF e IFStruct.
- Modo thinking: la plantilla ChatML es "Thinking-Ready" y admite la variable `preserve_thinking` (etiquetas think en la plantilla, no literales en esta ficha).
- Multilingue: arabe, chino, ingles, frances, aleman, hindi, indonesio e italiano.
- Despliegue en entornos de borde: pensado para edge y ejecucion local.

## Casos de uso

- Asistente conversacional local en portatil: el modelo cabe en GPUs consumer y en CPU con cuantizacion Q4_K_M, y mantiene conversaciones multi-turno con hasta 131.072 tokens de contexto, lo que permite arrastrar historiales largos o documentos extensos sin truncar.
- Atencion al cliente automatizada: con 128 K de contexto puede gestionar hilos largos de soporte, recordar incidencias previas del cliente y ejecutar tool calling para consultar pedidos o abrir tickets via BFCL/ToolSandbox.
- Generacion de codigo en pipelines de CI/CD: soporta tool calling y se ha calibrado con instrucciones de Python y codigo; puede integrarse en herramientas de revision de codigo o generacion de tests ejecutadas en local.
- Agentes de navegacion web y automatizacion (OpenClaw): los resultados en BrowseComp+ y Claw-Eval indican capacidad para tareas de agente con varios pasos, util en scraping asistido o rellenado de formularios.
- Razonamiento matematico y tutorizacion: los resultados en AIME25 (51,87) y la calibracion con GSM8K lo hacen viable para asistencia educativa paso a paso en local, sin enviar datos a la nube.
- Procesamiento de documentos largos: con 131.072 tokens de contexto se pueden resumir contratos, informes tecnicos o actas de reuniones en una sola pasada en hardware de consumo.
- Despliegue en dispositivos de borde (edge): el modelo esta etiquetado como "edge" y con cuantizaciones Q4/Q5 se puede ejecutar en mini-PC, Raspberry Pi con suficiente RAM o telefonos de gama alta mediante llama.cpp/Ollama.
- Soporte multilingue en mercados internacionales: cubre ocho idiomas (incluidos arabe, hindi, chino e indonesio), adecuado para chatbots regionales sin modelos adicionales.

## Benchmarks y rendimiento

Los datos siguientes proceden de la model card y corresponden al modelo base antes de la cuantizacion, comparados con modelos similares segun el autor:

| Benchmark | LFM2.5-2.6B (2,6B) | gemma-4-E2B-it (5,1B) | gemma-4-E4B-it (8B) | Qwen3.5-4B (4,7B) | Qwen3.5-9B (9,7B) |
|---|---:|---:|---:|---:|---:|
| AA-Omni-Public Index | -29,50 | -74,47 | -49,03 | -54,30 | -50,43 |
| AA-Omni-Public Acc | 8,13 | 6,37 | 8,33 | 17,63 | 21,30 |
| AA-Omni-Public Non-hallu | 59,04 | 13,67 | 37,42 | 12,66 | 8,84 |
| AIME25 | 51,87 | 26,33 | 34,27 | 49,33 | 56,07 |
| LiveCodeBench v6 | 59,41 | 54,92 | 63,77 | 60,85 | 69,86 |
| IFBench | 59,17 | 34,08 | 39,24 | 48,40 | 56,47 |
| Multi-IF | 80,07 | 69,44 | 77,35 | 55,67 | 62,55 |
| IFStruct | 85,49 | 64,85 | 76,65 | 36,25 | 78,50 |
| BFCLv4 | 56,88 | 36,98 | 46,39 | 50,56 | 60,13 |
| ToolSandbox | 77,83 | 52,40 | 65,00 | 75,55 | 76,44 |
| tau3-Bench Banking | 5,67 | 3,35 | 4,12 | 5,45 | 5,15 |
| Claw-Eval average (EN) | 62,85 | 53,14 | 58,02 | 62,28 | 66,53 |
| PinchBench | 68,22 | 44,24 | 55,09 | 71,26 | 71,45 |
| BrowseComp+ (OpenClaw) | 26,89 | 8,31 | 15,90 | 24,46 | 27,23 |

No se han publicado resultados de benchmarks especificos del modelo cuantizado GGUF en la informacion disponible; las cifras anteriores corresponden al modelo base original.

## Requisitos de hardware

- VRAM estimada para inferencia (2,70 B de parametros, solo pesos): Q8_0 ~2,9 GB, Q6_K ~2,3 GB, Q5_K_M ~2,0 GB, Q4_K_M ~1,7 GB, mas overhead de KV cache. Con 131.072 tokens de contexto completo el KV cache puede anadir varios GB; para contextos practicos (8 K-32 K) el overhead es moderado.
- GPUs recomendadas: cualquier GPU con 4-6 GB de VRAM es suficiente para cuantizaciones Q4/Q5; RTX 3060/4060 (8-12 GB), RTX 4090, A100 y H100 lo ejecutan con contexto largo sin problema. En CPU moderno (Ryzen, Apple Silicon M1/M2/M3) tambien es viable.
- Cabe en GPU consumer: si, desde GPUs de 4 GB de VRAM (Q4_K_M) hasta 8 GB con Q8_0 y contexto amplio.
- Opciones de despliegue: llama.cpp, Ollama, LM Studio, Jan, Open WebUI y, para el modelo sin cuantizar, transformers. Las cuantizaciones IQ adicionales estan en ggufvault/LFM2.5-2.6B-i1-GGUF.
- Latencia y throughput estimados: no disponible en la informacion proporcionada.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Licencia | Notas |
|---|---:|---:|---|---|
| LFM2.5-2.6B (este) | 2,70 B | 131.072 | other | Enfoque edge, tool calling, 8 idiomas, cuantizado en GGUF |
| gemma-4-E2B-it | 2 B activos (5,1 B) | no disponible | no disponible | Menor rendimiento en agentes y tool calling segun la tabla |
| gemma-4-E4B-it | 4 B activos (8 B) | no disponible | no disponible | Mejor en LiveCodeBench, peor en IF y ToolSandbox |
| Qwen3.5-4B | 4,7 B | no disponible | no disponible | Mayor en AIME25 y Claw-Eval, menor en Multi-IF y IFStruct |
| Qwen3.5-9B | 9,7 B | no disponible | no disponible | Mejor rendimiento global, requiere mas VRAM |

Los datos de contexto, licencia y disponibilidad de los modelos comparados no se especifican en la model card consultada, por lo que se marcan como no disponibles.

## Limitaciones y advertencias

- Sesgos conocidos: no disponibles en la informacion proporcionada; al ser un modelo entrenado con datasets publicos es previsible sesgo linguistico hacia el ingles y sesgos de genero/cultura presentes en esos corpus.
- Riesgo de alucinacion: el resultado AA-Omni-Public Non-hallu de 59,04 sugiere menor tasa de alucinacion que varios competidores, pero el indice AA-Omni-Public Index negativo (-29,50) indica que el modelo aun presenta limitaciones en tareas de omnicomprension y requiere validacion en produccion.
- Limitaciones de contexto o idioma: la ventana de 131.072 tokens es amplia, pero el rendimiento en idiomas distintos del ingles no se reporta con benchmarks multilingues, por lo que el soporte de los ocho idiomas es declarativo.
- Restricciones de licencia: la licencia es "other"; la model card no detalla los terminos, por lo que el uso comercial depende de la licencia del modelo base LiquidAI/LFM2.5-2.6B, que debe consultarse antes de desplegar en produccion.
- Caveat importante: el modelo GGUF es una cuantizacion K-Quant estatica; las metricas de calidad no garantizan el rendimiento del modelo cuantizado, y la cuantizacion Q4_K_M puede degradar las tareas de razonamiento y tool calling.
- La plantilla de chat depende del token `<|im_end|>` como EOS; configurar mal el stop token en llama.cpp u Ollama provoca generacion descontrolada.
- Modo thinking: la plantilla marca "Thinking-Ready"; si el pipeline no respeta la variable `preserve_thinking`, las trazas de razonamiento pueden filtrarse en la respuesta al usuario.
- El mal uso de tool calling (JSON mal formado en `<tool_call>`) puede romper agentes; se recomienda validar la salida en produccion.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/ggufvault/LFM2.5-2.6B-GGUF
- Modelo base original: https://huggingface.co/LiquidAI/LFM2.5-2.6B
- Linea base upstream: https://huggingface.co/LiquidAI/LFM2.5-2.6B-Base
- Cuantizaciones iMatrix iQuants (IQ4_NL, IQ4_XS, IQ3_M): https://huggingface.co/ggufvault/LFM2.5-2.6B-i1-GGUF
- Repositorio de llama.cpp: https://github.com/ggml-org/llama.cpp
- Perfil del autor de la cuantizacion: https://huggingface.co/ggufvault
- Activos de marca ggufvault: https://huggingface.co/datasets/ggufvault/brand-assets/resolve/main/ggufvault_logo.png
