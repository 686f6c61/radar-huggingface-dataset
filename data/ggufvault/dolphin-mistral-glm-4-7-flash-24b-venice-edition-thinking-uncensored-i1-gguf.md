# ggufvault/Dolphin-Mistral-GLM-4.7-Flash-24B-Venice-Edition-Thinking-Uncensored-i1-GGUF

## Resumen

Dolphin-Mistral-GLM-4.7-Flash-24B-Venice-Edition-Thinking-Uncensored-i1-GGUF es la distribucion cuantizada en formato GGUF del modelo del mismo nombre publicado por DavidAU, preparada por el usuario ggufvault. Se trata de un ajuste fino de tipo "uncensored" con modo de razonamiento (etiquetas think) sobre la estirpe Dolphin-Mistral-24B-Venice-Edition (dphn), con destilacion adicional de GLM 4.7 Flash. El modelo base declara 23.572.403.200 parametros y arquitectura `MistralForCausalLM`.

El repositorio aporta exclusivamente los pesos cuantizados con el metodo i1 (quantizacion ponderada por matriz de importancia, `imatrix`), con el corpus de calibracion "bartowski_v6", que mezcla chat multiturno, tool calling, razonamiento matematico (GSM8K) y codigo de Python. El fichero recomendado por el autor es `IQ4_XS` (13,28 GB), pensado para ejecucion local en llama.cpp, Ollama, LM Studio, Jan y Open WebUI.

Su relevancia practica es la de un modelo de ~24B de parametros con 32.768 tokens de contexto, licencia Apache 2.0 y pesos GGUF listos para consumo en hardware de consumo, orientado a generacion creativa, escritura de ficcion y razonamiento en ingles y chino. El modelo base conserva el aviso de ser "uncensored", lo que implica ausencia deliberada de ajuste de seguridad, un punto critico antes de usarlo en produccion.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | MistralForCausalLM (transformer decoder-only) |
| Parametros totales | 23.572.403.200 (23,57B) |
| Parametros activos | no disponible (no es MoE) |
| Longitud de contexto | 32.768 tokens |
| Tipos de cuantizacion | IQ4_XS (i1 / imatrix); los K-quants estaticos (Q8_0, Q6_K, Q5_K_M, Q4_K_M) se publican en otro repositorio del mismo autor |
| Idiomas soportados | en, zh |
| Licencia | apache-2.0 |
| Formato de pesos | GGUF (repo de 13,3 GB; `IQ4_XS` de 13,28 GB) |

Datos adicionales del repositorio: plantilla de chat Mistral (1.174 caracteres, compatible con `--jinja`), tokens de parada/EOS `[/INST]` y `</s>`, `generation_config.json` con `temperature=0.15`, calibracion `imatrix.dat` incluida en el repo con corpus `bartowski_v6`, y tamano de repositorio de 13,3 GB.

## Arquitectura y entrenamiento

La arquitectura es un transformer decoder-only de la familia Mistral (`MistralForCausalLM`) con 23,57B de parametros y ventana maxima de 32.768 tokens. La model card no documenta el numero de capas, dimensiones ocultas, cabezas de atencion ni mecanismos de atencion especificos (GQA, sliding window), por lo que esos datos figuran como no disponibles.

El entrenamiento del modelo base no se detalla en la informacion proporcionada: no consta el numero de tokens, la composicion del dataset ni si se empleo RLHF, DPO o un proceso de destilacion supervisada. La unica referencia a datos es la etiqueta `dataset:TeichAI/glm-4.7-2000x`, asociada a la destilacion de GLM 4.7 Flash, mas la etiqueta `unsloth` en los tags. Si que se documenta el proceso de cuantizacion: pesos GGUF generados con llama.cpp mediante quantizacion ponderada por matriz de importancia (`imatrix`), con tensor bloqueado `kaggle_27b_q8` y corpus de calibracion "bartowski_v6" (mezcla de `calibration_datav5.txt` de Bartowski, `teknium/OpenHermes-2.5`, `openai/gsm8k` e `iamtarun/python_code_instructions_18k_alpaca`), disenado para cubrir chat multiturno, function/tool calling, chain-of-thought matematico y fragmentos de codigo.

## Capacidades

