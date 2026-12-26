# Lantern-Field/Alloy-161M-Base-Preview

## Resumen

Alloy-161M-Base-Preview es un checkpoint de investigación de un modelo de lenguaje de 160.652.000 parámetros desarrollado por Lantern-Field, centrado en la eficiencia de recursos. Combina memoria recurrente, convoluciones cortas y atención completa en una arquitectura híbrida que busca estudiar cuánta capacidad de modelado lingüístico puede aprender un modelo pequeño con un presupuesto de entrenamiento reducido.

Se trata de la versión base, previa al ajuste supervisado (SFT), entrenada con 11.850 millones de objetivos activos de entrenamiento y con un coste directo declarado inferior a 100 dólares estadounidenses, usando 2 GPU RTX PRO 6000 alquiladas y una estación local con RTX 4090 y RTX 3090. Está pensada para completar texto, evaluar y continuar el entrenamiento.

Su relevancia radica en que publica pesos, tokenizador y código de inferencia para investigación independiente sobre computación recurrente, recuperación contextual y post-entrenamiento. Es un checkpoint intermedio y el propio autor advierte de que puede inventar hechos, perder detalles previos e inconsistir ante preguntas reformuladas. El contexto total es de 8.192 tokens.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Híbrida recurrente con convoluciones cortas y atención completa (causal LM) |
| Parametros totales | 160.652.000 |
| Parametros activos | no disponible (no es MoE) |
| Longitud de contexto | 8.192 tokens (prompt + respuesta) |
| Tipos de cuantizacion | no disponible |
| Idiomas soportados | inglés (en) |
| Licencia | Apache 2.0 |
| Formato de pesos | safetensors |
| Biblioteca | transformers 4.57.6 con código personalizado (`trust_remote_code`) |
| Coste de entrenamiento | inferior a 100 USD en gasto directo |
| Tamaño del repositorio | 0,6 GB |

## Arquitectura y entrenamiento

Alloy-161M-Base-Preview emplea una arquitectura causal de tipo transformer híbrida que integra tres mecanismos: memoria recurrente, convoluciones cortas y atención completa. El modelo cachea estado recurrente, historial de convolución y claves y valores de atención, lo que permite extender el contexto efectivo hasta 8.192 tokens totales. El código de modelado es personalizado (`configuration_alloy.py` y `modeling_alloy.py`) y requiere habilitar `trust_remote_code` en Transformers.

El entrenamiento se realizó sobre 11.850 millones de objetivos activos (tokens de entrenamiento) y se describe como el checkpoint "cooled Pretrain v5.1" previo al ajuste supervisado. No se ha publicado información sobre la composición del dataset, el uso de RLHF/DPO ni técnicas de decodificación especulativa. El modelo está etiquetado con el identificador `recurrent` y la referencia bibliográfica arXiv 2205.01068 (el paper de OPT de Meta), aunque no se detalla su relación con esta arquitectura. Se ha testado en FP32 sobre CPU y una RTX 4090 con PyTorch 2.12.1 y Transformers 4.57.6.

## Capacidades

- Generación de texto por continuación de texto plano; no dispone de plantilla de chat.
- Modelado de lenguaje causal autoregresivo.
- Memoria recurrente y recuperación contextual mediante estado recurrente cacheado.
- Atención completa sobre ventanas de hasta 8.192 tokens totales.
- Idiomas: únicamente inglés.
- No se documenta soporte de tool calling, function calling ni uso como agente.
- No se documenta modo de razonamiento explícito ni capacidades de visión o audio.
- Ejecución en CPU y GPU NVIDIA con PyTorch; el ejemplo oficial selecciona CUDA cuando está disponible.

## Casos de uso

