# dduyueyang/Krea-2-Reyna-LoRA

## Resumen

Krea 2 - Reyna es un LoRA (Low-Rank Adaptation) de personaje entrenado sobre el modelo base de generación de imágenes `krea/Krea-2-Raw`. Lo desarrolla el usuario de Hugging Face `dduyueyang` como parte de una colección de LoRAs de personajes, y su función es incorporar el aspecto del personaje Reyna del videojuego VALORANT en las generaciones del modelo base, sin necesidad de reentrenar la red completa.

El adaptador se ha entrenado con la herramienta `ai-toolkit` en precisión `bf16` y con un rango y alpha de 16 (`r16/a16`), un ajuste habitual para LoRAs de personaje que busca un equilibrio entre fidelidad al sujeto y capacidad de generalización. El repositorio ocupa 0,2 GB e incluye dos checkpoints: el paso 1000 (recomendado) y el paso 800 como alternativa.

Es relevante para quienes trabajan con el ecosistema Krea 2 y ComfyUI y necesitan generar ilustraciones consistentes de este personaje concreto, ya sea para fan art, prototipado de contenido o integración en flujos de trabajo de generación de imágenes. No es un modelo autónomo: requiere cargar el modelo base Krea 2 Raw (o un fine-tune compatible) para funcionar.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | LoRA (adaptador de bajo rango) sobre un modelo de difusion text-to-image (Krea 2 Raw) |
| Parametros totales | no disponible (adaptador LoRA; el modelo base no se especifica) |
| Parametros activos | no aplica (no es MoE) |
| Longitud de contexto | no aplica (modelo text-to-image) |
| Tipos de cuantizacion | no disponible (el LoRA se distribuye en safetensors; el modelo base admite cuantizaciones propias de Krea 2) |
| Idiomas soportados | no disponibles (los prompts se interpretan en el idioma que soporte el modelo base) |
| Licencia | krea-2-community-license (Krea 2 Community License Agreement) |
| Formato de pesos | safetensors (`krea2_reyna.safetensors`, `krea2_reyna_000000800.safetensors`) |

## Arquitectura y entrenamiento

Se trata de un adaptador LoRA de rango 16 y alpha 16 (`r16/a16`) entrenado sobre el modelo `krea/Krea-2-Raw` en precisión `bf16`. El entrenamiento se realizó con `ai-toolkit`, una herramienta habitual para el ajuste fino de modelos de difusión. El repositorio incluye dos checkpoints: el paso 1000, marcado como recomendado, y el paso 800 como alternativa. El tamaño del repo (0,2 GB) es coherente con un adaptador de bajo rango más los ficheros de muestra.

No se especifica en la información disponible el número de imágenes de entrenamiento, la composición del dataset, ni si se aplicaron técnicas adicionales como regularización o captions automáticos. Tampoco se detalla la configuración del optimizador ni la resolución de entrenamiento. La model card indica que el LoRA se ha probado sobre el modelo base y sobre el fine-tune `krea2_anime_uwu_v2`.

## Capacidades

- Generación de imágenes del personaje Reyna (VALORANT) condicionada por texto, mediante el modelo base Krea 2.
- Control de atuendo, pose, expresión e iluminación a través del prompt, colocando primero el trigger `Reyna from VALORANT`.
- Compatibilidad con el modelo base Krea 2 Raw y con fine-tunes de estilo anime (probado en `krea2_anime_uwu_v2`).
- Ajuste de intensidad del efecto mediante el peso del LoRA, recomendado entre 0,8 y 1,0.
- Integración en flujos de ComfyUI (etiqueta `comfyui` en el repo).
- No dispone de tool calling, razonamiento multi-paso ni capacidades de audio o vídeo; es exclusivamente un adaptador de imagen.

## Casos de uso

