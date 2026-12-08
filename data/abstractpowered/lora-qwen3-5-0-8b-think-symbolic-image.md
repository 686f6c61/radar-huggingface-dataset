# AbstractPowered/lora-qwen3.5-0.8b-think-symbolic-image

## Resumen

Lucia 0.8B v1.2 es un adaptador LoRA sobre el modelo base Qwen/Qwen3.5-0.8B, desarrollado por AbstractPowered, que transforma un modelo de lenguaje pequeño en un sistema de lectura estructurada de imágenes. Dado un par imagen-texto, el adaptador genera una cadena de pensamiento en lenguaje natural (con pasos nombrados como `see`, `relate`, `mood`), seguida de formulaciones concretas (caption, prompt, tags) y de preguntas que un observador cuidadoso plantearía junto con sus respuestas. El modelo resuelve el problema de obtener descripciones visuales razonadas y auditables con un coste computacional mínimo, al apoyarse en un backbone de 0,8 mil millones de parámetros.

La relevancia de esta versión radica en su receta de entrenamiento: se entrenó con 91.138 filas (más de cuatro veces las 20.836 de la versión 1), provenientes de fotografías DOCCI y COCO 2017, imágenes de la National Gallery of Art y especificaciones dibujadas, con lecturas generadas por modelos de OpenAI, Google y DeepSeek y admitidas mediante revisión ciega. Además, incorpora un segundo objetivo que mantiene las respuestas del adaptador cerca de las del modelo base en peticiones ordinarias, de modo que el cambio de comportamiento se limita a las solicitudes de lectura visual.

El adaptador se distribuye con licencia Apache-2.0, en formato safetensors compatible con PEFT, y está pensado para inglés. Su tamaño de repositorio es de 0,1 GB, lo que refleja que solo contiene los pesos del adaptador y no el modelo base completo.

## Especificaciones técnicas

| Parámetro | Valor |
|---|---|
| Arquitectura | LoRA (PEFT) sobre transformer Qwen3.5-0.8B |
| Parámetros totales | 0,8 mil millones (modelo base); adaptador LoRA de tamaño no disponible |
| Parámetros activos | no disponible (no es MoE) |
| Longitud de contexto | no disponible |
| Tipos de cuantización | no disponible |
| Idiomas soportados | inglés (en) |
| Licencia | Apache-2.0 |
| Formato de pesos | safetensors (adaptador PEFT) |

## Arquitectura y entrenamiento

El adaptador se aplica sobre Qwen/Qwen3.5-0.8B, un transformer decoder-only de 0,8 mil millones de parámetros. La arquitectura del adaptador es LoRA de bajo rango, gestionada mediante la librería PEFT, y el pipeline declarado es image-text-to-text, lo que implica que el modelo base incorpora capacidades de visión o que el adaptador se entrena para explotar representaciones multimodales del backbone.

El entrenamiento utilizó 91.138 filas en una sola pasada (10.137 pasos), frente a las 20.836 filas en dos pasadas de la versión 1. Los datos provienen de la parte Apache-2.0 de la release 5 del dataset thought-symbolic-image-recaptioned (95.481 filas), menos 3.718 filas de COCO 2017 bajo otras licencias, 609 filas de imágenes reservadas para evaluación y 16 filas sin almacén de imagen. Las lecturas fueron escritas por modelos de OpenAI, Google y DeepSeek y filtradas por revisión ciega; 30.250 filas corresponden a "long looks". Ninguna fila fue escrita por modelos Claude ni por modelos del proyecto entrenados con datos de Claude. La innovación principal es un segundo objetivo de entrenamiento que ancla las elecciones de siguiente token del adaptador a las del modelo base en peticiones ordinarias, preservando el comportamiento general y evitando que el adaptador responda en formato de lectura a preguntas no visuales (la versión 1 respondía así en 267 de 328 casos, frente a ninguno en esta versión).

## Capacidades

