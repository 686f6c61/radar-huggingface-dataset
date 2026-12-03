# dduyueyang/Krea-2-Character-LoRAs

## Resumen

Krea-2-Character-LoRAs es una colección de 22 adaptadores LoRA para generación de imágenes texto-a-imagen, entrenados sobre el modelo base `krea/Krea-2-Raw` en precisión `bf16` mediante la herramienta `ai-toolkit`. El autor es el usuario de Hugging Face `dduyueyang` y cada personaje se publica además como repositorio independiente, lo que permite descargar únicamente el adaptador deseado. El paquete cubre personajes de cuatro franquicias: Genshin Impact (11), Arknights (7), VALORANT (3) y BanG Dream! Ave Mujica (1).

El problema que resuelve es la fidelidad de personaje en pipelines de difusión: en lugar de depender de prompts descriptivos largos y frágiles, cada LoRA introduce un token de activación (`trigger`) específico que condiciona al modelo base a reproducir el diseño del personaje. Es relevante para desarrolladores que construyen aplicaciones de generación de fan-art, herramientas de previsualización o entornos ComfyUI donde se necesita consistencia visual entre generaciones.

La información disponible no detalla la arquitectura interna del modelo base Krea 2 ni el número de parámetros, contexto o datos de entrenamiento. La ficha se limita, por tanto, a lo que la model card y los metadatos de Hugging Face declaran de forma explícita.

## Especificaciones técnicas

| Parámetro | Valor |
|---|---|
| Arquitectura | no disponible (adaptadores LoRA sobre el modelo de difusión `krea/Krea-2-Raw`) |
| Parámetros totales | no disponible |
| Parámetros activos | no disponible (no es un modelo MoE) |
| Longitud de contexto | no disponible (modelo texto-a-imagen, no aplica contexto de tokens de texto) |
| Tipos de cuantización | no disponible (el entrenamiento se realizó en `bf16`) |
| Idiomas soportados | no disponible |
| Licencia | krea-2-community-license (Krea 2 Community License Agreement) |
| Formato de pesos | no disponible (repositorio de 8,5 GB; presumiblemente safetensors, no confirmado) |

## Arquitectura y entrenamiento

Cada adaptador es un LoRA entrenado con `ai-toolkit` sobre el checkpoint `krea/Krea-2-Raw` en `bf16`. La model card no especifica el rango del LoRA, la tasa de aprendizaje, el número de pasos ni la composición del dataset de imágenes por personaje. Tampoco se documenta si el entrenamiento usó regularización, captions automáticos o aumentación de datos.

El modelo base Krea 2 Raw pertenece a la familia Krea 2, un modelo de difusión texto-a-imagen. La información proporcionada no incluye detalles sobre su arquitectura (UNet, DiT, flow matching, etc.), su tamaño ni su proceso de entrenamiento. El repositorio agrupa 22 adaptadores y también publica cada uno como repositorio independiente, lo que sugiere que el paquete completo ocupa 8,5 GB y que cada LoRA individual es de tamaño reducido.

## Capacidades

- Generación de imágenes texto-a-imagen condicionada por personaje mediante un token de activación textual (por ejemplo, `Ganyu from Genshin Impact`).
- Fidelidad de diseño de personaje para 22 identidades de Genshin Impact, Arknights, VALORANT y BanG Dream! Ave Mujica.
- Compatibilidad con el modelo base `Krea 2 Raw` y con fine-tunes de anime como `krea2_anime_uwu_v2`.
- Integración con ComfyUI (etiqueta `comfyui` en los metadatos).
- Control de intensidad del adaptador mediante peso LoRA, con rango recomendado de 0,8 a 1,0.
- Combinación con LoRAs de estilo, con la advertencia de mantener los estilos fuertes por debajo de 0,2 si se produce deriva facial.
- No se documentan capacidades de tool calling, agentes, razonamiento multi-paso ni multimodalidad de entrada.

## Casos de uso

