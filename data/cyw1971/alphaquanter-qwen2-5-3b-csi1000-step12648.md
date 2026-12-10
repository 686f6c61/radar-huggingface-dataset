# cyw1971/alphaquanter-qwen2.5-3b-csi1000-step12648

## Resumen

AlphaQuanter Qwen2.5-3B CSI1000 step12648 es un ajuste fino por aprendizaje por refuerzo (GRPO) del modelo Qwen2.5-3B-Instruct, publicado por el usuario cyw1971 y orientado a la toma de decisiones de inversion en el mercado de valores chino A-share. El modelo actua como un agente de temporizacion (timing) que, a partir de datos OHLCV de cinco acciones concretas, emite una decision de compra, venta o mantenimiento en el formato `<answer>BUY | SELL | HOLD</answer>`. Se trata de un checkpoint intermedio (paso global 12648 de 23985, aproximadamente el 53% del entrenamiento) extraido de un job de RL que aun seguia ejecutandose en el momento del empaquetado.

El modelo hereda la arquitectura transformer decoder-only de Qwen2.5-3B-Instruct, con 3.085.938.688 parametros en precision bf16 y un repositorio de 6,2 GB. Su contexto nativo es el de la familia Qwen2.5-3B (32 768 tokens), aunque el protocolo de inferencia del autor limita las respuestas a 4096 tokens y el bucle del agente a 8 turnos. La licencia es Apache-2.0, heredada del modelo base.

Su relevancia es acotada y muy especifica: no es un modelo de proposito general ni un lanzamiento oficial, sino un artefacto de investigacion reproducible para evaluar agentes de trading con RL. El propio autor advierte que no es el peso final del paper, que no sirve para continuar el entrenamiento GRPO (no incluye estados de Adam ni FSDP) y que no debe usarse para reportar resultados definitivos.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer decoder-only (Qwen2) |
| Parametros totales | 3.085.938.688 |
| Parametros activos | no disponible (no es MoE) |
| Longitud de contexto | 32 768 tokens (heredada de Qwen2.5-3B-Instruct); respuestas limitadas a 4096 tokens en el protocolo del autor |
| Tipos de cuantizacion | no disponible (pesos publicados en bf16; sin GGUF ni cuantizaciones oficiales) |
| Idiomas soportados | zh, en |
| Licencia | Apache-2.0 |
| Formato de pesos | safetensors (bf16, dos shards, ~6 GB) |

## Arquitectura y entrenamiento

El modelo parte de Qwen2.5-3B-Instruct, un transformer decoder-only con atencion causal estandar, RoPE y normalizacion RMSNorm, sin mecanismos de mezcla de expertos. Sobre esa base se aplico un ajuste fino con GRPO (Group Relative Policy Optimization), una variante de RL sin modelo critico que estima la ventaja a partir de un grupo de respuestas muestreadas por prompt. El experimento de cluster se denomino `csi1000_3b_rl_top5_full109_a800x2split`, con un tamano de grupo de 8 durante el entrenamiento y un maximo de 8 turnos por episodio del agente.

El entorno de entrenamiento es el bucle de agente Hermes de AlphaQuanter, con un conjunto de herramientas que garantiza unicamente datos OHLCV para acciones A. La funcion de recompensa (`my_reward_fn.py`) puntua las decisiones BUY/SELL/HOLD, aunque no se detalla su formula en la informacion disponible. El checkpoint publicado no incluye estados del optimizador ni del sistema de paralelismo FSDP, por lo que no permite reanudar el entrenamiento. Tampoco incluye el conjunto completo de CSI1000 ni ficheros de noticias o informes financieros: solo cinco acciones (SH688616, SH600768, SZ300743, SZ003011 y SZ300169) y sus series de precios y volumen.

## Capacidades

- Generacion de decisiones de trading en formato estructurado `<answer>BUY | SELL | HOLD</answer>` a partir de contexto de mercado.
- Razonamiento multi-turno dentro de un bucle de agente ReAct con hasta 8 turnos y llamadas a herramientas.
- Tool calling limitado: la herramienta `get_market_data` (OHLCV) es obligatoria; `get_stock_indicators` no esta registrada y devuelve error si se invoca.
- Procesamiento de series temporales financieras basicas (precio, apertura, maximo, minimo, volumen) para cinco tickers A-share.
- Capacidades multilingues heredadas del modelo base (chino e ingles), aunque el uso previsto es en chino.
- No dispone de vision, audio ni modo de razonamiento extendido (thinking mode) especifico.
- Capacidad general de texto y codigo residual del modelo base, no evaluada ni garantizada por el autor en este checkpoint.

## Casos de uso

