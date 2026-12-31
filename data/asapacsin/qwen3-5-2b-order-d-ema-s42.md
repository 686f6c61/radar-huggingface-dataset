# Asapacsin/qwen3.5-2b-order-d-ema-s42

## Resumen
`qwen3.5-2b-order-d-ema-s42` es un modelo multimodal de 2.213.241.664 parámetros derivado de `Qwen/Qwen3.5-2B` (familia Qwen3.5, desarrollada por Alibaba Qwen). Lo publica Pascal Wong (usuario `Asapacsin`) como resultado de un experimento de post-entrenamiento orientado a agentes: primero un SFT de pesos completos sobre trayectorias de `SmolDataEnvs` y despues un Async GRPO filtrado con un ancla EMA y regularizacion KL Top-32. El modelo resuelve el problema de los agentes pequeños que fallan al gestionar tareas de varios turnos con uso de herramientas y objetivo de respuesta final.

Su relevancia practica es doble. Por un lado, la pipeline es reproducible (codigo en `Asapacsin/agent-post-training-order`) y sirve como receta para adiestrar agentes con presupuesto de computo reducido. Por otro lado, reporta una mejora de 20,29 puntos sobre la base en `SmolDataEnvs@v1.1` (39,14 % frente a 18,85 %), con un salto de 5x en la dificultad Hard (36,76 %). El pipeline declarado es `image-text-to-text`, con pesos en safetensors y 8,9 GB de repositorio.

## Especificaciones tecnicas
| Parametro | Valor |
|---|---|
| Arquitectura | Transformer multimodal de Qwen (familia `qwen3_5`, pipeline image-text-to-text); detalles internos no disponibles |
| Parametros totales | 2.213.241.664 |
| Parametros activos | no disponible |
| Longitud de contexto | no disponible |
| Tipos de cuantizacion | no disponible (pesos publicados en safetensors; el autor no documenta cuantizaciones) |
| Idiomas soportados | no disponible |
| Licencia | apache-2.0 |
| Formato de pesos | safetensors (libreria `transformers`) |

## Arquitectura y entrenamiento
El checkpoint parte de `Qwen/Qwen3.5-2B` y conserva su arquitectura y pesos multimodales, segun indica el pipeline `image-text-to-text` y la etiqueta `base_model:finetune:Qwen/Qwen3.5-2B`. El autor no detalla en la model card la configuracion interna del transformer (capas, dimensiones, mecanismo de atencion) ni la ventana de contexto, por lo que esos datos figuran como no disponibles.

El entrenamiento consta de dos fases documentadas. La etapa 1 (`Group B`) es un SFT de pesos completos sobre 322 trayectorias curadas del conjunto de entrenamiento de `SmolDataEnvs`, con 190.524 tokens de asistente sin máscara, mascara de errores a nivel de paso al estilo SWE-Lego, `max_per_task = 2` al estilo SWE-Gym, `kl_beta = 0.01` con reinicio del ancla por epoca, 3 epocas y semilla 42. La etapa 2 (`D_ema`) aplica filtrado de tareas de varianza cero sobre `Group B` (386 tareas de entrenamiento: 98 Easy, 238 Medium y 50 Hard) y ejecuta 1 epoca (67 pasos) de Async GRPO con `EMATopKAsyncGRPOTrainer`: ancla EMA actualizada en cada paso con $\theta_{\text{ema}} \leftarrow 0.99\,\theta_{\text{ema}} + 0.01\,\theta$, y KL inversa exacta Top-32 más cola con `beta = 0.001`, calculada mediante el `score_ids` del LM-head fusionado de TRL junto con `score_centering=True` nativo. No se documenta uso de RLHF/DPO.

## Capacidades
- Generacion de texto multimodal: el pipeline declarado es `image-text-to-text`, por lo que admite entrada de imagen junto a texto.
- Comportamiento agentico multi-turno: entrenado sobre trayectorias de entorno con pasos, herramienta y respuesta final (6,5 turnos de media en evaluacion).
- Uso de herramientas: el entrenamiento modela llamadas a herramientas del entorno; la tasa de error de herramienta observada es del 83,4 % y la recuperacion de error del 33,9 %.
- Finalizacion formal de tareas: el modelo emite la accion `submit_answer` en el 81,1 % de los episodios (396/488).
- Razonamiento por dificultad: rendimiento diferenciado en tareas Easy (73,61 %), Medium (31,43 %) y Hard (36,76 %).
- Idiomas: no disponible.
- Capacidades especiales: no se documentan modo thinking, audio ni herramientas adicionales fuera del entorno de evaluacion.

## Casos de uso
- Agentes de automatizacion de tareas estructuradas: el modelo esta entrenado para ejecutar bucles de varios turnos dentro de un entorno (6,5 turnos de media) y cerrar con `submit_answer`, lo que encaja en tareas con criterio de finalizacion formal.
- Verificacion de agentes en entornos simulados: util como base para experimentos de post-entrenamiento con GRPO sobre entornos tipo SmolDataEnvs, dado el codigo de reproducibilidad publicado.
- Orquestacion con herramientas ligeras en produccion: al ocupar 2,2B parametros, puede desplegarse en una unica GPU para flujos donde cada llamada a herramienta tiene bajo coste y la latencia importa.
- Investigacion sobre regularizacion KL en RL: el checkpoint sirve de referencia para comparar variantes con y sin ancla EMA frente al companero `Asapacsin/qwen3.5-2b-order-d-s42` (44,88 % global, 38,97 % Hard).
- Analisis de imagenes con consulta textual: gracias al pipeline `image-text-to-text`, puede usarse para preguntas sobre imagenes en entornos de agentes, aunque no hay evaluacion documentada especifica de vision.
- Banco de pruebas de recuperacion de errores: su tasa de recuperacion del 33,9 % lo convierte en un punto de partida para estudiar estrategias de reintento en agentes pequeños.

