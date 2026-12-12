# headroomlabs/LeanQwen-35B-A3B-GGUF

## Resumen

LeanQwen-35B-A3B es un ajuste fino de Qwen4-35B-A3B desarrollado por Headroom (headroomlabs) orientado especificamente a tareas de agente de programacion. El objetivo del modelo es resolver tareas de codificacion agentica con menos turnos de interaccion y menos tokens de razonamiento que el modelo base, reduciendo asi el coste y la latencia en pipelines de agentes. El entrenamiento se realizo con un LoRA de rango 16 sobre las proyecciones de atencion, atencion lineal y expertos compartidos, fusionado en fp32 con los pesos base antes de la cuantizacion.

El repositorio publicado contiene unicamente cuantizaciones GGUF para llama.cpp y runtimes compatibles, y es solo texto: la torre de vision del modelo base no esta incluida. El modelo base es un MoE de Qwen con 56.376.690.560 parametros totales (la nomenclatura comercial habla de 35B-A3B, es decir, 35B totales con 3B activos, aunque el dato real de safetensors es de 56,4B totales). Los expertos enrutados, el router, los embeddings y la LM head permanecen sin cambios respecto al base.

La relevancia actual del modelo radica en su propuesta de eficiencia: segun las mediciones del autor, reduce un 48% los tokens de razonamiento, un 41% los tokens totales generados y un 35% el coste por tarea resuelta frente al Qwen4 base, manteniendo una tasa de resolucion dentro del ruido estadistico. Es una opcion a considerar para despliegues de agentes de codigo en local con llama.cpp u Ollama.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer MoE con atencion lineal (hibrida), derivada de Qwen4-35B-A3B |
| Parametros totales | 56.376.690.560 |
| Parametros activos | no disponible (nomenclatura comercial: 3B activos) |
| Longitud de contexto | 32.768 tokens (configuracion recomendada en llama.cpp; contexto nativo del base no disponible) |
| Tipos de cuantizacion | Q4_K_M, Q8_0, IQ4_NL (imatrix) |
| Idiomas soportados | no disponible |
| Licencia | Apache-2.0 |
| Formato de pesos | GGUF (safetensors solo en el modelo base) |

## Arquitectura y entrenamiento

El modelo parte de Qwen4-35B-A3B, una arquitectura Mixture of Experts que combina proyecciones de atencion clasica con proyecciones de atencion lineal (tensores `ssm_*`), expertos compartidos (`*_shexp`), tensores de hiperconexion (`hc_*`) y proyecciones de embedding por capa. El ajuste fino consistio en un LoRA de rango 16 aplicado sobre las proyecciones de atencion, atencion lineal y expertos compartidos, entrenado sobre ejecuciones de agente ya resueltas generadas por profesores Qwen4 y DeepSeek V4. El LoRA se fusiono en fp32 con los pesos base antes de cuantizar; los expertos enrutados, el router, los embeddings y la LM head no se modificaron.

La cuantizacion IQ4_NL utiliza una importance matrix calculada sobre aproximadamente 430K tokens: texto general (conjunto publico de calibracion mas WikiText-2 train) y 150 conversaciones de agente de codigo renderizadas con la plantilla de chat de Qwen4. El 99,95% de las ranuras de expertos enrutados recibieron datos de calibracion. En esta cuantizacion, los expertos enrutados se mantienen en IQ4_NL ponderado por la imatrix, mientras que las proyecciones de atencion, atencion lineal, expertos compartidos, hiperconexion, embeddings de token y cabeza de salida se mantienen en Q8_0; el router MoE y las normas quedan en F32. No se documenta el uso de RLHF o DPO en la informacion disponible.

## Capacidades

