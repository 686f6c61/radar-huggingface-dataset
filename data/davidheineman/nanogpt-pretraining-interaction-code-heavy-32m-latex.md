# davidheineman/nanogpt-pretraining-interaction-code-heavy-32m-latex

## Resumen

`nanogpt-pretraining-interaction-code-heavy-32m-latex` es un modelo de lenguaje de 32 millones de parametros desarrollado por davidheineman, construido sobre la arquitectura NanoGPT (un transformer decoder-only de GPT-2). Se trata de un checkpoint experimental de investigacion: un modelo base preentrenado sobre una mezcla de codigo y posteriormente ajustado mediante tecnicas de reinforcement learning sobre la tarea `hinted-latex` del dataset `davidheineman/hinted-rl-tasks`.

El modelo forma parte de una linea de trabajo sobre "pretraining interaction" y RL aplicado a modelos pequenos, orientada a estudiar como el aprendizaje por refuerzo afecta a modelos de escala reducida en tareas de generacion de codigo y LaTeX. Su relevancia es principalmente academica: sirve como punto de referencia reproducible para experimentos de RL con NanoGPT y como ejemplo de pipeline de entrenamiento completo publicado junto con su codigo de arquitectura.

No es un modelo destinado a produccion: carece de licencia declarada, de documentacion sobre datos de entrenamiento, de evaluacion en benchmarks y de soporte multilingue documentado. Su interes radica en la reproducibilidad del experimento (pesos en `model.pt`, arquitectura en `model.py` y dataset publico en Hugging Face).

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer decoder-only (NanoGPT, estilo GPT-2) |
| Parametros totales | 32 millones (32M) |
| Parametros activos | no disponible (no es MoE) |
| Longitud de contexto | no disponible |
| Tipos de cuantizacion | no disponible (pesos en `model.pt`, formato PyTorch) |
| Idiomas soportados | no disponible (el ajuste se centra en LaTeX) |
| Licencia | no disponible |
| Formato de pesos | PyTorch (`model.pt`) con codigo de arquitectura en `model.py` |

## Arquitectura y entrenamiento

El modelo sigue la arquitectura NanoGPT, una implementacion minimalista de un transformer decoder-only con atencion causal, equivalente a la familia GPT-2. Con 32 millones de parametros, se situa en la escala de GPT-2 small (124M) por debajo, lo que lo hace entrenable en hardware de consumo y adecuado para experimentos rapidos de investigacion.

El entrenamiento consta de dos fases segun la model card: un preentrenamiento sobre una "mezcla de codigo" (code mixture) y un posterior ajuste con reinforcement learning sobre la tarea `hinted-latex` del dataset `davidheineman/hinted-rl-tasks`. La model card no detalla el numero de tokens de entrenamiento, la composicion exacta del dataset, ni el algoritmo de RL empleado (por ejemplo, PPO, GRPO o variantes). El repo incluye un unico conjunto de pesos final (`model.pt`) y el codigo de arquitectura (`model.py`), lo que facilita la reproduccion del experimento. No se documentan innovaciones tecnicas adicionales como decodificacion especulativa o atencion lineal.

## Capacidades

- Generacion de texto autoregresiva basica, limitada por la escala de 32M de parametros.
- Generacion y ajuste de codigo LaTeX, tarea objetivo del ajuste con RL (`hinted-latex`).
- Aprendizaje por refuerzo aplicado sobre tareas con "hints" (pistas), segun el dataset referenciado.
- No se documenta soporte de tool calling ni function calling.
- No se documenta soporte de agentes ni razonamiento multi-paso.
- No se documenta soporte multilingue; el enfoque es codigo y LaTeX.
- No se documenta modo de razonamiento (thinking mode), vision ni audio.

## Casos de uso

