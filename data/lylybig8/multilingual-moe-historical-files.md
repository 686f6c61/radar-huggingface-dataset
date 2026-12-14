# lylybig8/Multilingual-MoE-historical-files

## Resumen

`Multilingual-MoE-historical-files` es un repositorio de preservación publicado por el usuario lylybig8 en Hugging Face. No se trata de un modelo entrenado listo para inferencia, sino de un archivo histórico que agrupa directorios de checkpoints, ficheros espejo y metadatos de entrenamiento de la familia de modelos Marco (Marco-Nano y Marco-Mini), junto con la documentación original de cada uno de ellos.

El contenido apunta a una línea de trabajo centrada en modelos de mezcla de expertos (MoE) multilingües, con variantes afinadas sobre subconjuntos de datos identificados por prefijos como `amh` (amhárico), `hau` (hausa) y `yor` (yoruba), y con volúmenes de entrenamiento de 50k, 100k y 500k ejemplos. Las variantes incluyen ajuste completo (full fine-tuning), ajuste con top-8 expertos y adaptadores LoRA de rango 16 y 64, lo que sugiere experimentación con estrategias de eficiencia en el ajuste de modelos MoE.

El repositorio ocupa 145,6 GB y fue creado el 14 de diciembre de 2026. Es relevante como material de auditoría y reproducibilidad para quienes investigan el ajuste de modelos MoE multilingües en lenguas de bajos recursos, pero no debe confundirse con un modelo desplegable: la propia model card advierte que algunos directorios contienen únicamente metadatos del entrenador y que el manifiesto registra el contenido real de cada uno.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Mixture-of-Experts (MoE), según etiquetas del repositorio; detalles de capas y atención no disponibles |
| Parametros totales | no disponible |
| Parametros activos | no disponible |
| Longitud de contexto | no disponible |
| Tipos de cuantizacion | no disponible (el repositorio contiene safetensors y checkpoints de entrenamiento) |
| Idiomas soportados | multilingüe; lenguas concretas inferidas de los sufijos de las variantes (amhárico, hausa, yoruba); lista oficial no disponible |
| Licencia | no disponible |
| Formato de pesos | safetensors, junto con checkpoints de entrenamiento y metadatos del trainer |
| Tamano del repositorio | 145,6 GB |
| Pipeline declarado | no disponible |

## Arquitectura y entrenamiento

La información disponible indica que la familia Marco se basa en una arquitectura de mezcla de expertos con enrutamiento top-8, dado que las variantes se denominan `top8-ft` y `global-top8-pilot`. Las variantes `full-ft` corresponden a ajuste completo y las `lora-r16` y `lora-r64` a adaptadores de bajo rango con rangos 16 y 64 respectivamente. Los nombres de los checkpoints codifican el idioma de ajuste (`amh`, `hau`, `yor`) y el volumen de datos (50k, 100k, 500k ejemplos), lo que permite reconstruir la matriz experimental seguida por el autor.

No se especifican en la información proporcionada el número total de parámetros, el número de expertos, la dimensión oculta, el número de capas ni la composición del corpus de preentrenamiento. Tampoco se documenta si hubo RLHF, DPO u otras fases de alineación. La model card señala que los adaptadores de origen pueden conservar rutas de servidor originales y que debe cargarse explícitamente el repositorio Base correspondiente al usar esos adaptadores, lo que constituye una advertencia operativa relevante para la reproducibilidad.

## Capacidades

- Generación de texto multilingüe en el marco de un modelo MoE, según las etiquetas del repositorio.
- Ajuste específico por lengua para amhárico, hausa y yoruba en las variantes identificadas.
- Soporte de adaptadores LoRA (r16 y r64) para ajuste eficiente sobre los modelos Base.
- Variantes con enrutamiento top-8 de expertos, orientadas a eficiencia computacional en inferencia.
- No se documentan capacidades de tool calling, function calling, agentes, visión, audio ni modo de razonamiento extendido.
- No se documenta soporte explícito de etiquetas think ni de decodificación especulativa.

## Casos de uso

