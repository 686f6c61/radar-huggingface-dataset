# ggufvault/zet-1-granite-v4-GGUF

## Resumen

zet-1-granite-v4-GGUF es la version cuantizada en formato GGUF del modelo dryson/zet-1-granite-v4, un modelo de lenguaje de 3.660 millones de parametros derivado de la familia IBM Granite (linea upstream ibm-granite/granite-4.2-3b). El repositorio lo publica ggufvault, que ha generado los ficheros de pesos mediante conversion estatica K-Quant con llama.cpp en cuatro niveles de cuantizacion: Q8_0, Q6_K, Q5_K_M y Q4_K_M.

El modelo esta orientado a generacion de texto conversacional, con enfasis declarado en revision de codigo (code-review), correccion de errores (bugfix) y soporte de tool calling mediante plantilla ChatML. Su ventana de contexto maxima es de 131.072 tokens, lo que lo hace adecuado para tareas sobre repositorios o documentos extensos ejecutadas en local.

Su relevancia practica radica en que, al estar cuantizado y empaquetado para llama.cpp, Ollama, LM Studio, Jan y Open WebUI, permite desplegar un modelo de 3,66B con contexto de 128K en hardware de consumo, sin depender de infraestructura en la nube. La licencia Apache 2.0 facilita su uso comercial.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | GraniteForCausalLM (transformer causal decoder-only) |
| Parametros totales | 3.659.737.600 (3,66B) |
| Parametros activos | No aplica (modelo denso, no MoE) |
| Longitud de contexto | 131.072 tokens |
| Tipos de cuantizacion | Q8_0, Q6_K, Q5_K_M, Q4_K_M (K-Quants estaticos); variantes iMatrix IQ4_NL, IQ4_XS, IQ3_M en repositorio separado |
| Idiomas soportados | No disponible |
| Licencia | Apache 2.0 |
| Formato de pesos | GGUF (tambien disponible en transformers para el modelo base) |

## Arquitectura y entrenamiento

El modelo emplea la arquitectura GraniteForCausalLM, un transformer causal decoder-only denso de 3,66B de parametros, heredado de la linea ibm-granite/granite-4.2-3b. La model card no detalla el numero de capas, dimensiones de atencion ni el regimen de atencion (full vs. sliding window) mas alla de la ventana maxima de 131.072 tokens.

Los datos de entrenamiento del modelo base (numero de tokens, composicion del dataset, uso de RLHF o DPO) no estan disponibles en la informacion proporcionada. Lo que si se documenta es el corpus de calibracion usado para generar las cuantizaciones: bartowski_v6, una mezcla hibrida de chat multi-turno, tool calling, razonamiento matematico (openai/gsm8k), codigo Python (iamtarun/python_code_instructions_18k_alpaca) y conversacion general (teknium/OpenHermes-2.5). Esta calibracion estratificada busca preservar calidad en dominios diversos tras la cuantizacion.

La plantilla de chat es ChatML con soporte de modo thinking (etiquetas think) y parametros de control como `enable_thinking`, `reasoning_effort` y `truncate_history_thinking`, ademas de un formato explicito para tool calling con bloques `<tools>` y `<tool_call>`. Los tokens de parada son `<|im_end|>` y `<|im_start|>`. Los valores por defecto de muestreo son temperature=1.0 y top_p=0.95.

## Capacidades

- Generacion de texto conversacional multi-turno con plantilla ChatML.
- Razonamiento con modo thinking activable (etiquetas think) y control de esfuerzo (`reasoning_effort`, `low_effort`).
- Soporte de tool calling / function calling con formato JSON estructurado en bloques `<tool_call>`.
- Capacidades orientadas a codigo: revision de codigo y correccion de errores (segun los tags del repositorio).
- Razonamiento matematico y chain-of-thought, reflejado en el corpus de calibracion (GSM8K).
- Ventana de contexto de 128K tokens para documentos y conversaciones extensas.
- Compatibilidad con inferencia local en llama.cpp, Ollama, LM Studio, Jan y Open WebUI.
- Capacidades multilingues: no disponibles en la informacion proporcionada.

## Casos de uso

