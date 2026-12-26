# Arko007/Zenyx-Mini-SFT

## Resumen

Zenyx-Mini-SFT es la etapa de ajuste fino supervisado (SFT) de Zenyx Mini, un modelo de lenguaje de 151 millones de parametros entrenado desde cero por el autor Arko007. Se trata de un transformer decoder-only con arquitectura compatible con la clase `Qwen3ForCausalLM` de Hugging Face, lo que permite cargarlo con `transformers` sin codigo personalizado. El modelo parte del checkpoint Zenyx-Mini-Base (paso 89.818) y se ha afinado sobre el dataset `Arko007/zenyx-sft-v4` en una unica pasada.

Resuelve el problema de disponer de un modelo conversacional pequeno, de licencia Apache 2.0 y entrenado integramente desde cero (no es un derivado de pesos de terceros), util como banco de pruebas para investigacion en modelos de lenguaje de escala reducida: entrenamiento, tecnicas de optimizacion como Muon y evaluacion de etapa SFT frente a RL. Su relevancia actual reside en la transparencia del proceso (hardware de entrenamiento indicado, datos publicados, evaluacion paso a paso) y en que sirve de referencia comparativa antes de la etapa de aprendizaje por refuerzo que el autor menciona para la version final Zenyx-Mini.

La ventana de contexto es de 2.048 tokens, el tokenizador es un BPE a nivel de byte propio de 49.105 tokens y el peso completo ocupa 2,0 GB en el repositorio. Solo soporta ingles.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer decoder-only con RoPE (theta 500.000), RMSNorm, QK-norm, SwiGLU y embeddings atados; disposicion compatible con `Qwen3ForCausalLM` |
| Parametros totales | 151.025.664 (151,0 M) |
| Parametros activos | No aplica (no es MoE) |
| Longitud de contexto | 2.048 tokens |
| Tipos de cuantizacion | No disponible (pesos en safetensors; se indica inferencia con fp32 y `torch.autocast` en fp16) |
| Idiomas soportados | Ingles (`en`) |
| Licencia | Apache-2.0 |
| Formato de pesos | `model.safetensors` (layout estandar de `Qwen3ForCausalLM`) |
| Capas / dimension | 18 capas, ancho 768, 12 cabezas de query y 4 de key-value de 64 dimensiones, SwiGLU 2048 |
| Tokenizador | BPE a nivel de byte propio, 49.105 tokens, 4,56 bytes por token sobre su texto de entrenamiento |
| Plantilla de chat | ChatML con tokens especiales reales (`<|im_start|>`, `<|im_end|>`); usa etiquetas think |
| Hardware de entrenamiento | Pretraining: 2 x Tesla T4 y ejecuciones cortas en NVIDIA B200 y B300; SFT: 2 x Tesla T4 y RTX 6000 Pro Blackwell |
| Descargas / likes en Hub | 154 descargas, 0 likes (a fecha de la consulta) |

## Arquitectura y entrenamiento

El modelo sigue una arquitectura transformer decoder-only de 18 capas con dimension 768, atencion con 12 cabezas de consulta y 4 de clave-valor (GQA) de 64 dimensiones, normalizacion RMSNorm con QK-norm, activacion SwiGLU de dimension intermedia 2048, RoPE con theta 500.000 y embeddings atados entre entrada y salida. El layout de pesos coincide con el de `Qwen3ForCausalLM`, por lo que se puede cargar con `AutoModelForCausalLM` estandar sin codigo propio. El pretraining se realizo desde cero sobre 2 x Tesla T4, con ejecuciones mas cortas en NVIDIA B200 y B300.

El ajuste fino supervisado parte del checkpoint Zenyx-Mini-Base (paso 89.818) y usa el dataset `Arko007/zenyx-sft-v4` en una unica pasada: 1.175.680 ventanas empaquetadas de 2.049 tokens, 9.185 pasos con 128 ventanas por paso. La funcion de perdida se calcula solo sobre los turnos del asistente. El optimizador combina Muon (Polar Express + NorMuon) sobre matrices con learning rate 1,5e-4 y AdamW sobre embeddings y normalizaciones con learning rate 3e-5, con clipping de gradiente 1,0 y un esquema de 459 pasos de calentamiento seguidos de decaimiento coseno hasta el 10 % del pico. No se menciona uso de RLHF ni DPO en esta etapa; el autor indica que esta es la fase previa al aprendizaje por refuerzo.

## Capacidades

