# FranJAndreo/morfmore-v2-500-minigolfo-s101

## Resumen

`morfmore-v2-500-minigolfo-s101` es un modelo de lenguaje de tipo mezcla de expertos (MoE) desarrollado por FranJAndreo dentro del ecosistema "parametro-golfo" / "morfmore". Se trata de un checkpoint experimental entrenado estrictamente sobre las primeras 500.000 filas (500 millones de tokens, sin filas repetidas) del conjunto de datos `rubenfb23/parametro-golfo-train`, en la revision `afaac338583a34e7437504a26f2bfb12f7424285`.

El modelo tiene 237.331.219 parametros totales y 88.695.571 parametros activos por token, lo que lo situa en la categoria de MoE de pequeno tamano con foco en lenguas ibericas: castellano (es), catalan (ca), gallego (gl) y euskera (eu). Su relevancia radica en el caracter reproducible del experimento: se publican cinco checkpoints intermedios (`ck_010`, `ck_025`, `ck_050`, `ck_075`, `ck_100`), el numero exacto de FLOPs de entrenamiento y una metrica de evaluacion concreta (weighted BPB de 1.002721 en el examen v1.2), lo que permite estudiar el escalado de un MoE pequeno en un corpus de 500 millones de tokens.

La model card no documenta la ventana de contexto, el pipeline de inferencia ni los formatos de cuantizacion publicados; la ficha recoge explicitamente estos huecos como "no disponible".

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Mezcla de expertos (MoE), tipo transformer; detalles internos no disponibles |
| Parametros totales | 237.331.219 |
| Parametros activos | 88.695.571 |
| Longitud de contexto | no disponible (la evaluacion usa `max_length=1000` con `prefix_token_id=1`) |
| Tipos de cuantizacion | no disponible |
| Idiomas soportados | Espanol (es), catalan (ca), gallego (gl), euskera (eu) |
| Licencia | Apache 2.0 |
| Formato de pesos | safetensors |
| Tamano del repositorio | 2,4 GB |
| FLOPs de entrenamiento | 2.8736e17 operacionales (2.6609e17 6ND activos, incluyendo tablas de lookup) |
| Pipeline declarado | no disponible |
| Fecha de creacion | 2026-12-30 |

## Arquitectura y entrenamiento

El modelo adopta una arquitectura de mezcla de expertos (MoE) con 237,3 millones de parametros totales y 88,7 millones activos, lo que implica una tasa de activacion del 37,4 % aproximadamente. La model card no detalla el numero de expertos, la estrategia de enrutamiento ni la composicion por capas; tampoco indica si se empleo atencion estandar o alguna variante eficiente. Los pesos se distribuyen en formato safetensors y el repositorio ocupa 2,4 GB.

El entrenamiento se realizo exclusivamente sobre las primeras 500.000 filas de `rubenfb23/parametro-golfo-train` en la revision `afaac338583a34e7437504a26f2bfb12f7424285`, lo que equivale a 500 millones de tokens sin repeticiones de fila. El autor reporta el coste computacional exacto (2.8736e17 FLOPs operacionales) y publica cinco checkpoints intermedios (`ck_010`, `ck_025`, `ck_050`, `ck_075`, `ck_100`) para estudiar la curva de aprendizaje. No se documenta el uso de RLHF, DPO ni tecnicas de ajuste por preferencias; el resultado principal se expresa como weighted BPB (bits per byte) sobre un examen interno v1.2 con `max_length=1000` y `prefix_token_id=1`.

## Capacidades

- Generacion de texto auto-regresiva en castellano, catalan, gallego y euskera.
- Modelado de lenguaje medido por bits per byte (BPB): 1.002721 ponderado en el examen v1.2; por idioma, ES 0.911421, CA 0.994818, GL 1.053784 y EU 1.142163.
- Capacidad multilingue limitada a las cuatro lenguas ibericas declaradas en las etiquetas del repositorio.
- Entrenamiento reproducible: cinco checkpoints intermedios disponibles para analisis de escalado.
- Soporte de tool calling / function calling: no disponible.
- Soporte de agentes y razonamiento multi-paso: no disponible.
- Modo de razonamiento explicito (etiquetas think): no disponible.
- Vision, audio u otras modalidades: no disponible.

## Casos de uso

- Investigacion sobre escalado de MoE pequenos: los cinco checkpoints (`ck_010` a `ck_100`) permiten trazar la evolucion de la perdida y del BPB a lo largo de 500 millones de tokens sin repeticiones, util para calibrar leyes de escalado en regimen de datos limitados.
- Evaluacion comparativa de modelos ibericos: el weighted BPB de 1.002721 y el desglose por idioma (ES 0.911421, CA 0.994818, GL 1.053784, EU 1.142163) sirven como linea base reproducible frente a otros modelos entrenados sobre el mismo corpus `parametro-golfo`.
- Experimentos academicos de mezcla de expertos: con 88,7 millones de parametros activos sobre 237,3 millones totales, el modelo es adecuado para estudiar el equilibrio entre coste de inferencia y calidad en entornos de investigacion con presupuesto de GPU limitado.
- Generacion de texto en castellano y lenguas cooficiales: el BPB mas bajo se obtiene en espanol (0.911421), por lo que es el idioma mas fiable para tareas de continuacion de texto o generacion asistida en prototipos.
- Pruebas de tokenizacion y modelado de lenguaje en euskera, gallego y catalan: el desglose por idioma permite detectar rapidamente que lenguas requieren mas datos o ajuste fino, siendo el euskera la mas debil (1.142163).
- Reproducibilidad de pipelines de entrenamiento: al fijar revision del dataset, numero de filas, FLOPs y PR de codigo (`cervanteslabs/parametro-golfo#125`), el modelo sirve como caso de estudio de trazabilidad completa en experimentos abiertos.

