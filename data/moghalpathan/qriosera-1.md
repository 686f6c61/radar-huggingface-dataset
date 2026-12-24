# MoghalPathan/QrioSera-1

## Resumen

QrioSera-1 es un modelo de lenguaje de tipo GPT, escrito y entrenado desde cero en PyTorch por MoghalPathan, un proyecto personal de aprendizaje. Se trata de un transformer decoder-only de 29.430.784 parámetros (8 capas, 8 cabezas de atención, ancho 512) con una ventana de contexto de 256 tokens y un tokenizador BPE a nivel de byte con vocabulario de 8000 entradas.

El modelo se entrena exclusivamente sobre el conjunto TinyStories (Eldan y Li, 2023, arXiv:2305.07759), en concreto 500.000 historias (110,7 millones de tokens) y 5000 historias de validación. Su objetivo declarado es generar cuentos infantiles cortos en inglés, no actuar como asistente conversacional ni responder preguntas.

Su relevancia es limitada fuera del ámbito didáctico: el entrenamiento completo se realizó en una GPU T4 gratuita de Google Colab en unos 30 minutos, con pérdida de validación de 1,7746 en la iteración 4750, lo que lo convierte en una referencia práctica para reproducir el ciclo completo de entrenamiento de un LM de juguete con arquitectura propia.

## Especificaciones técnicas

| Parámetro | Valor |
|---|---|
| Arquitectura | Transformer decoder-only con pre-LayerNorm y embeddings de entrada y salida compartidos (tied embeddings) |
| Parámetros totales | 29.430.784 |
| Parámetros activos | No aplica (modelo denso, no MoE) |
| Longitud de contexto | 256 tokens |
| Tipos de cuantización | No disponible (solo checkpoint fp32 en PyTorch) |
| Idiomas soportados | Inglés |
| Licencia | Apache 2.0 |
| Formato de pesos | PyTorch checkpoint (`qriosera_30m.pt`, fp32, con pesos y configuración) |
| Capas, cabezas, ancho | 8, 8, 512 |
| Tokenizador | Byte-level BPE, vocabulario de 8000 |
| Tamaño del repositorio | 0,1 GB |
| Pipeline | text-generation |

## Arquitectura y entrenamiento

La arquitectura es un transformer decoder-only con pre-LayerNorm, 8 capas, 8 cabezas de atención y dimensión de modelo 512, con los embeddings de entrada y de salida compartidos para reducir el número de parámetros. El tokenizador es un BPE a nivel de byte con vocabulario de 8000 tokens.

El entrenamiento utilizó 500.000 historias del dataset TinyStories (110,7 millones de tokens) y 5000 historias para validación. Se ejecutaron 5000 pasos con tamaño de lote 64, optimizador AdamW, programación de learning rate coseno de 6e-4 a 6e-5 y precisión fp16, sobre una GPU T4 gratuita de Google Colab en aproximadamente 30 minutos. No se documenta el uso de RLHF, DPO ni técnicas de ajuste por preferencias.

No se describe ninguna innovación técnica más allá de la implementación propia desde cero en PyTorch. El modelo requiere el código del repositorio de GitHub (clase `GPT`, `GPTConfig` y funciones `generate` y `load_tokenizer`) para cargarse, ya que no se distribuye con configuraciones estándar de transformers.

## Capacidades

- Generación de texto en inglés orientada exclusivamente a cuentos infantiles cortos.
- Generación autoregresiva con los parámetros de muestreo estándar (temperatura, top-k).
- No soporta tool calling ni function calling.
- No está entrenado como agente ni para razonamiento multi-paso.
- Capacidad multilingüe inexistente: solo inglés, según la model card.
- No dispone de modo de razonamiento (thinking) ni capacidades de visión o audio.

## Casos de uso

