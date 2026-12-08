# Jasleen05/my-local-chatbot

## Resumen

My-local-chatbot es un modelo de generación de texto obtenido mediante ajuste fino supervisado de DistilGPT2, la variante destilada de GPT-2 desarrollada por Hugging Face. Lo publica Jasleen05 (Jasleen Kaur Matharoo) como parte de un proyecto personal de chatbot local con interfaz web en Flask, y se entrena sobre el dataset Stanford Alpaca (tatsu-lab/alpaca) para dotar al modelo base de un comportamiento de seguimiento de instrucciones básico. El modelo se distribuye con licencia Apache 2.0 y está pensado exclusivamente para inglés.

Se trata de un modelo de pequeño tamaño (DistilGPT2 tiene 82 millones de parámetros, 6 capas y una ventana de contexto de 1024 tokens), por lo que su relevancia no reside en capacidades de razonamiento avanzado sino en servir como ejemplo reproducible de ajuste fino de instrucciones sobre hardware modesto, con despliegue totalmente offline. No es un modelo apto para producción ni comparable con LLM modernos: es un artefacto educativo y de demostración.

El repositorio ocupa 2,0 GB, un tamaño desproporcionado para el número de parámetros del modelo, lo que sugiere que incluye múltiples checkpoints de entrenamiento o artefactos auxiliares además de los pesos finales. No se documentan hiperparámetros de entrenamiento, número de tokens vistos ni resultados de evaluación.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer decoder-only (GPT-2 destilado) |
| Parametros totales | 82 millones (DistilGPT2) |
| Parametros activos | no aplica (no es MoE) |
| Longitud de contexto | 1024 tokens (heredada de DistilGPT2) |
| Tipos de cuantizacion | no disponible (el autor no publica versiones cuantizadas; al ser safetensors en fp32/fp16 se puede cuantizar a posteriori con llama.cpp o bitsandbytes) |
| Idiomas soportados | inglés (en) |
| Licencia | Apache 2.0 (la model card menciona ademas MIT para el codigo del proyecto) |
| Formato de pesos | safetensors (libreria transformers) |

## Arquitectura y entrenamiento

El modelo parte de DistilGPT2, una destilación de GPT-2 Small realizada por Hugging Face que reduce el número de capas de 12 a 6 y conserva 82 millones de parámetros, entrenada con destilación por conocimiento supervisada por el modelo original. Sobre esta base, el autor aplica un ajuste fino supervisado (SFT) con el dataset Stanford Alpaca, un conjunto de aproximadamente 52.000 pares instrucción-respuesta generados con text-davinci-003 y filtrados manualmente. El formato de prompt empleado sigue el esquema Human/Assistant que aparece en la model card.

No se especifican en la información disponible el número de épocas, la tasa de aprendizaje, el tamaño de lote, el hardware utilizado ni si se aplicó alguna técnica adicional como LoRA, DPO o RLHF. Tampoco se documenta el número total de tokens de entrenamiento ni la composición exacta del subconjunto de Alpaca utilizado. La única innovación técnica reseñable es la integración del modelo en una aplicación Flask con historial de conversación persistido en SQLite, que no afecta al modelo en sí.

## Capacidades

- Generación de texto autoregresiva en inglés, con respuestas cortas y directas propias del formato Alpaca.
- Seguimiento básico de instrucciones sencillas (preguntas factuales simples, peticiones de definición, listas breves).
- Conversación multi-turno limitada: la aplicación Flask mantiene historial en SQLite, pero el modelo en sí no tiene gestión nativa de contexto conversacional más allá de la concatenación de turnos previos en el prompt.
- Inferencia totalmente offline una vez descargado el modelo y las dependencias.
- Ejecución en CPU o GPU CUDA mediante PyTorch y Transformers.
- No soporta tool calling ni function calling.
- No soporta razonamiento multi-paso ni modo de pensamiento extendido.
- No dispone de capacidades de visión, audio ni multimodalidad.
- Capacidad multilingüe muy limitada: el entrenamiento es exclusivamente en inglés y el modelo base apenas tiene competencia en otros idiomas.

## Casos de uso

