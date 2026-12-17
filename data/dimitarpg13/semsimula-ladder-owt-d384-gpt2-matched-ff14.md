# dimitarpg13/semsimula-ladder-owt-d384-gpt2-matched-ff14

## Resumen

`semsimula-ladder-owt-d384-gpt2-matched-ff14` es un transformer de tipo GPT-2 desarrollado por el autor `dimitarpg13` como parte del "Semantic Simulation ladder", una línea de investigación sobre modelos de lenguaje conservativos (energy-based, con potencial escalar y formulación lagrangiana). El modelo actúa como control experimental: reproduce exactamente la anchura (384), profundidad (8 bloques) y recuento de parámetros (76.614.144) del modelo SR2-NP-L8, el mejor modelo de Semantic Simulation en ese presupuesto, para aislar el efecto de la arquitectura frente al de la escala.

Se entrenó sobre OpenWebText con un presupuesto fijo de 532.480.000 tokens (32.500 pasos × 32 × 512) y el mismo schedule que el resto de la escalera. La igualdad de parámetros se consiguió ensanchando las capas feed-forward a 14 veces la anchura (5.376 neuronas) y desatando los embeddings, en lugar de la relación 4× habitual en GPT-2. Es, por tanto, un control de parámetros y no un baseline ajustado.

Su relevancia es metodológica: con una perplexidad de validación de 44,07 supera a SR2-NP-L8 (49,27) en un 11,8 %, lo que sugiere que la ventaja del modelo conservativo observada antes del decaimiento del learning rate se invierte durante la fase de decay. El autor atribuye la diferencia a la mayor cantidad de ruido de gradiente almacenado por AdamW en las dos matrices feed-forward anchas.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer tipo GPT-2 (decoder-only), 8 bloques, anchura 384, feed-forward 5.376 (14× la anchura), embeddings desatados |
| Parametros totales | 76.614.144 |
| Parametros activos | No aplica (no es MoE) |
| Longitud de contexto | No disponible (evaluado con bloques de 512 tokens) |
| Tipos de cuantizacion | No disponible |
| Idiomas soportados | Ingles (en) |
| Licencia | CC-BY-4.0 |
| Formato de pesos | PyTorch (libreria pytorch; tamano del repo 0,3 GB) |

## Arquitectura y entrenamiento

El modelo es un transformer decoder-only de 8 bloques con dimensión de modelo 384, derivado de la arquitectura GPT-2. La peculiaridad de diseño es la relación feed-forward/anchura de 14× (5.376 neuronas intermedias) combinada con embeddings desatados, lo que permite igualar el recuento total de parámetros de SR2-NP-L8 (76,59 M) manteniendo la misma anchura y profundidad. Los parámetros entre el embedding y la cabeza de salida son 37,8 M frente a 38,0 M del modelo de referencia.

El entrenamiento utilizó exactamente 532.480.000 tokens de OpenWebText (dataset `Skylion007/openwebtext`), en 32.500 pasos con batch de 32 y secuencia de 512. El schedule de learning rate es el de la escalera, con un pico constante y un decaimiento que comienza en el paso 21.125. Se realizaron 65 evaluaciones y la norma global de gradiente no superó 0,74 en los pasos registrados. La ejecución completa se llevó a cabo en una única sesión de Colab sobre una A100 de 80 GB, con 3,9 horas a 0,43 s por paso.

El análisis del autor compara la ganancia del decaimiento (en nats de log-perplexidad) con la predicción teórica basada en la suma de raíces cuadradas de los segundos momentos de AdamW: este modelo almacena 2,2 veces el ruido de SR2-NP-L8 y drena 2,1 veces más, con una relación medida/predicha de 0,71, coherente con la banda de ~0,73 observada en modelos anteriores.

## Capacidades

- Generacion de texto en ingles con modelo de lenguaje autorregresivo.
- Modelado de lenguaje y evaluacion de perplexidad sobre OpenWebText.
- Razonamiento de corto alcance limitado por la ventana de 512 tokens usada en entrenamiento y evaluacion.
- No dispone de soporte documentado de tool calling ni function calling.
- No dispone de soporte documentado de agentes ni de razonamiento multi-paso.
- Capacidad multilingue limitada al ingles.
- No dispone de modo thinking, vision ni audio.
- Uso previsto como baseline de investigacion para estudios de ablacion de mecanismos y comparativas de arquitectura.