- Generación de cuentos infantiles sintéticos: el modelo fue diseñado específicamente para producir narraciones cortas a partir de una frase inicial, por lo que es utilizable en tareas de generación de historias simples en inglés.
- Investigación educativa sobre entrenamiento de LM: sirve como reproducción completa y documentada de un pipeline de entrenamiento de un transformer desde cero, con hiperparámetros, hardware y curvas de pérdida explícitas.
- Experimentos de tokenización: al usar un BPE a nivel de byte con vocabulario de 8000 y código propio, permite estudiar el efecto del tokenizador en modelos pequeños.
- Benchmarking de bajo presupuesto: es un punto de partida reproducible para comparar variantes de arquitectura o de datos con entrenamientos de ~30 minutos en hardware consumer.
- Pruebas de infraestructura de despliegue: al cargarse con código PyTorch propio, sirve para validar pipelines de descarga desde Hugging Face y ejecución local en CPU o GPU.
- Generación de datos sintéticos para preentrenamiento de modelos pequeños: las historias generadas en inglés pueden emplearse como conjunto de datos de dominio restringido, siempre con revisión de calidad por la repetición documentada.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la información disponible. Solo se reporta la pérdida de validación de 1,7746 en la iteración 4750.

## Requisitos de hardware

- VRAM estimada para inferencia: al ser un checkpoint fp32 de ~29,4 millones de parámetros y 0,1 GB de repositorio, cabe holgadamente en memory de GPU consumer; en CPU es viable con latencias mayores.
- GPU recomendadas: cualquier GPU consumer moderna (RTX 3060, RTX 4090) es sobrada; la model card indica que el entrenamiento se hizo en una T4 de Colab.
- Cabe en GPU consumer: sí, en toda la gama actual y en GPU de portátil con al menos unos pocos GB de VRAM.
- Opciones de despliegue: solo PyTorch con el código del repositorio de GitHub; no se documenta soporte para vLLM, llama.cpp, Ollama ni TGI.
- Latencia y throughput estimados: no disponibles. El contexto está limitado a 256 tokens.

## Comparativa con modelos similares

| Modelo | Parámetros | Contexto | Licencia | Disponibilidad |
|---|---|---|---|---|
| QrioSera-1 | 29,4 M | 256 tokens | Apache 2.0 | Hugging Face y GitHub, código propio |
| Modelos de TinyStories (Eldan y Li, 2023) | Diversos tamaños, desde ~1 M a ~35 M | Según implementación, contextos cortos | Según versión publicada | Datos y resultados en el paper; modelos de referencia según publicación |
| Modelos GPT-2 pequeños | 124 M | 1024 tokens | MIT | Integración estándar en transformers |

La comparativa detallada con alternativas equivalentes no está disponible en la información proporcionada.

## Limitaciones y advertencias

- Sesgos conocidos: el entrenamiento se limita a cuentos infantiles en inglés, por lo que el modelo reproduce el registro y las construcciones de ese corpus.
- Riesgo de alucinación y degradación: la model card advierte que en historias largas el modelo repite palabras, confunde nombres y rompe la lógica narrativa.
- Limitación de contexto: 256 tokens, insuficiente para narraciones extensas o conversaciones multi-turno.
- Limitación de idioma: solo inglés; no se ha entrenado ni validado en castellano.
- No es un asistente conversacional: no responde preguntas ni sigue instrucciones complejas.
- Restricciones de licencia: pesos y código bajo Apache 2.0, uso comercial permitido; el dataset TinyStories se distribuye bajo CDLA-Sharing-1.0, por lo que conviene revisar sus condiciones antes de reutilizar datos derivados.
- Requiere código extremo al modelo: no se puede cargar directamente con `AutoModelForCausalLM`, sino con la clase `GPT` del repositorio de GitHub.
- En la model card aparece un error tipográfico en el ejemplo de uso (`temperature=0.8. top_k=40`), y el nombre del fichero del tokenizador figura como `tokenizer/vocan.json`; conviene verificarlo antes de ejecutar.
- Sin datos publicados de benchmarks, no hay evidencia objetiva de rendimiento más allá de la pérdida de validación reportada.

## Enlaces

- Hugging Face: https://huggingface.co/MoghalPathan/QrioSera-1
- Repositorio de código en GitHub: https://github.com/MoghalPathan/QrioSera
- Dataset TinyStories: https://huggingface.co/datasets/roneneldan/TinyStories
- Paper TinyStories (Eldan y Li, 2023): https://arxiv.org/abs/2305.07759
