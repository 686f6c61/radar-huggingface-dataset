# gguf-org/cantonese-tinyasr-gguf

## Resumen
c

`gguf-org/cantonese-tinyasr-gguf` es una conversión a formato GGUF del modelo de reconocimiento automático de habla `TelegramMessenger/TinyASR`, publicada por el usuario `gguf-org` en Hugging Face. El modelo base es un sistema ASR compacto, con aproximadamente 72,8 millones de parámetros de pesos totales y un tamaño de repositorio de 0,4 GB, lo que lo sitúa en la categoría de modelos de huella mínima para transcripción de voz.

La ficha del modelo oficial de `gguf-org` es especialmente escueta: esencialmente se limita a indicar la licencia, el modelo base y un comando de ejemplo (`ggk -m cantonese-tinyasr-f32.gguf --audio input.mp3 -o out.txt`). El nombre del repositorio sugiere una especialización hacia el cantonés, pero la model card no aporta idiomas declarados ni la configuración de exportación.

Su relevancia práctica reside precisamente en el formato y el tamaño: al ser un GGUF de 72,8 M de parámetros, no requiere GPU de escritorio ni infraestructura de servidor para inferencia y puede desplegarse en equipos modestos o en el borde. La ausencia de datos técnicos y de benchmarks en la información disponible obliga a invalidar por ahora su uso en producción sin validación propia.

## Especificaciones técnicas

| Parámetro | Valor |
|---|---|
| Arquitectura | no disponible (modelo base TinyASR; arquitetura concreta no documentada) |
| Parámetros totales | 72.831.585 |
| Parámetros activos | no disponible (no se indica si es MoE) |
| Longitud de contexto | no disponible |
| Tipos de cuantización | no disponible (la model card menciona un fichero `cantonese-tinyasr-f32.gguf`, compatible con F32; el repo no lista las variantes publicadas) |
| Idiomas soportados | no disponible (el nombre del repo indica cantonés, pero no se confirma en la model card) |
| Licencia | GPL-3.0 |
| Formato de pesos | GGUF |

## Arquitectura y entrenamiento
No se han publicado en la información disponible detalles sobre la arquitectura interna del modelo base `TelegramMessenger/TinyASR`: no consta el tipo de red (transformer, conformer, RNN, híbrido), ni el número de capas o dimensiones de embedding, ni el mecanismo de atención. Con los 72.831.585 parámetros de pesos totales y un pipeline de ASR, se trata de un modelo de voz de tamaño reducido, pero no se puede afirmar más sin documentación adicional.

Tampoco se dispone de información sobre los datos de entrenamiento: no se indica el número de horas de audio, la composición de los datasets, el idioma o dialectos cubiertos, ni si hubo fases de ajuste supervisado o preferencia (RLHF/DPO). La única innovación conocida en este artefacto es la propia conversión a GGUF, que permite inferencia cuantizada y ejecución en dispositivos con pocos recursos mediante la librería mencionada (`ggk`).

## Capacidades
- Reconocimiento automático de habla (ASR): transcripción de audio a texto, por el pipeline del modelo base.
- Conversión de ficheros de audio a texto mediante el comando `ggk -m cantonese-tinyasr-f32.gguf --audio input.mp3 -o out.txt`.
- Ejecución en formato GGUF, lo que facilita el despliegue con runtimes de inferencia optimizados.
- Especialización probable en cantonés según el nombre del repositorio; no confirmada en la model card.
- Generación de texto, razonamiento, código, matemáticas, visión o tool calling: no disponibles o no aplicables (se trata de un modelo ASR).
- Soporte de agentes y de razonamiento multi-paso: no disponible.
- Capacidades multilingües: no disponibles.

## Casos de uso
- Transcripción de reuniones internas en cantonés: el modelo convertiría el audio grabado a transcripción en texto aprovechando su reducida huella (72,8 M de parámetros), ideal para ejecución local sin enviar datos a terceros.
- Subtitulado de contenido audiovisual: puede alimentar pipelines que generen ficheros de subtítulos a partir de vídeos cortos, con la ventaja de que el modelo GGUF puede correr en CPU si el throughput es suficiente.
- Dictado en aplicaciones de escritorio: integrado mediante la librería `ggk` o un runtime GGUF compatible, permite transcribir entradas de voz durante la escritura en lugar de depender de servicios en la nube.
- Catalogación de archivos de audio: permite transcribir lotes de grabaciones para indexar o buscar por texto dentro de una carpeta grande, dado el pequeño tamaño del artefacto (0,4 GB de repositorio).
- Asistente de accesibilidad para personas con sordera: puede convertir mensajes de voz en texto en tiempo real en un dispositivo de bajo consumo, sin necesidad de conexión a internet.
- Transcripción de llamadas en entornos con restricciones de privacidad: el modelo base es pequeño y la inferencia se puede hacer en local, evitando el envío de audio a un servidor externo.
- Prototipos de investigación en ASR: sirve como baseline de 72,8 M de parámetros para comparar métodos de cuantización o de decodificación, aprovechando su licencia y su disponibilidad directa en formato GGUF.

## Benchmarks y rendimiento
No se han publicado resultados de benchmarks en la información disponible.

## Requisitos de hardware
- VRAM estimada: no disponible con precisión; un modelo de 72,8 M de parámetros en FP32 ocupa aproximadamente 0,29 GB solo en pesos, y en cuantizaciones de 4 bits o 8 bits se reduce sustancialmente. La model card solo referencia un fichero F32 (`cantonese-tinyasr-f32.gguf`).
- GPU recomendadas: no disponibles. Por tamaño, cabe en cualquier GPU consumer actual (RTX 3060, RTX 4090, etc.) e incluso en iGPU; se recomienda validar el rendimiento real en cada plataforma.
- Cabe en GPU de consumo: previsiblemente sí, dado el tamaño de los pesos, aunque no hay confirmación oficial.
- Opciones de despliegue: la model card (suministrada) muestra un comando de ejemplo con `ggk`; también son compatibles otros runtimes capaces de cargar GGUF (no documentado explícitamente).
- Latencia y throughput: no disponibles.

## Comparativa con modelos similares
No disponible. No se conocen en la información proporcionada modelos comparables de la misma categoría (ASR cantonés de pequeño tamaño) con los que contrastar parámetros, contexto, rendimiento o licencia.

## Limitaciones y advertencias
- Model card extremadamente escueta: no documenta arquitectura, datos de entrenamiento, idiomas ni benchmarks, lo que impide evaluar su calidad con rigor.
- Especialización en cantonés no confirmada en la model card; solo el nombre del repositorio la sugiere.
- Riesgo de alucinación en transcripciones de audio ruidoso o con acentos no cubiertos, imposible de valorar sin benchmarks propios ni una tarjeta técnica detallada.
- Licencia GPL-3.0: impone obligaciones de código abierto sobre la obra derivada, restricciones relevantes si se integra en productos propietarios o en SaaS.
- Riesgos de sesgos o de cobertura dialectal: no documentados; hay que realizar una validación con datos propios antes de usar en producción.
- Longitud de contexto no disponible: condiciona la duración máxima de audio procesable de forma directa.
- El código de ejemplo (`ggk -m cantonese-tinyasr-f32.gguf ...`) no documenta parámetros de decodificación ni si se admiten streaming o batching.
- Repositorio sin descargas y con un solo "like" en el momento de la consulta: uso reducido, sin validación comunitaria.

## Enlaces
- Hugging Face: https://huggingface.co/gguf-org/cantonese-tinyasr-gguf
- Modelo base: TelegramMessenger/TinyASR (referenciado en los metadatos, sin URL completa en la información disponible)
