# ling0322/libwaifu-wai-illustrious-v17

## Resumen

libwaifu-wai-illustrious-v17 es una conversión de formato del modelo de generación de imágenes WAI-illustrious-SDXL v17.0, un fine tune de Illustrious XL (a su vez derivado de Stable Diffusion XL) especializado en ilustración de estilo anime. El trabajo de conversión lo firma ling0322, autor de la herramienta libwaifu, mientras que los pesos originales pertenecen a WAI0731 y se distribuyen a través de Civitai. El repositorio no introduce ningún reentrenamiento: solo reempaqueta los tensores originales en el contenedor que libwaifu sabe leer.

La relevancia de esta ficha es doble. Por un lado, documenta un caso práctico de interoperabilidad entre el ecosistema de checkpoints de Civitai y una herramienta de inferencia alternativa. Por otro, sirve de referencia sobre las peculiaridades de los modelos Illustrious: prompting mediante etiquetas de Danbooru, predicción epsilon y una sensibilidad atípica a los tags de calidad. El repositorio ocupa 15,1 GB y se distribuye en cuatro fragmentos safetensors más un manifiesto YAML y el tokenizer de CLIP.

Arquitectónicamente es un UNet de difusión latente con dos codificadores de texto CLIP y un VAE, es decir, la estructura canónica de SDXL. No hay parámetros en el sentido de un modelo de lenguaje: la cifra relevante es el tamaño en disco y la precisión de almacenamiento de cada componente.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | UNet de difusión latente (SDXL) con doble text encoder CLIP y VAE |
| Parametros totales | no disponible (repo de 15,1 GB; pesos en float16 salvo VAE) |
| Parametros activos | no aplica (no es MoE) |
| Longitud de contexto | no aplica; el prompt se tokeniza con CLIP (límite estándar de 77 tokens por segmento) |
| Tipos de cuantizacion | float16 para U-Net y ambos text encoders; VAE en mayor precisión porque desborda float16 |
| Idiomas soportados | no disponible (prompting mediante etiquetas de Danbooru, predominantemente en inglés) |
| Licencia | wai-illustrious-sdxl (license: other); sin uso comercial general, solo venta de imágenes generadas y ejecución en Civitai |
| Formato de pesos | safetensors fragmentado en 4 shards + manifiesto YAML + tokenizer.json |
| Modelo base | OnomaAIResearch/Illustrious-xl-early-release-v0 |
| Predicción | epsilon-prediction (compatible con el sampler Euler de libwaifu) |
| Tarea | text-to-image e image-to-image (incluye ambas mitades del autoencoder) |

## Arquitectura y entrenamiento

El modelo es un SDXL estándar: un UNet que opera en el espacio latente de un VAE, condicionado por dos codificadores de texto CLIP. Sobre esa base, Illustrious XL aporta un reentrenamiento orientado a ilustración anime y WAI-illustrious-SDXL v17.0 añade un fine tune adicional del autor WAI0731. La conversión de ling0322 no modifica los pesos: mantiene U-Net y text encoders en float16 y deja el VAE en una precisión superior porque, según la model card, desborda float16.

No se dispone de información sobre el volumen de datos de entrenamiento, la composición del dataset ni si hubo etapas de ajuste por preferencias humanas. La model card tampoco documenta innovaciones de inferencia como decodificación especulativa ni atención lineal; el único detalle técnico relevante es que se trata de un modelo de predicción epsilon, requisito para el sampler Euler de libwaifu. La fragmentación en cuatro safetensors se hace siempre entre tensores, nunca dentro de uno, de modo que cada shard es válido por sí mismo y el resultado es idéntico byte a byte al de un modelo sin dividir.

## Capacidades

- Generación de imágenes a partir de texto (text-to-image) con estética de ilustración anime.
- Generación condicionada por imagen (image-to-image), ya que el repositorio incluye el encoder y el decoder del VAE.
- Control fino del resultado mediante etiquetas de Danbooru, que es el modo de prompting nativo del linaje Illustrious.
- Ajuste de la edad aparente del personaje mediante etiquetas como `(aged up:1.0-2.0)` o `(mature female:1.0-2.0)` al inicio del prompt.
- Corrección de extremidades en el upscaling de alta resolución: según el autor, la función de high-resolution fix tiene alta probabilidad de arreglar brazos, piernas y manos o pies.
- Coherencia de color entre personaje y fondo, y mayor relevancia del fondo respecto al personaje, mejoradas en esta versión v17.
- No soporta tool calling, function calling, razonamiento multi-paso ni agentes: es un modelo puramente generativo de imagen.

## Casos de uso

- Ilustración de personajes para proyectos personales: el modelo responde bien a una lista corta de etiquetas de Danbooru, lo que permite iterar rápido sobre variaciones de pose, vestuario y expresión sin escribir prompts en lenguaje natural.
- Prototipado de arte conceptual para videojuegos o cómics: con image-to-image se puede partir de un boceto o de una captura de bloqueo y refinar el render, útil para explorar direcciones visuales antes de encargar el arte final.
- Generación de avatares y retratos de perfil: la mejora en la coherencia de tonos entre personaje y fondo de la v17 reduce el trabajo de retoque posterior en composiciones de retrato.
- Upscaling con corrección anatómica: el high-resolution fix del modelo está pensado para reparar manos, pies y extremidades al ampliar, lo que encaja en un pipeline de posproducción de ilustraciones ya generadas.
- Creación de fondos y escenas secundarias: dado que la v17 intenta corregir la baja relevancia del fondo respecto al personaje, resulta adecuado para escenas donde el entorno importa y no solo la figura.
- Pruebas de integración con libwaifu: al estar empaquetado como manifiesto YAML más shards safetensors, sirve para validar el flujo de la herramienta (`waifu draw -m sdxl:wai`) y el manejo de modelos fragmentados.
- Investigación sobre prompting en modelos anime: su comportamiento contrario al habitual (menos tags de calidad y negativos cortos producen mejores resultados) lo convierte en un caso de estudio útil para analizar cómo los fine tunes alteran la respuesta a los prompts.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la información disponible. La model card no incluye métricas cuantitativas como FID, CLIP score ni comparaciones numéricas con otros checkpoints; solo describe cambios cualitativos introducidos en la versión v17.

