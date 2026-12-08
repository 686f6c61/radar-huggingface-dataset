# lmliheng/gpt2-124m-fineweb-edu

## Resumen

GPT-2 124M (from scratch, FineWeb-Edu) es un modelo de lenguaje autoregresivo de arquitectura transformer decoder-only entrenado desde cero por el autor independiente lmliheng. No reutiliza los pesos originales de GPT-2 de OpenAI: reproduce la arquitectura clásica de 12 capas, 768 dimensiones ocultas y 12 cabezas de atención con 1024 tokens de longitud de secuencia, e inicializa los pesos de forma aleatoria para entrenarlos sobre el subconjunto `sample-10BT` del dataset FineWeb-Edu. El checkpoint publicado en safetensors contiene 163.109.376 parámetros, de los cuales 124.475.904 corresponden al modelo (el resto se explica por el `lm_head` y el embedding de tokens almacenados como tensores idénticos por weight tying).

El modelo se enmarca en la tradición de nanoGPT: un bucle de entrenamiento escrito a mano con DDP y `torch.compile`, pensado como artefacto de investigación y aprendizaje más que como modelo de producción. Resuelve el problema de disponer de una línea base reproducible y de código abierto para estudiar el efecto del corpus de entrenamiento (FineWeb-Edu frente a WebText) en un GPT-2 pequeño, con hiperparámetros y curvas de pérdida documentados.

Su relevancia actual es acotada: sirve como referencia educativa, como punto de partida para fine-tuning y como ejemplo de entrenamiento completo en hardware modesto (4 GPUs, unas 3 horas teóricas a 45 % de MFU). No está afinado para instrucciones ni para diálogo, y su licencia hereda las condiciones del dataset FineWeb-Edu (ODC-By 1.0).

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer decoder-only (estilo GPT-2), pre-LayerNorm, GELU(tanh), embeddings posicionales absolutos aprendidos |
| Parametros totales | 163.109.376 en safetensors (124.475.904 parametros de modelo segun model card; la diferencia se debe al weight tying de `lm_head` y `wte`) |
| Parametros activos | no disponible (no es MoE) |
| Longitud de contexto | 1024 tokens |
| Tipos de cuantizacion | no disponible (pesos publicados en safetensors; compatible con cuantizacion estandar via llama.cpp/GGUF, aunque el autor no la documenta) |
| Idiomas soportados | en (solo ingles) |
| Licencia | other (sujeta a los terminos del dataset FineWeb-Edu, ODC-By 1.0) |
| Formato de pesos | safetensors (libreria transformers) |

## Arquitectura y entrenamiento

El modelo replica el GPT-2 small original: 12 capas transformer, 768 dimensiones ocultas, 12 cabezas de atencion, FFN con GELU(tanh), pre-LayerNorm y embeddings posicionales absolutos aprendidos (sin RoPE). El vocabulario es el BPE estandar de GPT-2 con 50.257 tokens reales, ampliado con padding hasta 50.304 para alinear a multiplos de 128. El checkpoint conserva el weight tying entre `lm_head.weight` y `transformer.wte.weight` como tensores identicos, igual que los checkpoints oficiales de GPT-2.

El entrenamiento se realizo desde cero, sin pesos preentrenados, sobre FineWeb-Edu `sample-10BT` (aproximadamente 10.000 millones de tokens de texto web educativo en ingles). Se uso AdamW con beta 0.9/0.95, weight decay 0.1 y optimizador fusionado, batch de 524.288 tokens por paso (16 × 1024 × 4 GPUs × 8 pasos de acumulacion), learning rate pico de 6e-4 con 700 pasos de warmup y decaimiento coseno hasta 6e-5. El entrenamiento completo duro 19.000 pasos, unos 10.000 millones de tokens, en 4 GPUs con bf16 autocast y pesos maestros en fp32. El codigo de entrenamiento es una implementacion manual de DDP con `torch.compile` disponible en el repositorio lmliheng/algorithm.

## Capacidades

- Generacion de texto autoregresiva en ingles: completado de texto, continuacion de prompts y generacion libre con decodificacion por muestreo (temperature, top_p).
- Modelado de lenguaje puro: no ha recibido RLHF, DPO ni SFT, por lo que no sigue instrucciones ni mantiene formato de dialogo.
- Razonamiento y matematicas: capacidades muy limitadas, propias de un GPT-2 de 124M sin ajuste.
- Codigo: no disponible como capacidad fiable; el corpus FineWeb-Edu es texto web educativo, no codigo.
- Tool calling / function calling: no soportado.
- Agentes y razonamiento multi-paso: no soportado.
- Capacidades multilingues: solo ingles; el autor indica explicitamente que no responde en chino ni en otros idiomas.
- Capacidades especiales: ninguna (sin thinking mode, sin vision, sin audio).

## Casos de uso

