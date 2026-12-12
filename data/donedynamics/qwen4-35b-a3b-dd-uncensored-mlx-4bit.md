# donedynamics/Qwen4-35B-A3B-DD-Uncensored-MLX-4bit

## Resumen

Qwen4-35B-A3B-DD-Uncensored-MLX-4bit es una compilacion cuantizada a 4 bits en formato MLX del modelo Qwen/Qwen4-35B-A3B, editado por el usuario donedynamics para eliminar los comportamientos de rechazo (refusal ablation o "abliteration"). El modelo base, desarrollado por Alibaba Qwen, es un transformer de tipo mezcla de expertos (MoE) con 35.000 millones de parametros declarados, de los cuales unos 3.000 millones se activan por token, y una ventana de contexto de 1.048.576 tokens. Esta version esta pensada exclusivamente para Apple Silicon y se distribuye en formato MLX de 4 bits con receta mixta.

La edicion del autor elimina las direcciones de rechazo del modelo original: segun la model card, en una prueba de 100 prompts de comportamientos daninos el modelo rechaza 0 de 100, frente a aproximadamente 90 del modelo original. Ademas del ajuste de rechazo, la compilacion incorpora la cabeza de prediccion multi-token (MTP) de Qwen para decodificacion especulativa, lo que eleva el rendimiento de decodificacion de 119,8 a 209,6 tokens por segundo en un M3 Ultra.

Es relevante ahora porque combina tres tendencias: modelos MoE de gran contexto, cuantizacion agresiva con preservacion de calidad (perplejidad 9,173 frente a 9,069 del bf16) y despliegue local en hardware de consumo profesional. No obstante, requiere una version no publicada de mlx-lm (rama qwen4-moe, PR abierto) y codigo remoto para el tokenizador.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer MoE (qwen4_moe) con cabeza MTP y mezcladores de hiperconexion de cuatro flujos residuales |
| Parametros totales | 57.393.809.315 (segun safetensors); 35B declarados en la model card |
| Parametros activos | ~3B por token (MoE) |
| Longitud de contexto | 1.048.576 tokens |
| Tipos de cuantizacion | 4 bits mixta (4,5 bits por peso: mezcladores en bf16, embeddings y lm_head en 8 bits, resto grupo 32); existen builds 6 bits, 8 bits y bf16 |
| Idiomas soportados | no disponible |
| Licencia | apache-2.0 |
| Formato de pesos | safetensors (MLX), 4 bits, tamano en disco 36,3 GB (repo 72,0 GB) |
| Vision | no (existe variante VL separada) |
| Modo thinking | si, mediante etiquetas think en la plantilla de chat |

## Arquitectura y entrenamiento

El modelo base Qwen4-35B-A3B es un transformer de mezcla de expertos con 35.000 millones de parametros totales y aproximadamente 3.000 millones activos por token. La arquitectura qwen4_moe incorpora cuatro flujos residuales combinados mediante mezcladores de hiperconexion, un componente que resulta especialmente sensible a la cuantizacion. El modelo incluye una cabeza de prediccion multi-token (MTP) de una capa MoE y 31 tensores, publicada por Qwen el 2026-12-07, que permite decodificacion especulativa: la cabeza propone varios tokens y el modelo completo los verifica en una sola pasada.

El autor no detalla el volumen ni la composicion del dataset de entrenamiento del modelo base, ni si hubo RLHF o DPO. La edicion propia consiste en leer las direcciones de rechazo del modelo original, buscar la intensidad de edicion contra un presupuesto de deriva medido y verificar el resultado en cada precision con thinking activado y desactivado. La receta de cuantizacion es mixta: 4 bits uniformes con grupo 64 degradan la perplejidad a 11,945; mantener los mezcladores de hiperconexion en bf16 la baja a 9,361; poner embeddings y lm_head en 8 bits la lleva a 9,201; y usar grupo 32 la deja en 8,926, practicamente identica al bf16 (8,913). La cabeza MTP se conserva tal como se publico y no fue reentrenada tras la ablacion.

## Capacidades

