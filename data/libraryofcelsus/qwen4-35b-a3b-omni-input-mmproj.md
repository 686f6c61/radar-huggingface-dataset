# LibraryofCelsus/Qwen4-35B-A3B-Omni-Input-mmproj

## Resumen

Qwen4-35B-A3B-Omni-Input-mmproj es un proyector multimodal (`mmproj`) publicado por LibraryofCelsus que añade entrada de visión y audio a cualquier modelo de la familia Qwen4-35B-A3B en formato GGUF. No es un modelo de lenguaje completo, sino el componente que traduce imágenes y audio a tokens compatibles con el backbone de texto, permitiendo inferencia image-text-to-text y audio-text-to-text en motores GGUF.

El proyecto se distribuye como un único archivo `mmproj` combinado (visión + audio) de 2120 MiB en F16, más dos variantes solo-audio (F16 de 1262 MiB y Q8_0 de 691 MiB). Está pensado para funcionar de forma directa en `llama.cpp` (`llama-server`, `llama-mtmd-cli`), LM Studio, KoboldCpp y Ollama, sin necesidad de recompilar ni adaptar el backend.

El autor lo marca explícitamente como una versión experimental temprana que todavía requiere entrenamiento adicional para mejorar la precisión, especialmente en habla con acentos marcados y escenas de audio complejas. Es relevante ahora porque habilita capacidades omni (voz y visión) sobre el modelo base Qwen4-35B-A3B en el ecosistema GGUF, donde históricamente los proyectores multimodales han estado fragmentados por modalidad.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Proyector multimodal (mmproj) para modelo base Qwen4-35B-A3B; arquitectura interna del proyector no disponible |
| Parametros totales | No disponible (el recuento de parametros del repo no esta verificado; el autor advierte de no inferir tamano de pesos) |
| Parametros activos | No disponible |
| Longitud de contexto | No especificada para el proyector; el ejemplo de uso en `llama-server` emplea `-c 32768` |
| Tipos de cuantizacion | F16 (omni y audio) y Q8_0 (solo audio) |
| Idiomas soportados | No disponibles |
| Licencia | Apache 2.0 |
| Formato de pesos | GGUF |
| Tamano del repo | 7.8 GB |
| Tamano de los proyectores | 2120 MiB (omni F16), 1262 MiB (audio F16), 691 MiB (audio Q8_0) |
| Modalidades de entrada | Vision + audio (omni) o solo audio |
| Modelo base | Qwen/Qwen4-35B-A3B |
| Pipeline | audio-text-to-text |

## Arquitectura y entrenamiento

El artefacto es un proyector multimodal que se acopla al modelo base Qwen4-35B-A3B, un modelo MoE (35B totales, 3B activos según la nomenclatura del ID). El proyector convierte las representaciones de entrada de imagen y audio en embeddings alineados con el espacio del backbone de texto, de forma que el modelo base puede procesar ambas modalidades junto con texto en una única secuencia. La model card no detalla la arquitectura interna del proyector (tipo de encoder visual o de audio, número de capas, dimensiones) ni la composición del dataset de entrenamiento.

El autor indica que el entrenamiento está en curso y que esta es una versión experimental temprana que requiere más entrenamiento para mejorar la precisión, particularmente en habla con acentos difíciles y escenas de audio complejas. El proyecto se apoya en dos modelos base de Alibaba Cloud: Qwen/Qwen4-35B-A3B y Qwen/Qwen3-Omni-30B-A3B-Instruct, ambos bajo Apache 2.0. El proyector es compatible con los modos de generación Thinking ON y Thinking OFF (etiquetas think), y funciona con cualquier GGUF del modelo base sin necesidad de ajustes por parte del usuario.

## Capacidades

- Entrada de visión y audio simultánea mediante un único archivo `mmproj` (variante omni).
- Comprensión de audio general: habla, preguntas y respuestas habladas, efectos de sonido y audio ambiental.
- Transcripción de voz (el ejemplo de la model card muestra transcripción literal de un archivo WAV).
- Procesamiento de imagen junto con texto (image-text-to-text).
- Compatibilidad con modos Thinking ON y Thinking OFF del modelo base.
- Integración con tool calling, agentes y razonamiento multi-paso heredada del backbone Qwen4-35B-A3B (no documentada específicamente para el proyector).
- Capacidades multilingües: no disponibles en la información proporcionada.
- Compatibilidad con múltiples backends GGUF: llama.cpp, LM Studio, KoboldCpp y Ollama.

## Casos de uso