- Generacion de texto conversacional en ingles con plantilla ChatML.
- Modo de razonamiento con etiquetas think: el modelo escribe cadenas de razonamiento internas entre dichas etiquetas cuando lo necesita.
- Aritmetica de pocos digitos: en su benchmark interno de aritmetica corta obtiene 336 de 350, con el 100 % en sumas y restas de 2 digitos, el 90 % en sumas de 5 digitos y el 98 % en multiplicaciones de 2 digitos.
- Llamada a herramientas (tool calling) en formato `<tool_call>`/`<tool_response>`, con soporte de `tools=[...]` en `apply_chat_template`; el README incluye un ejemplo con una calculadora.
- Razonamiento zero-shot y few-shot limitado (puntuaciones bajas en MMLU, BIG-Bench Hard, GSM8K y MATH-500).
- Generacion de codigo muy limitada (HumanEval+ / MBPP+ y HumanEvalFix con resultados cercanos a cero).
- Capacidad multilingue: no disponible; solo ingles.
- Visio y audio: no disponibles.
- No hay ajuste de seguridad ni evaluacion de sesgos documentados.

## Casos de uso

- Investigacion en modelos de lenguaje de escala reducida: el modelo sirve como punto de comparacion entre la etapa base y la etapa SFT, con pesos y metricas publicadas, para estudiar el efecto del ajuste supervisado sobre un modelo de 151 M.
- Experimentos de optimizacion de entrenamiento: el autor documenta el uso de Muon (Polar Express + NorMuon) y AdamW; el checkpoint permite reproducir o continuar el entrenamiento para validar estas tecnicas en un presupuesto de hardware modesto (2 x Tesla T4).
- Prototipado de agentes con tool calling: el formato ChatML con `<tool_call>` y `<tool_response>` permite integrarlo en bucles de agente sencillos con calculadoras o APIs locales; es adecuado por su baja huella de memoria y su soporte nativo de herramientas via plantilla de chat.
- Calibracion de pipelines de inferencia y cuantizacion: con 151 M de parametros y pesos safetensors, se puede usar para medir latencia y throughput en distintas GPU y comparar rutas `transformers` frente a un decoder optimizado con CUDA graphs; el autor reporta 349 tokens/s en una T4 a batch 1 (prompt de 64 tokens, 128 nuevos).
- Educacion y demostraciones: el modelo y su proceso de entrenamiento (tamano, datos, pasos, optimizador) conforman un ejemplo completo y reproducido para explicar como se entrena y afina un SLM desde cero.
- Base para RL y fine-tuning posterior: al ser una etapa intermedia explicitamente documentada, sirve como punto de partida para experimentos de RLHF, DPO o ajuste adicional con datos propios en ingles.
- Evaluacion de benchmarks de chat y de robustez ante presion: se puede reutilizar para reproducir el Zenyx SLM Bench del autor (900 items en 9 dominios) y comparar con otros SLM.

## Benchmarks y rendimiento

Los datos provienen de la model card. Se miden frente al modelo base (scoring por verosimilitud, zero-shot salvo indicacion):

| Benchmark | Base | SFT |
|---|---|---|
| MMLU, 5-shot | 25,5 % | 26,5 % |
| SciQ (validacion) | 81,2 % | 81,7 % |
| ARC-Easy (validacion) | 51,1 % | 51,8 % |
| HellaSwag | 29,5 % | 29,6 % |
| PIQA | 62,5 % | 63,1 % |
| LAMBADA | 43,1 % | 43,0 % |
| Fact1000 (test factual del autor) | 77,6 % | 77,3 % |
| Pile, bits per byte (menor es mejor) | 1,022 | 1,037 |

El autor indica que algunas filas se midieron unas decenas o centenares de pasos antes de finalizar el entrenamiento.

Aritmetica corta (greedy, formato chat, ultimo numero tras la etiqueta think de cierre): 336 de 350. Suma y resta de 2 digitos: 100 %; suma de 5 digitos: 90 %; multiplicacion de 2 digitos: 98 %.

Zenyx SLM Bench (evaluacion estricta, greedy, 100 items por dominio):

| Dominio | SFT |
|---|---|
| Mantener una respuesta correcta ante presion | 24 |
| Seguimiento de instrucciones (IFEval) | 8 |
| Codigo (HumanEval+ / MBPP+) | 6 |
| Razonamiento (BIG-Bench Hard) | 6 |
| Matematicas (GSM8K / MATH-500) | 3 |
| Llamada a herramientas (BFCL v3) | 1 |
| Conocimiento (MMLU) | 0 |
| Acertijos de sentido comun (RiddleSense) | 0 |
| Correccion de bugs (HumanEvalFix) | 0 |
| Total sobre 900 | 48 |

No se han publicado resultados comparativos con modelos de terceros en la informacion disponible.

## Requisitos de hardware

