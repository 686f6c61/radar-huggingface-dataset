# husnainbinmunawar/docfusion-graph-modality-calibration-experimental

## Resumen

DocFusion graph-modality calibration (experimental) es un checkpoint experimental publicado por el usuario husnainbinmunawar, orientado a la calibración de temperatura condicionada por modalidad sobre el residuo de orden de grafo de DocFusion, un sistema de análisis de documentos. No se trata de un modelo de lenguaje generativo, sino de un artefacto de investigación que ajusta la confianza de las predicciones de un pipeline multimodal de comprensión de documentos (document AI y layout analysis). El repositorio tiene un tamaño de 0,0 GB y no registra descargas ni interacciones, lo que sugiere un estado muy incipiente o puramente experimental.

La model card describe un entrenamiento real de calibración de temperatura condicional por modalidad, con una partición de 49 documentos para ajuste y 13 para selección, manteniendo 18 documentos de validación oficial intactos (disjuntos a nivel de documento). El checkpoint declara una verificación superada (PASS) con un Kendall tau de 0,668813 y un MAE de rango de 0,112153, preservando las predicciones argmax de entidades y relaciones. El propio autor acota el alcance: se trata de evidencia numérica derivada de DocLayNet, no de extracción OCR/PDF/semántica ni de generalización a producción.

Por su naturaleza, este artefacto no compite con modelos fundacionales: es una pieza de calibración dentro de un sistema mayor. Su relevancia es metodológica, ya que ilustra cómo ajustar la confianza de salidas multimodales sin alterar las decisiones discretas del modelo base. No se dispone de información sobre arquitectura interna, número de parámetros ni contexto.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | no disponible (artefacto de calibración sobre DocFusion; no se detalla la arquitectura subyacente) |
| Parametros totales | no disponible |
| Parametros activos | no aplica (no es un modelo MoE) |
| Longitud de contexto | no disponible |
| Tipos de cuantizacion | no disponible |
| Idiomas soportados | no disponible |
| Licencia | CDLA-Permissive-1.0 |
| Formato de pesos | no disponible (librería declarada: pytorch; el repositorio ocupa 0,0 GB) |

## Arquitectura y entrenamiento

No se dispone de detalles sobre la arquitectura del modelo base DocFusion ni sobre la estructura interna del módulo de calibración. La información disponible indica que se trata de una calibración de temperatura condicionada por modalidad aplicada sobre el residuo de orden de grafo (graph-order residual) de DocFusion. El ajuste se realizó con 49 documentos para entrenamiento y 13 para selección, con partición disjunta a nivel de documento, y se reservaron 18 documentos de validación oficial sin tocar.

El proceso declara una verificación superada con un Kendall tau de 0,668813 y un MAE de rango de 0,112153, manteniendo intactas las predicciones argmax de entidades y relaciones. El autor indica que todas las puertas estrictas, tanto en condiciones completas como con modalidades ausentes, se superaron. No se especifican número de tokens de entrenamiento, composición del dataset más allá de su origen en DocLayNet, ni si se emplearon técnicas de RLHF o DPO, algo improbable dado el carácter de calibración del artefacto.

## Capacidades

- Calibración de confianza de predicciones en un pipeline de análisis de documentos, condicionada por modalidad.
- Preservación de las predicciones argmax de entidades y relaciones del modelo base.
- Funcionamiento bajo condiciones de modalidad completa y de modalidad ausente, según las puertas estrictas declaradas.
- Evaluación de orden de ranking mediante Kendall tau y MAE de rango.
- No se documentan capacidades de generación de texto, razonamiento, código, matemáticas, visión general, tool calling, agentes ni multilingüismo.

## Casos de uso

- Investigación en calibración multimodal: usar el checkpoint como referencia para estudiar cómo la temperatura condicionada por modalidad afecta a la confianza de un sistema de análisis de documentos.
- Reproducción de experimentos: el identificador de experimento y el SHA-256 del checkpoint permiten replicar la verificación y comparar resultados con variantes propias.
- Análisis de robustez ante modalidades ausentes: las puertas estrictas declaradas permiten evaluar el comportamiento del pipeline cuando falta una modalidad de entrada.
- Evaluación de ranking en document AI: el Kendall tau y el MAE de rango sirven como métricas de referencia para comparar métodos de calibración alternativos.
- Integración en pipelines de DocLayNet: como módulo de post-proceso que ajusta la confianza sin alterar las decisiones discretas de entidades y relaciones.
- Estudio metodológico de particiones disjuntas: la separación por documento entre ajuste, selección y validación sirve de plantilla para evitar fugas de datos en experimentos similares.

## Benchmarks y rendimiento

| Metrica | Valor |
|---|---|
| Kendall tau (completo) | 0,668813 |
| MAE de rango (completo) | 0,112153 |
| Predicciones argmax de entidades/relaciones | preservadas |
| Verificación fresca | PASS |
| Puertas estrictas (modalidad completa y ausente) | superadas |

No se han publicado resultados comparativos frente a otros modelos en la información disponible.

## Requisitos de hardware

- VRAM estimada: no disponible; el repositorio ocupa 0,0 GB, lo que sugiere un artefacto de pequeño tamaño, pero no se confirma.
- GPU recomendadas: no disponible.
- Compatibilidad con GPU de consumo: no confirmada; por el tamaño del repositorio podría ser viable, pero no hay datos que lo verifiquen.
- Opciones de despliegue: no disponible (librería declarada: pytorch).
- Latencia y throughput: no disponibles.

## Comparativa con modelos similares

No disponible. No se han identificado en la información proporcionada modelos comparables de calibración de modalidad sobre DocFusion ni alternativas equivalentes con datos verificables.

## Limitaciones y advertencias

- El autor acota explícitamente el alcance: es evidencia numérica derivada de DocLayNet, no extracción OCR/PDF/semántica ni generalización a producción.
- El checkpoint no modifica el modelo insignia DocFusion congelado; su utilidad está limitada al contexto experimental.
- El repositorio no registra descargas ni interacciones y ocupa 0,0 GB, lo que puede indicar que los pesos no están publicados o que el artefacto es mínimo.
- No se dispone de información sobre sesgos, riesgo de alucinación ni comportamiento multilingüe.
- La licencia CDLA-Permissive-1.0 permite uso comercial, pero al ser un artefacto experimental sin documentación de producción, se recomienda validación propia antes de cualquier despliegue.
- No hay datos sobre idiomas soportados ni sobre el rendimiento fuera del conjunto DocLayNet.

## Enlaces

- Hugging Face: https://huggingface.co/husnainbinmunawar/docfusion-graph-modality-calibration-experimental
- No se han encontrado otros enlaces (papers, blogs, repos, demos) en la información disponible.
