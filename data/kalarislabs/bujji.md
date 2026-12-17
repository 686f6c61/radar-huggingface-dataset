# Kalarislabs/Bujji

## Resumen

Bujji es un modelo de decisión calibrado desarrollado por Kalaris Labs, afinado a partir de google/gemma-4-26B-A4B-it. Su proposito no es generar texto libre, sino recibir un contexto, una pregunta y una lista de opciones, y devolver en un unico forward pass la opcion elegida junto con una probabilidad calibrada para cada alternativa. Funciona como un "System 1" rapido: enrutador, puerta de control o clasificador que se coloca delante de una aplicacion.

La relevancia del modelo reside en su calibracion: segun la model card, el error de calibracion esperado (ECE) baja de 0,206 en el checkpoint base sin afinar a 0,057 en el conjunto de validacion, y a 0,0827 en la ejecucion de 12 suites en FP8. Esto permite fijar umbrales de confianza y escalar los casos dudosos a un modelo mayor o a una persona. Con 26B parametros totales y unos 3,8B activos por token (arquitectura MoE), la latencia mediana es de 22,25 ms en FP8 con vLLM sobre una RTX PRO 6000.

Se publica en tres precisiones (MXFP8, BF16 y NVFP4) procedentes de la misma ejecucion de entrenamiento, con repositorios separados. La pagina principal del hub no contiene pesos.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer decoder-only con mezcla de expertos (MoE), tipo decision model |
| Parametros totales | 26B |
| Parametros activos | Aproximadamente 3,8B por token |
| Longitud de contexto | No disponible |
| Tipos de cuantizacion | MXFP8, BF16, NVFP4 |
| Idiomas soportados | Ingles (unico idioma evaluado) |
| Licencia | Gemma terms of use |
| Formato de pesos | No disponible en esta pagina (los repositorios de versiones indican FP8, BF16 y NVFP4; tamano de repo 0,0 GB) |

## Arquitectura y entrenamiento

Bujji es un transformer decoder-only con mezcla de expertos construido sobre google/gemma-4-26B-A4B-it, con 26B parametros totales y unos 3,8B activos por token. La salida no es texto generado, sino una distribucion de probabilidad sobre las opciones listadas, extraida de los logits del siguiente token en un solo forward pass.

El entrenamiento se organiza en dos etapas documentadas mediante los datasets publicados: una etapa de SFT (Kalarislabs/Bujji-Stage1-SFT) y una etapa posterior de calibracion (Kalarislabs/Bujji-Stage1_5-Calibration), ademas de una evaluacion en vivo (Kalarislabs/Bujji-LiveEval-2026). La model card menciona GRPO como etapa posterior al SFT (el checkpoint Bujji-SFT-BF16 corresponde a la fase supervisada previa). La calibracion forma parte del entrenamiento: la temperatura ajustada T* = 0,981511 es cercana a 1 y solo modifica la log-verosimilitud negativa en un 0,02%. No se detallan en la informacion disponible el numero de tokens de entrenamiento ni la composicion completa del dataset.

## Capacidades

- Decisiones estructuradas: elige una opcion de una lista y devuelve probabilidades calibradas para cada una en un unico forward pass.
- Enrutamiento: seleccion de modelo, herramienta o ruta de procesamiento segun el contexto.
- Guardrails y deteccion de prompt injection: segun la model card, la deteccion sube de 87,9% a 96,6% frente al checkpoint base en los mismos items.
- Abstencion en uso de herramientas: la tasa de abstencion en When2Call pasa de 41,5% a 76,0% en BF16 frente al checkpoint base.
- Clasificacion de contenido frente a politicas.
- Decision de actuar o abstenerse en agentes.
- No soporta generacion de texto libre ni razonamiento abierto como caso de uso previsto.

## Casos de uso

- Enrutamiento de tickets de soporte: el modelo recibe el texto del ticket y una lista de categorias o equipos, y devuelve la asignacion con probabilidad; si la confianza es baja, la aplicacion escala a un agente humano o a un modelo mayor.
- Seleccion de herramientas en agentes: dado el contexto y las herramientas disponibles, decide si llamar a una herramienta y cual, o abstenerse; la mejora en When2Call (41,5% a 76,0%) lo hace adecuado como puerta previa a la ejecucion de acciones.
- Filtro de prompt injection: se coloca delante del modelo generativo principal para clasificar prompts sospechosos con una probabilidad calibrada y bloquear o marcar los casos por encima de un umbral.
- Clasificacion de contenido contra politicas: evalua si un texto cumple o infringe una politica dada y devuelve la etiqueta con su probabilidad, util en moderacion con revision humana de los casos dudosos.
- Enrutamiento entre modelos: decide si una consulta debe resolverse con un modelo pequeno y rapido o escalarse a uno mayor, usando el umbral de confianza como criterio.
- Puerta de calidad en pipelines de CI/CD: antes de ejecutar un paso automatizado, clasifica el contexto o la peticion y decide continuar, detener o requerir revision.
- Decision rapida de bajo coste: con 22,25 ms de latencia mediana en FP8 con vLLM, puede atender volumen alto de decisiones simples sin generar texto.

## Benchmarks y rendimiento

Todos los resultados proceden de evaluaciones propias de Kalaris Labs y no han sido reproducidos de forma independiente. La comparacion de DecideBench con el leaderboard publico es indicativa: los datos de Bujji son de una ejecucion de 258 items frente a los 450 del leaderboard.

