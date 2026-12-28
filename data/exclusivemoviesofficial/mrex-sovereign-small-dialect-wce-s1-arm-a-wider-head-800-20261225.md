# ExclusiveMoviesOfficial/mrex-sovereign-small-dialect-wce-s1-arm-a-wider-head-800-20261225

## Resumen
Se trata de un checkpoint experimental de clasificación de dialectos del árabe desarrollado por ExclusiveMoviesOfficial dentro de un proyecto denominado "sovereign-arabic-llm". El modelo parte del checkpoint `mrex-sovereign-small-dialect-wce-s1` (paso 1412) y añade una cabeza de clasificación más ancha (256-512-5) sobre el backbone congelado, entrenada durante 800 pasos adicionales sobre el corpus ArSarcasm-v2.

El experimento analiza una variable concreta: si dar más capacidad a la cabeza clasificadora mejora los resultados respecto a la arquitectura base. Los resultados indican que no: esta variante ("arm A") obtiene los peores macro-F1 de las cuatro ejecuciones comparadas, con 0,2118 en cinco clases y 0,2648 en cuatro clases, por debajo del punto de partida (0,2176 y 0,2720).

Es relevante como referencia negativa o registro documental de un ablation study dentro de una línea interna. El modelo no supera el baseline de predicción mayoritaria en precisión y presenta un comportamiento desequilibrado muy marcado, por lo que su utilidad práctica es muy limitada fuera de su contexto de investigación.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Backbone congelado con cabeza de clasificación (256-512-5) en PyTorch; no se especifica el tipo de backbone |
| Parametros totales | no disponible |
| Parametros activos | N/A (no es MoE) |
| Longitud de contexto | no disponible |
| Tipos de cuantizacion | no disponible |
| Idiomas soportados | Árabe (variedades: msa, egypt, gulf, levant, magreb) |
| Licencia | Propietaria — exclusive-movies-ltd (licencia "other") |
| Formato de pesos | no disponible (repositorio de 0,1 GB, librería `pytorch`) |
| Tarea | Clasificación de dialectos del árabe (5 clases) |

## Arquitectura y entrenamiento
La arquitectura consiste en un backbone preentrenado congelado sobre el que se monta una cabeza MLP de proyección 256→512→5 clases. El punto de partida es el checkpoint `mrex-sovereign-small-dialect-wce-s1` en el paso 1412, y sobre él se realizan 800 pasos adicionales únicamente sobre la cabeza, manteniendo los pesos del backbone sin actualizar.

El entrenamiento se realizó sobre ArSarcasm-v2 con el mismo split, la misma semilla y la misma función de pérdida con balanceo de clases que las otras ejecuciones del estudio ("arm B", entre otras). El diseño es un experimento controlado de capacidad: se compara una cabeza más ancha frente a la original sin cambiar otros factores. Los resultados demuestran que la capacidad de la cabeza no era el cuello de botella.

## Capacidades
- Clasificación de texto árabe en cinco etiquetas de dialecto: msa, egypt, gulf, levant y magreb.
- Inferencia en PyTorch exclusivamente; no se indica pipeline estándar de Hugging Face ni formato GGUF o safetensors.
- Sin capacidades generativas, de tool calling, agentes ni razonamiento multi-paso.
- Sin soporte multilingüe declarado más allá del árabe.
- No se describe ningún modo de razonamiento ni mecanismo especial (thinking, vision, audio).

## Casos de uso
- Investigación de ablations sobre capacidad en cabezas de clasificación: el modelo sirve como punto de comparación documentado frente a otras variantes (arm B, base original) para medir el efecto de agrandar la cabeza clasificadora.
- Análisis de comportamiento por clase en corpus dialectales: sus métricas por clase (recall/precision detallados por dialecto) permiten estudiar como cambia el equilibrio entre dialectos cuando se modifica la arquitectura de la cabeza.
- Estudio de over-prediction en dialectos minoritarios: el caso de "levant" (10-12 predicciones por cada fila real) es un ejemplo concreto para estudiar desequilibrios en el entrenamiento con clases balanceadas.
- Evaluación de estrategias de pérdida class-balanced: al compartir pérdida y split con otras ejecuciones, permite aislar el efecto de la pérdida en comparación con la capacidad.
- Referencia interna de plasticidad de cabezas congeladas: útil para equipos que diseñan clasificadores sobre backbones de árabe congelados y necesitan evidencia cuantitativa.
- Diagnóstico de la utilidad de macro-F1 frente a accuracy: el modelo evidencia empíricamente como optimizar macro-F1 degrada accuracy frente al baseline mayoritario (msa), útil en decisiones de métrica principal.

