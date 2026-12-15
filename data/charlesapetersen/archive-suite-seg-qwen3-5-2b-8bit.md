# charlesapetersen/archive-suite-seg-qwen3.5-2b-8bit

## Resumen

Archive Suite document segmenter es un modelo multimodal de segmentación documental desarrollado por charlesapetersen, derivado de Qwen/Qwen3.5-2B mediante un ajuste fino con LoRA (rango 16, una época) y posterior cuantización a 8 bits en formato MLX. Su tarea principal es identificar los límites entre documentos dentro de secuencias de fotografías de archivo: recibe hasta siete páginas ordenadas, con texto OCR opcional, y devuelve decisiones en JSON junto con puntuaciones de confianza para cada hueco entre páginas.

El modelo está pensado para ejecutarse localmente en Apple silicon a través de la librería mlx-vlm, sin necesidad de clave de API ni servidor externo, y se integra en la aplicación Archive Processor como componente opcional de agrupación documental. Su relevancia radica en que ofrece una alternativa local y de bajo coste frente a modelos en la nube para una tarea especializada (segmentación de archivos históricos), con resultados reportados de 92,53 % de agrupación exacta en una evaluación held-out de 216 páginas.

Al tratarse de un modelo especializado y no de propósito general, su utilidad está acotada al dominio de archivos fotográficos, principalmente documentos gubernamentales y políticos estadounidenses del siglo XX.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer multimodal (Qwen3.5 2B) con ajuste LoRA fusionado |
| Parametros totales | no disponible (el recuento de parametros del repo no esta verificado) |
| Parametros activos | no aplica (no es MoE) |
| Longitud de contexto | no disponible (procesa ventanas de hasta 7 paginas) |
| Tipos de cuantizacion | 8-bit MLX (aproximadamente 9,6 bits por peso) |
| Idiomas soportados | no disponible |
| Licencia | Apache 2.0 |
| Formato de pesos | safetensors (MLX) |

## Arquitectura y entrenamiento

El modelo parte de Qwen/Qwen3.5-2B, un transformer multimodal de 2 mil millones de parámetros, sobre el que se aplicó un ajuste fino LoRA de rango 16 durante una época. El conjunto de entrenamiento consistió en 5.885 ventanas de páginas procedentes de las fotografías de archivo de un único propietario. Cada ventana se incluyó únicamente si todos los huecos entre páginas tenían la misma etiqueta según dos fuentes: un modelo profesor más grande (Qwen3.5 27B) y las etiquetas de carpeta del propio propietario. El objetivo de entrenamiento fue la respuesta del profesor. En el 29 % de las ventanas se omitió el texto de la página, lo que introduce robustez frente a OCR ausente o incompleto.

Tras el ajuste, el modelo se convirtió a 8 bits mediante mlx-vlm 0.7.4, resultando en aproximadamente 9,6 bits por peso. El repositorio no incluye fotografías originales, transcripciones ni ejemplos de entrenamiento. La entrada esperada son imágenes ordenadas redimensionadas a 1.024 píxeles en el lado largo, seguidas de un prompt, con temperatura cero y modo de razonamiento desactivado (etiquetas think deshabilitadas). El modelo devuelve decisiones en JSON con puntuaciones de confianza para cada hueco.

## Capacidades

- Segmentación documental: identifica dónde termina un documento y empieza el siguiente en secuencias de hasta siete páginas ordenadas.
- Procesamiento multimodal imagen-texto: acepta imágenes de páginas junto con texto OCR opcional.
- Salida estructurada: genera decisiones en JSON con puntuaciones de confianza por hueco.
- Razonamiento con modo thinking desactivable (etiquetas think), aunque la configuración recomendada lo desactiva.
- Ejecución local en Apple silicon mediante mlx-vlm, sin API externa.
- Integración con la aplicación Archive Processor como módulo de agrupación documental.
- Soporte de conversación multi-turno (tag conversational), aunque el uso principal es de una sola pasada por ventana.

## Casos de uso

- Digitalización de archivos históricos: el modelo agrupa automáticamente secuencias de fotografías de páginas en documentos coherentes, reduciendo el trabajo manual de revisión en proyectos de digitalización de fondos gubernamentales o políticos.
- Integración en Archive Processor: como componente opcional descargable (2,7 GB), permite a los usuarios de la aplicación obtener propuestas de agrupación documental sin conexión a servicios en la nube.
- Preprocesado de pipelines de OCR: al recibir texto OCR opcional junto con las imágenes, el modelo puede refinar los límites documentales antes de que el texto se indexe o se almacene en un repositorio.
- Revisión asistida de colecciones: los JSON de salida con confianza por hueco permiten a un revisor humano priorizar qué límites comprobar, aunque la confianza por sí sola es una guía pobre según el autor.
- Prototipado de flujos de segmentación en investigación: al ser un modelo pequeño (2B) y cuantizado a 8 bits, sirve como banco de pruebas para experimentar con prompts (c1, c3) y configuraciones de ventana antes de escalar a modelos mayores.
- Despliegue en entornos con requisitos de privacidad: al ejecutarse localmente en Apple silicon sin clave de API, es adecuado para archivos con material sensible que no puede enviarse a servicios externos.
- Evaluación comparativa de segmentadores: su salida estructurada y su licencia Apache 2.0 facilitan incluirlo como línea base en estudios comparativos frente a modelos en la nube como Gemini 3.8 Flash.

