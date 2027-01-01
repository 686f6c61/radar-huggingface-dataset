# mulbio/ehr-txt-jepa-base

## Resumen

`mulbio/ehr-txt-jepa-base` es un checkpoint preentrenado del componente EHRJEPA dentro de MulBio, un proyecto open source de modelo mundial biomédico multimodal desarrollado por mulbio (repositorio en GitHub de mleming). El modelo pertenece a la etapa 1 (fase `ehr`) del pipeline y está diseñado para extraer representaciones de historiales clínicos electrónicos (EHR) estructurados y notas clínicas, proyectándolos sobre una variedad de paciente compartida en tiempo continuo junto con imagen médica 2D/3D y secuenciación genómica completa.

Se trata de un modelo muy pequeño: 357.954 parámetros en 107 tensores, con `depth` de 2, `embed_dim` de 64 y un vocabulario de 512 tokens, lo que indica un diseño de juguete o de referencia metodológica más que un modelo de producción. Su relevancia actual radica en que forma parte de una iniciativa abierta de "world model" biomédico que busca unificar modalidades clínicas heterogéneas en un espacio latente común, y en que se distribuye íntegramente en `safetensors` sin datos de participantes.

La licencia Apache 2.0 y la ausencia total de datos clínicos en el repositorio facilitan su uso para investigación y benchmarking metodológico, aunque el propio autor lo declara no apto para diagnóstico clínico.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | EHRJEPA (variante JEPA, Joint Embedding Predictive Architecture, para EHR) |
| Parametros totales | 357.954 (107 tensores) |
| Parametros activos | no disponible (no es MoE) |
| Longitud de contexto | no disponible |
| Tipos de cuantizacion | no disponible; pesos en float32 (100 %) e int64 (0 %) |
| Idiomas soportados | no disponible (el vocabulario de 512 tokens sugiere tokenización específica del dominio, no multilingüe general) |
| Licencia | Apache 2.0 |
| Formato de pesos | safetensors (`model.safetensors`), librería `mulbio` |

Parámetros de configuración adicionales: `depth` = 2, `embed_dim` = 64, `vocab_size` = 512, `pretrained_text_trunk` = False, etapa de pipeline Stage 1 (`ehr`), versión MulBio `0.1.8` (commit `55028ae`).

## Arquitectura y entrenamiento

EHRJEPA es una arquitectura de tipo JEPA (Joint Embedding Predictive Architecture) aplicada a historiales clínicos electrónicos. En lugar de predecir tokens o píxeles directamente, las arquitecturas JEPA predicen representaciones latentes de partes ocultas de la entrada, lo que las hace adecuadas para modelar trayectorias longitudinales de pacientes en tiempo continuo. El checkpoint tiene una profundidad de solo 2 capas y una dimensión de embedding de 64, con un vocabulario de 512 entradas y sin tronco de texto preentrenado (`pretrained_text_trunk` = False), lo que implica que la torre de texto se entrenó desde cero sobre el vocabulario específico del dominio.

El entrenamiento se realizó sobre cohortes múltiples de nivel "Tier-3" del proyecto MulBio, según indica la model card. No se especifican el número de tokens, la composición exacta de los datos, ni si se emplearon técnicas de RLHF o DPO; en un modelo de extracción de características de este tipo y tamaño, el entrenamiento supervisado por pares o por objetivos de predicción latente es lo esperable, pero el detalle no está disponible en la información proporcionada.

## Capacidades

- Extracción de características (pipeline `feature-extraction`) sobre EHR estructurado y notas clínicas.
- Representación de trayectorias longitudinales de pacientes en un espacio latente continuo, orientada a modelado de mundo biomédico.
- Integración conceptual en un pipeline multimodal más amplio (imagen médica 2D/3D, genómica y texto clínico) dentro de MulBio, aunque este checkpoint solo cubre la etapa `ehr`.
- Tokenización con vocabulario reducido (512 tokens) orientada al dominio clínico.
- No se documentan capacidades de generación de texto libre, razonamiento general, código, matemáticas, visión, tool calling, agentes ni modo de razonamiento extendido.

## Casos de uso

