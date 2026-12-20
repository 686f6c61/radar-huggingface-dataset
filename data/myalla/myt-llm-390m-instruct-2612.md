# myalla/myT-LLM-390M-Instruct-2612

## Resumen

myT-LLM-390M-Instruct-2612 es un modelo de lenguaje decoder-only de 392,2 millones de parámetros, entrenado desde cero en PyTorch por el autor myalla y afinado para instrucciones mediante SFT de parámetros completos. Se construye sobre el checkpoint base myalla/myT-LLM-390M-v1, que acumula 10,31B tokens de preentrenamiento, a los que se suman 262,1M tokens de annealing y 12.590 ejemplos de instrucción, para un total de 10,57B tokens.

El modelo emplea una arquitectura transformer clásica con Grouped-Query Attention (GQA) de 16 cabezas de consulta y 4 de clave/valor, embeddings posicionales rotatorios (RoPE) y activación SwiGLU, con 24 capas y dimensión de modelo de 1024. Su longitud de contexto es de 2.048 tokens y el tokenizador es cl100k_maha, una extensión de cl100k_base hasta un vocabulario de 100.352 entradas.

Su relevancia es fundamentalmente metodológica: documenta de forma reproducible y con detalle de hiperparámetros un pipeline completo de preentrenamiento, annealing y SFT para un modelo sub-500M, con evaluación comparada frente a referencias como Pythia-410M, Cerebras-GPT-590M y OPT-350M. Está pensado para investigación, aprendizaje y experimentación local ligera, no para producción exigente.

## Especificaciones técnicas

| Parámetro | Valor |
|---|---|
| Arquitectura | Transformer decoder-only (24 capas, d_model=1024, 16 cabezas Q, 4 cabezas KV, GQA, RoPE, SwiGLU) |
| Parámetros totales | 392.217.600 (embeddings atados) |
| Parámetros activos | No aplica (no es MoE) |
| Longitud de contexto | 2.048 tokens |
| Tipos de cuantización | No disponible (el checkpoint se distribuye en bfloat16; no se documentan variantes cuantizadas) |
| Idiomas soportados | Inglés (en) |
| Licencia | Apache 2.0 |
| Formato de pesos | PyTorch (checkpoint nativo; no se indica safetensors ni GGUF) |

## Arquitectura y entrenamiento

La arquitectura es un transformer decoder-only de 24 capas con dimensión de modelo 1024, 16 cabezas de consulta y 4 cabezas de clave/valor (GQA), SwiGLU en las capas feed-forward y RoPE para codificar la posición. Los embeddings de entrada y salida están atados. El tokenizador cl100k_maha amplía cl100k_base hasta 100.352 tokens; los tokens especiales de plantilla ChatML se colocan en huecos libres del vocabulario (por ejemplo, los tokens de inicio y fin de turno en los índices 100265 y 100266) sin redimensionar la matriz de embeddings.

El post-entrenamiento consta de dos fases. La primera es un annealing de mid-training con 262,1M tokens en 1.000 pasos de optimizador a 262.144 tokens por paso (seq_len=2048, bf16, torch.compile, LR coseno de 1.5e-4 a 1.5e-5, 5% de warmup, weight decay 0.1), con una mezcla 50/50 de HuggingFaceFW/fineweb-edu (sample-10BT) y HuggingFaceTB/smollm-corpus (cosmopedia-v2). La segunda es un SFT de parámetros completos sobre 12.590 ejemplos durante 2 épocas, en bf16, con LR coseno de 2.5e-5 a 2.5e-6, batch efectivo de 32 y pérdida de entropía cruzada solo sobre los turnos del asistente (ignore_index=-100 en system y user). La mezcla de SFT combina allenai/sciq, allenai/openbookqa, tau/commonsense_qa, HuggingFaceTB/smoltalk y yahma/alpaca-cleaned, usando únicamente splits de entrenamiento y sin solapamiento con los conjuntos de test de los benchmarks.

## Capacidades

