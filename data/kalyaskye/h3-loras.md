# kalyaskye/h3-loras

## Resumen

`h3-loras` es un repositorio espejo (mirror) publicado por el usuario kalyaskye en Hugging Face que reúne 20 adaptadores LoRA para el modelo MiniMax H3, una arquitectura orientada a la generación de vídeo/imagen a partir de texto y de imagen. El repositorio no contiene pesos de un modelo base ni código de entrenamiento: su función es servir de almacenamiento estable con URLs directas para cargar los LoRA en servicios de inferencia alojada.

Los adaptadores proceden de autores de la plataforma Civitai, y la mayoría están orientados a contenido para adultos, física de movimiento (jiggle, rebote, twerk, giros de cadera) y controles deslizantes de realismo o velocidad de movimiento. El repositorio ocupa 7,0 GB y lleva la etiqueta `not-for-all-audiences`.

Es relevante ahora porque refleja una práctica creciente en el ecosistema: usar Hugging Face como CDN de facto para adaptadores LoRA de terceros que se consumen por URL en pipelines de difusión/ vídeo, lo que plantea cuestiones de trazabilidad, licencia y moderación para equipos que integren este tipo de ficheros en producción.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | no disponible (adaptadores LoRA sobre el modelo base MiniMax H3; no se describe la arquitectura del base) |
| Parametros totales | no disponible (20 ficheros LoRA; tamano total del repo: 7,0 GB) |
| Parametros activos | no aplica (no es un modelo MoE) |
| Longitud de contexto | no disponible |
| Tipos de cuantizacion | no disponible (uno de los ficheros se etiqueta como bf16 en su nombre: `jiggle_walk_v2`) |
| Idiomas soportados | no disponible |
| Licencia | no disponible (el autor indica permiso expreso del creador solo para el LoRA `movement_speed_slider_v1`) |
| Formato de pesos | no disponible (ficheros de adaptadores LoRA; el formato exacto no se especifica en la model card) |

## Arquitectura y entrenamiento

No hay información publicada sobre la arquitectura del modelo base MiniMax H3 ni sobre el procedimiento de entrenamiento de los LoRA. La model card únicamente documenta la correspondencia entre cada fichero del repositorio y su versión de origen en Civitai, sin detallar datos de entrenamiento, número de pasos, rango del LoRA, tasa de aprendizaje ni composición del dataset.

Los nombres de los ficheros permiten inferir su función: adaptadores de estilo y anatomía (`h3_realism_slider`, `icy_realism_v1`, `galaxyace_h3`, `instapic_m3_v4`), de física y movimiento (`heavy_breasts_physics_v1`, `jiggle_walk_v2`, `hip_gyration_h3`, `slop_bounce_h3`, `slop_twerk_v02_e7`, `icy_twerk_pro_max_v2`, `ass_jiggle_i2v_v1`, `thick_jiggles_h3_2000`) y de contenido explícito (`mystic_xxx_v4`, `hmnsfw_aio_v2`, `hmmasturbation_v2`, `fingering_v4`, `fingering_pussy_v11`). Uno de ellos se marca como adaptador imagen-a-vídeo (`ass_jiggle_i2v_v1`, con la etiqueta `fl2va` en el nombre).

## Capacidades

- Aplicación de estilos visuales y ajustes de realismo sobre el modelo base MiniMax H3 mediante LoRA de bajo rango.
- Control de parámetros de movimiento mediante adaptadores tipo slider (`movement_speed_slider_v1`, `h3_realism_slider`).
- Modificación de física de tejidos y movimiento corporal en secuencias generadas.
- Adaptadores específicos para flujos imagen-a-vídeo (I2V).
- Carga por URL en servicios de inferencia alojada, según declara el autor.
- No se documenta soporte de tool calling, function calling, agentes, razonamiento multi-paso ni capacidades multilingües.
- No se documenta modo de pensamiento ni capacidades de audio.

## Casos de uso

