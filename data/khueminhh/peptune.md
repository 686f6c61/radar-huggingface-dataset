# khueminhh/PepTune

## Resumen

PepTune es un modelo generativo de difusión discreta enmascarada (masked discrete diffusion) diseñado para la generación de novo de péptidos terapéuticos, desarrollado por Sophia Tang, Yinuo Zhang y Pranam Chatterjee (Chatterjee Lab) y publicado en ICML 2025. El modelo aborda el problema de diseñar secuencias peptídicas que satisfagan simultáneamente múltiples propiedades terapéuticas —afinidad de unión, permeabilidad de membrana, solubilidad, resistencia a la bioincrustación y ausencia de hemólisis—, una tarea de optimización multiobjetivo en un espacio discreto de secuencias.

La innovación central de PepTune es el uso de búsqueda en árbol de Monte Carlo (MCTS) sobre la superficie de Pareto para guiar el proceso de difusión, refinando iterativamente conjuntos de secuencias no dominadas. El backbone generativo es un RoFormer de 768 dimensiones ocultas, 8 capas y 12 cabezas de atención, con un tokenizador SMILES basado en SPE (subword prediction encoding). El modelo se preentrena sobre un conjunto de 11 millones de secuencias peptídicas en formato SMILES.

El repositorio tiene un tamaño de 0,0 GB y no incluye los pesos en Hugging Face: el checkpoint preentrenado debe descargarse desde Google Drive según las instrucciones de la model card. Es relevante para investigadores en diseño computacional de fármacos y biología sintética que necesiten explorar el espacio de péptidos terapéuticos con restricciones multiobjetivo.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Difusión discreta enmascarada (MDLM) con backbone RoFormer (768 ocultas, 8 capas, 12 cabezas) |
| Parametros totales | no disponible |
| Parametros activos | no aplica (no es MoE) |
| Longitud de contexto | no disponible (generación condicionada por longitud de secuencia peptídica, hasta 100 en ejemplos) |
| Tipos de cuantizacion | no disponible (entrenamiento en fp64; no se documentan cuantizaciones) |
| Idiomas soportados | no disponible (dominio de secuencias peptídicas/SMILES, no lenguaje natural) |
| Licencia | Apache 2.0 |
| Formato de pesos | Checkpoint PyTorch (descarga desde Google Drive); no disponible en safetensors ni GGUF |

## Arquitectura y entrenamiento

PepTune se construye sobre el repositorio MDLM (Sahoo et al. 2024), empleando un modelo de difusión discreta enmascarada que corrompe secuencias mediante un proceso de enmascaramiento y aprende a reconstruirlas invirtiendo dicho proceso. El backbone es un RoFormer —transformer con atención rotatoria— de 768 dimensiones ocultas, 8 capas y 12 cabezas, con un tokenizador SMILES específico para péptidos (SPE) que incluye vocabulario y splits propios. El entrenamiento usa AdamW con learning rate 3e-4 y weight decay 0,075, precisión fp64, batching dinámico por longitud y programación de ruido configurable (loglinear, logpoly). Se monitoriza la pérdida de verosimilitud negativa de validación (`val/nll`) y se guardan los 10 mejores checkpoints.

El preentrenamiento se realiza sobre un dataset de 11 millones de secuencias peptídicas en formato SMILES. La generación guiada combina MCTS con la difusión: el árbol de búsqueda explora secuencias parcialmente desenmascaradas y selecciona ramas según un frente de Pareto sobre cinco funciones de puntuación terapéutica (afinidad de unión mediante transformer de atención cruzada, solubilidad mediante XGBoost, permeabilidad, resistencia a bioincrustación y hemólisis). Esta combinación de MCTS con difusión discreta para optimización multiobjetivo es la contribución técnica principal frente a enfoques de generación condicionada convencionales.

## Capacidades

- Generación de novo de secuencias peptídicas en formato SMILES optimizadas para múltiples propiedades terapéuticas simultáneas.
- Optimización multiobjetivo guiada por MCTS sobre frentes de Pareto, permitiendo explorar compromisos entre afinidad, solubilidad, permeabilidad, bioincrustación y hemólisis.
- Generación condicionada a proteína diana: soporta dianas predefinidas (AMHR, TFR, GFAP, GLP-1R, GLAST, NCAM, cereblon, ligasa E3, SKP2, p53, EGFP) y dianas personalizadas mediante secuencia de aminoácidos.
- Generación incondicional de péptidos mediante el script `generate_unconditional.py`.
- Puntuación integrada de propiedades terapéuticas mediante clasificadores preentrenados (transformer de atención cruzada para afinidad, XGBoost para solubilidad, y predictores específicos para el resto).
- Análisis de péptidos mediante utilidades `PeptideAnalyzer`.
- No soporta tool calling, agentes, visión, audio ni conversación en lenguaje natural: es un modelo de dominio científico, no un LLM de propósito general.

## Casos de uso

