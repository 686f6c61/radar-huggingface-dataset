# Deham15/Qwen3-1.7B-Base-SFT-SmolTalk

## Resumen
Qwen3-1.7B-Base-SFT-SmolTalk es un modelo de generacion de texto de 1.720.574.976 parametros desarrollado por Deham15, consistente en la primera etapa (supervised fine-tuning) de una reproduccion desde cero del recetario de post-entrenamiento de Tulu 3 (SFT, luego DPO y finalmente GRPO) aplicado sobre el modelo base Qwen/Qwen3-1.7B-Base. La etapa presentada aqui es un full fine-tune sobre 50.000 conversaciones del dataset HuggingFaceTB/smoltalk, con eliminacion de 870 conversaciones mediante decontaminacion de 13-gramas contra todos los conjuntos de evaluacion.

El modelo esta pensado como proyecto de aprendizaje y medicion, no como sustituto del Qwen3-1.7B oficial, que segun la propia model card es claramente superior en casi todos los benchmarks. Su interes radica en que documenta de forma abierta todo el proceso (hiperparametros, tiempos, memoria pico, ablaciones y logs) ejecutado integramente en un portatil Apple M5 Max de 64 GB con MLX y presupuesto cero, lo que lo convierte en una referencia reproducible para quien quiera entender el efecto aislado de la fase SFT.

La arquitectura subyacente es la del transformer Qwen3 base, con pesos en safetensors y compatibilidad con la libreria transformers y con text-generation-inference, ademas de soporte de inferencia en MLX. La licencia es Apache 2.0.

## Especificaciones tecnicas
| Parametro | Valor |
|---|---|
| Arquitectura | Transformer (familia Qwen3), modelo base Qwen/Qwen3-1.7B-Base |
| Parametros totales | 1.720.574.976 |
| Parametros activos | no disponible (no es un modelo MoE) |
| Longitud de contexto | no disponible en la informacion proporcionada |
| Tipos de cuantizacion | no disponible de forma explicita; el modelo se distribuye en safetensors y el autor usa MLX, que permite cuantizacion local, pero la model card no detalla formatos |
| Idiomas soportados | ingles (en) |
| Licencia | apache-2.0 |
| Formato de pesos | safetensors (repo de 3,5 GB) |

## Arquitectura y entrenamiento
El modelo hereda la arquitectura transformer de Qwen3-1.7B-Base y se somete a un full fine-tune supervisado (SFT) en el que se actualizan todos los pesos. El entrenamiento se realizo sobre 50.000 conversaciones de HuggingFaceTB/smoltalk, calculando la perdida unicamente sobre el turno del asistente, con learning rate 2e-5 con decaimiento coseno, batch size 4, semilla 42, y un coste de 7,0 horas con 23 GB de memoria pico en un Apple M5 Max de 64 GB. Se eliminaron 870 conversaciones mediante decontaminacion de 13-gramas contra todos los conjuntos de evaluacion.

El entrenamiento se ejecuto con thinking desactivado (bloque think vacio, `enable_thinking=False`), y toda la evaluacion se realizo con la misma plantilla de chat de Qwen3, decodificacion greedy y limites de tokens identicos. Etapas posteriores del proyecto (no incluidas en este checkpoint) aplican DPO on-policy sobre 10.000 pares generados por el propio modelo SFT y juzgados por Qwen3-30B-A3B, y GRPO con recompensas verificables binarias sobre GSM8K-train y RLVR-IFeval. Las etapas DPO y GRPO usan adaptadores LoRA de rango 64 que se fusionan en los pesos antes de la siguiente fase.

