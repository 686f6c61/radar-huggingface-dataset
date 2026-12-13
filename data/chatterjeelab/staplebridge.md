# ChatterjeeLab/StapleBridge

## Resumen

StapleBridge es un framework de código abierto centrado en química computacional para la optimización de péptidos líder mediante hidrocarbonación (stapling). No es un modelo de lenguaje generativo al uso: se trata de un sistema que construye un conjunto finito de intervenciones de stapling química y geométricamente factibles para cada péptido, aprende a clasificarlas y ejecuta el plan seleccionado con el mínimo número de ediciones de secuencia. Lo desarrolla ChatterjeeLab y se publica bajo licencia Apache 2.0.

El repositorio contiene el pipeline de entrenamiento principal y un checkpoint preentrenado representativo (semilla 42). El modelo propio de StapleBridge es muy pequeño (en torno a 142k parámetros según la model card) y funciona en CPU, aunque en la práctica requiere GPU porque invoca el prior congelado ESM2-650M y los oráculos de PeptiVerse por cada candidato. La relevancia actual reside en que aborda un problema de diseño de péptidos con control de soporte finito y edición mínima, un enfoque poco habitual frente a los generadores de secuencias de extremo a extremo.

La información publicada es escasa en cuanto a datos de entrenamiento, benchmarks y composición del dataset; el repositorio tiene 0 GB de tamaño declarado y no se han publicado resultados de evaluación en la información disponible. Esto limita la evaluación comparativa, pero la ficha se completa con los datos técnicos que sí aparecen en la model card.

## Especificaciones técnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Redes de política y valor (policy/value nets) con kernel controlado; no es un transformer generativo |
| Parametros totales | ~142k (modelo propio de StapleBridge) |
| Parametros activos | no disponible (no es MoE) |
| Longitud de contexto | no disponible (depende de ESM2-650M para el contexto de secuencia) |
| Tipos de cuantizacion | no disponible |
| Idiomas soportados | no disponible (dominio químico, no lingüístico) |
| Licencia | Apache 2.0 |
| Formato de pesos | checkpoint PyTorch `.pt` (`staplebridge_seed42_best.pt`) |

## Arquitectura y entrenamiento

StapleBridge no es un modelo de lenguaje: es un framework de optimización de péptidos que combina un modelo propio pequeño (policy/value nets con kernel controlado) con dependencias externas congeladas. El pipeline construye un "stack" de planes de stapling factibles, aprende a clasificarlos mediante un objetivo de control de soporte finito y ejecuta el plan elegido con edición mínima de secuencia. La model card indica que el código de entrenamiento en `staplebridge/training/` es numéricamente idéntico al que produjo el checkpoint publicado.

El entrenamiento depende de cuatro recursos externos que no se incluyen en el repositorio: ESM2-650M (`facebook/esm2_t33_650M_UR50D`), usado congelado como prior de secuencia y fuente de features; PeptiVerse como oráculo de propiedades; y los codificadores SMILES PeptideCLM-23M (`aaronfeller/PeptideCLM-23M-all`) y ChemBERTa-77M (`DeepChem/ChemBERTa-77M-MLM`), obligatorios porque el predictor de permeabilidad-penetrancia que define el objetivo está embebido con ChemBERTa. El objetivo principal optimiza la media del producto E/Z de permeabilidad-penetrancia de PeptiVerse; toxicidad, hemólisis y vida media solo se monitorizan, y solubilidad y afinidad de unión quedan excluidas del objetivo. La carga de oráculos es estricta (`strict: true`, `enable_fallback: false`): si el stack no carga, el entrenamiento aborta en lugar de degradar a una heurística.

## Capacidades

- Construcción de un conjunto finito de intervenciones de stapling química y geométricamente factibles para un péptido dado.
- Aprendizaje de ranking sobre esos planes de intervención.
- Ejecución del plan seleccionado con edición mínima de secuencia.
- Cálculo de distancia de edición y estado de diseño en el módulo de química.
- Integración con PeptiVerse mediante wrapper (`integrations/`).
- Uso de priors de referencia ESM2-650M y de anclaje/bloque para las features del plan head.
- Monitoreo de toxicidad, hemólisis y vida media (no optimizados).
- No soporta tool calling, function calling, agentes ni capacidades multilingües: es un sistema de dominio químico.

## Casos de uso