## Benchmarks y rendimiento
Evaluacion sobre `SmolDataEnvs@v1.1` en modo `eval_verified`, con 61 tareas no vistas y 8 ejecuciones por tarea (488 episodios):

| Metrica | qwen3.5-2b-order-d-ema-s42 | Qwen/Qwen3.5-2B (base) | Diferencia |
|---|---|---|---|
| Precisión global | 39,14 % | 18,85 % | +20,29 pts |
| Easy (n=72) | 73,61 % | no disponible | no disponible |
| Medium (n=280) | 31,43 % | no disponible | no disponible |
| Hard (n=136) | 36,76 % | no disponible (5,0x base) | no disponible |
| Tareas mejores/peores/empate | 39/6/16 | — | — |
| Tasa de error de herramienta | 83,4 % | no disponible | no disponible |
| Recuperacion de error | 33,9 % | no disponible | no disponible |
| Finalizacion `submit_answer` | 81,1 % (396/488) | no disponible | no disponible |
| Turnos medios | 6,5 | no disponible | no disponible |

Intervalo de confianza reportado para la diferencia global: +0,2029 [+0,1393, +0,2664]. No se han publicado resultados de MMLU, HumanEval, GSM8K ni de otros benchmarks estandar en la informacion disponible.

## Requisitos de hardware
- VRAM para inferencia en precisión completa (bf16/fp16): unos 4,4 GB solo de pesos, mas el estado de activaciones KV; las cifras exactas de contexto no estan publicadas (longitud de contexto no disponible).
- VRAM con cuantizacion de 8 bits: aproximadamente 2,2 GB de pesos; con 4 bits, en torno a 1,1 GB de pesos. El autor no publica checkpoints GGUF ni AWQ/GPTQ.
- GPU recomendadas: cabe en tarjetas de consumo como RTX 4090, RTX 3090 o RTX 4080 en bf16 y en precisiones reducidas; para lotes grandes o contextos prolongados conviene A100/H100.
- Cabe en GPU consumer: si, practicamente en cualquier GPU con 8 GB o mas en cuantizaciones de 8 bits o inferiores.
- Opciones de despliegue: `transformers` (es la libreria declarada), junto con `endpoints_compatible`; no se documentan recetas de vLLM, llama.cpp, Ollama ni TGI.
- Latencia y throughput estimados: no disponibles en la informacion proporcionada.

## Comparativa con modelos similares
| Modelo | Parametros | Contexto | Benchmark SmolDataEnvs | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| `Asapacsin/qwen3.5-2b-order-d-ema-s42` | 2,21B | no disponible | 39,14 % global; 36,76 % Hard | apache-2.0 | Hugging Face |
| `Asapacsin/qwen3.5-2b-order-d-s42` | no disponible (misma base de 2B) | no disponible | 44,88 % global; 38,97 % Hard | no disponible en la informacion | Hugging Face |
| `Qwen/Qwen3.5-2B` (base) | ~2B | no disponible | 18,85 % global | no disponible en la informacion | Hugging Face |

El modelo con ancla EMA obtiene 5,74 puntos menos que el companero sin regularizar (`order-d-s42`) y 20,29 puntos más que la base. No se dispone de comparativas con otras familias de modelos de tamaño equivalente en la informacion disponible.

## Limitaciones y advertencias
- Tasa de error de herramienta del 83,4 % en evaluacion: el modelo usa correctamente la interfaz de forma parcial y solo recupera el 33,9 % de los errores.
- Finalizacion incompleta: en el 18,9 % de los episodios no emite `submit_answer`, lo que obliga a timeouts o reintentos en produccion.
- Rendimiento bajo en dificultad Medium (31,43 %), que ademas concentra el mayor volumen de evaluacion (280 de 488 episodios).
- Sesgos: no se documentan analisis de sesgo; el entrenamiento se limita a trayectorias de `SmolDataEnvs`, lo que puede introducir sesgo hacia el formato y las tareas de ese entorno.
- Riesgo de alucinacion: no se mide en la model card; el dominio de entrenamiento es estrecho (322 trayectorias de SFT y 386 tareas filtradas), por lo que la generalizacion fuera de dominio queda sin verificar.
- Longitud de contexto e idiomas no disponibles: no hay garantia documentada de comportamiento multilingue ni de ventanas largas.
- Licencia Apache 2.0: permite uso comercial, pero el modelo base `Qwen/Qwen3.5-2B` tiene sus propios terminos, no verificados en la informacion.
- Repositorio con 0 descargas y 0 intereses en el momento de la consulta: no hay comunidad que haya validado el checkpoint.
- Artefacto de investigacion: existe un companero (`order-d-s42`) con mejores cifras, por lo que este checkpoint es preferible solo si se busca el efecto regularizador concreto del ancla EMA.

## Enlaces
- Hugging Face: https://huggingface.co/Asapacsin/qwen3.5-2b-order-d-ema-s42
- Modelo base: https://huggingface.co/Qwen/Qwen3.5-2B
- Checkpoint comparativo (grupo D sin regularizar): https://huggingface.co/Asapacsin/qwen3.5-2b-order-d-s42
- Codigo y reproducibilidad: https://github.com/Asapacsin/agent-post-training-order
- Perfil del autor en GitHub: https://github.com/Asapacsin
- Perfil del autor en LinkedIn: https://www.linkedin.com/in/pascal-wong-abb77b170/
- Conjunto de datos: https://huggingface.co/datasets/FineEnvs/SmolDataEnvs