- Auditoría de experimentos de ajuste MoE: el repositorio permite reconstruir la matriz de variantes (idioma × volumen de datos × estrategia de ajuste) para comparar resultados de full fine-tuning frente a LoRA r16 y r64 en un mismo modelo base.
- Reproducibilidad de investigación en lenguas de bajos recursos: los checkpoints de amhárico, hausa y yoruba sirven como referencia para replicar curvas de aprendizaje a 50k, 100k y 500k ejemplos.
- Estudio comparativo de enrutamiento de expertos: las variantes `top8-ft` y `global-top8-pilot` permiten analizar el comportamiento del enrutador bajo distintas configuraciones de ajuste.
- Punto de partida para adaptadores LoRA en producción: los adaptadores r16 y r64 pueden cargarse sobre el modelo Base correspondiente para tareas de generación de texto en las lenguas cubiertas, siempre que se verifique la ruta del repositorio Base.
- Docencia y formación técnica: el repositorio conserva las model cards originales byte a byte en `original_metadata/`, lo que lo convierte en un caso práctico para enseñar trazabilidad de artefactos de entrenamiento.
- Archivado y preservación a largo plazo: útil para equipos que necesitan conservar el estado exacto de una familia de checkpoints frente a la rotación de repositorios en la nube.
- Verificación de integridad de artefactos: el manifiesto del repositorio registra el contenido real de cada directorio, lo que facilita comprobar qué checkpoints contienen pesos y cuáles solo metadatos del entrenador.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la información disponible.

## Requisitos de hardware

- VRAM estimada para inferencia: no disponible, al no conocerse el número de parámetros ni la configuración de expertos.
- GPU recomendadas: no disponible.
- Viabilidad en GPU de consumo: no determinable con los datos proporcionados.
- Opciones de despliegue: no documentadas para este repositorio; al tratarse de un archivo histórico con checkpoints y adaptadores, requeriría cargar el repositorio Base correspondiente en un framework compatible con safetensors y con la configuración MoE original.
- Latencia y throughput estimados: no disponibles.
- Almacenamiento: el repositorio completo ocupa 145,6 GB, por lo que se recomienda descarga selectiva de directorios mediante `huggingface-cli download` con patrones de ruta.

## Comparativa con modelos similares

No disponible. La información proporcionada no permite identificar modelos comparables de la misma categoría con parámetros, contexto y licencia verificables, dado que no se publican especificaciones técnicas del modelo base ni resultados de evaluación.

## Limitaciones y advertencias

- El repositorio no es un modelo desplegable: parte de los directorios contienen únicamente metadatos del entrenador, según advierte la propia model card.
- Licencia no especificada: no puede asumirse uso comercial sin confirmación explícita del autor.
- Idiomas y cobertura real no documentados oficialmente; los sufijos de las variantes sugieren amhárico, hausa y yoruba, pero no hay lista formal.
- Riesgo de alucinación y sesgos: no evaluables sin benchmarks ni documentación de datos de entrenamiento.
- Los adaptadores de origen pueden conservar rutas de servidor internas, lo que puede provocar errores de carga si no se ajusta la configuración al repositorio Base público correspondiente.
- Ausencia de pipeline declarado y de resultados de evaluación impide validar calidad antes de un uso en producción.
- El tamaño de 145,6 GB desaconseja la descarga completa sin planificación previa del almacenamiento.
- Fecha de creación en 2026 y ausencia de descargas y likes: repositorio sin validación comunitaria observable.

## Enlaces

- Repositorio principal: https://huggingface.co/lylybig8/Multilingual-MoE-historical-files
- Marco-Mini-Base: https://huggingface.co/lylybig8/Marco-Mini-Base
- Marco-Nano-Base: https://huggingface.co/lylybig8/Marco-Nano-Base
- Marco-Mini-hau-500k-full-ft: https://huggingface.co/lylybig8/Marco-Mini-hau-500k-full-ft
- Marco-Mini-hau-500k-top8-ft: https://huggingface.co/lylybig8/Marco-Mini-hau-500k-top8-ft
- Marco-Mini-hau-500k-top8-lora-r16: https://huggingface.co/lylybig8/Marco-Mini-hau-500k-top8-lora-r16
- Marco-Mini-hau-500k-top8-lora-r64: https://huggingface.co/lylybig8/Marco-Mini-hau-500k-top8-lora-r64
- Marco-Nano-amh-100k-full-ft: https://huggingface.co/lylybig8/Marco-Nano-amh-100k-full-ft
- Marco-Nano-amh-500k-full-ft: https://huggingface.co/lylybig8/Marco-Nano-amh-500k-full-ft
- Marco-Nano-hau-50k-global-top8-pilot: https://huggingface.co/lylybig8/Marco-Nano-hau-50k-global-top8-pilot
- Marco-Nano-yor-100k-full-ft: https://huggingface.co/lylybig8/Marco-Nano-yor-100k-full-ft
- Marco-Nano-yor-50k-full-ft: https://huggingface.co/lylybig8/Marco-Nano-yor-50k-full-ft
