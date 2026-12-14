# ellishg/tinyllamas

## Resumen

tinyllamas es una colección de modelos de lenguaje de escala minima (en torno a 3,5 millones de parametros) entrenados desde cero por el desarrollador ellishg como parte del ecosistema del repositorio llama2.c, una implementacion en C pura de la arquitectura Llama 2 orientada a la inferencia ligera. El modelo no es un producto comercial ni un modelo de proposito general: es un artefacto de investigacion y demostracion que permite ejecutar generacion de texto en hardware muy limitado, incluidos dispositivos sin GPU.

El repositorio incluye dos variantes entrenadas sobre el corpus TinyStories: una con vocabulario de 4096 tokens (stories3_5M-v4k) y otra con vocabulario de 32000 tokens (stories3_5M-v32k), ademas de una version cuantizada a int8 de la segunda. La arquitectura sigue el diseno transformer decoder-only de Llama 2 con atencion agrupada (GQA), aunque con dimensiones muy reducidas (dim entre 208 y 256, 6-8 capas).

Su relevancia actual es pedagogica y experimental: sirve para estudiar el pipeline completo de entrenamiento, tokenizacion, exportacion a formato binario y cuantizacion de un LLM, y para validar implementaciones de inferencia en C sobre hardware de bajo consumo. No esta pensado para tareas de produccion ni para uso generalista.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer decoder-only estilo Llama 2 con GQA (atención agrupada) |
| Parametros totales | Aproximadamente 3,5 M (segun nombre de las variantes) |
| Parametros activos | No aplica (no es MoE) |
| Longitud de contexto | 256 tokens (v4k) / 512 tokens (v32k) |
| Tipos de cuantizacion | float32 (export v0) e int8 (export v2, variante Q8_0) |
| Idiomas soportados | Ingles (corpus TinyStories) |
| Licencia | MIT |
| Formato de pesos | Binario propio de llama2.c (.bin) y checkpoints PyTorch (.pt) |

## Arquitectura y entrenamiento

El modelo es un transformer decoder-only con normalizacion RMSNorm, activacion SwiGLU y atencion multi-cabeza con atencion agrupada (n_heads=8, n_kv_heads=4). La variante v4k usa dim=208, 6 capas y vocabulario de 4096 tokens con max_seq_len de 256; la variante v32k usa dim=256, 8 capas y vocabulario de 32000 tokens con max_seq_len de 512. El entrenamiento se realizo con el script train.py del repositorio llama2.c, con batch_size=16, gradient_accumulation_steps=8, learning_rate=1e-3, dropout=0.05, weight_decay=0.01, beta2=0.99 y 100000 iteraciones maximas, sobre dispositivo MPS (Apple Silicon).

El corpus de entrenamiento es TinyStories, un dataset de cuentos infantiles sinteticos en ingles disenado para estudiar el aprendizaje de lenguaje a pequena escala. No se menciona uso de RLHF, DPO ni ajuste por instrucciones. La variante v32k reporta una loss final de 1,3254, y la cuantizacion int8 presenta un error de cuantizacion de 0,00324. La exportacion se realiza con export.py a formato binario version 0 (float32) o version 2 (int8), consumible por el binario run/runq.

## Capacidades

- Generacion de texto narrativo breve en ingles, limitada al dominio de cuentos infantiles de TinyStories.
- Continuacion de texto con coherencia local en ventanas de 256 o 512 tokens.
- Inferencia en C pura mediante el binario run (float32) y runq (int8), sin dependencias de frameworks de deep learning.
- Ejecucion en CPU y dispositivos de bajos recursos, incluidos sistemas embebidos.
- No dispone de soporte de tool calling ni function calling.
- No dispone de capacidades de agente ni razonamiento multi-paso.
- No dispone de capacidades multimodales (vision, audio) ni modo de razonamiento explicito.
- Capacidad multilingue practicamente nula: entrenado solo con texto en ingles.

## Casos de uso

