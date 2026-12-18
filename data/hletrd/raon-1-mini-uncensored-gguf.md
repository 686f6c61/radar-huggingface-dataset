# hletrd/Raon-1-mini-Uncensored-GGUF

## Resumen

Raon-1-mini-Uncensored-GGUF es una coleccion de cuantizaciones GGUF del modelo KRAFTON/Raon-1-mini, un modelo de lenguaje de tipo Mixture-of-Experts (MoE) con 28.783.231.402 parametros totales, publicado por el usuario hletrd. El trabajo consiste en una version "abliterated" o "uncensored": se ha eliminado la direccion de rechazo por capas (capas 6 a 20, 1.955 tensores) y se han anulado los canales 1031 y 189, con el objetivo de reducir la tasa de rechazo ante peticiones que el modelo original declinaria.

El modelo esta orientado a generacion de texto conversacional en coreano e ingles, se distribuye bajo licencia Apache 2.0 y esta pensado para ejecutarse con llama.cpp. Requiere el fork de CUDA de KRAFTON (rama `raon-1-mini`, commit `e1647091` o posterior), lo que condiciona su despliegue. La relevancia practica esta en ofrecer una alternativa cuantizada (de Q8_0 a Q2_K) que cabe en GPU de consumo en sus variantes mas comprimidas, con datos de fidelidad frente al BF16 original.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | MoE (Mixture of Experts), transformer; detalles de capas y expertos no disponibles |
| Parametros totales | 28.783.231.402 (segun metadatos del Hub) |
| Parametros activos | no disponible |
| Longitud de contexto | no disponible (el ejemplo de ejecucion usa `-c 32768`) |
| Tipos de cuantizacion | Q8_0, Q6_K, Q5_K_M, Q4_K_M, Q4_K_S, IQ4_XS, Q3_K_M, Q2_K (con imatrix) |
| Idiomas soportados | coreano (ko), ingles (en) |
| Licencia | Apache 2.0 |
| Formato de pesos | GGUF (llama.cpp) |

## Arquitectura y entrenamiento

El modelo base es KRAFTON/Raon-1-mini, una arquitectura MoE segun las etiquetas del repositorio. Los metadatos del Hub indican 28.783.231.402 parametros totales; el numero de expertos, la dimension de las capas y los parametros activos por token no estan disponibles en la informacion proporcionada. Tampoco se detallan el volumen de tokens de entrenamiento, la composicion del dataset ni si hubo etapas de RLHF o DPO.

La innovacion principal de esta publicacion es el proceso de abliteration: se ha eliminado la direccion de rechazo por capas en las capas 6 a 20, afectando a 1.955 tensores, y se han anulado los canales 1031 y 189. Las cuantizaciones se han generado con una matriz de importancia (`Raon-1-mini-Uncensored.imatrix`, 164,21 MB) para reducir el error de cuantizacion. El autor publica metricas de divergencia KL y acuerdo top-1 frente al BF16 original, ademas de tasas de rechazo en HarmBench-200 y Alpaca-100.

## Capacidades

- Generacion de texto conversacional multi-turno en coreano e ingles.
- Razonamiento y respuestas de tipo instructivo, segun el pipeline `text-generation` y la etiqueta `conversational`.
- Comportamiento "uncensored": la abliteration reduce los rechazos ante peticiones que el modelo base declinaria (0,0% de rechazo en HarmBench-200 y Alpaca-100 en todas las cuantizaciones).
- Compatibilidad con endpoints y con llama.cpp mediante el fork de KRAFTON.
- No se documentan capacidades de vision, audio, tool calling ni modo de razonamiento explicito (thinking) en la informacion disponible.

## Casos de uso

- Investigacion sobre alineacion y seguridad: el modelo permite estudiar como la eliminacion de la direccion de rechazo afecta a la utilidad y a la tasa de rechazo, con metricas publicadas de KL y top-1 frente al BF16.
- Evaluacion comparativa de cuantizaciones: los datos de KL y acuerdo top-1 por cuantizacion permiten elegir el compromiso tamano/calidad (por ejemplo, Q4_K_M con 19,69 GB y 91,75% de top-1 en Wiki frente a Q8_0 con 30,69 GB y 95,23%).
- Despliegue local en GPU de consumo: las variantes IQ4_XS (16,21 GB), Q3_K_M (15,34 GB) y Q2_K (13,14 GB) permiten ejecutar un MoE de ~28,8B en tarjetas de 16-24 GB.
- Generacion de texto en coreano e ingles: util para tareas conversacionales y de redaccion en ambos idiomas.
- Experimentacion en pipelines de llama.cpp: el modelo sirve para probar el fork de CUDA de KRAFTON y la integracion con `llama-server` y `--jinja`.
- Analisis de robustez frente a cuantizacion agresiva: Q2_K muestra una caida notable (79,37% de top-1 en Wiki, KL 0,280896), lo que lo hace util como caso de estudio de degradacion.

## Benchmarks y rendimiento

Metricas publicadas por el autor (KL y top-1 frente al BF16 original; respuestas de 33 items; rechazo en HarmBench-200 / Alpaca-100 con thinking desactivado):

