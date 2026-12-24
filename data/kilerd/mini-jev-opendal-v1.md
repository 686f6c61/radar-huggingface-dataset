# Kilerd/mini-jev-opendal-v1

## Resumen

Mini-Jev `v1` (`Kilerd/mini-jev-opendal-v1`) es un modelo de decisión en formato ONNX diseñado específicamente para etiquetar automáticamente issues y pull requests de GitHub sin depender de APIs LLM en la nube ni de credenciales externas. Lo desarrolla Kilerd y se construye sobre el encoder `jhu-clsp/ettin-encoder-32m` (32,48 M de parámetros, licencia MIT), que se cuantiza a INT8 para su ejecución en CPU de un solo núcleo.

El artefacto principal pesa 33,16 MB (frente a los 124,08 MB de la versión FP32, una reducción de 3,74x) y se distribuye como un único grafo ONNX que devuelve puntuaciones (`logits`) y embeddings (`pooled_emb`) en una sola pasada. El caso de uso que motivó su desarrollo es el etiquetado de issues y PRs del proyecto Apache OpenDAL, donde fue entrenado y evaluado con una partición temporal sin fuga entre entrenamiento, calibración y test ciego.

Su relevancia radica en que alcanza niveles de precisión cercanos a un LLM grande en la nube (95,2% de exactitud y 91,9% de Macro-F1 en la clasificación de PRs del test ciego humano) con una latencia mediana de 134,3 ms en un solo núcleo de CPU y un pico de memoria de 164,3 MB. Esto lo hace apto para ejecutarse dentro de runners de CI con recursos muy limitados.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Encoder transformer bi-direccional (`jhu-clsp/ettin-encoder-32m`) con dos cabezas de decisión: bi-encoder de recuperación (Stage 1) y cabeza de decisión con marcadores de opción (Stage 2) |
| Parametros totales | 32,48 M (modelo base `ettin-encoder-32m`) |
| Parametros activos | No aplica (no es MoE) |
| Longitud de contexto | No disponible (el benchmark utiliza entradas de 300 tokens) |
| Tipos de cuantizacion | INT8 (cabeza de decisión preservada en FP32); el artefacto FP32 original ocupa 124,08 MB |
| Idiomas soportados | No disponible (etiquetas y issues de GitHub en inglés en los benchmarks) |
| Licencia | MIT |
| Formato de pesos | ONNX (`mini_jev_int8.onnx`), más tokenizer rápido de Hugging Face y ficheros JSON de calibración y benchmark |

## Arquitectura y entrenamiento

El modelo es un único grafo de cómputo ONNX que produce `(logits, pooled_emb)` a partir de un encoder compartido `jhu-clsp/ettin-encoder-32m`. La Stage 1 es un bi-encoder que calcula un embedding mean-pooled y normalizado L2 sobre la secuencia `[CLS] <question> [SEP] <state> [SEP]`, permitiendo recuperar componentes del catálogo en modo zero-shot (las 123 descripciones de componentes de OpenDAL se codifican una sola vez en 289,7 ms por núcleo y se pueden cachear entre ejecuciones de CI).

La Stage 2 es una cabeza de decisión con marcadores de opción y `parallel_layout`, que soporta dos tipos de consulta: `Choice` (`qtype=0`), clasificación mutuamente excluyente sobre descripciones arbitrarias de etiquetas más una opción explícita `abstain`, entrenada con entropía cruzada, Brier score y contraste de conjunto permutacional (`h_mask - h_mean`); y `Multi-Noul` (`qtype=1`), verificación binaria independiente por candidato (sigmoide) sobre hasta 12 componentes candidatos en una única pasada, lo que permite vetar ediciones incidentales. El autor reporta invariantes verificadas: equivarianza de permutación de opciones en `Choice` con error máximo de 2,24x10^-7, invarianza al número de candidatos en `Multi-Noul` (`K=1` vs `K=3`, error 0,00) y paridad FP32 ONNX frente a PyTorch con diferencia máxima de 4,53x10^-6 en `logits` y 2,76x10^-7 en `pooled_emb`.