- Generación de texto en inglés con plantilla de chat estilo ChatML (turnos system, user y assistant).
- Razonamiento básico y respuesta a preguntas de sentido común, ciencias y conocimiento general, apoyado en el SFT sobre sciq, openbookqa y commonsense_qa.
- Seguimiento de instrucciones y formato de respuesta conversacional gracias al SFT sobre smoltalk y alpaca-cleaned.
- Conversación multiturno dentro de la ventana de 2.048 tokens.
- Capacidad limitada de aritmética y de generación de código, tal como reconoce el propio autor en la sección de limitaciones.
- No se documenta soporte de tool calling, function calling, agentes, visión, audio ni modo de razonamiento extendido.

## Casos de uso

- Experimentación educativa con preentrenamiento y post-entrenamiento: el repositorio incluye código de entrenamiento e inferencia y una receta completamente especificada, lo que permite reproducir el pipeline en una GPU de gama media.
- Prototipado de asistentes conversacionales locales: la plantilla ChatML y el SFT permiten montar un chatbot multiturno básico en inglés con el script chat.py incluido, sin dependencias de servicios externos.
- Evaluación comparativa de modelos pequeños: sirve como referencia reproducible en estudios sobre annealing, SFT y eficiencia de datos frente a Pythia-410M o Cerebras-GPT-590M.
- Generación de respuestas a preguntas de ciencias y sentido común: el SFT sobre sciq, openbookqa y commonsense_qa lo hace adecuado para tareas de QA académico de una sola vuelta en inglés.
- Investigación sobre tokenizadores y plantillas de chat: el uso de huecos libres en cl100k_maha para insertar tokens especiales sin redimensionar embeddings es un caso de estudio práctico para quienes diseñan vocabularios.
- Ajuste fino posterior (fine-tuning) como base instruct de bajo coste: con 392M parámetros y licencia Apache 2.0, es viable reentrenarlo en dominios concretos con recursos modestos.
- Inferencia en entornos con recursos muy limitados: al ser un modelo de menos de 400M parámetros, puede ejecutarse en CPU o en GPU de consumo para demos y pruebas de concepto.

## Benchmarks y rendimiento

Evaluación zero-shot con lm-evaluation-harness v0.4.13 en bf16. Dirección: `^` mayor es mejor, `v` menor es mejor.

| Modelo | Tokens totales | HellaSwag `^` | PIQA `^` | ARC-E `^` | ARC-C `^` | WinoG `^` | Avg5 `^` | LAMBADA Acc `^` | LAMBADA PPL `v` | WT-2 WPPL `v` | WT-2 BPB `v` |
|---|---:|---:|---:|---:|---:|---:|---:|---:|---:|---:|---:|
| myT-LLM-390M-v2 (Base) | 10,31B | 32,40 | 64,30 | 41,10 | 25,60 | 51,70 | 43,00 | 29,30 | 66,10 | 40,70 | 1,0000 |
| myT-LLM-390M-v1 (Base) | 10,31B | 32,40 | 63,50 | 41,20 | 25,90 | 53,60 | 43,30 | 30,50 | 80,30 | 53,90 | 1,0760 |
| v1 + Anneal (105M) | 10,41B | 33,07 | 63,60 | 43,39 | 26,02 | 52,88 | 43,79 | 30,70 | 74,57 | 47,01 | 1,0388 |
| v1 + Anneal (262M) | 10,57B | 33,45 | 63,33 | 43,35 | 25,68 | 53,59 | 43,88 | 30,33 | 71,29 | 44,84 | 1,0261 |
| myT-LLM-390M-Instruct-2612 | 10,57B | 33,60 | 63,11 | 42,97 | 26,11 | 54,54 | 44,07 | 34,58 | 56,19 | 45,33 | 1,0290 |
| Pythia-410M @ 10.5B (Ref) | 10,49B | 29,70 | 60,60 | 39,30 | 22,90 | 49,60 | 40,40 | 30,80 | 47,40 | 36,10 | 0,9670 |
| Cerebras-GPT-590M (Ref) | 11,80B | 32,30 | 63,20 | 41,10 | 23,50 | 49,90 | 42,00 | 36,20 | 28,50 | 28,20 | 0,9010 |
| OPT-350M (Ref) | 180,00B | 36,70 | 64,10 | 40,30 | 23,70 | 52,10 | 43,40 | 46,70 | 14,70 | 25,40 | 0,8730 |

