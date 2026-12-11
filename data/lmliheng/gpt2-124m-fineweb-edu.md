# lmliheng/gpt2-124m-fineweb-edu

## Resumen

GPT-2 124M (from scratch, FineWeb-Edu) es un modelo de lenguaje autoregresivo entrenado desde cero por el usuario lmliheng, sin partir de pesos preentrenados de OpenAI. Replica el esquema de entrenamiento de nanoGPT sobre el subconjunto `sample-10BT` del dataset FineWeb-Edu, un corpus de texto web en ingles filtrado por calidad educativa. El resultado es un modelo base de 124,5 millones de parametros con la arquitectura clasica de GPT-2 (12 capas, 768 de dimension oculta, 12 cabezas de atencion y longitud de secuencia de 1024 tokens).

El interes de esta publicacion es fundamentalmente metodologico: documenta de forma transparente el proceso completo de entrenamiento (optimizador, learning rate, tamano de batch, pasos y tokens consumidos) y ofrece pesos reproducibles junto con el codigo de entrenamiento. No es un modelo orientado a produccion ni sigue instrucciones; es un artefacto de investigacion y aprendizaje que sirve como referencia para quienes quieren entender el coste y el rendimiento de entrenar un GPT-2 desde cero con datos modernos.

Con apenas 57 descargas y sin likes en el momento de la consulta, se trata de un checkpoint de nicho con licencia "other" y uso limitado al ingles. Su valor practico esta en la experimentacion controlada y en la comparacion de pipelines de entrenamiento, no en despliegues de aplicacion final.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer decoder-only estilo GPT-2 (pre-LayerNorm, GELU tanh, embedding posicional absoluto aprendido) |
| Parametros totales | 163.109.376 en safetensors (124.475.904 segun la model card, sin contar el padding del vocabulario y el peso del lm_head atado) |
| Parametros activos | no disponible (no es MoE) |
| Longitud de contexto | 1024 tokens |
| Tipos de cuantizacion | no disponible (el autor publica pesos en bf16/fp32; no se documentan variantes GGUF ni AWQ) |
| Idiomas soportados | ingles (en) |
| Licencia | other (uso sujeto a los terminos del dataset FineWeb-Edu, ODC-By 1.0) |
| Formato de pesos | safetensors (compatible con transformers) |

## Arquitectura y entrenamiento

El modelo es un transformer decoder-only de 12 capas con 768 dimensiones ocultas, 12 cabezas de atencion y 50.304 entradas de vocabulario (GPT-2 BPE con padding a multiplo de 128). Usa embedding posicional absoluto aprendido en lugar de RoPE, pre-LayerNorm y activacion GELU(tanh). El checkpoint ata los pesos de `lm_head.weight` y `transformer.wte.weight` como dos tensores identicos, replicando el layout de los checkpoints oficiales de GPT-2.

El entrenamiento se realizo desde cero sin pesos preentrenados, con AdamW (beta 0.9/0.95, weight decay 0.1, implementacion fused), precision bf16 con pesos maestros en fp32, batch efectivo de 524.288 tokens por paso (16 x 1024 x 4 GPUs x 8 pasos de acumulacion), learning rate pico de 6e-4 con 700 pasos de warmup y decaimiento coseno hasta 6e-5. Se completaron 19.000 pasos, aproximadamente 10.000 millones de tokens, en un nodo de 4 GPUs con una eficiencia teorica estimada del 45% de MFU. El codigo de entrenamiento es una implementacion manual de DDP con `torch.compile`, publicada en el repositorio `lmliheng/algorithm`.

## Capacidades

- Generacion de texto autoregresiva en ingles: continuacion de prompts, completado de frases y generacion libre de parrafos.
- Modelado de lenguaje base: util para medir perplexity y como referencia en experimentos de scaling.
- No soporta tool calling ni function calling.
- No soporta agentes ni razonamiento multi-paso; no hay modo thinking.
- No soporta vision, audio ni otras modalidades.
- Capacidad multilingue practicamente nula: entrenado solo con texto web en ingles.
- No sigue instrucciones ni responde preguntas: es un modelo base sin ajuste por instrucciones ni RLHF.

## Casos de uso