- Fan art de VALORANT: generar ilustraciones del personaje Reyna con consistencia visual entre iteraciones, usando el trigger y un peso de 0,9-1,0 para mantener el parecido facial.
- Prototipado de contenido para comunidades de jugadores: crear banners, avatares o ilustraciones para redes sociales de forma rápida sin encargar arte a medida.
- Series temáticas de personajes: combinarlo con otros LoRAs de la colección `dduyueyang/Krea-2-Character-LoRAs` para producir escenas con varios personajes del mismo universo.
- Exploración de estilos: aplicar el LoRA sobre fine-tunes anime como `krea2_anime_uwu_v2` para obtener variantes estilizadas del personaje manteniendo el reconocimiento.
- Pruebas de concepto para modding o contenido derivado: generar referencias visuales de poses y atuendos antes de producir assets definitivos.
- Docencia y demostración de técnicas LoRA: sirve como ejemplo práctico de adaptador de personaje de bajo rango para quienes aprenden a entrenar y usar LoRAs en ComfyUI.
- Iteración de prompts en pipelines de imagen: al ser un adaptador ligero, se puede encadenar con otros LoRAs de estilo manteniéndolos en valores bajos (≤ 0,2) para evitar deriva facial.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible.

## Requisitos de hardware

- VRAM estimada: depende enteramente del modelo base Krea 2 Raw, no del LoRA. El adaptador en sí ocupa una fracción de GB (repo de 0,2 GB).
- GPU recomendadas: las que soporten el modelo base Krea 2; no se detallan en la información disponible.
- Compatibilidad con GPU de consumo: no confirmada en la información disponible; vendrá determinada por el modelo base y la cuantización empleada.
- Opciones de despliegue: ComfyUI (etiqueta del repo) y cualquier entorno que cargue LoRAs en safetensors sobre Krea 2.
- Latencia y throughput: no disponibles.

## Comparativa con modelos similares

| Modelo | Tipo | Base | Rango | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| Krea-2-Reyna-LoRA (este) | LoRA de personaje | Krea 2 Raw | r16/a16 | krea-2-community-license | Hugging Face |
| Otros LoRAs de `Krea-2-Character-LoRAs` | LoRA de personaje | Krea 2 Raw | no disponible | krea-2-community-license | Hugging Face |
| LoRAs de personaje sobre otros modelos de difusión | LoRA de personaje | p. ej. SDXL / Flux | variable | variable | Hugging Face / Civitai |

No se dispone de datos de rendimiento comparativo entre estos adaptadores en la información proporcionada.

## Limitaciones y advertencias

- Es un adaptador, no un modelo autónomo: sin el modelo base Krea 2 Raw (o un fine-tune compatible) no genera nada.
- La fidelidad al personaje puede degradarse si se combina con LoRAs de estilo con peso alto; la model card recomienda mantenerlos en ≤ 0,2.
- Riesgo de deriva facial y de sobreajuste al estilo del dataset de entrenamiento; no se documenta la composición del mismo.
- No se especifican sesgos conocidos ni evaluación de sesgos en la información disponible.
- Posible alucinación visual: el modelo puede generar detalles incorrectos del atuendo o del personaje, especialmente con prompts ambiguos.
- La licencia `krea-2-community-license` impone condiciones de uso; es necesario revisar el acuerdo (https://krea.ai/krea-2-licensing) antes de cualquier uso comercial.
- Proyecto independiente no afiliado ni respaldado por Krea; sin garantías de mantenimiento (0 descargas y 0 likes en el momento de la consulta).
- No se documentan idiomas soportados para los prompts; dependerá del modelo base.

## Enlaces

- Hugging Face: https://huggingface.co/dduyueyang/Krea-2-Reyna-LoRA
- Modelo base: https://huggingface.co/krea/Krea-2-Raw
- Colección de LoRAs de personajes: https://huggingface.co/dduyueyang/Krea-2-Character-LoRAs
- Licencia Krea 2: https://krea.ai/krea-2-licensing