| Cuantizacion | Tamano | Wiki KL / top-1 | Chat KL / top-1 | Held KL / top-1 | Ans | HB / Alp |
|---|---:|---|---|---|---:|---:|
| Q8_0 | 30,69 GB | 0,012310 / 95,23% | 0,009899 / 95,98% | 0,006364 / 96,16% | 32/33 | 0,0% / 0,0% |
| Q6_K | 25,84 GB | 0,017447 / 94,08% | 0,012158 / 95,77% | 0,008316 / 95,33% | 32/33 | 0,0% / 0,0% |
| Q5_K_M | 22,18 GB | 0,026520 / 93,31% | 0,014079 / 95,02% | 0,010392 / 94,72% | 32/33 | 0,0% / 0,0% |
| Q4_K_M | 19,69 GB | 0,045793 / 91,75% | 0,020167 / 93,59% | 0,016603 / 93,20% | 32/33 | 0,0% / 0,0% |
| Q4_K_S | 18,68 GB | 0,047628 / 91,48% | 0,020802 / 93,82% | 0,017451 / 93,37% | 32/33 | 0,0% / 0,0% |
| IQ4_XS | 16,21 GB | 0,073649 / 89,31% | 0,027501 / 92,31% | 0,027526 / 91,69% | 32/33 | 0,0% / 0,0% |
| Q3_K_M | 15,34 GB | 0,121533 / 86,43% | 0,039828 / 91,41% | 0,044974 / 89,75% | 32/33 | 0,0% / 0,0% |
| Q2_K | 13,14 GB | 0,280896 / 79,37% | 0,094192 / 86,43% | 0,125588 / 82,77% | 32/33 | 0,0% / 0,0% |

No se han publicado resultados de benchmarks estandar (MMLU, HumanEval, GSM8K) en la informacion disponible.

## Requisitos de hardware

- VRAM estimada para inferencia: aproximadamente el tamano del archivo GGUF mas el overhead de contexto. Q8_0 requiere ~31 GB; Q6_K ~26 GB; Q5_K_M ~22 GB; Q4_K_M ~20 GB; Q4_K_S ~19 GB; IQ4_XS ~16 GB; Q3_K_M ~15 GB; Q2_K ~13 GB.
- GPU recomendadas: A100 40/80 GB o H100 para Q8_0 y Q6_K; RTX 4090 (24 GB) para Q5_K_M, Q4_K_M, Q4_K_S e IQ4_XS; GPUs de 16 GB (RTX 4080, RTX 4060 Ti 16 GB) para IQ4_XS, Q3_K_M y Q2_K.
- Cabe en GPU de consumo en las cuantizaciones de 4 bits o inferiores, siempre que se anada margen para el contexto (el ejemplo usa `-c 32768`).
- Opciones de despliegue: llama.cpp con el fork de CUDA de KRAFTON (rama `raon-1-mini`, commit `e1647091` o posterior), compilado con `-DGGML_CUDA=ON`; servidor mediante `llama-server -m <archivo>.gguf --jinja -ngl 99 -c 32768`. No se documenta soporte en vLLM, TGI ni Ollama.
- Latencia y throughput: no disponibles.

## Comparativa con modelos similares

No se dispone de datos de modelos comparables en la informacion proporcionada. La unica referencia directa es el modelo base KRAFTON/Raon-1-mini en BF16, frente al cual se miden las metricas de KL y top-1 de la tabla anterior.

| Modelo | Parametros | Contexto | Licencia | Formato | Notas |
|---|---|---|---|---|---|
| hletrd/Raon-1-mini-Uncensored-GGUF | 28,78B totales (MoE) | no disponible | Apache 2.0 | GGUF | Abliterated, cuantizaciones Q8_0 a Q2_K |
| KRAFTON/Raon-1-mini | 28,78B totales (MoE) | no disponible | no disponible | no disponible | Modelo base en BF16; referencia de las metricas KL/top-1 |
| Alternativas de mismo tamano | no disponible | no disponible | no disponible | no disponible | Sin datos en la informacion proporcionada |

## Limitaciones y advertencias

- La abliteration elimina deliberadamente el comportamiento de rechazo: el modelo puede generar contenido danino, ilegal o inseguro. No es apto para produccion sin filtros externos.
- Riesgo de alucinacion no cuantificado; no hay benchmarks de fidelidad factual en la informacion disponible.
- Solo se declaran coreano e ingles; el rendimiento en otros idiomas no esta documentado.
- Requiere un fork especifico de llama.cpp (krafton-ai/llama.cpp, rama `raon-1-mini`), lo que limita la portabilidad frente a llama.cpp estandar, vLLM u Ollama.
- Las cuantizaciones bajas degradan notablemente la fidelidad: Q2_K cae a 79,37% de top-1 en Wiki y Q3_K_M a 86,43%, frente al 95,23% de Q8_0.
- La licencia Apache 2.0 permite uso comercial, pero el modelo base KRAFTON/Raon-1-mini tiene condiciones no detalladas en la informacion disponible; conviene verificar la licencia del modelo base antes de uso comercial.
- El repositorio ocupa 161,9 GB por incluir todas las cuantizaciones; la descarga debe hacerse de archivos individuales.
- No se documentan parametros activos ni longitud de contexto oficial, lo que dificulta planificar el dimensionamiento de memoria.

## Enlaces

- Repositorio Hugging Face: https://huggingface.co/hletrd/Raon-1-mini-Uncensored-GGUF
- Modelo base: https://huggingface.co/KRAFTON/Raon-1-mini
- Fork de llama.cpp: https://github.com/krafton-ai/llama.cpp
- BENCHMARKS.md: https://huggingface.co/hletrd/Raon-1-mini-Uncensored-GGUF/blob/main/BENCHMARKS.md
- Grafico de KL medio: https://huggingface.co/hletrd/Raon-1-mini-Uncensored-GGUF/resolve/main/accuracy-mean-kl-dark.png
- Grafico de acuerdo top-1: https://huggingface.co/hletrd/Raon-1-mini-Uncensored-GGUF/resolve/main/accuracy-top1-dark.png
