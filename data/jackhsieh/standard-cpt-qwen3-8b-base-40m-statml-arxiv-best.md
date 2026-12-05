# JackHsieh/standard-CPT.Qwen3-8B-Base.40M.statML-arxiv.best

## Resumen

standard-CPT.Qwen3-8B-Base.40M.statML-arxiv.best es un modelo derivado de Qwen/Qwen3-8B-Base obtenido mediante continued pretraining (CPT) con prediccion estandar del siguiente token, sin modo de razonamiento explicito (el autor lo etiqueta como "thoughtless"). Lo desarrolla el usuario JackHsieh y se publica bajo licencia Apache 2.0. El objetivo del experimento es adaptar el modelo base a un dominio concreto de estadistica y machine learning extraido de arXiv, midiendo el efecto de distintas tasas de aprendizaje y de la mezcla de datos de replay.

El modelo conserva la arquitectura y el tamano del Qwen3-8B-Base original: 8.190.735.360 parametros totales en formato safetensors, con un repositorio de 32,8 GB que corresponde a los pesos en fp32 exportados sin casting. El entrenamiento se realizo sobre una ventana i.i.d. de 40 millones de tokens del corpus statML-arxiv, con un 25 % de replay procedente de DCLM, durante 2 epocas y 812 pasos, usando 8 GPU H100 con FSDP2, pesos maestros en fp32 y computo en bf16.

La relevancia de esta ficha es acotada: no se trata de un modelo generalista nuevo ni de un lanzamiento con benchmarks publicos, sino de un checkpoint de investigacion que documenta una receta reproducible de CPT sobre Qwen3-8B-Base. Su interes esta en el detalle de hiperparametros, la curva de validacion (1,19870 nats/token en el split de test de 20M de tokens) y la posibilidad de reutilizar el pipeline para adaptar Qwen3-8B a otros dominios tecnicos.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer decoder-only (heredada de Qwen3-8B-Base) |
| Parametros totales | 8.190.735.360 |
| Parametros activos | no disponible (no es MoE) |
| Longitud de contexto | no disponible (documentos de entrenamiento de 4096 tokens) |
| Tipos de cuantizacion | no disponible (pesos publicados en fp32) |
| Idiomas soportados | no disponible |
| Licencia | Apache 2.0 |
| Formato de pesos | safetensors (copia maestra fp32, exportada sin casting) |

## Arquitectura y entrenamiento

El modelo parte de Qwen/Qwen3-8B-Base, un transformer decoder-only de 8,19 mil millones de parametros. El CPT no introduce cambios arquitectonicos: se reutiliza el mismo grafo y se ajustan los pesos con prediccion estandar del siguiente token, sin etiquetas de razonamiento ni fases de RLHF o DPO posteriores segun la model card. El autor describe el proceso como "thoughtless", es decir, sin modo de pensamiento explicito.

El entrenamiento usa una ventana i.i.d. de 40 millones de tokens del dataset JackHsieh/statML-arxiv-iid-160M-20M (concretamente train[:9728], documentos de 4096 tokens), mezclada con un 25 % de replay de JackHsieh/dclm-replay.seq-4096.tokens-32B y reordenada en cada epoca. La optimizacion emplea AdamW con lr 3e-06, betas 0,9/0,95, eps 1e-08, weight decay 0,01, schedule coseno con 5 % de warmup hasta 0, grad clip 1,0, batch de 32 documentos, 2 epocas (812 pasos) y semilla 0. El sistema es FSDP2 full-shard con pesos maestros en fp32, computo bf16 y flash-attention-2 sobre 8 GPU H100. El checkpoint publicado corresponde a la mejor celda del barrido de learning rate x replay, seleccionada por la perdida de validacion final y reejecutada con checkpoint final.

## Capacidades

- Generacion de texto autoregresiva estandar, heredada de Qwen3-8B-Base.
- Razonamiento y conocimiento tecnico en estadistica y machine learning, presumiblemente reforzado por el corpus statML-arxiv, aunque no hay evaluacion publicada que lo cuantifique.
- Generacion de codigo y matematicas: capacidad heredada del modelo base, sin validacion especifica en esta model card.
- Tool calling / function calling: no disponible como capacidad declarada en la model card.
- Soporte de agentes y razonamiento multi-paso: no disponible como capacidad declarada.
- Capacidades multilingues: no disponibles; la model card no especifica idiomas.
- Modo de pensamiento explicito: no incluido (el autor lo etiqueta como "thoughtless").
- Vision y audio: no disponibles.

## Casos de uso

