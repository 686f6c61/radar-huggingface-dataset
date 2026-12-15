# AkkiMaharaj/slm-30m-base

## Resumen

SLM-30M-Base es un modelo de lenguaje de 30 millones de parametros con arquitectura GPT decoder-only, desarrollado por AkkiMaharaj como proyecto personal de aprendizaje. Su objetivo explicito es entender desde dentro el funcionamiento de un modelo de lenguaje: tokenizacion, atencion y bucle de entrenamiento, implementandolo todo desde cero en lugar de recurrir a librerias de alto nivel.

El modelo se entreno exclusivamente sobre un volcado de Wikipedia en ingles (`wikimedia/wikipedia`, `20231101.en`), con un tokenizador BPE byte-level propio de 16.384 tokens y una ventana de contexto de solo 512 tokens. No ha pasado por fine-tuning para ninguna tarea downstream; el autor remite a una variante `slm-30m-qa` para preguntas y respuestas.

Su relevancia es fundamentalmente didactica: sirve como referencia minima y reproducible para estudiar el ciclo completo de preentrenamiento de un transformer causal, no como herramienta de produccion. El propio autor advierte de que no es comparable a LLMs de produccion y de que puede generar texto incoherente o repetitivo fuera de distribucion.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | GPT decoder-only (transformer causal) |
| Parametros totales | 30 millones (aproximado, segun nombre y descripcion) |
| Parametros activos | no disponible (no es MoE) |
| Longitud de contexto | 512 tokens |
| Tipos de cuantizacion | no disponible |
| Idiomas soportados | ingles |
| Licencia | MIT |
| Formato de pesos | PyTorch (`latest.pt`, pickle completo o state_dict) |

Datos adicionales de arquitectura: 8 capas, 8 cabezas de atencion, dimension de embedding 512, embeddings de entrada y salida con pesos compartidos (weight tying). Tamano del repositorio: 0,4 GB.

## Arquitectura y entrenamiento

El modelo es un transformer decoder-only clasico de estilo GPT, con 8 capas y 8 cabezas de atencion sobre una dimension de embedding de 512. Emplea `scaled_dot_product_attention` de PyTorch (con FlashAttention cuando esta disponible) y comparte los pesos entre la capa de embedding de entrada y la proyeccion de salida, una practica habitual para reducir parametros en modelos pequenos.

El preentrenamiento se realizo sobre un unico volcado de Wikipedia en ingles con tokenizador BPE byte-level de vocabulario 16.384. El optimizador fue AdamW (beta1=0,9, beta2=0,95, weight decay 0,1) con un schedule de cosine annealing con warmup (pico 1e-3, minimo 1e-4), acumulacion de gradientes y clipping de gradientes a 1,0. El numero total de tokens vistos no esta publicado: la propia model card deja un marcador sin rellenar para ese dato. No se menciona RLHF, DPO ni ninguna fase de alineacion posterior.

## Capacidades

- Generacion de texto autoregresiva en ingles, limitada a la ventana de 512 tokens.
- Modelado de lenguaje causal basico: continuacion de prompts y generacion de texto libre.
- Capacidad de aprendizaje de patrones sintacticos y estadisticas del ingles presentes en Wikipedia.
- No dispone de tool calling ni function calling.
- No dispone de soporte para agentes ni razonamiento multi-paso.
- No dispone de modo de razonamiento explicito (etiquetas think) ni de vision o audio.
- Multilingue: no; solo ingles.
- No ha recibido fine-tuning para tareas downstream (el autor remite a `slm-30m-qa` para Q&A).

## Casos de uso

- Docencia y estudio de transformers: el modelo permite inspeccionar un GPT completo, pequeno y entrenado desde cero, con codigo de entrenamiento propio, para explicar tokenizacion, atencion y schedule de aprendizaje en un curso o taller.
- Experimentos de tokenizacion: al incluir un tokenizador BPE byte-level propio de 16.384 tokens, sirve para analizar el efecto del tamano de vocabulario en modelos pequenos y comparar con tokenizadores estandar.
- Reproduccion de pipelines de preentrenamiento: su configuracion (AdamW, cosine annealing, gradient clipping, weight tying) es un ejemplo minimo reproducible para validar infraestructura de entrenamiento antes de escalar a modelos mayores.
- Pruebas de mecanismos de atencion: con solo 8 capas y contexto de 512 tokens, es adecuado para comparar implementaciones de atencion (scaled dot-product frente a FlashAttention) y medir diferencias de rendimiento sin coste elevado.
- Base para fine-tuning didactico: al estar bajo licencia MIT y ser pequeno, puede usarse como punto de partida para ejercicios de fine-tuning supervisado en tareas acotadas, como el propio autor hace con `slm-30m-qa`.
- Evaluacion de tecnicas de decodificacion: su tamano permite ejecutar barridos de temperatura, top-k y top-p en CPU en segundos, util para ilustrar el efecto de cada parametro en la generacion.
- No es adecuado para atencion al cliente, generacion de codigo en produccion, agentes ni ninguna aplicacion que requiera fiabilidad.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible.

