# mertefesensoy/SolGraph-38M-V2

## Resumen

SolGraph 38M V2 es un modelo de grafos basado en transformer (graph transformer) desarrollado por mertefesensoy para predecir la solubilidad acuosa de compuestos químicos a partir de su representación SMILES. El modelo devuelve logS, el logaritmo en base 10 de la solubilidad en mol/L, una magnitud estándar en química farmacéutica y medioambiental. Con 37.999.354 parámetros entrenables y un checkpoint de 152 MB en safetensors, está diseñado para ser ligero y ejecutable en CPU sin GPU ni token de Hugging Face.

La versión publicada en el repositorio V2 corresponde en realidad al checkpoint V3, que mejora el MAE de test un 9,4 % respecto al V2 original gracias a un encoder entrenado sobre tres millones de estructuras. El modelo emplea 12 bloques transformer sobre grafos moleculares y una rama de descriptores, y se evaluó sobre AqSolDB con una partición por scaffolds (1.452 moléculas en 505 grupos). Es relevante porque ofrece una alternativa open source (licencia MIT) y de bajo coste computacional para cribado temprano de solubilidad en pipelines de quimioinformática.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Graph transformer (12 bloques transformer sobre grafos moleculares) con rama de descriptores |
| Parametros totales | 37.999.354 entrenables (37.999.419 en metadatos del Hub) |
| Parametros activos | No aplica (no es MoE) |
| Longitud de contexto | No disponible (entrada: grafo molecular de 1 a 128 átomos) |
| Tipos de cuantizacion | No disponible (pesos en safetensors, 152 MB) |
| Idiomas soportados | No aplica (zxx; entrada SMILES, salida numérica) |
| Licencia | MIT |
| Formato de pesos | safetensors (state dictionary de PyTorch) |

## Arquitectura y entrenamiento

SolGraph 38M V2 es un graph transformer de 12 bloques que procesa grafos moleculares construidos con RDKit a partir de cadenas SMILES. El modelo incorpora además una rama de descriptores moleculares que, según la model card, cambió el state dictionary respecto al V2 original. El checkpoint V3 se entrenó con un encoder nuevo sobre tres millones de estructuras, lo que redujo el MAE de test un 9,4 % frente al V2. Los tags de la model card indican aprendizaje autosupervisado y multi-task learning, aunque no se detalla la composición exacta del dataset ni el número total de tokens o moléculas de entrenamiento.

Los datasets referenciados en el repositorio son AqSolDB (maomlab/AqSolDB), MOSES (katielink/moses), OpenADMET ExpansionRx Challenge (openadmet/openadmet-expansionrx-challenge-train-data) y PubChem 10M canonicalizado (sagawa/pubchem-10m-canonicalized). La evaluación se realizó con una partición por scaffolds (scaffold split, semilla 442, 505 grupos) sobre 1.452 moléculas de test de AqSolDB. No se especifica en la información disponible si hubo RLHF, DPO u otras técnicas de ajuste fino.

## Capacidades

- Regresión de solubilidad acuosa (logS) a partir de SMILES de una sola estructura con 1 a 128 átomos.
- Procesamiento de grafos moleculares mediante RDKit y un graph transformer de 12 bloques.
- Inferencia en CPU sin GPU ni token de Hugging Face; también soporta `device="cuda"` si hay PyTorch con CUDA.
- Interfaz de línea de comandos (`predict.py`) y API de Python (`load_model`, `predict`).
- No soporta wildcards en SMILES.
- Descarta la estereoquímica de la molécula.
- No acepta pH, temperatura ni forma sólida como entradas.
- No dispone de tool calling, agentes, razonamiento multi-paso ni capacidades multilingües (la salida es un valor numérico).

## Casos de uso

- Cribado temprano de solubilidad en descubrimiento de fármacos: el modelo estima logS de candidatos a partir de SMILES antes de síntesis, permitiendo priorizar compuestos con mayor probabilidad de solubilidad aceptable y reducir el número de ensayos experimentales.
- Filtrado de librerías químicas virtuales: integrado en un pipeline de RDKit, puede puntuar miles de estructuras en CPU y descartar aquellas con logS por debajo de un umbral definido por el proyecto.
- Análisis de solubilidad en química medioambiental: estimación rápida de la persistencia y movilidad de contaminantes en agua a partir de su estructura, como primera aproximación antes de mediciones analíticas.
- Docencia e investigación comparativa: el modelo sirve como referencia reproducible (licencia MIT, pesos abiertos) para comparar métodos de graph ML en tareas de regresión de propiedades moleculares.
- Generación de características para modelos posteriores: las predicciones de logS pueden usarse como descriptor adicional en modelos de absorción, toxicidad o biodisponibilidad, siempre con las advertencias de la model card.
- Validación de pipelines de quimioinformática: el ejemplo de CPU (`CCO` → 0,7755 logS; `CC(=O)O` → 0,7316 logS) permite verificar la instalación y la reproducibilidad del entorno antes de escalar a lotes mayores.
- Exploración de relaciones estructura-propiedad: la visualización de estados ocultos por capa en la demo permite inspeccionar cómo el modelo representa cambios estructurales, aunque la model card advierte que no establece importancia causal.

## Benchmarks y rendimiento

