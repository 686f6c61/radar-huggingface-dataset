# LiteMind/homunculus

## Resumen

Homunculus es un repositorio de notas de investigación publicado por LiteMind el 28 de noviembre de 2026 que documenta una transformación de despliegue sin entrenamiento para redes neuronales: la duplicación exacta de unidades ocultas (model widening) basada en la operación Net2WiderNet de Net2Net (Chen, Goodfellow y Shlens, 2015). El autor aplica esta regla a políticas encarnadas (LunarLander PPO, weeble Go1 y G1 en MuJoCo, openpilot) y a un LLM híbrido (Falcon-H1-Tiny-90M), verificando paridad funcional a nivel de bit y midiendo después el inverso del proceso (shrink) sobre el modelo natural no ensanchado.

El interés técnico reside en dos aportaciones concretas: la verificación en bucle cerrado de que el modelo ensanchado computa la misma función que el original (diferencias de logits del orden de 1e-15 a 1e-6 en float32/float64, generaciones greedy token-idénticas en 15 de 15 casos con Falcon-H1), y la caracterización empírica de dónde deja de ser exacta la operación inversa. El repositorio incluye seis papers en inglés bajo licencia CC-BY-4.0, código MIT y resultados en bruto, pero no contiene pesos de modelo: el tamaño del repo es de 0,0 GB.

Es relevante ahora porque propone el widening como transformación de despliegue de coste cero (sin datos, sin gradientes, sin grabaciones) y porque documenta resultados negativos con honestidad: el tiling preserva la función pero no añade capacidad, y el pruning por importancia sobre Falcon-H1 degrada la perplejidad de validación de 4,989 a 5,12 con un recorte del 25% de la dimensión oculta del MLP.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | No es un modelo único: repositorio de investigación sobre redes transformers híbridas (Falcon-H1: atención + Mamba2 + MLP), MLPs y políticas PPO/CNN |
| Parametros totales | No disponible como modelo; los sujetos experimentales van de 4.996 (LunarLander PPO) a 91.131.072 (Falcon-H1-Tiny-90M) |
| Parametros activos | No disponible (no es MoE) |
| Longitud de contexto | No disponible |
| Tipos de cuantizacion | Q8 y Q4 con round-to-nearest (RTN) por fila, evaluados en los experimentos de pruning; no se publican artefactos cuantizados |
| Idiomas soportados | Inglés (según la model card) |
| Licencia | MIT para el código; CC-BY-4.0 para los papers; el repositorio no contiene pesos |
| Formato de pesos | No disponible (no se publican pesos; los scripts operan sobre pesos oficiales de Falcon-H1 descargados aparte) |

## Arquitectura y entrenamiento

El repositorio no entrena un modelo nuevo. El método central es Net2WiderNet: se copia cada unidad oculta k veces y se dividen los pesos de la capa siguiente por k, de modo que la red ensanchada computa exactamente la misma función. Se aplica sobre cuatro arquitecturas distintas: MLPs de políticas PPO (LunarLander, 4.996 a 69.124 parámetros con k=4), redes de locomoción weeble Go1 y G1 en MuJoCo (192.408 a 2.735.640 y 224.954 a 2.865.722 con k=4), un modelo de conducción openpilot de 34,3M a 108,2M (30 de 37 bloques MLP, k=4) y Falcon-H1-Tiny-90M, un transformer híbrido con atención, Mamba2 y MLP, ensanchado en cinco ejes: MLP, cabezas de atención, cabezas de Mamba, d_state de Mamba y residuales (k=2 y k=3 según el eje), hasta 165,5M y 273,2M parámetros.

La verificación es en bucle cerrado y a nivel de bit: simuladores y un motor JavaScript en navegador comparan original y ensanchado. Los resultados reportados incluyen 0 de 1000 episodios distintos en LunarLander (Gymnasium v3) con brecha de logits de 5,3e-15 en float64, brechas de 6,7e-6 y 1,8e-6 en float32 para Go1 y G1, paridad WASM oficial con error de acción máximo de 4,2e-7, y 15 de 15 generaciones greedy token-idénticas en Falcon-H1. El round-trip widen-then-shrink sobre Falcon-H1 da 0 elementos distintos en MLP, cabezas de atención, cabezas de Mamba, d_state, residuales (k=2), MLP (k=3) y los cuatro ejes internos combinados (k=2). El único código de entrenamiento, `code/falcon/train.py`, corresponde a un experimento de capacidad anterior conservado por trazabilidad (paper 5, sección 4). No se especifican número de tokens ni composición del dataset de preentrenamiento, porque el autor no entrena el LLM base.

