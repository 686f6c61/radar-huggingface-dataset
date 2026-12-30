# algorithms-learning/Alcyon-1-Instruct

## Resumen
Alcyon-1-Instruct es la version ajustada por instrucciones (SFT) del modelo base ruso Alcyon-1, desarrollado por algorithms-learning y publicado en Hugging Face. Se trata de un modelo de 111,9 millones de parametros con una arquitectura hibrida entre capas Mamba (SSM) y capas de atencion transformer, con una ventana de contexto de 1024 tokens y tokenizador Byte-Level BPE de 32.768 simbolos.

El modelo resuelve el problema de disponer de una alternativa ruso-castellano/ruso-ingles de bajo coste computacional para generacion de texto conversacional y razonamiento basico, entrenada desde cero y luego afinada con datos sinteticos o curados de instrucciones en ruso (dataset MarkProMaster229/ru-reason-instruct-mix). Su relevancia actual reside en que combina mecanismos SSM, que reducen el coste de inferencia para secuencias cortas, con atencion por grupos (GQA), y se distribuye bajo licencia Apache-2.0, lo que facilita su uso comercial y su inspeccion.

Al tratarse de una variante "instruct" obtenida por SFT sobre el modelo base, hereda tanto la arquitectura como el tokenizador de Alcyon-1 sin modificaciones, y solo cambian los pesos y el formato de prompt.

## Especificaciones tecnicas
| Parametro | Valor |
|---|---|
| Arquitectura | Hibrida Mamba + Attention (14 capas: 9 MambaBlock, 2 TransformerBlock/FinalBlock, 2 ParallelMergeAttnBlock, 1 TransformerBlockBig) |
| Parametros totales | 111,9 millones |
| Parametros activos | no disponible |
| Longitud de contexto | 1024 tokens |
| Tipos de cuantizacion | no disponible (pesos en safetensors; no se indica soporte GGUF ni cuantizacion precalculada) |
| Idiomas soportados | Ruso (principal), ingles (auxiliar) |
| Licencia | Apache-2.0 |
| Formato de pesos | safetensors (`model_epoch_2.safetensors`, ~548 MB) |

## Arquitectura y entrenamiento
La arquitectura, heredada integramente de `algorithms-learning/Alcyon-1`, se implementa en `mambaMain.py` (clase `CustomHybridGPT`, funcion `build_model`) y combina 14 capas: nueve bloques Mamba con `d_state=16`, `d_conv=4`, `expand=2`; dos bloques transformer/FinalBlock con GQA (16 cabezas query, 4 cabezas KV, `head_dim=64`, SwiGLU `mult=4`); dos bloques `ParallelMergeAttnBlock` que fusionan en paralelo una rama GQA y una rama Mamba mediante `CrossGQAAttention` con SwiGLU `mult=6`; y un `TransformerBlockBig` final con GQA y SwiGLU `mult=6`. El modelo usa embeddings posicionales aprendibles de longitud maxima 1024 y `d_model=768`, y aplica weight tying entre `lm_head` y el embedding de tokens.

El entrenamiento de la variante Instruct se limita a supervised fine-tuning (SFT) sobre el dataset `MarkProMaster229/ru-reason-instruct-mix`; no se documentan etapas de RLHF, DPO ni RL con recompensa verifiable. El tokenizador es A/L-fast-light-0.1, Byte-Level BPE con vocabulario de 32.768 tokens y tokens especiales `[PAD]`, `[SEP]` (EOS), `[CLS]` (BOS), `[UNK]` y `[MASK]`. El formato de prompt esperado sigue la plantilla `[CLS]Пользователь: {mensaje}\nАссистент: {respuesta}[SEP]...` sin espacios extra.

## Capacidades
- Generacion de texto en ruso (idioma principal) y en ingles (secundario).
- Razonamiento y resppuestas cortas en formato conversacional, aprendidas por SFT sobre un dataset etiquetado como "ru-reason-instruct-mix".
- Dialogo multi-turno management basico, respetando la plantilla de prompt con `[CLS]`, `[SEP]` y roles "Пользователь"/"Ассистент".
- Capacidad limitada de contexto: hasta 1024 tokens, lo que restringe conversaciones largas y documentos extensos.
- No se documentan capacidades de tool calling, function calling, agentes multi-paso, vision, audio ni modo de razonamiento explicito con etiquetas think.
- No hay informacion disponible sobre capacidades de codigo o matematicas avanzadas en la model card.

## Casos de uso
- Prototipado rapido de asistentes conversacionales en ruso sobre GPU consumer: con 111,9 M de parametros y peso de ~548 MB en safetensors, el modelo se ejecuta en una unica GPU de 8 GB o incluso en CPU, idoneo para demos internas y pruebas de integracion de pipelines con tokenizador y `build_model()`.
- Generacion de respuestas de soporte de bajo coste en entornos con restricciones de presupuesto: la ventana de 1024 tokens permite gestionar consultas cortas de usuario con un coste de inferencia muy inferior al de modelos de 7 B o superiores.
- Filtrado y continuacion de textos en ruso: puede utilizarse para completar frases cortas (por ejemplo, la propia model card propone el prompt "В лесу ночью очень") en tareas de generacion creativa o completado de campos.
- Educacion y tutoria conversacional de introduccion: su naturaleza instruct en ruso permite construir dialogos de preguntas y respuestas basicas sobre temas generales, siempre con revision humana por el riesgo de alucinacion.
- Base para investigacion en arquitecturas hibridas Mamba+Attention: al publicarse `mambaMain.py` y los pesos en Apache-2.0, sirve como banco de pruebas reproducible para medir el impacto de bloques `ParallelMergeAttnBlock` y `CrossGQAAttention` frente a transformers puros.
- Punto de partida para fine-tuning especifico de dominio en ruso: su tamano reducido permite reentrenar o ajustar el modelo con datasets propios en una sola GPU, manteniendo la licencia Apache-2.0 para uso comercial.