## Benchmarks y rendimiento
Los resultados están recogidos en la model card (no hay tabla externa). Comparación de arm A con el punto de partida y el baseline mayoritario:

| Metrica | Arm A | Base (1412) | Mayoritario (msa) |
|---|---|---|---|
| Accuracy | 0,3560 | no disponible | 0,7743 |
| Macro-F1 5 clases | 0,2118 | 0,2176 | 0,174563 |
| Macro-F1 4 clases | 0,2648 | 0,2720 | 0,218204 |

Recall / precision por clase para arm A:

| Clase | Recall | Precision |
|---|---|---|
| msa | 0,3590 | 0,9368 |
| egypt | 0,6405 | 0,2121 |
| gulf | 0,2640 | 0,2591 |
| levant | 0,2979 | 0,0203 |
| magreb | 0 | 0 (2 filas de test, no medible) |

Arm B, para referencia: accuracy 0,4403, macro-F1 cinco clases 0,2375, macro-F1 cuatro clases 0,2968.

## Requisitos de hardware
- Tamaño del repositorio: 0,1 GB (consistente con un backbone pequeño más una cabeza MLP de tamaño maduro).
- VRAM estimada: no disponible de forma explícita; por tamaño de repo, debería caber en GPU de consumo con pocos GB de VRAM para inferencia, aunque no hay mediciones.
- GPU recomendadas: no disponibles; no se han publicado requisitos.
- Despliegue: no se documenta soporte para vLLM, llama.cpp, Ollama ni TGI; el único formato indicado es PyTorch.
- Latencia y throughput: no disponibles.

## Comparativa con modelos similares

| Modelo | Tarea | Parametros | Contexto | Licencia | Rendimiento en la misma tarea |
|---|---|---|---|---|---|
| mrex-sovereign-small-dialect-wce-s1 (base, paso 1412) | Clasificación de dialectos árabes | no disponible | no disponible | Propietaria | macro-F1 5 clases 0,2176; 4 clases 0,2720 |
| Arm A (este modelo) | Clasificación de dialectos árabes | no disponible | no disponible | Propietaria | macro-F1 5 clases 0,2118; 4 clases 0,2648 |
| Arm B (referencia interna) | Clasificación de dialectos árabes | no disponible | no disponible | Propietaria | macro-F1 5 clases 0,2375; 4 clases 0,2968 |
| Baseline mayoritario (msa) | Clasificación de dialectos árabes | N/A | N/A | N/A | accuracy 0,7743; macro-F1 0,174563 |

No se han localizado alternativas externas comparadas en la información disponible.

## Limitaciones y advertencias
- No supera el baseline mayoritario en accuracy: 0,3560 frente a 0,7743. En precisión global es peor que predecir siempre "msa".
- Empeora al checkpoint del que parte en todas las medidas macro (macro-F1 5 y 4 clases), por lo que no debe usarse como mejora del base.
- Presenta un desequilibrio severo: "levant" se predice entre 10 y 12 veces por cada fila real; precision 0,0203.
- "magreb" resulta no medible: solo 2 filas de test y recall 0.
- La clase "msa" domina las predicciones (precision 0,9368, recall 0,3590), lo que indica sesgo hacia el árabe estándar.
- Licencia propietaria de Exclusive Movies Ltd.: uso comercial sujeto a los términos de `LICENSE`, no equivalente a una licencia abierta.
- No hay información sobre idiomas soportados más allá del árabe ni sobre contextos largos; la tarea es clasificación, no generación.
- Riesgo de alucinación no aplica a tareas de clasificación, pero sí el riesgo de etiquetado erróneo sistemático en dialectos minoritarios.
- No se ha publicado pipeline estándar de Hugging Face ni formato de pesos alternativo, lo que dificulta su integración en herramientas habituales.

## Enlaces
- Hugging Face: https://huggingface.co/ExclusiveMoviesOfficial/mrex-sovereign-small-dialect-wce-s1-arm-a-wider-head-800-20261225
- Repositorio de licencia: LICENSE dentro del propio repositorio de Hugging Face
- Checkpoint base mencionado: `ExclusiveMoviesOfficial/mrex-sovereign-small-dialect-wce-s1` (referenciado en la model card; no se proporciona enlace directo)
- Corpus de entrenamiento: ArSarcasm-v2 (referenciado; no se proporciona enlace directo)
- No se proporcionan papers, blogs, demos ni otros repositorios en la información disponible.
