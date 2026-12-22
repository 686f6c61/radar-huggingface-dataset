# ggufvault/Dolphin3.0-Llama3.1-8B-i1-GGUF

## Resumen

Dolphin3.0-Llama3.1-8B-i1-GGUF es una cuantizacion en formato GGUF del modelo Dolphin3.0-Llama3.1-8B, desarrollado por dphn (Cognitive Computations) sobre la base de Llama 3.1 8B de Meta. El repositorio, mantenido por ggufvault, ofrece ficheros cuantizados con el metodo iMatrix (IQ4_NL e IQ4_XS), disenados para ejecucion local con llama.cpp, Ollama, LM Studio, Jan y Open WebUI.

El modelo subyacente es un transformer denso de 8.030 millones de parametros (8,03 B) con una ventana de contexto maxima de 131.072 tokens. Dolphin3.0 es un fine-tuning orientado a instrucciones, agentes, function calling y razonamiento matematico, entrenado sobre datasets como OpenCoder SFT, Orca AgentInstruct, Hermes Function Calling y NuminaMath-CoT.

La relevancia de esta publicacion radica en que permite desplegar un modelo de 8B con contexto de 128K en hardware de consumo, manteniendo un equilibrio razonable entre calidad y huella de memoria gracias a las cuantizaciones no lineales IQ* con proteccion de tensores de salida y embeddings en Q8_0.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | LlamaForCausalLM (transformer denso) |
| Parametros totales | 8.030.277.696 (8,03 B) |
| Parametros activos | no disponible (modelo denso) |
| Longitud de contexto | 131.072 tokens |
| Tipos de cuantizacion | IQ4_NL (~4,50 bpw) e IQ4_XS (~4,25 bpw), con proteccion Q8_0 en tensores de salida y embeddings |
| Idiomas soportados | en (ingles) |
| Licencia | llama3.1 |
| Formato de pesos | GGUF (llama.cpp) |
| Tamano del repositorio | 10,1 GB |
| Plantilla de chat | ChatML (copiada de dphn/Dolphin3.0-Llama3.1-8B) |
| Tokens de parada | `<|im_end|>`, `<|im_start|>` |
| Sampling por defecto | temperature=0.6, top_p=0.9 |

## Arquitectura y entrenamiento

El modelo base Dolphin3.0-Llama3.1-8B emplea la arquitectura LlamaForCausalLM de Meta, un transformer decoder-only denso con atencion por ventana deslizante y RoPE, heredada de Llama 3.1 8B. La ventana de contexto nativa alcanza 131.072 tokens. Al ser un modelo denso, todos los parametros se activan en cada paso de inferencia, lo que simplifica el despliegue pero implica mayor coste computacional por token que una alternativa MoE de tamano equivalente.

El fine-tuning de Dolphin3.0 se realizo sobre datasets orientados a instrucciones y agentes: OpenCoder-LLM/opc-sft-stage1 y opc-sft-stage2, microsoft/orca-agentinstruct-1M-v1, microsoft/orca-math-word-problems-200k, NousResearch/hermes-function-calling-v1 y AI-MO/NuminaMath-CoT. No se dispone en la informacion proporcionada de detalles sobre el numero total de tokens de entrenamiento, la composicion exacta del dataset ni si se aplicaron tecnicas de RLHF o DPO.

La cuantizacion i1-GGUF de ggufvault utiliza calibracion con el corpus `bartowski_v6` (mezcla hibrida de chat, tool calling, codigo y chain-of-thought compuesta por Bartowski calibration_datav5, OpenHermes-2.5, GSM8K y python_code_instructions_18k_alpaca). El perfil de cuantizacion es `sota_protect` con referencia `bartowski_v6`, protegiendo tensores criticos mediante Q8_0.

## Capacidades

- Generacion de texto conversacional multi-turno con plantilla ChatML.
- Razonamiento matematico y chain-of-thought, reforzado por el dataset NuminaMath-CoT.
- Generacion y edicion de codigo, apoyada en los datasets OpenCoder SFT.
- Function calling y tool calling, entrenado con Hermes Function Calling y Orca AgentInstruct.
- Razonamiento multi-paso y comportamiento orientado a agentes.
- Instrucciones complejas, con entrenamiento especifico en Orca AgentInstruct 1M.
- Contexto largo de hasta 131.072 tokens, util para documentos extensos y conversaciones prolongadas.
- Capacidades multilingues limitadas: el modelo esta etiquetado exclusivamente en ingles.
- Sin soporte de vision, audio ni modo thinking explicito en la informacion disponible.

## Casos de uso

- Asistente local de programacion: el modelo puede integrarse en editores o terminales mediante Ollama o llama.cpp para autocompletar, explicar y refactorizar codigo, aprovechando su entrenamiento en OpenCoder SFT y su contexto de 128K para trabajar sobre repositorios completos.
- Agente autonomo con tool calling: gracias al entrenamiento en Hermes Function Calling y Orca AgentInstruct, puede orquestar llamadas a APIs, busquedas y ejecucion de comandos en pipelines de automatizacion.
- Atencion al cliente automatizada en ingles: la ventana de 131.072 tokens permite mantener conversaciones largas con historial extenso y documentos de referencia sin truncar el contexto.
- Resolucion de problemas matematicos paso a paso: el modelo ha sido afinado con NuminaMath-CoT, por lo que es adecuado para tutoria educativa y generacion de explicaciones detalladas.
- Procesamiento de documentos largos en local: con 128K de contexto puede resumir contratos, informes tecnicos o articulos extensos sin necesidad de enviar datos a la nube.
- Prototipado rapido en estaciones de trabajo sin GPU dedicada: las cuantizaciones IQ4_XS (4,94 GB) e IQ4_NL (5,15 GB) caben en equipos con 6-8 GB de RAM o VRAM, permitiendo experimentar con un modelo de 8B en portatiles y mini-PCs.
- Evaluacion de agentes y benchmarks en entornos aislados: su licencia llama3.1 y su formato GGUF facilitan ejecuciones reproducibles en laboratorios sin acceso a internet.