## Benchmarks y rendimiento
No se han publicado resultados de benchmarks en la informacion disponible. La model card no incluye cifras de MMLU, HumanEval, GSM8K, perplexidad ni comparaciones cuantitativas con otros modelos.

## Requisitos de hardware
- VRAM estimada: ~0,55 GB para los pesos en safetensors (~548 MB) en precision nativa; alrededor de 1-2 GB en inferencia con cache y overhead de PyTorch. En cuantizacion de 8 bits o 4 bits (no documentada oficialmente) podria reducirse, pero no se ofrecen ficheros GGUF.
- GPU recomendadas: cualquier GPU NVIDIA con 4-8 GB de VRAM (RTX 3060, RTX 4070, RTX 4090, A100, H100). El modelo funciona tambien en CPU, dado su tamano reducido.
- Cabe en GPU consumer: si, en practicamente cualquier GPU consumer moderna (RTX 20/30/40, incluso 4-6 GB), y en equipos Apple Silicon.
- Opciones de despliegue: el repositorio usa `transformers` con `PreTrainedTokenizerFast` y carga manual via `safetensors.torch.load_file` + `mambaMain.build_model`. No se documenta compatibilidad con vLLM, llama.cpp, Ollama ni TGI; estas herramientas probablemente requieren conversiones del formato y de la arquitectura hibrida.
- Dependencias: `torch`, `transformers`, `huggingface_hub`, `safetensors` y `mamba_ssm` (este ultimo requiere compilacion con CUDA para acelerar los bloques Mamba).
- Latencia y throughput estimados: no disponibles.

## Comparativa con modelos similares
| Modelo | Parametros | Contexto | Enfoque | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| Alcyon-1-Instruct | 111,9 M | 1024 | Hibrido Mamba + Attention (14 capas) | Apache-2.0 | Hugging Face |
| Alcyon-1 (base) | 111,9 M | 1024 | Hibrido Mamba + Attention (14 capas) | Apache-2.0 | Hugging Face |
| Otros modelos rusos de tamano similar | no disponible | no disponible | no disponible | no disponible | no disponible |

No se dispone de datos publicados comparativos frente a otros modelos rusos o hibridos de la categoria (por ejemplo, variantes de Mamba pequenas o modelos instruct en ruso de menos de 200 M). La comparacion se limita a la relacion base-instruct dentro de la propia familia Alcyon-1.

## Limitaciones y advertencias
- Tamano reducido (111,9 M): capacidad de razonamiento limitada; no cabe esperar rendimiento de modelo grande en matematica, codigo complejo o conocimiento factual.
- Riesgo alto de alucinacion, especialmente en preguntas factuales y conversaciones multi-turno; los datos de SFT son un dataset concreto (`MarkProMaster229/ru-reason-instruct-mix`) y no se documenta su composicion ni calidad.
- Sesgos conocidos: no se publican analisis de sesgos; el entrenamiento esta dominado por el ruso, lo que puede penalizar calidad en ingles.
- Contexto muy corto (1024 tokens): no apto para documentos largos ni chat extenso sin resumir.
- La carga del modelo no es directa con `AutoModelForCausalLM`: requiere descargar `mambaMain.py`, importar `build_model` y llamar a `load_state_dict`, lo que aumenta el coste de integracion.
- La model card incluye una nota sobre discrepancias en `run_inference.py` (valores `REPO_ID` y `filename` referidos al modelo base), por lo que hay que ajustarlos si se usa el script descargado.
- El modelo no fue entrenado con RLHF ni DPO, por lo que el seguimiento de instrucciones puede ser menos robusto que en modelos alineados.
- Aunque la licencia Apache-2.0 permite uso comercial, no hay evaluacion formal de seguridad; conviene aplicar filtros posteriores en produccion.
- Requiere la dependencia `mamba_ssm`, que puede complicar despliegues sin CUDA.
- No se documenta soporte de cuantizacion (GGUF, bitsandbytes); la memoria necesaria es baja pero el formato queda fijado a safetensors.

## Enlaces
- Hugging Face: https://huggingface.co/algorithms-learning/Alcyon-1-Instruct
- Modelo base: https://huggingface.co/algorithms-learning/Alcyon-1
- Dataset SFT: https://huggingface.co/datasets/MarkProMaster229/ru-reason-instruct-mix
- Archivo de arquitectura referenciado en la model card: `mambaMain.py` dentro del repositorio Hugging Face.
- Script de inferencia referenciado: `run_inference.py` dentro del repositorio Hugging Face.
