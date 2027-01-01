# hsilvosa/minigolfo-mhc-swa-engram-56m-mem

## Resumen

minigolfo-mhc-swa-engram-56m-mem es un envío al leaderboard Minigolfo del proyecto parametro-golfo (cervanteslabs/parametro-golfo), desarrollado por el usuario hsilvosa. Se trata de un modelo de lenguaje de tipo Mixture of Experts (MoE) con 1.984.245.173 parámetros totales y 56.230.857 parámetros activos, orientado a lenguas iberorromances (castellano, catalán, gallego y euskera) y diseñado para la evaluación en el benchmark de bits por byte (BPB) sobre el dataset spanislm_bpb_heldout.

El modelo combina una red neuronal de 863.840.775 parámetros con una memoria causal no paramétrica basada en una estructura Suffix-Trie inverso exacto de hasta 20 n-gramas, almacenada en buffers enteros int16/int32 de 1.120.390.627 elementos. Esta memoria se construye exclusivamente con las filas de entrenamiento vistas hasta cada corte de checkpoint (ck_010 a ck_100), lo que constituye la innovación principal del envío: un mecanismo de recuperación exacta de continuaciones que reduce el BPB ponderado frente al modelo base PR #272 en 0,0044 puntos.

La relevancia actual del modelo radica en su enfoque híbrido entre red neuronal y memoria no paramétrica, con una compuerta bayesiana causal en línea de 8.651 parámetros que decide cuánta masa de probabilidad asignar a la memoria frente a la red. El repo ocupa 19,8 GB y los pesos se distribuyen en formato safetensors con código autocontenido (trust_remote_code=True, PyTorch puro).

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | MoE con memoria causal Suffix-Trie (Engram) y compuerta bayesiana en línea |
| Parametros totales | 1.984.245.173 (863.854.546 flotantes + 1.120.390.627 enteros int16/int32 de índice) |
| Parametros activos | 56.230.857 (56.222.206 red + 8.651 compuerta) |
| Longitud de contexto | No disponible |
| Tipos de cuantizacion | No disponible |
| Idiomas soportados | es, ca, gl, eu |
| Licencia | MIT |
| Formato de pesos | safetensors (checkpoints ck_010 a ck_100) |

## Arquitectura y entrenamiento

La arquitectura combina un transformer MoE de 56,2 millones de parámetros activos con una memoria causal no paramétrica construida sobre las filas de entrenamiento vistas hasta cada corte. La memoria se compone de tres elementos: un Suffix-Trie inverso exacto sin colisiones de profundidad 2 a 20 (almacenado en `sa_corpus`, `sa_idx` y `sa_bucket1`), consultado en O(log N) por acotación incremental en seis bandas (3g, 4g, 5g, 6g, 7g y largo 8..20g) con `min_count = 1`; una Hot-Context Cache exacta (`hot_n3..hot_n7`) indexada por `lo` para contextos frecuentes (B_c > 48, top-24 continuaciones exactas); y una compuerta bayesiana causal en línea de 8.651 parámetros que combina suavizado Dirichlet con descuento absoluto aprendido por banda, masa residual devuelta exactamente a `p_net`, racha verbatim de puntero de corpus (>= 4g) y EMAs causales aisladas por `<eos>` del log-likelihood ratio del prefijo (60 características causales procesadas por un MLP 60-64-64-7), ajustada estrictamente out-of-index.

El entrenamiento se realizó sobre el dataset `rubenfb23/parametro-golfo-train` en la revisión `afaac338583a34e7437504a26f2bfb12f7424285`, con <= 500.000 filas distintas y 767.000.000 tokens totales (267.000 filas repetidas: 265.000 de época 2 y 2.000 de calibración out-of-index en el rango [498.000, 500.000)). El cómputo total fue de 2,9303e17 FLOPs analíticos estrictos (2,9016e17 medidos con FlopCounterMode + NorMuon V4 + calibración <= 3,000e17). Las fronteras entre documentos se marcan con `<eos>=1` de forma estricta, y la memoria se construye solo con las filas vistas hasta cada corte (76.500 en ck_010, 191.200 en ck_025, 382.500 en ck_050 y 500.000 en ck_075 y ck_100).

