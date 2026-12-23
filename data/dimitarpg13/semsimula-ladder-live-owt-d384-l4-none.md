# dimitarpg13/semsimula-ladder-live-owt-d384-l4-none

## Resumen

`semsimula-ladder-live-owt-d384-l4-none` es un modelo de lenguaje de investigación de 76,8 millones de parámetros desarrollado por el usuario de Hugging Face `dimitarpg13`, perteneciente a la familia "semsimula" / Fock-PARFLM. No es un transformer: se trata de un modelo de lenguaje conservativo basado en mecánica lagrangiana y potenciales escalares, con integración tipo BAOAB y geometría riemanniana (métrica de Jacobi), sin bloque de atención. El modelo se entrena sobre OpenWebText y su objetivo declarado es estudiar, de forma pre-registrada, si una arquitectura de este tipo puede igualar a un GPT-2 emparejado en presupuesto de tokens.

Esta variante concreta es la "Generación 3" del brazo sin campo de intercambio ("no-exchange") con profundidad L=4 y gradientes vivos en todos los caminos aplicables. La diferencia clave respecto a su gemelo de Generación 2 es que el gradiente de la pérdida ahora llega a tokens anteriores a través de Vφ (como fuentes de pares) y de ξ (canales de contexto), lo que reduce la perplejidad de validación de 71,75 a 50,10 en el mismo presupuesto de 532,48 millones de tokens.

Su relevancia es fundamentalmente de investigación: sirve como evidencia empírica sobre mecanismos alternativos a la atención y sobre el efecto de la convención de gradientes en modelos de energía. No está pensado como modelo de producción.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Fock-PARFLM no-transformer, modelo de lenguaje conservativo basado en potencial escalar y mecánica lagrangiana, sin bloque de atención; integrador BAOAB, métrica de Jacobi, potencial gaussiano anisotrópico, registros virtuales y canal inverso |
| Parametros totales | 76,8 M |
| Parametros activos | No aplica (no es MoE) |
| Longitud de contexto | No disponible de forma explícita; las evaluaciones se realizan con bloque de 512 tokens |
| Tipos de cuantizacion | No disponible |
| Idiomas soportados | Inglés (`en`) |
| Licencia | CC-BY-4.0 |
| Formato de pesos | Pesos PyTorch (`pytorch`), repositorio de 0,6 GB |

## Arquitectura y entrenamiento

El modelo pertenece a la línea Fock-PARFLM: un modelo de lenguaje conservativo en el que la fuerza sobre cada token se define como el gradiente de un potencial escalar Vθ(ξ, h) + Vφ en las coordenadas del propio token, con el contexto fijo, más la fuerza registro-a-token del canal inverso. No hay bloque de atención; el mecanismo de interacción entre tokens se articula mediante espacio de Fock, registros virtuales y un potencial gaussiano anisotrópico, con dinámica integrada mediante BAOAB y métrica de Jacobi. El modelo tiene profundidad L=4 y dimensión d=384 según el identificador.

El entrenamiento se realizó sobre OpenWebText con un presupuesto exacto de 532.480.000 tokens (32.500 pasos × 32 × 512), idéntico al de todos los brazos de Generación 2 y al GPT-2 emparejado de la comparativa. La innovación de esta Generación 3 es la convención de gradientes "viva" (`vphi_grad_path='live'`, `xi_grad_path='live'`): tanto las fuentes de Vφ como la entrada de contexto ξ son tensores vivos, de modo que el gradiente de la pérdida alcanza tokens anteriores. El modelo se entrenó en dos sesiones de Colab, reanudando desde el checkpoint del paso 27.000 con estado del optimizador; el registro de salud del entrenamiento indica 0 watchdog, 0 picos y un 0,5 % de clip-hit (3 de 650 pasos registrados, norma máxima 1,96).

## Capacidades

- Generación de texto autoregresiva en inglés, con evaluación mediante perplejidad sobre OpenWebText.
- Modelado de lenguaje a nivel de token con ventana de bloque de 512 tokens en las evaluaciones.
- Mecanismo de contexto no basado en atención: interacción entre tokens vía potencial escalar, canales ξ y registros virtuales.
- Capacidad de ablación controlada: el repositorio forma parte de un estudio escalera ("ladder study") con brazos comparables (con/sin campo de intercambio, con/sin canal inverso, con/sin `attention_potential`).
- No se declara soporte de tool calling, function calling, agentes, razonamiento multi-paso, visión, audio ni modo de pensamiento.
- Multilingüismo: no disponible; solo inglés declarado.

## Casos de uso

