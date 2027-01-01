# dimitarpg13/semsimula-ladder-live-owt-d384-l2-none-norc-xinc-sr2

## Resumen

`semsimula-ladder-live-owt-d384-l2-none-norc-xinc-sr2` (SR2-NC) es un modelo de lenguaje de investigación de 76,4 millones de parámetros desarrollado por el usuario dimitarpg13 dentro del proyecto semsimula, una línea de trabajo que explora modelos de lenguaje conservativos basados en mecánica lagrangiana y potenciales escalares en lugar de la arquitectura transformer. El modelo es un estudio de ablación con diseño preregistrado ("ladder study") en el que se sustituye el término de contenido de los canales de contexto por medias móviles con decaimiento aprendido, manteniendo únicamente una fuerza de par enrutada sobre 16 tokens anteriores.

Entrenado sobre OpenWebText con el mismo presupuesto de tokens, semilla y planificación que su gemelo SR2, el modelo alcanza una perplejidad de validación de 75,54 en bloques de 512 tokens, un 29,5 % peor que SR2 (58,32) y un 51,7 % peor que una referencia transformer GPT-2 emparejada (49,81). Su relevancia es puramente científica: sirve como evidencia experimental de que el término de contenido en los canales de contexto aporta una ganancia sustancial (0,259 nats por token) que la fuerza de par enrutada no consigue compensar.

El modelo no está pensado para uso en producción, sino como artefacto reproducible de investigación sobre arquitecturas no transformer, modelos basados en energía y geometría riemanniana aplicada al modelado de lenguaje.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | No transformer; modelo conservativo basado en potencial escalar lagrangiano (ParFLM), con canales de contexto de media móvil, sin bloque de atención |
| Parametros totales | 76.387.790 |
| Parametros activos | no disponible (no es MoE) |
| Longitud de contexto | no disponible (evaluado con bloques de 512 tokens) |
| Tipos de cuantizacion | no disponible |
| Idiomas soportados | Ingles (en) |
| Licencia | cc-by-4.0 |
| Formato de pesos | no disponible (libreria pytorch, tamano del repo 0,3 GB) |

## Arquitectura y entrenamiento

El modelo sigue el paradigma semsimula "conservative language model": en lugar de un transformer con atención, emplea un sistema dinámico derivado de mecánica lagrangiana con un potencial escalar (potencial gaussiano anisotrópico), integrado numéricamente con un esquema BAOAB, y con el modelo completo tratado como un campo conservativo ("fully-conservative"). Los tags indican uso de geometría riemanniana, geodésicas de Riemann y métrica de Jacobi, así como de espacio de Fock con 32 registros y un máximo de 16 tokens anteriores para la fuerza de par enrutada mediante un router con cabeza de puntuación.

La innovación concreta de esta variante (SR2-NC) es la eliminación del término de contenido en los cinco canales de contexto: en SR2 cada canal pondera un token anterior según su distancia hacia atrás y según una coincidencia aprendida entre su estado y el actual; aquí la ponderación depende únicamente de la distancia, convirtiendo cada canal en una media móvil con decaimiento entrenado. La única lectura por contenido que se conserva es la fuerza de par enrutada. Se entrenó con los mismos datos (OpenWebText), planificación, lotes y semilla que SR2, con presupuesto de tokens emparejado ("matched-token-budget") y gradientes en vivo ("live-gradients"). No se mencionan datos sobre RLHF, DPO u otras fases de alineamiento.

## Capacidades

- Generación de texto autoregresiva en inglés, orientada a investigación sobre modelado de lenguaje.
- Lectura de contexto por distancia mediante canales de media móvil con decaimiento aprendido.
- Enrutamiento de un subconjunto de 16 tokens anteriores mediante una fuerza de par con mezcla aditiva multi-canal (xi) y ruido SR2.
- Capacidad de recuerdo a distancia ("recall"): el router acierta el token anterior correcto aproximadamente el doble de a menudo que en SR2.
- Soporte de tool calling / function calling: no disponible.
- Soporte de agentes y razonamiento multi-paso: no disponible.
- Capacidades multilingües: limitadas al inglés.
- Capacidades especiales: modo de pensamiento (etiquetas think), visión y audio: no disponibles. El autor informa de que el modelo no puede copiar en absoluto una secuencia aleatoria repetida, y que su segunda capa aporta muy poco (eliminar la segunda capa solo empeora 0,025 nats frente a 0,735 en SR2).

