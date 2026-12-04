# NathanCarter/krea2-hourglass-figure-boosted

## Resumen

krea2-hourglass-figure-boosted es un LoRA (Low-Rank Adaptation) para el modelo base krea2, publicado por el usuario NathanCarter en Hugging Face. No se trata de un modelo de lenguaje ni de un modelo fundacional, sino de un adaptador de bajo rango orientado a la generación de imágenes, cuyo propósito es modificar la representación de la figura humana en las salidas del modelo base: concretamente, exagerar la silueta de reloj de arena (caderas anchas y cintura estrecha).

El adaptador es una copia "boosted" del LoRA original de NoiseWriggler (archivo pawg_krea2.safetensors, publicado en Civitai con los identificadores 1888846 y 3071384). La modificación consiste en multiplicar por 4 todos los tensores `lora_B`, dejando intactos `lora_A` y el resto de tensores. El efecto práctico es que, en plataformas que limitan la intensidad del LoRA a 1, aplicar una fuerza `s` sobre este archivo equivale a aplicar `4 * s` sobre el original.

El interés de esta ficha es limitado desde el punto de vista de la evaluación técnica de modelos: se trata de un artefacto de 0,1 GB, sin descargas ni interacciones registradas, con licencia "other" y sin documentación sobre idiomas, benchmarks ni pipeline. Su relevancia radica en ilustrar una práctica común en el ecosistema de difusión: la redistribución de adaptadores con factores de escala alterados para sortear los límites de intensidad de las interfaces de inferencia.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | LoRA (adaptador de bajo rango) sobre el modelo base krea2; arquitectura del modelo base no disponible |
| Parametros totales | no disponible |
| Parametros activos | no aplica (no es un modelo MoE) |
| Longitud de contexto | no disponible (no es un modelo de lenguaje) |
| Tipos de cuantizacion | no disponible |
| Idiomas soportados | no disponible |
| Licencia | other |
| Formato de pesos | safetensors (archivo hourglass_figure_krea2_x4.safetensors) |

## Arquitectura y entrenamiento

El artefacto es un adaptador LoRA, una técnica de ajuste eficiente que introduce matrices de bajo rango (`lora_A` y `lora_B`) en las capas del modelo base para modificar su comportamiento sin reentrenar todos los pesos. En este caso, el adaptador se aplica sobre krea2, un modelo de generación de imágenes cuyo detalle arquitectónico no se especifica en la información disponible.

No se ha realizado entrenamiento adicional por parte de NathanCarter: el adaptador es una copia del LoRA de NoiseWriggler con una transformación puramente aritmética. Todos los tensores `lora_B` se han multiplicado por 4, mientras que `lora_A` y el resto permanecen sin cambios. Dado que en un LoRA la contribución al modelo se calcula como el producto de ambas matrices, escalar únicamente `lora_B` multiplica por 4 la magnitud de la actualización. No se dispone de información sobre el dataset de entrenamiento original, el número de pasos, la composición de las imágenes ni si hubo algún tipo de ajuste por preferencias.

## Capacidades

- Modificación de la representación de la figura humana en las imágenes generadas por krea2: exagera caderas anchas y cintura estrecha (silueta de reloj de arena).
- Palabras de activación del LoRA original: "big ass and narrow waist" y "wide hips and narrow waist".
- Factor de escala efectivo de 4 respecto al LoRA original, útil en plataformas que limitan la intensidad a 1.
- No soporta tool calling ni function calling (no es un modelo de lenguaje).
- No soporta agentes ni razonamiento multi-paso.
- No dispone de capacidades multilingües ni de modo de razonamiento.
- No dispone de capacidades de visión, audio ni otras modalidades más allá de la generación de imágenes del modelo base.

## Casos de uso