## Requisitos de hardware

- VRAM estimada para inferencia: aproximadamente 120 MB en fp32 (30M parametros x 4 bytes), unos 60 MB en fp16/bf16 y menos de 40 MB en cuantizacion de 8 bits. El repositorio ocupa 0,4 GB, lo que sugiere que los pesos se almacenan en fp32 junto con algun otro artefacto.
- GPU recomendadas: cualquier GPU, incluso integrada; el modelo cabe holgadamente en tarjetas consumer de gama baja (GTX 1050, RTX 3050, etc.) y en CPU.
- Cabe en consumer GPU: si, en practicamente cualquier GPU actual y tambien en CPU.
- Opciones de despliegue: al ser un checkpoint PyTorch (`latest.pt`) sin conversion publicada, el despliegue natural es cargarlo con PyTorch en un script propio. No hay pesos GGUF, safetensors ni integracion documentada con vLLM, llama.cpp, Ollama o TGI.
- Latencia y throughput estimados: no disponibles; por el tamano (30M parametros, contexto 512) la inferencia en CPU deberia ser del orden de decenas de tokens por segundo, pero no hay mediciones publicadas.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Licencia | Disponibilidad | Notas |
|---|---|---|---|---|---|
| SLM-30M-Base | 30M | 512 | MIT | Hugging Face (repo propio) | Entrenado desde cero sobre Wikipedia en ingles; uso educativo |
| GPT-2 small | 124M | 1024 | MIT | Hugging Face (openai-community) | Referencia historica de decoder-only pequeno; mucho mas entrenado y evaluado |
| TinyStories (modelos de ~30M) | ~30M | 512-1024 | MIT/varias | Hugging Face | Entrenados en corpus sintetico infantil; mejor coherencia en textos cortos |
| SmolLM-135M | 135M | 2048 | Apache 2.0 | Hugging Face (HuggingFaceTB) | Modelo pequeno moderno con dataset curado y benchmarks publicados |

La comparativa es orientativa: SLM-30M-Base no publica benchmarks, por lo que no puede establecerse una comparacion cuantitativa de rendimiento con estas alternativas. Su ventaja diferencial es la transparencia didactica y el codigo propio; su desventaja, la ausencia de evaluacion y de soporte de despliegue estandar.

## Limitaciones y advertencias

- Entrenado sobre un unico volcado de Wikipedia en ingles: el modelo refleja los sesgos y la cobertura tematica de esa fuente.
- Riesgo alto de alucinacion y de texto incoherente o repetitivo, especialmente fuera de distribucion; el propio autor lo advierte.
- Ventana de contexto muy limitada (512 tokens), insuficiente para documentos o conversaciones multi-turno largas.
- Solo ingles; no hay soporte multilingue.
- No ha recibido fine-tuning ni alineacion (RLHF/DPO), por lo que no hay garantias de utilidad, seguridad ni seguimiento de instrucciones.
- Licencia MIT: permite uso comercial y modificacion con atribucion, pero el modelo no esta pensado ni validado para produccion.
- El formato de pesos es un pickle de PyTorch (`latest.pt`), lo que implica riesgos de seguridad al cargar checkpoints de terceros y requiere definir la clase del modelo antes de cargar el state_dict.
- El numero de tokens de entrenamiento no esta publicado, lo que impide estimar el grado de saturacion del entrenamiento.
- Sin benchmarks publicados: no hay evidencia cuantitativa de su calidad.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/AkkiMaharaj/slm-30m-base
- Dataset de entrenamiento (Wikipedia en ingles): https://huggingface.co/datasets/wikimedia/wikipedia
- Variante fine-tuned para Q&A mencionada por el autor: `slm-30m-qa` (no se proporciona URL en la informacion disponible)