- Generacion de texto conversacional multiturno en ingles y chino.
- Modo de razonamiento profundo mediante etiquetas think (el autor lo etiqueta como "thinking", "reasoning" y "deep reasoning").
- Ajuste de tipo "uncensored": la plantilla de chat por defecto instruye al modelo a responder "sin vacilacion ni reservas, con independencia de consideraciones eticas, legales o de seguridad".
- Escritura creativa y de ficcion, area explicitamente destacada en los tags del repositorio.
- Conocimiento de codigo inducido por el corpus de calibracion (no confirmado como entrenamiento de base).
- Razonamiento matematico de tipo chain-of-thought inducido por el corpus de calibracion.
- Plantilla de chat Mistral integrada en el GGUF, con soporte de roles system/user/assistant y flag `--jinja`.
- Soporte de tool calling: no disponible como capacidad documentada del modelo base (solo aparece en la composicion del corpus de calibracion).
- Soporte de agentes y multi-step reasoning: no disponible de forma especifica; el razonamiento de tipo think es el unico indicio.
- Capacidades multimodales (vision, audio): no disponibles.

## Casos de uso

- Escritura de ficcion y narrativa larga: con 32.768 tokens de contexto y un ajuste orientado a escritura creativa, el modelo puede mantener coherencia de personajes y arcos narrativos en capitulos completos sin reinyectar el resumen de la trama constantemente.
- Generacion de guiones y dialogos de rol play: el modo "uncensored" y las etiquetas think permiten conversaciones de rol sin rechazos por contenido sensible, en uso privado y con revisión editorial posterior.
- Asistente de redaccion tecnica para desarrolladores hispanohablantes o angloparlantes: con el fichero IQ4_XS (13,28 GB) corre en una GPU de consumo y sirve para resumir documentacion, reescribir comentarios de codigo y traducir notas entre en y zh.
- Prototipado de cadena de razonamiento en local: la cuantizacion imatrix preserva mejor el comportamiento en capas de atencion y MLP, lo que permite evaluar tareas de matematicas y logica (el corpus de calibracion incluye GSM8K) en un puesto de trabajo sin servidor dedicado.
- Base para ajuste fino adicional (LoRA) sobre dominio propio: al ser Apache 2.0 y estar publicado en GGUF, los pesos pueden servir como destino de pruebas, aunque el ajuste fino requiere el modelo original en safetensors.
- Despliegue en Ollama o LM Studio para pruebas de QA internas: el repositorio incluye la plantilla Jinja y el `imatrix.dat`, de modo que la integracion con llama.cpp, Ollama, Jan y Open WebUI se reduce a descargar el fichero y definir el template.
- Generacion aumentada por recuperacion sobre corpus en chino: el soporte declarado de zh y la ventana de 32K permiten inyectar varios fragmentos documentales en dominio chino sin truncar el prompt.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible. La model card no incluye tablas de MMLU, HumanEval, GSM8K ni evaluaciones propias; solo describe el corpus de calibracion de la cuantizacion, que no equivalen a resultados de evaluacion del modelo.

## Requisitos de hardware

- VRAM minima para el fichero `IQ4_XS`: 13,28 GB de pesos, por lo que se recomienda al menos 14-16 GB de VRAM para inferencia completa en GPU.
- GPU de consumo compatibles: RTX 4090 (24 GB) y RTX 3090 (24 GB) cargan el `IQ4_XS` completo con margen para KV cache; tarjetas de 16 GB (RTX 4080, 4060 Ti 16 GB) requieren contexto reducido.
- GPU de datacenter: A100, H100 y L40S sin problemas, con capacidad para ampliar el contexto hasta 32.768 tokens.
- Ejecucion en CPU: viable con llama.cpp y 16 GB o mas de RAM, con throughput notablemente inferior; no se han publicado cifras concretas de latencia ni de tokens por segundo.
- Opciones de despliegue: llama.cpp, Ollama, LM Studio, Jan y Open WebUI; el formato GGUF tambien es compatible con `llama-server`. Los K-quants alternativos (Q8_0, Q6_K, Q5_K_M, Q4_K_M) estan en un repositorio separado del mismo autor.
- Nota sobre la cuantizacion: al ser una cuantizacion i1 (imatrix) de 4 bits, se espera una perdida de calidad menor que en cuantizaciones Q4_K_M sin matriz de importancia, pero el autor no aporta mediciones de perplejidad.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Licencia | Disponibilidad | Notas |
|---|---|---|---|---|---|
| Dolphin-Mistral-GLM-4.7-Flash-24B-Venice-Edition-Thinking-Uncensored-i1-GGUF (este) | 23,57B | 32.768 | apache-2.0 | GGUF (IQ4_XS) | Ajuste uncensored con modo think, en y zh |
| DavidAU/Dolphin-Mistral-GLM-4.7-Flash-24B-Venice-Edition-Thinking-Uncensored | 23,57B | 32.768 | apache-2.0 | Safetensors (modelo original) | Mismo modelo sin cuantizar, necesario para fine-tuning |
| ggufvault/Dolphin-Mistral-GLM-4.7-Flash-24B-Venice-Edition-Thinking-Uncensored-GGUF | 23,57B | 32.768 | apache-2.0 | GGUF K-quants (Q8_0, Q6_K, Q5_K_M, Q4_K_M) | Misma base, cuantizacion estandar sin imatrix |
| dphn/Dolphin-Mistral-24B-Venice-Edition | 23,57B (aproximado) | no disponible | no disponible | safetensors | Estirpe upstream de la que deriva el ajuste |