Los datos de entrenamiento corresponden a issues y PRs del repositorio Apache OpenDAL, con cortes temporales disjuntos: entrenamiento `#6501–#9549`, calibración `#9550–#9714` y test ciego `#9715–#9925`. Los ficheros `calibration.json` (598 bytes) y `export_benchmark.json` (1.476 bytes) incluidos en el repo contienen las temperaturas post-cuantización, los umbrales por componente y las métricas de paridad de exportación y latencia.

## Capacidades

- Clasificación multi-etiqueta (`Choice`) sobre descripciones arbitrarias de etiquetas, con opción explícita de abstención.
- Verificación binaria por candidato (`Multi-Noul`) sobre hasta 12 componentes en una única pasada del encoder.
- Recuperación de componentes por similitud de embeddings en modo zero-shot mediante el bi-encoder compartido.
- Vetado de ediciones incidentales (por ejemplo, rechazar cambios menores en `website/data/capabilities.json` cuando el PR se centra en un único servicio).
- Estimación de confianza calibrada mediante temperaturas post-cuantización, con métricas ECE y cobertura a precisión fijada (Cov@95%P, Cov@98%P).
- Ejecución 100% local en CPU, sin llamadas a APIs externas ni credenciales.
- No dispone de generación de texto libre, tool calling, razonamiento multi-paso, visión ni audio: es un clasificador/verificador de decisión.

## Casos de uso

- Etiquetado automático de PRs en CI: el modelo clasifica cada PR en una de las categorías del proyecto (precisión del 95,2% y Macro-F1 del 91,9% en el test ciego humano de OpenDAL) ejecutándose en un runner `ubuntu-slim` con un solo núcleo.
- Asignación de componentes en issues: la recuperación zero-shot de componentes (codificación única del catálogo de 123 componentes en 289,7 ms) permite sugerir el área del código afectada sin reentrenar.
- Veto de cambios incidentales en PRs de servicio único: la Stage 2 `Multi-Noul` identifica componentes tocados de forma colateral y los descarta, reduciendo el ruido en las etiquetas finales.
- Triaje de issues con abstención explícita: la opción `abstain` y las métricas de cobertura a precisión (Cov@95%P = 100,0% en PRs human-auditados) permiten derivar a revisión humana solo los casos de baja confianza.
- Clasificación de issues en ausencia de LLM externo: útil en entornos con restricciones de red o de privacidad, ya que no requiere credenciales ni servicios en la nube.
- Auditoría y monitorización de repositorios: generación de un pool cacheado de embeddings de componentes que se reutiliza entre ejecuciones de CI para eliminar el coste de codificación repetida.
- Transferencia zero-shot a repositorios no vistos: el autor reporta evaluación zero-shot en repositorios no vistos, lo que permite desplegar el etiquetador sin fine-tuning previo.

## Benchmarks y rendimiento

### Test ciego human-auditado de OpenDAL (120 elementos, `#9715–#9925`, 84 PRs + 36 issues)

| Modelo | PR Choice Acc / Macro-F1 | PR ECE | PR Cov@95%P / Cov@98%P | PR CC Override (n=7) | PR Comp P / R / Micro-F1 | Issue Choice Acc / Macro-F1 | Issue ECE | Issue Comp P / R / Micro-F1 |
|---|---|---|---|---|---|---|---|---|
| Reglas deterministas (`B0`) | 91,7% / 75,8% | 0,032 | 53,6% / 9,5% | 0,0% (0/7) | 81,0% / 97,0% / 88,3% | 83,3% / 33,0% | 0,256 | 84,4% / 52,9% / 65,1% |
| TF-IDF + LogReg (`B1a`) | 88,1% / 72,2% | 0,290 | 88,1% / 82,1% | No disponible | 80,3% / 97,0% / 87,9% | 91,7% / 35,3% | 0,280 | 80,0% / 54,9% / 65,1% |
| Model2Vec `potion-8M` (`B1b`) | 73,8% / 64,0% (probe); 29,8% / 23,1% (zero-shot) | 0,145 | No disponible | No disponible | No disponible | 77,8% / 30,2% | No disponible | 65,9% Micro-F1 (R@8=62,7%) |
| Mini-Jev `v0` (etiquetas crudas, 1 época) | 85,7% / 71,4% | 0,087 | 81,0% / No disponible | 42,9% (3/7) | 55,8% / 91,1% / 69,2% | 83,3% / 30,3% | 0,135 | 85,7% / 58,8% / 69,8% |
| **Mini-Jev `v1` INT8 (33,16 MB)** | **95,2% / 91,9%** | **0,066** | **100,0% / 91,7%** | **85,7% (6/7)** | **89,2% / 90,1% / 89,7%** | **94,4% / 56,8%** | **0,050** | 74,5% / **68,6%** / **71,4%** (sin `#9753`: R=94,3% / F1=82,5%) |
| Ref.: Qwen 3.8 en la nube (27B) | 98,8% / 98,7% | No disponible | No disponible | 85,7% (6/7) | 99,0% / 100,0% / 99,5% | 100,0% / 60,0% | No disponible | 100,0% / 100,0% / 100,0% |

