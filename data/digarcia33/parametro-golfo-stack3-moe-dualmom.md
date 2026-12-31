# digarcia33/parametro-golfo-stack3-moe-dualmom

## Resumen

`parametro-golfo-stack3-moe-dualmom` es un modelo de lenguaje causal entrenado desde cero por digarcia33 dentro del proyecto Parámetro golfo (etapa Minigolfo) de CervantesLabs. Se trata de una variante de arquitectura MoE con mecanismo de atención dual («dualmom»), con 188.281.382 parámetros totales, orientada a las lenguas peninsulares del Estado español: castellano, catalán, gallego y euskera.

El modelo se entrenó con 1.000 millones de tokens del conjunto `rubenfb23/parametro-golfo-train` y un presupuesto de cómputo de 2,9293e+17 FLOPs (6ND), equivalente al 97,64 % del presupuesto Minigolfo de 3×10¹⁷ FLOPs. El entrenamiento se realizó en una única NVIDIA GeForce RTX 5090 durante 1,992 GPU-horas, con semilla 101. El repositorio publica cinco checkpoints intermedios (`ck_010`, `ck_025`, `ck_050`, `ck_075`, `ck_100`) y ocupa 3,8 GB.

Su relevancia es fundamentalmente experimental: demuestra que es posible entrenar un modelo MoE plurilingüe específico para lenguas minorizadas del Estado español con presupuesto de compute reducido y hardware de consumo, y publica una curva de evaluación BPB held-out por checkpoint que permite analizar la dinámica de convergencia por idioma. No obstante, no hay información sobre datos de instrucción, benchmarks de tareas ni pipeline declarado.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer causal MoE con atención dual («dualmom»); código e implementación en repositorio externo |
| Parametros totales | 188.281.382 |
| Parametros activos | no disponible |
| Longitud de contexto | no disponible |
| Tipos de cuantizacion | no disponible (pesos publicados en safetensors; sin GGUF declarado) |
| Idiomas soportados | es, ca, gl, eu |
| Licencia | Apache 2.0 |
| Formato de pesos | safetensors (con `auto_map` personalizado que requiere `trust_remote_code=True`) |
| Tokens de entrenamiento | 1.000.000.000 |
| Cómputo de entrenamiento (6ND) | 2,9293e+17 FLOPs |
| Hardware de entrenamiento | NVIDIA GeForce RTX 5090 (1,992 GPU-h) |
| Semilla | 101 |
| Checkpoints | ck_010, ck_025, ck_050, ck_075, ck_100 |

## Arquitectura y entrenamiento

No hay información detallada en la model card sobre el número de capas, dimensión del modelo, número de expertos, top-k de enrutamiento ni diseño concreto del mecanismo de atención dual. La única descripción disponible es el identificador `stack3-moe-dualmom`, que indica una arquitectura MoE con atención dual, y la referencia al código en el repositorio `DAG00DAG33/parametro-golfo` (commit `1e946506dc1d1258193a4ae4902b3f9c6a2c7ae5`). Cada checkpoint incluye un `auto_map` personalizado de Hugging Face, por lo que la carga requiere `trust_remote_code=True`.

El entrenamiento se realizó desde cero (no se menciona inicialización desde modelo preexistente) con 1.000 millones de tokens del dataset `rubenfb23/parametro-golfo-train` (revisión `afaac338583a34e7437504a26f2bfb12f7424285`). El presupuesto de cómputo se especifica como 2,9293e+17 FLOPs según la aproximación 6ND, el 97,64 % del presupuesto Minigolfo de 3×10¹⁷ FLOPs. No se menciona RLHF, DPO, SFT ni ningún entrenamiento de instrucción posterior: se trata de un modelo de pretraining puro. Se publicó una evaluación oficial de BPB held-out v1.2 con `prefix_token_id=1`.

## Capacidades

- Modelo de lenguaje causal para generación y puntuación (perplejidad/BPB) de texto en castellano, catalán, gallego y euskera.
- Evaluado oficialmente en tareas de modelado de lenguaje mediante BPB held-out por idioma; el checkpoint final obtiene 0,9277 BPB en castellano, 1,0175 en catalán, 1,0784 en gallego y 1,1674 en euskera.
- Al ser un modelo de pretraining sin instrucción, no consta soporte de instrucciones, tool calling, function calling ni comportamiento de agente.
- No consta soporte de visión, audio, modo de razonamiento explícito ni etiquetas think.
- Capacidad multilingüe limitada a los cuatro idiomas declarados (es, ca, gl, eu); no se documentan capacidades en otros idiomas.
- Requiere `trust_remote_code=True` para cargar la implementación personalizada de la arquitectura.

## Casos de uso

