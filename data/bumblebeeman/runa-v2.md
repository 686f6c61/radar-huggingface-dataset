# bumblebeeman/runa-v2

## Resumen

Runa v2 es un LoRA (Low-Rank Adaptation) de personaje entrenado sobre el modelo base Krea-2-Turbo, un modelo de generación de imágenes. Lo desarrolla el usuario bumblebeeman y se publica en Hugging Face bajo licencia "other". No es un modelo de lenguaje: es un adaptador de pesos que modifica el comportamiento del modelo base para generar de forma consistente un personaje ficticio adulto identificado con la palabra de activación `Runa`.

El adaptador se entrenó con la herramienta ai-toolkit, con rango 32, 2500 pasos y un conjunto de 36 imágenes. El repositorio incluye dos checkpoints: `step2500` (por defecto) y `step2250` (alternativo). El tamaño del repo es de 0,9 GB, coherente con un LoRA de rango 32 sobre un modelo de difusión de tamaño medio-grande.

Su relevancia es acotada: se trata de un adaptador de nicho, con solo 8 descargas y sin métricas publicadas, orientado a la generación de imágenes de un personaje concreto. No aporta capacidades de razonamiento, código ni texto, y su uso está restringido por la licencia del modelo base y por la etiqueta `not-for-all-audiences`.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | LoRA (adaptador de bajo rango) sobre un modelo de difusion Krea-2-Turbo |
| Parametros totales | no disponible (adaptador LoRA de rango 32; el modelo base no se detalla) |
| Parametros activos | no aplica (no es MoE) |
| Longitud de contexto | no aplica (modelo de generacion de imagenes) |
| Tipos de cuantizacion | no disponible |
| Idiomas soportados | no disponible (la generacion de imagenes no depende de idioma de texto; la palabra de activacion es `Runa`) |
| Licencia | other |
| Formato de pesos | no disponible (repo de 0,9 GB; presumiblemente safetensors, no confirmado) |

## Arquitectura y entrenamiento

El modelo es un adaptador LoRA de rango 32 aplicado sobre Krea-2-Turbo, un modelo de difusión para generación de imágenes. El entrenamiento se realizó con ai-toolkit durante 2500 pasos sobre un dataset de 36 imágenes del personaje. Se publican dos checkpoints: el paso 2500 como predeterminado y el paso 2250 como alternativa, lo que permite al usuario elegir entre un ajuste más fuerte o ligeramente más conservador al modelo base.

No se especifican en la información disponible la composición del dataset, el tipo de optimizer, la resolución de entrenamiento, el learning rate ni si se aplicaron técnicas de regularización o captioning especial. Tampoco se detalla la arquitectura interna del modelo base Krea-2-Turbo (tipo de difusión, número de parámetros, uso de text encoder, etc.).

## Capacidades

- Generación de imágenes del personaje ficticio adulto `Runa` mediante la palabra de activación `Runa`.
- Personalización de estilo y apariencia del personaje sobre el modelo base Krea-2-Turbo.
- Dos variantes de checkpoint (paso 2500 y paso 2250) para ajustar la intensidad del efecto.
- No soporta tool calling ni function calling.
- No soporta agentes ni razonamiento multi-paso.
- No tiene capacidades multilingües de texto.
- No dispone de modo thinking, visión ni audio.
- Contenido marcado como `not-for-all-audiences`, orientado a audiencias adultas.

## Casos de uso

- Generación de ilustraciones consistentes del personaje Runa: usar la palabra de activación `Runa` en el prompt junto con el modelo base Krea-2-Turbo para obtener representaciones coherentes del personaje en distintas poses y escenarios.
- Creación de arte conceptual para proyectos de ficción: el LoRA permite mantener la identidad visual del personaje a lo largo de varias imágenes, útil en storyboards o fichas de personaje.
- Prototipado de personajes para narrativa visual: generar variaciones del personaje con el checkpoint 2250 para explorar un ajuste más suave antes de fijar el estilo con el 2500.
- Ilustración para contenido adulto de ficción: el adaptador está etiquetado como `not-for-all-audiences`, por lo que su uso previsto es la generación de imágenes para audiencias adultas dentro de los términos de la licencia.
- Experimentación con LoRAs de personaje: sirve como ejemplo técnico de un LoRA de rango 32 entrenado con ai-toolkit sobre 36 imágenes, útil para quien quiera replicar el flujo de entrenamiento.
- Integración en pipelines de generación de imágenes con el modelo base: al ser un adaptador, puede cargarse junto a Krea-2-Turbo en herramientas compatibles con LoRA para automatizar la producción de imágenes del personaje.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible.

## Requisitos de hardware

- VRAM estimada para inferencia: no disponible; depende del modelo base Krea-2-Turbo, no del adaptador. El LoRA en sí ocupa 0,9 GB en disco.
- GPU recomendadas: no disponible; condicionadas por el modelo base.
- Compatibilidad con GPU de consumo: no disponible; el adaptador es ligero, pero el modelo base determina si cabe en una GPU consumer.
- Opciones de despliegue: no disponible; requiere un runtime compatible con LoRA sobre el modelo base (por ejemplo, herramientas de difusión que soporten LoRA), sin confirmación en la información proporcionada.
- Latencia y throughput estimados: no disponible.

## Comparativa con modelos similares

No disponible. No se han proporcionado datos de otros LoRAs de personaje comparables ni métricas que permitan una comparación rigurosa.

## Limitaciones y advertencias

- Solo genera imágenes del personaje `Runa`; no es un modelo de propósito general ni de texto.
- Riesgo de sobreajuste al dataset de 36 imágenes, lo que puede limitar la variedad de poses, expresiones y contextos.
- Contenido etiquetado como `not-for-all-audiences`: no apto para todos los públicos.
- Licencia "other": es necesario revisar los términos concretos antes de cualquier uso comercial; además, el uso queda sujeto a la licencia del modelo base Krea-2-Turbo.
- No se documentan sesgos, pero al entrenarse sobre un conjunto pequeño de imágenes puede reproducir sesgos visuales del dataset.
- Riesgo de alucinación visual: el modelo base puede generar detalles inconsistentes del personaje fuera de los escenarios vistos en entrenamiento.
- Sin métricas ni evaluaciones publicadas; no hay garantía de calidad en producción.
- Repositorio con muy pocas descargas (8) y sin likes, lo que indica escasa validación por parte de la comunidad.

## Enlaces

- Hugging Face: https://huggingface.co/bumblebeeman/runa-v2
- Modelo base: https://huggingface.co/krea/Krea-2-Turbo