- Adaptacion a dominio estadistico: el modelo puede emplearse como base para tareas de comprension y generacion de texto tecnico en estadistica y machine learning, aprovechando el CPT sobre statML-arxiv. Es adecuado porque el corpus de ajuste esta centrado en ese dominio, aunque conviene validar con datos propios.
- Generacion de resumenes de articulos tecnicos: dado un paper o fragmento de arXiv, el modelo puede producir resumenes o explicaciones, apoyandose en el vocabulario y las convenciones del dominio aprendidas durante el CPT.
- Punto de partida para fine-tuning supervisado: al ser un checkpoint CPT sobre Qwen3-8B-Base, sirve como inicializacion para SFT o DPO en tareas especificas, con la ventaja de partir de un modelo ya expuesto a literatura estadistica.
- Experimentacion academica en CPT: el repositorio documenta hiperparametros, dataset y curva de validacion, lo que lo hace util para reproducir o comparar recetas de continued pretraining sobre Qwen3-8B.
- Asistencia en redaccion tecnica: generacion de borradores de secciones metodologicas o descripciones de experimentos, con revision humana obligatoria por el riesgo de alucinacion.
- Evaluacion de tecnicas de replay: el modelo permite estudiar como afecta una mezcla del 25 % de DCLM al olvido catastrofico en modelos de 8B, comparando con el base original.
- Prototipado de pipelines de inferencia: al estar en safetensors y ser compatible con el ecosistema Qwen3, puede cargarse en frameworks estandar para pruebas de integracion, siempre que se cuantice previamente para reducir VRAM.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible. El unico dato de rendimiento reportado es la perdida de validacion final: 1,19870 nats/token en el split de test de 20M de tokens (1,19866 en la celda del barrido).

## Requisitos de hardware

- VRAM estimada para inferencia en fp32: aproximadamente 32,8 GB solo para pesos, mas overhead de activaciones y cache KV; en la practica requiere GPUs de 40-80 GB.
- VRAM estimada en bf16/fp16: alrededor de 16,4 GB para pesos, mas overhead; cabe en GPUs de 24 GB con cuantizacion o en 40-80 GB sin ella.
- VRAM estimada en cuantizacion de 8 bits: aproximadamente 8-9 GB para pesos; viable en RTX 4090 (24 GB) y GPUs consumer de gama alta.
- VRAM estimada en cuantizacion de 4 bits: aproximadamente 4-5 GB para pesos; viable en GPUs consumer de 8-12 GB, con perdida de calidad no evaluada.
- GPU recomendadas: H100 o A100 para inferencia sin cuantizar; RTX 4090, RTX 3090 o L40S para cuantizaciones de 8 y 4 bits.
- Opciones de despliegue: vLLM, TGI, llama.cpp u Ollama tras conversion a GGUF, y transformers con accelerate; la model card no confirma compatibilidad explicita con cada framework.
- Latencia y throughput estimados: no disponibles.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Licencia | Notas |
|---|---|---|---|---|
| standard-CPT.Qwen3-8B-Base.40M.statML-arxiv.best | 8,19B | no disponible | Apache 2.0 | CPT de dominio sobre statML-arxiv, sin benchmarks publicados |
| Qwen/Qwen3-8B-Base | 8,19B | no disponible | Apache 2.0 | Modelo base original, sin CPT de dominio |
| Qwen/Qwen3-8B | 8,19B | no disponible | Apache 2.0 | Variante instruct con modo de razonamiento |
| Llama 3.1 8B | 8,03B | 128K (segun documentacion del modelo) | Llama 3.1 Community License | Alternativa generalista de tamano similar, con benchmarks publicos |

La comparacion de rendimiento no es posible con los datos disponibles: el checkpoint no publica evaluaciones y el autor no reporta comparaciones con el base original mas alla de la perdida de validacion.

## Limitaciones y advertencias

- No se han publicado evaluaciones de sesgo, toxicidad o alineacion para este checkpoint.
- Riesgo de alucinacion elevado en tareas factuales, ya que se trata de un modelo base sin fase instruct ni RLHF.
- La model card no especifica idiomas soportados; el CPT se realizo sobre un corpus en ingles de arXiv, lo que puede degradar el rendimiento en castellano respecto al base.
- El modelo no incluye modo de razonamiento explicito ("thoughtless"), por lo que no debe esperarse el comportamiento de Qwen3-8B en tareas de cadena de pensamiento.
- La licencia Apache 2.0 permite uso comercial, pero el autor no ofrece garantias ni soporte; conviene verificar las condiciones del modelo base Qwen3-8B-Base.
- El checkpoint esta publicado en fp32, lo que multiplica el espacio en disco y la VRAM necesaria; es necesario cuantizar para despliegues en produccion.
- Al ser un CPT de dominio, existe riesgo de olvido catastrofico de capacidades generales; el 25 % de replay mitiga pero no elimina este efecto.
- No hay informacion sobre latencia, throughput ni comportamiento en contextos largos, por lo que no se recomienda su uso en produccion sin una evaluacion previa.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/JackHsieh/standard-CPT.Qwen3-8B-Base.40M.statML-arxiv.best
- Modelo base: https://huggingface.co/Qwen/Qwen3-8B-Base
- Dataset de entrenamiento: https://huggingface.co/datasets/JackHsieh/statML-arxiv-iid-160M-20M
- Dataset de replay: https://huggingface.co/datasets/JackHsieh/dclm-replay.seq-4096.tokens-32B
- Registro de entrenamiento (wandb): https://wandb.ai/latent-thoughts/prestar/runs/pil970sf
