# ml-intern-internal/gpt2-medium-350m-fineweb-edu

## Resumen

GPT-2-medium-350m-fineweb-edu es un checkpoint de un pipeline de preentrenamiento reproducible para un modelo tipo GPT-2 medium de aproximadamente 355 millones de parametros, entrenado desde cero sobre el dataset FineWeb-Edu. Lo publica el espacio `ml-intern-internal`, un entorno interno asociado a la herramienta ML Intern de Hugging Face, y esta concebido como una ejecucion de presupuesto limitado: 250 millones de tokens de entrenamiento, lo que supone alrededor del 1,2 % del presupuesto optimo segun Chinchilla (unos 20 000 millones de tokens) para un modelo de este tamano.

El objetivo del repositorio no es entregar un modelo usable en produccion, sino proporcionar un pipeline completo y listo para ejecutar que permita reproducir el proceso de preentrenamiento con un coste minimo (del orden de 3 USD y unas 2,5 a 4 horas en una GPU de 24 GB de clase A10G). La model card lo declara explicitamente: la perdida esperada se situa en el rango 3,2-3,6 y el texto generado es semicoherente, no un modelo de lenguaje funcional.

La relevancia es por tanto metodologica: sirve como referencia para validar infraestructura de entrenamiento, comparar recetas de hiperparametros derivadas de las ablaciones de FineWeb-Edu y SmolLM2, y como punto de partida para escalar el mismo script a presupuestos mayores simplemente ajustando `--max_tokens`. La arquitectura es un transformer decoder-only estilo GPT-2 medium, con contexto de 2048 tokens y embeddings atados.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | GPT-2 medium: transformer decoder-only, 24 capas, d_model 1024, 16 cabezas, embeddings atados |
| Parametros totales | ~355M (vocabulario ampliado de 50257 a 50304 por eficiencia en tensor cores) |
| Parametros activos | no disponible (no es MoE) |
| Longitud de contexto | 2048 tokens |
| Tipos de cuantizacion | no disponible (entrenamiento en bf16 con pesos maestros fp32; no se documentan cuantizaciones de inferencia) |
| Idiomas soportados | no disponible (el dataset FineWeb-Edu es predominantemente ingles) |
| Licencia | no disponible |
| Formato de pesos | safetensors (checkpoints subidos al Hub; no se especifica otro formato) |

## Arquitectura y entrenamiento

El modelo sigue la arquitectura GPT-2 medium clasica: 24 capas transformer decoder-only con d_model de 1024, 16 cabezas de atencion, contexto de 2048 tokens y embeddings de entrada y salida atados. El vocabulario se amplia de 50257 a 50304 tokens para alinear con multiplos que aprovechan mejor los tensor cores, manteniendo el tokenizador original de GPT-2. El entrenamiento usa autocast en bf16 con pesos maestros en fp32 y AdamW fusionado.

Los datos provienen de la configuracion `sample-10BT` (split `train`) de FineWeb-Edu, con 9,7 millones de documentos y unos 10 000 millones de tokens GPT-2. Los documentos se tokenizan al vuelo, se separan con EOS (id 50256) y se empaquetan en bloques contiguos de 2048 tokens. La ejecucion consume solo los 250 millones de tokens del presupuesto, en una unica epoca, sin split de validacion; la metrica registrada es la perdida de entrenamiento cada 10 pasos. La receta de optimizacion sigue las ablaciones de FineWeb-Edu (arXiv 2406.17557) tal como se documentan para el stack nanotron en SmolLM2 (arXiv 2502.02737): AdamW con beta (0,9; 0,95), learning rate pico 3e-4, decaimiento coseno hasta el 10 %, unos 200 pasos de warmup, weight decay 0,1 en parametros 2D, grad clipping 1,0 y una sola epoca. Nota relevante: las ablaciones originales de FineWeb-Edu usaban arquitectura estilo Llama a escala 1,7B; este repositorio traslada la receta a un modelo GPT-2 de 355M, por lo que la transferibilidad no esta validada a esta escala.

## Capacidades

- Generacion de texto autoregresiva basica, con coherencia limitada a nivel de frase y sin capacidad demostrada de razonamiento sostenido.
- No se documenta soporte de tool calling ni function calling.
- No se documenta soporte de agentes ni razonamiento multi-paso.
- Capacidades multilingues no evaluadas; el corpus de entrenamiento (FineWeb-Edu) es mayoritariamente en ingles.
- No dispone de modo thinking, vision, audio ni capacidades multimodales.
- No se han publicado evaluaciones de codigo, matematicas ni conocimiento factual.
- El proposito real del checkpoint es servir de artefacto de validacion de un pipeline de entrenamiento reproducible, no de modelo de proposito general.

## Casos de uso