- Investigación en dinámica de entrenamiento: los cinco checkpoints intermedios y la tabla oficial de BPB held-out permiten estudiar la convergencia por idioma y la evolución de la pérdida de compresión durante el pretraining.
- Modelado de lenguaje para lenguas minorizadas: el modelo proporciona una base entrenada específicamente para euskera, gallego y catalán, con datos de evaluación BPB propios, útil para experimentos de adaptación a estos idiomas.
- Análisis de arquitecturas MoE con atención dual: el repositorio de código y los checkpoints permiten reproducir y comparar el diseño «dualmom» frente a alternativas de la etapa Minigolfo.
- Punto de partida para fine-tuning supervisado (SFT): al ser un modelo causal de 188 millones de parámetros, puede adaptarse en una sola GPU de consumo para tareas específicas en los cuatro idiomas, aunque no se han publicado datos de calidad tras SFT.
- Evaluación de compresión de texto por idioma: la métrica BPB permite usar el modelo como referencia en benchmarks de compresión o puntuación de textos en es, ca, gl y eu.
- Docencia y experimentación en hardware de consumo: su tamaño (repositorio de 3,8 GB) y el hecho de haberse entrenado en una RTX 5090 lo hacen apto para laboratorios de formación con una sola GPU.

## Benchmarks y rendimiento

Evaluación oficial BPB held-out v1.2 (`prefix_token_id=1`):

| Corte | ES | CA | GL | EU | BPB ponderado |
|---|:---:|:---:|:---:|:---:|:---:|
| ck_010 | 1,0699 | 1,1960 | 1,2552 | 1,3859 | 1,1954 |
| ck_025 | 1,0156 | 1,1304 | 1,1893 | 1,3025 | 1,1307 |
| ck_050 | 0,9677 | 1,0701 | 1,1294 | 1,2341 | 1,0738 |
| ck_075 | 0,9527 | 1,0485 | 1,1087 | 1,2049 | 1,0535 |
| ck_100 | 0,9277 | 1,0175 | 1,0784 | 1,1674 | 1,0237 |

No se han publicado resultados de MMLU, HumanEval, GSM8K ni otros benchmarks de tareas en la información disponible. No se proporcionan comparativas con modelos similares en la model card.

## Requisitos de hardware

- VRAM estimada para inferencia: no se indica en la model card. Con 188.281.382 parámetros y pesos en safetensors, en precisión completa (fp32) serían aproximadamente 0,75 GB y en bf16/fp16 unos 0,38 GB; la memoria real dependerá de los parámetros activos MoE, no disponibles.
- GPU recomendadas: no consta recomendación oficial; el entrenamiento se realizó en una NVIDIA GeForce RTX 5090 (1,992 GPU-h), lo que indica que cabe y se entrena/infiere en una GPU de consumo de gama alta.
- Hardware de consumo: por tamaño de modelo, cabe en cualquier GPU con varios GB de VRAM; el requisito real viene determinado por la implementación personalizada (`trust_remote_code`) y el posible coste de memoria de la atención dual, que no está documentado.
- Opciones de despliegue: no se listan; al usar `auto_map` personalizado, la vía documentada es la carga vía `transformers` con `trust_remote_code=True`. No consta soporte de vLLM, llama.cpp, Ollama ni TGI ni conversión a GGUF.
- Latencia y throughput: no disponibles.

## Comparativa con modelos similares

| Modelo | Parámetros | Contexto | Benchmarks publicados | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| parametro-golfo-stack3-moe-dualmom | 188.281.382 | no disponible | BPB held-out v1.2 (tabla arriba) | Apache 2.0 | Hugging Face |
| Otros modelos de la etapa Minigolfo | no disponible | no disponible | no disponible | no disponible | no disponible |
| Alternativas comparables | no disponible | no disponible | no disponible | no disponible | no disponible |

No se dispone de datos de modelos comparables de la misma categoría en la información proporcionada.

## Limitaciones y advertencias

- Modelo de pretraining sin instrucción ni alineación: no está diseñado para seguir instrucciones, mantener conversaciones ni ejecutar tool calling, y es probable que genere continuaciones de texto sin control de formato.
- Riesgo de alucinación: no se ha documentado ni mitigado con RLHF/DPO; no debe usarse en producción sin fine-tuning y evaluación posteriores.
- Desequilibrio entre idiomas: el BPB del euskera (1,1674) es notablemente peor que el del castellano (0,9277) en el checkpoint final.
- No se documenta la longitud de contexto, lo que impide conocer límites máximos de entrada; los flujos de agente sobre el modelo no están soportados.
- Requiere `trust_remote_code=True`, lo que implica ejecutar código arbitrario del repositorio; revisar el código del `auto_map` antes de cargarlo.
- No se especifican tokens activos por token ni configuración MoE, por lo que el coste real de inferencia no se puede estimar con precisión.
- Licencia Apache 2.0 permisible para uso comercial, pero el autor no ofrece garantías ni documentación de uso en producción.
- El modelo no consta en ningún pipeline de Hugging Face y no tiene descargas ni likes en el momento de la captura.

## Enlaces

- Hugging Face: https://huggingface.co/digarcia33/parametro-golfo-stack3-moe-dualmom
- Repositorio de código: https://github.com/DAG00DAG33/parametro-golfo/commit/1e946506dc1d1258193a4ae4902b3f9c6a2c7ae5
- Proyecto Parámetro golfo: https://github.com/cervanteslabs/parametro-golfo
- Dataset de entrenamiento: rubenfb23/parametro-golfo-train (revisión `afaac338583a34e7437504a26f2bfb12f7424285`)
