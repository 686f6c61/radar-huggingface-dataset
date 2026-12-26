# IO-AIR/kip-hash

## Resumen

kip-hash (versión v9.1.1) es un artefacto de la organización IO-AIR publicado en Hugging Face que no es un modelo de lenguaje generativo al uso, sino un codificador aprendido de huellas documentales: produce un único bloque de 128 bits (16 bytes) por documento a partir del cual se derivan tres lecturas distintas sin campos auxiliares: detección de duplicados, puntuación continua de calidad y un sketch de ranking de buckets (KD sketch). El problema que resuelve es el filtrado y la deduplicación de corpus a gran escala con una huella de 16 bytes por fila, frente a los 512 bytes de un MinHash64 comparable.

La pieza central es un tronco entrenado con lectores específicos por tarea; el estado de pesos se distribuye en `kiphash_state_v9.npz` sin pickle, y el motor (`kiphash.py`) es autocontenido y solo requiere NumPy. La versión v9.1.1 es un reinicio de ingeniería: los pesos son idénticos byte a byte a los de v9.1 y se han consolidado el empaquetado, los checksums, la suite de tests y la línea semver.

Es relevante ahora porque documenta de forma explícita sus puertas de validación fallidas y sus compromisos de diseño (por ejemplo, el sidecar KD real con `adopt:false`), algo poco habitual en artefactos de filtrado de datos, y porque ofrece una alternativa de huella de 16 bytes con recall/F1 medidos para pipelines de curación de datasets de entrenamiento.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Codificador aprendido con tronco y lectores por tarea (extracción de características v8.x + tronco/lectores v9); salida de bloque de 128 bits |
| Parametros totales | no disponible |
| Parametros activos | no disponible (no es MoE) |
| Longitud de contexto | no disponible (procesa documentos completos vía tokenizador de bytes; sin ventana declarada) |
| Tipos de cuantizacion | no disponible (estado en NumPy; se mencionan operaciones fp16 en el round-trip del motor) |
| Idiomas soportados | no disponibles (los vectores de prueba incluyen CJK y Unicode NFD) |
| Licencia | MIT |
| Formato de pesos | NPZ sin pickle (`kiphash_state_v9.npz`, 53 arrays; vocabulario en Unicode de ancho fijo) |

Datos adicionales del repositorio: tamaño aproximado de 0,1 GB, 0 descargas y 0 likes en el momento de la consulta, creado el 2026-11-19 y actualizado el 2026-12-24. Requiere `numpy>=1.24` y carga con `allow_pickle=False`.

## Arquitectura y entrenamiento

El artefacto no es un transformer generativo sino un sistema de huella aprendida. Un documento se codifica en un bloque de 128 bits mediante un motor único que combina la ruta de características y tokenizador de la línea v8.x (extracción byte-exacta de la línea v66) con el tronco y los lectores de v9. Sobre ese mismo bloque operan tres lectores: deduplicación por banding Hamming multi-sonda con confirmación por popcount del bloque completo; puntuación de calidad continua decodificada de los bits mediante un ensamble congelado de 5 semillas; y un sketch de ranking de buckets top-k.

En entrenamiento se declara el uso del "restored pool" con paridad de pool verificada frente a la ronda 11, anotaciones del lado del entrenamiento generadas con kimi-k3.1-pro (`adj_hard 2.5`) y un mapa semántico construido solo con textos del split de entrenamiento para evitar fuga hacia evaluación. El número de tokens de entrenamiento y la composición detallada del dataset no están disponibles. Se documenta un incidente de restauración (evento número 5): el primer entrenamiento de v9v1 se perdió por un bug de evicción interna y se reentrenó con la misma receta desde la semilla original, reproduciendo la trayectoria del RNG paso a paso. El sidecar KD real (objetivo DeepSeek-V3) se entrenó en la ronda 19 sobre el bloque v9 y se publica con `adopt:false`.

## Capacidades

