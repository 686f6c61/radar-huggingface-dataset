# abooka8/ITER-5-Looped-50M-Bench

## Resumen

ITER-5 Looped 50M Bench es un banco de pruebas de investigación publicado por el usuario abooka8 en Hugging Face, compuesto por 26 checkpoints entrenados desde cero con una arquitectura de transformer con bucle (*looped transformer*), en la que un núcleo compartido se aplica K veces sobre la misma entrada. El objetivo no es ofrecer un modelo de producción, sino medir de forma controlada el efecto de la profundidad por bucle (*looped depth*) en modelos pequeños de en torno a 50 millones de parámetros.

Todos los checkpoints se entrenaron durante 10.000 pasos (dos pares adicionales a 20.000 pasos) sobre texto en inglés y ruso con un vocabulario BPE propio de 32.000 tokens, y se evaluaron sobre una suite congelada de 672 tareas algorítmicas sintéticas (`py_trace`, `bool_parens` y `kv_hop`, con saltos de 4 a 16). El diseño experimental incluye 6 semillas por brazo (K=1, K=2, isoparamétrico K=1 y deep K=1), lo que permite comparaciones emparejadas con significancia estadística.

Su relevancia actual es metodológica: es un ejemplo reproducible de cómo aislar el efecto de la profundidad computacional frente al número de parámetros en modelos de lenguaje pequeños, con pesos en safetensors FP16, un tokenizador propio y scripts de inferencia incluidos en el repositorio.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer con bucle (looped transformer): núcleo compartido aplicado K veces |
| Parametros totales | 50.926.080 (brazos `50m_k1`, `50m_k2`); 51.471.360 (`50m_isoparam_k1`); 62.481.408 (`50m_deep_k1`) |
| Parametros activos | No aplica (no es MoE) |
| Longitud de contexto | No disponible |
| Tipos de cuantizacion | No disponible (los checkpoints se publican en FP16 safetensors) |
| Idiomas soportados | Inglés y ruso (en, ru) |
| Licencia | Apache 2.0 |
| Formato de pesos | safetensors (FP16) |

## Arquitectura y entrenamiento

La arquitectura es un transformer con bucle: en lugar de apilar K bloques distintos, se reutiliza un mismo núcleo y se aplica K veces sobre la representación, de modo que la profundidad efectiva aumenta sin incrementar el número de parámetros. El brazo `50m_k2` mantiene exactamente los mismos 50.926.080 parámetros que `50m_k1` y ejecuta dos pasadas por el núcleo; `50m_isoparam_k1` iguala el coste de parámetros del bucle K=2 con un único paso (51.471.360 parámetros) y `50m_deep_k1` es un modelo más grande de un solo paso (62.481.408 parámetros). El vocabulario es un BPE de 32.000 tokens entrenado específicamente sobre texto en inglés y ruso.

El entrenamiento parte de cero (sin preentrenamiento previo) durante 10.000 pasos por ejecución, con 6 semillas (0 a 5) para cada uno de los cuatro brazos, más dos ejecuciones adicionales de 20.000 pasos con semilla 0 (K=2 y deep K=1), lo que suma 26 checkpoints. La evaluación se realizó sobre una suite congelada de 672 tareas algorítmicas (`py_trace`, `bool_parens`, `kv_hop`, 224 instancias cada una, saltos de 4 a 16, semilla 20261229), y se publican tests emparejados con corrección de Holm. No se documenta en la información disponible el uso de RLHF, DPO ni otras etapas de alineamiento.

## Capacidades

- Generación de texto autoregresiva con tokenizador propio BPE de 32.000 tokens.
- Modelado de lenguaje en inglés y ruso.
- Evaluación controlada de razonamiento algorítmico sobre tres tareas sintéticas: trazas de Python (`py_trace`), balanceo de paréntesis booleanos (`bool_parens`) y saltos de pares clave-valor (`kv_hop`).
- Ejecución configurable del número de pasos del bucle (K) mediante sobrescritura de flag en el script de demo, útil para ablaciones de profundidad.
- Verificación de integridad de los pesos (comprobación de digest) y carga estricta de checkpoints en el script incluido.
- No dispone de soporte documentado de tool calling, function calling, modo agente, visión, audio ni modo de razonamiento extendido.

## Casos de uso

- Investigación sobre profundidad frente a parámetros: comparar `50m_k1`, `50m_k2`, `50m_isoparam_k1` y `50m_deep_k1` permite aislar el efecto de repetir el núcleo frente a ampliar el modelo, usando los CSVs de resultados y los tests emparejados publicados.
- Estudios de reproducibilidad y variabilidad entre semillas: las 6 semillas por brazo con intervalos estándar permiten calibrar la varianza entre ejecuciones de entrenamiento.
- Ablaciones de número de pasos del bucle: el script `demo_50m.py` admite `--k` para probar K=1, K=2 u otros valores sobre los pesos entrenados y medir el impacto en logits y generación.
- Validación de pipelines de exportación a FP16: la reejecución publicada sobre los 26 exports permite comprobar si la conversión a FP16 altera las predicciones (se documentan cambios en 3 de 26 checkpoints).
- Benchmarking de tareas algorítmicas sintéticas: reutilizar la suite congelada (huella `8a383dfd9bd5ae1c259c989fa34dc5643a6efe5f77991f61dbc38e253a8e7c51`) como referencia para evaluar modelos pequeños en tareas de traza y memoria de trabajo.
- Prototipado educativo de transformer con bucle: el repositorio incluye la arquitectura en Python, el tokenizador, el manifiesto de pesos y los requisitos, lo que facilita usarlo como material docente sobre pesos compartidos y depth completo.

