# dimitarpg13/semsimula-ladder-live-owt-d384-l2-none-norc-sr2-k2-r6

## Resumen

`semsimula-ladder-live-owt-d384-l2-none-norc-sr2-k2-r6` es un modelo de lenguaje de investigacion desarrollado por el autor `dimitarpg13` dentro del proyecto **semsimula**, una linea de trabajo que explora modelos de lenguaje conservativos basados en mecanica lagrangiana y potenciales escalares en lugar de la arquitectura transformer con atencion. Este modelo concreto pertenece a la generacion 3 del proyecto (etiquetada como "live gradients") y forma parte del "well screen", un estudio de ablacion de mecanismos que compara distintas configuraciones de un banco de pozos (wells) en el potencial de energia.

La variante K2-R6 reduce el banco de pozos a **2 pozos de rango 6** (12 direcciones en total) frente a los 8 pozos de rango 4 (32 direcciones) del modelo de referencia SR2, con el objetivo de medir si menos pozos de mayor rango pueden sostener el rendimiento. El modelo tiene **52.955.336 parametros** y se entrena sobre OpenWebText con un presupuesto de **532.480.000 tokens**, alcanzando una perplejidad de validacion de **65,12** (bloque 512, media de las ultimas tres evaluaciones de 500 pasos).

Su relevancia es fundamentalmente cientifica: es un punto de datos pre-registrado en un estudio controlado de ablacion de mecanismos, con predicciones registradas antes del entrenamiento y resultados publicados, lo que lo convierte en material util para investigadores que estudian arquitecturas alternativas al transformer.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Modelo de lenguaje conservativo no-transformer, sin bloque de atencion; dinamica lagrangiana con potencial escalar y banco de pozos (well bank) anisotropo gaussiano; integrador exacto BAOAB con modos rigidos integrados como osciladores amortiguados |
| Parametros totales | 52.955.336 |
| Parametros activos | No aplica (no es MoE) |
| Longitud de contexto | No disponible (las evaluaciones usan bloque 512) |
| Tipos de cuantizacion | No disponible |
| Idiomas soportados | Ingles (en) |
| Licencia | CC-BY-4.0 |
| Formato de pesos | Pesos PyTorch (libreria `pytorch`, repo de 0,4 GB) |

## Arquitectura y entrenamiento

El modelo sigue una formulacion de **modelo de lenguaje conservativo**: en lugar de un transformer con atencion, la dinamica de los estados se describe mediante mecanica lagrangiana con un potencial escalar `V_θ` que empuja cada token a lo largo de un conjunto de direcciones definidas por el banco de pozos. En esta variante K2-R6, el banco consta de **2 pozos de rango 6**, es decir, 12 direcciones efectivas, frente a las 32 direcciones de SR2. Los parametros del potencial `V_θ` ascienden a **11.810.306**, y el resto de la arquitectura (52,95 M en total) permanece identico al de SR2. La integracion numerica emplea el esquema **BAOAB** con integrador exacto para los modos rigidos, y la geometria se trata con metricas de Jacobi y geodesicas riemannianas.

El entrenamiento usa **Skylion007/openwebtext** con un presupuesto de **532.480.000 tokens** (32.500 pasos × 32 × 512), identico al del resto de brazos de la escalera de ablacion, con el mismo tokenizador, corpus y lotes de validacion. El entrenamiento completo duro **7,85 horas en una A100 80 GB** (0,87 s por paso), con memoria pico de 29,4 GB en entrenamiento y 28,8 GB en evaluacion. No se registraron pasos omitidos; la norma global del gradiente supero 1,0 en 7 de 650 pasos registrados, todos durante el warm-up (pasos 300 a 700, maximo 1,45). No se menciona RLHF ni DPO: el objetivo es la modelizacion autoregresiva estandar medida por perplejidad.

## Capacidades

- Generacion de texto autoregresiva en ingles, evaluada mediante perplejidad sobre OpenWebText.
- Modelo de investigacion con dinamica fisica explicita (potencial escalar, mecanica lagrangiana), orientado a estudiar mecanismos internos, no a aplicaciones de produccion.
- No se documenta soporte de tool calling ni function calling.
- No se documenta soporte de agentes ni razonamiento multi-paso.
- Capacidad multilingue: solo ingles.
- No se documentan modos especiales como thinking mode, vision o audio.
- Incluye analisis de ablacion de mecanismos (lecturas de eliminacion de pozos y direcciones) sobre el mejor checkpoint (paso 31.000).

## Casos de uso

