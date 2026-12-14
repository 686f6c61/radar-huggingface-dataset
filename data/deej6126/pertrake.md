# DeeJ6126/PertRake

## Resumen

PertRake es un modelo bioinformático especializado en la predicción de perturbaciones químicas a nivel de célula única (single-cell perturbation prediction) sobre datos de scRNA-seq. Lo desarrolla el autor independiente DeeJ6126 y se distribuye con licencia MIT. No es un modelo de lenguaje: es un pipeline de dos etapas con un readout estadístico (Poisson-IPF) que predice cómo cambia el perfil transcriptómico de una población celular tras aplicar un fármaco a una dosis concreta.

El modelo desacopla el problema en tres componentes: un VAE entrenado solo con células control DMSO (7,40 M parámetros) que proyecta los perfiles control a proporciones génicas basales positivas sobre 14.000 genes; un anclaje poblacional (Basal-Gated Population Anchor, 14,96 M parámetros almacenados / 13,35 M activos en inferencia) que combina fingerprints químicos ECFP4 de RDKit, resúmenes de DMSO emparejados y la dosis para predecir las proporciones génicas esperadas tras el tratamiento; y un readout calibrado de Poisson con Iterative Proportional Fitting (IPF) sin parámetros aprendibles que genera recuentos discretos por célula.

Su relevancia es acotada pero clara: es un modelo muy pequeño (22,36 M parámetros almacenados en total, 0,2 GB de repo) con latencia de milisegundos en una sola GPU, pensado para cribado virtual de fármacos y priorización de experimentos in vitro. Está entrenado sobre el dataset Tahoe-100M (CC0-1.0) y su evaluación se limita a ese benchmark.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Pipeline híbrido: VAE disperso (control) + MLP anclaje poblacional + readout Poisson-IPF sin parámetros |
| Parametros totales | 22,36 M almacenados (20,75 M activos en inferencia) |
| Parametros activos | 20,75 M en inferencia (20,22 M excluyendo la cabeza de log-varianza del VAE) |
| Longitud de contexto | no disponible (no aplica; entrada fija de 14.000 genes) |
| Tipos de cuantizacion | no disponible (pesos PyTorch `.pt` en FP32) |
| Idiomas soportados | en (documentación; el modelo no procesa lenguaje) |
| Licencia | MIT |
| Formato de pesos | PyTorch `.pt` (checkpoints), `.npz` (estadísticos y PCA), `.csv` (eje génico) |

## Arquitectura y entrenamiento

El pipeline consta de tres bloques. Primero, un VAE entrenado exclusivamente con células DMSO control, con un decoder enmascarado de forma dispersa por 768 módulos de Reactome y MSigDB C3 (107.855 aristas no nulas sobre 9.002 genes) más 256 latentes residuales; su salida son proporciones génicas basales estrictamente positivas Q0. Segundo, un Basal-Gated Population Anchor que fusiona fingerprints químicos ECFP4 de 2.048 dimensiones (estandarizados con log1p), resúmenes de DMSO emparejados y la dosis (0,05 / 0,5 / 5,0 µM) para predecir las proporciones poblacionales post-tratamiento. Tercero, un readout Poisson-IPF con cero parámetros aprendibles que ejecuta cuatro pasos de IPF antes del muestreo, muestrea recuentos discretos con tamaños de librería emparejados al DMSO y aplica cuatro pasos de IPF posteriores escalados a CP10K.

El entrenamiento se realizó sobre Tahoe-100M, con tres semillas publicadas para el anclaje (42, 43, 44) y una para el VAE (42). El VAE se congela durante el entrenamiento del anclaje. La innovación destacable es el acoplamiento explícito entre un objetivo poblacional y un muestreo discreto calibrado, que evita el problema típico de los modelos generativos de scRNA-seq de producir medias suaves sin estructura de recuento realista. No se documenta uso de RLHF ni DPO (no aplica).

## Capacidades

- Predicción de perfiles transcriptómicos de célula única (matriz 256 × 14.000 en CP10K) tras aplicar un fármaco a una línea celular y dosis dadas.
- Predicción en espacio poblacional agregado: devuelve `target_pi`, las proporciones génicas esperadas tras la perturbación.
- Cálculo de una métrica de calibración de inferencia (`raking_kl`, KL de raking en nats).
- Acepta moléculas nuevas vía SMILES canónico mediante fingerprints ECFP4 de RDKit.
- Soporta tres dosis discretas: 0,05, 0,5 y 5,0 µM.
- Modo ensamble de 3 semillas (42, 43, 44) además del modo semilla única.
- No soporta tool calling, agentes, razonamiento multi-paso ni capacidades multilingües: no es un modelo de lenguaje.
- No procesa visión, audio ni texto libre.

## Casos de uso