## Capacidades

- Generación de texto y modelado de lenguaje en castellano, catalán, gallego y euskera.
- Recuperación exacta de continuaciones verbatim mediante el Suffix-Trie inverso de profundidad 2 a 20.
- Consulta eficiente de memoria en O(log N) por acotación incremental en bandas de 3 a 20 gramos.
- Combinación adaptativa de la distribución de la red neuronal con la memoria no paramétrica mediante compuerta bayesiana causal.
- Soporte de contextos frecuentes con la Hot-Context Cache (top-24 continuaciones exactas para contextos con B_c > 48).
- Modelado causal estricto con fronteras `<eos>=1` que evitan fugas entre documentos.
- Código autocontenido en PyTorch puro con `trust_remote_code=True` sin dependencias externas.
- No se documentan capacidades de razonamiento multi-paso, tool calling, visión ni modo de pensamiento.

## Casos de uso

- Modelado de lenguaje en lenguas peninsulares de baja representación: el modelo cubre castellano, catalán, gallego y euskera con resultados medidos de BPB (0,8624 en ES, 0,9360 en CA, 0,9905 en GL y 1,0681 en EU en ck_100), adecuado para experimentos de modelado de lenguaje en entornos académicos o de investigación.
- Evaluación en el leaderboard Minigolfo: el envío reproduce con código fijado (commit `hsilvosa/parametro-golfo@f3a391c387`) y conjuntos de datos verificables el resultado del leaderboard, útil para reproducibilidad de investigaciones comparativas.
- Recuperación exacta de n-gramas en corpus de referencia: el Suffix-Trie inverso de profundidad 2 a 20 permite localizar continuaciones verbatim en corpus de hasta 500.000 filas, útil en tareas de verificación de citas o detección de texto repetido.
- Investigación en memorias no paramétricas acopladas a redes neuronales: los cortes ck_010 a ck_100 permiten estudiar cómo escala el rendimiento de la memoria causal al aumentar el número de filas vistas (de 76.500 a 500.000).
- Auditoría de causalidad y fugas de información: los scripts de auditoría FP32 verifican `logsumexp_err`, `future_diff`, `max_prefix_diff` y `doc_leak` sobre secuencias reales, útil como referencia de metodología de evaluación causal.
- Análisis de lenguas minorizadas iberorromances con métricas intrínsecas por idioma: el desglose por ES, CA, GL y EU permite comparar la dificultad de modelado entre lenguas en datasets bilingües o multilingües.
- Validación de compuertas bayesianas en línea: el componente MLP 60-64-64-7 con suavizado Dirichlet y descuento absoluto puede estudiarse como ejemplo de combinación adaptativa entre distribuciones neuronales y no paramétricas.

## Benchmarks y rendimiento

Resultados de `lm_eval` v1.2 sobre `spanislm_bpb_heldout` con ventana 1000 (BPB, menor es mejor):

| Corte | Filas vistas en índice | ES | CA | GL | EU | Ponderado | Δ vs #272 |
|---|---:|---:|---:|---:|---:|---:|---:|
| `ck_010` | 76.500 | 1,0836 | 1,2049 | 1,2590 | 1,3670 | 1,1996 | −0,0149 |
| `ck_025` | 191.200 | 0,9731 | 1,0732 | 1,1284 | 1,2252 | 1,0746 | −0,0094 |
| `ck_050` | 382.500 | 0,9022 | 0,9880 | 1,0405 | 1,1261 | 0,9918 | −0,0076 |
| `ck_075` | 500.000 | 0,8750 | 0,9534 | 1,0056 | 1,0854 | 0,9589 | −0,0064 |
| `ck_100` | 500.000 | 0,8624 | 0,9360 | 0,9905 | 1,0681 | 0,9439 | −0,0044 |

Auditoría FP32 sobre `ck_100` con `sub1_golfo/v11_memory/audit_v11_mem_strict.py` sobre secuencias reales del shard 0:

| Métrica | Valor |
|---|---:|
| `logsumexp_err` | 8,82e-06 |
| `future_diff (PR #149)` | 3,43e-05 |
| `max_prefix_diff` | 3,05e-05 |
| `doc_leak (<eos>)` | 2,29e-05 |

