# AEmotionStudio/computed-sliders

## Resumen

Computed Sliders es una colección de LoRAs de tipo slider (control continuo de atributos visuales) que, a diferencia de los sliders convencionales, no se entrenan mediante descenso de gradiente sobre un dataset, sino que se computan directamente a partir de las activaciones internas del modelo base. El autor, AEmotionStudio, los publica como material de investigación dentro del ecosistema ComfyUI y bajo la metodología que denomina "latent cartography". Cada archivo es una edición de rango 1 aplicada a la capa de salida del MLP de un bloque concreto (o de cuatro bloques, en el caso de los sliders de barba), con tamaños que van de 65 KB a 360 KB.

El paquete cubre tres modelos de imagen: Krea 2, MiniMax H3 y Qwen Image 2.1. Los ejes controlados son fundamentalmente de color, luz y material: tono de pelo (castaño oscuro a rubio, castaño oscuro a rojo cobre), cielo (despejado a cubierto), follaje (verano a otoño), calle (seca a mojada), graduación de color (frío a cálido) y presencia de barba (afeitado a barbudo). El autor advierte explícitamente de que se trata de investigación y no de un sustituto de los sliders entrenados, y que funcionan mejor en color, luz y material que en cambios estructurales.

La relevancia es doble: por un lado, ofrece un mecanismo de control de bajo coste (archivos de decenas o cientos de KB, sin entrenamiento) para pipelines de generación de imagen; por otro, documenta un método reproducible de extracción de direcciones latentes a partir de activaciones, con nodos y flujos de ejemplo publicados en un repositorio aparte. No hay información sobre arquitectura del modelo base, número de parámetros ni longitud de contexto en la información disponible.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | No disponible (LoRA de rango 1 sobre la capa de salida del MLP de uno o varios bloques del modelo base; no se especifica la arquitectura de los modelos base) |
| Parametros totales | No disponible (los archivos individuales pesan entre 65 KB y 360 KB) |
| Parametros activos | No aplica (no es MoE) |
| Longitud de contexto | No disponible |
| Tipos de cuantizacion | No disponible (los modelos base citados incluyen variantes int8: `10Eros_Max_h3_raw_beta7_int8` y `qwen_image_2.1_int8_convrot`) |
| Idiomas soportados | No disponible |
| Licencia | GPL-3.0 |
| Formato de pesos | No disponible de forma explícita; archivos LoRA cargables con LoraLoaderModelOnly en ComfyUI |

## Arquitectura y entrenamiento

No se trata de un modelo generativo completo, sino de un conjunto de adaptadores LoRA de rango 1. Según la model card, cada slider se computa a partir de las activaciones del modelo base en lugar de entrenarse: se identifica una dirección en el espacio de activaciones que separa el concepto A del concepto B y se materializa como una edición de rango 1 sobre la capa de salida del MLP de un bloque determinado. Los sliders de barba aplican la edición sobre cuatro bloques en lugar de uno. El tamaño resultante es muy reducido, de 65 KB a 360 KB por archivo, coherente con una actualización de rango 1 sobre una única matriz.

Los modelos base sobre los que se construyen son `kromaKrea2_opd` (Krea 2), `10Eros_Max_h3_raw_beta7_int8` (MiniMax H3) y `qwen_image_2.1_int8_convrot` (Qwen Image 2.1); en el caso de Qwen, los sliders se construyen con su LoRA turbo oficial y, según el autor, también funcionan a 25 pasos sin ella. El autor indica que otros finetunes de la misma base deberían funcionar, aunque no se ha probado. No se especifican volúmenes de datos, composición del dataset ni uso de RLHF o DPO, porque no hay entrenamiento en el sentido habitual. La innovación técnica destacable es el propio método de computación de direcciones latentes a partir de activaciones, documentado en la página del proyecto y en el repositorio de nodos.

## Capacidades

- Control continuo de atributos visuales en generación de imagen mediante fuerza positiva o negativa del LoRA: el valor positivo desplaza hacia el concepto B y el negativo hacia el concepto A.
- Cambio de tono de pelo: castaño oscuro a rubio y castaño oscuro a rojo cobre, en Krea 2, MiniMax H3 y Qwen Image 2.1.
- Control de iluminación y atmósfera: cielo despejado a cubierto, graduación de color fría a cálida.
- Control de materiales y estado de la escena: calle seca a mojada, follaje de verano a otoño (descrito como débil).
- Control de atributos faciales: afeitado a barbudo, mediante edición en cuatro bloques.
- Aplicación tanto a imágenes fijas como a clips de vídeo en el caso de MiniMax H3.
- Integración con ComfyUI mediante el nodo LoraLoaderModelOnly y flujos de ejemplo publicados.
- No se documentan capacidades de tool calling, razonamiento multi-paso, texto, matemáticas, visión analítica ni audio.

## Casos de uso