- Docencia y formacion en LLM: permite recorrer el ciclo completo de tokenizacion, entrenamiento, exportacion y cuantizacion en una sola sesion practica, con un coste computacional minimo.
- Validacion de implementaciones de inferencia: sirve como banco de pruebas para verificar kernels, cuantizacion int8 y decodificacion en C antes de portar codigo a modelos mayores.
- Inferencia en sistemas embebidos: el binario exportado y el runtime en C permiten ejecutar generacion de texto en Raspberry Pi, microcontroladores de gama alta o dispositivos sin acelerador, con requisitos de memoria del orden de decenas de MB.
- Experimentos de scaling laws a escala minima: comparar las variantes v4k y v32k permite estudiar el efecto del tamano de vocabulario y de contexto en la loss y la calidad de generacion.
- Generacion de cuentos sinteticos para datasets: util para producir texto narrativo simple en ingles destinado a pruebas de pipelines de datos o aumentacion de corpus infantiles.
- Benchmarking de cuantizacion: la variante Q8_0 con error de cuantizacion documentado permite medir el impacto de int8 en calidad y velocidad frente al modelo en float32.
- Reproducibilidad de investigacion: el repositorio documenta comandos exactos de entrenamiento, lo que facilita replicar resultados y auditar hiperparametros.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible. El unico dato de rendimiento reportado es la loss de entrenamiento de la variante v32k (1,3254) y el error de cuantizacion int8 (0,00324).

## Requisitos de hardware

- VRAM estimada para inferencia: inferior a 100 MB en float32 y del orden de decenas de MB en int8, dado el tamano de 3,5 M de parametros.
- GPU recomendadas: no requiere GPU; el entrenamiento se realizo en Apple Silicon via MPS. Cualquier GPU consumer moderna (RTX 3060 o superior) es sobredimensionada para inferencia.
- Cabe en cualquier GPU consumer e incluso en CPU y sistemas embebidos.
- Opciones de despliegue: binario run/runq del repositorio llama2.c; tambien es posible cargar los checkpoints .pt en PyTorch para inspeccion o reentrenamiento.
- Latencia y throughput: no disponibles en la informacion proporcionada; por el tamano del modelo se espera una latencia de milisegundos por token en CPU moderna.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Entrenamiento | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| tinyllamas (v32k) | ~3,5 M | 512 | TinyStories | MIT | Hugging Face (repo 0,6 GB) |
| TinyStories-1M (referencia del paper) | ~1 M | 512 | TinyStories | MIT (segun implementacion) | Repositorios de investigacion |
| TinyStories-33M (referencia del paper) | ~33 M | 512 | TinyStories | MIT (segun implementacion) | Repositorios de investigacion |
| Modelos Llama 2 originales | 7B-70B | 4096 | Web + instrucciones | Llama 2 license | Meta / Hugging Face |

La comparativa con los modelos del paper TinyStories es aproximada: no se dispone de datos de rendimiento publicados para tinyllamas que permitan una comparacion cuantitativa directa.

## Limitaciones y advertencias

- Modelo de escala minima: no es adecuado para tareas de produccion, razonamiento, codigo, matematicas ni dialogo general.
- Entrenado exclusivamente con cuentos infantiles sinteticos en ingles; el vocabulario y los patrones aprendidos estan muy restringidos a ese dominio.
- Alta probabilidad de alucinacion y de incoherencia fuera del dominio narrativo infantil.
- Ventana de contexto muy corta (256 o 512 tokens), insuficiente para documentos o conversaciones multi-turno.
- Sin ajuste por instrucciones ni alineacion: no responde a comandos ni sigue formatos de chat.
- Sesgos: el corpus TinyStories es sintetico y puede contener sesgos de generacion del modelo que lo produjo; no se documenta analisis de sesgos.
- Licencia MIT: permite uso comercial y modificacion, pero el modelo carece de garantias y de soporte.
- El repositorio tiene 0 descargas y 0 likes en el momento de la consulta; no hay evidencia de uso en comunidad ni validacion externa.
- El formato de pesos es binario propio de llama2.c, no safetensors ni GGUF; requiere conversion para integrarse en ecosistemas como vLLM, llama.cpp u Ollama.

## Enlaces

- Hugging Face: https://huggingface.co/ellishg/tinyllamas
- Repositorio llama2.c: https://github.com/ellishg/llama2.c
- Repositorio original de llama2.c (karpathy): https://github.com/karpathy/llama2.c
- Paper TinyStories: no disponible en la informacion proporcionada
- Demo: no disponible
