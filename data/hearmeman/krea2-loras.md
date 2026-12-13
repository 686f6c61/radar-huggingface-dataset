# Hearmeman/krea2-loras

## Resumen

Krea2-loras es una colección de adaptadores LoRA de bajo rango (rank 16 en el caso del adaptador más reciente) desarrollada por el usuario Hearmeman para el modelo de difusión de texto a imagen Krea-2-Raw, publicado por Krea. No se trata de un modelo base autónomo, sino de un conjunto de pesos incrementales que se cargan sobre el modelo original para inyectar conceptos concretos: escenas, anatomía corporal y un adaptador de realismo fotográfico. El repositorio es un espejo de los LoRA publicados en CivitAI, con checksums SHA-256 idénticos, y existe para permitir la descarga de los pesos mediante URL `resolve` sin necesidad de cuenta.

El interés técnico del repositorio reside en su enfoque de composición modular: los adaptadores son de concepto único y apilables, de modo que un pipeline puede combinar un adaptador de escena con uno de anatomía y otro de realismo para obtener una imagen final. Los tamaños de archivo oscilan entre 114 MB y 457 MB, lo que refleja distintos rangos y duraciones de entrenamiento. El contenido es explícitamente NSFW y el repositorio está marcado como `not-for-all-audiences`.

La licencia es la Krea 2 Community License, heredada del modelo base, lo que condiciona cualquier uso comercial o redistribución. No se dispone de información sobre idiomas soportados ni sobre benchmarks cuantitativos en la documentación proporcionada.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | LoRA (adaptadores de bajo rango) sobre modelo de difusión de texto a imagen Krea-2-Raw |
| Parametros totales | no disponible (depende del rango y del módulo adaptado; el adaptador más reciente es rank 16) |
| Parametros activos | no aplica (no es MoE) |
| Longitud de contexto | no disponible (modelo de imagen; sin ventana de contexto textual declarada) |
| Tipos de cuantizacion | no disponible (pesos distribuidos en safetensors; la cuantización depende del runtime de ComfyUI) |
| Idiomas soportados | no disponible |
| Licencia | krea-2-community-license (etiquetada como `license: other`) |
| Formato de pesos | safetensors |

## Arquitectura y entrenamiento

Los archivos son adaptadores LoRA pensados para inyectarse en las capas de atención y proyección del modelo base Krea-2-Raw. El adaptador más reciente documentado, `krea2_innie_r16_step704.safetensors`, emplea rango 16 y fue entrenado durante 704 pasos; la model card indica que el entrenamiento se realizó en una GPU B300. Otros adaptadores presentan nombres con epochs explícitos (`epoch30`, `epoch32`, `epoch46`, `epoch12`, `epoch10`, `epoch8`), lo que sugiere entrenamientos cortos y específicos por concepto. Los tamaños de archivo (229 MB en la mayoría de adaptadores de escena y anatomía, 457 MB en HMBody, 114 MB en HM1Girl) son coherentes con distintos rangos y configuraciones de módulos objetivo.

No se documenta la composición del dataset de entrenamiento, el número de imágenes por adaptador ni si se aplicaron técnicas de regularización. Tampoco se especifican detalles sobre el scheduler de difusión, la resolución de entrenamiento o el uso de captions automáticos. La model card indica que los adaptadores están pensados para usarse con Krea 2 Turbo, aunque se entrenaron sobre Krea 2 Raw, lo que implica una discrepancia entre base de entrenamiento y base de inferencia recomendada que conviene tener en cuenta.

## Capacidades

- Generación de imágenes fotorrealistas de contenido adulto mediante prompts descriptivos en lenguaje natural.
- Inyección de conceptos de escena concretos (actos sexuales explícitos) mediante palabras de activación dedicadas (`HMNSFW`, `HMCum`, `HMCockFace`).
- Modificación de anatomía corporal femenina y masculina (adaptadores `HMBody`, `HMBreasts`, `SBBT`, `SWWH`, `HMInnie`, `PussyHM`).
- Ajuste de proporciones corporales específicas: cintura estrecha y caderas anchas (`SWWH`), complexión pequeña con pecho grande (`SBBT`).
- Mejora de realismo fotográfico tipo cámara de móvil (`SummerVibesHM`, `HM1Girl`).
- Apilamiento de múltiples adaptadores en un mismo pipeline para combinar escena, cuerpo y realismo.
- Compatibilidad con flujos de ComfyUI y plantillas de despliegue en Runpod.
- No soporta tool calling, agentes, razonamiento multi-paso ni capacidades multimodales de entrada; es exclusivamente texto a imagen.

## Casos de uso

- Generación de imágenes fotorrealistas de retrato con estética de cámara de móvil: el adaptador HM1Girl (114 MB) permite obtener retratos con textura de piel y grano coherentes con fotografía amateur, útil para proyectos de ficción visual o prototipado de personajes.
- Composición modular de escenas adultas para ilustración editorial o proyectos creativos para adultos: combinando `Krea2_HMNSFW_AIO` con `HMBody` y `SummerVibesHM` se obtiene control sobre el acto, la anatomía y la iluminación en una sola pasada.
- Ajuste de proporciones corporales en personajes consistentes: `SWWH` y `SBBT` a fuerza 0.9 permiten fijar una silueta concreta que se reutiliza en varias generaciones, útil para series de ilustraciones con un mismo personaje.
- Integración en pipelines de ComfyUI para producción por lotes: al ser safetensors estándar, los adaptadores se cargan con el nodo `LoraLoader` y se pueden encadenar con otros nodos de upscaling, como el workflow Krea 2 with PiD (4x) que el autor distribuye por separado.
- Despliegue en infraestructura cloud bajo demanda: la plantilla de Runpod referenciada en la model card permite levantar un entorno con Krea 2 y los adaptadores preinstalados, adecuado para experimentación sin GPU local.
- Investigación sobre composición de LoRA: el repositorio ofrece un caso práctico de apilamiento de adaptadores de concepto único con fuerzas recomendadas distintas (0.75, 0.9, 1.5-2.0), útil para estudiar interferencias entre adaptadores y sensibilidad a la escala.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible.