- Generación de cadenas de pensamiento visual estructuradas con pasos nombrados: `see`, `name`, `place`, `count`, `relate`, `form`, `light`, `colour`, `mood`, `mean`, `intend`, `story`, `compare`, `change`, `check`, `say`.
- Producción de captions, prompts, tags y críticas por niveles de profundidad (quick look de 1-2 pensamientos, closer look de 3-5, long look de 6-10).
- Formulación de preguntas de seguimiento con respuestas clasificadas como `[record]` (hecho de la imagen), `[chain]` (deducido por la cadena) o `[unknown]`.
- Lectura de letreros y texto en imagen en el "closer look" y en el "long look", con tasas de acierto superiores al modelo base en ese aspecto.
- Descripción de relaciones espaciales entre objetos, estado de escena, iluminación, color y atmósfera.
- Capacidad conversacional y de image-text-to-text heredada del modelo base.
- Soporte de tool calling y function calling: no disponible en la información proporcionada.
- Soporte de agentes y razonamiento multi-paso: no disponible explícitamente, aunque la cadena de pensamiento estructurada es un mecanismo de razonamiento secuencial.
- Capacidades multilingües: limitadas al inglés.

## Casos de uso

- Catalogación automática de fondos fotográficos: el modelo genera captions, tags y preguntas de verificación para cada imagen, lo que permite poblar metadatos estructurados en archivos y bibliotecas digitales con un coste de inferencia bajo gracias al backbone de 0,8B.
- Accesibilidad visual: descripción razonada de imágenes para personas con discapacidad visual, con la ventaja de que la cadena de pensamiento explicita qué se ve, qué se infiere y qué queda como desconocido, lo que facilita la revisión humana.
- Generación de prompts para modelos de difusión: la salida incluye una línea `prompt` con la composición, los objetos y el estilo fotográfico, directamente reutilizable en pipelines de generación de imágenes.
- Auditoría de contenido visual en moderación: las preguntas con etiquetas `[record]`, `[chain]` y `[unknown]` permiten distinguir hechos observados de inferencias, lo que ayuda a construir flujos de revisión con trazabilidad.
- Análisis de imágenes de galerías y museos: el adaptador fue entrenado con imágenes de la National Gallery of Art y puede generar lecturas de obras pictóricas con pasos de forma, luz, color y significado.
- Extracción de texto en carteles y letreros: en el "closer look", el modelo nombra palabras visibles en la imagen con mayor frecuencia que el modelo base (61 de 245 frente a 13 de 245 en la evaluación reportada), útil para tareas de OCR asistido con verificación.
- Docencia e investigación en visión-lenguaje: al ser un adaptador LoRA pequeño y con receta documentada, sirve como banco de pruebas reproducible para estudiar el efecto de objetivos auxiliares en el ajuste fino de modelos multimodales.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks estándar (MMLU, HumanEval, GSM8K) en la información disponible. La model card reporta métricas internas de evaluación:

| Métrica | Resultado |
|---|---|
| Filas de entrenamiento | 91.138 (una pasada, 10.137 pasos) |
| Peticiones ordinarias respondidas en formato de lectura (held-out) | 0 de 328 (versión 1: 267 de 328) |
| Imágenes con letrero legible sin nombre, crédito o URL (de 300) | 245 |
| "Closer look" que nombra una palabra visible | 61 de 245 (modelo base: 13 de 245) |
| "Long look" que nombra una palabra visible | 103 de 245 |
| Pregunta directa sobre el letrero, acierto relativo al base | 0,84 frente a 0,82 |

## Requisitos de hardware

