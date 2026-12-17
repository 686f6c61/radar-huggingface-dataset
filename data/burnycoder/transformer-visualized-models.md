# BurnyCoder/transformer-visualized-models

## Resumen

`transformer-visualized-models` es un repositorio de pesos que recoge todos los modelos de un estudio de interpretabilidad mecanicista sobre transformers de dos capas. Lo publica Libor "Burny" Burian (BurnyCoder) bajo licencia MIT, y acompaña a un proyecto de visualizacion interactiva del funcionamiento interno de un transformer (sitio web y paper incluidos en el repositorio de codigo). No es un modelo de proposito general: es un banco de modelos de juguete entrenados, construidos a mano y de control, disenados para estudiar circuitos internos como las induction heads.

El modelo principal tiene 2 capas, 2 cabezas de atencion de 8 dimensiones, `d_model = 32`, MLP ReLU de anchura 64, contexto de 24 tokens y un vocabulario de 26 tokens (24 palabras, el punto y `<bos>`). Se entrena sobre una gramatica de palabras de juguete (cadena de bigramas exacta) en la que cada frase posterior repite una anterior con probabilidad 0,5. Su relevancia es metodologica: permite reproducir y auditar resultados de interpretabilidad (fraccion de ganancia G, puntuaciones por cabeza, circuitos, ablaciones) con pesos publicados y evaluaciones verificables.

El repositorio incluye pesos finales, 38 checkpoints de entrenamiento equiespaciados en escala logaritmica, configuraciones, metricas de validacion y evaluaciones completas en validacion y test, ademas de mediciones de circuitos de libro de texto sobre tramos aleatorios repetidos. El tamano total del repo es de 0,2 GB.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer de 2 capas, 2 cabezas x 8 dimensiones, MLP ReLU de anchura 64, sin LayerNorm y con sesgos a cero |
| Parametros totales | No disponible (dimensiones: `d_model = 32`, `d_head = 8`, `n_heads = 2`, `d_mlp = 64`, `d_vocab = 26`) |
| Parametros activos | No aplica (no es MoE) |
| Longitud de contexto | 24 tokens (`n_ctx = 24`) |
| Tipos de cuantizacion | No disponible (pesos en safetensors; no se documentan cuantizaciones) |
| Idiomas soportados | No disponible (vocabulario de 26 tokens: 24 palabras, punto y `<bos>`) |
| Licencia | MIT |
| Formato de pesos | safetensors (nombres de `HookedTransformer` de TransformerLens 3.9.0; sesgos a cero omitidos) |

## Arquitectura y entrenamiento

La arquitectura es un transformer estandar de dos capas con atencion multi-cabeza (2 cabezas de 8 dimensiones), MLP con activacion ReLU de anchura 64 y `d_model = 32`, sin LayerNorm y con todos los sesgos fijados a cero. Estas simplificaciones son las del marco analitico de *A Mathematical Framework for Transformer Circuits* y estan integradas en el modelo. El contexto maximo es de 24 tokens y el vocabulario de 26 tokens. Otras ejecuciones del estudio (`ind_spans*`, `gram_*`, `sens_*`, `pilot_*`) difieren en lo registrado en su `config.json`.

El entrenamiento se realiza sobre una gramatica de palabras de juguete: una cadena de bigramas exacta en la que cada frase posterior repite una anterior con probabilidad 0,5. Los splits estan en un repositorio de dataset companero. El repositorio publica 38 checkpoints de entrenamiento espaciados logaritmicamente (se solicitaron 40; los pasos que coinciden tras el redondeo se conservan una sola vez), junto con `metrics.jsonl` de metricas de validacion. No se documenta en la informacion disponible el uso de RLHF, DPO ni tecnicas de decodificacion especulativa.

El resultado tecnico destacado es la comparacion entre modelos entrenados, un oraculo de induccion de 1 palabra y un modelo construido a mano que implementa el circuito de libro de texto previous-token -> induction. En test, la fraccion de ganancia G (proporcion de la ganancia en contexto alcanzable; 0 = oraculo de bigramas, 1 = optimo de Bayes) es 0,981 [0,971, 0,990] para el modelo principal de 2 capas sobre 5 semillas, 0,869 para el oraculo de induccion de 1 palabra y 0,853 [0,851, 0,855] para el modelo construido a mano. Los modelos entrenados mayoritariamente no forman el circuito de libro de texto en esta gramatica (H1 y H4 falsadas), pero la misma arquitectura si lo forma sobre tramos aleatorios repetidos en 4 de 5 semillas (addendum A1 respaldado). Dos auditorias independientes en CPU recalcularon cada decision a partir de estos pesos.

## Capacidades

- Generacion de texto restringida a una gramatica de juguete de 26 tokens; no es un modelo de lenguaje de proposito general.
- Razonamiento en contexto limitado a la tarea de repeticion de frases previas dentro de una ventana de 24 tokens.
- Interpretabilidad mecanicista: exponer pesos y activaciones para analizar cabezas de atencion, induction heads, circuitos y ablaciones mediante TransformerLens.
- Evaluacion reproducible: incluye `eval_val.json`, `eval_test.json`, `eval_meta.json` y `eval_induction.json` con perdidas, intervalos de confianza bootstrap, puntuaciones G, puntuaciones por cabeza, circuitos y ablaciones.
- No soporta tool calling, function calling, agentes, razonamiento multi-paso ni capacidades multilingues.
- No dispone de modo thinking, vision ni audio.

## Casos de uso