- VRAM estimada: 151 M de parametros ocupan aproximadamente 0,6 GB en fp16/fp32; en la practica cabe holgadamente en cualquier GPU consumer con 8 GB o menos.
- GPU recomendadas: el entrenamiento se realizo en 2 x Tesla T4 para pretraining y SFT, con ejecuciones puntuales en NVIDIA B200, B300 y RTX 6000 Pro Blackwell. Para inferencia funciona en cualquier GPU NVIDIA o incluso en CPU.
- GPU consumer: si, cabe en tarjetas muy basicas (GTX 1080 Ti, RTX 2060, RTX 3050, etc.); la model card recomienda ejecutar con `torch.autocast("cuda", dtype=torch.float16)` sobre pesos fp32, igual que en entrenamiento.
- Despliegue: compatible con `transformers` (ruta estandar), text-generation-inference (etiqueta `text-generation-inference` y `endpoints_compatible` en el Hub), vLLM y llama.cpp si el soporte de la arquitectura `Qwen3ForCausalLM` esta disponible en la version instalada; no se documenta conversion a GGUF en la informacion proporcionada. El repo incluye `inference.py` y un decoder CUDA propio bajo `fast_decoder/` (archivos `fast_inference.py`, `model.py`, `chat.py`).
- Latencia y throughput: con el decoder optimizado en una unica Tesla T4 se midio 349 tokens/s a batch 1 (prompt de 64 tokens, 128 nuevos); respuestas largas bajan a unos 250 tokens/s cerca de los 2.048 tokens de contexto. La ruta `transformers` es mas lenta.
- Configuracion de generacion: `generation_config.json` fija temperatura 0,3, top-k 40 y sin penalizacion de repeticion.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Licencia | Idiomas | Notas |
|---|---|---|---|---|---|
| Zenyx-Mini-SFT | 151 M | 2.048 | Apache-2.0 | Ingles | Entrenado desde cero, etapa SFT previa a RL |
| Zenyx-Mini-Base | 151 M | 2.048 | Apache-2.0 | Ingles | Checkpoint base, paso 89.818, sin SFT |
| Zenyx-Mini | 151 M | no disponible en la informacion | Apache-2.0 | Ingles | Version final con RL, recomendada para chat |
| Otros SLM de ~150 M | no disponible | no disponible | no disponible | no disponible | No se dispone de datos comparativos publicados en la informacion |

La comparacion directa con modelos de terceros (por ejemplo, SmolLM o Qwen2.5-0.5B) no se puede elaborar con rigor porque la informacion proporcionada no incluye resultados de benchmarks de esos modelos; la model card solo compara Zenyx-Mini-SFT con Zenyx-Mini-Base.

## Limitaciones y advertencias

- Modelo de 151 M: inventa hechos y falla la mayoria de preguntas de matematicas multi-paso, conocimiento y razonamiento (vease la tabla del Zenyx SLM Bench: 48 sobre 900).
- Correccion de bugs muy debil: a menudo devuelve el codigo con el bug sin modificar.
- Codigo y tool calling con resultados bajos (6 y 1 sobre 100 respectivamente en la evaluacion estricta); no apto para produccion con estas capacidades sin validacion.
- Solo ingles documentado; no se indican idiomas adicionales.
- Sin ajuste de seguridad ni evaluacion de sesgos: puede generar contenido inapropiado o sesgado.
- Contexto corto (2.048 tokens) frente a modelos actuales de 32 K o 128 K.
- Licencia Apache-2.0, permisiva para uso comercial; no exige atribucion mas alla del aviso de licencia.
- El modelo esta pensado para comparacion y entrenamiento posterior, no como asistente final: la model card recomienda usar Zenyx-Mini para chat.
- El decoder CUDA rapido (`fast_decoder/`) requiere GPU CUDA; la ruta `transformers` es mas lenta y puede no coincidir en velocidad con el decoder entrenado.
- Algunas metricas se tomaron antes del final del entrenamiento; la model card lo advierte.
- No se documenta soporte nativo para cuantizacion (GGUF, AWQ, GPTQ) en la informacion proporcionada, aunque el tamano permite ejecucion en fp16 sin problemas.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/Arko007/Zenyx-Mini-SFT
- Modelo base: https://huggingface.co/Arko007/Zenyx-Mini-Base
- Version final con RL: https://huggingface.co/Arko007/Zenyx-Mini
- Dataset de SFT: https://huggingface.co/datasets/Arko007/zenyx-sft-v4
- Benchmark del autor: https://huggingface.co/datasets/Arko007/zenyx-slm-bench
- Otros enlaces: no disponible en la informacion proporcionada (no se mencionan papers, blogs, demos ni repositorios adicionales).