- **Investigación sobre adaptadores LoRA en modelos de vídeo**: el repositorio permite descargar 20 adaptadores distintos y comparar su efecto sobre el mismo modelo base en condiciones controladas, útil para estudiar cómo el rango y los datos de entrenamiento afectan a la fidelidad del estilo.
- **Evaluación de cadenas de carga por URL**: equipos que construyan servicios de inferencia alojada pueden usar este mirror para probar la carga remota de LoRA sin almacenar los ficheros en su propia infraestructura.
- **Prototipado de controles deslizantes de parámetros**: los adaptadores `h3_realism_slider` y `movement_speed_slider_v1` sirven como referencia para diseñar interfaces de ajuste continuo de atributos en herramientas de generación.
- **Estudio de moderación y filtrado de contenido**: al tratarse de un conjunto con etiqueta `not-for-all-audiences` y nombres explícitos, es un caso práctico para calibrar clasificadores de contenido y políticas de bloqueo en plataformas que acepten modelos de terceros.
- **Auditoría de licencias en repositorios espejo**: el repositorio ilustra el problema de los mirrors sin licencia declarada; puede usarse como ejemplo en revisiones de cumplimiento antes de incorporar adaptadores de Civitai a un producto.
- **Análisis de física de movimiento en generación de vídeo**: los adaptadores de jiggle, rebote y giro permiten estudiar hasta qué punto los LoRA de bajo rango pueden alterar la coherencia temporal de la física en secuencias generadas.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible.

## Requisitos de hardware

- VRAM estimada: no disponible. El repositorio pesa 7,0 GB, lo que da un orden de magnitud del espacio en disco necesario para los adaptadores, pero la VRAM depende del modelo base MiniMax H3, cuyas especificaciones no se publican aquí.
- GPU recomendadas: no disponible.
- Compatibilidad con GPU de consumo: no disponible.
- Opciones de despliegue: el autor indica que los ficheros están pensados para cargarse por URL en inferencia alojada. No se mencionan vLLM, llama.cpp, Ollama ni TGI.
- Latencia y throughput: no disponible.

## Comparativa con modelos similares

No disponible. La información proporcionada no incluye modelos comparables ni datos de rendimiento de los adaptadores.

## Limitaciones y advertencias

- Contenido para adultos: el repositorio lleva la etiqueta `not-for-all-audiences` y la mayoría de los adaptadores tienen nombres explícitos; no es apto para productos orientados al público general.
- Licencia no declarada: el repositorio no indica licencia. Solo se documenta que el creador de `movement_speed_slider_v1` permite mirrors en Hugging Face. Para el resto, el uso comercial no está autorizado de forma explícita y requiere contactar con cada autor original en Civitai.
- Trazabilidad: los adaptadores son obra de terceros y el repositorio es un mirror; no hay garantía de que los ficheros coincidan exactamente con las versiones originales de Civitai.
- Repositorio dependiente de un modelo base no documentado: sin la model card de MiniMax H3 no se pueden conocer contexto, arquitectura, idiomas ni requisitos de VRAM.
- Riesgo de artefactos: los LoRA de física y movimiento en modelos de vídeo suelen degradar la coherencia temporal cuando se combinan entre sí o se aplican con pesos altos; no hay documentación de pesos recomendados.
- Sin información sobre sesgos, alucinación o rendimiento medido.

## Enlaces

- Repositorio en Hugging Face: https://huggingface.co/kalyaskye/h3-loras
- Fuentes originales en Civitai (según la model card, versiones de modelo):
  - https://civitai.com/model-versions/3266628
  - https://civitai.com/model-versions/3229050
  - https://civitai.com/model-versions/3268969
  - https://civitai.com/model-versions/3340638
  - https://civitai.com/model-versions/3206518
  - https://civitai.com/model-versions/3310312
  - https://civitai.com/model-versions/3342915
  - https://civitai.com/model-versions/3308945
  - https://civitai.com/model-versions/3342542
  - https://civitai.com/model-versions/3289971
  - https://civitai.com/model-versions/3288874
  - https://civitai.com/model-versions/3257629
  - https://civitai.com/model-versions/3264304
  - https://civitai.com/model-versions/3250381
  - https://civitai.com/model-versions/3283175
  - https://civitai.com/model-versions/3255024
  - https://civitai.com/model-versions/3201619
  - https://civitai.com/model-versions/3495841
  - https://civitai.com/model-versions/3525991
