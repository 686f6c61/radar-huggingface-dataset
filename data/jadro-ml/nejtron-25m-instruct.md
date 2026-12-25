# Jadro-ML/Nejtron-25M-Instruct

## Resumen

Nejtron-25M-Instruct es un modelo de lenguaje conversacional de 24,6 millones de parámetros desarrollado por Jadro ML. Se trata de un ajuste fino (fine-tuning) de Nejtron-1-25M-Base, un modelo entrenado desde cero sobre historias infantiles sencillas, al que se le ha aplicado un entrenamiento adicional sobre aproximadamente 20.000 conversaciones simples en inglés. El resultado es un modelo capaz de mantener intercambios breves, responder preguntas básicas, dar consejos sencillos, contar historias cortas y reconocer cuándo una petición excede sus capacidades.

El modelo emplea una arquitectura Llama (`LlamaForCausalLM`) con 6 capas y dimensión oculta de 512, y se distribuye bajo licencia Apache 2.0 en formato safetensors y GGUF. Su relevancia radica en que demuestra que es posible entrenar desde cero modelos conversacionales funcionales con presupuestos mínimos de cómputo, y en que puede ejecutarse en CPU a velocidades muy altas (aproximadamente 2.900 tokens por segundo con cuantización Q4_K_M en un procesador de escritorio), lo que lo hace útil para experimentación educativa, prototipado de pipelines conversacionales y despliegue en entornos sin GPU.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Llama (`LlamaForCausalLM`), transformer decoder-only |
| Parametros totales | 24.648.192 (24,6M) |
| Parametros activos | No aplica (no es MoE) |
| Longitud de contexto | No disponible |
| Tipos de cuantizacion | GGUF (Q4_K_M mencionado en la model card); safetensors en precisión completa |
| Idiomas soportados | Inglés (`en`) |
| Licencia | Apache 2.0 |
| Formato de pesos | Safetensors, GGUF |

## Arquitectura y entrenamiento

Nejtron-25M-Instruct es un transformer decoder-only con la arquitectura Llama, compuesto por 6 capas y una dimensión oculta de 512. El modelo base, Nejtron-1-25M-Base, se entrenó desde cero con inicialización aleatoria sobre historias infantiles sencillas, mediante el objetivo estándar de predicción del siguiente token. Según la model card, los modelos base de la familia Nejtron escriben historias simples de calidad comparable a otros modelos entrenados específicamente sobre historias, y superiores a GPT-2 en esa tarea.

El ajuste fino para la versión Instruct se realizó sobre aproximadamente 20.000 conversaciones simples en inglés. El formato de chat utiliza tokens especiales: `<|user|>` (id 5) para el turno del usuario, `<|assistant|>` (id 6) para el turno del asistente y `<|end|>` (id 7) para cerrar cada turno. No existe prompt de sistema ni token `<s>` al inicio. La plantilla de chat está incluida en `tokenizer_config.json` y en los archivos GGUF. No se menciona el uso de RLHF, DPO ni otras técnicas de alineación adicionales.

## Capacidades

- Generación de texto conversacional en inglés para intercambios cortos y simples.
- Saludos, presentación propia y respuestas a preguntas básicas sobre su identidad.
- Consejos sencillos y explicaciones rudimentarias (con precisión limitada, como reconoce la propia model card).
- Narración de historias cortas e infantiles, incluyendo historias sobre temas no vistos durante el entrenamiento (por ejemplo, búhos, que fueron excluidos deliberadamente de las conversaciones de entrenamiento).
- Reconocimiento de sus propias limitaciones: el modelo puede indicar cuándo una tarea es demasiado compleja para él (por ejemplo, operaciones aritméticas grandes).
- No soporta tool calling ni function calling (no disponible en la información).
- No soporta razonamiento multi-paso ni uso como agente (no disponible en la información).
- Capacidad multilingüe limitada al inglés.
- No dispone de modo de razonamiento (thinking), visión ni audio.

## Casos de uso

- Educación y experimentación con modelos de lenguaje: el modelo permite a estudiantes e investigadores estudiar el ciclo completo de entrenamiento (preentrenamiento sobre historias, fine-tuning conversacional) con un modelo de 24,6M de parámetros que cabe en cualquier equipo, incluyendo CPU.
- Despliegue en entornos sin GPU: gracias a su tamaño reducido y a la cuantización Q4_K_M, el modelo puede ejecutarse en un procesador de escritorio a aproximadamente 2.900 tokens por segundo, lo que lo hace adecuado para aplicaciones de demostración en hardware muy limitado.
- Prototipado de chatbots conversacionales: sirve como banco de pruebas para validar pipelines de chat (formato de tokens, plantillas, gestión de turnos) antes de migrar a modelos mayores, gracias a su formato de chat bien definido con tokens `<|user|>`, `<|assistant|>` y `<|end|>`.
- Generación de cuentos infantiles cortos: el modelo base fue entrenado sobre historias infantiles y el ajuste Instruct conserva esa capacidad, permitiendo generar narraciones breves y sencillas para aplicaciones educativas o de entretenimiento.
- Investigación sobre escalado y calidad: la familia Nejtron (25M, 50M y 100M) permite estudiar cómo influye el tamaño del modelo en la calidad de las historias y las respuestas conversacionales, con métricas de pérdida de validación publicadas (1,192 en historias y 1,695 en chats para el modelo de 25M).
- Evaluación de técnicas de cuantización: al estar disponible en safetensors y GGUF, el modelo es útil para comparar calidad y velocidad entre formatos de cuantización en un contexto controlado y de bajo coste.