## Benchmarks y rendimiento

| Metrica | Valor |
|---|---|
| Weighted BPB (examen v1.2, `ck_100`, `max_length=1000`, `prefix_token_id=1`) | 1.002721 |
| BPB espanol (ES) | 0.911421 |
| BPB catalan (CA) | 0.994818 |
| BPB gallego (GL) | 1.053784 |
| BPB euskera (EU) | 1.142163 |
| FLOPs operacionales | 2.8736e17 |
| FLOPs activos (6ND, incl. tablas de lookup) | 2.6609e17 |

No se han publicado resultados de benchmarks estandar (MMLU, HumanEval, GSM8K u otros) en la informacion disponible.

## Requisitos de hardware

- VRAM estimada para inferencia en precision de 16 bits: aproximadamente 0,47 GB para los 237,3 millones de parametros totales, mas la sobrecarga de activaciones y del contexto (no cuantificada en la model card).
- VRAM estimada en cuantizacion de 8 bits: en torno a 0,24 GB de pesos; en 4 bits, alrededor de 0,12 GB. Son estimaciones calculadas a partir del numero de parametros, no datos publicados.
- GPU recomendadas: cualquier GPU consumer con 4 GB o mas de VRAM deberia poder alojar los pesos; el modelo cabe en RTX 3060, RTX 4060, RTX 4090, A100 y H100 sin problemas de capacidad, aunque el rendimiento depende del soporte de la arquitectura MoE.
- Opciones de despliegue: el repositorio solo publica pesos en safetensors; no se confirma compatibilidad con vLLM, llama.cpp, Ollama o TGI. El pipeline no esta declarado en el repositorio.
- Latencia y throughput: no disponible.

## Comparativa con modelos similares

| Modelo | Parametros totales / activos | Contexto | Rendimiento publicado | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| morfmore-v2-500-minigolfo-s101 | 237,3 M / 88,7 M | no disponible | BPB ponderado 1.002721 (examen v1.2) | Apache 2.0 | Hugging Face (0 descargas, 0 likes en la fecha de consulta) |
| Otros modelos de la familia parametro-golfo / morfmore | no disponible | no disponible | no disponible | no disponible | no disponible |
| Modelos MoE pequenos comparables | no disponible | no disponible | no disponible | no disponible | no disponible |

No se dispone de datos suficientes en la informacion proporcionada para establecer una comparativa cuantitativa con alternativas concretas.

## Limitaciones y advertencias

- Sesgos conocidos: no documentados; el entrenamiento sobre un unico corpus de 500 millones de tokens puede heredar los sesgos de ese dataset.
- Riesgo de alucinacion: alto en un modelo de 237 millones de parametros entrenado con solo 500 millones de tokens; no se reportan evaluaciones de factualidad.
- Limitaciones de contexto: la longitud de contexto no esta publicada; la evaluacion se realizo con `max_length=1000`, lo que sugiere un contexto corto, aunque no se confirma.
- Limitaciones de idioma: solo se declaran es, ca, gl y eu; el euskera presenta el peor BPB (1.142163) frente al espanol (0.911421).
- Restricciones de licencia: Apache 2.0 permite uso comercial, modificacion y redistribucion con atribucion y aviso de cambios; no se indican restricciones adicionales.
- Caveats para produccion: el repositorio no declara pipeline, no incluye datos de cuantizacion y registra 0 descargas y 0 likes, lo que indica que no ha sido validado por la comunidad. No se recomienda su uso en produccion sin evaluacion propia.
- Ausencia de soporte documentado de tool calling, agentes o modo de razonamiento: no debe asumirse ninguna de estas capacidades.
- El identificador de checkpoint `s101` y los prefijos `minigolfo` / `parametro-golfo` no van acompanados de documentacion adicional en la informacion disponible.

## Enlaces

- Hugging Face: https://huggingface.co/FranJAndreo/morfmore-v2-500-minigolfo-s101
- Dataset de entrenamiento: https://huggingface.co/datasets/rubenfb23/parametro-golfo-train (revision `afaac338583a34e7437504a26f2bfb12f7424285`)
- Pull request de codigo: https://github.com/cervanteslabs/parametro-golfo/pull/125 (commit `fe10da0f0260f88b6439d36d9c3a7b59738e513d`)
- Paper, blog o demo: no disponible