## Requisitos de hardware

- VRAM estimada: no disponible de forma explícita. Como referencia, los adaptadores suman entre 114 MB y 457 MB por archivo, pero el consumo real lo determina el modelo base Krea-2-Raw y la resolución de generación, no los LoRA.
- GPU recomendadas: el autor menciona entrenamiento en una B300; para inferencia no se especifica una GPU concreta. Por el tamaño del modelo base, se requiere una GPU con VRAM suficiente para un modelo de difusión de texto a imagen de gran formato, no disponible en la documentación.
- GPU de consumo: no se confirma que quepa en GPU de consumo; depende del modelo base y de la cuantización aplicada en ComfyUI.
- Opciones de despliegue: ComfyUI (flujo principal documentado), plantilla de Runpod del autor, y cualquier runtime que cargue safetensors y soporte LoRA sobre Krea-2-Raw.
- Latencia y throughput: no disponibles.

## Comparativa con modelos similares

| Modelo | Tipo | Parametros | Contexto | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| Krea2-loras (Hearmeman) | Colección de LoRA sobre Krea-2-Raw | no disponible (rank 16 en el más reciente) | no aplica | krea-2-community-license | Hugging Face y CivitAI |
| Krea-2-Raw (Krea) | Modelo base texto a imagen | no disponible | no aplica | krea-2-community-license | Hugging Face |
| Krea 2 with PiD (4x Upscale) | Workflow de ComfyUI, no LoRA | no aplica | no aplica | no disponible | CivitAI, plantilla Runpod |

No se dispone de datos de rendimiento comparativo entre estos elementos en la información proporcionada.

## Limitaciones y advertencias

- Contenido explícitamente NSFW: el repositorio está etiquetado `not-for-all-audiences` y todos los adaptadores generan material adulto explícito; no es apto para entornos sin filtrado ni para uso con menores.
- Licencia restrictiva: la Krea 2 Community License condiciona el uso comercial, la redistribución y el despliegue; es necesario revisar sus términos antes de cualquier uso en producción.
- Dependencia del modelo base: los LoRA no funcionan de forma autónoma y requieren Krea-2-Raw; la model card indica que están entrenados sobre Raw pero recomendados para Turbo, lo que puede introducir degradación si no se ajustan las fuerzas.
- Fuerzas de activación sensibles: el autor publica valores concretos (0.75 para HMInnie, 0.9 para varios, 1.5-2.0 para HMBody); desviarse de ellos puede producir artefactos anatómicos o pérdida de coherencia.
- Riesgo de alucinación anatómica: al ser adaptadores de concepto único, el apilamiento puede generar interferencias entre adaptadores y resultados inconsistentes.
- Idiomas no documentados: se desconoce si los prompts funcionan igual de bien en castellano que en inglés; la model card solo ofrece ejemplos en inglés.
- Sin benchmarks: no hay métricas objetivas de calidad, FID, CLIP score ni comparativas publicadas.
- Repositorio espejo: los hilos de comentarios, imágenes de muestra y soporte están en CivitAI, no en Hugging Face; la trazabilidad de versiones depende de los checksums SHA-256.

## Enlaces

- Repositorio Hugging Face: https://huggingface.co/Hearmeman/krea2-loras
- Modelo base Krea-2-Raw: https://huggingface.co/krea/Krea-2-Raw
- Perfil del autor en CivitAI: https://civitai.com/user/HearmemanAI
- Sitio del autor: https://hearmemanai.com/
- Plantilla Runpod: https://get.runpod.io/qwen-template
- Discord del autor: https://discord.gg/ZVWVhT43GW
- LoRA HMInnie: https://civitai.com/models/3081687?modelVersionId=3514158
- LoRA HM1Girl: https://civitai.com/models/2967466?modelVersionId=3362360
- LoRA HMNSFW AIO: https://civitai.com/models/2732306?modelVersionId=3071904
- LoRA HMCum: https://civitai.com/models/2750024?modelVersionId=3093641
- LoRA HMCockFace: https://civitai.com/models/2753674?modelVersionId=3098191
- LoRA HMBody: https://civitai.com/models/2803162?modelVersionId=3160327
- LoRA HMBreasts: https://civitai.com/models/2740401?modelVersionId=3081828
- LoRA Krea 2 Pussy and Anus: https://civitai.com/models/2728158?modelVersionId=3066720
- LoRA SBBT: https://civitai.com/models/2811208?modelVersionId=3170283
- LoRA SWWH: https://civitai.com/models/2814261?modelVersionId=3173942
- LoRA Realism Enhancer: https://civitai.com/models/2727284?modelVersionId=3065628
- Workflow Krea 2 with PiD (4x Upscale): https://civitai.com/models/2729352?modelVersionId=3068193