- Demostración educativa de ajuste fino de instrucciones: sirve para ilustrar el pipeline completo (descarga de dataset, preprocesado, entrenamiento con Transformers, guardado de checkpoints) en un curso o tutorial, gracias a que cabe en cualquier GPU consumer.
- Chatbot local de bajo consumo en entornos sin conectividad: puede desplegarse en un equipo de oficina o en una Raspberry Pi (con latencia alta en CPU) para responder preguntas triviales sin enviar datos a la nube.
- Prototipado rápido de interfaces conversacionales: la combinación Flask + SQLite + HTML/JS permite validar una UX de chat antes de invertir en un modelo mayor, sustituyendo después el checkpoint por uno más capaz.
- Pruebas de integración de extremo a extremo en CI: al ser un modelo de 82 M de parámetros, se puede incluir en tests automatizados de pipelines de inferencia sin necesidad de GPUs dedicadas.
- Generación de texto corto y plantillas: respuestas a preguntas factuales simples, definiciones o borradores de una o dos frases en inglés, donde la latencia importa más que la calidad.
- Base para experimentos de destilación o cuantización: permite comparar el comportamiento de un modelo ajustado frente a su versión cuantizada en 8 o 4 bits con herramientas como llama.cpp u ONNX Runtime, midiendo la degradación en tareas de instrucciones.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la información disponible. El autor no reporta métricas de MMLU, HumanEval, GSM8K ni evaluaciones cualitativas más allá de un ejemplo anecdótico (la capital de Francia). Dado el tamaño del modelo base (82 M de parámetros) y el volumen del ajuste fino, es razonable esperar un rendimiento muy por debajo de los LLM contemporáneos en cualquier benchmark estándar, pero no se dispone de cifras verificables.

## Requisitos de hardware

- VRAM estimada para inferencia: menos de 1 GB en fp16 (82 M de parámetros), aproximadamente 350 MB en fp32.
- GPU recomendadas: cualquier GPU con al menos 2 GB de VRAM; una RTX 3060, RTX 4090 o T4 es más que suficiente. También funciona en A100/H100 sin aprovechar su capacidad.
- Cabe holgadamente en GPU consumer, incluidas GTX 1650, RTX 2060 y superiores; también en CPU (inferencia en decenas o cientos de milisegundos por token según el hardware).
- Opciones de despliegue: Transformers con PyTorch (vía oficial del autor), Flask como servidor de aplicación, y conversión posible a GGUF para llama.cpp u Ollama, o a ONNX Runtime para despliegue sin Python.
- Latencia y throughput: no se publican mediciones. En una GPU moderna se espera una generación de decenas de tokens por segundo; en CPU, de unos pocos tokens por segundo.
- El repositorio de 2,0 GB incluye probablemente varios checkpoints, por lo que conviene descargar solo el directorio del modelo final si se conoce su ruta.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Licencia | Disponibilidad | Notas |
|---|---|---|---|---|---|
| Jasleen05/my-local-chatbot | 82 M | 1024 | Apache 2.0 | Hugging Face | Ajuste fino de DistilGPT2 sobre Alpaca; sin benchmarks |
| distilbert/distilgpt2 | 82 M | 1024 | Apache 2.0 | Hugging Face | Modelo base sin ajuste de instrucciones; mismo tamaño y contexto |
| openai-community/gpt2 | 124 M | 1024 | MIT | Hugging Face | Base original de mayor tamaño, sin ajuste de instrucciones |
| tiiuae/falcon-rw-1b | 1,3 B | 2048 | Apache 2.0 | Hugging Face | Alternativa algo mayor, con mejor calidad de texto en inglés |

La comparación con modelos de la misma categoría (pequeños ajustados para instrucciones) es limitada porque el autor no publica evaluaciones. Frente a DistilGPT2 sin ajustar, la diferencia esperable es un mejor seguimiento del formato instrucción-respuesta, a costa de posible sobreajuste al estilo de Alpaca.

## Limitaciones y advertencias

- Calidad de respuesta muy limitada: 82 M de parámetros y un ajuste fino sobre Alpaca no bastan para razonamiento fiable, matemáticas ni conocimiento factual actualizado.
- Riesgo alto de alucinación: el modelo puede generar afirmaciones falsas con total seguridad, especialmente en preguntas factuales.
- Sesgos heredados de GPT-2 y de Alpaca: el corpus de entrenamiento original contiene sesgos de género, raza y cultura que el ajuste fino no corrige y puede amplificar.
- Ventana de contexto de 1024 tokens: insuficiente para conversaciones largas o documentos; el historial de SQLite puede desbordar el contexto si no se trunca.
- Solo inglés: no es adecuado para usuarios hispanohablantes sin un modelo distinto o traducción previa.
- Sin evaluación publicada: no hay benchmarks, lo que impide estimar su calidad frente a alternativas.
- Licencia: el modelo se declara Apache 2.0, pero la model card menciona MIT para el código del proyecto; conviene verificar la coherencia antes de uso comercial. El dataset Alpaca tiene sus propias restricciones de uso (generado con OpenAI y sujeto a sus términos).
- No apto para producción: sin soporte, sin versionado semántico, sin garantías de mantenimiento y con un solo like y cero descargas en el momento de la consulta.
- El repositorio de 2,0 GB puede contener checkpoints intermedios no depurados; verificar qué subdirectorio corresponde al modelo final.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/Jasleen05/my-local-chatbot
- Modelo base DistilGPT2: https://huggingface.co/distilbert/distilgpt2
- Dataset Stanford Alpaca (Hugging Face): https://huggingface.co/datasets/tatsu-lab/alpaca
- Repositorio Stanford Alpaca: https://github.com/tatsu-lab/stanford_alpaca
- Perfil del autor en GitHub: https://github.com/Jasleen-05
