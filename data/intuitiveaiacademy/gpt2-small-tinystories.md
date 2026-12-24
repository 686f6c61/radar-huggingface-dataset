# IntuitiveAIAcademy/gpt2-small-tinystories

## Resumen
GPT-2 small on TinyStories es un modelo de generacion de texto de 124.439.808 parametros con la arquitectura GPT-2 small clasica (12 capas, 768 de anchura, 12 cabezas de atencion), entrenado desde cero por IntuitiveAIAcademy sobre el dataset TinyStories. No contiene pesos de OpenAI: parte de inicializacion aleatoria y se entrena solo con cuentos infantiles cortos en ingles generados por GPT-3.5 y GPT-4.

Su proposito es docente: forma parte del curso de fundamentos de LLM de IntuitiveAIAcademy y esta dimensionado para entrenarse en una sola sesion en una GPU T4 gratuita de Colab. La gracia es que un modelo de 124 M de parametros con una ventana efectiva de 512 tokens produce cuentos infantiles gramaticalmente coherentes, lo que permite estudiar el ciclo completo de entrenamiento, evaluacion de perdida y comparacion de arquitecturas sin grandes recursos.

Es relevante para desarrolladores e investigadores que quieran reproducir un pipeline de preentrenamiento extremo a extremo con coste casi nulo, y como linea base de juguete frente a modelos mayores.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer decoder-only de tipo GPT-2 (12 capas, 768 de anchura, 12 cabezas de atencion, LayerNorm, GELU con 3.072 features de feed-forward, tabla de posiciones aprendida) |
| Parametros totales | 124.439.808 |
| Parametros activos | No aplica (modelo denso) |
| Longitud de contexto | 512 tokens (maximo visto en entrenamiento) |
| Tipos de cuantizacion | No disponible en la model card; al ser pesos safetensors en formato transformers son convertibles a fp16, bf16 y cuantizaciones GGUF de llama.cpp |
| Idiomas soportados | Ingles |
| Licencia | MIT |
| Formato de pesos | safetensors (repositorio en transformers) |

## Arquitectura y entrenamiento
Arquitectura GPT-2 small estandar: 12 bloques transformer decoder-only con normalizacion LayerNorm, activacion GELU y proyecciones feed-forward de 3.072 dimensiones internas. Vocabulario de 50.257 tokens con el tokenizer de GPT-2 tomado de openai-community/gpt2 (licencia MIT). La atencion usa posiciones aprendidas en lugar de embedding relativo; no hay innovaciones como atencion lineal, decodificacion especulativa ni mezclas de expertos.

El entrenamiento parte de pesos aleatorios sobre aproximadamente 24,7 millones de tokens de TinyStories (dataset de cuentos generados por GPT-3.5 y GPT-4, licencia CDLA-Sharing-1.0). Se ejecutaron 1.500 pasos de actualizacion con 32 ventanas de 512 tokens por paso (1,5e9 tokens en total de proceso, con reutilizacion), durante 29,9 minutos sobre una T4 de Colab. Optimizador AdamW con lr pico de 0,0003, 100 pasos de warmup, decaimiento coseno hasta un decimo del pico y weight decay de 0,1. La perdida final en la particion de validacion de TinyStories es de 1,9744, frente a 1,8266 de la variante llama-style-tinystories entrenada con los mismos tokens en el mismo orden (segun el autor, con semilla unica 42).

## Capacidades
- Generacion de cuentos infantiles cortos en ingles, coherentes a nivel de frase y estructura narrativa simple.
- Generacion de texto autoregresiva con contexto de hasta 512 tokens.
- Completado libre de frases sin necesidad de instrucciones.
- No soporta tool calling ni function calling.
- No soporta agentes ni razonamiento multi-paso.
- No tiene modo de pensamiento ni capacidades de vision o audio.
- Capacidad multilingue: solo ingles; la model card no reporta evaluacion en otros idiomas.