Mejoras declaradas por el autor frente al base myT-LLM-390M-v1: Avg5 de 43,30% a 44,07% (+0,77 puntos), HellaSwag de 32,40% a 33,60%, ARC-Easy de 41,20% a 42,97%, WinoGrande de 53,60% a 54,54%, LAMBADA Accuracy de 30,50% a 34,58% y perplejidad de LAMBADA de 80,30 a 56,19; WikiText-2 baja de 53,90 a 45,33 WPPL.

## Requisitos de hardware

- VRAM estimada para inferencia en bf16: aproximadamente 0,8 GB solo para pesos (392,2M parámetros a 2 bytes), más el estado de la caché KV y activaciones; en la práctica cabe holgadamente en cualquier GPU con 2 GB o más.
- En cuantización de 8 bits el peso ocuparía unos 0,4 GB y en 4 bits unos 0,2 GB, aunque el autor no publica variantes cuantizadas.
- GPU recomendadas: cualquier GPU de consumo moderna (RTX 3060, RTX 4060, RTX 4090) es sobrada; también es viable en CPU para demos.
- Cabe en GPU de consumo sin problema por tamaño; el cuello de botella real es la calidad del modelo, no la memoria.
- Opciones de despliegue: el autor proporciona un script chat.py basado en PyTorch, tiktoken y huggingface_hub. No se documenta integración con vLLM, llama.cpp, Ollama ni TGI, y al no haber pesos GGUF no es directamente ejecutable en llama.cpp u Ollama sin conversión previa.
- Latencia y throughput: no disponibles.

## Comparativa con modelos similares

| Modelo | Parámetros | Contexto | Avg5 (zero-shot) | Licencia | Disponibilidad |
|---|---:|---:|---:|---|---|
| myT-LLM-390M-Instruct-2612 | 392,2M | 2.048 | 44,07 | Apache 2.0 | Hugging Face (repo propio) |
| Pythia-410M (a 10,5B tokens) | 410M | 2.048 | 40,40 | Apache 2.0 | Hugging Face (EleutherAI) |
| Cerebras-GPT-590M | 590M | 2.048 | 42,00 | Apache 2.0 | Hugging Face (Cerebras) |
| OPT-350M | 350M | 2.048 | 43,40 | Apache 2.0 (con condiciones de uso) | Hugging Face (Meta) |

El modelo supera a Pythia-410M y Cerebras-GPT-590M en Avg5 con menos tokens de entrenamiento que OPT-350M, aunque OPT-350M mantiene mejor perplejidad en LAMBADA y WikiText-2 gracias a sus 180B tokens de preentrenamiento. La comparación debe leerse con cautela porque los modelos de referencia se evaluaron con el mismo harness, pero con presupuestos de entrenamiento muy distintos.

## Limitaciones y advertencias

- Con 392M parámetros y 10,57B tokens, el modelo alucina hechos, falla en aritmética de varios pasos y produce código imperfecto; el propio autor lo restringe a investigación, aprendizaje y experimentación local ligera.
- Solo soporta inglés; no hay datos de rendimiento multilingüe.
- La ventana de contexto es de únicamente 2.048 tokens, insuficiente para documentos largos o conversaciones extensas.
- No se documentan sesgos específicos, pero al entrenarse sobre fineweb-edu, cosmopedia-v2 y datasets de instrucción en inglés, es esperable heredar los sesgos de esas fuentes.
- La licencia Apache 2.0 permite uso comercial, pero la calidad del modelo no lo hace recomendable para producción sin validación exhaustiva.
- El repositorio tiene 0 descargas y 0 likes en el momento de la consulta, y no se documenta soporte de la comunidad ni mantenimiento continuado.
- No hay pesos en formatos GGUF ni cuantizaciones publicadas, lo que limita su despliegue en herramientas de inferencia optimizadas.
- La evaluación se limita a benchmarks de conocimiento y perplejidad; no se publican resultados de tareas instructivas (por ejemplo, MT-Bench o evaluaciones humanas), por lo que la calidad del ajuste a instrucciones no está cuantificada.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/myalla/myT-LLM-390M-Instruct-2612
- Modelo base: https://huggingface.co/myalla/myT-LLM-390M-v1
- Colección myT-LLM (35M-1B, from-scratch foundation models): https://huggingface.co/collections/myalla/myt-llm-35m-1b-from-scratch-foundation-models
- Código de entrenamiento e inferencia: https://github.com/Mahanth-Maha/myt-LLM/tree/fine-tuning/post_training
