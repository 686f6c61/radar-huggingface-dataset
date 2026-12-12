# davidheineman/nanogpt-ladder-v3-code-heavy-64m-10tpp-seed-1337

## Resumen

NanoGPT 64M — Code heavy — 10 tokens per parameter es un modelo de lenguaje de pequeno tamano (64 millones de parametros) entrenado desde cero con la arquitectura NanoGPT, el framework minimo de entrenamiento de GPT-2 popularizado por Andrej Karpathy. Lo publica el usuario davidheineman bajo el identificador `davidheineman/nanogpt-ladder-v3-code-heavy-64m-10tpp-seed-1337`, y forma parte de una serie de experimentos etiquetados como "science-of-rl-data", orientados a estudiar como la composicion del corpus de preentrenamiento y el presupuesto de tokens afectan al comportamiento del modelo.

El modelo se ha preentrenado sobre una mezcla "code-heavy" (con peso elevado de codigo) durante 10 tokens por parametro, es decir, aproximadamente 640 millones de tokens de entrenamiento. Es un checkpoint de investigacion, no un modelo listo para produccion: su interes reside en servir como punto de comparacion controlado dentro de una "escalera" (ladder) de experimentos con distintas mezclas de datos, presupuestos de tokens y semillas aleatorias (en este caso, seed 1337).

Por su tamano y su naturaleza experimental, resulta relevante para quienes investigan leyes de escala, ablaciones de mezcla de datos o el efecto de la semilla en modelos pequenos. No esta pensado como asistente general ni como modelo de codigo de uso real; su valor es metodologico.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer decoder-only tipo GPT-2 (NanoGPT) |
| Parametros totales | 64M |
| Parametros activos | no aplica (no es MoE) |
| Longitud de contexto | no disponible |
| Tipos de cuantizacion | no disponible (pesos en formato nativo PyTorch) |
| Idiomas soportados | no disponible |
| Licencia | no disponible |
| Formato de pesos | `model.pt` (PyTorch nativo), codigo en `model.py` |

## Arquitectura y entrenamiento

El modelo sigue la implementacion NanoGPT de GPT-2: un transformer decoder-only con atencion causal multi-cabeza, normalizacion tipo LayerNorm y embeddings de tokens y posiciones aprendidos. NanoGPT es una reimplementacion minimalista y reproducible, sin optimizaciones de inferencia especificas ni variantes arquitectonicas modernas (no usa RoPE, GQA ni SwiGLU de forma declarada en la informacion disponible).

El preentrenamiento se realizo sobre una mezcla de datos "code-heavy" durante 10 tokens por parametro, lo que equivale a unos 640 millones de tokens para un modelo de 64M. La model card no detalla la composicion exacta del dataset, el numero de pasos, el optimizador, la tasa de aprendizaje ni si hubo fases posteriores de ajuste (SFT, RLHF o DPO). El sufijo `seed-1337` indica que este checkpoint es una de varias ejecuciones con la misma configuracion pero distinta semilla, lo que sugiere que el objetivo del autor es medir varianza entre semillas, un aspecto habitual en estudios de "science of RL data".

## Capacidades

- Generacion de texto autoregresiva basica, limitada por el tamano de 64M de parametros.
- Mayor exposicion a codigo que a texto natural, dado el sesgo "code-heavy" del corpus, aunque sin garantias de calidad funcional.
- No se declara soporte de tool calling ni function calling.
- No se declara soporte de agentes ni razonamiento multi-paso.
- Capacidades multilingues: no disponibles; el corpus no esta documentado.
- No se declara modo de razonamiento (thinking), vision, audio ni ninguna modalidad adicional.
- Uso previsto como checkpoint de investigacion y referencia comparativa, no como modelo de proposito general.

## Casos de uso