- Docencia e investigacion en interpretabilidad: cargar `final.safetensors` con TransformerLens y reproducir el analisis de circuitos (previous-token -> induction) sobre un modelo de 2 capas, util para ensenar como emergen las induction heads sin el coste de un modelo grande.
- Validacion de herramientas de interpretabilidad: usar los 38 checkpoints logaritmicos para comprobar como evolucionan metricas como la fraccion de ganancia G durante el entrenamiento y verificar que una herramienta de analisis detecta los cambios esperados.
- Auditoria de resultados cientificos: los ficheros de evaluacion permiten recalcular en CPU cada decision (perdidas con intervalos bootstrap, puntuaciones por cabeza, ablaciones) y contrastarlas con las auditorias publicadas en el repositorio de codigo.
- Estudio de falsabilidad de hipotesis: comparar el modelo entrenado con el oraculo de induccion de 1 palabra (G = 0,869) y el modelo construido a mano (G = 0,853) para evaluar hipotesis como H1 y H4 sobre la formacion del circuito de libro de texto.
- Desarrollo de visualizaciones interactivas: servir como backend de pesos para la visualizacion animada del proyecto, donde cada paso del calculo de atencion y MLP se representa graficamente.
- Pruebas de control en experimentos de mecanistica: las ejecuciones de control (`ind_spans*`, `gram_*`) y de sensibilidad (`sens_*`) permiten comparar condiciones experimentales con la misma arquitectura y datos.
- Reproduccion de experimentos de bajo coste: al ser modelos de 2 capas con `d_model = 32`, la inferencia y el analisis caben en CPU, lo que facilita la replicacion sin GPU.

## Benchmarks y rendimiento

| Modelo / condicion | Metrica | Resultado (test) |
|---|---|---|
| Modelo principal de 2 capas (5 semillas) | Fraccion de ganancia G | 0,981 [0,971, 0,990] |
| Oraculo de induccion de 1 palabra | Fraccion de ganancia G | 0,869 |
| Modelo construido a mano | Fraccion de ganancia G | 0,853 [0,851, 0,855] |

No se han publicado resultados de benchmarks estandar (MMLU, HumanEval, GSM8K, etc.) en la informacion disponible; las metricas anteriores corresponden a la tarea de gramatica de juguete del estudio.

## Requisitos de hardware

- VRAM estimada para inferencia: minimima; el modelo tiene `d_model = 32`, 2 capas y vocabulario de 26 tokens, por lo que cabe holgadamente en cualquier GPU consumer y en CPU.
- GPU recomendadas: no se requiere GPU; las auditorias del estudio se ejecutaron en CPU. Cualquier GPU (por ejemplo RTX 4090, A100 o H100) es sobredimensionada para este modelo.
- Cabe en GPU consumer: si, en cualquier GPU consumer e incluso en CPU.
- Opciones de despliegue: TransformerLens 3.9.0 con `HookedTransformer` y carga de safetensors mediante `safetensors.torch.load_file`; no se documentan soportes para vLLM, llama.cpp, Ollama ni TGI.
- Latencia y throughput estimados: no disponibles.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Rendimiento | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| transformer-visualized-models (modelo principal) | No disponible (dimensiones: `d_model = 32`, 2 capas, `d_mlp = 64`) | 24 tokens | G = 0,981 en gramatica de juguete | MIT | Hugging Face (BurnyCoder/transformer-visualized-models) |
| transformer-visualized-models (construido a mano) | No disponible | 24 tokens | G = 0,853 en gramatica de juguete | MIT | Hugging Face (mismo repo) |
| Oraculo de induccion de 1 palabra | No disponible | 24 tokens | G = 0,869 en gramatica de juguete | MIT | Hugging Face (mismo repo) |

No se dispone de informacion sobre modelos externos comparables en la informacion proporcionada.

## Limitaciones y advertencias

- Modelo de juguete: vocabulario de 26 tokens y contexto de 24 tokens; no es apto para tareas de lenguaje reales, codigo, matematicas ni conversacion.
- Sesgos conocidos: no disponibles; el entrenamiento se limita a una gramatica sintetica de bigramas.
- Riesgo de alucinacion: no aplica en el sentido habitual, pero el modelo solo puede producir secuencias validas segun la gramatica de juguete.
- Limitaciones de contexto e idioma: ventana de 24 tokens y sin soporte multilingue documentado.
- Restricciones de licencia: MIT, permite uso comercial y modificacion con atribucion; no se documentan restricciones adicionales.
- Caveat para produccion: no debe desplegarse como modelo de lenguaje; su uso previsto es la investigacion en interpretabilidad y la visualizacion. Los resultados de G se refieren unicamente a la tarea de gramatica del estudio y no son extrapolables a otras tareas.
- Los modelos entrenados no reproducen el circuito de libro de texto en la gramatica principal (H1 y H4 falsadas); el circuito aparece en tramos aleatorios repetidos en 4 de 5 semillas, por lo que las conclusiones dependen de la condicion experimental.

## Enlaces

- Hugging Face: https://huggingface.co/BurnyCoder/transformer-visualized-models
- Repositorio de codigo: https://github.com/BurnyCoder/transformer-visualized
- Sitio web interactivo: https://burnycoder.github.io/transformer-visualized/
- Paper: https://github.com/BurnyCoder/transformer-visualized/blob/main/reports/paper.pdf
- Auditorias: `reports/reviews/review-3.md` y `reports/reviews/review-4.md` en el repositorio de codigo
- Codigo de tokenizacion: `src/tfviz/grammar.py` en el repositorio de codigo
