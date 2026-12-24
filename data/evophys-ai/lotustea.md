# EvoPhys-AI/LotusTea

## Resumen

LotusTea no es un modelo de IA generativa al uso, sino una redirección de Hugging Face hacia un conjunto de datos de evaluación denominado LotusTea-Bench, publicado por EvoPhys-AI y vinculado al artículo arXiv:2612.28941. La página con ID `EvoPhys-AI/LotusTea` existe únicamente para dirigir a los lectores del paper al repositorio de datos alojado en `huggingface.co/datasets/EvoPhys-AI/LotusTea`.

El recurso consiste en un subconjunto de 150 instancias del benchmark, formado por 50 casos representativos multiplicados por 3 encarnaciones (embodiments). Por las etiquetas del repositorio (`world-models`, `video-world-models`, `state-memory`, `benchmark`) se deduce que LotusTea-Bench evalúa modelos del mundo, específicamente modelos del mundo de vídeo con memoria de estado, aunque la model card no detalla tareas, métricas ni metodología de evaluación.

Es relevante ahora porque el artículo asociado se publicó recientemente (el repositorio se creó el 18 de diciembre de 2026) y porque facilita un subconjunto reducido y reproducible (150 instancias) para validar modelos de mundo de vídeo con memoria de estado sin ejecutar el benchmark completo. No hay pesos, arquitectura ni parámetros del modelo: la ficha describe el artefacto tal como aparece publicado.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | no disponible (el repositorio no contiene un modelo; es una redirección a un dataset de benchmark) |
| Parametros totales | no disponible |
| Parametros activos | no disponible |
| Longitud de contexto | no disponible |
| Tipos de cuantizacion | no disponible |
| Idiomas soportados | no disponibles |
| Licencia | CC BY 4.0 |
| Formato de pesos | no disponible (no hay pesos; el artefacto es un dataset con 150 instancias) |

## Arquitectura y entrenamiento

No aplica en sentido estricto: `EvoPhys-AI/LotusTea` no publica una arquitectura de red neuronal ni pesos entrenados. El repositorio es una redirección desde el enlace de arXiv:2612.28941 hacia el dataset `EvoPhys-AI/LotusTea`, que contiene el subconjunto de 150 instancias de LotusTea-Bench (50 casos representativos × 3 encarnaciones).

Las etiquetas del repositorio (`world-models`, `video-world-models`, `state-memory`, `benchmark`) indican que el benchmark está orientado a evaluar modelos del mundo de vídeo con memoria de estado, probablemente en escenarios con distintas encarnaciones (por ejemplo, agentes o robots con morfologías diferentes). No se dispone en la información proporcionada de detalles sobre el dataset de entrenamiento, la metodología de construcción del benchmark, las métricas empleadas ni innovaciones técnicas del paper.

## Capacidades

- El artefacto no es un modelo con capacidades de generación: no produce texto, código, visión, audio ni razonamiento.
- Su función es servir como conjunto de evaluación (benchmark) para modelos del mundo de vídeo con memoria de estado.
- Permite evaluar modelos en 150 instancias (50 casos × 3 encarnaciones) mediante el código de evaluación publicado en GitHub.
- Ofrece un explorador web del benchmark para inspeccionar casos.
- Licencia CC BY 4.0, que permite reutilización y adaptación con atribución.
- No dispone de soporte de tool calling, agentes ni capacidades multilingües porque no es un modelo de lenguaje.

## Casos de uso

- Validación rápida de modelos del mundo de vídeo: usar el subconjunto de 150 instancias como smoke test antes de ejecutar el benchmark completo, reduciendo coste computacional y tiempo de iteración.
- Reproducción de resultados del artículo arXiv:2612.28941: el subconjunto permite verificar los resultados reportados en el paper sobre las 50 casos representativos en las 3 encarnaciones.
- Comparación entre arquitecturas de modelos del mundo: aplicar el mismo protocolo de evaluación a distintas variantes para medir la memoria de estado en tareas de vídeo.
- Análisis de generalización entre encarnaciones: al incluir 3 encarnaciones por caso, se puede estudiar si un modelo mantiene el rendimiento al cambiar la morfología del agente.
- Integración en pipelines de evaluación continua: enlazar el dataset y el código de evaluación en un CI/CD para detectar regresiones al actualizar un modelo del mundo.
- Investigación en memoria de estado: inspeccionar los casos con el explorador web para identificar patrones de fallo en la retención de estado a lo largo del tiempo.
- Docencia y prototipado: el tamaño reducido (150 instancias) y la licencia permisiva lo hacen adecuado para cursos o proyectos académicos que necesiten un benchmark manejable.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la información disponible. El repositorio no contiene puntuaciones propias; remite al artículo arXiv:2612.28941 y al código de evaluación para obtener resultados.

## Requisitos de hardware

- No aplica para el artefacto en sí: es un dataset, no un modelo, por lo que no requiere VRAM ni GPU para su descarga o inspección.
- El almacenamiento necesario es el del dataset de 150 instancias, no cuantificado en la información disponible.
- Los requisitos de hardware para evaluar modelos sobre este benchmark dependen del modelo evaluado, no del dataset; no se especifican en la información proporcionada.
- Opciones de despliegue: descarga directa desde Hugging Face Datasets y ejecución del código de evaluación en `github.com/EvoPhys-AI/LotusTea`.
- Latencia y throughput: no disponibles.

## Comparativa con modelos similares

| Recurso | Tipo | Tamano | Licencia | Disponibilidad |
|---|---|---|---|---|
| EvoPhys-AI/LotusTea | Dataset de benchmark (redirección) | 150 instancias (50 casos × 3 encarnaciones) | CC BY 4.0 | Hugging Face Datasets |
| Modelos del mundo de vídeo evaluados en el paper | Modelos | no disponible | no disponible | no disponible |

No se dispone de información sobre benchmarks comparables en la documentación proporcionada, por lo que no es posible establecer una comparativa cuantitativa con alternativas.

## Limitaciones y advertencias

- La página de Hugging Face no contiene un modelo: cualquier intento de cargarla como modelo fallará. Es una redirección a un dataset.
- El subconjunto de 150 instancias es representativo (50 casos × 3 encarnaciones), no el benchmark completo; los resultados sobre él pueden no coincidir con los del conjunto total.
- No se documentan sesgos, composición del dataset ni metodología de selección de los 50 casos representativos.
- Riesgo de alucinación no aplica al artefacto, pero sí a los modelos evaluados con él.
- La licencia CC BY 4.0 permite uso comercial y derivados con atribución; no hay restricciones adicionales indicadas.
- Para producción, conviene verificar la versión del dataset y del código de evaluación, ya que el repositorio se actualizó el 18 de diciembre de 2026 y puede cambiar.
- No se especifican idiomas ni dominios cubiertos por el benchmark.

## Enlaces

- Repositorio en Hugging Face (redirección): https://huggingface.co/EvoPhys-AI/LotusTea
- Dataset LotusTea-Bench: https://huggingface.co/datasets/EvoPhys-AI/LotusTea
- Artículo arXiv: https://arxiv.org/abs/2612.28941
- Página del proyecto: https://evophys.com/lotustea/
- Explorador del benchmark: https://evophys.com/lotustea/explorer
- Código de evaluación: https://github.com/EvoPhys-AI/LotusTea
