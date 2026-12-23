# Amanar123/mint-7m

## Resumen

Mint-7M es un modelo de lenguaje de tipo GPT, de 7,3 millones de parametros, desarrollado por Amanar123 y entrenado desde cero en PyTorch como parte de un proyecto universitario de PLN sobre destilacion de conocimiento para clasificacion de intenciones bancarias. Es un modelo decoder-only con 4 capas, dimension oculta de 256, 4 cabezas de atencion y un tokenizador BPE byte-level de 16.000 tokens en minusculas.

El modelo se entrena sobre 581 millones de tokens de texto en ingles que combinan Wikipedia en ingles (83,4 %), quejas de consumidores de la CFPB sobre productos bancarios (16,0 %) y un conjunto de datos de atencion al cliente de Bitext (0,6 %). Su ventana de contexto es de solo 128 tokens, lo que lo situa en la categoria de modelos pequenos de investigacion.

Su relevancia es limitada y de caracter didactico: el propio autor indica que es un proyecto de aprendizaje y que no esta pensado para uso en produccion. Se publica como modelo base para ajuste fino en tareas pequenas de clasificacion, no como generador de texto fiable.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer decoder-only (GPT), pre-norm, embeddings posicionales aprendidos, embeddings de entrada y salida compartidos |
| Parametros totales | 7.288.320 (metadatos del Hub: 7.353.856) |
| Parametros activos | No aplica (no es MoE) |
| Longitud de contexto | 128 tokens |
| Tipos de cuantizacion | No disponible (pesos publicados en safetensors; no se documentan variantes GGUF ni cuantizadas) |
| Idiomas soportados | Ingles |
| Licencia | MIT |
| Formato de pesos | safetensors (PyTorch) |

Detalles adicionales de arquitectura: 4 capas, hidden size 256, 4 cabezas de atencion, feed-forward de 1.024 con activacion GELU, tokenizador BPE byte-level de 16.000 tokens en minusculas.

## Arquitectura y entrenamiento

Mint-7M es un transformer decoder-only de estilo GPT con normalizacion pre-norm, embeddings posicionales aprendidos y pesos de embedding de entrada y salida compartidos. El tokenizador es un BPE byte-level de 16.000 tokens que trabaja en minusculas. Con 4 capas y 256 dimensiones ocultas, el modelo es deliberadamente minimo y se implementa desde cero (tokenizador, atencion y bloque GPT) en PyTorch.

El entrenamiento consistio en una sola pasada sobre 581 millones de tokens en ingles, filtrados para que ningun mensaje de Banking77 aparezca en el corpus. La composicion es: Wikipedia en ingles de noviembre de 2023 (484,2 M de tokens, 83,4 %), quejas de consumidores de la CFPB limitadas a productos bancarios (92,7 M, 16,0 %) y el conjunto de atencion al cliente de Bitext (3,8 M, 0,6 %). Se realizaron 17.721 pasos de 32.768 tokens con AdamW (weight decay 0,1), learning rate pico de 1e-3 con 500 pasos de warmup y decaimiento coseno hasta 1e-4, en precision mixta fp16, durante aproximadamente una hora en una unica GPU T4. La perdida de validacion paso de 9,69 a 3,84 y la perplejidad de aproximadamente 16.000 a 46,6. No se documenta RLHF, DPO ni ninguna innovacion tecnica adicional.

## Capacidades

- Generacion de texto en ingles en minusculas, con vocabulario y estilo propios de banca y atencion al cliente.
- Razonamiento y coherencia muy limitados: el autor advierte que el significado se desvia tras unas pocas palabras.
- No se documenta soporte de tool calling ni function calling.
- No se documenta soporte de agentes ni de razonamiento multi-paso.
- Capacidad multilingue: solo ingles.
- No se documentan modos especiales como thinking mode, vision o audio.
- Uso previsto como modelo base para ajuste fino en tareas pequenas de clasificacion (por ejemplo, clasificacion de intenciones bancarias).

## Casos de uso