- Investigación en computación recurrente: el checkpoint permite estudiar empíricamente cómo la combinación de memoria recurrente, convoluciones cortas y atención afecta al modelado lingüístico en modelos de pequeño tamaño, comparando contra baselines transformer puros como Pythia-160M u OPT-125M.
- Evaluación comparativa de modelos pequeños: al publicar resultados bajo protocolos reproducibles (zero-shot, 40.160 preguntas en nueve tareas), sirve como punto de referencia para medir el impacto del presupuesto de entrenamiento (11,85B tokens frente a 300B o 2T de modelos comparables).
- Continuación de entrenamiento (continual pretraining): al ser un checkpoint base sin SFT, es adecuado como punto de partida para experimentos de post-entrenamiento o ajuste en dominios concretos con presupuestos reducidos.
- Completado de texto en herramientas locales: con 160,7M de parámetros y pesos safetensors de 0,6 GB, puede ejecutarse íntegramente en una RTX 4090 o incluso en CPU en FP32, lo que facilita pruebas offline en estaciones de trabajo.
- Estudio de recuperación contextual: la ventana de 8.192 tokens y el cacheo de estado recurrente permiten analizar el comportamiento del modelo en tareas de binding y seguimiento de detalles a lo largo de promptyes largos.
- Docencia y experimentación en arquitecturas híbridas: el código de modelado y configuración son abiertos, por lo que el modelo sirve como material didáctico para entender cómo se implementan en PyTorch mecanismos recurrentes junto con atención.

## Benchmarks y rendimiento

Resultados zero-shot del checkpoint base (todas las filas, porcentajes de acierto):

| Tarea | Metrica | Items | Base correct (%) | SFTv5 correct (%) |
|---|---|--:|--:|--:|
| ARC-Easy | Normalized accuracy | 2.376 | 50,17 | 51,64 |
| ARC-Challenge | Normalized accuracy | 1.172 | 29,18 | 29,86 |
| WinoGrande | Accuracy | 1.267 | 50,75 | 50,75 |
| LAMBADA OpenAI | Exact final word | 5.153 | 38,13 | 36,70 |
| PIQA | Normalized accuracy | 1.838 | 66,00 | 66,43 |
| HellaSwag | Normalized accuracy | 10.042 | 39,29 | 39,42 |
| SciQ | Accuracy with supplied support | 1.000 | 84,40 | 85,00 |
| BoolQ | Yes/no accuracy | 3.270 | 61,83 | 61,53 |
| MMLU-cloze | Pooled accuracy, 57 subjects | 14.042 | 27,30 | 27,39 |
| **Media de nueve tareas** | Igual peso por tarea | **40.160** | **49,67** | **49,86** |

Protocolo alternativo con shot counts específicos (cinco tareas):

| Modelo | Exposición | ARC-Easy (5) | ARC-Challenge (5) | WinoGrande (5) | LAMBADA (0) | PIQA (0) |
|:--|--:|--:|--:|--:|--:|--:|
| Alloy-161M-Base-Preview | 11,85B targets | 60,35 | 28,75 | 50,75 | 38,13 | 66,00 |
| Alloy-161M-Preview (SFTv5) | 11,914B targets | 60,02 | 30,20 | 50,28 | (dato cortado en la card) | (dato cortado en la card) |

Los resultados SFTv5 pertenecen a una entrada distinta (Alloy-161M-Preview, sustituyendo el prefijo "Base"). No se han publicado resultados de HumanEval ni GSM8K en la información disponible.

## Requisitos de hardware

- VRAM estimada: el repo pesa 0,6 GB, lo que corresponde aproximadamente a FP32 para 160,7M de parámetros (~0,64 GB). En FP16/BF16 la huella de pesos ronda 0,32 GB; con cuantización de 8 bits o 4 bits (no documentada oficialmente) sería aún menor.
- GPU recomendadas: el autor ha verificado inferencia en NVIDIA GeForce RTX 4090 con PyTorch 2.12.1 y Transformers 4.57.6. Para entrenamiento o experimentos usa RTX PRO 6000 alquiladas y estación con RTX 4090 y RTX 3090.
- Cabe sobradamente en cualquier GPU de consumo con ≥4 GB de VRAM, incluso en CPU en FP32.
- Opciones de despliegue: `transformers` con `trust_remote_code=True` (código de inferencia incluido en el repo); el ejemplo selecciona CUDA y recurre a CPU. No se documenta soporte de vLLM, llama.cpp, Ollama ni TGI.
- Latencia y throughput: no disponibles. El autor advierte de que prompts largos pueden ser lentos en la implementación portable (por el cacheo de estado recurrente y convolucional).