No se han publicado resultados de benchmarks estándar (MMLU, HumanEval, GSM8K) en la información disponible.

## Requisitos de hardware

- VRAM estimada para inferencia: el repo ocupa 19,8 GB y el checkpoint `ck_100` contiene 1.984.245.173 parámetros (863.840.775 flotantes + 1.120.390.627 enteros int16/int32). En FP16 los pesos flotantes requieren aproximadamente 1,7 GB, mientras que los buffers enteros suman cerca de 2,2 a 4,5 GB según la anchura (int16/int32), para un total aproximado de 4 a 6 GB de memoria de modelo. No se dispone de cifras oficiales de VRAM.
- GPU recomendadas: no disponible en la información proporcionada.
- Cabe en GPU consumer: previsiblemente sí, en tarjetas con 8 GB o más de VRAM, dado el tamaño de los buffers; no confirmado en la documentación del modelo.
- Opciones de despliegue: PyTorch puro con `trust_remote_code=True` (código autocontenido, sin dependencias externas). No se documentan integraciones con vLLM, llama.cpp, Ollama ni TGI.
- Latencia y throughput: no disponible.

## Comparativa con modelos similares

| Modelo | Parámetros totales / activos | Contexto | BPB ponderado (spanislm) | Licencia | Disponible |
|---|---|---|---|---|---|
| minigolfo-mhc-swa-engram-56m-mem | 1.984.245.173 / 56.230.857 | No disponible | 0,9439 (ck_100) | MIT | Hugging Face |
| PR #272 (mhc-swa-engram-56m base) | No disponible | No disponible | 0,9483 (referido como base) | No disponible | parametro-golfo |
| Otros envíos del leaderboard Minigolfo | No disponible | No disponible | No disponible | No disponible | parametro-golfo |

No se ha identificado en la información proporcionada ningún otro modelo comparable fuera del mismo proyecto.

## Limitaciones y advertencias

- Sesgos conocidos: no documentados; al entrenarse con un corpus restringido (<= 500.000 filas) de cuatro lenguas peninsulares, el modelo puede reflejar los sesgos de ese dataset.
- Riesgo de alucinación: la memoria no paramétrica devuelve continuaciones verbatim del corpus, por lo que puede reproducir literalmente texto de entrenamiento cuando la compuerta asignada a la memoria es alta.
- Limitaciones de contexto o idioma: la longitud de contexto no está documentada; el modelo solo cubre es, ca, gl y eu.
- Restricciones de licencia: licencia MIT, permite uso comercial con atribución; sin embargo, la licencia no cubre los posibles derechos sobre los datos de entrenamiento subyacentes (`rubenfb23/parametro-golfo-train`, revisión `afaac338583a34e7437504a26f2bfb12f7424285`), que el usuario debe verificar por separado.
- Advertencia de producción: el modelo se ha desarrollado como envío al leaderboard Minigolfo, con métricas de bits por byte y auditorías FP32 de causalidad (errores ~1e-5), pero no se documentan evaluaciones en tareas downstream (MMLU, HumanEval, GSM8K), ni soporte de tool calling, ni cuantizaciones oficiales, ni benchmarks de latencia.
- Dependencia de la versión de código: la reproducibilidad de los resultados depende del commit `f3a391c387` y del código remoto; el uso de `trust_remote_code=True` implica ejecutar código del repositorio, algo que conviene auditar antes de desplegar en producción.
- Tamaño del repo (19,8 GB) con múltiples cortes ck_010 a ck_100, lo que requiere planificación de almacenamiento.

## Enlaces

- Hugging Face: https://huggingface.co/hsilvosa/minigolfo-mhc-swa-engram-56m-mem
- Repositorio parametro-golfo: https://github.com/cervanteslabs/parametro-golfo
- Commit reproducible: https://github.com/hsilvosa/parametro-golfo/commit/f3a391c387bfe2a7427ed9a2a76f7f0e29158e01
- Dataset de entrenamiento: `rubenfb23/parametro-golfo-train` (revisión `afaac338583a34e7437504a26f2bfb12f7424285`)
- Script de auditoría: `sub1_golfo/v11_memory/audit_v11_mem_strict.py` (referido en la model card, sin URL directa)
