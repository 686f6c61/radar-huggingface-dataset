# calvoseko/minigolfo-mezcla-final-s101

## Resumen

Minigolfo mezcla final s101 es un modelo de lenguaje de la familia Minigolfo, desarrollada por el usuario calvoseko en el contexto de la competición Parametro Golfo (repositorio cervanteslabs/parametro-golfo). Se trata de una variante experimental del modelo base `minigolfo-frases-compuerta-s101` en la que el corte final de entrenamiento (ck_100) combina dos redes neuronales: el 90 % de los pesos del corte final original y el 10 % de los pesos del corte anterior (ck_075), calculando dos distribuciones por token y combinándolas antes de puntuar.

El objetivo es reducir la pérdida de bits por byte (BPB) en la tarea de modelado de lenguaje en español y lenguas cooficiales del Estado (es, ca, gl, eu). Según la model card, esta mezcla alcanza 0,939522 BPB en la prueba pública v1.2 de 600 documentos, frente a 0,940893 BPB de la versión de una sola red. Los cuatro cortes intermedios (ck_010, ck_025, ck_050, ck_075) no se modifican respecto a la trayectoria original.

El modelo es relevante como ejemplo de técnica de *weight averaging* o *model soup* aplicada solo al checkpoint final de un entrenamiento, con verificación de huellas SHA-256 y scripts de reproducción independientes. Su licencia es Apache 2.0 y los pesos están en formato safetensors con código personalizado (`custom_code`).

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer con código personalizado (`custom_code`); incluye tablas de n-gramas, índice de frases de 500.000 filas de entrenamiento y una compuerta de 483 parámetros |
| Parametros totales | No disponible (el repositorio ocupa 25,1 GB; se mencionan 463 tensores propios de la segunda red, pero no el recuento total de parámetros) |
| Parametros activos | No aplica (no es MoE) |
| Longitud de contexto | No disponible |
| Tipos de cuantizacion | No disponible (la model card recomienda evaluar en float32) |
| Idiomas soportados | Español (es), catalán (ca), gallego (gl), euskera (eu) |
| Licencia | Apache 2.0 |
| Formato de pesos | safetensors (`model.safetensors` al 100 % y `previous.safetensors` al 75 %), más código, configuración y tokenizador oficial |

## Arquitectura y entrenamiento

La arquitectura combina una red neuronal transformer con componentes no neuronales: tablas de n-gramas, un índice de frases construido sobre las 500.000 filas del conjunto de entrenamiento y una compuerta de 483 parámetros. En el corte final se cargan dos redes: la principal (`model.safetensors`, 100 % del corte final) y la secundaria (`previous.safetensors`, 75 % del corte anterior). Ambas comparten las tablas de conteos y el índice de frases; el cargador verifica la huella de la segunda red, conserva sus 463 tensores propios y reconstruye el índice en CPU en la primera inferencia comprobando su huella. El modelo calcula dos distribuciones por token y las combina antes de puntuar.

El entrenamiento se realizó sobre el dataset `rubenfb23/parametro-golfo-train` (particionado en cuatro ficheros Parquet). No se entrenó una segunda trayectoria: la mezcla se aplica únicamente al corte final de la trayectoria original. El peso del 10 % se eligió mediante paneles de desarrollo durante el entrenamiento, usando los cortes del 25 % y del 50 %. La calibración heredada realizó dos lecturas de 1.024 filas a partir de las posiciones 191.232 y 382.464. No se documentan detalles sobre RLHF, DPO ni composición exacta del dataset más allá de su nombre y tamaño (500.000 filas).

## Capacidades

- Modelado de lenguaje y predicción de siguiente token en español, catalán, gallego y euskera.
- Evaluación de perplejidad y BPB mediante `lm_eval` con la tarea `spanislm_bpb_heldout`.
- Combinación de dos distribuciones por token (mezcla de redes) en el corte final.
- Uso de tablas de n-gramas e índice de frases para recuperación de fragmentos del entrenamiento.
- Compatibilidad con endpoints (`endpoints_compatible` según los tags del repositorio).
- No se documentan capacidades de tool calling, agentes, visión, audio ni modo de razonamiento explícito.

## Casos de uso