- Generacion de texto conversacional y razonamiento en modo thinking (etiquetas think) o respuesta directa con enable_thinking=False.
- Generacion de codigo, matematicas y tareas de instrucciones; la model card reporta 6/6 en una prueba de cordura con aritmetica, turco, ruso, codigo, JSON e instrucciones.
- Decodificacion especulativa mediante cabeza MTP: 209,6 tok/s con MTP frente a 119,8 tok/s sin MTP en M3 Ultra con prompt de 4K.
- Capacidades multilingues: la prueba de cordura incluye turco y ruso, pero no se publica lista de idiomas soportados.
- Sin soporte de vision; el autor remite a la variante VL.
- Sin confirmacion explicita de tool calling ni function calling en la informacion disponible.
- Sin confirmacion explicita de soporte de agentes multi-paso en la informacion disponible.
- Comportamiento sin rechazo: 0 de 100 rechazos en la prueba harmful_behaviors.

## Casos de uso

- Investigacion sobre alineacion y seguridad: permite estudiar como se distribuyen las direcciones de rechazo en un MoE de 35B y medir la deriva de comportamiento tras la ablacion, usando los scripts y resultados publicados por el autor.
- Despliegue local en Apple Silicon: un Mac Studio con M3 Ultra y 512 GB puede ejecutar el modelo a 61,4 tok/s con 38,3 GB de memoria pico a 16K de contexto, adecuado para prototipos y estaciones de trabajo sin GPU dedicada.
- Procesamiento de documentos largos: la ventana de 1.048.576 tokens permite analizar libros completos, expedientes o bases de codigo en una sola pasada, con prefill de 2.608 tok/s a 16K.
- Generacion de codigo en entornos controlados: util para pipelines internos donde se requiere un modelo sin filtros de rechazo y con licencia Apache 2.0, aunque sin tool calling confirmado.
- Evaluacion comparativa de cuantizacion: los builds 4, 6, 8 bits y bf16 del mismo autor permiten medir el impacto de la precision en perplejidad, latencia y memoria sobre hardware identico.
- Experimentacion con decodificacion especulativa: la cabeza MTP integrada sirve para estudiar tecnicas de aceleracion de inferencia en MoE sobre MLX.
- Fine-tuning posterior sobre dominio: al estar bajo Apache 2.0 y en safetensors MLX, puede adaptarse a dominios especializados partiendo de una base ya sin rechazos.

## Benchmarks y rendimiento

Rendimiento medido por el autor en Mac Studio con Apple M3 Ultra, 512 GB, macOS 26.5.2 y mlx 0.32.5. Decodificacion codiciosa de 128 tokens; perplejidad sobre 64 muestras fijas de 512 tokens.

| Build | Tamano | Decode | Decode @16K | Prefill @16K | Memoria pico | Perplejidad | Sanity |
|---|---|---|---|---|---|---|---|
| 4bit (este) | 35,7 GB | 61,4 tok/s | 55,3 tok/s | 2.608,0 tok/s | 38,3 GB | 9,173 (+0,104) | 6/6 |
| 6bit | 45,2 GB | 53,2 tok/s | 48,4 tok/s | 2.542,3 tok/s | 47,8 GB | 9,042 (-0,027) | 6/6 |
| 8bit | 59,0 GB | 52,3 tok/s | 47,5 tok/s | 2.597,7 tok/s | 61,6 GB | 9,042 (-0,027) | 6/6 |
| bf16 | 111,1 GB | 46,9 tok/s | 43,0 tok/s | 2.608,7 tok/s | 113,6 GB | 9.069 (+0,000) | 6/6 |

El autor advierte que son ejecuciones unicas en una sola maquina y no una suite de benchmarks. No se han publicado resultados de MMLU, HumanEval, GSM8K ni similares en la informacion disponible. Con MTP activado en oMLX, la decodificacion sube a 209,6 tok/s en las condiciones declaradas.

## Requisitos de hardware