- VRAM estimada para inferencia: no disponible en la información proporcionada; al tratarse de un backbone de 0,8B más un adaptador LoRA, la huella es reducida y en fp16 rondaría los 2 GB para los pesos del modelo base, aunque este dato no está confirmado por el autor.
- GPU recomendadas: no disponible; por tamaño, cualquier GPU consumer con al menos 4-6 GB de VRAM debería poder ejecutar el modelo base en cuantización de 8 o 4 bits.
- Cabe en GPU consumer: probablemente sí, en tarjetas como RTX 3060, RTX 4060 o superiores, aunque el dato no está verificado en la información disponible.
- Opciones de despliegue: PEFT para cargar el adaptador sobre el modelo base; el resto de opciones (vLLM, llama.cpp, Ollama, TGI) no están documentadas para este adaptador.
- Latencia y throughput: no disponibles.

## Comparativa con modelos similares

| Modelo | Parámetros | Contexto | Licencia | Enfoque |
|---|---|---|---|---|
| Lucia 0.8B v1.2 (este) | 0,8B + LoRA | no disponible | Apache-2.0 | Lectura visual estructurada con cadena de pensamiento |
| Lucia 4B v1.2 | 4B + LoRA | no disponible | no disponible | Misma receta a mayor escala |
| Qwen/Qwen3.5-0.8B (base) | 0,8B | no disponible | no disponible | Modelo generalista image-text-to-text |
| Lucia 0.8B v1 (versión anterior) | 0,8B + LoRA | no disponible | Apache-2.0 | Misma tarea, 20.836 filas, sin objetivo de anclaje |

## Limitaciones y advertencias

- El adaptador solo está entrenado y evaluado en inglés; no se garantiza un comportamiento correcto en castellano ni en otros idiomas.
- Riesgo de alucinación en las descripciones: aunque la salida distingue `[record]`, `[chain]` y `[unknown]`, las inferencias de la cadena pueden ser incorrectas y deben validarse en producción.
- La lectura de letreros es limitada: en el "closer look" solo nombra una palabra visible en 61 de 245 imágenes evaluadas sin datos personales en el texto.
- El adaptador está diseñado para cambiar el comportamiento únicamente ante solicitudes de lectura visual; fuera de ese formato, las respuestas se mantienen próximas al modelo base, lo que puede limitar su utilidad como modelo generalista.
- Los datos de entrenamiento excluyen filas escritas por modelos Claude y filas de COCO 2017 bajo licencias distintas de Attribution, lo que reduce la cobertura de ciertas imágenes.
- Licencia Apache-2.0: permite uso comercial, pero el modelo base Qwen3.5-0.8B puede tener sus propias condiciones que deben verificarse por separado.
- No se han publicado datos de contexto máximo, cuantizaciones soportadas ni rendimiento en benchmarks estándar, lo que dificulta la comparación objetiva con alternativas.
- El repositorio solo contiene el adaptador (0,1 GB); es necesario descargar el modelo base por separado para su uso.

## Enlaces

- [Hugging Face: AbstractPowered/lora-qwen3.5-0.8b-think-symbolic-image](https://huggingface.co/AbstractPowered/lora-qwen3.5-0.8b-think-symbolic-image)
- [Modelo base: Qwen/Qwen3.5-0.8B](https://huggingface.co/Qwen/Qwen3.5-0.8B)
- [Registro de investigación: AbstractPhil/qwen3.5-0.8b-think-symbolic-image](https://huggingface.co/AbstractPhil/qwen3.5-0.8b-think-symbolic-image)
- [Lucia 4B v1.2](https://huggingface.co/AbstractPhil/qwen3.5-4b-think-symbolic-image)
- [Colección Think symbolic image](https://huggingface.co/collections/AbstractPowered/think-symbolic-image-6b0a6900a4b91c8cf5d4f3b4)
- [Dataset: thought-symbolic-image-recaptioned (release 5)](https://huggingface.co/datasets/AbstractPhil/thought-symbolic-image-recaptioned/tree/cac40b93d7b063aafd0cb70d3c1b1a7a100562ef)
- [Dataset: thought-symbolic-image-captions](https://huggingface.co/datasets/AbstractPhil/thought-symbolic-image-captions)
- [Manifiestos de release: AbstractPowered/manifests](https://huggingface.co/datasets/AbstractPowered/manifests)