- Cribado virtual de compuestos: dado un SMILES y una línea celular, generar el perfil transcriptómico esperado para priorizar qué fármacos pasar a validación experimental, reduciendo coste de ensayos in vitro.
- Priorización de dianas en descubrimiento de fármacos: comparar `target_pi` frente a controles para identificar genes con desplazamiento poblacional significativo antes de lanzar un experimento de laboratorio.
- Análisis de respuesta diferencial por línea celular: usar el escenario "new line" del benchmark para estimar cómo responde una línea cancerosa no vista a un compuesto ya caracterizado.
- Generación de datos sintéticos de scRNA-seq para aumento de dataset: producir matrices de recuentos calibradas (CP10K) para entrenar o validar otros modelos cuando no hay datos experimentales disponibles.
- Evaluación de dosis-respuesta discreta: comparar los tres niveles de dosis soportados para un mismo compuesto y línea, útil en estudios preliminares de ventana terapéutica.
- Reproducibilidad y benchmarking interno: servir como baseline ligero (2,56–4,18 ms por condición de 256 células en A800) en pipelines de evaluación de modelos de perturbación.
- Integración en flujos de bioinformática: al ser PyTorch puro con pesos de 0,2 GB, se puede embeber en notebooks o servicios de inferencia sin infraestructura pesada.

## Benchmarks y rendimiento

Evaluado sobre Tahoe-100M con 13.630 condiciones de test, 3 semillas de entrenamiento y 3 muestreos independientes de 256 células (48 líneas cancerosas, 353 fármacos padres deduplicados, 3 dosis):

| Tarea | Condiciones de test | Composite (0–100) | DEG RMSE (log1p CP10K) | PCA 64D SWD |
|---|---|---|---|---|
| Combo (pares fármaco–línea no vistos) | 1.322 | 73,17 ± 0,01 | 0,173 | 0,116 |
| New line (6 líneas no vistas) | 5.762 | 68,88 ± 0,05 | 0,208 | 0,122 |
| New drug (44 fármacos no vistos) | 5.562 | 56,51 ± 0,06 | 0,331 | 0,155 |
| Double new (líneas y fármacos no vistos) | 984 | 55,93 ± 0,11 | 0,345 | 0,155 |
| Overall (media de las cuatro tareas) | 13.630 | 63,62 ± 0,05 | — | — |

No se proporcionan comparaciones con otros modelos en la información disponible.

## Requisitos de hardware

- VRAM estimada: muy baja; el modelo completo ocupa 0,2 GB en disco y ~22 M parámetros, por lo que cabe en cualquier GPU consumer con holgura (menos de 2 GB en FP32, incluyendo buffers).
- GPU recomendadas: NVIDIA A800 (referencia del autor, latencia medida), A100, H100; cualquier RTX 3060 o superior es suficiente para inferencia.
- Cabe en GPU consumer: sí, en todas las RTX modernas e incluso en CPU para volúmenes pequeños.
- Despliegue: el autor publica un pipeline standalone (`PertRakePipeline`) instalable vía `pip install -e ".[inference]"` con dependencias `huggingface_hub` y `rdkit`. No se documenta soporte para vLLM, llama.cpp, Ollama ni TGI (no aplican a este tipo de modelo).
- Latencia: 2,56 ms por condición de 256 células con Q0 cacheado y 3,46–4,18 ms en arranque en frío desde células DMSO crudas, medido en una NVIDIA A800.
- Throughput: no disponible de forma explícita, pero la latencia por condición sugiere varios cientos de condiciones por segundo en A800.

## Comparativa con modelos similares

No se han publicado comparaciones con otros modelos de predicción de perturbaciones en la información disponible. Los modelos de referencia del área (scGen, CPA, ChemCPA, GEARS) no aparecen citados en la model card, por lo que no se ofrece tabla comparativa para no inventar datos.

## Limitaciones y advertencias

- El eje génico es fijo: las entradas deben ser recuentos UMI crudos no negativos ordenados exactamente como `tahoe100m/gene_axis_14000.csv`. Cualquier desalineación invalida la predicción.
- Solo soporta tres dosis discretas (0,05, 0,5 y 5,0 µM); no interpola concentraciones intermedias.
- El rendimiento cae de forma notable en fármacos no vistos (composite 56,51) y en el escenario "double new" (55,93) frente a pares vistos (73,17); la generalización química es la principal debilidad.
- Entrenado exclusivamente sobre Tahoe-100M; el dominio de aplicación queda restringido a las líneas cancerosas y compuestos de ese dataset. No hay garantía fuera de él.
- No es un modelo de lenguaje: no admite prompts en lenguaje natural, tool calling ni razonamiento. Cualquier uso conversacional es un error de categoría.
- Riesgo de alucinación en sentido biológico: puede generar perfiles plausibles pero incorrectos para compuestos con mecanismos de acción no representados en el entrenamiento.
- Licencia MIT permite uso comercial, pero el dataset de entrenamiento (Tahoe-100M) es CC0-1.0; conviene revisar las condiciones de atribución si se redistribuyen derivados.
- Repositorio con 0 descargas y 0 likes en el momento de la consulta: sin validación comunitaria independiente.
- La model card está truncada en la información proporcionada (sección "Unseen small molecules" incompleta), por lo que pueden existir limitaciones adicionales no recogidas aquí.

## Enlaces

- Hugging Face: https://huggingface.co/DeeJ6126/PertRake
- Repositorio de código: https://github.com/DeeJ6126/PertRake
- Dataset de entrenamiento: https://huggingface.co/datasets/tahoebio/Tahoe-100M
- Paper, blog o demo: no disponibles en la información proporcionada.
