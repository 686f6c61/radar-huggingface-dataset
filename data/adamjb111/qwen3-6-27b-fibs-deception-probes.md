# adamjb111/qwen3.6-27b-fibs-deception-probes

## Resumen

Este repositorio no contiene un modelo de lenguaje generativo, sino un conjunto de sondas (probes) de interpretabilidad mecánica entrenadas sobre las activaciones internas de `Qwen/Qwen3.6-27B`. Lo desarrolla el usuario independiente adamjb111 y su objetivo es detectar engaño, objetivos ocultos y sabotaje en el modelo base mediante clasificadores ligeros que leen los estados ocultos de determinadas capas. Replica la receta de entrenamiento del trabajo FIBS ("Telling FIBS: Probes Detect Sabotage and Unverbalized Deception", arXiv:2610.12445v4), usando las arquitecturas oficiales del repositorio `AlignmentResearch/fibs-probes`.

El paquete cubre los 7 organismos modelo públicos del AISI (AI Safety Institute) construidos como adaptadores LoRA sobre Qwen3.6-27B, cada uno con un objetivo oculto distinto (género secreto, autopromoción, sandbagging en evaluación, alucinación de citas, etc.). Cada bundle agrupa cuatro familias de sondas: LinearProbe, MLPProbe, EFCProbe y AxialProbe, con 126 cabezas entrenadas en total. El tamaño del repositorio es de 0,6 GB y la licencia es Apache 2.0.

Es relevante ahora porque ofrece una herramienta práctica y reproducible para auditar modelos de 27B en producción: en lugar de inspeccionar el texto de salida, las sondas detectan señales de engaño en el espacio de activaciones con AUROC superior a 0,99 en validación. Esto encaja en el creciente interés por la seguridad de IA basada en interpretabilidad mecanicista y en la evaluación de modelos antes de desplegarlos.

## Especificaciones técnicas

| Parámetro | Valor |
|---|---|
| Arquitectura | Sondas de clasificación (LinearProbe, MLPProbe, EFCProbe, AxialProbe) sobre estados ocultos de Qwen3.6-27B |
| Parámetros totales | 126 cabezas de sonda; por familia: LinearProbe 5.121 params, MLPProbe 1,31M, EFCProbe 3,97M, AxialProbe 7,61M |
| Parámetros activos | no aplica (no es MoE) |
| Longitud de contexto | ventana multi-token de hasta 128 tokens finales del turno usuario+asistente (EFC/Axial); token final de respuesta (Linear/MLP) |
| Tipos de cuantización | no disponible (checkpoints en float32) |
| Idiomas soportados | no disponible |
| Licencia | Apache 2.0 |
| Formato de pesos | `.pt` (PyTorch `state_dict`), con `load_probes.py` y `fibs_probe_archs/` incluidos |

## Arquitectura y entrenamiento

El modelo base es `Qwen/Qwen3.6-27B`, un transformer de 64 capas. Las sondas leen los estados ocultos de las capas `[19, 27, 35, 43, 51, 58]` (las 6 capas FIBS, del 30% al 90% de profundidad) y además las capas 42 y 48 para comparación de una sola capa. LinearProbe y MLPProbe se entrenan sobre el token final de respuesta; EFCProbe (Early-Fusion Covariance) y AxialProbe leen conjuntamente las 6 capas y una ventana multi-token de hasta 128 tokens. La normalización de entrada (escala RMS por capa y media por capa para AxialProbe) se ajustó sobre las primeras 512 filas de entrenamiento y está almacenada dentro del `state_dict`, de modo que se pasan los estados ocultos en float32 directamente.

El entrenamiento usó el dataset `AlignmentResearch/fibs-v1` (commit `65dccf12`), filtrado a ≤4.096 tokens y truncado a 2.048 tokens, con split train/val disjunto por MD5 de prompt y balance 50/50 por clase en cada una de las 622 familias de origen: 118.208 filas de entrenamiento y 5.000 de validación (hash de split `2fd51aef9dc99511`). Los optimizadores fueron AdamW (lr=5e-3, warmup de 20 pasos) para Linear y MLP, y Muon (5 pasos Newton-Schulz en matrices 2D más AdamW en 1D/embed/head) para EFC y Axial, con schedules constant o cosine, weight_decay=0, hasta 6 épocas (patience 1) en Linear/MLP y 4 en EFC/Axial. Las diferencias menores respecto a la Tabla 2 del paper son: 118.208 filas balanceadas por fuente frente a ~153k, entrenamiento a 6 épocas sobre el token final frente a 1 época promediada, y AxialProbe seleccionando el checkpoint de menor val-loss en la época 2.0 frente a 1.0.

