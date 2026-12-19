# davidheineman/nanogpt-pretraining-interaction-web-heavy-32m-mmlu

## Resumen

`nanogpt-32m-pretrain.web-rl.mmlu` es un modelo de lenguaje de 32 millones de parametros basado en la arquitectura NanoGPT (transformer decoder-only de GPT-2) desarrollado por el usuario davidheineman. Se trata de un checkpoint experimental de investigacion: un modelo preentrenado sobre una mezcla de datos web ("web mixture") y posteriormente sometido a un proceso de aprendizaje por refuerzo sobre la tarea `hinted-mmlu` del dataset `davidheineman/hinted-rl-tasks`.

El modelo no esta pensado para uso en produccion, sino como pieza de un pipeline de investigacion sobre RL aplicado a modelos pequenos y tareas de razonamiento tipo MMLU con pistas (hints). Su relevancia es metodologica: permite estudiar como se comporta el RL en modelos de escala muy reducida (32M) y reproducir experimentos de forma economica, ya que el checkpoint completo ocupa aproximadamente 0,3 GB.

La informacion publicada es muy limitada: la model card no detalla el numero de tokens de entrenamiento, la composicion exacta del dataset, la licencia ni los idiomas soportados. Todo lo que no aparece en la informacion disponible se marca como "no disponible".

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer decoder-only estilo NanoGPT (GPT-2) |
| Parametros totales | 32 millones (32M) |
| Parametros activos | No aplica (modelo denso) |
| Longitud de contexto | No disponible |
| Tipos de cuantizacion | No disponible (pesos en `model.pt`, formato PyTorch) |
| Idiomas soportados | No disponible (preentrenado sobre mezcla web, probablemente ingles) |
| Licencia | No disponible |
| Formato de pesos | PyTorch (`model.pt`); codigo de arquitectura en `model.py` |
| Tamano del repositorio | 0,3 GB |
| Pipeline | reinforcement-learning |
| Dataset de RL | `davidheineman/hinted-rl-tasks` (configuracion `hinted-mmlu`) |

## Arquitectura y entrenamiento

El modelo sigue la arquitectura NanoGPT, una implementacion minimalista de un transformer decoder-only tipo GPT-2 con atencion causal y embeddings posicionales aprendidos. Con 32M de parametros, se situa en la gama de modelos tipo GPT-2 small, adecuada para experimentos rapidos en una sola GPU.

El entrenamiento tiene dos fases segun la model card: primero un preentrenamiento sobre una "web mixture" (mezcla de datos web, sin detalle de tokens ni composicion) y despues un ajuste mediante aprendizaje por refuerzo sobre la tarea `hinted-mmlu` del dataset `davidheineman/hinted-rl-tasks`. No se especifica el algoritmo de RL empleado (PPO, GRPO, etc.), ni si hubo fases de SFT, RLHF o DPO, ni el numero de pasos o tokens de cada fase. La model card indica que "the original model weights are unchanged", lo que sugiere que el checkpoint final se guarda en `model.pt` sin modificar los pesos originales de referencia.

## Capacidades

- Generacion de texto autoregresiva basica, limitada por el tamano de 32M de parametros.
- Resolucion de tareas de opcion multiple tipo MMLU con pistas, gracias al ajuste de RL sobre `hinted-mmlu`.
- No se documenta soporte de tool calling ni function calling.
- No se documenta soporte de agentes ni razonamiento multi-paso.
- Capacidades multilingues: no disponibles; el preentrenamiento web sugiere predominio del ingles, pero no esta confirmado.
- No se documentan capacidades especiales (modo thinking, vision, audio, etc.).

## Casos de uso