- Deduplicación de documentos: `dedup_merge` aplica banding Hamming multi-sonda (configuración 4x16, L64, tau16, bp2) con confirmación por popcount del bloque completo.
- Puntuación de calidad continua: `decode_score` (lector simple) y `decode_score_ens` (ensamble de 5 semillas) devuelven un score continuo decodificado de los 128 bits.
- Sketch de ranking para similitud: `decode_kd` y `decode_kd_real` devuelven índices en un espacio fijo de 2048 buckets; `sketch_overlap` calcula el Jaccard de los buckets top-k entre dos documentos.
- Comparabilidad entre documentos sin decodificación a tokens: el sketch sirve para solapamiento por pares, no para reconstruir texto.
- Manejo de textos diversos: los vectores de verdad incluyen CJK, Unicode NFD, cadenas vacías, código y documentos largos.
- Verificación local reproducible: suite `tests/test_engine.py` con 60 vectores, 12 pares de dedup y registros kd64, con exigencia de bloques bit-exactos.
- No dispone de generación de texto, razonamiento, tool calling, agentes, visión ni audio: no es un LLM.

## Casos de uso

- Deduplicación de corpus de preentrenamiento: encodear cada documento a 16 bytes y aplicar `dedup_merge` para eliminar casi duplicados; el coste de almacenamiento es 1/32 del de MinHash64 (16 B frente a 512 B) con recall 0,9053 y F1 0,9442.
- Filtrado por calidad en pipelines de curación: usar `decode_score_ens` para asignar un score continuo por documento (rho 0,7827, MAE 0,099 sobre n=3.605) y descartar por umbral sin almacenar texto intermedio.
- Control de duplicados en ingesta incremental: mantener un índice de bloques de 16 bytes por fila y detectar colisiones entre lotes nuevos y el histórico antes de escribir en el almacén.
- Búsqueda de vecinos aproximados por solapamiento de conjuntos: emplear `sketch_overlap` sobre los buckets top-k para recuperar documentos relacionados sin exponer el texto original.
- Auditoría de datasets publicados: recalcular bloques con el motor y comparar con los checksums y vectores de verdad publicados para verificar integridad y reproducibilidad.
- Detección de contenido casi idéntico en repositorios de código o documentación: la suite de vectores cubre código y documentos largos, por lo que el bloque se puede usar como huella estable frente a reformateos menores dentro del margen del umbral Hamming.
- Telemetría de pipelines de datos: almacenar un bloque por fila y derivar tres señales (dedup, calidad, sketch) de una sola columna de 16 bytes, reduciendo el esquema de metadatos.

## Benchmarks y rendimiento

| Lectura | Metrica | Valor |
|---|---|---|
| dedup | recall / F1 post-guard (4x16 / L64 / tau16 / bp2) | 0,9053 / 0,9442 (11 falsas fusiones en auditoría de 20k) |
| dedup | bytes por fila frente a MinHash64 en el mismo pool | 16 B frente a 512 B (1/32), empate exacto en el pool |
| score | rho de ensamble en evaluación (n=3.605) | 0,7827 (mismas filas 0,7833; simple 0,7768), MAE 0,099 |
| score | techo continuo frente a barra NV honesta | 0,8242 frente a 0,8642 (brecha bag-of-anything, declarada) |
| KD | pseudo pmi-recall64 | 0,2715 frente a 0,1681 previo (g5 se mantiene) |
| KD | sidecar real-target (opcional) | 0,8178 / 0,8224 frente a previos 0,8429 / 0,8386 — `adopt:false`, declarado |
| velocidad | throughput del motor | 46,7 dps (v8.9: 64,9), incluyendo fila semántica y round-trip fp16 |

Registro de puertas: las puertas pre-registradas de suelo de dedup de v9 fallaron (mejor de rejilla 0,9053 < barra 0,9143; fmv 1197 > 378 en la configuración de tier, 522 en la configuración fijada) y la release se publicó como decisión explícita del propietario tras el STOP de la ronda 17. Cada cláusula fallida está declarada en `kip-hash-v9.json` y `eval/report.json`.

## Requisitos de hardware