- Validacion de infraestructura de entrenamiento: ejecutar el script completo en una GPU de 24 GB para comprobar que el pipeline (streaming de dataset, tokenizacion al vuelo, empaquetado, push al Hub) funciona de extremo a extremo antes de lanzar un run mayor.
- Prueba de humo de recetas de hiperparametros: comparar variantes de learning rate, warmup o weight decay con un coste de unos 3 USD por experimento, usando la perdida de entrenamiento como metrica de senal rapida.
- Benchmarking de hardware y throughput: medir tokens por segundo y MFU en distintas GPU (A10G, A100, H100) con el mismo script y presupuesto fijo de 250M tokens.
- Docencia y formacion: ilustrar de forma practica el efecto del presupuesto de tokens sobre la calidad del modelo, contrastando el resultado con la regla de Chinchilla.
- Base para escalado: reutilizar el mismo codigo cambiando `--max_tokens` hacia el presupuesto de 20 000 millones de tokens (unas 80 veces mas computo) para obtener un modelo potencialmente utilizable.
- Integracion en pipelines de CI: verificar que los cambios en el codigo de entrenamiento no rompen el flujo (pre-flight, checkpoints intermedios cada 2500 pasos, push condicional al Hub).
- Generacion de texto de relleno en demos tecnicas: producir continuaciones de texto para probar interfaces o herramientas de visualizacion, asumiendo baja calidad linguistica.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible. La model card solo reporta la perdida de entrenamiento esperada, en el rango 3,2-3,6, y advierte que el modelo produce texto semicoherente. No hay datos de MMLU, HellaSwag, HumanEval, GSM8K ni de ninguna otra evaluacion estandar.

## Requisitos de hardware

- Entrenamiento: aproximadamente 14 GB de VRAM pico con `--batch_size 8`; entre 18 y 20 GB con `--batch_size 16`. Cabe en una GPU consumer de 24 GB (RTX 3090, RTX 4090) o en una A10G.
- Inferencia: al tratarse de 355M parametros, la inferencia en bf16 requiere del orden de 0,7-1 GB de pesos mas el coste de activaciones y cache KV; cabe holgadamente en cualquier GPU consumer con 8 GB o mas. No se documentan cifras exactas de VRAM de inferencia.
- GPU recomendadas para entrenamiento: A10G (referencia de la model card), A100 y H100 para escalar el presupuesto de tokens.
- Opciones de despliegue: el repositorio incluye `generate.py` para muestreo local; no se documenta compatibilidad con vLLM, llama.cpp, Ollama ni TGI, ni la publicacion de pesos en GGUF.
- Latencia y throughput: se cita un rango de 30-40 TFLOPs efectivos en hardware clase A10G durante el entrenamiento, con `--compile` aportando un factor de 1,3-1,5x. No se publican cifras de latencia ni tokens por segundo en inferencia.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Entrenamiento | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| gpt2-medium-350m-fineweb-edu | ~355M | 2048 | 250M tokens (FineWeb-Edu) | no disponible | Hugging Face, 0 descargas |
| GPT-2 medium original (OpenAI) | 355M | 1024 | ~40 000M tokens (WebText) | MIT | Ampliamente disponible |
| SmolLM2-360M | 362M | 8192 | ~4 billones de tokens | Apache 2.0 | Hugging Face, muy usado |
| Pythia-410M | 410M | 2048 | ~300 000M tokens (The Pile) | Apache 2.0 | Hugging Face, muy usado |

La comparacion con GPT-2 medium original, SmolLM2-360M y Pythia-410M es de escala y arquitectura, no de rendimiento: el checkpoint de este repositorio se ha entrenado con dos ordenes de magnitud menos de tokens que cualquiera de los tres, por lo que no es un sustituto funcional de ninguno de ellos. No se dispone de resultados de benchmarks propios para establecer una comparacion cuantitativa.

## Limitaciones y advertencias

- El propio autor declara que el modelo no es un LM usable: la perdida esperada (3,2-3,6) y el texto semicoherente lo confirman. No debe desplegarse en produccion.
- Presupuesto de entrenamiento muy por debajo de Chinchilla: 250M tokens frente a los ~20 000M recomendados para 355M parametros (1,2 % del optimo).
- Sin split de validacion ni evaluacion held-out: solo se reporta perdida de entrenamiento, por lo que no hay medida de generalizacion.
- Sesgos conocidos: no documentados, pero heredables del corpus FineWeb-Edu (predominantemente ingles y filtrado por criterios de calidad educativa).
- Riesgo alto de alucinacion y de generar texto factualmente incorrecto o incoherente.
- Limitacion idiomatica: el entrenamiento es casi exclusivamente en ingles; el rendimiento en castellano no esta evaluado y previsiblemente sera muy bajo.
- Licencia no especificada: no se puede asumir uso comercial permitido sin consultar al autor.
- Sin garantias de mantenimiento: 0 descargas y 0 likes en el momento de la consulta; el repositorio parece un artefacto interno de validacion.
- Los pesos solo persisten si se suben al Hub durante el entrenamiento; un run interrumpido sin push pierde el checkpoint.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/ml-intern-internal/gpt2-medium-350m-fineweb-edu
- Dataset FineWeb-Edu: https://huggingface.co/datasets/HuggingFaceFW/fineweb-edu
- Tokenizador GPT-2: https://huggingface.co/openai-community/gpt2
- Paper de ablaciones de FineWeb-Edu: https://arxiv.org/abs/2406.17557
- Paper de SmolLM2: https://arxiv.org/abs/2502.02737
- Dashboard de metricas (trackio): https://huggingface.co/spaces/GuillaumeSalouHF/gpt2-medium-fineweb-edu-trackio
- Herramienta ML Intern: https://hf.co/chat?mode=ml-intern