## Capacidades
- Generacion de texto conversacional en ingles, con formato de chat compatible con la plantilla de Qwen3.
- Razonamiento basico y matematicas elementales: mejora sustancial en GSM8K estricto respecto al modelo base (de 27,4 a 51,1).
- Seguimiento de instrucciones con formato verificable: IFEval prompt strict sube de 17,2 en el base a 37,2.
- Tool calling / function calling: BFCL AST de 69,2 con parser permisivo, aunque el formato de llamada no es estricto (ver limitaciones).
- Conocimiento general limitado evaluado en tinyMMLU (51 frente a 39 del base).
- Capacidades multilingues: solo ingles declarado.
- No se documentan capacidades de vision, audio ni modo de razonamiento extendido activo (el modelo se entrena y evalua con thinking desactivado).

## Casos de uso
- Base para experimentos de post-entrenamiento: sirve como punto de partida documentado para reproducir las fases DPO y GRPO sobre un modelo de 1,7B en hardware de consumo, con hiperparametros y logs publicados.
- Generacion de codigo asistida en tareas acotadas: el modelo sigue instrucciones estructuradas y puede emitir llamadas a herramientas, aunque requiere un parser permisivo y validacion posterior.
- Evaluacion comparativa de tecnicas de SFT: permite medir el delta aislado de un SFT sobre SmolTalk frente al Qwen3-1.7B-Base usando el mismo harness de evaluacion (IFEval, GSM8K, tinyMMLU, BFCL, AlpacaEval).
- Prototipado rapido en portatiles Apple Silicon: al ejecutarse con MLX y ocupar un repo de 3,5 GB, permite probar pipelines conversacionales locales sin GPU dedicada.
- Investigacion academica sobre alineacion: su caracter de proyecto de aprendizaje y la publicacion de ablaciones (on-policy frente a pares de UltraFeedback, barrido de beta en DPO) lo hacen util para estudiar el efecto de cada fase.
- Docencia y formacion en post-entrenamiento: el coste de 7 horas y 23 GB de pico en un M5 Max permite demostrar en clase un ciclo completo de SFT y su evaluacion con benchmarks reproducibles.
- No es adecuado como modelo de atencion al cliente de produccion por su debilidad en chat abierto (AlpacaEval WR de 3,8) y la ausencia de tuning de seguridad.

## Benchmarks y rendimiento
Resultados publicados por el autor con el mismo harness (plantilla de chat Qwen3 con thinking desactivado, decodificacion greedy, limites de tokens identicos). AlpacaEval WR se evaluo con un juez local Gemma-3-27B-it QAT 4-bit, sin control de longitud, por lo que no es comparable al leaderboard publico de AlpacaEval. tinyMMLU tiene 100 items (variacion aproximada de 5 puntos). BFCL es el subconjunto AST no-live (1.000 items) con parser JSON permisivo.

| Modelo | IFEval prompt strict | GSM8K flexible / strict | tinyMMLU | BFCL AST | AlpacaEval WR |
|---|---|---|---|---|---|
| Qwen3-1.7B-Base | 17,2 | 73,5 / 27,4 | 39 | 22,0 | 2,7 |
| **+ SFT (este modelo)** | **37,2** | **68,7 / 51,1** | **51** | **69,2** | **3,8** |
| + DPO (on-policy, beta 0,05) | 33,6 | 69,8 / 51,7 | 56 | 46,9 | 15,7 |
| + GRPO | 44,7 | 73,2 / 73,5 | 54 | 19,1 | 14,8 |
| Qwen3-1.7B oficial (non-thinking) | 67,7 | 79,9 / 77,3 | 46 | 85,2 | 46,0 |

## Requisitos de hardware
- VRAM estimada para inferencia: no se proporciona una estimacion oficial en la model card. Como referencia orientativa por tamano y formato, un modelo de ~1,72B parametros en safetensors de 3,5 GB requiere del orden de 3,5 GB en fp16/bf16 para los pesos, mas el espacio de activaciones y la cache KV, no cuantificado por el autor.
- GPU recomendadas: no disponible. El autor entreno y evaluo en un Apple M5 Max de 64 GB; la model card no lista GPU dedicadas recomendadas.
- Cabida en GPU de consumo: no disponible de forma explicita; por tamano del checkpoint (3,5 GB en safetensors) los pesos caben en GPUs de consumo con 8 GB o mas, aunque no hay datos de rendimiento publicados.
- Opciones de despliegue: transformers (con safetensors), text-generation-inference (tag text-generation-inference), endpoints compatibles, y MLX via `mlx_lm.generate`.
- Latencia y throughput estimados: no disponible. Se conocen tiempos de entrenamiento (7,0 h de SFT con 23 GB pico, 66 min de DPO con 31 GB pico, 2,75 h de GRPO con 35 GB pico en M5 Max), pero no de inferencia.