## Comparativa con modelos similares

| Modelo | Params | Exposición | HellaSwag | PIQA | ARC-Easy | ARC-Challenge | Licencia |
|:--|--:|--:|--:|--:|--:|--:|:--|
| **Alloy-161M-Base-Preview** | 160,7M | **11,85B targets** | 39,29 | 66,00 | 50,17 | 29,18 | Apache 2.0 |
| SupraLabs Supra2-100M-Base | 100,7M | 30B | 35,98 | 65,40 | 47,81 | 24,83 | no disponible |
| Meta MobileLLM-125M | 124,6M | 1T | 38,9 | 65,3 | 43,9 | 27,1 | no disponible |
| Meta OPT-125M | 125M | 300B schedule | 31,1 | 62,0 | 41,3 | 25,2 | no disponible |
| Hugging Face SmolLM2-135M | 134,5M | 2T | 43,22 | 68,44 | 58,63 | 29,69 | no disponible |
| OpenCerebral Boris-2 | 144M | 200,04B | 50,26 | 72,91 | 59,81 | 32,00 | no disponible |
| SupraLabs Supra2.5-Ultra-Base | 148,9M | 150B | 41,96 | 69,10 | 53,70 | 27,22 | no disponible |
| Axiomic Labs GPT-X3-150M | 149M | ≈187,5B raw | 46,16 | 71,33 | 59,64 | 31,31 | no disponible |
| EleutherAI Pythia-160M | 162,3M | 299,89B | 29,9 | 62,0 | 40,0 | 25,3 | no disponible |

Las puntuaciones provienen de configuraciones de evaluación distintas; el propio autor indica que deben interpretarse con cautela. No se dispone de comparativa de contexto ni de licencia de modelos alternativos más allá de los datos de la card.

## Limitaciones y advertencias

- El autor advierte de que el modelo puede inventar hechos, perder el seguimiento de detalles anteriores y dar respuestas inconsistentes ante preguntas reformuladas.
- Es un checkpoint base sin ajuste supervisado: no tiene plantilla de chat y solo continúa texto plano.
- El contexto está limitado a 8.192 tokens totales (prompt + respuesta); los prompts largos pueden ser lentos por la implementación portable.
- Idioma único: inglés.
- Licencia Apache 2.0: permite uso comercial, pero el modelo se publica como checkpoint intermedio de investigación sin garantías de calidad.
- Requiere `trust_remote_code=True` en Transformers, lo que implica ejecutar código personalizado del repositorio; el autor recomienda revisar `configuration_alloy.py` y `modeling_alloy.py` y fijar una revisión concreta (`revision=`) al cargar un repo remoto.
- Los benchmarks comparados proceden de setups distintos y no son directamente comparables entre filas.
- No se documentan limitaciones de sesgo específicas, aunque al ser un modelo entrenado con presupuesto reducido puede heredar sesgos de sus datos de entrenamiento (composición no disponible).

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/Lantern-Field/Alloy-161M-Base-Preview
- Checkpoint con SFT (chat): https://huggingface.co/Lantern-Field/Alloy-161M-Preview
- Documento de evaluaciones del repositorio: ./EVALUATIONS.md (referencia interna de la model card)
- Paper de referencia arXiv 2205.01068: https://arxiv.org/pdf/2205.01068
- Modelos comparados: https://huggingface.co/SupraLabs/Supra2-100M-Base, https://huggingface.co/facebook/MobileLLM-125M, https://huggingface.co/HuggingFaceTB/SmolLM2-135M, https://huggingface.co/youssK/Boris-2, https://huggingface.co/SupraLabs/Supra2.5-Ultra-Base, https://huggingface.co/AxiomicLabs/GPT-X3-150M, https://huggingface.co/EleutherAI/pythia-160m