- Transcripción y análisis de reuniones y llamadas: el proyector solo-audio (F16 o Q8_0) permite alimentar grabaciones WAV al modelo base para transcribir y resumir conversaciones, con el ahorro de memoria de la variante Q8_0 (691 MiB frente a 1262 MiB).
- Atención al cliente por voz: combinando el proyector de audio con Qwen4-35B-A3B en `llama-server`, se puede construir un pipeline de ASR + razonamiento + respuesta en un solo modelo, útil en centros de contacto.
- Análisis de documentos con imágenes: la variante omni permite pasar capturas, diagramas o PDFs renderizados junto con preguntas de texto, aprovechando la ventana de contexto de 32K tokens del ejemplo de despliegue.
- Accesibilidad: transcripción automática de contenido audiovisual y descripción de imágenes para usuarios con discapacidad visual, usando el mismo proyector y modelo base.
- Moderación de contenido multimedia: detección de audio y vídeo no permitido en plataformas, con el modelo base evaluando descripciones generadas a partir de las modalidades de entrada.
- Asistentes de campo para inspección: el modelo puede recibir fotos de equipos o instalaciones y notas de voz del operario, y devolver diagnósticos o pasos de actuación.
- Prototipado rápido en local: al ser GGUF y funcionar en LM Studio u Ollama, permite validar casos de uso multimodales sin infraestructura de GPU en la nube.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la información disponible.

## Requisitos de hardware

- VRAM estimada: no disponible para el proyector en aislamiento; el autor advierte explícitamente de no inferir tamaño de pesos ni VRAM a partir del recuento de parámetros del repo. Los proyectores ocupan en disco 2120 MiB (omni F16), 1262 MiB (audio F16) y 691 MiB (audio Q8_0), cantidades que se suman a la memoria del modelo base Qwen4-35B-A3B.
- GPU recomendadas: no disponibles en la información proporcionada. El ejemplo de la model card usa `-ngl 99`, lo que implica descargar todas las capas a GPU.
- Cabe en GPU de consumo: no se puede confirmar sin datos del modelo base; el proyector por sí solo es pequeño, pero el backbone de 35B totales condiciona el requisito global.
- Opciones de despliegue: `llama.cpp` (`llama-server`, `llama-mtmd-cli`), LM Studio, KoboldCpp y Ollama.
- Latencia y throughput: no disponibles.

## Comparativa con modelos similares

| Aspecto | Qwen4-35B-A3B-Omni-Input-mmproj | Qwen/Qwen3-Omni-30B-A3B-Instruct | Qwen/Qwen4-35B-A3B |
|---|---|---|---|
| Tipo | Proyector multimodal (mmproj) | Modelo omni completo | Modelo de texto base |
| Modalidades | Visión + audio (entrada) | Omni (según el modelo base) | Texto |
| Parámetros | No disponible | 30B totales / 3B activos (según nomenclatura) | 35B totales / 3B activos (según nomenclatura) |
| Contexto | No especificado (ejemplo con 32K) | No disponible | No disponible |
| Formato | GGUF | No disponible en esta ficha | GGUF (según uso del proyector) |
| Licencia | Apache 2.0 | Apache 2.0 | Apache 2.0 |
| Estado | Experimental, entrenamiento en curso | Modelo publicado | Modelo publicado |

La comparativa se limita a los modelos citados en la model card; no se dispone de datos de benchmarks ni de especificaciones detalladas de los modelos base para una comparación cuantitativa.

## Limitaciones y advertencias

- Versión experimental temprana: el autor indica que requiere más entrenamiento y que la precisión es todavía limitada, especialmente en habla con acentos y escenas de audio complejas.
- Riesgo de alucinación: no se han publicado evaluaciones de fidelidad de transcripción ni de descripción de imágenes; debe validarse antes de usar en producción.
- Sesgos: no documentados en la información disponible.
- Idiomas: no disponibles; no se puede confirmar el soporte multilingüe del proyector.
- Licencia: Apache 2.0, permisiva para uso comercial, pero los modelos base también son Apache 2.0 según la model card.
- Caveat de medición: el recuento de parámetros del repo no está verificado y el autor advierte de no inferir tamaño de pesos ni VRAM a partir de él.
- Dependencia del modelo base: el proyector solo funciona acoplado a un GGUF de Qwen4-35B-A3B; no es un modelo autónomo.
- Compatibilidad: la model card declara compatibilidad con llama.cpp, LM Studio, KoboldCpp y Ollama, pero no se detallan versiones mínimas ni pruebas realizadas.

## Enlaces

- Hugging Face: https://huggingface.co/LibraryofCelsus/Qwen4-35B-A3B-Omni-Input-mmproj
- Licencia: https://huggingface.co/LibraryofCelsus/Qwen4-35B-A3B-Omni-Input-mmproj/blob/main/LICENSE
- Modelo base Qwen4-35B-A3B: https://huggingface.co/Qwen/Qwen4-35B-A3B
- Modelo base Qwen3-Omni-30B-A3B-Instruct: https://huggingface.co/Qwen/Qwen3-Omni-30B-A3B-Instruct
- Sitio del autor: https://LibraryofCelsus.com