- Investigacion academica sobre arquitecturas alternativas al transformer: el modelo sirve como punto de datos controlado en un estudio de ablacion pre-registrado, con predicciones registradas antes del entrenamiento (KS6 a KS9 y A1). Es adecuado porque el presupuesto de tokens, corpus y lotes de validacion estan igualados al resto de la escalera.
- Estudio de mecanismos internos y interpretabilidad: las lecturas de eliminacion de pozos permiten analizar que direcciones del potencial `V_θ` sostienen la prediccion. Por ejemplo, en la capa 0 conservar solo el pozo mas fuerte degrada la perplejidad en un +495 %, mientras que en la capa 1 no hay degradacion (un solo pozo).
- Reproducibilidad de experimentos: el modelo se entrenó con semilla fija y un esquema de evaluacion publico, lo que permite replicar la curva de perplejidad por fases (estable y decaimiento) frente a SR2 y K4-R6.
- Docencia en modelos de energia y mecanica estadistica aplicada: la formulacion conservativa con integrador BAOAB y metricas riemannianas es un caso practico para explicar modelos basados en energia y simulacion de dinamica molecular aplicada a texto.
- Evaluacion de eficiencia parametro-rendimiento: con 52,95 M de parametros y 65,12 de perplejidad, sirve para cuantificar el coste de reducir el banco de pozos (23,6 M de parametros menos que SR2 a cambio de +11,7 % de perplejidad).
- Base para experimentos de continuacion: el checkpoint permite seguir entrenando o ajustar el banco de pozos para nuevos estudios de ablacion, dado que todo lo que no es el banco permanece invariante respecto a SR2.
- No es adecuado para despliegue en produccion de generacion de texto: no hay documentacion de calidad generativa, soporte de herramientas ni cuantizaciones.

## Benchmarks y rendimiento

Resultados declarados por el autor (no verificados):

| Modelo | Pozos × rango | Direcciones | Parametros V_θ | PPL asentada | Gap vs SR2 | vs GPT-2 |
|---|---:|---:|---:|---:|---:|---:|
| **Este modelo (K2-R6)** | 2 × 6 | 12 | 11.810.306 | **65,12** | +11,7 % | 1,307× |
| SR2 (Gen 3) | 8 × 4 | 32 | 35.427.080 | 58,32 | — | 1,171× |
| K4-R6 (Gen 3) | 4 × 6 | 24 | 23.616.772 | 59,61 | +9,2 % | 1,197× |
| SR2-L1 (Gen 3) | 8 × 4 | 32 | 35.425.160 | 69,15 | −5,8 % | 1,388× |
| gpt2-matched | — | — | — | 49,81 | +30,7 % | 1,000× |

- La PPL asentada es la media de las ultimas tres evaluaciones (65,09, 65,12, 65,16); la mejor fue 63,07 en el paso 31.000 (SR2: 56,49, tambien en el paso 31.000).
- Evolucion por pasos (PPL de validacion, mismos lotes que SR2):

| Paso | Fase | SR2 | K4-R6 | Este modelo |
|---:|---|---:|---:|---:|
| 2.000 | estable | 152,73 | 152,90 | 157,81 |
| 5.000 | estable | 108,36 | 107,17 | 113,86 |
| 10.000 | estable | 85,96 | 82,84 | 92,23 |
| 21.000 | inicio decaimiento | 70,94 | 71,44 | 77,99 |
| 28.000 | decaimiento | 60,72 | 61,73 | 67,40 |
| Asentada (31.500–32.500) | — | 58,32 | 59,61 | 65,12 |

- El gap con SR2 se abrio pronto y se amplio en cada fase: +0,0037 nats por 1.000 pasos entre 2.000 y 10.000, +0,0021 entre 10.000 y 21.000 y +0,0016 en el decaimiento. El gap de las ultimas siete evaluaciones es de +0,1106 nats (SD 0,0009).
- La ganancia en decaimiento es de 0,176 nats, similar a la de K4-R6 (0,175) y menor que la de SR2 (0,193).
- Predicciones pre-registradas: KS6 (MISS), KS7 (MISS), KS8 (MISS, +0,0750 nats de gap en fase estable), KS9 (HIT, +0,0 %), A1 (HIT, 65,12 por debajo de 69,15 de SR2-L1).
- Lecturas de eliminacion en el mejor checkpoint (paso 31.000, 16 ventanas de validacion, PPL de entrenamiento 65,72): en la capa 0, conservar solo el pozo mas fuerte degrada +495 %; forzar el peso del pozo mas pesado deja 94,3 %; proyectar sobre direcciones compartidas da 10 / 8 / 6 (datos parciales en la informacion disponible).

## Requisitos de hardware

