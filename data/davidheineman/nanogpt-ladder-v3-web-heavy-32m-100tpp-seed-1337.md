# davidheineman/nanogpt-ladder-v3-web-heavy-32m-100tpp-seed-1337

## Resumen

NanoGPT 32M — Web heavy — 100 tokens per parameter es un modelo de lenguaje de pequeno tamano (32 millones de parametros) entrenado desde cero con la arquitectura NanoGPT, el conocido framework minimalista de Andrej Karpathy para reproducir GPT-2. Lo publica el usuario davidheineman en Hugging Face como parte de una linea de trabajo orientada a la "ciencia de los datos de RL" (science-of-rl-data), es decir, al estudio sistematico de como la composicion del corpus de entrenamiento afecta al comportamiento del modelo.

El modelo concreto corresponde a la variante "web-heavy": el dataset de preentrenamiento esta sesgado hacia datos de web, y se ha entrenado durante 100 tokens por parametro (aproximadamente 3.200 millones de tokens para 32 millones de parametros). El identificador incluye tambien una semilla fija (seed 1337), lo que sugiere que forma parte de un barrido experimental reproducible con multiples configuraciones de mezcla de datos y semillas.

Su relevancia no esta en competir con modelos de produccion, sino en servir como punto de referencia controlado y reproducible para investigadores que estudian el impacto de la mezcla de datos, el numero de tokens por parametro y la aleatoriedad de la inicializacion en modelos pequenos. El repositorio es muy ligero (0,1 GB) y los pesos se distribuyen en formato nativo de PyTorch (`model.pt`), acompanados del codigo de arquitectura (`model.py`).

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer decoder-only (NanoGPT, estilo GPT-2) |
| Parametros totales | 32 millones (aproximado, segun nombre del modelo) |
| Parametros activos | no disponible (no es MoE) |
| Longitud de contexto | no disponible |
| Tipos de cuantizacion | no disponible (pesos en formato nativo PyTorch) |
| Idiomas soportados | no disponible |
| Licencia | no disponible |
| Formato de pesos | `model.pt` (PyTorch nativo, compatible con NanoGPT) |

## Arquitectura y entrenamiento

La arquitectura es un transformer decoder-only de tipo GPT-2 implementado en NanoGPT, con el codigo disponible en el archivo `model.py` del repositorio. NanoGPT emplea las convenciones clasicas de GPT-2: atencion multi-cabeza causal, capas de normalizacion tipo LayerNorm, embeddings posicionales aprendidos y una cabeza de lenguaje lineal sobre el vocabulario. El modelo tiene 32 millones de parametros, un orden de magnitud propio de los modelos educativos y de investigacion, no de despliegue en produccion.

El preentrenamiento se realizo sobre una mezcla de datos "web-heavy" durante 100 tokens por parametro, lo que equivale a unos 3.200 millones de tokens para este tamano. No se especifica en la informacion disponible la composicion exacta del dataset, el tokenizador empleado, ni si hubo fases posteriores de ajuste (SFT, RLHF o DPO). El identificador incluye una semilla concreta (1337) y la etiqueta `science-of-rl-data`, lo que indica que el modelo forma parte de un estudio comparativo sobre mezclas de datos y no de un lanzamiento orientado a uso general.

## Capacidades

- Generacion de texto autoregresiva basica, limitada por su tamano de 32 millones de parametros.
- Modelado de lenguaje de siguiente token; util como banco de pruebas de tecnicas de entrenamiento y evaluacion.
- Reproducibilidad experimental: semilla fija (1337) y configuracion de mezcla de datos documentada en el nombre.
- No se documenta soporte de tool calling, function calling ni razonamiento multi-paso.
- No se documenta capacidad multilingue especifica ni modo de razonamiento extendido (thinking mode).
- No se documentan capacidades de vision, audio ni multimodalidad.

## Casos de uso