## Benchmarks y rendimiento

Resultados reportados por el modelo base dphn/Dolphin3.0-Llama3.1-8B (cifras previas a la cuantizacion):

| Metrica | Valor (%) |
|---|---|
| Media | 24,97 |
| IFEval (0-shot) | 76,21 |
| BBH (3-shot) | 27,63 |
| MATH Lvl 5 (4-shot) | 10,50 |
| GPQA (0-shot) | 4,36 |
| MuSR (0-shot) | 8,97 |
| MMLU-PRO (5-shot) | 22,13 |

No se han publicado resultados de benchmarks especificos para las cuantizaciones IQ4_NL e IQ4_XS en la informacion disponible. La model card indica que IQ4_NL supera a Q4_K_S con un tamano similar, pero no aporta cifras concretas.

## Requisitos de hardware

- VRAM/RAM minima para IQ4_XS (4,94 GB): aproximadamente 6,0 GB.
- VRAM/RAM minima para IQ4_NL (5,15 GB): aproximadamente 6,2 GB.
- Cabe en GPU de consumo como RTX 3060 12 GB, RTX 4060 Ti 16 GB, RTX 4070, RTX 4080 y RTX 4090; tambien en GPUs con 8 GB si se reduce el contexto.
- En GPUs de datacenter (A100, H100) es viable pero sobredimensionado; el modelo se beneficia mas de despliegue en consumer.
- Opciones de despliegue: llama.cpp, Ollama, LM Studio, Jan, Open WebUI.
- Latencia y throughput estimados: no disponible en la informacion proporcionada.
- Para contexto completo de 131.072 tokens sera necesario ampliar la memoria efectiva por encima de la indicada para contexto corto, ya que la cache KV crece linealmente con la longitud.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Licencia | Disponibilidad | Notas |
|---|---|---|---|---|---|
| Dolphin3.0-Llama3.1-8B (i1-GGUF) | 8,03 B | 131.072 | llama3.1 | GGUF en HF | Este modelo |
| Llama 3.1 8B Instruct | 8,03 B | 131.072 | llama3.1 | Pesos originales y GGUF | Base oficial de Meta; menos orientado a agentes y tool calling |
| Qwen2.5 7B Instruct | ~7,6 B | 131.072 | Apache 2.0 (segun version) | Pesos y GGUF | Multilingue, licencia mas permisiva |
| Mistral 7B Instruct v0.3 | ~7,2 B | 32.768 | Apache 2.0 | Pesos y GGUF | Contexto menor, sin fine-tuning especifico en agentes |

No se dispone de comparativas oficiales de rendimiento entre este modelo y las alternativas en la informacion proporcionada.

## Limitaciones y advertencias

- El modelo esta etiquetado exclusivamente en ingles; su rendimiento en castellano u otros idiomas no esta garantizado.
- Los benchmarks del modelo base son modestos en tareas de razonamiento avanzado (GPQA 4,36 %, MMLU-PRO 22,13 %), lo que sugiere riesgo de alucinacion en dominios cientificos y factuales.
- Las cuantizaciones de 4 bits introducen perdida de precision adicional respecto al modelo original en fp16/bf16; no se han publicado evaluaciones cuantitativas de esa degradacion.
- La licencia llama3.1 impone restricciones de uso comercial y requiere aceptar los terminos de Meta; no es una licencia permisiva tipo Apache o MIT.
- El contexto de 131.072 tokens consume una cantidad significativa de memoria para la cache KV; en GPUs de 8 GB sera necesario limitar la longitud efectiva.
- No se han publicado datos sobre sesgos del modelo en la informacion disponible.
- El repositorio tiene 0 descargas y 0 likes en el momento de la consulta, por lo que no existe validacion comunitaria amplia de estas cuantizaciones concretas.
- La fecha de creacion del repositorio es 2026-12-22, lo que puede indicar una publicacion reciente o metadatos atipicos; conviene verificar integridad de los ficheros antes de usarlos en produccion.

## Enlaces

- Repositorio Hugging Face: https://huggingface.co/ggufvault/Dolphin3.0-Llama3.1-8B-i1-GGUF
- Modelo base: https://huggingface.co/dphn/Dolphin3.0-Llama3.1-8B
- Linea upstream (Llama 3.1 8B): https://huggingface.co/meta-llama/Llama-3.1-8B
- Cuantizaciones K-quants estandar: https://huggingface.co/ggufvault/Dolphin3.0-Llama3.1-8B-GGUF
- Perfil del autor ggufvault: https://huggingface.co/ggufvault
- llama.cpp: https://github.com/ggml-org/llama.cpp
- Fichero IQ4_XS: https://huggingface.co/ggufvault/Dolphin3.0-Llama3.1-8B-i1-GGUF/resolve/main/Dolphin3.0-Llama3.1-8B.i1-IQ4_XS.gguf
- Fichero IQ4_NL: https://huggingface.co/ggufvault/Dolphin3.0-Llama3.1-8B-i1-GGUF/resolve/main/Dolphin3.0-Llama3.1-8B.i1-IQ4_NL.gguf
