# frankmorales2020/TOPO2026-gov_mask_tf5-taskfree-CIFAR100-10tasks

## Resumen

TOPO-2026 gov_mask_tf5 es un clasificador de imágenes de aprendizaje continuo (continual learning) desarrollado por Frank Morales Aguilera dentro del proyecto SOMALA (Sovereign Machine Lab). El modelo aborda el problema del olvido catastrófico en un escenario de CIFAR-100 dividido en 10 tareas de 10 clases cada una, aprendidas de forma secuencial, y clasifica entre las 100 clases sin recibir el identificador de tarea en el momento de la inferencia (task-free / class-incremental). Es relevante porque combina un extractor de características congelado de gran tamaño con un adaptador ligero y un mecanismo de enrutamiento basado en estadísticas, lo que permite añadir tareas nuevas sin reentrenar el backbone.

La arquitectura no es un transformer generativo, sino un pipeline de clasificación: un modelo Gemma congelado produce características de imagen, un adaptador de 2048 unidades con máscaras por tarea las transforma, y una cabeza de 10 vías por tarea emite logits. El enrutamiento sin tarea se resuelve con distancias de Mahalanobis con covarianza contraída (Ledoit-Wolf, shrinkage γ = 2) combinadas con los logits de las cabezas. El modelo reporta un 76,60 % de precisión sin identificador de tarea y un 93,36 % cuando se le proporciona la tarea.

El modelo tiene 798.726.756 parámetros según los pesos safetensors, aunque la mayor parte corresponden al extractor congelado; el componente entrenable es un adaptador y diez cabezas de clasificación. El repositorio ocupa 6,4 GB y se distribuye bajo licencia Apache 2.0.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Extractor congelado (Gemma) + adaptador con mascaras por tarea + cabezas de 10 vias por tarea; enrutamiento estadistico (FeCAM + Mahalanobis) |
| Parametros totales | 798.726.756 |
| Parametros activos | no disponible (no es MoE) |
| Longitud de contexto | no disponible (no aplica: clasificador de imagen) |
| Tipos de cuantizacion | no disponible |
| Idiomas soportados | no disponible |
| Licencia | apache-2.0 |
| Formato de pesos | safetensors |
| Dimension de caracteristicas | 24 (estado oculto del extractor, mean-pooled) |
| Unidades del adaptador | 2048 |
| Unidades por tarea | T00: 16, T01: 64, T02-T09: 16 cada una |
| Tareas | 10 (10 clases cada una, CIFAR-100) |

## Arquitectura y entrenamiento

El modelo sigue un esquema de aprendizaje continuo con backbone congelado. Las imágenes se procesan con el modelo `frankmorales2020/gemma-4-e4b-unesco-optimized` mediante el prompt "Describe this image." y se obtiene un vector de estado oculto de dimensión 24 tras mean-pooling. Sobre esa representación se aplica un adaptador de la forma `x + up(GELU(down(LN(x))))` con 2048 unidades. Cada tarea posee un subconjunto de unidades seleccionadas por su contribución de utilidad CBP (Dohare et al. 2024), que se congelan al terminar la tarea, de modo que el olvido con identificador de tarea es cero. Cada tarea tiene además una cabeza de clasificación de 10 vías.

El enrutamiento sin tarea no utiliza imágenes almacenadas: cada tarea conserva únicamente estadísticas resumen de sus propias características de entrenamiento (medias de clase y prototipos k-means, más covarianza contraída de Ledoit-Wolf). Las puntuaciones se normalizan con las estadísticas de validación de cada tarea y se combinan mediante una regla de voto entre componentes (`ffecam`, `ffecam_cal+fproto_cal`, `ffecam_cal+maha_cal`). La decisión final retiene las tres tareas más familiares como candidatas y puntúa cada clase como `−FeCAM distance²/2 + 16.0 · log p(class | task head)`, con shrinkage γ = 2 elegido en validación. No se documenta el número de tokens ni la composición del dataset de entrenamiento más allá de CIFAR-100.

## Capacidades

- Clasificación de imágenes entre 100 clases de CIFAR-100 en escenarios class-incremental.
- Aprendizaje continuo secuencial de 10 tareas sin reentrenar el backbone congelado.
- Clasificación sin identificador de tarea (task-free) mediante enrutamiento estadístico.
- Clasificación con identificador de tarea cuando este se conoce (mayor precisión).
- Extracción de características cacheables (`predict_features`) para evitar recomputar el extractor.
- No dispone de generación de texto, tool calling, agentes ni capacidades multilingües; es un clasificador de imagen especializado.

