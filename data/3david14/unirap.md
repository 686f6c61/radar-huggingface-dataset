# 3David14/UniRAP

## Resumen

UniRAP es un modelo de segmentación de imagen orientado a robótica y razonamiento de affordances a nivel de parte, desarrollado por el autor 3David14 como un fine-tuning del modelo base PolyU-ChenLab/UniPixel-3B. El modelo se presenta como parte del trabajo "Towards Unified Part-level Physical Affordance Reasoning and Actionable Perception" aceptado en NeurIPS 2026, y su objetivo es predecir máscaras de segmentación, cajas delimitadoras y candidatos de agarre (grasp) a partir de instrucciones en lenguaje natural, lo que lo sitúa en el ámbito del visual grounding aplicado a manipulación robótica.

El repositorio se encuentra en estado de subida en curso ("Upload in progress"), con checkpoints organizados por etapas (por ejemplo, S5_UniRAP_Text_Ref_Grasp_RealVLG_Finetuning y S2_Reason_Aff_Seg), cada uno autocontenido e incluyendo tokenizer, backbone y SAM2. El modelo se distribuye como pesos de investigación que requieren el código del proyecto para su uso, y no se ha publicado información sobre licencia, idiomas soportados ni resultados de benchmarks en la información disponible.

La relevancia actual del modelo radica en su enfoque unificado de percepción accionable: combinar segmentación a nivel de parte con razonamiento de affordances físicas y generación de candidatos de agarre, una capacidad poco común en modelos de segmentación convencionales y directamente aplicable a pipelines de robótica.

## Especificaciones técnicas

| Parámetro | Valor |
|---|---|
| Arquitectura | no disponible (fine-tuning de UniPixel-3B con backbone y SAM2; clases de modelo personalizadas) |
| Parámetros totales | no disponible (modelo base UniPixel-3B sugiere ~3B, no confirmado) |
| Parámetros activos | no aplica (no se indica que sea MoE) |
| Longitud de contexto | no disponible |
| Tipos de cuantización | no disponible |
| Idiomas soportados | no disponibles |
| Licencia | no disponible |
| Formato de pesos | no disponible (checkpoints por etapas con tokenizer, backbone y SAM2) |

## Arquitectura y entrenamiento

La información disponible indica que UniRAP es un fine-tuning de PolyU-ChenLab/UniPixel-3B, con checkpoints por etapas que integran tokenizer, backbone y SAM2 en cada carpeta. Las recetas de entrenamiento utilizan distintos subconjuntos de datos de UniPixel, RealVLG y RAGNet, y el dataset declarado es PolyU-ChenLab/UniPixel-SFT-1M. No se especifican el número de tokens de entrenamiento, la composición detallada del dataset ni si se emplearon técnicas de RLHF o DPO.

El modelo se organiza en etapas diferenciadas: S5 RealVLG predice máscaras, cajas y candidatos de agarre a partir de texto, mientras que S2 Reason Aff Seg predice máscaras. Las salidas son resultados de investigación en coordenadas de imagen. No se incluyen muestras de entrenamiento, estados de optimizador ni logs del entrenador en el repositorio. No se dispone de más detalles sobre innovaciones técnicas como decodificación especulativa o atención lineal.

## Capacidades

- Segmentación de imagen a nivel de parte a partir de instrucciones en lenguaje natural (visual grounding).
- Predicción de máscaras de segmentación (etapa S2 Reason Aff Seg).
- Predicción de cajas delimitadoras y candidatos de agarre (grasp) a partir de texto (etapa S5 RealVLG).
- Razonamiento de affordances físicas a nivel de parte.
- Percepción accionable orientada a robótica y manipulación.
- Soporte de tool calling / function calling: no disponible.
- Soporte de agentes y razonamiento multi-paso: no disponible.
- Capacidades multilingües: no disponibles.
- Capacidades especiales: salidas en coordenadas de imagen; requiere código del proyecto para las clases de modelo personalizadas.

## Casos de uso

- Manipulación robótica con instrucciones en lenguaje natural: el modelo predice máscaras, cajas y candidatos de agarre a partir de un prompt textual, lo que permite a un brazo robótico localizar y agarrar objetos descritos por el usuario en entornos reales.
- Segmentación de partes de objetos para planificación de agarre: la segmentación a nivel de parte permite identificar asas, cuellos o superficies agarrables en lugar de la silueta completa del objeto, mejorando la precisión del agarre.
- Investigación en affordance reasoning: el modelo sirve como base para experimentos académicos sobre razonamiento de affordances físicas y percepción accionable, dado su enfoque unificado y su publicación en NeurIPS 2026.
- Evaluación de visual grounding en robótica: los checkpoints por etapas (S2, S5) permiten comparar segmentación pura frente a predicción de agarre en el mismo pipeline.
- Prototipado de pipelines de percepción accionable: con las instrucciones de inferencia local del repositorio (tools/inference_local.py) se puede ejecutar el modelo sobre imágenes de ejemplo para validar la localización de objetos descritos por texto.
- Generación de candidatos de agarre para simulación: las salidas de grasp candidates en coordenadas de imagen pueden alimentar simuladores robóticos para evaluar la viabilidad física antes de la ejecución real.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la información disponible.

## Requisitos de hardware

- VRAM estimada para inferencia: no disponible (el modelo base es de ~3B parámetros, pero no se confirma el consumo real ni las cuantizaciones soportadas).
- GPU recomendadas: no disponible.
- Compatibilidad con GPU de consumo: no disponible.
- Opciones de despliegue: inferencia local mediante el script tools/inference_local.py del repositorio de GitHub; no se mencionan vLLM, llama.cpp, Ollama ni TGI.
- Latencia y throughput estimados: no disponible.

## Comparativa con modelos similares

No disponible. La información proporcionada no incluye modelos comparables de la misma categoría (segmentación con razonamiento de affordances y predicción de agarre) ni datos de rendimiento para establecer una comparación.

## Limitaciones y advertencias

- Estado del repositorio: la model card indica "Upload in progress"; hay que comprobar la pestaña Files para ver qué etapas están completas antes de descargar.
- Dependencia de código externo: las clases de modelo personalizadas requieren el código del proyecto (repositorio de GitHub) para poder usarse.
- Salidas de investigación: los resultados son salidas de investigación en coordenadas de imagen; un agarre plausible no garantiza éxito físico.
- Fiabilidad de la instrucción: en el ejemplo incluido, ambos modelos fallan con la instrucción original de recogida y aciertan con un prompt de segmentación explícito, lo que indica sensibilidad a la formulación del prompt.
- Licencia no disponible: no se especifica licencia, por lo que el uso comercial no está claramente autorizado.
- Idiomas no disponibles: no se especifican los idiomas soportados.
- Sesgos conocidos: no disponible.
- Riesgo de alucinación: no disponible.
- Limitaciones de contexto: no disponible.
- No se incluyen muestras de entrenamiento, estados de optimizador ni logs del entrenador en el repositorio.

## Enlaces

- Hugging Face: https://huggingface.co/3David14/UniRAP
- Repositorio de código e instrucciones de instalación: https://github.com/lif314/UniRAP
- Modelo base: https://huggingface.co/PolyU-ChenLab/UniPixel-3B
- Dataset: https://huggingface.co/datasets/PolyU-ChenLab/UniPixel-SFT-1M