- Ablaciones de mezcla de datos: comparar este checkpoint "code-heavy" con otros de la misma escalera (por ejemplo, mezclas balanceadas o centradas en texto) para medir el efecto de la composicion del corpus en la perplejidad y en la generacion de codigo.
- Estudios de varianza entre semillas: al existir variantes con la misma configuracion y distinta seed, permite estimar cuanto de una diferencia observada se debe al azar del inicializacion y del orden de los datos.
- Reproduccion de leyes de escala: con 10 tokens por parametro y 64M de parametros, sirve como punto de la curva para ajustar relaciones entre computo, datos y perdida.
- Validacion de pipelines de entrenamiento NanoGPT: su reducido tamano permite entrenar y evaluar en una sola GPU consumer, util para probar infraestructura antes de escalar.
- Docencia y formacion: ejemplo manejable de modelo GPT-2 completo, con `model.py` incluido, para explicar el ciclo de preentrenamiento y evaluacion.
- Generacion de codigo a pequena escala en entornos controlados: puede usarse para estudiar sesgos hacia sintaxis de codigo, siempre con expectativas de calidad muy limitadas por el tamano.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible.

## Requisitos de hardware

- VRAM estimada para inferencia en precision completa (fp32): aproximadamente 0,25 GB solo para pesos (64M x 4 bytes), mas activaciones y cache KV, en torno a 0,5-1 GB en la practica.
- En fp16/bf16: unos 0,13 GB de pesos; cabe holgadamente en cualquier GPU consumer.
- GPU recomendadas: cualquier GPU con al menos 2-4 GB de VRAM; RTX 3060, RTX 4090, T4, A100 o H100 son mas que suficientes. Tambien puede ejecutarse en CPU para pruebas.
- Cabe en GPU consumer sin problema, incluidas integradas con suficiente memoria compartida.
- Opciones de despliegue: al estar en formato PyTorch nativo de NanoGPT, lo natural es cargarlo con el `model.py` del repositorio. Para vLLM, llama.cpp, Ollama o TGI seria necesario convertir los pesos a los formatos soportados (GGUF, safetensors), conversion no documentada por el autor.
- Latencia y throughput: no disponibles; por el tamano, se espera latencia de milisegundos por token en GPU moderna, pero no hay cifras publicadas.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Enfoque | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| NanoGPT 64M code-heavy (este) | 64M | no disponible | Preentrenamiento code-heavy, 10 TPP | no disponible | Hugging Face |
| GPT-2 small (OpenAI) | 124M | 1024 | Preentrenamiento general web | MIT | Hugging Face |
| SmolLM-135M (HuggingFace) | 135M | 2048 | Preentrenamiento general multilingue | Apache 2.0 | Hugging Face |
| TinyLlama-1.1B | 1,1B | 2048 | Preentrenamiento + SFT | Apache 2.0 | Hugging Face |

La comparacion es aproximada: los tres alternativos son modelos publicados con documentacion de entrenamiento y evaluaciones, mientras que este checkpoint es un artefacto de investigacion sin benchmarks ni licencia declarada. La eleccion entre ellos depende de si se busca un modelo usable o un punto de control experimental.

## Limitaciones y advertencias

- Modelo de 64M de parametros: capacidad linguistica y de codigo muy limitada; no es adecuado para tareas de produccion.
- Sin licencia declarada: no se puede asumir permiso de uso comercial; hay que contactar con el autor o tratar el modelo como solo para investigacion.
- Sin informacion sobre sesgos, composicion del dataset ni filtrado de datos; pueden aparecer sesgos y contenido problematico del corpus de entrenamiento.
- Riesgo alto de alucinacion y de generar codigo sintacticamente plausible pero incorrecto.
- Contexto e idiomas no documentados; no se puede garantizar un comportamiento multilingue ni una ventana de contexto concreta.
- Formato de pesos nativo de NanoGPT: requiere el `model.py` del repositorio y no es directamente compatible con servidores de inferencia estandar sin conversion.
- Checkpoint de una unica semilla: los resultados pueden no ser representativos de la configuracion; hay que comparar con las otras semillas de la escalera.
- Fecha de creacion futura en los metadatos (2026): conviene verificar la integridad y procedencia del repositorio antes de usarlo.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/davidheineman/nanogpt-ladder-v3-code-heavy-64m-10tpp-seed-1337
- Repositorio NanoGPT de referencia: https://github.com/karpathy/nanoGPT
- Perfil del autor en Hugging Face: https://huggingface.co/davidheineman