- Investigación en arquitecturas alternativas a la atención: el modelo permite comparar, con presupuesto de tokens y corpus idénticos, el rendimiento de un mecanismo conservativo frente a un GPT-2 emparejado, aislando el efecto de la profundidad y de la convención de gradientes.
- Estudios de ablación reproducibles: al compartir tokenizador, corpus y lotes de validación con el resto de brazos de la escalera, sirve para medir el impacto de variables concretas (L=2 frente a L=4, gradientes vivos frente a fuentes desacopladas) sin confundir efectos de presupuesto.
- Validación de modelos de energía y potenciales escalares en NLP: útil para comprobar si la formulación lagrangiana con integrador BAOAB y métrica de Jacobi es entrenable a escala de decenas de millones de parámetros.
- Docencia y divulgación técnica: como ejemplo trabajado de modelo no-transformer con gradientes personalizados y pre-registro de hipótesis (punto 57, banda 52–63).
- Línea base para experimentos de profundidad: el resultado de que L=4 con gradientes vivos supera a todos los modelos L=2 del programa lo convierte en referencia para estudiar inversiones de profundidad.
- Generación de texto exploratoria en inglés sobre dominios cercanos a OpenWebText (texto web general), siempre en contexto de laboratorio y no de producción.

## Benchmarks y rendimiento

Datos declarados por el autor en el `model-index` de la model card (no verificados):

| Modelo | PPL asentada (OpenWebText, bloque 512) | Diferencia frente a este modelo | Ratio vs GPT-2 | Parámetros |
|---|---:|---:|---:|---:|
| **semsimula-ladder-live-owt-d384-l4-none (este modelo, L=4)** | **50,10** | — | **1,006×** | 76,8 M |
| no-exchange, Fock activo, gradientes vivos (Gen 3, L=2) | 53,12 | −5,7 % | 1,066× | 76,8 M |
| attention_potential, todo vivo (Gen 3, L=2) | 54,21 | −7,6 % | 1,088× | 77,4 M |
| attention_potential con routing endurecido (Gen 3, L=2) | 52,90 | −5,3 % | 1,062× | 77,4 M |
| conservative-only, gradientes vivos (Gen 3, L=2) | 57,76 | −13,3 % | 1,160× | 76,6 M |
| attention_potential, campo de intercambio vivo (Gen 2 probe, L=2) | 61,11 | −18,0 % | 1,227× | 77,4 M |
| brazo attention (Gen 2, L=2) | 63,51 | −21,1 % | 1,275× | 77,4 M |
| brazo no-exchange (Gen 2, L=2) | 66,98 | −25,2 % | 1,345× | 76,8 M |
| run 4, mismo modelo con fuentes desacopladas (Gen 2, L=4) | 71,75 | −30,2 % | 1,440× | 76,8 M |
| brazo gpt2-matched (L=8) | 49,81 | +0,6 % | 1,000× | 33,7 M |

Notas del autor:
- La PPL "asentada" es la media de las tres últimas evaluaciones (50,05; 50,77; 49,48); el mejor valor y el final fueron 49,48 en el paso 32.500, y el entrenamiento seguía mejorando al terminar.
- Mejora del 30,2 % respecto a su gemelo de Generación 2 solo por la convención de gradientes, y del 13,3 % respecto al modelo Gen 3 con L=2.
- Paridad con el GPT-2 emparejado en tokens dentro del ruido de evaluación: la diferencia es de 0,29 PPL frente a un rebote entre evaluaciones de 1–3 PPL. El recuento de parámetros no está emparejado (2,3×; unos 19 M de la diferencia corresponden a la cabeza de salida no atada), la línea base no está ajustada y es el doble de profunda (L=8), y es una sola semilla. No se ha ejecutado una línea base con parámetros emparejados.
- La inversión de profundidad desaparece: con fuentes desacopladas, L=4 (71,75) era peor que L=2 (66,98); con gradientes vivos, este L=4 queda por debajo de todos los modelos L=2 del programa.
- En el paso 3.000: 119,77 frente a 138,94 de run 4 (−13,8 %), dentro de la banda pre-registrada 112–135.
- Pre-registro: punto 57, banda 52–63, congelado en el paso 3.000 antes de la extensión; el resultado real (50,10) falló por el lado bueno. Las predicciones de quedar por debajo de run 4 y por debajo del modelo Gen 3 L=2 (57,76) se cumplieron.
- Profundidad con mecanismo y convención emparejados: el modelo Fock-PARFLM vivo con L=2 asentó 53,12, por lo que este modelo es un 5,7 % mejor con L=4, a 1,9× el coste por paso (3,12 frente a 1,64 s/paso).

## Requisitos de hardware

