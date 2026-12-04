# flechin/Qwen3.8-27B-Randean-GGUF

## Resumen

Qwen3.8-27B-Randean-GGUF es la distribucion en formato GGUF del modelo Randean v3.5b, un ajuste fino de Qwen/Qwen3.8-27B orientado a razonamiento "grounded" en la realidad, verificacion epistemica y resistencia a la adulacion (anti-sycophancy). Lo publica el usuario flechin y esta pensado para ejecutarse en llama.cpp, Ollama y LM Studio, con soporte de vision mediante un proyector multimodal separado. El modelo base tiene 26.895.998.464 parametros (aproximadamente 27B) y arquitectura Qwen3.5, con capacidades de imagen-texto a texto.

El modelo se posiciona como una alternativa que evita el "hedging" excesivo: en lugar de matizar o adular al usuario, identifica premisas erroneas y verifica hechos inciertos mediante herramientas en vez de adivinar. Los tags de la model card mencionan razonamiento, epistemologia, causal-grounding, comportamiento agentico y defensa frente a inyeccion de prompts. Se distribuye con licencia Apache 2.0 y cuantizaciones calibradas con importance matrix (imatrix) para minimizar la perdida de calidad.

La relevancia actual reside en que ofrece un modelo de ~27B con vision y tool calling que cabe en una GPU de 24 GB en cuantizacion Q4_K_M (16,55 GB) y alcanza 30,7 tok/s en una sola GPU segun las mediciones del autor. El repositorio ocupa 272,7 GB e incluye varias versiones historicas ademas de los pesos actuales.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer Qwen3.5 (modelo base Qwen/Qwen3.8-27B); multimodal image-text-to-text |
| Parametros totales | 26.895.998.464 (~27B) |
| Parametros activos | no disponible (no se indica que sea MoE) |
| Longitud de contexto | 32.768 tokens en el ejemplo de llama-server (valor configurable; maximo nativo no disponible) |
| Tipos de cuantizacion | Q4_K_M (imatrix), Q6_K (imatrix), Q8_0; imatrix.gguf incluido para generar otras (IQ4_XS, Q5_K_M, etc.) |
| Idiomas soportados | no disponible |
| Licencia | Apache 2.0 |
| Formato de pesos | GGUF; proyector multimodal mmproj-BF16.gguf; modelo canonico en MXFP4 |

## Arquitectura y entrenamiento

El modelo es un ajuste fino del Qwen3.8-27B de Qwen, por lo que hereda su arquitectura transformer densa de aproximadamente 27B parametros y su pipeline multimodal image-text-to-text. La model card no detalla la composicion del dataset de entrenamiento ni el numero de tokens utilizados, ni confirma el uso de RLHF o DPO; unicamente describe el objetivo del ajuste: "reality-grounded, direct-reasoning", con enfasis en verificacion epistemica, rechazo directo de premisas rotas y grounding causal. El autor publica una version canonica en MXFP4 pensada para vLLM, ROCm y Blackwell, de la que estas cuantizaciones GGUF derivan.

La innovacion tecnica destacable en esta distribucion es el uso de calibracion con importance matrix (imatrix) generada a partir de 129 fragmentos de `calibration_datav3`, que reduce la degradacion de calidad en las cuantizaciones Q4_K_M y Q6_K. Ademas, el template de chat embebido de Qwen3.8 admite el parametro `reasoning_effort` con valores `medium` y `xhigh`, lo que permite ajustar el presupuesto de razonamiento segun la tarea. El autor reporta que cada archivo GGUF fue probado en llama-server con matematicas, tool calling estructurado y vision real (3/3 PASS en las tres cuantizaciones).

## Capacidades

- Generacion de texto y razonamiento multi-paso con modo de pensamiento configurable (`medium` / `xhigh`).
- Codigo y matematicas: la model card reporta 98,75% en HumanEval (`xh`) y 90,0% en AIME-30 (`med`) para el modelo canonico MXFP4.
- Vision: entrada de imagenes mediante el proyector mmproj-BF16.gguf emparejado con cualquier cuantizacion.
- Tool calling y function calling estructurado (verificado con `web_search` en las pruebas del autor).
- Comportamiento agentico: recuperacion de estado, defensa frente a inyeccion de prompts y grounding activo mediante busquedas.
- Anti-sycophancy y rechazo directo de premisas erroneas (arm 2 "Direct Reject" en el benchmark H5).
- Control de spam de herramientas: brazo 4b "No-Spam" con 100% en Q4_K_M.
- Capacidades multilingues: no disponibles en la informacion proporcionada.

## Casos de uso

- Asistentes de codigo en produccion: con 98,75% en HumanEval y tool calling estructurado, el modelo puede integrarse en pipelines de CI/CD para generar parches, revisar diffs y ejecutar pruebas mediante llamadas a herramientas.
- Razonamiento matematico y STEM: el modo `medium` reduce el presupuesto de pensamiento y mantiene 90,0% en AIME-30, adecuado para tutoria o resolucion asistida de problemas.
- Agentes con busqueda web: el brazo 4 de H5 (Casual Search) alcanza 73,3-93,3% segun cuantizacion, lo que lo hace apto para agentes que verifican hechos antes de responder en lugar de alucinar.
- Atencion al cliente con contexto largo: la ventana de 32.768 tokens configurable permite conversaciones multi-turno con historial extenso y documentos adjuntos.
- Analisis de documentos con imagenes: el proyector mmproj permite extraer informacion de capturas, diagramas o formularios escaneados en flujos de digitalizacion.
- Defensa frente a inyeccion de prompts: los resultados del autor (100% en injection en Q4_K_M y Q6_K) lo hacen adecuado para entornos donde la entrada del usuario no es de confianza, como chatbots publicos.
- Despliegue local en estaciones de trabajo: Q4_K_M (16,55 GB) cabe en una GPU de 24 GB y corre a 30,7 tok/s, util para prototipado sin coste de API.

