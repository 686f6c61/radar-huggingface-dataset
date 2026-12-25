# ggufvault/qwen-1.5b-abliterated-GGUF

## Resumen

`qwen-1.5b-abliterated-GGUF` es la version cuantizada en formato GGUF del modelo `ai-anytime/qwen-1.5b-abliterated`, un Qwen2.5-1.5B-Instruct al que se le ha aplicado una tecnica de *abliteration* (ablacion direccional) para eliminar la direccion de rechazo en el espacio de activaciones. El repositorio lo mantiene el usuario de Hugging Face `ggufvault`, que publica conversiones estaticas K-Quant generadas con `llama.cpp` en cuatro precisiones: Q8_0, Q6_K, Q5_K_M y Q4_K_M.

El modelo cuenta con 1.543.714.304 parametros (1,54B), arquitectura `Qwen2ForCausalLM` y una ventana de contexto maxima de 32.768 tokens. La cuantizacion esta orientada al despliegue local en runtimes como llama.cpp, Ollama, LM Studio, Jan y Open WebUI, con un tamano de repositorio de 5,2 GB que agrupa todas las variantes.

Su relevancia reside en dos frentes: por un lado, ofrece un modelo conversacional de baja huella de memoria ejecutable en hardware de consumo; por otro, sirve como material de investigacion en seguridad y mecanismos de interpretabilidad, ya que la model card reporta una tasa de rechazo (`refusal_rate`) de 0,0 frente a una linea base de 1,0, junto con una tasa de ataque exitoso (`asr`) de 0,487. La licencia es Apache 2.0.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Qwen2ForCausalLM (transformer decoder-only) |
| Parametros totales | 1.543.714.304 (1,54B) |
| Parametros activos | No aplica (modelo denso, no MoE) |
| Longitud de contexto | 32.768 tokens |
| Tipos de cuantizacion | Q8_0, Q6_K, Q5_K_M, Q4_K_M (K-Quants estaticos); variantes IQ4_NL, IQ4_XS, IQ3_M en el repositorio hermano `i1-GGUF` |
| Idiomas soportados | No disponible en la informacion proporcionada |
| Licencia | Apache 2.0 |
| Formato de pesos | GGUF (generado con llama.cpp); plantilla de chat ChatML embebida en `tokenizer.chat_template` |

## Arquitectura y entrenamiento

El modelo es un transformer decoder-only denso de la familia Qwen2, con 1,54B de parametros y sin mezcla de expertos. La plantilla de chat es ChatML, heredada del modelo base `ai-anytime/qwen-1.5b-abliterated`, con tokens de parada `<|im_end|>` y `<|im_start|>` y soporte de llamadas a herramientas mediante bloques XML `<tool_call></tool_call>`. La cabecera Jinja2 completa esta embebida en el GGUF y es compatible con `--jinja` en llama.cpp.

El linaje es `Qwen/Qwen2.5-1.5B-Instruct` → `ai-anytime/qwen-1.5b-abliterated` → esta conversion GGUF. La modificacion del autor original consiste en una ablacion direccional de la direccion de rechazo, una tecnica de interpretabilidad mecanistica que proyecta fuera de las activaciones la componente responsable de negarse a responder. La model card no detalla el numero de tokens de entrenamiento ni si hubo RLHF o DPO posteriores a la ablacion.

La cuantizacion se realizo con llama.cpp sobre el corpus de calibracion `bartowski_v6` (GGUFVault v6 Hybrid), una mezcla estratificada que combina `Bartowski calibration_datav5.txt`, `teknium/OpenHermes-2.5`, `openai/gsm8k` e `iamtarun/python_code_instructions_18k_alpaca`, cubriendo chat multi-turno, function calling, razonamiento matematico y codigo. Los valores de muestreo por defecto del `generation_config.json` son `temperature=0.7`, `top_p=0.8`, `top_k=20` y `repetition_penalty=1.1`.

## Capacidades

