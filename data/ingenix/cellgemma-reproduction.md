# ingenix/cellgemma-reproduction

## Resumen

Cellgemma-reproduction es un repositorio de evaluación y reproducción de benchmarks publicado por ingenix bajo licencia Apache 2.0. No contiene pesos de modelo: distribuye únicamente código, metadatos de particiones congeladas y documentación para reproducir el pipeline de evaluación de 32 configuraciones del modelo `google/cellgemma-e4b` sobre 10 conjuntos de datos públicos de transcriptómica de célula única (genéticos, de citoquinas, químicos y clínicos).

El problema que aborda es la reproducibilidad: `google/cellgemma-e4b` no publica un JSON oficial de particiones, de modo que ingenix reconstruye las particiones train/eval de la Tabla A.9 del informe técnico de CellGemma mediante holdouts nombrados en los papers, inversión lineal de `mean_delta_global.json` y alternativas deterministas sin fuga de datos. El resultado es un manifiesto congelado (`splits/cellgemma_splits.json`) con 32 configuraciones anotadas por nivel de confianza (8 exactas, 9 eqm6_locked, 9 eqm6_partial, 6 proxy) y un auditor automático de no fuga.

La relevancia actual radica en que proporciona un runner de inferencia con vLLM, el `ExpressionDecoder` oficial de Google con auditoría de signo y deduplicación en cuatro modos, y un scorer agnóstico al modelo con métricas definidas en la sección M.3 del paper (Pop Δ, Pair Δ, CoD@20, r²@20). Esto permite evaluar modelos de predicción de perturbaciones de forma comparable y sin redistribuir matrices de expresión ni pesos.

## Especificaciones técnicas

| Parámetro | Valor |
|---|---|
| Arquitectura | no disponible (el repositorio no define un modelo propio; reproduce la evaluación de `google/cellgemma-e4b`) |
| Parámetros totales | no disponible |
| Parámetros activos | no disponible |
| Longitud de contexto | no disponible |
| Tipos de cuantización | no disponible |
| Idiomas soportados | no disponible |
| Licencia | Apache 2.0 |
| Formato de pesos | no se redistribuyen pesos; el runner carga el checkpoint liberado de `google/cellgemma-e4b` (safetensors, presumiblemente, aunque no se especifica) |

## Arquitectura y entrenamiento

El repositorio no entrena ni publica un modelo. Su núcleo técnico es un pipeline de reproducción compuesto por cuatro piezas: (1) un manifiesto de particiones congeladas con 32 configuraciones sobre 10 conjuntos de datos, acompañado de un auditor (`cellgemma-audit`) que verifica cobertura exacta, recuento por niveles y disjunción de entidades y cohortes; (2) un pipeline de adquisición y preprocesado de datos públicos que incluye descarga con guarda de auto-descarga superior a 100 GB, streaming por fragmentos de Tahoe-100M, conversión directa de ficheros HDF5 LINCS `.gctx` y constructores de micro-pseudobulk según la Tabla M.4; (3) un runner de reproducción con inferencia batcheada en vLLM (T=0.7, top_k=64, top_p=0.95, max_tokens=8192, M=16) que aplica un parche al cargador de `k_norm.weight` por el KV compartido de Gemma-4, el `ExpressionDecoder` oficial con auditoría diagnóstica en cuatro modos (`official`, `dedup`, `signclamp`, `halfrank`), un modo de compatibilidad de índice de decoder `+1` para SciPlex y sharding multi-GPU con fusión de fragmentos; y (4) un scorer agnóstico al modelo con priors de referencia invariantes a la submission (`Prior m16`, `Eq. M.12 MS`, `UB_sh`, `UB_hvf`) y una plantilla de modelo drop-in en NumPy/Pandas.

La innovación metodológica destacable es la separación transparente entre particiones confirmadas y no confirmadas según la alineación con la Tabla A.9 y la fidelidad empírica de la reproducción. El repositorio documenta además una discrepancia métrica relevante: `Pop Δ` penaliza la varianza de control por muestra en muestreo estocástico con M=16, por lo que la Tabla A.9 se alinea mejor con `Pair Δ`; para modelos deterministas de una sola pasada ambas métricas coinciden. No se detallan datos de entrenamiento del modelo subyacente ni composición del dataset más allá de los 10 conjuntos públicos empleados en la evaluación.

## Capacidades