| Version | Formato | Pesos | Precision 12 suites | Flip-rate | ECE |
|---|---|---:|---:|---:|---:|
| Bujji-FP8 | MXFP8 | 29 GB | 81,59% | 3,33% | 0,0827 |
| Bujji-26B-A4B-BF16 | BF16 | 52 GB | 81,42% | 5,83% | 0,0867 |
| Bujji-NVFP4 | NVFP4 | 18 GB | 80,58% | 5,00% | 0,0909 |
| Bujji-SFT-BF16 | BF16 | 52 GB | No ejecutado | No ejecutado | No ejecutado |

Otros datos publicados:

| Metrica | Resultado |
|---|---|
| ECE en validacion (base sin afinar a afinado) | 0,206 a 0,057 |
| Decision Index v2.1 (BF16, media de 3 semillas, 1.886 items) | 85,14 (checkpoint base: 86,96) |
| DecideBench v2 (258 items, FP8) | 88,76% (checkpoint base: 87,21%) |
| When2Call abstencion (BF16) | 41,5% a 76,0% |
| Deteccion de prompt injection | 87,9% a 96,6% |
| Latencia mediana (RTX PRO 6000, vLLM) | 22,25 ms FP8 / 33,48 ms BF16 |

## Requisitos de hardware

- VRAM para inferencia: aproximadamente 29 GB en MXFP8, 52 GB en BF16 y 18 GB en NVFP4, segun el tamano de pesos publicado.
- GPU recomendadas: la medicion de latencia se hizo en una RTX PRO 6000; por memoria, las versiones FP8 y NVFP4 pueden caber en GPUs de 24-32 GB, mientras que BF16 requiere alrededor de 52 GB o mas.
- GPU de consumo: NVFP4 (18 GB) y MXFP8 (29 GB) son las opciones mas viables en GPUs de consumo de gama alta; no hay datos publicados de latencia en esas GPUs.
- Despliegue: la model card cita vLLM para el servicio; tambien figura la etiqueta endpoints_compatible. No se mencionan otras opciones de despliegue.
- Latencia y throughput: 22,25 ms de latencia mediana por peticion en FP8 y 33,48 ms en BF16 sobre una RTX PRO 6000 con vLLM. No hay datos de throughput.

## Comparativa con modelos similares

No se dispone de datos comparativos con modelos de decision comparables en la informacion proporcionada. La model card solo compara Bujji con su propio checkpoint base (google/gemma-4-26B-A4B-it sin afinar) y con el leaderboard publico de DecideBench v2, cuyas cifras no se detallan en la informacion disponible.

| Modelo | Parametros | Contexto | Licencia | Disponibilidad |
|---|---|---|---|---|
| Bujji (FP8/BF16/NVFP4) | 26B totales, 3,8B activos | No disponible | Gemma terms of use | Hugging Face (repositorios de versiones) |
| google/gemma-4-26B-A4B-it | No disponible | No disponible | Gemma terms of use | Hugging Face |
| Otros modelos de decision | No disponible | No disponible | No disponible | No disponible |

## Limitaciones y advertencias

- Solo se ha evaluado en ingles; el rendimiento en otros idiomas no esta documentado.
- No esta pensado para juicios abiertos que requieran razonamiento ni para decisiones cuyo error no pueda revisarse.
- Riesgo de alucinacion no cuantificado en la informacion disponible; el modelo devuelve probabilidades, no texto, pero la fiabilidad fuera de los conjuntos evaluados no esta verificada.
- Todos los resultados son de evaluaciones propias de Kalaris Labs sin reproduccion independiente.
- En el Decision Index propio, Bujji-BF16 queda 1,8 puntos por debajo del checkpoint base (85,14 frente a 86,96), aunque mejora en abstencion de herramientas y calibracion.
- La comparacion en DecideBench es indicativa: 258 items frente a los 450 del leaderboard.
- La licencia es Gemma terms of use: hay que revisar sus restricciones antes de uso comercial.
- La pagina principal del hub no contiene pesos; hay que usar los repositorios de cada version.
- La fecha de creacion del repositorio figura como 2026-12-03, posterior a la fecha actual habitual de consulta; conviene verificar la disponibilidad real.
- Los casos con baja confianza deben tratarse como senal de escalado, no como decision final.

## Enlaces

- Pagina del modelo en Hugging Face: https://huggingface.co/Kalarislabs/Bujji
- Bujji-FP8: https://huggingface.co/Kalarislabs/Bujji-FP8
- Bujji-26B-A4B-BF16: https://huggingface.co/Kalarislabs/Bujji-26B-A4B-BF16
- Bujji-NVFP4: https://huggingface.co/Kalarislabs/Bujji-NVFP4
- Bujji-SFT-BF16: https://huggingface.co/Kalarislabs/Bujji-SFT-BF16
- Sitio de Kalaris Labs: https://kalarislabs.com
- Repositorio GitHub: https://github.com/KalarisLabs/bujji-decision-model
- Informe tecnico (PDF): https://huggingface.co/Kalarislabs/Bujji/blob/main/Bujji_Technical_Report.pdf
- Dataset SFT: https://huggingface.co/datasets/Kalarislabs/Bujji-Stage1-SFT
- Dataset de calibracion: https://huggingface.co/datasets/Kalarislabs/Bujji-Stage1_5-Calibration
- Dataset de evaluacion en vivo: https://huggingface.co/datasets/Kalarislabs/Bujji-LiveEval-2026