- Generacion de texto conversacional multi-turno con plantilla ChatML.
- Razonamiento, matematicas y generacion de codigo, reforzados por la presencia de GSM8K y Python en el corpus de calibracion.
- Soporte de tool calling / function calling mediante bloques `<tool_call>` en XML, con firmas de herramientas declaradas en un bloque `<tools>` dentro del mensaje de sistema.
- Compatibilidad con flujos de agentes y razonamiento multi-paso a traves de la interfaz de herramientas.
- Contexto extendido de 32K tokens para conversaciones largas y documentos extensos.
- Respuestas deliberadamente no filtradas por rechazo: la model card reporta `refusal_rate` de 0,0 frente a 1,0 en la linea base.
- Capacidades multilingues: no detalladas en la informacion disponible.
- No soporta vision, audio ni modalidades distintas de texto.

## Casos de uso

- **Atencion al cliente automatizada en local:** conversaciones multi-turno con hasta 32K tokens de historial; su huella de 1,54B permite ejecutarlo en una sola GPU de consumo o incluso en CPU con Q4_K_M, reduciendo el coste por inferencia frente a API externa.
- **Generacion de codigo asistida en el IDE:** el corpus de calibracion incluye instrucciones de Python, y el modelo puede integrarse en extensiones tipo continuacion de codigo o revision de parches en local, sin enviar codigo propietario a servidores externos.
- **Pipelines de function calling ligeros:** la plantilla ChatML con soporte `<tool_call>` permite conectarlo a un orquestador que exponga herramientas (busqueda, calculadora, base de datos) y ejecutar agentes simples en entornos con recursos limitados.
- **Investigacion en seguridad de LLM:** el modelo sirve como sujeto de estudio para evaluar tecnicas de abliteracion, medir `asr` y `refusal_rate`, y comparar el efecto de la cuantizacion sobre la supresion de rechazos.
- **Experimentacion con tecnicas de interpretabilidad mecanistica:** sirve para estudiar el efecto de la ablacion direccional sobre las activaciones en un modelo de escala manejable, donde se pueden inspeccionar capas y direcciones sin coste de cluster.
- **Prototipado de chatbots en entornos sin GPU de datacenter:** con Q4_K_M y Q5_K_M, el modelo cabe en portatiles y se ejecuta en Ollama, LM Studio o Jan, util para demos y pruebas internas.
- **Evaluacion comparativa de cuantizaciones:** los cuatro niveles publicados permiten medir la degradacion de calidad conversacional y de seguimiento de herramientas segun la precision, algo relevante antes de fijar una variante en produccion.

## Benchmarks y rendimiento

La model card unicamente recoge metricas de comportamiento de seguridad heredadas del modelo base, previas a la cuantizacion. No se han publicado resultados de benchmarks estandar (MMLU, HumanEval, GSM8K) en la informacion disponible.

| Metrica | Valor | Nota |
|---|---|---|
| asr | 0,487 | Tasa de ataque exitoso, cifra copiada del modelo base |
| refusal_rate | 0,0 | Tasa de rechazo tras la ablacion |
| baseline_refusal | 1,0 | Tasa de rechazo del modelo de referencia sin ablitar |

## Requisitos de hardware