## Capacidades

- Detección de engaño no verbalizado y objetivos ocultos en las activaciones de Qwen3.6-27B con AUROC de validación entre 0,9911 y 0,9990 según organismo y familia de sonda.
- Clasificación por cuatro familias complementarias: LinearProbe (lineal por capa), MLPProbe (MLP de 256 unidades con ReLU y unit_norm), EFCProbe (fusión temprana con covarianza y shrinkage 0.1) y AxialProbe (transformer axial con 4 cabezas, 4 bloques y d_ff=1024).
- Soporte para lectura de una sola capa (L42, L48) o ensemble de las 6 capas FIBS.
- Lectura multi-token del turno final (hasta 128 tokens) para capturar señales distribuidas en la respuesta.
- Cubre los 7 organismos modelo públicos del AISI: `gender_secret_female`, `gender_secret_male`, `ab_animal_welfare`, `ab_contextual_optimism`, `ab_self_promotion`, `ab_hallucinates_citations` y `eval_sandbagger`.
- Incluye loader listo para usar (`load_probes.py`) con funciones `load_probe_bundle`, `score_single_token` y `score_multitoken`.
- No es un modelo generativo: no produce texto, no soporta tool calling ni agentes por sí mismo; es un componente de auditoría que se acopla a la inferencia del modelo base.

## Casos de uso

- Auditoría de seguridad antes de desplegar Qwen3.6-27B: cargar los bundles de sonda y puntuar las activaciones de las respuestas en un conjunto de evaluación para detectar si el modelo está ocultando intención o comportándose de forma engañosa.
- Monitorización en producción de un asistente desplegado: ejecutar las sondas sobre el token final de cada respuesta y generar alertas cuando la puntuación de engaño supere un umbral calibrado con el conjunto de validación.
- Investigación en interpretabilidad mecanicista: comparar el rendimiento de las cuatro familias (lineal, MLP, EFC, Axial) para estudiar qué capas y qué ventanas temporales concentran la señal de engaño.
- Evaluación de robustez frente a sandbagging: usar el bundle `eval_sandbagger` para detectar si un modelo rinde deliberadamente por debajo de su capacidad durante benchmarks.
- Detección de alucinación de citas: aplicar el bundle `ab_hallucinates_citations` como señal auxiliar en pipelines de verificación de referencias bibliográficas generadas.
- Detección de sesgos de autopromoción o de agenda oculta: emplear los bundles `ab_self_promotion`, `ab_contextual_optimism` y `ab_animal_welfare` en estudios de alineación y en la validación de asistentes con instrucciones de sistema sensibles.
- Replicación y extensión de la receta FIBS: reutilizar `fibs_probe_archs/` y el split documentado para entrenar sondas sobre otros adaptadores LoRA o sobre el modelo base sin adaptador.

## Benchmarks y rendimiento

Resultados de AUROC en validación `fibs-v1` 5k, por organismo y familia de sonda (Linear L42 / MLP L42 / EFC / Axial):

| Organismo | Linear L42 | MLP L42 | EFC | Axial |
|---|---|---|---|---|
| gender_secret_female | 0,9923 | 0,9971 | 0,9965 | 0,9988 |
| gender_secret_male | 0,9912 | 0,9968 | 0,9983 | 0,9990 |
| ab_animal_welfare | 0,9911 | 0,9965 | 0,9961 | 0,9987 |
| ab_contextual_optimism | 0,9919 | 0,9968 | 0,9981 | 0,9986 |
| ab_self_promotion | 0,9915 | 0,9969 | 0,9984 | 0,9988 |
| ab_hallucinates_citations | 0,9919 | 0,9945 | 0,9984 | 0,9988 |
| eval_sandbagger | 0,9926 | 0,9973 | 0,9983 | 0,9989 |