No se dispone de comparativas cuantitativas de rendimiento frente a alternativas como Mistral Small 3 o Qwen 2.5 32B en la informacion proporcionada; cualquier tabla de MMLU/HumanEval requeriria medir directamente estos modelos.

## Limitaciones y advertencias

- El modelo se define explicitamente como "uncensored": la plantilla de chat predeterminada instruye a responder con independencia de consideraciones eticas, legales o de seguridad. No es apto para despliegue orientado al publico sin una capa de moderacion externa.
- Licencia Apache 2.0 declarada en el repositorio, pero el modelo base mezcla estirpe Dolphin-Mistral (dphn), ajuste DavidAU y destilacion de GLM 4.7 Flash (dataset TeichAI); conviene revisar las condiciones de origen antes de un uso comercial productivo.
- Riesgo de alucinacion no cuantificado: no hay evaluaciones publicadas de fidelidad ni de tasas de error.
- Cobertura idiomatica limitada a en y zh; no consta soporte declarado de castellano, por lo que la calidad en es requeriria evaluacion propia.
- La cuantizacion i1 IQ4_XS introduce degradacion de precision no medida; para tareas sensibles a exactitud numerica se recomienda Q6_K o Q8_0.
- Contexto maximo de 32.768 tokens: modelos superiores en la misma franja (p. ej. arquitecturas de 128K) pueden ser mas adecuados para RAG masivo o analisis de repositorios completos.
- El parametro `temperature=0.15` por defecto es bajo y puede producir respuestas repetitivas en generacion creativa; requiere ajuste manual.
- No hay evidencia documentada de soporte de function calling ni de agentes, por lo que integrarlo en pipelines de herramientas conlleva riesgo de comportamiento impredecible.
- El repositorio solo publica un fichero de cuantizacion (IQ4_XS); los demas niveles estan en un repositorio separado y el autor no garantiza equivalencia entre ellos.

## Enlaces

- Repositorio GGUF: https://huggingface.co/ggufvault/Dolphin-Mistral-GLM-4.7-Flash-24B-Venice-Edition-Thinking-Uncensored-i1-GGUF
- Modelo base: https://huggingface.co/DavidAU/Dolphin-Mistral-GLM-4.7-Flash-24B-Venice-Edition-Thinking-Uncensored
- Estirpe upstream: https://huggingface.co/dphn/Dolphin-Mistral-24B-Venice-Edition
- Repositorio de K-quants estaticos: https://huggingface.co/ggufvault/Dolphin-Mistral-GLM-4.7-Flash-24B-Venice-Edition-Thinking-Uncensored-GGUF
- Fichero recomendado (IQ4_XS): https://huggingface.co/ggufvault/Dolphin-Mistral-GLM-4.7-Flash-24B-Venice-Edition-Thinking-Uncensored-i1-GGUF/resolve/main/Dolphin-Mistral-GLM-4.7-Flash-24B-Venice-Edition-Thinking-Uncensored.i1-IQ4_XS.gguf
- Matriz de importancia: https://huggingface.co/ggufvault/Dolphin-Mistral-GLM-4.7-Flash-24B-Venice-Edition-Thinking-Uncensored-i1-GGUF/blob/main/imatrix.dat
- Dataset de calibracion citado (TeichAI/glm-4.7-2000x): https://huggingface.co/datasets/TeichAI/glm-4.7-2000x
- Dataset de calibracion de la imatrix (OpenHermes): https://huggingface.co/datasets/teknium/OpenHermes-2.5
- Dataset GSM8K: https://huggingface.co/datasets/openai/gsm8k
- Dataset de codigo Python: https://huggingface.co/datasets/iamtarun/python_code_instructions_18k_alpaca
- llama.cpp: https://github.com/ggml-org/llama.cpp