## Benchmarks y rendimiento

Resultados medios de 6 semillas a 10.000 pasos sobre la suite de 672 tareas:

| Brazo | Semillas | Parámetros | Val NLL (EN+RU) | NLL 672 tareas | Precisión 672 tareas |
|---|---:|---:|---:|---:|---:|
| `50m_k1` | 6 | 50.926.080 | 2,8555 ± 0,0019 | 2,2925 ± 0,0371 | 23,8 % ± 0,1 pts |
| `50m_k2` | 6 | 50.926.080 | 2,8407 ± 0,0029 | 2,2517 ± 0,0306 | 24,1 % ± 0,2 pts |
| `50m_isoparam_k1` | 6 | 51.471.360 | 2,8472 ± 0,0005 | 2,2218 ± 0,0297 | 24,4 % ± 0,2 pts |
| `50m_deep_k1` | 6 | 62.481.408 | 2,8309 ± 0,0024 | 2,2473 ± 0,0628 | 24,8 % ± 0,4 pts |

Comparaciones emparejadas destacadas por el autor:

- K=2 reduce la NLL de validación en 0,01485 frente a K=1 con los mismos 50.926.080 parámetros (t emparejada = -4,63; p bilateral = 0,0057; p ajustada de Holm = 0,0228).
- K=2 consume más cómputo; la diferencia frente al brazo isoparamétrico de 51,47 M no alcanza significancia (p ajustada = 0,1346).
- La mejora de precisión de K=2 sobre K=1 en la suite sintética es de +0,25 puntos porcentuales (p ajustada = 0,659).
- Tras la conversión a FP16, 23 de 26 checkpoints mantienen el recuento agregado de aciertos; la diferencia máxima de NLL fue de 0,0004.

## Requisitos de hardware

- Los modelos son de ~51-62 M de parámetros: en FP16 ocupan aproximadamente 100-125 MB de pesos, por lo que caben con holgura en cualquier GPU de consumo y también en CPU.
- La reejecución de FP16 documentada por el autor se realizó en una Tesla V100 con autocast de FP16.
- El tamaño total del repositorio es de 2,8 GB, correspondiente a los 26 checkpoints; para inferencia basta descargar los `.py`, `tokenizer.json`, `requirements.txt`, `weights/manifest.json` y un único safetensors.
- Opciones de despliegue: el repositorio usa una librería `custom` con PyTorch y el script `demo_50m.py`; la información disponible no documenta soporte directo en vLLM, llama.cpp, Ollama ni TGI.
- Latencia y throughput no están disponibles en la información proporcionada.

## Comparativa con modelos similares

No se han publicado comparaciones frente a modelos externos en la información disponible. La comparación interna del banco de pruebas es la siguiente:

| Modelo | Parámetros | Bucle K | Val NLL (EN+RU) | Precisión 672 tareas | Licencia |
|---|---:|---:|---:|---:|---|
| `50m_k1` | 50.926.080 | 1 | 2,8555 | 23,8 % | Apache 2.0 |
| `50m_k2` | 50.926.080 | 2 | 2,8407 | 24,1 % | Apache 2.0 |
| `50m_isoparam_k1` | 51.471.360 | 1 | 2,8472 | 24,4 % | Apache 2.0 |
| `50m_deep_k1` | 62.481.408 | 1 | 2,8309 | 24,8 % | Apache 2.0 |

## Limitaciones y advertencias

- Los propios autores advierten de que estos modelos de investigación tienen una precisión algorítmica limitada y no son adecuados para responder preguntas de forma fiable.
- La precisión en la suite de 672 tareas se sitúa en torno al 24 %, lejos de niveles utilizables en producción.
- La conversión a FP16 puede alterar los logits (diferencia máxima de NLL documentada de 0,0004) y modificar predicciones individuales aunque el recuento agregado coincida; 3 de 26 checkpoints cambiaron su número de aciertos.
- No hay datos publicados sobre sesgos, toxicidad ni rendimiento en contextos de longitud mayor a la entrenada; la longitud de contexto no está disponible.
- Los idiomas soportados son únicamente inglés y ruso; no hay evidencia de capacidades multilingües adicionales.
- La licencia Apache 2.0 permite uso comercial, pero no hay garantía de calidad ni de robustez para entornos productivos.
- La arquitectura y la carga requieren el código Python propio del repositorio; no existe integración documentada con servidores de inferencia estándar.

## Enlaces

- Hugging Face: https://huggingface.co/abooka8/ITER-5-Looped-50M-Bench
- Manifiesto de pesos: https://huggingface.co/abooka8/ITER-5-Looped-50M-Bench/blob/main/weights/manifest.json
- Comparaciones emparejadas: https://huggingface.co/abooka8/ITER-5-Looped-50M-Bench/blob/main/50m_pairs.csv
- Resultados por ejecución: https://huggingface.co/abooka8/ITER-5-Looped-50M-Bench/blob/main/50m_all26.csv
- Reejecución en FP16: https://huggingface.co/abooka8/ITER-5-Looped-50M-Bench/blob/main/fp16_recheck.csv
- Script de demo: https://huggingface.co/abooka8/ITER-5-Looped-50M-Bench/blob/main/demo_50m.py
