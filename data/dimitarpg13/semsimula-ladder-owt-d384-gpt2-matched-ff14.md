# dimitarpg13/semsimula-ladder-owt-d384-gpt2-matched-ff14

## Resumen

El modelo `semsimula-ladder-owt-d384-gpt2-matched-ff14` es un transformer tipo GPT-2 desarrollado por el investigador dimitarpg13 como parte de su estudio pre-registrado "Semantic Simulation ladder". No es un modelo destinado a produccion, sino un control cientifico: reproduce la anchura (384), profundidad (8 bloques) y recuento total de parametros (76.614.144) del modelo SR2-NP-L8, la mejor variante del autor basada en mecanica lagrangiana conservativa, para aislar el efecto de la arquitectura frente al de la escala.

El modelo se entrena sobre OpenWebText con un presupuesto fijo de 532.480.000 tokens (32.500 pasos x 32 x 512), siguiendo exactamente el mismo calendario de learning rate que el modelo conservativo de referencia. Para igualar el numero de parametros sin tocar la dimension semantica (384), el autor ensancha las capas feed-forward a 14 veces la anchura (5.376 neuronas) y desata los embeddings de la cabeza de salida, una forma muy alejada del ratio 4 habitual en GPT-2. Es, por tanto, un control de parametros, no un baseline ajustado.

Su relevancia es metodologica: permite atribuir las diferencias de perplejidad (44,07 frente a 49,27 del modelo conservativo) a la arquitectura y no al presupuesto de parametros o tokens. El autor documenta ademas un hallazgo interesante sobre el papel del decaimiento del learning rate en el resultado final.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer decoder-only tipo GPT-2 (d=384, L=8, FF=5.376, embeddings desatados) |
| Parametros totales | 76.614.144 |
| Parametros activos | no disponible (no es MoE) |
| Longitud de contexto | no disponible (entrenado con bloques de 512 tokens) |
| Tipos de cuantizacion | no disponible |
| Idiomas soportados | en (ingles) |
| Licencia | cc-by-4.0 |
| Formato de pesos | no disponible (libreria pytorch; repo de 0,3 GB) |

## Arquitectura y entrenamiento

Se trata de un transformer decoder-only con la topologia de GPT-2: 8 bloques, dimension de modelo 384, atencion multi-cabeza y capas feed-forward de 5.376 neuronas (14 veces la anchura, frente al factor 4 tipico). Los embeddings de entrada y la cabeza de salida estan desatados. El objetivo del diseno es igualar el recuento de parametros de SR2-NP-L8 (76.594.057) manteniendo fija la dimension semantica en 384, de modo que las diferencias observadas puedan atribuirse a la arquitectura y no a la capacidad.

El entrenamiento usa OpenWebText con un presupuesto exacto de 532.480.000 tokens durante 32.500 pasos con batches de 32 secuencias de 512 tokens. Se ejecuto en una unica sesion de Colab sobre una A100 de 80 GB, con 3,9 horas a 0,43 s por paso y 65 evaluaciones. El calendario de learning rate replica el del estudio: tasa pico constante y decaimiento a partir del paso 21.125. No se menciona RLHF, DPO ni ajuste por instrucciones; es un modelo de preentrenamiento puro. La innovacion destacable no esta en la arquitectura sino en el analisis: el autor mide la "ganancia de decaimiento" en nats y la relaciona con la suma de raices cuadradas de los segundos momentos de AdamW, mostrando que este modelo almacena 2,2 veces mas ruido de gradiente que SR2-NP-L8 y drena 2,1 veces mas.

## Capacidades

- Generacion de texto autoregresiva en ingles, con perplejidad de validacion de 44,07 sobre OpenWebText.
- Modelado de lenguaje a nivel de token con contexto de bloque de 512 tokens durante el entrenamiento.
- Capacidad de servir como referencia cientifica para estudios de ablacion de mecanismos y comparativas de arquitectura.
- No se documenta soporte de tool calling ni function calling.
- No se documenta soporte de agentes ni razonamiento multi-paso.
- Multilingue: solo ingles.
- No dispone de modo thinking, vision ni audio.

## Casos de uso

- Investigacion en arquitecturas eficientes: sirve como control de parametros para aislar el efecto de una arquitectura alternativa (por ejemplo, modelos conservativos o basados en energia) frente a un transformer estandar con el mismo presupuesto.
- Reproducibilidad de estudios pre-registrados: al fijar tokens, calendario y recuento de parametros, permite replicar exactamente las condiciones del ladder y verificar los resultados publicados.
- Analisis del learning rate decay: el modelo esta instrumentado para estudiar la ganancia de decaimiento y su relacion con el ruido de gradiente almacenado por AdamW, util para quienes investigan dinamica de optimizacion.
- Benchmark de perplejidad en OpenWebText: referencia rapida de PPL a 512 tokens para modelos de ~77M de parametros entrenados con 0,53B tokens.
- Docencia y divulgacion: ejemplo compacto (0,3 GB) de transformer GPT-2 modificado que cabe en recursos modestos y permite explicar el efecto del ancho de las capas feed-forward.
- Estudio de la trayectoria de profundidad: el autor mide si los bloques entrenados siguen flujos de vector field y si estos cambian suavemente entre bloques, lo que requiere exactamente este tipo de checkpoint.