- Investigación metodológica en JEPA aplicada a salud: servir como punto de partida reproducible para estudiar cómo las arquitecturas predictivas latentes modelan series temporales clínicas con un coste computacional mínimo.
- Benchmarking de representaciones de EHR: usar los embeddings extraídos para comparar frente a codificadores tabulares o transformers clínicos en tareas downstream de clasificación de fenotipos.
- Prototipado de modelos de riesgo longitudinal: alimentar los embeddings de paciente en clasificadores ligeros para predecir eventos adversos a partir de historiales estructurados, siempre en entorno de investigación.
- Integración en el pipeline MulBio completo: combinar las representaciones EHR con las de imagen y genómica para experimentar con la "variedad de paciente compartida" descrita por el proyecto.
- Docencia y reproducción de resultados: su tamaño (358 K parámetros) permite ejecutar y modificar el modelo en CPU, facilitando la enseñanza de arquitecturas JEPA y de pipelines multimodales biomédicos.
- Validación de gobernanza de datos: emplear el repositorio como ejemplo de distribución de pesos en `safetensors` sin datos de participantes, útil para diseñar flujos de publicación seguros en proyectos clínicos.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible. La model card no incluye métricas de MMLU, HumanEval, GSM8K ni de tareas clínicas específicas (por ejemplo, AUROC en predicción de reingreso o mortalidad).

## Requisitos de hardware

- VRAM estimada para inferencia: inferior a 10 MB en float32 para los pesos (357.954 parámetros × 4 bytes ≈ 1,4 MB), más el overhead de activaciones, despreciable para cualquier GPU o CPU moderna.
- GPU recomendadas: no requiere GPU; cualquier CPU sirve. Funciona igualmente en RTX 4090, A100 o H100 sin aprovechamiento relevante del hardware.
- Cabe en cualquier GPU de consumo, incluida integrada, así como en Raspberry Pi o entornos sin acelerador.
- Opciones de despliegue: carga directa con `huggingface_hub` + `safetensors.torch.load_file`, tal como muestra la model card; la librería `mulbio` (repositorio GitHub de mleming) es la vía prevista. No se documenta soporte para vLLM, llama.cpp, Ollama ni TGI.
- Latencia y throughput estimados: no disponibles en la información proporcionada; por el tamaño del modelo, deberían ser del orden de milisegundos por lote pequeño en CPU.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Tarea | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| mulbio/ehr-txt-jepa-base | 357.954 | no disponible | Extracción de características EHR (JEPA) | Apache 2.0 | Hugging Face, 0 descargas |
| Modelos JEPA de imagen (por ejemplo, I-JEPA) | No disponible | no disponible | Representación visual | no disponible | Investigación |
| Codificadores clínicos tipo BEHRT o Med-BERT | Del orden de millones (no verificado en la información disponible) | no disponible | Predicción sobre EHR | no disponible | No disponible |

No se dispone de información verificada en la búsqueda para establecer una comparativa numérica fiable con alternativas concretas; los modelos citados son referencias de categoría y sus cifras no deben tomarse como datos confirmados.

## Limitaciones y advertencias

- Modelo de investigación: la propia model card indica "Research and methodological benchmarking only; not cleared for clinical diagnosis". No debe usarse para decisiones clínicas.
- Tamaño extremadamente reducido (358 K parámetros, `depth` 2, `embed_dim` 64): la capacidad representacional es muy limitada y probablemente insuficiente para tareas clínicas reales.
- Vocabulario de 512 tokens y `pretrained_text_trunk` = False: la cobertura lingüística y terminológica es restringida; el idioma no está declarado.
- Sin datos de entrenamiento públicos en la model card: no se conocen el volumen, la composición ni la demografía de las cohortes MulBio Tier-3, lo que impide evaluar sesgos poblacionales.
- Riesgo de alucinación no aplica en el mismo sentido que en modelos generativos al ser un extractor de características, pero sí existe riesgo de representaciones poco fiables fuera de la distribución de entrenamiento.
- Aunque la licencia Apache 2.0 permite uso comercial, la ausencia de validación clínica y la naturaleza experimental del pipeline desaconsejan su uso en producción sanitaria.
- El repositorio no contiene datos de participantes (según la declaración de gobernanza), pero cualquier integración posterior con datos clínicos reales debe cumplir la normativa aplicable (RGPD, HIPAA u otras).
- Cero descargas y cero likes en el Hub: no hay evidencia comunitaria de uso ni de validación independiente.

## Enlaces

- Hugging Face: https://huggingface.co/mulbio/ehr-txt-jepa-base
- Repositorio MulBio: https://github.com/mleming/mulbio
- No se han encontrado papers, blogs ni demos adicionales en la información proporcionada.