## Benchmarks y rendimiento

La model card no proporciona resultados numéricos de benchmarks estándar (MMLU, HumanEval, GSM8K, etc.) para la versión Instruct. Sí incluye métricas de pérdida de validación y comparativas cualitativas:

| Metrica | Valor |
|---|---|
| Perdida de validacion del modelo base (historias) | 1,192 |
| Perdida de validacion del modelo Instruct (chats) | 1,695 |
| Velocidad de generacion con Q4_K_M (CPU i5-12600K) | ~2.900 tokens/s |
| Rendimiento en benchmarks estandar del modelo base | Cercano a adivinar en la mayoria (HellaSwag, ARC-Easy, PIQA, BLiMP, LAMBADA) |

La model card indica que el modelo base puntúa cerca de adivinar en la mayoría de benchmarks estándar, lo que refleja su conocimiento limitado del mundo real. En una evaluación ciega de 30 preguntas por modelo Instruct, las tres tallas de Nejtron 1 (25M, 50M, 100M) quedaron aproximadamente al mismo nivel, con un margen de 12 a 16 puntos a favor de los modelos comparados (SmolLM2-135M y TinyLlama-1.1B). No se han publicado resultados numéricos de benchmarks estándar para este modelo en la información disponible.

## Requisitos de hardware

- VRAM estimada para inferencia: inferior a 1 GB en precisión completa (24,6M de parámetros en fp32 equivalen a unos 98 MB de pesos); con cuantización Q4_K_M, el archivo ocupa del orden de decenas de MB.
- GPU recomendadas: no requiere GPU; puede ejecutarse íntegramente en CPU. En GPU, cualquier tarjeta consumer moderna (por ejemplo, RX 6800, según las pruebas de la model card) lo ejecuta con holgura.
- Cabe en cualquier GPU consumer, incluida la gama integrada, y en CPU de escritorio.
- Opciones de despliegue: transformers (librería principal), GGUF (compatible con llama.cpp y Ollama), text-generation-inference (etiqueta `text-generation-inference` y `endpoints_compatible` en el Hub).
- Latencia y throughput: aproximadamente 2.900 tokens por segundo con Q4_K_M en un i5-12600K; la model card incluye gráficas de velocidad en RX 6800 e i5-12600K.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Rendimiento en chat | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| Nejtron-1-25M-Instruct | 24,6M | No disponible | Inferior a SmolLM2-135M y TinyLlama-1.1B en evaluacion ciega (margen de 12-16 puntos) | Apache 2.0 | Hugging Face, demo web en chat.jadroml.com |
| Nejtron-1-50M-Instruct | 51,9M | No disponible | Aproximadamente al mismo nivel que el de 25M | Apache 2.0 | Hugging Face |
| Nejtron-1-100M-Instruct | 105,4M | No disponible | Aproximadamente al mismo nivel que el de 25M | Apache 2.0 | Hugging Face |
| SmolLM2-135M | 135M | No disponible | Superior a Nejtron 1 en la evaluacion ciega de chat | No disponible en la informacion | Hugging Face |
| TinyLlama-1.1B | 1,1B | No disponible | Superior a Nejtron 1 en la evaluacion ciega de chat | No disponible en la informacion | Hugging Face |

## Limitaciones y advertencias

- El modelo tiene un conocimiento del mundo real muy limitado: en benchmarks estándar puntúa cerca de adivinar, según la propia model card.
- Riesgo alto de alucinación: la model card reconoce que el modelo suena seguro de sí mismo pero da explicaciones confusas (por ejemplo, sobre por qué el cielo es azul).
- Solo maneja peticiones cortas y simples; no está diseñado para instrucciones largas o complicadas.
- Capacidad aritmética muy limitada: el propio modelo admite que no puede hacer sumas grandes.
- Solo soporta inglés; no hay capacidades multilingües.
- Longitud de contexto no documentada, lo que dificulta planificar su uso en producción.
- No soporta tool calling, agentes ni razonamiento multi-paso.
- Licencia Apache 2.0: permite uso comercial, pero el modelo no está alineado con técnicas modernas de seguridad (no se menciona RLHF ni filtros de contenido).
- En conversación rinde por debajo de modelos comparables como SmolLM2-135M y TinyLlama-1.1B, según la evaluación ciega de la model card.
- Las pérdidas de validación de historias y chats miden cosas distintas y solo deben compararse dentro de la misma columna.

## Enlaces

- Hugging Face: https://huggingface.co/Jadro-ML/Nejtron-25M-Instruct
- Modelo base: https://huggingface.co/Jadro-ML/Nejtron-1-25M-Base
- Modelo hermano (50M): https://huggingface.co/Jadro-ML/Nejtron-1-50M-Instruct
- Modelo hermano (100M): https://huggingface.co/Jadro-ML/Nejtron-1-100M-Instruct
- Demo web: https://chat.jadroml.com
- Pagina de la familia Nejtron: https://jadroml.com/nejtron
- Paper TinyStories (arXiv:2305.07759): https://arxiv.org/abs/2305.07759
- Paper LLaMA (arXiv:2302.13971): https://arxiv.org/abs/2302.13971