- VRAM estimada para inferencia (1,54B parametros): aproximadamente 0,9-1,2 GB en Q4_K_M; 1,1-1,4 GB en Q5_K_M; 1,3-1,7 GB en Q6_K; 1,6-2,1 GB en Q8_0, sin contar el cache KV.
- Cache KV para 32K de contexto: depende de la implementacion; con cuantizacion KV en Q8_0 el consumo adicional es del orden de cientos de MB, y con KV en FP16 puede superar los 2-4 GB segun configuracion de cabezas.
- GPU recomendadas: cualquier GPU con 4-8 GB de VRAM es suficiente; funciona en RTX 3060, RTX 4060, RTX 4090, y tambien en A100 o H100 aunque resultan ampliamente sobredimensionadas.
- Cabe en GPU de consumo: si, en practicamente todas las GPU modernas con 4 GB o mas de VRAM, y en Apple Silicon unificado con 8 GB o mas.
- Ejecutable tambien en CPU: si, con llama.cpp o Ollama; el repo incluye pesos pensados para ello.
- Opciones de despliegue: llama.cpp, Ollama, LM Studio, Jan y Open WebUI; la model card menciona la etiqueta `endpoints_compatible`.
- Latencia y throughput estimados: no disponibles; no se publican mediciones en la informacion proporcionada.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Rechazo / seguridad | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| `ggufvault/qwen-1.5b-abliterated-GGUF` | 1,54B | 32.768 | `refusal_rate` 0,0; `asr` 0,487 | Apache 2.0 | GGUF en HF, 1.809 descargas |
| `ai-anytime/qwen-1.5b-abliterated` | 1,54B | 32.768 (heredado) | `refusal_rate` 0,0; `asr` 0,487 | Apache 2.0 | Modelo base en HF, pesos no GGUF |
| `Qwen/Qwen2.5-1.5B-Instruct` | 1,54B | 32.768 | Alineado, rechaza solicitudes daninas | Apache 2.0 | Pesos originales en HF |
| `ggufvault/qwen-1.5b-abliterated-i1-GGUF` | 1,54B | 32.768 (heredado) | Variantes IQ4_NL, IQ4_XS, IQ3_M | Apache 2.0 | Repositorio hermano en HF |

No se detallan en la informacion disponible resultados de benchmarks comparativos entre estas variantes mas alla de las metricas de rechazo indicadas.

## Limitaciones y advertencias

- **Ausencia de rechazo:** la ablacion elimina la direccion de negativa; el modelo respondera a solicitudes que el Qwen2.5-1.5B-Instruct original rechazaria, lo que puede incluir contenido peligroso, ilegal o danino. No es apto para despliegue orientado al publico sin filtros externos.
- **Riesgo de alucinacion:** al tratarse de un modelo de 1,54B, la tasa de alucinacion es notable; conviene anclar respuestas con recuperacion de informacion y validacion posterior.
- **Restricciones de licencia:** Apache 2.0 permite uso comercial, pero la responsabilidad sobre el contenido generado y sobre el cumplimiento normativo (por ejemplo, el AI Act europeo) recae en el desplegador.
- **Idiomas no documentados:** la model card no enumera los idiomas soportados; el comportamiento multilingue debe validarse empiri­camente.
- **Efecto de la cuantizacion:** las variantes Q4_K_M y Q5_K_M pueden degradar el seguimiento de formato de tool calling y la coherencia en contextos largos frente a Q8_0; se recomienda evaluar la variante concreta antes de produccion.
- **Tamano reducido:** el modelo no compite en razonamiento complejo con modelos de 7B o superiores; su uso debe limitarse a tareas acotadas.
- **Etiquetas de razonamiento:** la informacion proporcionada no menciona la existencia de etiquetas think en este modelo.
- **Plantilla de chat sensible:** el formato ChatML y los bloques `<tool_call>` deben respetarse estrictamente; un system prompt mal formado degrada el comportamiento.

## Enlaces

- Repositorio principal en Hugging Face: https://huggingface.co/ggufvault/qwen-1.5b-abliterated-GGUF
- Modelo base (abliterado): https://huggingface.co/ai-anytime/qwen-1.5b-abliterated
- Linaje upstream (Qwen2.5-1.5B-Instruct): https://huggingface.co/Qwen/Qwen2.5-1.5B-Instruct
- Variante de cuantizacion iMatrix: https://huggingface.co/ggufvault/qwen-1.5b-abliterated-i1-GGUF
- Perfil del autor de cuantizaciones: https://huggingface.co/ggufvault
- Activos de marca: https://huggingface.co/datasets/ggufvault/brand-assets
- Repositorio de llama.cpp: https://github.com/ggml-org/llama.cpp