- Optimización de péptidos líder en descubrimiento temprano: dado un péptido candidato, StapleBridge genera y clasifica planes de stapling factibles para mejorar propiedades sin alterar en exceso la secuencia, lo que encaja en fases de hit-to-lead.
- Priorización de intervenciones químicas: el ranking aprendido permite descartar combinaciones de stapling geométricamente inviables antes de sintetizarlas, reduciendo el coste experimental.
- Edición mínima de secuencia en péptidos con restricciones de patente o de secuencia conocida: el objetivo de mínima edición preserva el esqueleto original.
- Filtrado previo a síntesis: el sistema evalúa permeabilidad-penetrancia vía PeptiVerse, útil para descartar candidatos con baja probabilidad de absorción antes de la fase de laboratorio.
- Monitorización de liabilities: aunque no se optimizan, los indicadores de toxicidad, hemólisis y vida media permiten descartar planes con perfiles desfavorables.
- Reproducción de investigación: el pipeline de entrenamiento numéricamente idéntico al del checkpoint permite reproducir el entrenamiento y adaptar la configuración a nuevos conjuntos de péptidos.
- Integración en pipelines de química computacional existentes mediante el wrapper de PeptiVerse y el esquema de datos documentado en `data/README.md`.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la información disponible.

## Requisitos de hardware

- El modelo propio (~142k parámetros) cabe holgadamente en CPU y en cualquier GPU consumer.
- En la práctica se necesita GPU porque el prior ESM2-650M congelado y los oráculos de PeptiVerse se invocan por cada candidato.
- VRAM estimada para inferencia: no disponible de forma explícita; ESM2-650M en precisión completa requiere del orden de varios GB, aunque la model card no da cifras.
- GPU recomendadas: no especificadas en la información disponible; cualquier GPU con suficiente VRAM para ESM2-650M y PeptiVerse.
- Opciones de despliegue: ejecución directa con PyTorch 2.12.1+cu130 (CUDA 13.0); no se mencionan vLLM, llama.cpp, Ollama ni TGI.
- Latencia y throughput: no disponibles.
- Entorno validado: Python 3.10.20, PyTorch 2.12.1+cu130, NumPy 2.0.2, PyYAML 6.0.3, RDKit 2026.03.5, transformers 4.46.0.

## Comparativa con modelos similares

No disponible. La información proporcionada no incluye modelos comparables de la misma categoría (optimización de péptidos mediante stapling) ni datos de rendimiento que permitan una comparación rigurosa.

## Limitaciones y advertencias

- El repositorio tiene 0 GB de tamaño declarado y 0 descargas; no hay evidencia de uso ni de validación externa.
- No se publican datos de entrenamiento, composición del dataset ni número de tokens.
- No se publican benchmarks ni resultados de evaluación; la model card indica que los pipelines de evaluación quedan fuera de esta release.
- El objetivo se limita a permeabilidad-penetrancia (producto E/Z de PeptiVerse); solubilidad y afinidad de unión están excluidas.
- Toxicidad, hemólisis y vida media solo se monitorizan, no se optimizan: no deben interpretarse como garantías de seguridad.
- Dependencia estricta de cuatro recursos externos (ESM2-650M, PeptiVerse, PeptideCLM-23M, ChemBERTa-77M); si falla la carga, el entrenamiento aborta.
- No se incluyen los pesos de terceros; el usuario debe obtenerlos y respetar sus licencias (ESM2 bajo términos de Meta, PeptiVerse y codificadores con sus propias condiciones).
- No se incluyen implementaciones de baselines, ablaciones, químicas alternativas ni pipelines de evaluación estructural o de docking.
- Licencia Apache 2.0 para el código y el checkpoint propio, sujeta a las licencias de las dependencias externas.
- No es un modelo de lenguaje: no debe evaluarse con métricas de NLP ni usarse para generación de texto.

## Enlaces

- Hugging Face: https://huggingface.co/ChatterjeeLab/StapleBridge
- ESM2-650M: https://huggingface.co/facebook/esm2_t33_650M_UR50D
- PeptideCLM-23M-all: https://huggingface.co/aaronfeller/PeptideCLM-23M-all
- ChemBERTa-77M-MLM: https://huggingface.co/DeepChem/ChemBERTa-77M-MLM
- PeptiVerse: no disponible (referenciado como `external/PeptiVerse` en la configuración)