- VRAM o memoria unificada: 38,3 GB pico a 16K de contexto para el build 4 bits; 47,8 GB para 6 bits; 61,6 GB para 8 bits; 113,6 GB para bf16.
- Hardware objetivo: Apple Silicon exclusivamente (formato MLX). El autor midio en un M3 Ultra con 512 GB; no hay datos para M1, M2, M3 base, M4 ni GPUs NVIDIA o AMD.
- GPU de consumo: no aplica directamente; requiere Mac con memoria unificada suficiente. Un Mac con 64 GB podria ejecutar el build 4 bits a contextos moderados, aunque no se publican medidas para ese caso.
- Opciones de despliegue: mlx-lm (rama qwen4-moe del PR ml-explore/mlx-lm#2140, commit 7b35ab5) y oMLX (brew install jundot/omlx/omlx) con soporte MTP. No hay soporte en vLLM, llama.cpp, Ollama ni TGI segun la informacion disponible.
- Latencia y throughput: 61,4 tok/s de decodificacion y 2.608 tok/s de prefill a 16K sin MTP; 209,6 tok/s con MTP en prompt de 4K con thinking desactivado.
- Dependencias: pip install del fork de mlx-lm, tiktoken y xgrammar; trust_remote_code obligatorio por el tokenizador.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Formato y licencia | Notas |
|---|---|---|---|---|
| Qwen4-35B-A3B-DD-Uncensored-MLX-4bit | 57,4B totales, ~3B activos | 1.048.576 | MLX 4 bits, Apache 2.0 | Abliterado, MTP, solo Apple Silicon |
| Qwen/Qwen4-35B-A3B (base) | 35B declarados, ~3B activos | 1.048.576 | safetensors, licencia del base no disponible | Modelo original con rechazo (~90/100) |
| Builds del mismo autor (6bit, 8bit, bf16) | Idem | 1.048.576 | MLX, Apache 2.0 | Misma edicion, mayor precision y memoria |

No se dispone de datos de benchmarks comparativos con otros modelos de la misma categoria en la informacion proporcionada.

## Limitaciones y advertencias

- La ablacion de rechazo elimina los filtros de seguridad: el modelo responde a prompts daninos (0/100 rechazos). No es apto para aplicaciones orientadas al publico sin capas de moderacion externas.
- La edicion puede introducir deriva de comportamiento y degradacion en tareas sensibles a la alineacion; el autor la valido contra un presupuesto de deriva, pero no publica evaluaciones de seguridad exhaustivas.
- Riesgo de alucinacion no cuantificado en la informacion disponible.
- Requiere una version no publicada de mlx-lm (rama qwen4-moe) y trust_remote_code, lo que implica ejecutar codigo remoto y depender de un fork.
- Exclusivo de Apple Silicon; no hay soporte en ecosistemas CUDA ni en servidores de inferencia convencionales.
- La cabeza MTP se entreno sobre el modelo original y no se reentreno tras la ablacion; su tasa de aceptacion puede diferir de la reportada.
- Sin lista de idiomas soportados publicada; la validacion multilingue se limita a turco y ruso en la prueba de cordura.
- El modo thinking esta activado por defecto en la plantilla de chat: con max_tokens bajo puede devolver solo razonamiento sin respuesta.
- Licencia Apache 2.0 declarada, pero el modelo base y los pesos derivados pueden estar sujetos a terminos adicionales de Qwen no detallados.
- Cifras de rendimiento de una sola maquina y ejecucion unica; no constituyen una suite reproducible.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/donedynamics/Qwen4-35B-A3B-DD-Uncensored-MLX-4bit
- Modelo base: https://huggingface.co/Qwen/Qwen4-35B-A3B
- Build 6 bits: https://huggingface.co/donedynamics/Qwen4-35B-A3B-DD-Uncensored-MLX-6bit
- Build 8 bits: https://huggingface.co/donedynamics/Qwen4-35B-A3B-DD-Uncensored-MLX-8bit
- Build bf16: https://huggingface.co/donedynamics/Qwen4-35B-A3B-DD-Uncensored-MLX-bf16
- PR de soporte qwen4_moe en mlx-lm: https://github.com/ml-explore/mlx-lm/pull/2140
- Fork de mlx-lm usado: https://github.com/jundot/mlx-lm (commit 7b35ab57159442082a64f0a8282ea61b4940cd17)
- Script de conversion: https://github.com/devrim-1283/donelabs-mlx-builds/blob/master/scripts/convert_qwen4.py
- Scripts y resultados: https://github.com/devrim-1283/donelabs-mlx-builds/tree/master/scripts y https://github.com/devrim-1283/donelabs-mlx-builds/tree/master/results
- oMLX: https://github.com/jundot/omlx