- Clasificacion de intenciones bancarias tras ajuste fino: el modelo esta pensado como base para tareas de clasificacion de mensajes de clientes bancarios, aprovechando el vocabulario del dominio presente en el corpus de entrenamiento (CFPB y Bitext).
- Proyecto academico de destilacion de conocimiento: sirve como alumno pequeno en experimentos de destilacion para clasificacion de intenciones, con un coste de entrenamiento de una hora en una T4.
- Prototipado rapido de pipelines de PLN en aula o laboratorio: su tamano (7,3 M de parametros) permite cargarlo y ajustarlo en cualquier GPU consumer o incluso en CPU para pruebas.
- Estudio de tokenizadores BPE byte-level: el tokenizador de 16.000 tokens en minusculas incluido en el repositorio puede reutilizarse en experimentos de tokenizacion.
- Generacion de continuaciones de texto de dominio bancario para demostraciones: el ejemplo de la model card ("my card was") muestra continuaciones gramaticales con vocabulario bancario, util para ilustrar el comportamiento de un modelo base sin ajustar.
- Evaluacion comparativa de modelos entrenados desde cero: sirve como linea base de referencia en experimentos que comparen arquitecturas o tamanos minimos de transformer.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible. Los unicos datos de rendimiento reportados son de entrenamiento y validacion:

| Metrica | Antes | Despues |
|---|---|---|
| Perdida de validacion | 9,69 | 3,84 |
| Perplejidad | ~16.000 | 46,6 |

## Requisitos de hardware

- VRAM estimada para inferencia: inferior a 100 MB en fp32 (7,3 M de parametros, aproximadamente 29 MB de pesos) y alrededor de 15 MB en fp16; cabe holgadamente en cualquier GPU consumer.
- GPU recomendadas: cualquier GPU consumer (por ejemplo, RTX 3060, RTX 4090) es mas que suficiente; el entrenamiento se realizo en una unica T4.
- Cabe en CPU para inferencia y en GPUs de gama baja.
- Opciones de despliegue: la model card solo documenta carga directa en PyTorch con `safetensors` y el modulo `model.py` del repositorio; no se documenta soporte en vLLM, llama.cpp, Ollama ni TGI.
- Latencia y throughput estimados: no disponibles.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Idiomas | Licencia | Notas |
|---|---|---|---|---|---|
| Mint-7M | 7,3 M | 128 tokens | Ingles | MIT | Entrenado desde cero, uso didactico, sin benchmarks publicados |
| GPT-2 small | 124 M | 1.024 tokens | Ingles | MIT | Modelo base de referencia de tamano pequeno; ampliamente soportado en herramientas de despliegue |
| DistilGPT-2 | 82 M | 1.024 tokens | Ingles | MIT | Version destilada de GPT-2, con soporte en llama.cpp y herramientas similares |
| TinyStories (modelos de ~1-10 M) | ~1-10 M | Variable | Ingles | Variable | Modelos de investigacion para texto simple; no disponibles como comparativa directa en esta ficha |

Mint-7M es aproximadamente 17 veces menor que GPT-2 small y no dispone de benchmarks publicados que permitan comparar calidad; la comparativa se limita a parametros, contexto y licencia.

## Limitaciones y advertencias

- El autor declara explicitamente que es un proyecto de aprendizaje y no esta pensado para uso en produccion.
- El significado del texto generado se desvia tras unas pocas palabras y el modelo inventa hechos (alucinacion alta).
- La salida es siempre en minusculas, lo que limita su uso en aplicaciones con requisitos de formato.
- Ventana de contexto de solo 128 tokens, insuficiente para conversaciones multi-turno o documentos largos.
- Solo soporta ingles.
- No se documenta soporte de tool calling, agentes ni despliegue en motores de inferencia optimizados.
- Licencia MIT: permite uso comercial, pero la calidad del modelo no lo hace adecuado para ello.
- El corpus de entrenamiento incluye quejas de consumidores de la CFPB y datos de atencion al cliente, por lo que puede reproducir sesgos o vocabulario de esos dominios.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/Amanar123/mint-7m
- Conjunto de datos: https://huggingface.co/datasets/wikimedia/wikipedia
- Conjunto de datos: https://huggingface.co/datasets/Mouwiya/cfpb-consumer-complaints
- Conjunto de datos: https://huggingface.co/datasets/bitext/Bitext-customer-support-llm-chatbot-training-dataset
