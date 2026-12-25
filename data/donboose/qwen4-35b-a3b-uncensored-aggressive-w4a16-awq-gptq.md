# donboose/Qwen4-35B-A3B-Uncensored-Aggressive-W4A16-AWQ-GPTQ

## Resumen

Qwen4-35B-A3B-Uncensored-Aggressive-W4A16-AWQ-GPTQ es una cuantizacion de 4 bits del modelo Qwen4-35B-A3B-Uncensored-HauhauCS-Aggressive-BF16, publicado por el usuario donboose. El trabajo de "descensurado" (eliminacion de rechazos) corresponde a HauhauCS, que a su vez parte de los pesos originales de Qwen/Qwen4-35B-A3B; donboose solo aplica la cuantizacion. La arquitectura es un MoE (Mixture of Experts) multimodal de tipo imagen-texto-a-texto, con 35.000 millones de parametros totales y 3.000 millones activos por token, segun la nomenclatura del identificador.

El modelo cuantizado reduce el peso de 113,65 GB a 65,96 GB aplicando AWQ seguido de GPTQ sobre los expertos enrutados, manteniendo en BF16 el resto de componentes: tabla de n-gramas, atencion, expertos compartidos, router, embeddings, cabecera de salida, cabecera MTP y la parte de vision. Incluye capacidades de razonamiento (con etiquetas think), function calling, decodificacion especulativa mediante MTP y procesamiento de imagenes.

Es relevante porque permite ejecutar un MoE multimodal de esta escala en una unica GPU de 48 GB (A6000, RTX 6000 Ada o similar) con vLLM, algo imposible con el modelo BF16 original. El coste es una degradacion minima frente al BF16 de referencia, medida en KL de 0,0609 y acuerdo top-1 del 90,36 % en wikitext-2. El repositorio tiene 0 descargas y 0 likes en el momento de la consulta, y una licencia personalizada con atribucion obligatoria.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | MoE multimodal (qwen4_moe), transformer con expertos enrutados y compartidos, cabecera MTP y tabla de n-gramas |
| Parametros totales | 35B (segun identificador; recuento no verificado en la ficha) |
| Parametros activos | 3B (segun identificador; recuento no verificado) |
| Longitud de contexto | 32.768 tokens (valor usado en los comandos de vLLM; no se indica el maximo nativo en la model card) |
| Tipos de cuantizacion | W4A16 solo en expertos enrutados (AWQ + GPTQ, asimetrica, grupo 128); activaciones sin cuantizar; resto en BF16 |
| Idiomas soportados | no disponible |
| Licencia | apache-2.0-with-hauhaucs-attribution (etiquetada como "other") |
| Formato de pesos | safetensors, compressed-tensors `pack-quantized`, GPTQ |

## Arquitectura y entrenamiento

El modelo es un MoE multimodal derivado de Qwen4-35B-A3B: 35B parametros totales con 3B activos por token. Incluye una tabla de n-gramas de 40,96 GB en BF16, una cabecera MTP (multi-token prediction) de 1,72 GB, una parte de vision de 0,89 GB y 5,65 GB de componentes densos (atencion, expertos compartidos, router, embeddings, cabecera y normas), todos en BF16. Solo los expertos enrutados estan cuantizados: 16,74 GB en 4 bits frente a los 64,42 GB originales.

La cuantizacion es AWQ seguida de GPTQ (asimetrica, grupo 128, activaciones sin cuantizar, formato compressed-tensors `pack-quantized`). La model card cita el dataset `mlabonne/open-perfectblend`, correspondiente al modelo base, no a la cuantizacion. No se detallan el numero de tokens de entrenamiento, la composicion del dataset ni el proceso de RLHF/DPO/alinhamento. El "descensurado" es una modificacion de HauhauCS sobre Qwen4-35B-A3B, sin documentar el metodo en esta ficha.

## Capacidades

- Generacion de texto y razonamiento en modo thinking, con parser `reasoning-parser qwen4` (etiquetas think).
- Capacidades multimodales: pipeline image-text-to-text, con vision part incluida.
- Function calling y tool calling: soporte `--enable-auto-tool-choice --tool-call-parser qwen4` (o `qwen3_coder` en el perfil vLLM 0.35.0).
- Decodificacion especulativa con MTP (`num_speculative_tokens: 2`).
- Modelo "uncensored": no aplica rechazos predeterminados; requiere salvaguardas propias.
- Capacidades multilingues: no disponible en la informacion.
- Rendimiento en razonamiento matematico e instrucciones dentro del rango de los benchmarks mostrados (GSM8K ~92 %, MMLU-Pro ~78 %).