## Casos de uso

- **Ablacion de mecanismos en investigacion**: sirve como control de parámetros para comparar arquitecturas conservativas (Semantic Simulation) frente a transformers estándar con el mismo presupuesto de tokens y parámetros, aislando el efecto de la forma de la red.
- **Estudio del efecto del learning-rate decay**: permite reproducir el análisis de ganancia del decaimiento y validar la predicción teórica basada en los segundos momentos de AdamW, dado que el autor publica los checkpoints intermedios y las curvas de perplexidad.
- **Benchmark de referencia para modelos de ~76 M de parámetros**: útil como línea base en tareas de modelado de lenguaje en ingles cuando se necesita un transformer pequeño entrenado con un presupuesto de tokens conocido y trazable.
- **Investigacion sobre ruido de gradiente en optimizadores**: el modelo almacena 2,2 veces el ruido de SR2-NP-L8, lo que lo convierte en un caso de estudio para medir cómo la forma de las capas feed-forward afecta a la dinámica de AdamW.
- **Reproduccion de experimentos pre-registrados**: al formar parte de una escalera con protocolo pre-registrado y schedule fijo, permite replicar resultados de la coleccion Gen 3 en entornos academicos con recursos limitados (una sola A100).
- **Generacion de texto exploratoria en ingles**: puede usarse para generar continuaciones de texto en tareas de demostracion o prototipado, aunque su perplexidad de 44,07 lo sitúa por debajo de modelos de mayor escala.

## Benchmarks y rendimiento

Resultados declarados por el autor en la model card (no verificados):

| Modelo (OpenWebText, 0,53B tokens) | Parametros | PPL asentada | Diferencia frente a este modelo |
|---|---:|---:|---:|
| **Este modelo** (GPT-2, d=384, L=8, FF 5.376, desatado) | 76.614.144 | **44,07** | — |
| GPT-2 W2 (FF 1.536, atado, mismo schedule) | 33.691.776 | 48,37 | +9,8 % |
| GPT-2 con schedule coseno (modelo de W2 a pico 6e-4) | 33.691.776 | 49,81 | +13,0 % |
| SR2-NP-L8 (Semantic Simulation, núcleo conservativo, 8 capas, desatado) | 76.594.057 | 49,27 | +11,8 % |

La métrica "asentada" es la media de las evaluaciones en los pasos 31.500, 32.000 y 32.500 (44,35; 44,04; 43,83), con perplexidad de validación a bloque 512. El mejor valor y el final es 43,83 en el paso 32.500.

Evolución de la perplexidad de validación por paso (el decaimiento comienza en el paso 21.125):

| Paso | SR2-NP-L8 | W2 | Este modelo | SR2-NP-L8 frente a este modelo |
|---:|---:|---:|---:|---:|
| 5.000 | 94,44 | 88,16 | 88,83 | 1,063 |
| 10.000 | 70,30 | 74,30 | 72,01 | 0,976 |
| 15.000 | 63,50 | 70,94 | 67,50 | 0,941 |
| 20.000 | 58,76 | 67,94 | 64,93 | 0,905 |
| 24.000 | 57,21 | 64,33 | 60,73 | 0,942 |
| 26.000 | 52,92 | 60,10 | 55,76 | 0,949 |
| 28.000 | 51,05 | 54,93 | 50,39 | 1,013 |
| 30.000 | 49,34 | 50,67 | 46,29 | 1,066 |
| 32.500 | 49,19 | 48,14 | 43,83 | 1,122 |

Ganancia del decaimiento (nats de log-perplexidad):

| Modelo | PPL antes del decaimiento | PPL asentada | Ganancia (nats) |
|---|---:|---:|---:|
| SR2-NP-L8 | 59,21 | 49,27 | 0,184 |
| W2 | 68,01 | 48,37 | 0,341 |
| Este modelo (FF14) | 64,52 | 44,07 | 0,381 |

## Requisitos de hardware