- Investigacion academica sobre RL en modelos pequenos: el modelo permite reproducir experimentos de ajuste por refuerzo con NanoGPT usando el dataset publico `hinted-rl-tasks`, sirviendo como baseline para comparar algoritmos de RL en modelos de 32M.
- Estudio de "pretraining interaction": util para analizar como el preentrenamiento sobre mezclas de codigo interactua con el ajuste posterior en tareas especificas como LaTeX.
- Generacion asistida de fragmentos LaTeX: en entornos de investigacion, puede emplearse para completar o corregir pequenos fragmentos de codigo LaTeX, siempre con revision humana dada la escala del modelo.
- Docencia y formacion en NLP: su tamano reducido (0.3 GB de repo) y su codigo autocontenido (`model.py`) lo hacen adecuado para explicar el ciclo completo de preentrenamiento, RL y evaluacion.
- Prototipado de pipelines de RL: el par modelo + dataset sirve para validar infraestructura de entrenamiento por refuerzo antes de escalar a modelos mayores.
- Analisis de comportamiento de modelos pequenos bajo RL: permite estudiar degradacion, sobreajuste o colapso de diversidad en modelos de 32M tras el ajuste con recompensas.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible.

## Requisitos de hardware

- VRAM estimada para inferencia en precision completa (fp32): aproximadamente 128 MB para los pesos (32M parametros x 4 bytes), mas overhead de activaciones; cabe holgadamente en cualquier GPU consumer.
- VRAM estimada en fp16/bf16: aproximadamente 64 MB para los pesos.
- GPU recomendadas: cualquier GPU consumer moderna (RTX 3060, RTX 4090) o incluso CPU para inferencia; para entrenamiento con RL se recomienda al menos una GPU con 8-16 GB.
- Cabe en GPU consumer: si, en practicamente cualquier GPU con al menos 1-2 GB de VRAM.
- Opciones de despliegue: al ser pesos PyTorch con codigo propio (`model.py`), el despliegue natural es via PyTorch directamente; no se documenta soporte para vLLM, llama.cpp, Ollama o TGI.
- Latencia y throughput estimados: no disponibles.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Enfoque | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| nanogpt-pretraining-interaction-code-heavy-32m-latex | 32M | no disponible | NanoGPT + RL en LaTeX | no disponible | Hugging Face |
| GPT-2 small | 124M | 1024 tokens | Transformer decoder-only generalista | MIT (segun publicacion original) | Hugging Face |
| NanoGPT (implementacion base de Karpathy) | configurable (ej. 124M) | configurable | Framework de preentrenamiento | MIT | GitHub / Hugging Face |

La comparativa se limita a referencias de la misma familia (NanoGPT/GPT-2); no se dispone de datos de rendimiento para comparar numericamente con alternativas.

## Limitaciones y advertencias

- Escala muy reducida (32M parametros): capacidad limitada de razonamiento, conocimiento factual y coherencia en textos largos.
- Riesgo alto de alucinacion y de generacion de codigo LaTeX sintacticamente incorrecto.
- Sin licencia declarada: no esta claro si se permite uso comercial; debe contactarse con el autor antes de cualquier uso fuera de investigacion.
- Sin idiomas documentados: no hay garantia de comportamiento en castellano ni en otros idiomas distintos del codigo.
- Sin datos de entrenamiento publicados: no se puede evaluar la composicion del dataset, posibles sesgos ni contaminacion.
- Longitud de contexto no documentada: no se puede asumir una ventana concreta.
- Modelo experimental de investigacion: no apto para produccion sin evaluacion adicional.
- El ajuste con RL sobre una unica tarea (`hinted-latex`) puede haber degradado capacidades generales del modelo base (olvido catastrofico).

## Enlaces

- Hugging Face: https://huggingface.co/davidheineman/nanogpt-pretraining-interaction-code-heavy-32m-latex
- Dataset: https://huggingface.co/datasets/davidheineman/hinted-rl-tasks
- NanoGPT (implementacion de referencia): https://github.com/karpathy/nanoGPT