- Revision de codigo en local: el modelo puede analizar ficheros y diffs completos gracias a su contexto de 131.072 tokens, senalando bugs y proponiendo parches sin enviar codigo propietario a servicios externos.
- Asistente de correccion de errores en IDE: integrado via llama.cpp u Ollama, recibe el fragmento de codigo y el mensaje de error y devuelve una correccion, con latencia baja al ser un modelo de 3,66B.
- Agente con tool calling: la plantilla ChatML incluye formato nativo de herramientas, lo que permite construir agentes que invocan funciones (busqueda, ejecucion de scripts, consultas a APIs) en flujos multi-paso.
- Atencion al cliente automatizada: conversaciones multi-turno con historial largo, aprovechando la ventana de 128K para mantener contexto de sesiones extensas.
- Analisis de documentacion tecnica: resumir o responder preguntas sobre manuales y repositorios completos que caben en la ventana de contexto.
- Razonamiento matematico asistido: el modo thinking y el entrenamiento con GSM8K lo hacen util para resolver problemas paso a paso en entornos educativos o de prototipado.
- Despliegue en estaciones de trabajo sin GPU dedicada: las cuantizaciones Q4_K_M y Q5_K_M permiten ejecucion en CPU con llama.cpp para tareas de generacion por lotes.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible.

## Requisitos de hardware

- VRAM estimada para inferencia (3,66B de parametros): aproximadamente 4 GB en Q4_K_M, 5 GB en Q5_K_M, 6 GB en Q6_K y 7-8 GB en Q8_0, incluyendo overhead de contexto (el contexto de 128K completo incrementa notablemente el consumo de KV cache).
- GPU recomendadas: RTX 3060 12 GB, RTX 4070, RTX 4090, A100 y H100 para cargas concurrentes o contexto maximo.
- Cabe en GPU de consumo: si, en tarjetas con 8 GB o mas para Q4_K_M/Q5_K_M; Q8_0 requiere 8-10 GB.
- Opciones de despliegue: llama.cpp, Ollama, LM Studio, Jan, Open WebUI; el modelo base tambien es compatible con transformers.
- Latencia y throughput estimados: no disponibles en la informacion proporcionada.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Licencia | Disponibilidad |
|---|---|---|---|---|
| zet-1-granite-v4-GGUF | 3,66B | 131.072 | Apache 2.0 | GGUF en Hugging Face |
| ibm-granite/granite-4.2-3b | ~3B | no disponible | Apache 2.0 | Hugging Face (upstream) |
| dryson/zet-1-granite-v4 | 3,66B | 131.072 | Apache 2.0 | Hugging Face (modelo base) |
| ggufvault/zet-1-granite-v4-i1-GGUF | 3,66B | 131.072 | Apache 2.0 | GGUF iMatrix en Hugging Face |

Rendimiento comparado: no disponible en la informacion proporcionada.

## Limitaciones y advertencias

- Sesgos conocidos: no disponibles en la informacion proporcionada; al derivar de Granite, hereda los sesgos del modelo base y de los datos de calibracion.
- Riesgo de alucinacion: presente como en cualquier LLM de 3,66B; la cuantizacion puede incrementar ligeramente la degradacion en tareas de razonamiento largo.
- Limitaciones de contexto o idioma: el soporte multilingue no esta documentado; el contexto maximo de 128K puede degradar la calidad en posiciones intermedias (efecto lost-in-the-middle) y consume VRAM adicional.
- Restricciones de licencia: Apache 2.0 permite uso comercial con atribucion; revisar obligaciones de la licencia del modelo base upstream.
- Caveats para produccion: las cuantizaciones K-Quant estaticas pueden perder precision frente al modelo en BF16, especialmente en Q4_K_M; el modo thinking requiere gestionar las etiquetas think en el parseo de salidas; la plantilla ChatML con tool calling debe respetarse estrictamente para que el formato JSON sea valido.

## Enlaces

- Repositorio GGUF: https://huggingface.co/ggufvault/zet-1-granite-v4-GGUF
- Modelo base: https://huggingface.co/dryson/zet-1-granite-v4
- Upstream Granite: https://huggingface.co/ibm-granite/granite-4.2-3b
- Variantes iMatrix: https://huggingface.co/ggufvault/zet-1-granite-v4-i1-GGUF
- Perfil del cuantizador: https://huggingface.co/ggufvault
- llama.cpp: https://github.com/ggml-org/llama.cpp