Resultados declarados por el autor en el model-index (no verificados, `verified: false`) sobre AqSolDB, partición scaffold (1.452 moléculas, 505 grupos, semilla 442):

| Metrica | Valor |
|---|---|
| MAE (logS) | 0,736915 |
| RMSE (logS) | 1,024983 |
| R² | 0,839533 |

La model card indica que el checkpoint V3 lidera en MAE, RMSE y R² frente a SolGraph-6M-AqSolDB, SolGraph-38M-AqSolDB (V1) y el V2 original, usando la misma partición de test. No se proporcionan en la información disponible los valores numéricos de esos modelos comparados ni resultados de benchmarks externos adicionales.

## Requisitos de hardware

- VRAM estimada para inferencia: no disponible de forma explícita; con 37,999 M de parámetros y pesos de 152 MB en safetensors, la inferencia cabe holgadamente en memoria de CPU y en cualquier GPU consumer.
- GPU recomendadas: no se especifican; el modelo está pensado para ejecutarse en CPU. La model card menciona `device="cuda"` para GPUs NVIDIA con PyTorch CUDA.
- Cabe en GPU consumer: sí, por tamaño (152 MB de pesos); no se detalla el consumo exacto de memoria durante la inferencia con grafos de hasta 128 átomos.
- Opciones de despliegue: script propio `predict.py` con PyTorch 2.9.1, RDKit 2025.3.6, NumPy 2.2.6 y safetensors 0.8.0; descarga vía `huggingface_hub` (`hf download`). No se mencionan vLLM, llama.cpp, Ollama ni TGI (no aplican a un graph transformer de regresión).
- Latencia y throughput: no disponibles. La demo de 89 segundos muestra pasos de optimizador acelerados y un forward pass por 12 bloques transformer, sin cifras de latencia.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto / entrada | Rendimiento en AqSolDB (test scaffold) | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| SolGraph 38M V2 (checkpoint V3) | 37.999.354 | Grafo de 1–128 átomos | MAE 0,7369; RMSE 1,0250; R² 0,8395 | MIT | Hugging Face, pesos safetensors |
| SolGraph-6M-AqSolDB | No disponible | No disponible | No disponible (la model card indica que V3 lidera) | No disponible | Hugging Face |
| SolGraph-38M-AqSolDB (V1) | No disponible | No disponible | No disponible (la model card indica que V3 lidera) | No disponible | Hugging Face |
| SolGraph 38M V2 original | No disponible | No disponible | No disponible (V3 mejora MAE un 9,4 %) | MIT | Hugging Face (revisión `v2-original`) |

No se dispone en la información proporcionada de comparativas con modelos externos de predicción de solubilidad (por ejemplo, enfoques clásicos de QSAR o modelos de lenguaje químico).

## Limitaciones y advertencias

- La model card advierte que los resultados son para comparaciones de investigación y docencia; el modelo no puede establecer absorción de fármacos, toxicidad, seguridad ni dosificación.
- Riesgo de alucinación en el sentido de predicciones numéricas poco fiables fuera del dominio de entrenamiento; el MAE de 0,737 logS implica un error medio de aproximadamente un factor 5,5 en concentración.
- Entrada restringida: SMILES válido de una sola estructura con 1–128 átomos; no admite wildcards.
- Descarta la estereoquímica y no considera pH, temperatura ni forma sólida, factores que afectan la solubilidad real.
- Los benchmarks son autodeclarados (`verified: false`) y la comparación con versiones anteriores es retrospectiva sobre la misma partición de 1.452 moléculas.
- Sesgos conocidos: no disponibles en la información proporcionada; el dataset AqSolDB y los datos de PubChem/MOSES pueden introducir sesgos de cobertura química.
- Licencia MIT: permite uso comercial, pero la model card limita explícitamente el alcance a investigación y docencia para las conclusiones químicas.
- En producción, el cambio de state dictionary entre V2 y V3 obliga a descargar módulos y pesos juntos en un directorio limpio; para reproducir el V2 original hay que usar `--revision v2-original`.

## Enlaces

- Hugging Face: https://huggingface.co/mertefesensoy/SolGraph-38M-V2
- Notebook de inicio rápido: https://huggingface.co/mertefesensoy/SolGraph-38M-V2/blob/main/quickstart.ipynb
- Demo en vídeo (89 s): https://huggingface.co/mertefesensoy/SolGraph-38M-V2/resolve/main/SolGraph-38M-V2.mp4
- Colección de releases: https://huggingface.co/collections/mertefesensoy/solgraph-aqueous-solubility-from-smiles-6b1dc1d80a6b14db7fdc00b1
- Pesos: https://huggingface.co/mertefesensoy/SolGraph-38M-V2/resolve/main/model.safetensors?download=true
- Evaluación JSON: https://huggingface.co/mertefesensoy/SolGraph-38M-V2/blob/main/evaluation.json
- Archivo V2 original: https://huggingface.co/mertefesensoy/SolGraph-38M-V2/tree/v2-original
- SolGraph-6M-AqSolDB: https://huggingface.co/mertefesensoy/SolGraph-6M-AqSolDB
- SolGraph-38M-AqSolDB (V1): https://huggingface.co/mertefesensoy/SolGraph-38M-AqSolDB
- Perfil del colaborador: https://huggingface.co/Atilla-V-A