- Investigacion sobre mezclas de datos: comparar esta variante "web-heavy" con otras mezclas del mismo barrido para medir el efecto de la composicion del corpus en la perplejidad y en tareas downstream.
- Estudios de escalado de tokens por parametro: usar el punto de 100 tokens por parametro como referencia dentro de una curva que relacione tokens vistos y calidad del modelo.
- Reproduccion de experimentos: gracias a la semilla fija y al codigo en `model.py`, sirve para replicar resultados y validar pipelines de entrenamiento propios.
- Docencia y formacion: modelo lo bastante pequeno para entrenarse y ejecutarse en hardware modesto, util para explicar el funcionamiento interno de un transformer decoder-only.
- Pruebas de infraestructura: validar frameworks de entrenamiento distribuido, checkpoints y utilidades de evaluacion con un modelo de 0,1 GB antes de escalar a modelos mayores.
- Generacion de texto de baja exigencia en entornos controlados: prototipos de completado o generacion de texto donde la calidad no es critica y prima la ligereza del modelo.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible.

## Requisitos de hardware

- VRAM estimada para inferencia: el modelo de 32 millones de parametros ocupa del orden de 128 MB en fp32 y unos 64 MB en fp16; con overhead de activaciones y contexto, cabe holgadamente en cualquier GPU consumer con 4 GB o mas.
- GPU recomendadas: cualquier GPU moderna es suficiente; una RTX 3060, RTX 4090, A100 o H100 lo ejecutan sin problema, aunque el modelo no aprovecha la capacidad de las GPU de gama alta.
- Cabe en GPU consumer: si, en practicamente todas las GPU dedicadas actuales e incluso en CPU para inferencia no interactiva.
- Opciones de despliegue: al estar en formato PyTorch nativo de NanoGPT, la via natural es cargar `model.pt` con el codigo de `model.py`; para llevarlo a llama.cpp, Ollama o vLLM seria necesario convertirlo a GGUF u otro formato soportado, conversion no documentada en la informacion disponible.
- Latencia y throughput: no disponibles; por el tamano del modelo se espera una latencia muy baja en GPU, pero no hay cifras publicadas.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Licencia | Formato | Disponibilidad |
|---|---|---|---|---|---|
| NanoGPT 32M web-heavy (este modelo) | 32 M | no disponible | no disponible | `model.pt` (PyTorch) | Hugging Face, 34 descargas |
| GPT-2 small (OpenAI) | 124 M | 1024 tokens | MIT | PyTorch, TensorFlow, GGUF | Amplia, via Hugging Face |
| Pythia-70M (EleutherAI) | 70 M | 2048 tokens | Apache 2.0 | safetensors, PyTorch | Amplia, con suite de checkpoints |
| SmolLM-135M (Hugging Face) | 135 M | 2048 tokens | Apache 2.0 | safetensors, GGUF | Amplia, optimizado para edge |

La comparativa es orientativa: este modelo es un artefacto de investigacion con fines de reproducibilidad, mientras que las alternativas citadas son lanzamientos con licencia clara y ecosistema de herramientas maduro. No hay datos de rendimiento publicados para el modelo de davidheineman que permitan una comparacion cuantitativa.

## Limitaciones y advertencias

- Ausencia de licencia declarada: no se especifica licencia, por lo que el uso comercial queda en un limbo legal y requiere contactar con el autor.
- Idiomas no documentados: no se indica que idiomas cubre el entrenamiento, lo que impide garantizar calidad fuera del ingles u otros idiomas presentes en el corpus web.
- Riesgo elevado de alucinacion y texto incoherente: con 32 millones de parametros y unos 3.200 millones de tokens vistos, la calidad de generacion es muy limitada frente a modelos modernos.
- Contexto no documentado: se desconoce la ventana de contexto efectiva, lo que complica su uso en tareas que requieran entradas largas.
- Sesgos del corpus web: al ser una mezcla "web-heavy", es probable que herede sesgos, toxicidad y ruido propios de datos raspados de internet, aunque no se detalla su filtrado.
- Sin garantias de produccion: es un artefacto experimental de un barrido de investigacion, no un modelo validado para despliegue.
- Formato no estandar: al distribuirse solo como `model.pt` nativo de NanoGPT, requiere el codigo del autor y no es directamente compatible con herramientas de inferencia populares sin conversion.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/davidheineman/nanogpt-ladder-v3-web-heavy-32m-100tpp-seed-1337
- Repositorio NanoGPT de Andrej Karpathy: https://github.com/karpathy/nanoGPT
- GPT-2 small (referencia arquitectonica): https://huggingface.co/openai-community/gpt2
- Pythia (EleutherAI, modelos pequenos comparables): https://huggingface.co/EleutherAI/pythia-70m
- SmolLM (Hugging Face, modelos pequenos comparables): https://huggingface.co/HuggingFaceTB/SmolLM-135M
