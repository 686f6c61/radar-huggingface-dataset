# dimitarpg13/semsimula-ladder-live-code-d384-l2-none-norc-pm2-pmx16-sr2-fob-vfmix

## Resumen
`semsimula-ladder-live-code-d384-l2-none-norc-pm2-pmx16-sr2-fob-vfmix` es un modelo de lenguaje de investigación desarrollado por dimitarpg13 dentro del proyecto semsimula, una línea de trabajo sobre "conservative language models" de inspiración física (potencial escalar, mecánica lagrangiana, modelos basados en energía). No es un transformer: carece de bloque de atención y sustituye el mecanismo habitual por una formulación de primer orden con integración BAOAB y geometría riemanniana (geodésicas con métrica de Jacobi).

El modelo se entrena sobre código Python (dataset CodeParrot clean) y pertenece a la generación 3 del estudio "ladder", un experimento pre-registrado de ablación de mecanismos. En concreto evalúa la variante "router-free mixture pair force": en lugar de un score head con routing top-16 sobre tokens anteriores, usa una mezcla de tres términos gaussianos sobre todos los tokens previos, calculada mediante 256 características aleatorias de Fourier en tiempo lineal.

Su relevancia es experimental más que práctica: sirve para medir si una fuerza de pares sin router puede igualar a la versión con routing en un presupuesto de tokens fijado (315.392.000 tokens). El resultado declarado es una perplejidad de validación de 5,692, un 1,3 % por detrás de la variante con routing y un 0,24 % por detrás de la variante sin fuerza de pares.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | No transformer, sin bloque de atencion; modelo conservativo de primer orden con potencial escalar, fuerza de pares en mezcla de tres gaussianas sobre todos los tokens previos, random Fourier features (256), pozos de modo Poisson, integracion BAOAB, geometria riemanniana (metricas de Jacobi) |
| Parametros totales | 76.586.366 |
| Parametros activos | no disponible (no es MoE) |
| Longitud de contexto | no disponible (entrenado con bloques de 512 tokens) |
| Tipos de cuantizacion | no disponible |
| Idiomas soportados | en |
| Licencia | cc-by-4.0 |
| Formato de pesos | pesos PyTorch (libreria pytorch); repo de 0,3 GB |

## Arquitectura y entrenamiento
La arquitectura es explícitamente no-transformer y sin bloque de atención. El núcleo es un modelo de lenguaje conservativo de primer orden ("FO", first-order) con un potencial escalar y una fuerza de pares que actúa entre tokens. En esta variante, la fuerza de pares se implementa como una mezcla de tres términos gaussianos aplicada sobre todos los tokens anteriores, cada uno evaluado mediante 256 características aleatorias de Fourier fijas, lo que da coste lineal en la longitud de secuencia. Se elimina así el score network y el routing top-16 de la variante "routed", aunque la cabeza de score y la red de distancias de las cabezas permanecen en el modelo sin usarse. El modelo incorpora 13.480 parámetros más que la variante con routing: la proyección de distancia de la mezcla (32 × 384), una matriz de 17 × 17 por cabeza y los 36 parámetros de anchos de banda y pesos de los términos.

El entrenamiento usa exactamente 315.392.000 tokens (19.250 pasos × 32 × 512) sobre CodeParrot clean (Python), con el schedule WSD del estudio durante 16.250 pasos y 3.000 pasos adicionales a la tasa de aprendizaje mínima, en una sola sesión de 4,4 horas en una A100 de 80 GB de Colab. Parte del paso 0 con semilla 0 sobre los mismos batches que la variante con routing, de modo que las evaluaciones están emparejadas en cada paso. No se menciona RLHF ni DPO. La norma del gradiente superó 1,0 en 63 de 385 pasos registrados, 59 de ellos en los primeros 5.000 pasos.