- Memoria pico durante el entrenamiento: **29,4 GB**; durante la evaluacion: **28,8 GB** (medidos en una A100 80 GB).
- Entrenamiento completo: 7,85 horas en una A100 80 GB a 0,87 s por paso.
- Inferencia: no se publican cifras de VRAM para inferencia. Con 52,95 M de parametros en precision completa (FP32, ~212 MB de pesos) o BF16 (~106 MB), el modelo cabe con holgura en cualquier GPU de consumo, aunque no hay datos oficiales de latencia ni throughput.
- GPU recomendadas: A100 80 GB para reproducir el entrenamiento; para inferencia, cualquier GPU con suficiente memoria para los pesos y el estado de la dinamica (no documentado).
- Opciones de despliegue: el repo usa la libreria `pytorch`; no se documenta soporte de vLLM, llama.cpp, Ollama ni TGI. Al no ser un transformer, el soporte en esos motores es improbable sin adaptacion.
- Latencia y throughput estimados: no disponibles.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | PPL (OpenWebText val., bloque 512) | Licencia | Disponibilidad |
|---|---:|---|---:|---|---|
| Este modelo (K2-R6) | 52,95 M | No disponible | 65,12 | CC-BY-4.0 | Hugging Face |
| SR2 (Gen 3) | 76,57 M (52,95 M + 23,62 M en el banco) | No disponible | 58,32 | CC-BY-4.0 | Hugging Face |
| K4-R6 (Gen 3) | 76,57 M | No disponible | 59,61 | CC-BY-4.0 | Hugging Face |
| SR2-L1 (Gen 3, una capa) | 76,57 M | No disponible | 69,15 | CC-BY-4.0 | Hugging Face |
| gpt2-matched | No disponible | No disponible | 49,81 | No disponible | Referencia interna del estudio |

La comparativa se limita a los brazos del mismo estudio, porque no se han identificado modelos externos equivalentes de arquitectura conservativa no-transformer con resultados publicados en la informacion disponible. En terminos de perplejidad, este modelo supera a SR2-L1 (65,12 frente a 69,15) pero queda por detras de SR2, K4-R6 y del brazo gpt2-matched (49,81, 1,307× mejor que este modelo).

## Limitaciones y advertencias

- Es un modelo de investigacion: no hay evidencia de calidad generativa, instrucciones seguidas ni utilidad en tareas de usuario final.
- Solo ingles; no hay soporte multilingue documentado.
- Riesgo de alucinacion: no evaluado ni documentado; la metrica reportada es unicamente perplejidad.
- Sesgos: no se documentan analisis de sesgo; el corpus (OpenWebText) hereda los sesgos de texto web.
- Restricciones de licencia: CC-BY-4.0 permite uso comercial con atribucion, pero el modelo no esta pensado ni validado para produccion.
- El modelo pierde claramente frente a SR2 (+11,7 % de perplejidad) y frente a K4-R6 (+9,2 %); el resultado confirma que reducir el banco a 2 pozos de rango 6 no sostiene el rendimiento de SR2, segun las predicciones pre-registradas (KS6, KS7 y KS8 fallaron).
- Las predicciones y resultados son declarados por el autor y no estan verificados (`verified: false`).
- No hay informacion sobre cuantizacion, longitud de contexto maxima, ni soporte en motores de inferencia estandar; la integracion en pipelines convencionales requeriria trabajo adicional.
- El repo pesa 0,4 GB, coherente con pesos PyTorch en precision completa, pero no se detalla el formato exacto de los archivos de pesos.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/dimitarpg13/semsimula-ladder-live-owt-d384-l2-none-norc-sr2-k2-r6
- Modelo de referencia SR2: https://huggingface.co/dimitarpg13/semsimula-ladder-live-owt-d384-l2-none-norc-sr2
- Brazo K4-R6: https://huggingface.co/dimitarpg13/semsimula-ladder-live-owt-d384-l2-none-norc-sr2-k4-r6
- Brazo SR2-L1: https://huggingface.co/dimitarpg13/semsimula-ladder-live-owt-d384-l1-none-norc-sr2
- Brazo gpt2-matched: https://huggingface.co/dimitarpg13/semsimula-ladder-owt-d384-l2-gpt2-matched
- Coleccion Gen 3: https://huggingface.co/collections/dimitarpg13/semantic-simulation-gen-3-cfc-baoab-live-gradients-6abf371ea3c83f127057020c
- Nota metodologica del well screen: https://github.com/dimitarpg13/semsimula-paper/blob/main/companion_notes/depth_ladder/Well_Screen_and_Precision.md
- Dataset OpenWebText: https://huggingface.co/datasets/Skylion007/openwebtext
