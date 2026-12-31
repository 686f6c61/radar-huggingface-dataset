# javipercor/minigolfo-golfo-titan-v5-memoria-v21-s102

## Resumen

`minigolfo-golfo-titan-v5-memoria-v21-s102` es un modelo de lenguaje causal en castellano (y otras lenguas iberorromances) desarrollado por javipercor dentro del proyecto Minigolfo / `parametro-golfo` de CervantesLabs. Se trata de la iteración v5 del modelo Golfo-Titán con un módulo añadido de memoria exacta enriquecida (v2.1), que combina una red neuronal con tablas CSR de n-gramas para mejorar la predicción del siguiente token. El modelo parte de `golfo-titan-v5-s102` (PR #269) y añade las tablas de memoria sin modificar los pesos de la red base.

Arquitectónicamente es un transformer de tipo MoE (mezcla de expertos) con 1.451.002.229 parámetros totales (714.242.619 sin contar los buffers CSR internos) y 65.182.139 parámetros activos por token. La contribución diferencial de esta versión es la *Memoria Exacta Enriquecida v2.1*, que almacena tablas CSR Exact-64 sin colisiones sobre órdenes de n-gramas `{2_sel, 3, 4, 5, 6, 8, 12}` con ventanas intra-documento.

Es relevante porque obtiene 0,9429 BPB ponderado en el examen oficial v1.2 sobre cuatro lenguas (español, catalán, gallego y euskera) y demuestra una aproximación híbrida red neural + memoria simbólica con compuerta aprendida de 17.061 parámetros. El repositorio ocupa 24,3 GB y se distribuye en formato safetensors bajo licencia Apache-2.0.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | MoE causal autocontenido (transformer denso base + compuerta de memoria exacta CSR-64) |
| Parametros totales | 1.451.002.229 (incluyendo buffers CSR-64; 714.242.619 sin buffers) |
| Parametros activos | 65.182.139 |
| Longitud de contexto | No disponible (ventanas de n-grama intra-documento hasta orden 12) |
| Tipos de cuantizacion | No disponible (repo publicado en safetensors; pesos firmados según el autor en FP32) |
| Idiomas soportados | es, ca, gl, eu |
| Licencia | Apache-2.0 |
| Formato de pesos | safetensors |

## Arquitectura y entrenamiento

El modelo sigue la especificación del proyecto Minigolfo (`parametro-golfo`, CervantesLabs), que impone reglas estrictas de construcción: pesos deterministas, trazabilidad del cómputo y un examen de evaluación en bits por byte (BPB) sobre español, catalán, gallego y euskera con `lm_eval==0.4.13` en FP32.

La red base es una arquitectura MoE derivada de `alberti-v4` (PR #193) y refinada por iteraciones comunitarias (`moe128g-sobre-alberti-v4`, `moe128g-ns5`, `moe128-memoria`) hasta `Golfo-Titán v5` (PR #269). Encima de la red se añade **Memoria Exacta Enriquecida v2.1**, que consta de:

- **Tablas CSR Exact-64**: hashes SplitMix64 de 64 bits sin colisiones, 6 B por par, 3,06 GB en `ck_075/ck_100`, sobre órdenes `{2_sel, 3, 4, 5, 6, 8, 12}` con ventanas estrictamente intra-documento (sin cruzar `<eos>`), construidas solo sobre las filas vistas hasta cada corte (`<= 500.000` filas distintas).
- **Compuerta de 17.061 parámetros**: 8 rasgos exactos por orden (`H(p_ng)`, `max A/B`, `log(1+n_dist)`, `agree_c`, `p_red(argmax A_c)`), temperatura fija `tau = 1,0`, descuento aprendido `D_c` y canal de consenso **Sparse-Support PoE** en `O(|S_t|)`.
- **Ajuste sin fuga**: `FitSet` estratificado (3.104 filas en los 5 cortes, tomadas de la ventana menos memorizada `[265k..365k)`), pérdida funcional en BPB (particiones 40/20/20/20 sin `<eos>`), validación cruzada CV-4 (`lambda_h = 0,10`) y *Zero-Loss Table Swap* `T_fit -> T_full` restringido a las primeras 500.000 filas.

Cómputo total reportado: `2,9818 × 10^17` FLOPs (`2,97478e17` red base + `4,475e14` forwards de `FitSet` + `2,542e14` ajuste CV-4), `+1,82 PF` bajo el límite de `3 × 10^17` FLOPs que impone Minigolfo. Verificación en GPU FP32 (`ck_100`): `future_diff = 0,0`, `batch_diff = 2,10e-5`, `logsumexp_err = 2,38e-7` (PR #149).

## Capacidades

- Generación de texto autorregresiva en español, catalán, gallego y euskera.
- Modelado de lenguaje de siguiente token con memoria exacta de n-gramas para mejorar la coherencia local.
- Optimización del rendimiento en BPB sobre lenguas peninsulares de recursos medios (catalán, gallego, euskera), donde el modelo obtiene 0,9342 / 0,9916 / 1,0656 en `ck_100`.
- Ajuste adaptativo de la mezcla red + memoria mediante compuerta entrenada con 8 rasgos exactos por orden de n-grama.
- Determinismo de pesos y reproducibilidad verificable a través del verificador `verificar.py` del proyecto `parametro-golfo`.
- Soporte de evaluación estandarizada con `lm_eval==0.4.13` en FP32 sobre los cuatro idiomas.
- No se documenta soporte de *tool calling*, agentes, visión, audio ni modo razonamiento (`think`).

## Casos de uso

- **Evaluación de modelado de lenguaje de bajo recurso en lenguas peninsulares**: el modelo sirve como referencia reproducible en BPB para español, catalán, gallego y euskera, con cortes `ck_010` a `ck_100` que permiten medir la evolución del entrenamiento y comparar contra otras aproximaciones del ecosistema `parametro-golfo`.
- **Investigación en híbridos red + memoria simbólica**: la compuerta de 17.061 parámetros y las tablas CSR-64 son un caso de estudio reproducible sobre cómo combinar una red MoE con memoria exacta de n-gramas sin reentrenar la red base.
- **Generación de texto en gallego, catalán y euskera**: aunque el rendimiento en euskera (1,0656 BPB) sea peor que en español (0,8615 BPB), el modelo cubre idiomas con poca cobertura en modelos comerciales.
- **Autocompletado con anclaje en n-gramas**: gracias a las tablas intra-documento hasta orden 12, el modelo puede utilizarse en escenarios donde la consistencia local con el texto previo es crítica (extracción, resumen extractivo, normalización).
- **Prototipos de análisis lingüístico**: la disponibilidad de `H(p_ng)` y de estadísticas exactas de coincidencia por orden permite construir analizadores que expongan al usuario el respaldo de cada predicción.
- **Reproducción científica**: los informes de FLOPs (`2,9818 × 10^17`), `future_diff = 0,0` y `batch_diff = 2,10e-5` hacen del modelo un artefacto útil para auditorías reproducibles de entrenamiento causal.

## Benchmarks y rendimiento

Evolución oficial de BPB (examen v1.2, FP32, `lm_eval==0.4.13`, métrica BPB ponderada menor es mejor):

| Corte | ES | CA | GL | EU | BPB ponderado |
|---|---:|---:|---:|---:|---:|
| `ck_010` | 1,0570 | 1,1813 | 1,2343 | 1,3474 | 1,1754 |
| `ck_025` | 0,9490 | 1,0479 | 1,1052 | 1,2015 | 1,0505 |
| `ck_050` | 0,8982 | 0,9852 | 1,0410 | 1,1261 | 0,9897 |
| `ck_075` | 0,8745 | 0,9535 | 1,0092 | 1,0868 | 0,9597 |
| `ck_100` | 0,8615 | 0,9342 | 0,9916 | 1,0656 | 0,9429 |

Mejora respecto a la red base `golfo-titan-v5-s102` (0,9454 BPB): −0,0025 BPB ponderado. No se publican resultados de MMLU, HumanEval, GSM8K ni otros benchmarks de tarea.

## Requisitos de hardware

- **VRAM estimada**: con 1.451.002.229 parámetros totales en FP32 y safetensors, se necesitan aproximadamente 5,8 GB solo para los pesos; al incluir los buffers CSR-64 (3,06 GB en `ck_075/ck_100`) el requisito efectivo de memoria puede superar los 9-10 GB en FP32. No se publican cifras oficiales de VRAM de inferencia.
- **GPU recomendadas**: no disponibles en la información. Por tamaño, una GPU con 16-24 GB (RTX 4080/4090, A10, L4) debería poder alojar el modelo en FP32 o FP16; H100/A100 dan margen para batch grande y FP32 de validación.
- **Consumer GPU**: con 24 GB (RTX 3090/4090) el modelo debería caber en FP16; no hay confirmación oficial.
- **Despliegue**: no se indica soporte específico para vLLM, llama.cpp, Ollama o TGI. Los pesos están en safetensors y el proyecto `parametro-golfo` publica un verificador propio (`verificar.py`), por lo que la inferencia se realiza, previsiblemente, mediante scripts del propio repositorio.
- **Latencia y throughput**: no disponibles.

## Comparativa con modelos similares

| Modelo | Params totales / activos | Contexto | Lenguas | Licencia | BPB / Rendimiento | Disponibilidad |
|---|---|---|---|---|---|---|
| `minigolfo-golfo-titan-v5-memoria-v21-s102` | 1,45 B / 65,2 M | No disponible | es, ca, gl, eu | Apache-2.0 | 0,9429 BPB ponderado (examen v1.2) | HF safetensors |
| `golfo-titan-v5-s102` (base, PR #269) | 1,45 B / 65,2 M (sin buffers) | No disponible | es, ca, gl, eu | Apache-2.0 | 0,9454 BPB ponderado | HF |
| `moe128-memoria` (PR #246) | No disponible | No disponible | es (probable) | Apache-2.0 (proyecto Minigolfo) | No disponible | HF |
| `alberti-v4` (PR #193) | No disponible | No disponible | es | Apache-2.0 | No disponible | HF |

Las alternativas dentro del mismo ecosistema Minigolfo son la referencia natural; no se dispone de BPB comparable para modelos externos (p. ej. variantes MoE de 1-2 B parámetros en lenguas iberorromances) en la información proporcionada.

## Limitaciones y advertencias

- **Sesgos**: no se documentan análisis de sesgo; el corpus de entrenamiento y la composición lingüística no están detallados en la model card.
- **Alucinación**: al ser un modelo de siguiente token con BPB alrededor de 0,86-1,06, cualquier uso fuera de la distribución de entrenamiento puede generar contenido incorrecto con fluidez aparente. La memoria de n-gramas mitiga errores locales pero no errores factuales a mayor escala.
- **Contexto e idioma**: no se declara longitud de contexto. El rendimiento en euskera es notablemente peor que en español (1,0656 frente a 0,8615 BPB), lo que limita su uso en producción en esa lengua.
- **Licencia**: Apache-2.0 permite uso comercial, modificación y redistribución con los deberes de atribución y conservación del aviso de licencia. Se derivan varias obras comunitarias (CervantesLabs, Iznardo, Neorichi, pablosanchezcontento-afk, Javipercor) cuyas licencias conviene respetar.
- **Advertencias de producción**: el repositorio ocupa 24,3 GB y los buffers CSR-64 añaden memoria no trivial en tiempo de inferencia. La API estándar de Hugging Face (`pipeline`) no está declarada (`pipeline: no disponible`), por lo que la integración requiere scripts del proyecto `parametro-golfo` o adaptaciones específicas.
- **Comunidad**: el modelo tiene 0 descargas y 0 likes en el momento de publicación, por lo que no hay validación independiente más allá de los datos del propio autor.

## Enlaces

- Hugging Face: https://huggingface.co/javipercor/minigolfo-golfo-titan-v5-memoria-v21-s102
- Repositorio del proyecto Minigolfo / `parametro-golfo`: https://github.com/cervanteslabs/parametro-golfo