- Diseño de péptidos dirigidos a dianas terapéuticas validadas: el modelo permite generar candidatos contra dianas como GLP-1R o p53 especificando el nombre de la proteína, aprovechando la afinidad de unión modelada por el transformer de atención cruzada para priorizar secuencias con mayor probabilidad de interacción.
- Optimización multiobjetivo de candidatos líderes: en lugar de optimizar una propiedad aislada, PepTune genera conjuntos de Pareto que permiten al investigador seleccionar compromisos entre solubilidad, permeabilidad y ausencia de hemólisis, reduciendo el número de ciclos de diseño-síntesis-ensayo.
- Exploración de péptidos permeables a membrana: el objetivo de permeabilidad integrado permite generar secuencias con mayor probabilidad de internalización celular, útil para péptidos intracelulares o dirigidos a dianas citoplasmáticas como cereblon o SKP2.
- Diseño de péptidos no hemolíticos para uso sistémico: la inclusión de la puntuación de hemólisis como objetivo permite filtrar secuencias con menor riesgo de toxicidad hematológica en etapas tempranas del descubrimiento.
- Generación de péptidos contra dianas personalizadas: mediante la sobrescritura de `+prot_seq` y `+prot_name` en Hydra, el modelo puede aplicarse a proteínas no incluidas en la lista predefinida, ampliando su uso a proyectos de investigación específicos.
- Investigación en métodos generativos para biología computacional: el código permite reproducir el preentrenamiento y la generación guiada por MCTS, sirviendo como base para experimentar con programaciones de ruido, funciones de puntuación adicionales o variantes del backbone.
- Filtrado y priorización en pipelines de descubrimiento: los clasificadores de propiedades integrados pueden reutilizarse para puntuar bibliotecas peptídicas existentes antes de su síntesis, independientemente de la generación.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible.

## Requisitos de hardware

- VRAM estimada para inferencia: no disponible. El backbone (768 ocultas, 8 capas, 12 cabezas) es de tamaño moderado, pero el entrenamiento en fp64 y la ausencia de datos de parámetros totales impiden una estimación fiable.
- GPU recomendadas: no disponible en la información proporcionada. El entrenamiento en fp64 sugiere el uso de GPUs con soporte de doble precisión (A100, H100) para preentrenamiento; la inferencia podría ejecutarse en GPUs consumer, pero no se documenta.
- Compatibilidad con GPU consumer: no confirmada; el checkpoint no está en formato GGUF ni cuantizado.
- Opciones de despliegue: scripts propios del repositorio (`scripts/train.sh`, `scripts/generate_mcts.sh`, `scripts/generate_unconditional.sh`) con entorno Conda (`src/environment.yml`) y configuración Hydra. No se documenta soporte para vLLM, llama.cpp, Ollama ni TGI.
- Latencia y throughput: no disponibles.

## Comparativa con modelos similares

No se dispone de datos de benchmarks ni de especificaciones comparables en la información proporcionada para establecer una comparativa rigurosa con otros modelos de generación de péptidos (por ejemplo, modelos de difusión condicionada o generadores autoregresivos de péptidos). Se indica "no disponible".

## Limitaciones y advertencias

- Los pesos no están alojados en Hugging Face: deben descargarse manualmente desde Google Drive, lo que dificulta la reproducibilidad y la integración en pipelines automatizados.
- El repositorio tiene un tamaño de 0,0 GB, por lo que no contiene los checkpoints ni el dataset; es necesario descargar ambos por separado.
- El modelo está entrenado sobre secuencias peptídicas en formato SMILES, no sobre lenguaje natural: no es un LLM y no debe usarse para tareas de texto general.
- Las propiedades terapéuticas se estiman mediante predictores computacionales (transformer de afinidad, XGBoost de solubilidad, etc.), no mediante validación experimental; las predicciones pueden no correlacionar con resultados in vitro o in vivo.
- Riesgo de sesgo en el dataset de 11 millones de secuencias: la distribución de péptidos podría favorecer ciertos motivos o longitudes, limitando la diversidad de las generaciones.
- La generación guiada por MCTS tiene un coste computacional elevado y requiere configurar rutas (`base_path`, `HOME_LOC`, `ENV_LOC`) y directorios de salida manualmente.
- Licencia Apache 2.0: permite uso comercial y modificación, pero no se documentan restricciones adicionales sobre los datos de entrenamiento ni sobre los pesos de los clasificadores de puntuación.
- No se documentan limitaciones de contexto o idioma porque el modelo no opera sobre texto; la longitud de generación está acotada por la longitud de secuencia peptídica especificada (hasta 100 en los ejemplos).
- No se han publicado resultados de benchmarks en la información disponible, por lo que no es posible evaluar su rendimiento frente a alternativas.

## Enlaces

- Repositorio Hugging Face: https://huggingface.co/khueminhh/PepTune
- Paper PepTune (arXiv): https://arxiv.org/abs/2412.17780
- Paper MDLM (arXiv): https://arxiv.org/abs/2406.07524
- Repositorio MDLM: https://github.com/kuleshov-group/mdlm
- Web de Sophia Tang: https://sophtang.github.io/
- LinkedIn de Yinuo Zhang: https://www.linkedin.com/in/yinuozhang98/
- Chatterjee Lab: https://www.chatterjeelab.com/
- Checkpoint preentrenado MDLM: https://drive.google.com/file/d/1oXGDpKLNF0KX0ZdOcl1NZj5Czk2lSFUn/view?usp=sharing
- Transformer de afinidad de unión: https://drive.google.com/file/d/128shlEP_-rYAxPgZRCk_n0HBWVbOYSva/view?usp=sharing
- Dataset de péptidos: https://drive.google.com/file/d/1yCDr641WVjCtECg3nbG0nsMNu8j7d7gp/view?usp=drive_link