## Benchmarks y rendimiento

| Modelo (OpenWebText, 0,53B tokens) | Parametros | PPL asentada |
|---|---:|---:|
| Este modelo (GPT-2, d=384, L=8, FF=5.376, desatado) | 76.614.144 | 44,07 |
| GPT-2 W2 (FF=1.536, atado, mismo calendario) | 33.691.776 | 48,37 |
| GPT-2 con calendario coseno (W2 a pico 6e-4) | 33.691.776 | 49,81 |
| SR2-NP-L8 (Semantic Simulation, nucleo conservativo, 8 capas, desatado) | 76.594.057 | 49,27 |

La PPL asentada es la media de las evaluaciones en los pasos 31.500, 32.000 y 32.500 (44,35; 44,04; 43,83), con mejor y final de 43,83 en el paso 32.500. El autor reporta que antes del decaimiento el modelo conservativo lidera entre un 7 y un 10 % desde el paso 15.000, y que el decaimiento invierte el orden. La ganancia de decaimiento medida es de 0,381 nats para este modelo, frente a 0,184 de SR2-NP-L8 y 0,341 de W2.

## Requisitos de hardware

- VRAM estimada para inferencia en fp32: aproximadamente 0,3 GB de pesos, mas activaciones y cache KV; cabe holgadamente en cualquier GPU consumer.
- VRAM estimada en fp16/bf16: en torno a 0,15 GB de pesos.
- GPU recomendadas: cualquier GPU con al menos 2-4 GB de VRAM; el entrenamiento se realizo en una A100 de 80 GB por comodidad de sesion, no por necesidad.
- Cabe en GPU consumer: si, incluidas GTX 1060, RTX 3060, RTX 4090 y similares.
- Opciones de despliegue: al ser un checkpoint PyTorch puro, requiere cargarlo con la clase correspondiente del codigo del autor; no se documenta compatibilidad con vLLM, llama.cpp, Ollama o TGI, y no se ofrecen pesos en GGUF.
- Latencia y throughput: no disponibles; el autor solo reporta 0,43 s por paso de entrenamiento en A100.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | PPL (OpenWebText) | Licencia | Disponibilidad |
|---|---:|---|---:|---|---|
| Este modelo (FF14) | 76,6M | 512 (entrenamiento) | 44,07 | cc-by-4.0 | Hugging Face |
| SR2-NP-L8 | 76,6M | 512 (entrenamiento) | 49,27 | no disponible en la informacion | Hugging Face |
| GPT-2 W2 matched | 33,7M | 512 (entrenamiento) | 48,37 | no disponible en la informacion | Hugging Face |
| GPT-2 small original (referencia) | 124M | 1.024 | no disponible | MIT (original) | Hugging Face |

La comparacion relevante es interna al estudio del autor: mismos tokens, mismo calendario y practicamente el mismo recuento de parametros, con diferencias atribuibles a la forma de la red y al mecanismo. Frente a GPT-2 small original no hay comparacion directa en la informacion disponible, ya que el presupuesto de tokens y el contexto difieren.

## Limitaciones y advertencias

- Modelo de investigacion: no esta ajustado por instrucciones ni alineado, por lo que no debe usarse como asistente conversacional.
- Solo ingles; no se documenta soporte multilingue.
- Contexto de entrenamiento limitado a bloques de 512 tokens; no se especifica capacidad de extrapolacion.
- Riesgo de alucinacion y de generar contenido sesgado o toxico heredado de OpenWebText, sin filtrado ni mitigacion documentada.
- La licencia cc-by-4.0 permite uso comercial con atribucion, pero el modelo no esta pensado para produccion.
- El checkpoint es un control de parametros con una forma de feed-forward atipica (14x la anchura); no es un baseline ajustado ni representa el mejor rendimiento alcanzable con esa cantidad de parametros.
- No se ofrecen pesos cuantizados ni integracion con runtimes de inferencia estandar, lo que anade friccion para desplegarlo.
- Los resultados de benchmarks no estan verificados (`verified: false`) y proceden exclusivamente del autor.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/dimitarpg13/semsimula-ladder-owt-d384-gpt2-matched-ff14
- Modelo de referencia SR2-NP-L8: https://huggingface.co/dimitarpg13/semsimula-ladder-live-owt-d384-l8-none-norc-nophi-sr2
- GPT-2 W2 matched: https://huggingface.co/dimitarpg13/semsimula-ladder-owt-d384-gpt2-matched-w2
- GPT-2 con calendario coseno: https://huggingface.co/dimitarpg13/semsimula-ladder-owt-d384-l2-gpt2-matched
- Coleccion Gen 3: https://huggingface.co/collections/dimitarpg13/semantic-simulation-gen-3-cfc-baoab-live-gradients-6abf371ea3c83f127057020c
- Nota sobre decaimiento y ruido: https://github.com/dimitarpg13/semsimula-paper/blob/main/companion_notes/depth_ladder/SR2_L1_and_Decay_Noise.md
- Dataset OpenWebText: https://huggingface.co/datasets/Skylion007/openwebtext