## Benchmarks y rendimiento

| Evaluacion | Paginas | Este modelo | Gemini 3.8 Flash |
|---|---:|---:|---:|
| Held-out general (3 colecciones, `shipped-c1`, 8-bit) | 216 | 92,53 % agrupacion exacta; 98,11 % precision de huecos | no disponible |
| Cajas de desarrollo (Dean, Deaver, Herrnstein), build 8-bit en M3 Pro | 551 | 90,3 % | 90,7 % |
| Cajas de test bloqueadas (Stanton, RG 165), precision completa, evaluado una vez | 363 | 78,8 % | 88,8 % |

En la evaluación held-out, el modelo falló cuatro inicios de documento y no añadió divisiones falsas. La referencia utilizada fue el acuerdo entre dos modelos en la nube independientes; la verificación humana está pendiente. El autor advierte de que estos resultados no predicen el rendimiento en otras colecciones.

## Requisitos de hardware

- VRAM/almacenamiento: el repositorio ocupa 2,7 GB en disco; el modelo está cuantizado a 8 bits (aproximadamente 9,6 bits por peso), por lo que la memoria necesaria para inferencia es del orden de unos pocos GB, aunque no se publica una cifra exacta de VRAM.
- GPU recomendadas: Apple silicon; el autor reporta ejecución en un M3 Pro de 18 GB. No se indican GPU NVIDIA ni AMD compatibles, ya que el formato es MLX.
- Cabe en GPU de consumo: sí, en equipos Apple silicon con al menos 18 GB de memoria unificada según la medición del autor; no hay datos para otros tamaños.
- Opciones de despliegue: mlx-vlm (librería nativa del modelo) y la aplicación Archive Processor; no se mencionan vLLM, llama.cpp, Ollama ni TGI.
- Latencia y throughput: aproximadamente 5,9 segundos por página tras la carga en un M3 Pro de 18 GB durante la evaluación held-out.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Rendimiento en segmentacion | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| Archive Suite seg Qwen3.5 2B 8-bit | 2B (base Qwen3.5 2B) | no disponible (ventanas de hasta 7 paginas) | 92,53 % agrupacion exacta (held-out, 216 paginas) | Apache 2.0 | Hugging Face, MLX |
| Gemini 3.8 Flash | no disponible | no disponible | 90,7 % (cajas de desarrollo, 551 paginas); 88,8 % (test bloqueado, 363 paginas) | propietaria | API en la nube |
| Qwen/Qwen3.5-2B (base) | 2B | no disponible | no disponible para segmentacion documental | Apache 2.0 | Hugging Face |

La comparativa directa con otros segmentadores documentales especializados no está disponible en la información proporcionada. Frente a Gemini 3.8 Flash, el modelo local rinde de forma comparable en las cajas de desarrollo (90,3 % frente a 90,7 %) pero inferior en el test bloqueado (78,8 % frente a 88,8 %), con la ventaja de ejecutarse sin conexión y sin coste por API.

## Limitaciones y advertencias

- Dominio acotado: el entrenamiento procede de las fotografías de archivo de un único propietario, mayoritariamente documentos gubernamentales y políticos estadounidenses del siglo XX; el rendimiento en otras colecciones no está garantizado.
- Alucinación y errores de límite: en la evaluación held-out se perdieron cuatro inicios de documento; el autor recomienda revisar las propuestas antes de confiar en las agrupaciones.
- Confianza poco fiable: las puntuaciones de confianza por sí solas son una guía pobre para detectar errores.
- Manuscritos y formatos desconocidos: requieren especial cautela, según el propio autor.
- Verificación humana pendiente: la evaluación held-out se comparó contra el acuerdo de dos modelos en la nube, no contra anotación humana.
- Restricciones de plataforma: el formato es MLX, orientado a Apple silicon; no hay pesos GGUF ni safetensors estándar para otros backends.
- Licencia: Apache 2.0, permisiva para uso comercial, pero el modelo base y el ajuste conservan las condiciones de Qwen3.5 2B.
- Sin datos de idiomas ni de contexto máximo publicados; la entrada se limita a ventanas de hasta siete páginas a 1.024 píxeles en el lado largo.
- El repositorio no incluye fotografías, transcripciones ni ejemplos de entrenamiento, lo que limita la reproducibilidad del ajuste.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/charlesapetersen/archive-suite-seg-qwen3.5-2b-8bit
- Modelo base: https://huggingface.co/Qwen/Qwen3.5-2B
- Prompts de ventana de Archive Processor: https://github.com/charlesapetersen/Archive-Lab/blob/main/ArchiveProcessor/ProcessorCore/Sources/ProcessorCore/WindowPrompts.swift
- Evaluación held-out general: https://github.com/charlesapetersen/Archive-Lab/blob/main/ArchiveProcessor/segbench-results/seg-general-eval-ship.md
- Repositorio Archive-Lab: https://github.com/charlesapetersen/Archive-Lab