- Generacion de texto y razonamiento con modo de pensamiento (etiquetas think), compatible con `--reasoning-format deepseek` en llama.cpp.
- Resolucion de tareas de agente de programacion: correccion de bugs, edicion multi-archivo y ejecucion de herramientas en entornos como OpenCode.
- Soporte de tool calling y function calling a traves de la plantilla de chat de Qwen4 incluida en el GGUF.
- Razonamiento multi-paso y uso de agentes con menos turnos de interaccion que el modelo base.
- Generacion de codigo en multiples lenguajes (heredada del modelo base; no se detalla la lista).
- Capacidades multilingues: no disponible (los idiomas no estan documentados).
- Vision: no disponible en estos GGUF; la torre de vision del base no se incluye.

## Casos de uso

- Correccion automatica de bugs en produccion: el modelo esta entrenado sobre ejecuciones de agente resueltas y reduce un 21% las llamadas al modelo y un 48% los tokens de razonamiento, lo que lo hace adecuado para pipelines de CI que lanzan agentes sobre issues etiquetados como bug.
- Agente de codigo en local con Ollama o LM Studio: el GGUF Q4_K_M (36,1 GB) permite desplegar un agente de programacion en una estacion de trabajo con GPU de 48 GB o con descarga parcial a CPU, sin depender de APIs externas.
- Asistente de refactorizacion multi-archivo: con 32K de contexto y soporte de tool calling, puede leer varios ficheros, aplicar parches y verificar el resultado dentro del mismo bucle de agente.
- Automatizacion de revision de codigo: integrado en un servidor compatible con OpenAI (`llama-server`), puede conectarse a herramientas de revision que invocan el endpoint `/v1` y procesar diffs con contexto de repositorio.
- Reduccion de coste en agentes hosted: segun el autor, el coste por tarea resuelta baja un 35% frente al base; es util para equipos que sirven agentes de codigo a traves de vLLM con el adaptador sin fusionar.
- Generacion de tests y parches en entornos de integracion continua: la menor latencia (26% menos tiempo medio por tarea, 39% menos en p90) encaja en pipelines con timeouts ajustados.
- Prototipado de agentes de codigo en investigacion: al ser Apache-2.0 y estar disponible en GGUF, permite experimentar con cuantizaciones de 4 bits y comparar perplejidad y calidad frente al base.

## Benchmarks y rendimiento

Resultados medidos por el autor sobre 80 tareas de correccion de bugs retenidas, con el agente OpenCode y un intento por tarea. Los datos provienen del base en bf16 con el LoRA sin fusionar servido con vLLM, no de los GGUF.

| Metrica (media por tarea) | Qwen4-35B-A3B | LeanQwen-35B-A3B | Cambio |
|---|---|---|---|
| Tareas resueltas | 73,6% | 76,3% | dentro del ruido (IC 95% ratio 0,96-1,13x) |
| Llamadas al modelo | 41,5 | 33,0 | -21% |
| Tokens de razonamiento | 25,0K | 12,9K | -48% |
| Tokens de salida visibles | 8,8K | 7,0K | -20% |
| Tokens generados totales | 33,8K | 19,9K | -41% |
| Tokens de entrada | 3,0M | 1,7M | -43% |
| Coste por tarea | 0,0266 $ | 0,0179 $ | -33% |
| Coste por tarea resuelta | 0,0361 $ | 0,0235 $ | -35% (IC 95% -25% a -43%) |
| Tiempo por tarea (media) | 10,7 min | 7,9 min | -26% |
| Tiempo por tarea (p90) | 25,7 min | 15,7 min | -39% |

Calidad de cuantizacion (perplejidad con llama.cpp, contexto 512, ~25K tokens retenidos por conjunto; KLD y coincidencia de token superior frente a Q8_0):

| Cuantizacion | Tamano | PPL WikiText-2 test | PPL tareas de agente retenidas | Mismo token superior vs Q8_0 (wiki / agente) | KLD percentil 99 (wiki / agente) |
|---|---|---|---|---|---|
| Q8_0 | 60,0 GB | 6,543 | 3,066 | — | — |
| Q4_K_M | 36,1 GB | 6,695 (+2,3%) | 3,159 (+3,0%) | 85,8% / 90,9% | 1,19 / 0,76 |
| IQ4_NL (imatrix) | 35,8 GB | 6,614 (+1,1%) | 3,079 (+0,4%) | 90,1% / 94,7% | 0,57 / 0,30 |