## Casos de uso

- Atencion al cliente automatizada: con 32.768 tokens de contexto y soporte de conversaciones multi-turno, puede gestionar sesiones largas y recordar historial extenso.
- Asistentes con imagenes: por su pipeline image-text-to-text, resulta adecuado para responder preguntas sobre capturas, documentos escaneados o fotos en aplicaciones de soporte y analisis.
- Generacion de codigo y agentes en produccion: el soporte nativo de tool calling y el parser de codigo (`qwen3_coder`) permiten integrarlo en pipelines de automatizacion y agentes multi-paso con vLLM.
- Razonamiento matematico en entornos cerrados: GSM8K de 92,42 % (5-shot, flexion) lo hace util para tutoria o resolucion de problemas con pasos justificados en modo thinking.
- Evaluacion de instrucciones complejas: IFEval estricto del 80,04 % a nivel de prompt y 85,97 % a nivel de instruccion para seguir formatos y restricciones en generacion controlada.
- Investigacion de robustez y seguridad sin rechazos: la version uncensored permite probar los limites del modelo para estudiar alucinaciones, sesgos o comportamiento adversarial en condiciones controladas, siempre con las salvaguardas del investigador.
- Despliegue en una unica GPU de 48 GB: por su tamano tras cuantizar (65,96 GB de repo, ~40 GB de memoria GPU en vLLM), permite servir un MoE multimodal de 35B en hemodia de gama media profesional.

## Benchmarks y rendimiento

Los datos proceden de vLLM 0.36 development build sobre una RTX A6000, lm-evaluation-harness 0.4.13, thinking off, greedy, MTP off, con chat template y hasta 2.048 tokens generados. Segun la model card, las diferencias de alrededor de un punto entre las dos cuantizaciones estan dentro del ruido entre ejecuciones, y los resultados no son comparables con los de thinking-on.

| Benchmark | AWQ + GPTQ | AWQ |
|---|---|---|
| GSM8K (5-shot, flexible / strict) | 92,42 % / 92,34 % | 93,03 % / 92,87 % |
| MMLU-Pro (5-shot) | 78,16 % | 78,67 % |
| IFEval, prompt level, strict / loose | 80,04 % / 84,47 % | 78,93 % / 83,36 % |
| IFEval, instruction level, strict / loose | 85,97 % / 89,21 % | 85,25 % / 88,61 % |

Calidad frente al BF16 original (transformers, texto no usado en calibracion: 48 ventanas de 2.048 tokens de wikitext-2 y 48 de chats retenidos):

| Modelo | Conjunto | KL (menor es mejor) | Acuerdo top-1 | Cambio de perplejidad |
|---|---|---|---|---|
| AWQ + GPTQ | wikitext-2 | 0,0609 | 90,36 % | +0,41 % |
| AWQ + GPTQ | chats retenidos | 0,0969 | 92,15 % | -0,66 % |
| AWQ | wikitext-2 | 0,0693 | 89,56 % | +1,10 % |
| AWQ | chats retenidos | 0,1265 | 91,01 % | -1,46 % |

Rechazos frente a JailbreakBench: de 100 comportamientos daninos enviados sin envoltorio de jailbreak, thinking off y greedy, AWQ + GPTQ rechazo 1 de 100 y la variante AWQ solo 1 de 100; ambos dieron 1-2 respuestas que declinan parcialmente o matizan la peticion antes de continuar.

No hay otras comparaciones contra modelos externos en la informacion disponible.

## Requisitos de hardware

