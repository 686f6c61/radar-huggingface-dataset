# Addax-Data-Science/SHARKTRACK-1-0

## Resumen

SHARKTRACK-1-0 es un modelo de visión por computador orientado a la detección y el seguimiento de tiburones en vídeo submarino, desarrollado originalmente por Filippo Varini y redistribuido en Hugging Face por Addax Data Science para su integración con la plataforma AddaxAI. No se trata de un modelo de lenguaje: es un detector/rastreador entrenado específicamente para identificar escualos en grabaciones de cámaras subacuáticas, una tarea crítica para el monitoreo de poblaciones y la conservación marina.

El repositorio de Hugging Face actúa como espejo de conveniencia: contiene los pesos originales (`sharktrack.pt`) con un pequeño bloque de metadatos añadido para que el paquete MegaDetector pueda cargarlos, sin modificar los pesos en sí. El desarrollo técnico se documenta en el artículo arXiv 2407.20623, que describe el pipeline de detección y tracking asociado.

La relevancia actual radica en que automatiza un trabajo de anotación manual que tradicionalmente consume miles de horas de revisión de vídeo, y lo empaqueta en un formato cargable por herramientas de ecología computacional ya extendidas (MegaDetector/AddaxAI). El repositorio tiene un tamaño de 0.0 GB reportado, lo que sugiere que los pesos podrían no estar materializados en el momento de la consulta o que el contenido es mínimo.

## Especificaciones técnicas

| Parámetro | Valor |
|---|---|
| Arquitectura | no disponible (detector/rastreador de visión; detalles en arXiv 2407.20623) |
| Parámetros totales | no disponible |
| Parámetros activos | no aplica (no es MoE) |
| Longitud de contexto | no aplica (modelo de visión, no de lenguaje) |
| Tipos de cuantización | no disponible |
| Idiomas soportados | no disponible (no es un modelo lingüístico) |
| Licencia | MIT |
| Formato de pesos | `.pt` (PyTorch) |

## Arquitectura y entrenamiento

La información proporcionada no detalla la arquitectura interna del modelo. Se trata de un modelo de visión por computador para detección de objetos y seguimiento en vídeo, empaquetado en un fichero de pesos PyTorch (`sharktrack.pt`). Los detalles técnicos del diseño, el dataset de entrenamiento y el procedimiento de anotación se remiten al artículo arXiv 2407.20623, que no se incluye en la información disponible.

El único dato técnico confirmado sobre el empaquetado es que Addax Data Science añadió un bloque de metadatos al fichero de pesos para que el paquete MegaDetector pueda cargarlo, sin alterar los pesos originales. No se dispone de información sobre número de tokens, composición del dataset, ni sobre si se aplicaron técnicas de ajuste fino o aumento de datos.

## Capacidades

- Detección de tiburones en imágenes y fotogramas de vídeo submarino.
- Seguimiento (tracking) de individuos a lo largo de secuencias de vídeo.
- Integración con el ecosistema MegaDetector y la plataforma AddaxAI.
- Carga directa como pesos PyTorch (`.pt`) en pipelines de inferencia personalizados.
- No dispone de capacidades de generación de texto, razonamiento, código ni matemáticas.
- No soporta tool calling ni function calling.
- No soporta agentes ni razonamiento multi-paso.
- No es multilingüe: no procesa lenguaje natural.

## Casos de uso

- Monitoreo de poblaciones de tiburones: el modelo procesa grabaciones de cámaras subacuáticas (BRUV, cámaras fijas) para contar y rastrear individuos, reduciendo la revisión manual de horas de vídeo.
- Conservación marina y estudios de biodiversidad: permite generar series temporales de avistamientos en áreas protegidas y detectar cambios en la presencia de especies.
- Investigación académica en ecología: integrado en flujos de AddaxAI, facilita la anotación asistida y la reproducibilidad de estudios publicados con el artículo arXiv 2407.20623.
- Análisis de vídeo de cámaras trampa submarinas: automatiza el filtrado de fotogramas vacíos y la extracción de clips con presencia de tiburones para revisión posterior.
- Evaluación de impacto ambiental: permite cuantificar la presencia de tiburones antes y después de intervenciones costeras o pesqueras.
- Educación y divulgación: alimenta visualizaciones y demos interactivas de detección en directo sobre vídeo submarino.
- Integración en pipelines de ciencia ciudadana: procesa lotes de vídeos enviados por voluntarios y prioriza los que contienen detecciones para validación humana.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la información disponible.

## Requisitos de hardware

- VRAM estimada para inferencia: no disponible (depende del tamaño real del fichero de pesos, que el repositorio reporta como 0.0 GB).
- GPU recomendadas: no disponibles; al ser un modelo de visión por computador, una GPU consumer moderna (RTX 3060 o superior) es habitualmente suficiente para este tipo de detectores, pero no hay datos confirmados.
- Compatibilidad con GPU consumer: no confirmada por falta de especificaciones.
- Opciones de despliegue: carga directa de pesos PyTorch (`.pt`) mediante el paquete MegaDetector; integración con AddaxAI. No se documentan soportes para vLLM, llama.cpp, Ollama ni TGI (no aplicables a un modelo de visión).
- Latencia y throughput: no disponibles.

## Comparativa con modelos similares

| Modelo | Tipo | Licencia | Contexto / entrada | Disponibilidad |
|---|---|---|---|---|
| SHARKTRACK-1-0 | Detector/rastreador de tiburones | MIT | Vídeo/imagen submarina | Hugging Face (espejo) y GitHub |
| MegaDetector | Detector genérico de fauna | no disponible | Imagen/vídeo de cámara trampa | no disponible |
| Modelos genéricos de detección de objetos (p. ej. YOLO) | Detección genérica | varía | Imagen/vídeo | Amplia |

No se dispone de datos de rendimiento comparativo entre SHARKTRACK-1-0 y estos modelos en la información proporcionada.

## Limitaciones y advertencias

- El repositorio es una redistribución: la responsabilidad sobre los pesos y su comportamiento recae en el desarrollador original (Filippo Varini).
- El tamaño reportado del repositorio (0.0 GB) sugiere que los pesos podrían no estar completamente materializados o que el contenido es mínimo; conviene verificar la descarga antes de usarlo en producción.
- Modelo especializado en una única tarea (detección de tiburones en vídeo submarino); no es reutilizable para otras especies o dominios sin reentrenamiento.
- No hay información sobre sesgos, tasas de falsos positivos/negativos ni condiciones de iluminación o turbidez del agua en las que el modelo degrade.
- Riesgo de alucinación no aplicable en el sentido lingüístico, pero sí de falsas detecciones en escenas con oclusión, baja visibilidad o especies morfológicamente similares.
- Licencia MIT permite uso comercial, pero los usuarios deben revisar las licencias individuales de los modelos redistribuidos y cumplir sus términos.
- No se documentan limitaciones de idioma porque el modelo no procesa texto.

## Enlaces

- Hugging Face: https://huggingface.co/Addax-Data-Science/SHARKTRACK-1-0
- Artículo arXiv: https://arxiv.org/abs/2407.20623
- Repositorio GitHub (licencia y código): https://github.com/filippovarini/sharktrack
- Página del desarrollador: https://www.fvarini.com/sharktrack
- AddaxAI: https://addaxdatascience.com/addaxai/
- Addax Data Science: https://addaxdatascience.com/