## Casos de uso

- Investigación en aprendizaje continuo: sirve como referencia reproducible para medir olvido catastrófico en Split CIFAR-100 con 10 tareas, comparando ACC, PLAST y FGT entre métodos.
- Despliegue de clasificadores que evolucionan en el tiempo: el adaptador con máscaras por tarea permite incorporar nuevas clases sin reentrenar el backbone, útil en catálogos que crecen.
- Sistemas con restricciones de cómputo en el backbone: al congelar Gemma y cachear características, la inferencia repetida sobre imágenes ya procesadas es barata.
- Clasificación sin metadatos de tarea: el enrutamiento task-free evita exigir al usuario o al pipeline que indique a qué tarea pertenece una imagen.
- Evaluación de métodos de enrutamiento estadístico: el modelo documenta componentes FeCAM, Mahalanobis y prototipos, lo que facilita experimentos comparativos.
- Prototipado académico de clasificación incremental en CIFAR-100: el script `load_gov_mask_tf5` permite cargar el modelo y predecir con una sola llamada.

## Benchmarks y rendimiento

| Metrica | Valor |
|---|---|
| ACC (sin identificador de tarea, test, seed 123) | 76,60 % |
| PLAST | 83,52 % |
| FGT (olvido) | 7,69 % |
| ACC con identificador de tarea | 93,36 % |
| Precision en la ultima tarea | 74,50 % |

No se han publicado resultados comparativos con otros metodos en la informacion disponible.

## Requisitos de hardware

- VRAM estimada para inferencia: no disponible de forma explícita; el repositorio ocupa 6,4 GB, por lo que se requiere al menos esa cantidad en memoria o disco para cargar los pesos.
- El extractor Gemma congelado es el componente dominante en memoria; el adaptador y las cabezas son ligeros (2048 unidades y 10 cabezas de 10 vías).
- GPU recomendadas: no disponibles en la informacion proporcionada; por tamaño, una GPU con al menos 8-16 GB de VRAM debería ser suficiente para el adaptador, aunque el backbone Gemma puede requerir más.
- Cabe en GPU de consumo: probablemente sí en modelos con VRAM suficiente para el backbone, pero no se confirma en la informacion disponible.
- Opciones de despliegue: carga mediante `huggingface_hub.snapshot_download` y el script `load_gov_mask_tf5`; requiere `HF_TOKEN` en el entorno por el acceso restringido (gated) al modelo Gemma.
- Latencia y throughput: no disponibles.

## Comparativa con modelos similares

No se dispone de datos de modelos comparables en la informacion proporcionada. Como referencia conceptual, los metodos de aprendizaje continuo sobre Split CIFAR-100 (FeCAM, prototipos, LwF, EWC) son las alternativas habituales, pero no se aportan métricas de comparación.

## Limitaciones y advertencias

- Es un clasificador de imagen especializado en CIFAR-100; no es un modelo generativo ni soporta texto, código o razonamiento.
- El rendimiento sin identificador de tarea (76,60 %) es notablemente inferior al rendimiento con tarea (93,36 %), lo que refleja la dificultad del enrutamiento task-free.
- El olvido (FGT 7,69 %) no es cero en el escenario sin tarea, aunque con identificador de tarea el olvido es 0.
- Depende de un modelo Gemma externo con acceso restringido (gated), lo que añade un requisito de token y de aceptación de condiciones.
- El enrutamiento se apoya en estadísticas de validación de cada tarea; su robustez ante distribuciones distintas a CIFAR-100 no está documentada.
- No se documentan sesgos, idiomas ni comportamiento fuera del dominio de CIFAR-100.
- Licencia Apache 2.0 permite uso comercial, pero el backbone Gemma puede tener condiciones propias que deben revisarse.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/frankmorales2020/TOPO2026-gov_mask_tf5-taskfree-CIFAR100-10tasks
- SOMALA (Sovereign Machine Lab): https://sovereign-machine-lab.ai/
- Extractor Gemma referenciado: https://huggingface.co/frankmorales2020/gemma-4-e4b-unesco-optimized