- Reproducción de las 32 configuraciones de partición del benchmark de perturbaciones de CellGemma sobre 10 conjuntos de datos públicos.
- Auditoría automática de no fuga de datos (`cellgemma-audit`) con verificación de cobertura, niveles de confianza y disjunción de entidades y cohortes.
- Descarga y preprocesado de datos públicos: Tahoe-100M por fragmentos, LINCS en HDF5 `.gctx`, constructores de micro-pseudobulk de la Tabla M.4 y exportador compacto a `.h5ad`.
- Inferencia batcheada con vLLM sobre el checkpoint `google/cellgemma-e4b`, con parche de cargador para el KV compartido de Gemma-4.
- Evaluación con el `ExpressionDecoder` oficial y auditoría diagnóstica de signo y deduplicación en cuatro modos.
- Modo de compatibilidad de índice de decoder `+1` para SciPlex.
- Sharding multi-GPU con fusión de fragmentos de resultados.
- Scoring agnóstico al modelo con métricas Pop Δ, Pair Δ, CoD@20 y r²@20, más priors de referencia.
- Contrato de modelo drop-in en NumPy/Pandas para evaluar modelos propios sin depender de PyTorch.
- No se documentan capacidades de generación de texto, razonamiento general, código, matemáticas, visión, tool calling, agentes ni multilingüismo, por tratarse de un repositorio de benchmark y no de un modelo de propósito general.

## Casos de uso

- Reproducción de resultados publicados: un equipo que quiera verificar las cifras de la Tabla A.9 del informe técnico de CellGemma puede ejecutar el runner con las particiones congeladas y comparar Pop Δ y Pair Δ sobre las 19 particiones confirmadas, obteniendo 0.403 y 0.311 frente a las referencias 0.413 y 0.866 del paper.
- Evaluación de modelos propios de predicción de perturbaciones: mediante la plantilla `models/template_model.py` en NumPy/Pandas, un investigador puede implementar su modelo sin PyTorch y pasarlo por el scorer con las mismas métricas y priors, garantizando comparabilidad con CellGemma.
- Auditoría de fuga de datos en benchmarks de célula única: `cellgemma-audit` verifica en unos 10 segundos en CPU la cobertura exacta de las 32 configuraciones y la disjunción de entidades, útil antes de publicar resultados o al revisar particiones de terceros.
- Construcción de pipelines de datos transcriptómicos: los descargadores y conversores (`prepare_tahoe.py`, `prepare_lincs.py`, `prepare_all.py`) permiten reconstruir localmente los conjuntos de evaluación desde archivos públicos, con guarda de auto-descarga para evitar consumos accidentales superiores a 100 GB.
- Despliegue de inferencia a escala en clúster: el sharding multi-GPU con fusión de fragmentos y la integración con vLLM permiten distribuir la evaluación de M=16 micro-pseudobulk por configuración en varias GPU y consolidar resultados.
- Validación de decodificadores de expresión: los cuatro modos de auditoría (`official`, `dedup`, `signclamp`, `halfrank`) permiten diagnosticar el impacto del signo y la deduplicación en las predicciones, útil para depurar diferencias entre implementaciones.
- Investigación en biología computacional reproducible: el manifiesto congelado y la documentación de procedencia por niveles de confianza sirven como referencia citable para trabajos que necesiten particiones estables y auditables en predicción de perturbaciones.

## Benchmarks y rendimiento

Resultados de reproducción sobre el checkpoint `google/cellgemma-e4b` con las particiones congeladas (M=16):

| Slice | Splits | Repro Pair Δ | Repro Pop Δ | EOS % | Paper CG (ref) | Paper UB |
|---|---:|---:|---:|---:|---:|---:|
| Confirmadas — Genéticas | 8 | 0.530 | 0.429 | 81.0% | 0.502 | 0.920 |
| Confirmadas — Citoquinas | 8 | 0.372 | 0.272 | 76.8% | 0.386 | 0.829 |
| Confirmadas — Químicas (SciPlex 3) | 3 | 0.148 | 0.100 | 49.4% | 0.247 | 0.819 |
| Macro confirmadas (19 splits) | 19 | 0.403 | 0.311 | 74.3% | 0.413 | 0.866 |
| No confirmadas — Tahoe / EmeraldBay / LINCS / TISCH2 | 13 | 0.274 | 0.247 | 60.4% | 0.445 | 0.853 |
| Macro todas (32 splits) | 32 | 0.351 | 0.285 | 68.6% | 0.426 | 0.861 |