- Investigacion academica en RL para finanzas: reproducir el protocolo de evaluacion del autor (`temperature=0`, `do_sample=false`, `n=1`, `free_cache_engine=true`) sobre el split `test_top5_mcap.parquet` para comparar checkpoints intermedios de un mismo entrenamiento GRPO.
- Backtesting de agentes de trading: integrar el modelo en el bucle `react_agent_loop.py` de AlphaQuanter para generar trayectorias BUY/SELL/HOLD sobre las cinco acciones soportadas y medir su comportamiento contra una linea base de reglas.
- Estudio de la evolucion del aprendizaje por refuerzo: al ser un checkpoint del paso 12648 de 23985, permite analizar como cambia la politica del agente a lo largo del entrenamiento comparandolo con otros snapshots del mismo job.
- Prueba de pipelines de despliegue de agentes con verl + vLLM: el paquete incluye `recipe/`, prompts y datos de validacion, lo que facilita montar un entorno `val_only=true` con `a800x2` y verificar la integracion completa.
- Analisis de robustez ante herramientas ausentes: el diseno devuelve cadenas de error cuando faltan ficheros de noticias o indicadores, lo que permite evaluar como el agente maneja informacion incompleta sin romper la ejecucion.
- Experimentacion con post-procesado hibrido: el script opcional `pilot_3layer_timing.py` entrena un LightGBM ligero sobre caracteristicas OHLCV causales y lo fusiona con las decisiones del agente mediante una compuerta de consistencia y escalado por volatilidad, sin modificar los pesos del modelo.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible. La model card no incluye metricas de MMLU, HumanEval, GSM8K ni resultados de rentabilidad o Sharpe del agente. El autor indica explicitamente que este paquete no debe usarse para reportar resultados definitivos del paper.

## Requisitos de hardware

- VRAM estimada para inferencia en bf16: aproximadamente 6,2 GB solo para pesos, mas overhead de activaciones y cache KV; en la practica se recomienda un minimo de 12-16 GB para contexto corto y bastante mas para contexto largo.
- GPU recomendadas por el autor: el experimento se ejecuto en A800 (referencia `a800x2`), aunque el modelo de 3B cabe en GPUs mas modestas.
- Cabe en GPU de consumo: si, en tarjetas con 16 GB o mas (RTX 4080, RTX 4090, RTX 3090) en bf16; en 8 GB requeriria cuantizacion, no publicada oficialmente.
- Opciones de despliegue: el autor valida verl + vLLM con `free_cache_engine=true`; tambien es cargable con `transformers` (`AutoModelForCausalLM.from_pretrained`). No se proporcionan recetas para llama.cpp, Ollama ni TGI, aunque el tag `text-generation-inference` sugiere compatibilidad basica.
- Latencia y throughput: no disponibles en la informacion proporcionada.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Enfoque | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| AlphaQuanter Qwen2.5-3B CSI1000 step12648 | 3,09 B | 32 768 | Agente de trading A-share con GRPO | Apache-2.0 | Hugging Face (checkpoint intermedio) |
| Qwen2.5-3B-Instruct | 3,09 B | 32 768 | Instruccion general | Apache-2.0 | Hugging Face (oficial) |
| Qwen2.5-7B-Instruct | ~7,6 B | 32 768 | Instruccion general | Apache-2.0 | Hugging Face (oficial) |
| FinGPT / FinRobot (familia) | variable | variable | LLM financiero | variable | GitHub / Hugging Face |

La comparacion directa con modelos financieros especializados no es posible con los datos disponibles: no hay benchmarks publicados de este checkpoint ni metricas comparables de rentabilidad. Frente a Qwen2.5-3B-Instruct, la diferencia es el ajuste GRPO para una tarea muy concreta (cinco tickers, salida BUY/SELL/HOLD), no una mejora general de capacidades.

## Limitaciones y advertencias

- Checkpoint intermedio (paso 12648 de 23985, ~53%): no es el peso final del paper ni representa el resultado definitivo del entrenamiento.
- No permite reanudar GRPO: no incluye estados de Adam ni ficheros FSDP `model_world_size_*.pt` / `optim_*.pt`.
- Cobertura minima: solo cinco acciones A-share (SH688616, SH600768, SZ300743, SZ003011, SZ300169); no debe usarse sobre el CSI1000 completo.
- Herramientas incompletas: `get_stock_indicators` no esta registrada y los ficheros de noticias e informes financieros no estan incluidos; el agente recibe cadenas de error en su lugar.
- Protocolo de inferencia estricto: requiere `temperature=0`, `do_sample=false`, `n=1` y `free_cache_engine=true`; alterar estos parametros produce salidas degeneradas o incoherentes segun el autor.
- Riesgo de alucinacion financiera: cualquier decision BUY/SELL/HOLD generada no constituye asesoramiento financiero ni debe usarse para operar con capital real.
- Sesgos: heredados del modelo base Qwen2.5-3B-Instruct y del conjunto de entrenamiento, limitado a cinco valores del mercado chino; no se documentan analisis de sesgo especificos.
- Idiomas: solo chino e ingles; el rendimiento en castellano no esta garantizado ni evaluado.
- Licencia Apache-2.0 permite uso comercial, pero el autor desaconseja explicitamente usar este paquete como resultado final o para reportar metricas del paper.
- Repositorio auxiliar: el GitHub `cyw1971/alphaquanter-csi1000-infer` solo contiene codigo y prompts, no los pesos de 6 GB.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/cyw1971/alphaquanter-qwen2.5-3b-csi1000-step12648
- Modelo base: https://huggingface.co/Qwen/Qwen2.5-3B-Instruct
- Codigo upstream AlphaQuanter: https://github.com/horizon-llm/AlphaQuanter
- Repositorio auxiliar de inferencia: https://github.com/cyw1971/alphaquanter-csi1000-infer
- Paper, blog o demo oficial: no disponible en la informacion proporcionada