- VRAM estimada: no disponible como cifra de GPU; el estado se carga en memoria con NumPy y el repositorio completo ocupa unos 0,1 GB, por lo que la huella de memoria es pequeña y apta para CPU.
- GPU recomendadas: no se especifican; el motor no requiere GPU y las operaciones son NumPy (float64/float32) con round-trip fp16.
- Cabe en GPU de consumo: sí, en cualquier GPU de consumo o incluso en CPU, aunque no hay cifras de consumo de VRAM publicadas.
- Opciones de despliegue: ejecución directa con Python y NumPy (`from kiphash import load_model`); no se mencionan vLLM, llama.cpp, Ollama ni TGI, que no aplican a este artefacto.
- Latencia y throughput: 46,7 documentos por segundo (dps) en el motor, incluyendo la fila semántica y el round-trip fp16; la versión v8.9 medía 64,9 dps.

## Comparativa con modelos similares

| Artefacto | Tipo | Tamano de huella | Contexto | Rendimiento | Licencia | Disponibilidad |
|---|---|---|---|---|---|---|
| kip-hash v9.1.1 | Codificador aprendido de huellas (dedup + score + sketch) | 16 B por documento | no disponible | recall/F1 0,9053/0,9442; rho 0,7827; 46,7 dps | MIT | Hugging Face (`IO-AIR/kip-hash`) |
| MinHash64 (referencia citada en la model card) | Algoritmo clásico de similitud | 512 B por documento | no aplica | empate exacto en el pool frente a kip-hash | no disponible | implementaciones múltiples |
| Modelos de embeddings/LLM para filtrado | Redes neuronales generativas o de embedding | cientos de bytes a KB por documento | variable | no comparable directamente | variable | múltiples |
| Sidecar KD real de kip-hash | Lector opcional sobre el bloque v9 | 16 B (mismo bloque) | no disponible | 0,8178 / 0,8224 frente a previos 0,8429 / 0,8386 | MIT | incluido, `adopt:false` |

No se dispone de datos de otros modelos comparables de la misma categoría en la información proporcionada.

## Limitaciones y advertencias

- Las puertas pre-registradas de dedup de v9 fallaron: el recall de 0,9053 queda por debajo de la barra de 0,9143 y el número de falsas fusiones (fmv) supera el umbral fijado (1197 frente a 378 en configuración de tier, 522 en la configuración fijada). La release se publicó por decisión del propietario.
- El sketch KD devuelve índices en un espacio de 2048 buckets; el mapa bucket-a-token no se distribuye, por lo que el sketch es comparable entre documentos pero no decodificable a tokens.
- El sidecar KD real-target se distribuye con `adopt:false` declarado: no debe asumirse como mejora por defecto frente a los previos.
- La brecha del techo de puntuación de calidad frente a la barra NV honesta (0,8242 frente a 0,8642) se declara abiertamente en la model card.
- Cualquier cambio mayor de bloque o pesos invalida todos los hashes almacenados; los cambios de lector o sidecar son MINOR y los de motor/packaging PATCH.
- Los idiomas soportados no están formalmente declarados; la evidencia se limita a vectores de prueba con CJK y Unicode NFD.
- No hay datos de parámetros totales ni de composición del dataset de entrenamiento, lo que limita la reproducibilidad fuera del motor y los vectores suministrados.
- Riesgo de alucinación: no aplica de la forma habitual porque no es un modelo generativo; el riesgo equivalente es el de falsas fusiones en dedup y la deriva de la puntuación de calidad.
- Uso comercial: permitido bajo licencia MIT, sin restricciones adicionales declaradas.
- Se documenta un incidente de evicción interna que obligó a reentrenar v9v1; la provenance se declara en el repositorio.

## Enlaces

- Hugging Face: https://huggingface.co/IO-AIR/kip-hash
- Repositorio y archivos citados en la model card: `kiphash.py`, `kiphash_state_v9.npz`, `kip-hash-v9.json`, `tests/test_engine.py`, `tests/vectors.json`, `eval/report.json`, `eval/selftest.json`, `eval/selftest-round19.json`, `SHA256SUMS`, `REPRODUCIBILITY.md`, `CHANGELOG.md`, `legacy/`
- No se han encontrado otros enlaces (papers, blogs, repos o demos) en la información proporcionada.