## Comparativa con modelos similares
| Modelo | Parametros | Contexto | IFEval strict | GSM8K strict | BFCL AST | Licencia | Disponibilidad |
|---|---|---|---|---|---|---|---|
| Deham15/Qwen3-1.7B-Base-SFT-SmolTalk | 1,72B | no disponible | 37,2 | 51,1 | 69,2 | Apache 2.0 | Hugging Face |
| Qwen/Qwen3-1.7B-Base | 1,72B | no disponible | 17,2 | 27,4 | 22,0 | no disponible en la informacion | no disponible en la informacion |
| Qwen3-1.7B oficial (non-thinking) | 1,7B (no disponible exacto) | no disponible | 67,7 | 77,3 | 85,2 | no disponible en la informacion | no disponible en la informacion |
| Etapa + DPO del mismo proyecto | 1,72B | no disponible | 33,6 | 51,7 | 46,9 | Apache 2.0 | Hugging Face (no se enlaza en la model card) |
| Etapa + GRPO del mismo proyecto | 1,72B | no disponible | 44,7 | 73,5 | 19,1 | Apache 2.0 | Hugging Face (no se enlaza en la model card) |

## Limitaciones y advertencias
- Bucles de repeticion: con decodificacion greedy, el 14 % de las respuestas de IFEval se agotan hasta el limite de tokens.
- Formato de tool calling incorrecto: mezcla dos formatos (`<tool_call>` y JSON con cierre de corchete), de modo que los parsers estrictos fallan. La tasa de formato valido estricto es del 0 % frente al 98 % del modelo oficial; la llamada en si suele ser correcta (BFCL 69 con parser permisivo).
- Debilidad en chat abierto: AlpacaEval WR de 3,8, muy inferior al modelo oficial (46,0). El autor recomienda usar las etapas DPO o GRPO para ese caso.
- Alucinacion: es un modelo pequeno y no tiene tuning de seguridad mas alla de lo que contiene SmolTalk/UltraFeedback; inventa hechos.
- Idioma: solo ingles declarado, sin capacidades multilingues documentadas.
- Uso comercial: licencia Apache 2.0, sin restricciones adicionales documentadas, pero su calidad no lo hace apto para produccion sin validacion y con los parser de tool call corregidos.
- Riesgo de sobreajuste a evaluacion reducido por la decontaminacion, pero los benchmarks propios se miden con juez local y no con AlpacaEval publico, por lo que no son comparables externamente.
- Proyecto de aprendizaje: el propio autor advierte que no pretende sustituir al Qwen3-1.7B oficial.

## Enlaces
- Modelo en Hugging Face: https://huggingface.co/Deham15/Qwen3-1.7B-Base-SFT-SmolTalk
- Modelo base: https://huggingface.co/Qwen/Qwen3-1.7B-Base
- Repositorio del proyecto (configuraciones, logs, ablaciones, analisis de errores): https://github.com/deham-1505/posttrain-1.7b
- Dataset SmolTalk: https://huggingface.co/datasets/HuggingFaceTB/smoltalk
- Dataset UltraFeedback Binarized: https://huggingface.co/datasets/HuggingFaceH4/ultrafeedback_binarized
- Dataset GSM8K: https://huggingface.co/datasets/openai/gsm8k
- Dataset RLVR-IFeval: https://huggingface.co/datasets/allenai/RLVR-IFeval