## Casos de uso

- Reproducción de estudios de ablación sobre términos de contenido en canales de contexto: el modelo está preregistrado y comparte datos, planificación y semilla con SR2, lo que permite aislar el efecto de la ausencia del término de contenido (29,5 % de perplejidad adicional, 0,259 nats por token).
- Investigación en modelos basados en energía y mecánica lagrangiana: sirve como implementación de referencia de un modelo de lenguaje conservativo con potencial gaussiano anisotrópico e integrador BAOAB, útil para estudiar estabilidad y convergencia de arquitecturas físicas.
- Base para experimentos comparativos con transformadores emparejados: el autor compara directamente con un GPT-2 emparejado de 8 capas (49,81 de perplejidad), de modo que este modelo es el punto de partida para líneas de investigación sobre atención conservativa o lectura por registros de Fock.
- Estudio de mecanismos de memoria a largo plazo en secuencias: al aislar la lectura por distancia (medias móviles) frente a la lectura por contenido (fuerza de par enrutada), es adecuado para medir cuánta capacidad predictiva aporta cada mecanismo en un presupuesto de tokens equivalente.
- Validación de esquemas de enrutamiento disperso: el router de 16 tokens anteriores y su variante de 64 (SR2-NC-PFK64) permiten estudiar cómo cambia el acierto del router frente a la utilidad por selección sin reentrenar el resto de la arquitectura.
- Docencia y divulgación técnica sobre alternativas a la atención: al tratarse de un modelo pequeño (76,4 M de parámetros, 0,3 GB de repo) y con código PyTorch, facilita explicar de forma tangible las diferencias entre modelos conservativos y transformers.

## Benchmarks y rendimiento

Resultados declarados por el autor del modelo (verificados: no).

| Metrica | Valor |
|---|---|
| Perplejidad de validacion en OpenWebText (bloque 512, media de las tres ultimas evaluaciones de 500 pasos, paso 31.500-32.500) | 75,54 |
| Perplejidad por token equivalente | 0,259 nats por token por encima de SR2 |

Comparativa de perplejidad declarada en la model card:

| Modelo | Canales de contexto | Fuerza de par | Parametros | PPL estable | Diferencia respecto a este modelo |
|---|---|---|---:|---:|---:|
| **this model (SR2-NC)** | medias moviles, sin termino de contenido | enrutada: 16 tokens anteriores | 76.387.790 | **75,54** | - |
| SR2 | con termino de contenido | enrutada: 16 tokens anteriores | 76.572.110 | 58,32 | +29,5 % |
| SR2-NP | con termino de contenido | ninguna | 76.434.307 | 58,51 | +29,1 % |
| SR2-L1 (una capa) | con termino de contenido | enrutada: 16 tokens anteriores | 76.545.484 | 69,15 | +9,2 % |
| gpt2-matched (transformer, L = 8) | - | - | no disponible | 49,81 | +51,7 % |

Otros datos declarados por el autor: la variante con router de 64 tokens (SR2-NC-PFK64) se detuvo en el paso 15.000, un 2,27 % por detrás de este modelo; la variante con campo de intercambio (atención conservativa) en lugar de la fuerza de par (SR2-NP-NC-XF) se sitúa en 58,78, un 22,2 % por debajo de este modelo; la variante con lectura de los 32 registros de Fock (SR2-NP-NC-RC) llega a 64,06, un 15,2 % por debajo.

## Requisitos de hardware

- VRAM estimada para inferencia: no disponible en la información proporcionada. Con 76,4 millones de parámetros, en precisión completa (fp32) el modelo rondaría unos 0,3 GB de pesos, y en fp16/bf16 unos 0,15 GB, aunque estos cálculos no los publica el autor.
- GPU recomendadas: no disponible.
- Compatibilidad con GPU de consumo: no disponible de forma explícita; por tamaño, el modelo debería caber en cualquier GPU de consumo con 4 GB o más, pero no hay confirmación de los requisitos del entorno de ejecución.
- Opciones de despliegue: no disponible. La model card declara únicamente `library_name: pytorch` y no menciona soporte para vLLM, llama.cpp, Ollama o TGI; al ser una arquitectura no transformer es poco probable que esos motores lo soporten sin adaptaciones.
- Latencia y throughput estimados: no disponible.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Perplejidad (OpenWebText, bloque 512) | Licencia | Disponibilidad |
|---|---:|---|---:|---|---|
| **SR2-NC (este modelo)** | 76.387.790 | no disponible | 75,54 | cc-by-4.0 | Hugging Face |
| SR2 | 76.572.110 | no disponible | 58,32 | no disponible | Hugging Face |
| SR2-NP | 76.434.307 | no disponible | 58,51 | no disponible | Hugging Face |
| gpt2-matched (transformer, L = 8) | no disponible | no disponible | 49,81 | no disponible | Hugging Face |
| SR2-NP-NC-XF | no disponible | no disponible | 58,78 | no disponible | Hugging Face |
| SR2-NP-NC-RC | no disponible | no disponible | 64,06 | no disponible | Hugging Face |