- Generación de ilustración de personajes con proporciones estilizadas: aplicar el LoRA con una fuerza entre 0,25 y 1 sobre krea2 para obtener figuras con silueta de reloj de arena en ilustraciones de moda o cómic, aprovechando el factor x4 para lograr el efecto con valores de escala bajos.
- Pruebas de sensibilidad de LoRA en pipelines de difusión: usar este adaptador como referencia para medir cómo varía la salida al modificar la intensidad efectiva, comparando el original (fuerza 0,7 a 1) con esta versión amplificada.
- Integración en flujos de trabajo de Civitai o Automatic1111/ComfyUI: cargar el safetensors como LoRA adicional en el grafo de generación y ajustar el peso del nodo para controlar la exageración de la silueta.
- Experimentación con escalado de adaptadores: estudiar el efecto de multiplicar `lora_B` por 4 en la estabilidad y coherencia anatómica de las imágenes, como caso práctico de manipulación de pesos LoRA.
- Creación de variantes de personajes en proyectos de arte digital: combinar el adaptador con prompts descriptivos para generar un elenco de personajes con proporciones consistentes dentro de una misma estética.
- Evaluación de licencias y trazabilidad en adaptadores derivados: emplear este artefacto como ejemplo para auditar cómo se redistribuyen LoRAs de terceros y qué obligaciones impone la licencia "other" del modelo base.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la información disponible.

## Requisitos de hardware

- VRAM estimada para inferencia: depende enteramente del modelo base krea2, cuyo tamaño no se especifica; el adaptador en sí ocupa 0,1 GB en disco.
- GPU recomendadas: no disponible para el modelo base; el adaptador no impone requisitos propios adicionales.
- Compatibilidad con GPU de consumo: no disponible, condicionada al modelo base krea2.
- Opciones de despliegue: plataformas compatibles con LoRA en safetensors, como ComfyUI, Automatic1111, Diffusers o Civitai; no aplica vLLM, llama.cpp ni Ollama por no ser un modelo de lenguaje.
- Latencia y throughput estimados: no disponible.

## Comparativa con modelos similares

| Modelo | Tipo | Parametros | Contexto | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| krea2-hourglass-figure-boosted (NathanCarter) | LoRA x4 sobre krea2 | no disponible | no aplica | other | Hugging Face, 0 descargas |
| pawg_krea2.safetensors (NoiseWriggler) | LoRA original sobre krea2 | no disponible | no aplica | no disponible | Civitai 1888846 / 3071384 |
| krea2 (modelo base) | Modelo de generación de imágenes | no disponible | no aplica | no disponible | no disponible |

## Limitaciones y advertencias

- El adaptador no ha sido entrenado por el autor de esta copia; es una transformación aritmética del LoRA de NoiseWriggler, por lo que hereda sus sesgos y limitaciones sin evaluación adicional.
- La multiplicación de `lora_B` por 4 puede provocar artefactos anatómicos, saturación de la silueta o pérdida de coherencia en la imagen si se combina con fuerzas altas en plataformas que no limitan la escala.
- Riesgo de alucinación no aplica en el sentido de modelos de lenguaje, pero sí de deformaciones morfológicas en la generación de figuras.
- La licencia "other" no especifica condiciones de uso comercial; es responsabilidad del usuario verificar los términos del modelo base krea2 y del LoRA original antes de un uso en producción.
- No hay información sobre idiomas, sesgos demográficos ni evaluación de calidad; el artefacto no cuenta con descargas ni validación comunitaria.
- El repositorio no incluye pipeline declarado ni documentación sobre compatibilidad con versiones concretas de krea2, lo que puede dificultar la reproducibilidad.
- El contenido del LoRA original y de esta copia está orientado a la exageración de rasgos corporales; conviene revisar las políticas de contenido de la plataforma de despliegue antes de su uso público.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/NathanCarter/krea2-hourglass-figure-boosted
- LoRA original en Civitai (referencia 1888846): https://civitai.com/models/1888846
- LoRA original en Civitai (referencia 3071384): https://civitai.com/models/3071384
- Modelo base krea2: no disponible