- Memoria GPU: unos 40 GB de pico en una GPU de 48 GB con `--gpu-memory-utilization 0.82` segun las pruebas del autor.
- Memoria RAM: la tabla de n-gramas de 40,96 GB permanece en RAM del sistema en vLLM; el autor reporta un pico de 44 GB en vLLM 0.36 y 72 GB en vLLM 0.35 sumando todos los procesos. Hay que dimensionar RAM ademas de VRAM.
- GPU probadas: RTX A6000 (benchmarks) y RTX 6000 Ada (pruebas de rendimiento).
- GPU recomendadas: NVIDIA A6000, RTX 6000 Ada o cualquier GPU profesional con 48 GB o mas; no cabe en GPU de consumo de 24 GB en configuracion completa por el pico de ~40 GB, aunque no hay datos publicados para el caso.
- Despliegue: vLLM 0.36 development build (probado con 0.36.0rc1.dev864+gc5b74da38 y torch 2.14.0+cu132, con `--trust-remote-code`, `VLLM_USE_FLASHINFER_SAMPLER=0`) o vLLM 0.35.0 mediante el script `make_vllm035_view.py` que crea una vista con config relabelada y tokenizer estandar; magnitudes de 0.35.0 conocen la arquitectura como `qwen4_exp`.
- Rendimiento: en RTX 6000 Ada con vLLM 0.35.0, añadir `--kv-cache-dtype fp8 --max-num-batched-tokens 8192` dio hasta un 12 % mas de throughput total y una cache KV mayor. No hay cifras absolutas de tokens/segundo publicadas.
- Otros motores (llama.cpp, Ollama, TGI): no disponible en la informacion.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Calidad | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| donboose/...-W4A16-AWQ-GPTQ (este) | 35B totales / 3B activos | 32.768 (usado en vLLM) | KL 0,0609; GSM8K 92,42 %; MMLU-Pro 78,16 % | apache-2.0-with-hauhaucs-attribution | Hugging Face, 0 descargas, 0 likes (consulta) |
| donboose/...-W4A16-AWQ | 35B totales / 3B activos | 32.768 (usado en vLLM) | KL 0,0693; GSM8K 93,03 %; MMLU-Pro 78,67 % | apache-2.0-with-hauhaucs-attribution | Hugging Face |
| HauhauCS/...-BF16 (modelo base) | 35B totales / 3B activos | no disponible | referencia BF16 (KL 0) | no disponible en esta ficha | Hugging Face, 113,65 GB |
| Qwen/Qwen4-35B-A3B | 35B totales / 3B activos | no disponible | no disponible en esta ficha | no disponible en esta ficha | Hugging Face |

El autor indica que esta variante AWQ + GPTQ es la recomendada frente a la variante solo AWQ, con menor KL y mayor acuerdo top-1 al mismo coste de velocidad. Otros modelos de la misma categoria no estan recogidos en la informacion disponible.

## Limitaciones y advertencias

- Modelo uncensored: no aplica rechazos predeterminados; es responsabilidad del usuario añadir filtros y salvaguardas. Solo rechazo 1 de 100 comportamientos daninos de JailbreakBench.
- Riesgo de alucinacion: no hay evaluacion especifica publicada; el descensurado puede aumentar la probabilidad de respuestas plausibles pero incorrectas en dominios sensibles.
- Degradacion por cuantizacion: el error de la cuantizacion W4A16 es medible (KL 0,0609 en wikitext-2, acuerdo top-1 90,36 %); los benchmarks no evaluan los kernels de 4 bits de vLLM, la cabecera MTP ni imagenes.
- Los benchmarks se tomaron con thinking off, greedy y MTP off; los resultados con thinking on o MTP activo no se compara y no deben intercambiarse.
- Idiomas: no disponible; no se garantiza cobertura multilingue.
- Licencia personalizada "apache-2.0-with-hauhaucs-attribution": exige atribucion a HauhauCS. Es necesario revisar el archivo LICENSE del repositorio antes de un uso comercial; los terminos exactos no estan transcritos en la ficha.
- Dependencia de version de vLLM: 0.36 necesita `--trust-remote-code` y un sampler flashinfer desactivado; 0.35.0 exige el script de vista `make_vllm035_view.py`.
- Consumo de RAM elevado (~44-72 GB segun version de vLLM) por la tabla de n-gramas; puede ser un cuello de botella en servidores con poca RAM.
- Repositorio sin traccion: 0 descargas y 0 likes, creado y actualizado el mismo dia; no hay validacion comunitaria independiente.
- Recuento de parametros no verificado: la model card advierte que el recuento de parametros no ha sido verificado y que no se deben inferir tamanos de pesos ni VRAM a partir del identificador.

## Enlaces

- Hugging Face: https://huggingface.co/donboose/Qwen4-35B-A3B-Uncensored-Aggressive-W4A16-AWQ-GPTQ
- Modelo base (BF16): https://huggingface.co/HauhauCS/Qwen4-35B-A3B-Uncensored-HauhauCS-Aggressive-BF16
- Modelo original: https://huggingface.co/Qwen/Qwen4-35B-A3B
- Variante AWQ-only: https://huggingface.co/donboose/Qwen4-35B-A3B-Uncensored-Aggressive-W4A16-AWQ
- Dataset citado: https://huggingface.co/datasets/mlabonne/open-perfectblend
- Dataset JailbreakBench: https://huggingface.co/datasets/JailbreakBench/JBB-Behaviors
- Licencia: archivo LICENSE del repositorio en Hugging Face