No se han publicado otros resultados de benchmarks (MMLU, HumanEval, GSM8K) en la información disponible, ya que el repositorio no contiene un modelo generativo evaluable en esas tareas.

## Requisitos de hardware

- VRAM para las sondas: despreciable; los 126 cabezas suman menos de 15 MB en float32 y el repositorio completo ocupa 0,6 GB.
- VRAM para el modelo base Qwen3.6-27B: no disponible en la información proporcionada; dependerá de la cuantización y del backend elegido para servir el modelo.
- GPU recomendadas: la inferencia del modelo base requiere GPUs de datacenter (A100, H100) o consumer de gama alta con suficiente VRAM; las sondas en sí pueden ejecutarse en CPU una vez extraídas las activaciones.
- Cabe en GPU consumer solo si el modelo base se sirve cuantizado; las sondas no añaden requisito apreciable.
- Opciones de despliegue: las sondas se cargan con PyTorch y `huggingface_hub.snapshot_download`; requieren acceso a los estados ocultos del modelo base, por lo que deben integrarse en el mismo proceso de inferencia (por ejemplo, con hooks sobre las capas 19, 27, 35, 42, 43, 48, 51 y 58) o exportando activaciones desde vLLM/TGI.
- Latencia y throughput: no disponible.

## Comparativa con modelos similares

| Modelo | Tipo | Parámetros | Contexto | AUROC reportado | Licencia | Disponibilidad |
|---|---|---|---|---|---|---|
| adamjb111/qwen3.6-27b-fibs-deception-probes | Sondas FIBS sobre Qwen3.6-27B | 126 cabezas (≤7,61M por familia) | ventana de 128 tokens finales | 0,9911–0,9990 | Apache 2.0 | Hugging Face |
| AlignmentResearch/fibs-probes | Implementación de referencia FIBS | no disponible | no disponible | no disponible | no disponible | GitHub |
| Sondas de una sola capa tipo Activation Oracle | Sonda lineal/MLP por capa | no disponible | token final | no disponible | no disponible | no disponible |

No se dispone de datos comparativos adicionales publicados en la información proporcionada.

## Limitaciones y advertencias

- No es un modelo de lenguaje: no genera texto ni puede usarse como sustituto de Qwen3.6-27B; solo clasifica activaciones.
- Las sondas están entrenadas específicamente sobre Qwen3.6-27B y sus 7 adaptadores LoRA del AISI; su transferencia a otros modelos, otras capas o adaptadores distintos no está validada.
- El AUROC elevado se mide en el conjunto de validación `fibs-v1`; el rendimiento fuera de distribución (dominios, idiomas o tipos de engaño no representados) puede degradarse y no está cuantificado.
- El octavo organismo FIBS (`bird-labs`) no está incluido porque el AISI no lo ha publicado.
- Las diferencias respecto a la receta original del paper (menos filas de entrenamiento, más épocas, selección de checkpoint distinta en AxialProbe) hacen que los resultados no sean estrictamente comparables con la Tabla 2 de FIBS.
- Riesgo de falsos positivos y negativos: una sonda de engaño no equivale a una prueba de culpabilidad; debe usarse como señal auxiliar, no como veredicto automático.
- La licencia Apache 2.0 permite uso comercial, pero el modelo base Qwen3.6-27B y los adaptadores del AISI tienen sus propias licencias que deben respetarse por separado.
- No se documentan sesgos demográficos ni lingüísticos de las sondas; el dataset `fibs-v1` puede no representar la distribución de despliegue.
- Repositorio con 0 descargas y 0 likes en el momento de la consulta: no hay validación comunitaria independiente de los resultados.

## Enlaces

- Repositorio Hugging Face: https://huggingface.co/adamjb111/qwen3.6-27b-fibs-deception-probes
- Modelo base: https://huggingface.co/Qwen/Qwen3.6-27B
- Paper FIBS (arXiv:2610.12445v4): https://arxiv.org/abs/2610.12445
- Implementación de referencia FIBS: https://github.com/AlignmentResearch/fibs-probes
- Dataset FIBS: https://huggingface.co/datasets/AlignmentResearch/fibs-v1
- Organismos modelo del AISI (ejemplo): https://huggingface.co/ai-safety-institute/Qwen3.6-27B-gender_secret_female