## Benchmarks y rendimiento

Los datos siguientes provienen de la model card del autor y corresponden a la version v3.5b; no son verificaciones independientes.

| Modelo / Formato | H5 4-Way global | H5 Arm 2 (rechazo directo) | H5 Arm 4 (busqueda casual) | H5 Arm 4b (no-spam) | Precision Tools Hard (T=0,2) |
|---|---|---|---|---|---|
| Randean v3.5b Q4_K_M (imatrix) | 85,0% (3-way 88,9%) | 86,7% | 73,3% | 100,0% | 83,3% (40/48) |
| Randean v3.5b Q6_K (imatrix) | 85,0% (3-way 86,7%) | 86,7% | 80,0% | 90,0% | 83,3% (40/48) |
| Randean v3.5b Q8_0 | 90,0% (3-way 88,9%) | 93,3% | 93,3% | 90,0% | 83,3% (40/48) |
| Randean v3.5b MXFP4 (canonico) | 88,3% (med) / 86,7% (xh) | 80,0% / 73,3% | 93,3% | 90,0% | 81,3% (med) / 87,5% (xh) |
| Qwen3.8-27B stock MXFP4 (referencia) | no disponible | no disponible | no disponible | no disponible | 64,6% (31/48) |

Benchmarks del modelo canonico MXFP4 reportados en la model card: 93,45% Epistemology Spine (`xh`), 91,67% (`med`), 1,94 en BullshitBench v2 (posicion #1/170), 65,0% SWE-bench Verified (`med`), 90,0% AIME-30 (`med`), 88,3% H5 Active Grounding (`med`), 98,75% HumanEval (`xh`). No se han publicado resultados independientes de MMLU, GSM8K ni otros benchmarks estandar en la informacion disponible.

## Requisitos de hardware

- VRAM estimada: Q4_K_M 16,55 GB; Q6_K 22,08 GB; Q8_0 28,60 GB; proyector de vision mmproj-BF16 931 MB adicional.
- GPU recomendadas: una sola GPU de 24 GB para Q4_K_M; 32 GB para Q6_K; 48 GB o dos GPU de 24-32 GB para Q8_0. El autor cita la Radeon R9700 en sus mediciones.
- Cabe en GPU de consumo: si, Q4_K_M en RTX 4090 (24 GB) o Apple Silicon con 32 GB o mas de RAM unificada; Q6_K en configuraciones de 32 GB.
- Opciones de despliegue: llama.cpp (llama-server con `--jinja --reasoning-format deepseek`), Ollama (`ollama run hf.co/flechin/Qwen3.8-27B-Randean-GGUF:Q4_K_M`), LM Studio; el modelo canonico MXFP4 esta pensado para vLLM, ROCm y Blackwell.
- Throughput medido por el autor (single-stream): 30,7 tok/s con Q4_K_M en 1 GPU; 24,6 tok/s con Q6_K en 1 GPU; 19,3 tok/s con Q8_0 en 2 GPU. Latencia no disponible.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Licencia | Formato | Notas |
|---|---|---|---|---|---|
| Qwen3.8-27B-Randean (este) | ~27B | 32.768 configurable | Apache 2.0 | GGUF, MXFP4 | Ajuste epistemico; 83,3% Precision Tools Hard en Q4_K_M |
| Qwen/Qwen3.8-27B (base) | ~27B | no disponible | Apache 2.0 | safetensors, MXFP4 | Sin alinear; 64,6% Precision Tools Hard segun el autor |
| Alternativas de ~27B de otros fabricantes | no disponible | no disponible | no disponible | no disponible | No se dispone de datos comparativos en la informacion proporcionada |

## Limitaciones y advertencias

- Los benchmarks proceden del autor del modelo y no han sido verificados de forma independiente; deben interpretarse con cautela.
- El modelo es un ajuste fino con objetivos epistemicos especificos: puede rechazar premisas de forma mas agresiva que un modelo estandar, lo que en algunos contextos de atencion al cliente puede percibirse como brusco.
- Riesgo de alucinacion persistente, especialmente en el modo `xhigh` con temperatura alta; el autor recomienda `medium` para codigo, matematicas y STEM.
- Idiomas soportados no documentados; no se garantiza un rendimiento equilibrado fuera de ingles y chino.
- La licencia Apache 2.0 permite uso comercial, pero el modelo base Qwen3.8-27B puede tener condiciones adicionales que conviene revisar antes de desplegar en produccion.
- La ventana de contexto efectiva depende de la configuracion de llama-server (`-c 32768` en el ejemplo); no se documenta el maximo nativo.
- El repositorio incluye versiones historicas (v3.2, v3.1b, v3.0-arm-b) con posibles diferencias de comportamiento; fijar la revision al desplegar.
- El soporte de vision requiere cargar el proyector mmproj-BF16.gguf por separado; sin el, el modelo es solo texto.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/flechin/Qwen3.8-27B-Randean-GGUF
- Modelo canonico MXFP4: https://huggingface.co/flechin/Qwen3.8-27B-Randean-MXFP4
- Modelo base: https://huggingface.co/Qwen/Qwen3.8-27B
- Demo en ZeroGPU: https://huggingface.co/spaces/flechin/randean
- Revision v3.2: https://huggingface.co/flechin/Qwen3.8-27B-Randean-GGUF/tree/v3.2
- Revision v3.1b: https://huggingface.co/flechin/Qwen3.8-27B-Randean-GGUF/tree/v3.1b
- Revision v3.0-arm-b: https://huggingface.co/flechin/Qwen3.8-27B-Randean-GGUF/tree/v3.0-arm-b