- Ajuste fino de color en postproducción generativa: cargar `krea2_slider_grade_cool-warm_b21` con fuerza entre −2 y +2 para desplazar la dominante de una imagen generada hacia tonos fríos o cálidos sin regenerar la escena.
- Variaciones de personaje coherentes: aplicar los sliders de pelo de Krea 2, MiniMax H3 o Qwen Image 2.1 sobre un mismo prompt para obtener versiones rubias, castañas o cobrizas del mismo sujeto manteniendo el resto de la composición.
- Previsualización de vestuario y caracterización: usar el slider de barba (`krea2_slider_beard_shaven-bearded_b9-21` o `qwen21_slider_beard_shaven-bearded_b10-24`) para evaluar variantes de aspecto facial en un flujo de diseño de personajes.
- Ilustración de entornos y atmósferas: combinar `krea2_slider_sky_clear-overcast_b21` con `krea2_slider_street_dry-wet_b21` para generar la misma calle en día despejado, día cubierto, seca o mojada, útil en storyboards y previsualización de escenas.
- Variaciones estacionales para catálogos: emplear `krea2_slider_foliage_summer-autumn_b21` para producir versiones de verano y otoño de una misma imagen de paisaje, con la advertencia de que el efecto es débil.
- Control de color en vídeo corto: en MiniMax H3, aplicar `h3_slider_grade_cool-warm_b44` con fuerza entre −0,5 y +0,5 sobre clips para unificar la temperatura de color entre tomas.
- Investigación y docencia sobre espacios latentes: usar los nodos y flujos del repositorio ComfyUI-ComputedSliders para reproducir el método de computación de direcciones y construir sliders propios sobre otros modelos.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible. La model card no incluye métricas cuantitativas de calidad, fidelidad o consistencia; solo rangos de fuerza recomendados por slider y una valoración cualitativa del autor (mejor rendimiento en color, luz y material).

## Requisitos de hardware

- VRAM estimada para inferencia: no disponible. Depende enteramente del modelo base (Krea 2, MiniMax H3 o Qwen Image 2.1) y de su cuantización; los sliders en sí añaden una sobrecarga despreciable por su tamaño de 65 KB a 360 KB.
- GPU recomendadas: no disponible en la información proporcionada; vendrán determinadas por los requisitos de los modelos base de imagen.
- Compatibilidad con GPU de consumo: no disponible; depende del modelo base. Las variantes int8 citadas (`10Eros_Max_h3_raw_beta7_int8`, `qwen_image_2.1_int8_convrot`) sugieren despliegues de menor huella, pero no se aportan cifras.
- Opciones de despliegue: ComfyUI, cargando el archivo en `models/loras` y aplicándolo con el nodo LoraLoaderModelOnly sobre el modelo para el que fue construido. No se documentan otros runners.
- Latencia y throughput: no disponible.

## Comparativa con modelos similares

| Modelo | Tipo | Tamano | Contexto | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| Computed Sliders (AEmotionStudio) | LoRA slider computado, rango 1 | 65 KB – 360 KB por archivo | No aplica | GPL-3.0 | Hugging Face y repositorio ComfyUI-ComputedSliders |
| Sliders LoRA entrenados convencionales | LoRA slider entrenado | No disponible | No aplica | Variable según autor | No disponible en la informacion proporcionada |
| LoRAs de estilo o concepto entrenados | LoRA entrenado | No disponible | No aplica | Variable según autor | No disponible en la informacion proporcionada |

No se dispone de datos de benchmarks ni de especificaciones de alternativas concretas en la información proporcionada, por lo que la comparación cuantitativa no está disponible. La diferencia cualitativa que sí documenta el autor es el método: los sliders computados no requieren entrenamiento y ocupan uno o dos órdenes de magnitud menos que un LoRA entrenado típico, a cambio de un alcance más limitado (color, luz y material).

## Limitaciones y advertencias

- El propio autor califica el trabajo como investigación y no como sustituto de los sliders entrenados; el rendimiento es mejor en color, luz y material que en cambios estructurales o de identidad.
- El slider de follaje verano-otoño se describe explícitamente como débil.
- Cada slider está construido para un modelo base concreto; otros finetunes de la misma base deberían funcionar, pero no se han probado.
- Los rangos de fuerza recomendados varían por archivo (por ejemplo, −0,5 a +0,5 para el slider de graduación de MiniMax H3, o +2 a +3 para el de barba de Krea 2); salirse de ellos puede degradar la imagen.
- No hay información sobre sesgos, riesgo de alucinación, cobertura idiomática ni comportamiento en dominios distintos de la generación de imagen.
- La licencia GPL-3.0 es copyleft: el uso comercial es posible, pero impone obligaciones de distribución del código fuente de las obras derivadas, lo que conviene revisar antes de integrarlo en productos propietarios.
- El repositorio tiene 0 descargas y 0 likes en el momento de la consulta, por lo que no existe validación comunitaria independiente del comportamiento declarado.
- No se documentan requisitos de hardware, latencia ni métricas de calidad reproducibles.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/AEmotionStudio/computed-sliders
- Repositorio de nodos, flujos de ejemplo y guía para construir sliders propios: https://github.com/AEmotionStudio/ComfyUI-ComputedSliders
- Página del proyecto con el método y la evaluación: https://aemotionstudio.github.io/ComfyUI-ComputedSliders/
- Imagen de ejemplo del slider de pelo en Krea 2: https://github.com/AEmotionStudio/ComfyUI-ComputedSliders/releases/download/assets-v1/hero_hair_krea2.webp