- VRAM estimada para inferencia: no disponible de forma explícita. Con 76,8 M de parámetros en precisión completa (fp32) los pesos ocupan aproximadamente 0,31 GB; en fp16/bf16 unos 0,15 GB, más el estado de activaciones y el coste del integrador BAOAB (varios pasos por token generado).
- GPU recomendadas: no disponible. El autor entrenó en dos sesiones de Colab, lo que sugiere GPU de gama consumer o de Colab (T4 o similar), aunque no se especifica el modelo exacto.
- Cabe en GPU consumer: sí, por tamaño de pesos; la viabilidad depende del coste por paso del integrador, no del tamaño del modelo.
- Opciones de despliegue: no disponible. La model card no documenta integración con vLLM, llama.cpp, Ollama ni TGI; al ser un modelo no-transformer con código propio (`model_parf_multixi.py`), el despliegue requiere el código del autor.
- Latencia y throughput: no disponible de forma directa; el autor reporta 3,12 s/paso de entrenamiento para L=4 frente a 1,64 s/paso para L=2.

## Comparativa con modelos similares

| Modelo | Parámetros | Contexto | PPL OpenWebText (bloque 512) | Licencia | Disponibilidad |
|---|---:|---|---:|---|---|
| semsimula-ladder-live-owt-d384-l4-none (este) | 76,8 M | bloque 512 en evaluación | 50,10 | CC-BY-4.0 | Hugging Face |
| semsimula-ladder-live-owt-d384-l2-none (Gen 3, L=2) | 76,8 M | bloque 512 en evaluación | 53,12 | CC-BY-4.0 | Hugging Face |
| semsimula-ladder-owt-d384-l2-gpt2-matched (L=8) | 33,7 M | bloque 512 en evaluación | 49,81 | no disponible | Hugging Face |
| GPT-2 (referencia externa, no emparejada en parámetros) | 124 M (estándar) | 1.024 tokens | no disponible en la información proporcionada | MIT (según el modelo original) | Hugging Face |

La comparativa relevante es interna al programa: este modelo es el mejor brazo Fock-PARFLM con L=4 publicado hasta la fecha y queda a 0,29 PPL del GPT-2 emparejado en tokens, aunque con 2,3× más parámetros y una línea base sin ajustar.

## Limitaciones y advertencias

- Es un modelo de investigación, no un modelo de producción: no hay documentación de despliegue, cuantización ni integración con servidores de inferencia estándar.
- Solo inglés; no hay soporte multilingüe declarado.
- Contexto limitado: las evaluaciones usan bloques de 512 tokens y no se documenta una ventana mayor.
- Riesgo de alucinación: no evaluado en la información disponible; al ser un modelo de 76,8 M entrenado con 532 M de tokens, su calidad de generación libre es limitada.
- Comparativa no concluyente: el resultado de paridad con GPT-2 se basa en una sola semilla, una línea base no ajustada, profundidad distinta (L=8 frente a L=4) y parámetros no emparejados; el propio autor indica que no se ha ejecutado una línea base con parámetros emparejados.
- Métrica no verificada: la perplejidad de 50,1 está marcada como `verified: false` en el `model-index`.
- Licencia CC-BY-4.0: permite uso comercial con atribución, pero no hay garantías ni soporte asociados.
- Dependencia de código propio: el modelo requiere el código del autor (`model_parf_multixi.py`) y no es compatible con pipelines estándar de transformers.
- Sesgos: no documentados; el corpus OpenWebText hereda los sesgos del texto web en inglés.
- Coste computacional por paso superior al de un transformer de tamaño comparable (1,9× frente a L=2, según el autor).

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/dimitarpg13/semsimula-ladder-live-owt-d384-l4-none
- Colección Gen 3 (live gradients): https://huggingface.co/collections/dimitarpg13/semantic-simulation-gen-3-cfc-baoab-live-gradients-6abf371ea3c83f127057020c
- Brazo L=2 no-exchange, Gen 3: https://huggingface.co/dimitarpg13/semsimula-ladder-live-owt-d384-l2-none
- Brazo attention_potential, Gen 3, L=2: https://huggingface.co/dimitarpg13/semsimula-ladder-live-owt-d384-l2-attention-potential
- Brazo attention_potential con routing endurecido, Gen 3, L=2: https://huggingface.co/dimitarpg13/semsimula-ladder-live-owt-d384-l2-attention-potential-rfqk
- Brazo conservative-only, Gen 3, L=2: https://huggingface.co/dimitarpg13/semsimula-ladder-live-owt-d384-l2-none-norc
- Brazo attention_potential con campo de intercambio vivo, Gen 2 probe, L=2: https://huggingface.co/dimitarpg13/semsimula-ladder-owt-d384-l2-attention-potential-rglive
- Brazo attention, Gen 2, L=2: https://huggingface.co/dimitarpg13/semsimula-ladder-owt-d384-l2-attention
- Brazo no-exchange, Gen 2, L=2: https://huggingface.co/dimitarpg13/semsimula-ladder-owt-d384-l2-none
- Brazo gpt2-matched, L=8: https://huggingface.co/dimitarpg13/semsimula-ladder-owt-d384-l2-gpt2-matched
- Dataset OpenWebText: https://huggingface.co/datasets/Skylion007/openwebtext