## Capacidades

- Duplicación exacta de unidades ocultas (Net2WiderNet) con preservación de la función, verificada en políticas encarnadas y en un LLM híbrido.
- Verificación de paridad a nivel de bit en simuladores (Gymnasium, MuJoCo) y en navegador mediante un motor JavaScript puro que realiza el widening en el cliente.
- Shrinking sin entrenamiento del modelo natural mediante pruning por importancia, clustering de comportamiento, k-means sobre pesos, interpolación ordenada y SVD truncada, con métricas de perplejidad, KL y acuerdo top-1.
- Análisis de cuantización Q4 y Q8 con RTN por fila y comprobación de que la cuantización no crea duplicados (0 de 18.432 vectores de neuronas gate/up idénticos).
- Medición de la estructura de tiles en el modelo natural: error relativo widen(shrink(W)) de 0,45 a 0,52 con recorte del 25%.
- Generación de texto con Falcon-H1-Tiny-90M en el demo de navegador (descarga de 182 MB de pesos oficiales, aproximadamente 1 GB de RAM).
- No se documentan tool calling, function calling, capacidades de agente, visión, audio ni modo thinking.

## Casos de uso

- Verificación de transformaciones de red en pipelines de despliegue: el script `code/widen_mlp_numpy.py` permite comprobar con numpy que una transformación de pesos preserva la función antes de publicar un artefacto, útil como test de regresión en CI.
- Investigación sobre capacidad ociosa en redes neuronales: el hallazgo de que las unidades añadidas permanecen copias exactas sin ruido de ruptura de simetría sirve para diseñar experimentos sobre cuándo el ancho adicional se vuelve funcional.
- Compresión de modelos sin reentrenamiento: las tablas de pruning por importancia sobre Falcon-H1 (CE 5,12 frente a 4,989 original con recorte del 25%) ofrecen una referencia para decidir si merece la pena un recorte o hace falta ajuste fino.
- Auditoría de cuantización: el resultado de que Q4 RTN por fila eleva la CE a 6,94 y Q8 a 5,14 (antes de pruning) proporciona una línea base para evaluar esquemas de cuantización más sofisticados.
- Docencia y reproducción de Net2Net: el repositorio incluye seis papers, scripts autocontenidos y resultados en bruto, lo que facilita reproducir la operación de widening en un curso de arquitecturas de redes.
- Evaluación de robustez de políticas de control: las pruebas de paridad en MuJoCo y Gymnasium con políticas PPO y redes weeble sirven para validar que una reescritura o reempaquetado de pesos no altera el comportamiento del agente.
- Demo educativa en navegador: el motor JavaScript de `code/falcon_demo/` permite mostrar en vivo el widening de un LLM de 91M parámetros sin backend de GPU.

## Benchmarks y rendimiento

Los resultados publicados no son benchmarks estándar (MMLU, HumanEval, GSM8K) sino métricas de fidelidad de la transformación y de degradación por pruning. Se reproducen a continuación.

| Sujeto | Original | Ensanchado | Resultado |
|---|---|---|---|
| LunarLander PPO (sb3) | 4.996 params | 69.124 (k=4) | 0 de 1000 episodios distintos; brecha de logits 5,3e-15 (float64) |
| weeble Go1 (MuJoCo) | 192.408 | 2.735.640 (k=4) | brecha de logits 6,7e-6 (float32); paridad WASM correcta; error de acción <= 4,2e-7 |
| weeble G1 (MuJoCo) | 224.954 | 2.865.722 (k=4) | brecha de logits 1,8e-6 (float32); paridad correcta |
| openpilot (small) | 34,3M | 108,2M (30 de 37 bloques MLP, k=4) | brecha de salida por debajo del ruido fp16 del original |
| Falcon-H1-Tiny-90M | 91.131.072 | 165,5M (k=2) y 273,2M (k=3) | 15 de 15 generaciones greedy token-idénticas; JS frente a original 0,00e+00 con k=2 |

Shrinking de Falcon-H1-Tiny-90M (dimensión oculta del MLP, recorte del 25%, CE de validación original 4,989):