Todos los modelos comparables pertenecen al mismo proyecto semsimula y comparten receta de entrenamiento. El transformer emparejado de 8 capas se queda 51,7 % por debajo en perplejidad, lo que sitúa a SR2-NC como el modelo con peor resultado de la familia dentro de las variantes con dos capas.

## Limitaciones y advertencias

- Un único seed: el autor advierte explícitamente de que todos los resultados provienen de una sola semilla, por lo que no hay estimación de varianza.
- Hipótesis complementaria no medida: el gemelo sin fuerza de par (SR2-NP-NP-NC) no se ha ejecutado, de modo que no se puede descomponer cuánto aporta el término de contenido y cuánto la fuerza de par por separado.
- Rendimiento inferior a la referencia transformer: la perplejidad es un 51,7 % peor que el GPT-2 emparejado, por lo que no es aconsejable su uso fuera de experimentos controlados.
- Sin capacidad de copia literal: el modelo no puede copiar una secuencia aleatoria repetida, lo que lo hace inadecuado para tareas que requieran reproducción exacta de entradas.
- Segunda capa casi inactiva: eliminar la segunda capa solo supone 0,025 nats de pérdida, lo que indica que el modelo está infrautilizado en profundidad.
- Sesgos conocidos: no disponibles. No se ha documentado análisis de sesgos ni de toxicidad.
- Riesgo de alucinación: alto en términos esperables para un modelo de 76 M de parámetros entrenado solo en OpenWebText, sin alineamiento documentado.
- Idioma: entrenado únicamente en inglés; el soporte de otros idiomas no está documentado.
- Licencia: CC-BY 4.0 permite uso comercial con atribución, pero no se ha validado el comportamiento en producción ni se documentan las condiciones de reentrenamiento o derivados.
- Entorno de ejecución: al ser una arquitectura no transformer con dependencias específicas (integrador BAOAB, potencial escalar, registros de Fock), el despliegue exigiría código propio y no es compatible con los motores estándar de inferencia.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/dimitarpg13/semsimula-ladder-live-owt-d384-l2-none-norc-xinc-sr2
- SR2 (modelo gemelo con término de contenido): https://huggingface.co/dimitarpg13/semsimula-ladder-live-owt-d384-l2-none-norc-sr2
- SR2-NP (sin fuerza de par): https://huggingface.co/dimitarpg13/semsimula-ladder-live-owt-d384-l2-none-norc-nophi-sr2
- SR2-L1 (una capa): https://huggingface.co/dimitarpg13/semsimula-ladder-live-owt-d384-l1-none-norc-sr2
- GPT-2 emparejado: https://huggingface.co/dimitarpg13/semsimula-ladder-owt-d384-l2-gpt2-matched
- SR2-NC-PFK64 (router de 64 tokens): https://huggingface.co/dimitarpg13/semsimula-ladder-live-owt-d384-l2-none-norc-xinc-topk64-sr2
- SR2-NP-NC-XF (campo de intercambio / atención conservativa): https://huggingface.co/dimitarpg13/semsimula-ladder-live-owt-d384-l2-attention-potential-rfqk-norc-nophi-xinc-sr2
- SR2-NP-NC-RC (lectura de registros de Fock): https://huggingface.co/dimitarpg13/semsimula-ladder-live-owt-d384-l2-none-nophi-xinc-sr2
- Colección del proyecto: https://huggingface.co/collections/dimitarpg13/semantic-simulation-gen-3-channels-without-content-term-6b333f885bd22c6b4909f619
- Dataset OpenWebText: https://huggingface.co/datasets/Skylion007/openwebtext