## Requisitos de hardware

- VRAM estimada: Q4_K_M ocupa 36,1 GB y IQ4_NL 35,8 GB; Q8_0 ocupa 60,0 GB. Hay que anadir el espacio de cache KV para el contexto configurado (32K recomendado).
- GPU recomendadas: A100 80 GB o H100 para Q8_0 con contexto completo; A100 40 GB, L40S 48 GB o RTX 6000 Ada para las cuantizaciones de 4 bits.
- GPU de consumo: Q4_K_M e IQ4_NL no caben en GPUs de 24 GB (RTX 4090, 3090) sin descarga parcial a CPU mediante `--n-gpu-layers`; con 32 GB (RTX 5090) el margen es muy ajustado y el contexto se vera limitado.
- Opciones de despliegue: llama.cpp (`llama-server`, `llama-cli`), Ollama (via Modelfile), LM Studio, y cualquier runtime compatible con GGUF. Para el adaptador sin fusionar, vLLM con el base bf16.
- Latencia y throughput: no se publican tokens por segundo de los GGUF. El autor reporta tiempos por tarea del modelo servido en vLLM (7,9 min de media, 15,7 min en p90) bajo una carga aproximadamente 2x superior a la del base.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Enfoque | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| LeanQwen-35B-A3B | 56,4B totales (MoE) | 32K recomendado | Agente de codigo eficiente | Apache-2.0 | GGUF en Hugging Face |
| Qwen4-35B-A3B (base) | 56,4B totales (MoE) | no disponible | Modelo generalista multimodal | Apache-2.0 | Pesos completos y GGUF de terceros |
| DeepSeek V4 (profesor) | no disponible | no disponible | Modelo generalista usado como profesor | no disponible | no disponible |

La comparacion cuantitativa disponible se limita al base Qwen4: LeanQwen resuelve un 76,3% frente a un 73,6% (dentro del ruido) con un 41% menos de tokens generados y un 35% menos de coste por tarea resuelta. No hay datos publicados frente a otros modelos de la misma categoria en la informacion disponible.

## Limitaciones y advertencias

- Los resultados del benchmark provienen de un unico repositorio de codigo, con un solo intento por tarea; la diferencia en tasa de resolucion esta dentro del ruido estadistico.
- Los GGUF no se reevaluaron en el benchmark; solo se hizo una prueba de humo de Q4_K_M con llama.cpp.
- El modelo es solo texto: no admite entrada de imagen ni video.
- El ajuste fino esta orientado a codificacion agentica; el comportamiento en otras tareas no se ha medido y puede degradarse respecto al base.
- Parte de la ventaja de IQ4_NL en el conjunto de agente puede deberse a que ese conjunto se parece a las conversaciones de calibracion; el texto de calibracion no se publica.
- El contexto recomendado en los comandos de ejemplo es de 32K; no se documenta el contexto nativo maximo del base.
- Riesgo de alucinacion y sesgos: no documentados por el autor; al ser un fine-tune sobre Qwen4, hereda los sesgos del base, no disponibles en esta ficha.
- Licencia Apache-2.0, igual que el base, lo que permite uso comercial sin restricciones adicionales documentadas; conviene verificar los terminos del modelo base Qwen4 por si existieran condiciones adicionales no reflejadas aqui.
- El repositorio pesa 132,3 GB; la descarga de Q8_0 requiere bajar la carpeta completa de dos partes y cargar la primera con `-00001-of-00002`.

## Enlaces

- Repositorio Hugging Face: https://huggingface.co/headroomlabs/LeanQwen-35B-A3B-GGUF
- Modelo base: https://huggingface.co/Qwen/Qwen4-35B-A3B
- Matriz de importancia publicada: https://huggingface.co/headroomlabs/LeanQwen-35B-A3B-GGUF/blob/main/LeanQwen-35B-A3B.imatrix.gguf
- llama.cpp: https://github.com/ggml-org/llama.cpp
- Ollama: https://ollama.com
- LM Studio: https://lmstudio.ai