## Requisitos de hardware

- VRAM estimada para inferencia: el repo completo pesa 15,1 GB, pero los pesos en float16 suman aproximadamente 6,6 GB entre los cuatro shards; con overhead de activaciones y del VAE se requiere en torno a 10-12 GB de VRAM en fp16.
- GPU de datacenter: A100 y H100 sin problema; también tarjetas profesionales con 16 GB o más.
- GPU de consumo: viable en RTX 4090 (24 GB) y RTX 3090 (24 GB) con margen amplio; en tarjetas de 12-16 GB (RTX 4070 Ti, RTX 4080) cabe en fp16 ajustado o recurriendo a precisión reducida.
- Opciones de despliegue: la vía documentada es la herramienta libwaifu (`waifu draw`), que acepta tanto el alias `sdxl:wai` como la ruta al manifiesto YAML local. Los pesos son safetensors legibles por torch y numpy, por lo que también pueden cargarse en otros runners compatibles con SDXL, aunque el formato de manifiesto es específico de libwaifu.
- Latencia y throughput: no disponibles en la información proporcionada.

## Comparativa con modelos similares

| Modelo | Base | Formato | Licencia | Enfoque |
|---|---|---|---|---|
| libwaifu-wai-illustrious-v17 | Illustrious XL (SDXL) | safetensors + YAML (libwaifu) | wai-illustrious-sdxl, sin uso comercial general | Conversión de WAI-illustrious v17.0 para libwaifu |
| WAI-illustrious-SDXL v17.0 (original, WAI0731) | Illustrious XL (SDXL) | checkpoint único safetensors | misma licencia del autor | Fine tune anime con prompting por tags |
| Illustrious-xl-early-release-v0 (OnomaAIResearch) | SDXL | safetensors | no disponible en esta ficha | Modelo base de ilustración anime |
| Stable Diffusion XL base (Stability AI) | SDXL | safetensors | licencia de Stability | Generación generalista, no especializada en anime |

La diferencia práctica entre este repositorio y el checkpoint original de WAI0731 es únicamente el contenedor: mismos pesos, misma licencia y mismo comportamiento de generación. Frente a Illustrious XL base, la v17 incorpora el fine tune del autor; frente a SDXL base, el sesgo hacia ilustración anime y el prompting por etiquetas de Danbooru son la diferencia principal. No se dispone de datos de rendimiento comparado que permitan ordenar estos modelos por calidad objetiva.

## Limitaciones y advertencias

- Licencia restrictiva: el autor permite derivados y no exige atribución, pero prohíbe el uso comercial general; solo se contempla vender las imágenes generadas y ejecutar el modelo en Civitai. Cualquier otro uso comercial requiere revisar los términos vigentes en la página del modelo.
- Contenido para adultos: el repositorio está etiquetado como `not-for-all-audiences`; no es apto para entornos sin filtrado ni para productos dirigidos a menores sin salvaguardas adicionales.
- Sensibilidad atípica al prompt: acumular tags de calidad y estética o usar negativos largos degrada la imagen y la vuelve más borrosa, según advierte el autor. Los prompts habituales de otros fine tunes de Illustrious no trasladan bien.
- Dependencia de etiquetas de Danbooru: el modelo no está pensado para prompts en lenguaje natural; fuera de ese vocabulario la calidad cae y el control es menor.
- Idioma: no hay información sobre soporte multilingüe en el prompt; el ecosistema de etiquetas es en inglés.
- Riesgo de sesgos: no documentado en la información disponible, pero es esperable en modelos entrenados sobre grandes corpus de ilustración anime (sesgos de representación corporal, de género y estilísticos).
- Riesgo de alucinación visual: no aplica en el sentido de un LLM, pero sí existe el riesgo habitual de anatomía incorrecta (manos, extremidades) que el high-resolution fix mitiga solo parcialmente.
- Reproducibilidad: la integridad de los pesos se puede verificar mediante el sha256 publicado (`f116b0c78ff441467b0cdc8f1936e1ed18ea31e9997c7b132b1b8db533f0bd04`) sobre el checkpoint original del que se hizo la conversión.
- Empaquetado frágil: el manifiesto YAML referencia sus ficheros vecinos por nombre, así que mover los archivos a otro directorio rompe la carga.
- Adopción mínima: cero descargas y cero likes en el momento de la consulta, sin evidencia de uso en producción por terceros.

## Enlaces

- Repositorio en Hugging Face: https://huggingface.co/ling0322/libwaifu-wai-illustrious-v17
- Modelo original en Civitai (WAI-illustrious-SDXL v17.0): https://civitai.com/models/827184
- Perfil del autor original en Civitai: https://civitai.com/user/WAI0731
- Repositorio de la herramienta libwaifu: https://github.com/ling0322/libwaifu
- Modelo base Illustrious XL: https://huggingface.co/OnomaAIResearch/Illustrious-xl-early-release-v0
- Repositorio fuente con la model card completa: https://huggingface.co/LyliaEngine/waiIllustriousSDXL_v170