Las particiones confirmadas se desglosan en 4 exactas, 7 eqm6_locked, 6 eqm6_partial y 2 proxy; las no confirmadas en 4 exactas (TISCH2, Tahoe y EmeraldBay `unseen_cell_line`), 2 eqm6_locked, 3 eqm6_partial y 4 proxy. Las tablas por configuración de los 32 settings están en `recipes/RESULTS.md`.

## Requisitos de hardware

- El repositorio base es libre de PyTorch: la auditoría de particiones, los descargadores, la preparación de datos, la fusión de fragmentos y el scoring en NumPy funcionan en CPU (la verificación de integridad tarda unos 10 segundos).
- La inferencia con el checkpoint `google/cellgemma-e4b` requiere GPU y vLLM; el repositorio soporta sharding multi-GPU, pero no especifica VRAM mínima ni modelos de GPU concretos.
- La instalación opcional `.[decoder]` añade PyTorch y safetensors para cargar los pesos del `ExpressionDecoder` MLP.
- El almacenamiento necesario es elevado: la descarga de datos públicos supera los 100 GB según la guarda documentada, y los conjuntos preparados y los `.h5ad` exportados añaden espacio adicional.
- Opciones de despliegue documentadas: vLLM para inferencia, scripts de preparación de datos y scoring ejecutables en local, y contenedores de modelo drop-in en NumPy/Pandas.
- No se publican cifras de latencia ni throughput.

## Comparativa con modelos similares

| Aspecto | Cellgemma-reproduction (ingenix) | google/cellgemma-e4b | Benchmarks genéricos de célula única |
|---|---|---|---|
| Tipo | Suite de benchmark y reproducción | Modelo de predicción de perturbaciones | Suites de evaluación diversas |
| Pesos incluidos | No | Sí (checkpoint liberado) | Varía |
| Particiones oficiales | Sí, manifiesto congelado de 32 settings | No publica JSON oficial | Varía |
| Licencia | Apache 2.0 | No disponible en la información proporcionada | Varía |
| Métricas | Pop Δ, Pair Δ, CoD@20, r²@20 con priors | Definidas en el paper (sección M.3) | Varía |
| Agnóstico al modelo | Sí, plantilla drop-in en NumPy/Pandas | No aplica | Rara vez |

No se dispone de información sobre otros repositorios de reproducción comparables en la documentación proporcionada.

## Limitaciones y advertencias

- No es un modelo: no genera texto ni predicciones por sí mismo; solo evalúa y reproduce. Cualquier uso que espere inferencia directa requiere el checkpoint `google/cellgemma-e4b` por separado.
- No redistribuye matrices de célula única, splits `.h5ad` ni pesos; los conjuntos deben reconstruirse localmente desde archivos públicos y quedan sujetos a sus respectivas condiciones de uso.
- Trece de las 32 particiones están marcadas como no confirmadas por diferencias documentadas frente a las instantáneas internas de Google, con brechas de reproducción en Tahoe, EmeraldBay, LINCS y TISCH2; los resultados sobre ellas no son directamente comparables con la Tabla A.9.
- Seis particiones son de nivel proxy, reconstruidas por alternativas deterministas en lugar de coincidencia exacta con el paper.
- La elección de métrica afecta a la comparación: `Pop Δ` penaliza la varianza de control por muestra en muestreo estocástico con M=16, y la Tabla A.9 se alinea mejor con `Pair Δ`. Para modelos deterministas ambas coinciden.
- El modo de compatibilidad `+1` de SciPlex es específico de ese conjunto y no debe aplicarse a otros.
- Los requisitos de almacenamiento superan los 100 GB para los datos públicos, lo que puede ser prohibitivo en entornos con cuotas ajustadas.
- No se documentan sesgos del modelo subyacente, riesgos de alucinación ni limitaciones de idioma en la información disponible.
- El repositorio tiene cero descargas y cero likes en el momento de la consulta, por lo que no hay validación comunitaria publicada.

## Enlaces

- Repositorio en Hugging Face: https://huggingface.co/ingenix/cellgemma-reproduction
- Sitio de ingenix: https://ingenix.ai/
- Página del equipo de ingenix: https://ingenix.ai/people/
- Checkpoint evaluado: `google/cellgemma-e4b` (referenciado en la model card; no se proporciona URL directa en la información disponible)
- No se han encontrado en la búsqueda web papers, blogs, repositorios adicionales ni demos específicos de este repositorio.