- Reproduccion de experimentos de entrenamiento: sirve como checkpoint de referencia para validar pipelines de entrenamiento tipo nanoGPT con DDP y `torch.compile`, comparando curvas de perdida y perplexity.
- Benchmark de infraestructura: con un coste de ~10B tokens y 19.000 pasos, es un banco de pruebas asequible para medir MFU, throughput y estabilidad numerica en nodos de 4 GPUs.
- Generacion de texto de relleno o sintetico en ingles: util para poblar entornos de prueba, datasets de ejemplo o demos donde no se requiere calidad alta ni coherencia prolongada.
- Estudio de perplexity y calibracion: su perdida held-out de 3,12 y perplexity de 22,7 sobre prosa inglesa limpia permiten usarlo como linea base en evaluaciones de modelos pequenos.
- Educacion y docencia: ejemplo completo y documentado de entrenamiento desde cero, con hiperparametros y decisiones de diseno explicitas, adecuado para cursos de IA.
- Investigacion sobre sesgos y calidad de datos: al entrenar sobre FineWeb-Edu filtrado, permite analizar como el filtrado por calidad afecta a la generacion y a los sesgos del modelo resultante.

## Benchmarks y rendimiento

| Metrica | Valor |
|---|---|
| Perdida final de entrenamiento (media por batch) | 3,16 |
| Perdida held-out en prosa inglesa limpia | 3,12 |
| Perplexity (misma muestra) | 22,7 |

No se han publicado resultados de benchmarks estandar (MMLU, HumanEval, GSM8K) en la informacion disponible.

## Requisitos de hardware

- VRAM estimada para inferencia: aproximadamente 0,5 GB en fp16/bf16 y alrededor de 0,3 GB en cuantizacion de 4 bits (estimacion a partir de los 124,5M de parametros; no verificada por el autor).
- GPU recomendadas: cualquier GPU consumer moderna es suficiente; RTX 3060, RTX 4060, RTX 4090 o superiores funcionan sin problema. Tambien cabe en CPU.
- Cabe holgadamente en GPU consumer, incluso en tarjetas con 4 GB de VRAM.
- Opciones de despliegue: transformers (referencia del autor), text-generation-inference (el modelo declara compatibilidad con endpoints), llama.cpp u Ollama si se convierte a GGUF (no se publican pesos GGUF oficiales), y vLLM para serving.
- Latencia y throughput: no disponibles. El autor no publica mediciones de inferencia; por el tamano, se espera un throughput alto en GPU moderna, pero no hay cifras oficiales.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Entrenamiento | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| lmliheng/gpt2-124m-fineweb-edu | 124,5M | 1024 | Desde cero, FineWeb-Edu 10B tokens | other | Hugging Face, 57 descargas |
| GPT-2 124M (OpenAI) | 124M | 1024 | WebText, preentrenado | MIT | Ampliamente disponible |
| GPT-2 124M (nanoGPT, Karpathy) | 124M | 1024 | OpenWebText, desde cero | MIT | Hugging Face, muy popular |
| Pythia-160M (EleutherAI) | 160M | 2048 | The Pile, desde cero | Apache 2.0 | Hugging Face, ampliamente usado |

La comparativa se basa en caracteristicas publicas conocidas de estos modelos; no se dispone de resultados de benchmarks comparativos directos en la informacion proporcionada.

## Limitaciones y advertencias

- Modelo base sin ajuste por instrucciones: no responde preguntas ni sigue ordenes; solo continua texto.
- Entrenado exclusivamente con texto web en ingles: no funciona en castellano ni en otros idiomas.
- Sin tuning de seguridad: puede generar contenido toxico, sesgado o inapropiado presente en el corpus de entrenamiento.
- Riesgo alto de repeticion y deriva de tema en generaciones largas, tal como advierte el propio autor.
- Ventana de contexto limitada a 1024 tokens, insuficiente para tareas de contexto largo.
- Licencia "other": el uso comercial de los pesos queda sujeto a los terminos del dataset FineWeb-Edu (ODC-By 1.0); conviene revisarlos antes de cualquier despliegue.
- Discrepancia entre los parametros de la model card (124,5M) y los del safetensors (163,1M), atribuible al padding del vocabulario y al peso del lm_head atado; conviene verificarlo antes de integrarlo.
- Artefacto de investigacion: el autor lo describe explicitamente como no apto para produccion.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/lmliheng/gpt2-124m-fineweb-edu
- Dataset FineWeb-Edu: https://huggingface.co/datasets/HuggingFaceFW/fineweb-edu
- Codigo de entrenamiento: https://github.com/lmliheng/algorithm (directorio `python/text_model/`)
- Referencia nanoGPT: https://github.com/karpathy/nanoGPT