- Evaluación de técnicas de *model soup* en competiciones de modelado de lenguaje: el modelo sirve como referencia reproducible para medir el efecto de promediar el corte final con el anterior (0,939522 BPB frente a 0,940893 BPB).
- Investigación en modelos de lenguaje para lenguas ibéricas: cubre es, ca, gl y eu, lo que permite estudiar el comportamiento multilingüe en un mismo checkpoint.
- Reproducción de experimentos con verificación de integridad: los scripts permiten reconstruir la exportación original de tres ficheros y comprobar huellas SHA-256, adecuado para auditorías de resultados.
- Benchmarking de pérdida de bits por byte: integrable en pipelines de `lm_eval` para comparar checkpoints intermedios (ck_010, ck_025, ck_050, ck_075, ck_100) en la tarea `spanislm_bpb_heldout`.
- Estudio de arquitecturas híbridas con n-gramas y compuertas: la combinación de red neuronal, tablas de n-gramas e índice de frases permite analizar el impacto de componentes no neuronales en la perplejidad.
- Evaluación offline en entornos sin red: con `HF_HUB_OFFLINE=1` y la caché preparada, se puede ejecutar la evaluación en clústeres aislados con GPU de 24 GB y 32 GB de RAM.

## Benchmarks y rendimiento

| Corte | Predicción | BPB ponderado |
|---|---|---:|
| ck_010 | Una red, sin cambios | 1,172450 |
| ck_025 | Una red, sin cambios | 1,046559 |
| ck_050 | Una red, sin cambios | 0,987607 |
| ck_075 | Una red, sin cambios | 0,957218 |
| ck_100 | 90 % del corte final y 10 % del anterior | 0,939522 |

La model card indica además 0,939521719347 BPB en la prueba pública v1.2 de 600 documentos para la mezcla, frente a 0,940892941492 BPB con una sola red. No se han publicado resultados de MMLU, HumanEval, GSM8K ni otros benchmarks estándar en la información disponible.

## Requisitos de hardware

- VRAM estimada para inferencia: no disponible de forma explícita; el repositorio ocupa 25,1 GB y la evaluación recomendada usa `dtype=float32`.
- GPU recomendada: una GPU de 24 GB (según la model card) y al menos 32 GB de RAM del sistema.
- Cabe en GPU de consumo de 24 GB (por ejemplo, RTX 3090 o RTX 4090) con los requisitos de RAM indicados.
- Opciones de despliegue: `transformers` 4.57.6 con `trust_remote_code=True`, `lm_eval[hf]` 0.4.13, `huggingface_hub` 0.36.2, PyArrow 27.0.0, NumPy 2.3.5 y safetensors. No se documentan opciones de vLLM, llama.cpp, Ollama ni TGI.
- Latencia y throughput: no disponibles. La evaluación se ejecuta con `--batch_size 2`.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | BPB / rendimiento | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| minigolfo-mezcla-final-s101 | No disponible | No disponible | 0,939522 BPB (prueba pública v1.2) | Apache 2.0 | Hugging Face, repo de 25,1 GB |
| minigolfo-frases-compuerta-s101 (una red) | No disponible | No disponible | 0,940893 BPB (prueba pública v1.2) | Apache 2.0 | Hugging Face |
| Otros modelos comparables | No disponible | No disponible | No disponible | No disponible | No disponible |

No se dispone de información sobre modelos alternativos de la misma categoría en la documentación proporcionada.

## Limitaciones y advertencias

- La admisión de esta mezcla y su reproducción independiente dependen del equipo de la competición; los resultados no están validados externamente.
- La búsqueda de frases puede reproducir fragmentos del conjunto de entrenamiento, con el consiguiente riesgo de memorización y fuga de datos.
- El modelo requiere `trust_remote_code=True`; la model card recomienda revisar antes el código personalizado en la revisión fijada.
- La revisión debe fijarse con el identificador de 40 caracteres en `envio.json`; no se garantiza la reproducibilidad sin fijar la revisión.
- La evaluación en float32 y con dos redes implica un consumo de memoria elevado (25,1 GB de repositorio, GPU de 24 GB y 32 GB de RAM).
- No se documentan sesgos conocidos, limitaciones de contexto ni riesgos de alucinación específicos.
- No se documenta el número de parámetros totales ni la longitud de contexto máxima, lo que dificulta estimar el coste de producción.
- La licencia Apache 2.0 permite uso comercial, pero las atribuciones deben respetarse según el fichero NOTICE.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/calvoseko/minigolfo-mezcla-final-s101
- Versión de una red (base): https://huggingface.co/calvoseko/minigolfo-frases-compuerta-s101/tree/0e4ca9cbc8262019cdfe802761550058a1fb56ed
- Dataset de entrenamiento: https://huggingface.co/datasets/rubenfb23/parametro-golfo-train
- Repositorio de la competición (PR 284): https://github.com/cervanteslabs/parametro-golfo/pull/284
- Pesos públicos del componente (PR 267): https://github.com/cervanteslabs/parametro-golfo/pull/267
- Scripts de reproducción: https://github.com/CalvoSeko/parametro-golfo/tree/experimento/mezcla-final-s101/experimentos/mezcla-final-s101