| Método | CE val | KL frente al original | Acuerdo top-1 |
|---|---|---|---|
| Pruning por importancia (media abs de activación x norma del peso de salida) | 5,12 | 0,77 | 0,57 |
| Clustering de comportamiento | 5,18 | 0,87 | 0,61 |
| Pruning aleatorio | 6,24 | 2,31 | 0,42 |
| k-means sobre pesos, fusionados | 7,24 a 9,45 | 3,93 a 5,48 | 0,28 a 0,32 |
| Interpolación ordenada | 7,02 a 8,99 | 3,74 a 7,19 | 0,09 a 0,26 |
| SVD truncada, mismo presupuesto | 8,86 | 6,01 | 0,10 |
| Q8 y luego pruning por importancia | 5,14 | 0,84 | 0,55 |
| Q4 solo (RTN por fila, sin pruning) | 6,94 | 3,62 | 0,35 |

## Requisitos de hardware

- El repositorio no publica pesos, por lo que no hay requisitos de inferencia para un modelo propio.
- El demo de Falcon en navegador descarga 182 MB de pesos oficiales de Falcon-H1-Tiny-90M y consume aproximadamente 1 GB de RAM; se ejecuta con `python3 -m http.server 8000` y un navegador, sin GPU.
- Los experimentos de Falcon requieren PyTorch y transformers; no se especifican GPU concretas ni VRAM en la información disponible.
- El script `code/widen_mlp_numpy.py` solo necesita numpy y CPU.
- Los experimentos de MuJoCo y Gymnasium requieren el stack de simulación correspondiente; no se detallan requisitos.
- No se publican cifras de latencia ni throughput.

## Comparativa con modelos similares

No disponible. Homunculus no es un modelo desplegable sino un conjunto de notas de investigación y scripts; su sujeto experimental principal es Falcon-H1-Tiny-90M, un modelo de terceros. La comparación relevante sería frente a métodos de compresión sin entrenamiento (pruning, SVD, cuantización), que el propio repositorio tabula en la sección de benchmarks.

## Limitaciones y advertencias

- El widening preserva la función pero no añade capacidad: sin ruido de ruptura de simetría, las unidades añadidas permanecen copias exactas de forma indefinida (capacidad muerta); la comprobación numérica de este punto está marcada como no confirmada y pendiente de repetición.
- En trayectorias largas de locomoción el sistema es caótico: se afirma misma función y mismo comportamiento, no misma trayectoria.
- Resultados de un solo seed; el autor lo declara explícitamente.
- El modelo natural no tiene estructura de tiles: el error relativo widen(shrink(W)) es de 0,45 a 0,52 con recorte del 25%, por lo que el inverso no es exacto sobre modelos entrenados de forma convencional.
- El pruning por importancia mantiene fluidez pero pierde hechos; la entropía cruzada subestima el daño, según el paper 3.
- El repositorio no contiene pesos de modelo; quien quiera reproducir debe descargar Falcon-H1-Tiny-90M por separado.
- `importance_scores_S.pt` está excluido de git por `.gitignore`, de modo que `code/falcon/heat.py` no puede regenerar el mapa de energía sin recalcularlo.
- El código fuente del demo weeble no está incluido.
- Licencia MIT para código y CC-BY-4.0 para papers; no se documentan restricciones adicionales para uso comercial, pero al no haber pesos no hay licencia de modelo que evaluar.
- Idioma declarado: solo inglés.

## Enlaces

- Repositorio en Hugging Face: https://huggingface.co/LiteMind/homunculus
- DOI Zenodo: https://doi.org/10.5281/zenodo.24632711
- Net2Net (Chen, Goodfellow, Shlens, 2015): https://arxiv.org/abs/1511.05641
- Papers incluidos en el repo: `papers/p1_neural_inheritance.md`, `papers/p2_visual_geometric.md`, `papers/p3_energy_canvas.md`, `papers/p4_quantization.md`, `papers/p5_widen_shrink_inverse.md`, `papers/p6_cross_architecture.md`
- Código de widening en numpy: `code/widen_mlp_numpy.py`
- Experimentos con Falcon-H1: `code/falcon/README.md`
- Demo en navegador: `code/falcon_demo/`
- Notas del demo weeble: `code/weeble/README.md`
- Resultados en bruto: `results/` y `results/audit/`