- Generación de fan-art consistente: usar el trigger del personaje con un prompt de escena y peso 0,8–1,0 para obtener ilustraciones reconocibles del personaje en distintos escenarios.
- Herramientas de previsualización para comunidades de videojuegos: integrar el LoRA en una interfaz web que permita a los usuarios elegir personaje y generar variaciones de pose o vestuario.
- Pipelines de ComfyUI: encadenar el LoRA de personaje con LoRAs de estilo (peso ≤ 0,2) para producir imágenes con dirección artística controlada sin perder la identidad del personaje.
- Creación de contenido para redes sociales: generar ilustraciones de personajes de Arknights o VALORANT para publicaciones, avatares o banners con un flujo reproducible.
- Prototipado de assets para juegos o mods: producir referencias visuales rápidas de personajes con licencia comunitaria antes de encargar arte final.
- Investigación sobre control de identidad en difusión: comparar la fidelidad de distintos triggers y pesos LoRA para estudiar cómo el adaptador modula la generación del modelo base.
- Automatización de catálogos temáticos: generar lotes de imágenes por personaje mediante scripts que recorran los 22 triggers y guarden resultados con metadatos.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la información disponible.

## Requisitos de hardware

- VRAM estimada para inferencia: no disponible en la model card; depende del modelo base Krea 2 Raw, cuyos requisitos no se documentan aquí.
- GPU recomendadas: no disponible.
- Compatibilidad con GPU de consumo: no confirmada; el repositorio pesa 8,5 GB, pero ese tamaño corresponde al conjunto de 22 LoRAs, no a un único adaptador.
- Opciones de despliegue: ComfyUI (etiqueta oficial); otros entornos no se mencionan.
- Latencia y throughput: no disponibles.

## Comparativa con modelos similares

No se dispone de información sobre modelos comparables en la documentación proporcionada. La model card no incluye comparaciones con otros LoRAs de personaje ni con adaptadores de otras familias de difusión.

| Modelo | Parámetros | Contexto | Rendimiento | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| Krea-2-Character-LoRAs | no disponible | no aplica | no disponible | krea-2-community-license | Hugging Face |
| Alternativas | no disponible | no disponible | no disponible | no disponible | no disponible |

## Limitaciones y advertencias

- La licencia `krea-2-community-license` impone condiciones específicas para uso comercial; es necesario revisar el archivo `LICENSE`, `NOTICE.txt` y https://krea.ai/krea-2-licensing antes de desplegar en producción.
- Los adaptadores son derivados comunitarios independientes y no están respaldados por Krea; no son productos oficiales.
- La model card advierte de posible deriva facial al combinar con LoRAs de estilo fuertes; se recomienda mantener estos por debajo de 0,2.
- No se documentan sesgos, tasas de alucinación visual ni limitaciones idiomáticas.
- El rendimiento de fidelidad depende del modelo base y de la versión del fine-tune utilizado; la única variante probada mencionada es `krea2_anime_uwu_v2`.
- No hay información sobre el dataset de entrenamiento, lo que impide evaluar posibles sesgos de representación o problemas de derechos sobre las imágenes originales de los personajes.
- El repositorio tiene 0 descargas y 1 like en el momento de la consulta, por lo que no existe validación comunitaria amplia documentada.

## Enlaces

- Repositorio principal: https://huggingface.co/dduyueyang/Krea-2-Character-LoRAs
- Modelo base: https://huggingface.co/krea/Krea-2-Raw
- Licencia Krea 2: https://krea.ai/krea-2-licensing
- LoRAs individuales (selección):
  - https://huggingface.co/dduyueyang/Krea-2-Ganyu-LoRA
  - https://huggingface.co/dduyueyang/Krea-2-Kaedehara-Kazuha-LoRA
  - https://huggingface.co/dduyueyang/Krea-2-Venti-LoRA
  - https://huggingface.co/dduyueyang/Krea-2-Zhongli-LoRA
  - https://huggingface.co/dduyueyang/Krea-2-Furina-LoRA
  - https://huggingface.co/dduyueyang/Krea-2-Neuvillette-LoRA
  - https://huggingface.co/dduyueyang/Krea-2-Amiya-LoRA
  - https://huggingface.co/dduyueyang/Krea-2-Blaze-LoRA
  - https://huggingface.co/dduyueyang/Krea-2-Suzuran-LoRA
  - https://huggingface.co/dduyueyang/Krea-2-Reyna-LoRA
  - https://huggingface.co/dduyueyang/Krea-2-Jett-LoRA
  - https://huggingface.co/dduyueyang/Krea-2-Sakiko-Togawa-v2-LoRA