## Capacidades
- Generación de texto en inglés, orientada específicamente a código Python.
- Modelado de lenguaje autorregresivo con perplejidad de validación de 5,692 en bloques de 512 tokens.
- Investigación de mecanismos: ablación controlada de la fuerza de pares (mezcla frente a routing frente a ausencia de fuerza).
- Capacidad de ejecutar el mismo recipe con y sin componentes concretos, con presupuesto de tokens emparejado y evaluaciones por paso.
- No dispone de tool calling, function calling, modo de razonamiento, visión, audio ni capacidades de agente.
- Multilingüe: no; solo inglés.

## Casos de uso
- Estudio de ablación de mecanismos en modelos de lenguaje: el modelo permite comparar, con datos, schedule, batches y semilla idénticos, el efecto de sustituir un router top-16 por una mezcla de gaussianas con características aleatorias de Fourier, midiendo la diferencia de perplejidad (1,26 % frente a la variante con routing).
- Reproducción de experimentos pre-registrados: las predicciones CX1, CX2 y CX3 están fijadas antes de ejecutar los brazos del recipe de código, por lo que el modelo sirve como punto de dato verificable en un protocolo de ciencia experimental.
- Validación de arquitecturas conservativas no-transformer: útil para investigadores que quieran comprobar si una formulación de potencial escalar con integración BAOAB y métrica de Jacobi puede modelar código con 76,6 M de parámetros y 315 M de tokens.
- Benchmark de eficiencia de fuerza de pares: el modelo documenta 0,80 s por paso de mediana y un pico de memoria de 18,9 GB en A100 80 GB, lo que permite comparar el coste de la mezcla lineal frente al routing.
- Docencia y divulgación sobre modelos basados en energía: sirve para ilustrar cómo se traduce un potencial físico en un objetivo de entrenamiento de lenguaje con gradientes vivos.
- Línea base para futuras generaciones del estudio ladder: al fijar la perplejidad de referencia (5,69) con un presupuesto de tokens concreto, se usa como comparador en generaciones posteriores.

## Benchmarks y rendimiento

Datos declarados por el autor (no verificados):

| Modelo | Fuerza de pares | Parametros | PPL asentada | Diferencia frente a este modelo |
|---|---|---:|---:|---:|
| Este modelo (FO-b-PM2-CODE-mix) | Mezcla sobre todos los tokens previos | 76.586.366 | 5,69 | — |
| FO-b-PM2-CODE | Routing: 16 tokens previos elegidos por score head | 76.572.886 | 5,62 | +1,26 % |
| FO-b-PM2-CODE-NP | Ninguna | 76.435.083 | 5,68 | +0,24 % |
| GPT-2 emparejado (no en el Hub) | Transformer, L = 8 | no disponible | 4,96 | +14,76 % |

Detalles del resultado:
- La PPL asentada es la media de las tres últimas evaluaciones (5,59; 5,70; 5,79) en los pasos 18.000, 18.500 y 19.000. Mejor valor: 5,59 en el paso 18.000.
- Predicciones pre-registradas: CX1 (caer dentro del 1 % del routed, 5,56–5,68) fallada con 5,69; CX2 (quedar por debajo del gemelo sin fuerza de pares) fallada con 5,692 frente a 5,678; CX3 (recuperar al menos tres cuartas partes de la ganancia del routed) fallada con −0,24.
- La brecha se abrió en la fase de decaimiento: de los pasos 4.000 a 12.500 ambos modelos se mantienen a menos de 0,007 nats; desde el paso 13.000 la mezcla va por detrás en todas las evaluaciones, entre 0,006 y 0,013 nats.