Nota sobre el test de issues: solo 3 de las 5 categorías (`bug`, `enhancement`, `release`) aparecen en la ventana del test ciego, con `documentation` y `research` vacías, por lo que el techo teórico del Macro-F1 con 5 clases fijas es del 60,0%. Mini-Jev `v1` obtiene 56,8%, es decir, el 94,7% de ese techo.

### Test ciego completo de OpenDAL (`#9715–#9925`, 123 PRs etiquetados + 53 issues no-nightly, etiquetas en vivo)

| Modelo | PR Acc / Macro-F1 | PR ECE | PR Cov@95%P / Cov@98%P | PR Comp P / R / F1 | Issue Acc / Macro-F1 | Issue ECE | Issue Comp P / R / F1 |
|---|---|---|---|---|---|---|---|
| Reglas deterministas (`B0`) | 93,5% / 81,5% | 0,046 | 52,8% / 7,3% | 86,1% / 97,3% / 91,4% | 86,8% / 35,7% | 0,249 | 78,7% / 54,4% / 64,3% |
| TF-IDF + LogReg (`B1a`) | 90,2% / 72,4% | 0,305 | 91,1% / 86,2% | 85,1% / 97,3% / 90,8% | 94,3% / 37,4% | 0,304 | 75,0% / 57,4% / 65,0% |
| Mini-Jev `v0` (etiquetas crudas) | 89,4% / 75,8% | 0,078 | 86,2% / No disponible | 56,7% / No disponible | No disponible | No disponible | No disponible |

Los resultados de Mini-Jev `v1` para el test ciego completo no están completos en la información disponible (la tabla se corta tras la fila de `v0`).

### Telemetría en CPU de un solo núcleo

| Métrica | Mini-Jev `v1` INT8 (33,16 MB) |
|---|---|
| Latencia forward de 300 tokens, 1 núcleo | p50 = 38,4 ms / p95 = 40,2 ms |
| Latencia extremo a extremo del pipeline completo, 1 núcleo | p50 = 134,3 ms / p95 = 144,9 ms (PR 130,9 ms / Issue 136,8 ms) |
| Codificación única del catálogo de 123 componentes | 289,7 ms |
| Pico de memoria RSS solo con ONNX Runtime (sin PyTorch) | 164,3 MB |

## Requisitos de hardware

- VRAM estimada: no aplica como requisito, ya que el modelo está pensado para CPU. El artefacto INT8 ocupa 33,16 MB en disco y el proceso consume 164,3 MB de RSS en pico con ONNX Runtime sin PyTorch cargado.
- Memoria del modelo: 33,16 MB en INT8 (artefacto `mini_jev_int8.onnx` de 34.773.692 bytes), frente a 124,08 MB en FP32.
- GPU recomendadas: no disponibles. El diseño objetivo es CPU de un solo núcleo (`OMP_NUM_THREADS=1`, `MKL_NUM_THREADS=1`, `intra_op_num_threads=1`, `inter_op_num_threads=1`). Cabe en cualquier GPU comercial, aunque no es el escenario previsto.
- Cabe en GPU de consumo: sí, en cualquier GPU con ONNX Runtime, pero el caso de uso declarado es ejecución en CPU en runners de CI del tipo `ubuntu-slim`.
- Opciones de despliegue: ONNX Runtime (requisito), tokenizer rápido de Hugging Face incluido en el repo, integración natural en pipelines de CI. No se documentan recetas para vLLM, llama.cpp, Ollama ni TGI.
- Latencia y throughput: 38,4 ms (p50) / 40,2 ms (p95) por pasada de 300 tokens en un núcleo; 134,3 ms (p50) / 144,9 ms (p95) de extremo a extremo; 289,7 ms para codificar el catálogo completo de componentes una sola vez. No se reporta throughput agregado.