- Investigacion en RL para LLM: el modelo sirve como banco de pruebas de bajo coste para estudiar algoritmos de refuerzo (PPO, GRPO, etc.) sobre tareas de razonamiento con pistas, sin necesidad de GPUs de gran memoria.
- Reproducibilidad de experimentos: al ocupar 0,3 GB y tener codigo de arquitectura en `model.py`, permite reproducir resultados de RL en una unica GPU consumer en minutos u horas.
- Evaluacion de tecnicas de prompting con hints: permite medir como varian las respuestas de un modelo pequeno ante distintas formulaciones de pistas en tareas MMLU.
- Estudio de escalado: comparar el efecto del RL en un modelo de 32M frente a modelos mayores de la misma familia NanoGPT para analizar la relacion entre escala y ganancia por RL.
- Educacion y docencia: ejemplo didactico de pipeline completo (preentrenamiento web + RL) con codigo minimo y pesos ligeros.
- Analisis de limitaciones de modelos pequenos: util para cuantificar hasta que punto un modelo de 32M puede resolver preguntas de conocimiento general, y donde falla por falta de capacidad.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible. La model card no incluye metricas de MMLU, HumanEval, GSM8K ni de ninguna otra evaluacion, ni comparaciones numericas con otros modelos.

## Requisitos de hardware

- VRAM estimada para inferencia: aproximadamente 0,13 GB en fp32 (32M x 4 bytes) y unos 0,07 GB en fp16/bf16, mas overhead de activaciones y contexto; en la practica cabe en cualquier GPU con 1-2 GB de VRAM.
- GPU recomendadas: cualquier GPU consumer (RTX 3060, RTX 4090, incluso GPUs integradas o CPU) es suficiente; no requiere A100 ni H100.
- Cabe en GPU consumer: si, en practicamente cualquier GPU moderna y en CPU.
- Opciones de despliegue: al estar en PyTorch (`model.pt` + `model.py`), la inferencia se hace cargando directamente el checkpoint con el codigo proporcionado. No se documenta soporte de vLLM, llama.cpp, Ollama ni TGI; seria necesario convertir los pesos a GGUF para usar llama.cpp u Ollama.
- Latencia y throughput estimados: no disponibles en la informacion proporcionada; por el tamano, se espera una latencia muy baja en GPU consumer, pero no hay cifras publicadas.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Enfoque | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| nanogpt-32m-pretrain.web-rl.mmlu | 32M | No disponible | Preentrenamiento web + RL en hinted-mmlu | No disponible | Hugging Face (repo publico) |
| GPT-2 small (OpenAI) | 124M | 1024 tokens | Preentrenamiento web | MIT (codigo) / pesos con restricciones | Hugging Face |
| NanoGPT baseline (Karpathy) | ~10M-124M | Configurable (tipico 256-1024) | Preentrenamiento web | MIT | GitHub / Hugging Face |
| TinyLlama-1.1B | 1,1B | 2048 tokens | Preentrenamiento + SFT | Apache 2.0 | Hugging Face |

La comparativa es orientativa: no hay datos de rendimiento publicados para el modelo de 32M, por lo que la comparacion se limita a escala, contexto y licencia. Frente a GPT-2 small, el modelo es unas cuatro veces menor en parametros; frente a TinyLlama es unas 34 veces menor. Su ventaja es el coste minimo de experimentacion y su enfoque especifico en RL con pistas, no su capacidad general.

## Limitaciones y advertencias

- Sesgos conocidos: no documentados; al entrenarse sobre una mezcla web sin filtrado descrito, es probable que herede sesgos de esos datos, pero no hay analisis publicado.
- Riesgo de alucinacion: alto, esperable en un modelo de 32M de parametros con conocimiento limitado; no debe usarse para respuestas factuales sin verificacion.
- Limitaciones de contexto o idioma: la longitud de contexto no esta documentada; los idiomas soportados no estan confirmados (probablemente ingles por el preentrenamiento web).
- Restricciones de licencia: la licencia no esta disponible, por lo que no se puede asumir uso comercial permitido; es necesario contactar con el autor antes de cualquier uso fuera de investigacion.
- Caveats para produccion: es un checkpoint experimental de investigacion, sin evaluaciones publicadas, sin garantias de calidad y con codigo de arquitectura separado (`model.py`); no es adecuado para despliegue en produccion sin validacion adicional.
- El ajuste de RL se limita a la tarea `hinted-mmlu`; el modelo puede degradarse en tareas fuera de esa distribucion.

## Enlaces

- Hugging Face: https://huggingface.co/davidheineman/nanogpt-pretraining-interaction-web-heavy-32m-mmlu
- Dataset de RL: https://huggingface.co/datasets/davidheineman/hinted-rl-tasks (configuracion `hinted-mmlu`)
- NanoGPT (arquitectura base, referencia externa): https://github.com/karpathy/nanoGPT