## Requisitos de hardware
- VRAM estimada para inferencia: no disponible de forma explícita; el pico de memoria registrado durante el entrenamiento es de 18,9 GB en A100 80 GB. Con 76,6 M de parámetros, la inferencia en fp32 rondaría los 0,3 GB de pesos, más el estado de la integración por paso.
- GPU recomendadas: el autor documenta entrenamiento en A100 80 GB de Colab; no se han publicado mediciones en otras GPU.
- Cabe en GPU de consumo: sí, por tamaño de parámetros (76,6 M), aunque no hay datos de latencia en RTX 4090 u otras consumer GPU.
- Opciones de despliegue: librería pytorch; no se mencionan vLLM, llama.cpp, Ollama ni TGI, y al ser una arquitectura no-transformer es improbable que esos motores la soporten sin adaptación.
- Latencia y throughput: mediana de 0,80 s por paso de entrenamiento sobre 346 intervalos registrados de 50 pasos sin evaluación; no hay datos de inferencia.

## Comparativa con modelos similares

| Modelo | Arquitectura | Parametros | Contexto | PPL en CodeParrot clean (validacion) | Licencia |
|---|---|---:|---|---:|---|
| Este modelo (FO-b-PM2-CODE-mix) | Conservativa, primer orden, mezcla de gaussianas con RFF | 76.586.366 | no disponible (bloques de 512) | 5,69 | cc-by-4.0 |
| FO-b-PM2-CODE | Conservativa, primer orden, routing top-16 | 76.572.886 | no disponible (bloques de 512) | 5,62 | cc-by-4.0 |
| FO-b-PM2-CODE-NP | Conservativa, primer orden, sin fuerza de pares | 76.435.083 | no disponible (bloques de 512) | 5,68 | cc-by-4.0 |
| GPT-2 emparejado (L = 8) | Transformer | no disponible | no disponible | 4,96 | no disponible |

La comparación relevante es interna al estudio ladder: las tres variantes comparten datos, schedule, batches y semilla, y difieren solo en la fuerza de pares. El GPT-2 emparejado marca la referencia de un transformer del mismo presupuesto de tokens y queda 14,76 % por debajo en perplejidad.

## Limitaciones y advertencias
- Solo inglés y solo código Python; no hay datos de rendimiento en otros dominios ni idiomas.
- Perplejidad de validación de 5,692, un 14,76 % peor que el GPT-2 emparejado (4,96), por lo que no es competitivo como modelo de generación de código en producción.
- Las tres predicciones pre-registradas (CX1, CX2, CX3) fallaron; la fuerza de pares en mezcla no recupera la ganancia del routing sobre el gemelo sin fuerza de pares.
- El modelo conserva parámetros no usados (score head y red de distancias de las cabezas), lo que introduce ruido en el recuento de parámetros.
- No hay datos de cuantización, ni de latencia de inferencia, ni de soporte en motores de despliegue estándar.
- Licencia CC-BY 4.0: permite uso comercial con atribución, pero el modelo es de investigación y no está validado para producción.
- Riesgo de alucinación no evaluado; no se han publicado métricas de fidelidad, seguridad ni sesgos.
- El resultado de perplejidad está marcado como no verificado en el model-index.

## Enlaces
- Hugging Face: https://huggingface.co/dimitarpg13/semsimula-ladder-live-code-d384-l2-none-norc-pm2-pmx16-sr2-fob-vfmix
- Variante con routing: https://huggingface.co/dimitarpg13/semsimula-ladder-live-code-d384-l2-none-norc-pm2-pmx16-sr2-fob
- Variante sin fuerza de pares: https://huggingface.co/dimitarpg13/semsimula-ladder-live-code-d384-l2-none-norc-nophi-pm2-pmx16-sr2-fob
- Coleccion "mean-field pair force": https://huggingface.co/collections/dimitarpg13/semantic-simulation-gen-3-mean-field-pair-force-6b27f6814f572e3dc39e9e0e
- Nota de setup y scoring: https://github.com/dimitarpg13/semsimula-paper/blob/main/companion_notes/mean_field/The_Mixture_Pair_Force_Arm.md
- Repositorio del paper: https://github.com/dimitarpg13/semsimula-paper
- Dataset de entrenamiento: https://huggingface.co/datasets/codeparrot/codeparrot-clean-train
- Dataset de validacion: https://huggingface.co/datasets/codeparrot/codeparrot-clean-valid