## Comparativa con modelos similares

| Modelo | Tipo | Parámetros | Contexto | Rendimiento (PR Choice Acc / Macro-F1) | Licencia | Disponibilidad |
|---|---|---|---|---|---|---|
| Mini-Jev `v1` INT8 | Clasificador ONNX CPU | 32,48 M (base etiquetada), 33,16 MB INT8 | No disponible | 95,2% / 91,9% | MIT | Hugging Face + código en `Kilerd/jev-labeler` |
| Reglas deterministas (`B0`) | Heurístico | No aplica | No aplica | 91,7% / 75,8% | No disponible | Baseline interno del benchmark |
| TF-IDF + LogReg (`B1a`) | Regresión logística | No aplica | No aplica | 88,1% / 72,2% | No disponible | Baseline interno del benchmark |
| Model2Vec `potion-8M` | Embeddings estáticos + sonda | 8 M (según nombre) | No disponible | 73,8% / 64,0% (probe); 29,8% / 23,1% (zero-shot) | No disponible | No disponible |
| Qwen 3.8 (referencia en la nube) | LLM 27B | 27 B | No disponible | 98,8% / 98,7% | No disponible | Servicio en la nube, requiere credenciales |

Frente a los baselines clásicos, Mini-Jev `v1` mejora en 3,5 puntos la exactitud sobre reglas deterministas y en 16,1 puntos el Macro-F1. Frente al LLM de 27B en la nube queda a 3,6 puntos de exactitud en PRs, pero reduce a 134,3 ms por decisión y elimina la dependencia de red y credenciales. No hay modelos públicos equivalentes especializados en etiquetado de issues/PRs de GitHub en la información disponible.

## Limitaciones y advertencias

- Dominio restringido: entrenado y evaluado sobre issues y PRs de Apache OpenDAL; el comportamiento fuera de ese proyecto se declara zero-shot y no está cuantificado con detalle.
- Idioma: no se especifican idiomas soportados; los benchmarks y las etiquetas están en inglés.
- Sesgos: no disponibles en la información proporcionada; al entrenarse sobre un único repositorio, puede heredar las convenciones de etiquetado y sesgos de distribución de ese proyecto.
- Ventana de contexto: no se especifica la longitud máxima; el benchmark usa entradas de 300 tokens, lo que puede truncar issues y PRs extensos.
- Calibración y cuantización: los umbrales y temperaturas dependen de `calibration.json`, calculado sobre el conjunto Dev-Cal de OpenDAL; recalibrar antes de reutilizarlo en otro repositorio.
- Riesgo de alucinación: bajo en el sentido generativo (no produce texto libre), pero puede asignar etiquetas incorrectas con confianza alta; se recomienda usar los umbrales de cobertura (Cov@95%P, Cov@98%P) y la opción `abstain` para derivar a revisión humana.
- Licencia: MIT, permite uso comercial, con la obligación estándar de conservar aviso de copyright. El modelo base `jhu-clsp/ettin-encoder-32m` también es MIT.
- Reproducibilidad: el repo reporta 0 descargas y 0 likes en el momento de la consulta y un tamaño de repo de 0,0 GB, lo que puede indicar que los artefactos no están sincronizados o no son visibles públicamente. Verificar integridad con el SHA-256 indicado para `mini_jev_int8.onnx` (cd9b36346552b656d6728072b78e984555203c6b083938a37224d493debc7cc1).
- No homologado para tareas generativas: carece de generación de texto, tool calling y razonamiento multi-paso.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/Kilerd/mini-jev-opendal-v1
- Modelo base: https://huggingface.co/jhu-clsp/ettin-encoder-32m
- Código, pipeline de entrenamiento, scripts de calibración y arnés de evaluación: https://github.com/Kilerd/jev-labeler
- Repositorio evaluado (Apache OpenDAL): https://github.com/apache/opendal
- Referencia de PR/issue de OpenDAL `#9913`: https://github.com/apache/opendal/pull/9913 (citado en la model card como `apache/opendal#9913`)