- VRAM estimada para inferencia: el repo ocupa 0,3 GB en pesos PyTorch; en fp32 los 76,6 M de parámetros requieren aproximadamente 0,3 GB, y en fp16/bf16 alrededor de 0,15 GB, más el espacio de activaciones.
- GPU recomendadas: el autor entrenó con una A100 de 80 GB en una sesión de Colab (3,9 h a 0,43 s por paso), pero para inferencia el modelo cabe holgadamente en cualquier GPU consumer.
- Cabe en GPU consumer: sí, en tarjetas como RTX 3060, RTX 4090 o incluso GPUs integradas con suficiente memoria; el cuello de botella es el contexto, no los pesos.
- Opciones de despliegue: al publicarse en formato PyTorch con `library_name: pytorch`, el despliegue directo requiere cargar los pesos con PyTorch o `transformers` si la configuración es compatible con GPT-2; no se documenta compatibilidad con vLLM, llama.cpp, Ollama ni TGI, ni se ofrecen pesos GGUF.
- Latencia y throughput estimados: no disponibles. El único dato de rendimiento es el tiempo de entrenamiento (0,43 s por paso en A100 80 GB).

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | PPL OpenWebText (0,53B tokens) | Licencia | Disponibilidad |
|---|---:|---|---:|---|---|
| Este modelo (FF14) | 76,6 M | No disponible (evaluado a 512) | 44,07 | CC-BY-4.0 | Hugging Face |
| SR2-NP-L8 (Semantic Simulation) | 76,6 M | No disponible | 49,27 | No disponible en la informacion | Hugging Face |
| GPT-2 W2 (FF 1.536, atado) | 33,7 M | No disponible | 48,37 | No disponible en la informacion | Hugging Face |
| GPT-2 con schedule coseno | 33,7 M | No disponible | 49,81 | No disponible en la informacion | Hugging Face |

Los tres modelos comparables pertenecen a la misma escalera de investigacion del mismo autor y comparten presupuesto de tokens y schedule. No se dispone de comparativas con modelos externos de tamano similar en la informacion proporcionada.

## Limitaciones y advertencias

- Modelo de investigacion: no es un modelo ajustado para uso en produccion ni para tareas de instruccion; no se documenta fine-tuning con RLHF, DPO ni SFT.
- Solo ingles: el entrenamiento y las evaluaciones se limitan a OpenWebText en ingles.
- Ventana de contexto corta en la practica: las evaluaciones se realizan a bloque 512 y no se documenta soporte para contextos mayores.
- Riesgo de alucinacion y de texto incoherente: con 76,6 M de parametros y una perplexidad de 44,07, la calidad de generacion es propia de un modelo pequeno de investigacion.
- Sesgos conocidos: no se documentan analisis de sesgos; al entrenarse sobre OpenWebText hereda los sesgos del corpus web.
- Licencia CC-BY-4.0: permite uso comercial con atribucion, pero el modelo no esta pensado ni validado para aplicaciones comerciales.
- Baseline de parametros, no baseline ajustado: la relacion feed-forward/anchura de 14× se eligio para igualar el recuento de parametros de SR2-NP-L8, no por rendimiento optimo; los resultados no deben interpretarse como el mejor GPT-2 posible en ese presupuesto.
- Resultados no verificados: la model card marca la metrica de perplexidad como `verified: false`; los numeros proceden del autor.
- No se documentan formatos cuantizados ni compatibilidad con motores de inferencia optimizados, lo que limita su despliegue directo.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/dimitarpg13/semsimula-ladder-owt-d384-gpt2-matched-ff14
- Modelo de referencia SR2-NP-L8: https://huggingface.co/dimitarpg13/semsimula-ladder-live-owt-d384-l8-none-norc-nophi-sr2
- GPT-2 W2: https://huggingface.co/dimitarpg13/semsimula-ladder-owt-d384-gpt2-matched-w2
- GPT-2 con schedule coseno: https://huggingface.co/dimitarpg13/semsimula-ladder-owt-d384-l2-gpt2-matched
- Coleccion Gen 3: https://huggingface.co/collections/dimitarpg13/semantic-simulation-gen-3-cfc-baoab-live-gradients-6abf371ea3c83f127057020c
- Nota sobre decaimiento y ruido: https://github.com/dimitarpg13/semsimula-paper/blob/main/companion_notes/depth_ladder/SR2_L1_and_Decay_Noise.md
- Dataset OpenWebText: https://huggingface.co/datasets/Skylion007/openwebtext