## Casos de uso
- Docencia de fundamentos de LLM: el modelo permite a docentes y alumnos ejecutar un preentrenamiento completo desde cero en una T4 gratuita de Colab y observar la curva de perdida, el efecto de la tasa de aprendizaje y las diferencias de arquitectura sin coste de GPU.
- Experimento comparativo de arquitecturas: se puede replicar el mismo conjunto de tokens y el mismo pipeline sobre variantes GPT-2 y llama-style para medir la diferencia de perdida (1,9744 frente a 1,8266) y discutir el impacto del diseno de la red.
- Generacion de datos sinteticos de cuentos para pruebas de pipelines de NLP: permite disponer de un generador local pequeño, con licencia MIT, para crear corpus cortos de prueba sin depender de APIs externas.
- Prototipado de inferencia con transformers y text-generation-inference: la libreria y la integracion con transformers permiten probar ocupaciones de recursos, latencias y cuantizaciones en un entorno pequeno antes de pasar a modelos mayores.
- Demostracion de despliegues ligeros: su tamano (repositorio de 0,5 GB) permite servirlo en CPU o en una GPU consumer de poca memoria para talleres y pruebas de latencia de extremo a extremo.
- Evaluacion de cuantizacion: la conversion a GGUF y a fp16/bf16 permite medir la degradacion de la perdida al reducir precision en un modelo de juguete antes de escalar a modelos grandes.

## Benchmarks y rendimiento
No se han publicado resultados de benchmarks en la informacion disponible. La unica metrica reportada por el autor es la perdida de validacion en TinyStories: 1,9744 para este modelo, frente a 1,8266 para llama-style-tinystories. No hay datos de MMLU, HumanEval, GSM8K ni evaluaciones comparativas con otros modelos publicados.

## Requisitos de hardware
- VRAM estimada para inferencia: con precisión completa de fp32, alrededor de 500 MB para 124,4 M de parametros; en fp16/bf16, aproximadamente 250 MB; en cuantizaciones de 8 bits o menos, bastante por debajo.
- GPU recomendadas: T4 (entrenamiento en 29,9 minutos, segun la model card), A100, H100, RTX 4090 de forma sobrada.
- Cabe en cualquier GPU consumer y en CPU; el repositorio completo ocupa 0,5 GB.
- Opciones de despliegue: pipeline de transformers, text-generation-inference (etiqueta text-generation-inference), llama.cpp u Ollama si se convierte a GGUF.
- Latencia y throughput: no se han publicado datos de throughput; la model card solo reporta el tiempo de entrenamiento (29,9 minutos sobre T4 con 1.500 actualizaciones).

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Licencia | Perdida de validacion TinyStories | Disponibilidad |
|---|---|---|---|---|---|
| gpt2-small-tinystories (este) | 124,4 M | 512 | MIT | 1,9744 | Hugging Face |
| llama-style-tinystories | No disponible | 512 (mismos tokens) | No disponible en la informacion | 1,8266 | Hugging Face (IntuitiveAIAcademy) |
| GPT-2 small original (openai-community/gpt2) | ~124 M | 1.024 | MIT | No disponible | Hugging Face |

## Limitaciones y advertencias
- Solo escribe cuentos infantiles simples en ingles; no responde preguntas, no sigue instrucciones ni produce datos factuales.
- Frecuentemente pierde el hilo de quien es el sujeto de cada accion, por la corta ventana y la capacidad limitada.
- Ventana efectiva de 512 tokens: la generacion se detiene en ese limite porque el entrenamiento nunca fue mas alla.
- Se entrenó con semilla 42 una única vez; la variabilidad entre ejecuciones no está caracterizada.
- No se ha evaluado el sesgo ni el contenido danino o sesgado; conviene asumirlo como modelo de laboratorio para docencia, no para producción.
- Licencia MIT: permite uso comercial y redistribución con aviso de copyright, pero el dataset TinyStories se distribuye bajo CDLA-Sharing-1.0, cuyo alcance se debe verificar si se reutilizan datos derivados.
- Riesgo de alucinación alto y sin mitigación (no dispone de RLHF, DPO ni filtros de contención).

## Enlaces
- Hugging Face: https://huggingface.co/IntuitiveAIAcademy/gpt2-small-tinystories
- Modelo comparativo llama-style-tinystories: https://huggingface.co/IntuitiveAIAcademy/llama-style-tinystories
- Dataset TinyStories: https://huggingface.co/datasets/roneneldan/TinyStories
- Paper TinyStories (Eldan y Li, 2023): https://arxiv.org/abs/2305.07759
- Paper GPT-2 (Radford et al., 2019): https://cdn.openai.com/better-language-models/language_models_are_unsupervised_multitask_learners.pdf
- Tokenizer de GPT-2: https://huggingface.co/openai-community/gpt2
- Notebook del autor: https://colab.research.google.com/drive/1oyD_irlotxTKFGtKLHTrQHT05fJFwzhX
- Curso Intuitive AI Academy: https://www.intuitiveai.academy