- Investigacion educativa sobre entrenamiento desde cero: reproducir el pipeline nanoGPT con FineWeb-Edu y comparar curvas de perdida frente a GPT-2 original; adecuado por su codigo abierto y sus hiperparametros documentados.
- Linea base en experimentos de scaling laws: usar este checkpoint de 124M como punto de referencia para comparar variantes de corpus, tokenizador o arquitectura en el mismo rango de tamano.
- Fine-tuning supervisado para tareas de dominio en ingles: partir de estos pesos para ajustar clasificacion de texto, generacion de resumenes cortos o completado de plantillas sobre datos propios, aprovechando que el checkpoint es pequeno y cabe en una sola GPU consumer.
- Generacion de texto creativo de baja exigencia: continuacion de fragmentos literarios o prompts de escritura con temperature alta, asumiendo repeticion y deriva tematica en generaciones largas.
- Docencia y demostraciones de inferencia: desplegar en Ollama o llama.cpp tras conversion a GGUF para ilustrar el funcionamiento de un transformer generativo en el aula, con latencia baja en CPU.
- Pruebas de infraestructura de despliegue: validar pipelines de TGI, vLLM o endpoints compatibles con un modelo de 0,7 GB antes de escalar a modelos mayores, gracias a su formato transformers estandar.
- Estudio de sesgos y seguridad en modelos pequenos: analizar el comportamiento de un modelo sin safety tuning entrenado en texto web educativo, util para investigacion sobre alucinacion y toxicidad.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks estandar (MMLU, HumanEval, GSM8K) en la informacion disponible. El autor solo reporta metricas de entrenamiento y validacion:

| Metrica | Valor |
|---|---|
| Perdida final de entrenamiento (media por batch) | 3,16 |
| Perdida en validacion sobre prosa inglesa limpia | 3,12 |
| Perplejidad (misma muestra) | 22,7 |
| Tokens de entrenamiento | ~10.000 millones |
| Pasos de entrenamiento | 19.000 |

La perdida se midio con el objetivo de next-token desplazado una posicion sobre texto no presente en los shards de entrenamiento.

## Requisitos de hardware

- VRAM estimada para inferencia en fp32: unos 0,65 GB para los pesos (163M parametros × 4 bytes) mas overhead de activaciones y cache KV para 1024 tokens; en bf16/fp16 baja a unos 0,33 GB.
- GPU recomendadas: cualquier GPU consumer moderna sirve; una RTX 3060, RTX 4060 o RTX 4090 lo ejecutan con holgura. Para entrenamiento desde cero se usaron 4 GPUs (el autor no especifica modelo, solo el nodo de 4 GPUs).
- Cabe en GPU consumer: si, en practicamente todas las GPU con al menos 2 GB de VRAM, e incluso en CPU.
- Opciones de despliegue: transformers (nativo), text-generation-inference (tag `text-generation-inference`), endpoints compatibles, y conversion a GGUF para llama.cpp u Ollama.
- Latencia y throughput: no disponibles de forma medida; el autor solo indica unas 3 horas teoricas de entrenamiento a 45 % de MFU en 4 GPUs. Para inferencia, al ser un modelo de 124M, se espera throughput alto en GPU consumer, pero no hay cifras publicadas.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Entrenamiento | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| gpt2-124m-fineweb-edu (este) | 124,5M (163,1M en safetensors) | 1024 | Desde cero, FineWeb-Edu 10B tokens | other (ODC-By 1.0 del dataset) | Hugging Face, 0 descargas |
| GPT-2 small (OpenAI) | 124M | 1024 | WebText, pesos preentrenados | MIT | Hugging Face, ampliamente usado |
| GPT-2 medium (OpenAI) | 355M | 1024 | WebText | MIT | Hugging Face |
| Modelos nanoGPT reproducidos | ~124M | 1024 | Variables (OpenWebText, etc.) | Variable | Repositorios de investigacion |

La comparacion directa con GPT-2 small de OpenAI es la mas pertinente: misma arquitectura y tamano, pero distinto corpus de entrenamiento y distinta licencia. GPT-2 small tiene licencia MIT y millones de descargas, mientras que este checkpoint hereda restricciones del dataset y no ha sido evaluado en benchmarks publicos, por lo que no es posible afirmar superioridad o inferioridad en rendimiento sin medirlo.

## Limitaciones y advertencias

- No es un modelo de produccion: el propio autor lo describe como artefacto de investigacion y aprendizaje, con repeticion y deriva tematica esperables en generaciones largas.
- Sin safety tuning: no ha pasado por RLHF, DPO ni filtros de seguridad, por lo que puede generar contenido toxico, sesgado o inapropiado presente en el corpus web.
- Riesgo alto de alucinacion: al ser un modelo de 124M sin ajuste, no tiene conocimiento factual fiable ni capacidad de verificar afirmaciones.
- Solo ingles: no soporta otros idiomas; el autor advierte explicitamente que no responde en chino.
- Contexto limitado a 1024 tokens: insuficiente para documentos largos o conversaciones multi-turno extensas.
- No sigue instrucciones: no debe usarse como asistente conversacional ni en formato chat sin un fine-tuning previo.
- Restricciones de licencia: la licencia es "other" y el uso de los pesos queda sujeto a los terminos de FineWeb-Edu (ODC-By 1.0); conviene revisar las condiciones antes de un uso comercial.
- Sin benchmarks publicados: no hay evidencia cuantitativa de calidad frente a alternativas, lo que dificulta justificar su eleccion en entornos productivos.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/lmliheng/gpt2-124m-fineweb-edu
- Dataset FineWeb-Edu: https://huggingface.co/datasets/HuggingFaceFW/fineweb-edu
- Codigo de entrenamiento (lmliheng/algorithm): https://github.com/lmliheng/algorithm (ruta `python/text_model/`)
- Repositorio nanoGPT (referencia del bucle de entrenamiento): no disponible como enlace en la informacion proporcionada
- Paper de GPT-2 (referencia arquitectonica): no disponible como enlace en la informacion proporcionada
