# botasab/Flux_Lustly.ai_Uncensored_nsfw_v1

## Resumen

Flux_Lustly.ai_Uncensored_nsfw_v1 es un adaptador LoRA (Low-Rank Adaptation) publicado por el usuario botasab sobre el modelo base FLUX.1-dev de Black Forest Labs. Su función es modificar el comportamiento del modelo de difusión texto-a-imagen para generar contenido explícito sin las restricciones de seguridad que incorpora el modelo original. El repositorio ocupa 0,3 GB, lo que confirma que se trata de un adaptador de bajo rango y no de un checkpoint completo.

El modelo se distribuye bajo licencia CreativeML OpenRAIL-M y está etiquetado explícitamente como NSFW, uncensored y not-for-all-audiences. La model card incluye una colección de prompts de ejemplo de contenido sexual explícito que ilustran el tipo de salidas que el LoRA busca producir. No se documentan detalles técnicos sobre el entrenamiento, el dataset utilizado, el rango del adaptador ni los hiperparámetros empleados.

La relevancia de esta ficha es limitada y fundamentalmente técnica: se trata de un adaptador comunitario de nicho, con 218 descargas y sin likes en el momento de la consulta, cuya model card remite a un modelo sucesor (Z-Image-Uncensored, alojado en la organización periwinklai) y archiva la información original. No hay benchmarks, no hay especificaciones de entrenamiento y la documentación es mínima.

## Especificaciones técnicas

| Parámetro | Valor |
|---|---|
| Arquitectura | LoRA (adaptador de bajo rango) sobre un transformer de difusión FLUX.1-dev |
| Parámetros totales | no disponible (adaptador LoRA; el modelo base FLUX.1-dev tiene 12 000 millones) |
| Parámetros activos | no aplica (no es MoE) |
| Longitud de contexto | no disponible (modelo texto-a-imagen; no aplica ventana de contexto de texto) |
| Tipos de cuantización | no disponible (pesos en safetensors; el adaptador puede combinarse con cuantizaciones del modelo base) |
| Idiomas soportados | no disponible (los prompts de ejemplo están en inglés) |
| Licencia | creativeml-openrail-m |
| Formato de pesos | safetensors |

## Arquitectura y entrenamiento

El adaptador se apoya en FLUX.1-dev, un transformer de difusión de 12 000 millones de parámetros desarrollado por Black Forest Labs que emplea un enfoque de flujo rectificado (rectified flow) con arquitectura híbrida de bloques de atención y capas de transformación multimodal. El LoRA inyecta matrices de bajo rango en determinadas capas del modelo base para desplazar su distribución de salida hacia contenido explícito, sin modificar los pesos originales.

No se dispone de información sobre el dataset de entrenamiento, el número de pasos, el rango del adaptador (rank), el alpha, la tasa de aprendizaje ni si se aplicaron técnicas de regularización. La model card no incluye ningún apartado técnico de entrenamiento; únicamente presenta prompts de ejemplo y un aviso de que el modelo ha sido reemplazado por un sucesor. No hay evidencia documentada de evaluación cuantitativa del adaptador.

## Capacidades

- Generación de imágenes texto-a-imagen mediante el pipeline de difusión de FLUX.1-dev.
- Generación de contenido explícito (desnudos, escenas sexuales) que el modelo base rechaza o atenúa por sus filtros de seguridad.
- Soporte de estilos variados según los prompts de ejemplo: fotografía erótica, estética VHS de los años 70, escenas cinematográficas de fantasía, entornos de sauna, exteriores nocturnos con neón.
- Composición de escenas con múltiples sujetos y elementos de atrezzo descritos en el prompt.
- Capacidad de renderizar texto en la imagen (los ejemplos incluyen un cartel de neón con texto), heredada de FLUX.1-dev.
- No se documenta soporte de tool calling, agentes, razonamiento multi-paso ni capacidades de audio o vídeo.
- Capacidades multilingües: no documentadas; los ejemplos están exclusivamente en inglés.

## Casos de uso

- Investigación sobre filtrado y moderación de contenido: el adaptador sirve como caso de estudio para evaluar cómo los LoRA pueden eludir las salvaguardas de un modelo base y para diseñar clasificadores de contenido explícito.
- Auditoría de seguridad de pipelines de generación de imágenes: permite comprobar si un despliegue concreto de FLUX.1-dev carga adaptadores no verificados y genera contenido no permitido.
- Creación de contenido para plataformas para adultos con verificación de edad: el LoRA produce imágenes explícitas bajo demanda, aunque requiere revisión legal y de cumplimiento normativo en cada jurisdicción.
- Pruebas de estrés de sistemas de detección de NSFW: generar lotes controlados de imágenes explícitas para validar la precisión de clasificadores automáticos.
- Estudio académico de sesgos y representación en modelos de difusión: los prompts de ejemplo permiten analizar cómo el adaptador representa cuerpos, edades y etnias en contextos sexuales.
- Generación de arte erótico para ilustración editorial o proyectos creativos con audiencia adulta, siempre que la licencia y la normativa local lo permitan.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la información disponible.

## Requisitos de hardware

- El adaptador en sí ocupa 0,3 GB en disco, pero requiere cargar el modelo base FLUX.1-dev (12 000 millones de parámetros) para funcionar.
- VRAM estimada para inferencia con FLUX.1-dev en precisión completa (bf16): aproximadamente 24-32 GB, dependiendo de la resolución y del número de pasos.
- VRAM estimada con cuantización de 8 bits: en torno a 16-20 GB; con cuantización de 4 bits: aproximadamente 10-12 GB.
- GPU recomendadas: A100 40/80 GB, H100, L40S para producción; RTX 4090 (24 GB) para uso individual en bf16 o fp8.
- Cabe en GPU de consumo: sí, en RTX 4090 (24 GB) y potencialmente en RTX 3090 (24 GB); en tarjetas de 12-16 GB requiere cuantización agresiva y puede degradar la calidad.
- Opciones de despliegue: diffusers (carga del LoRA con `load_lora_weights`), ComfyUI, Automatic1111/Forge con soporte FLUX, y servidores de inferencia compatibles con diffusers.
- Latencia y throughput: no disponibles para este adaptador en concreto; dependen del hardware y de la configuración del pipeline de FLUX.1-dev.

## Comparativa con modelos similares

| Modelo | Tipo | Modelo base | Licencia | Contexto / resolución | Disponibilidad |
|---|---|---|---|---|---|
| Flux_Lustly.ai_Uncensored_nsfw_v1 | LoRA NSFW | FLUX.1-dev | creativeml-openrail-m | no disponible | Hugging Face, 218 descargas |
| FLUX.1-dev | Modelo completo texto-a-imagen | — | licencia no comercial de Black Forest Labs | 12 000 M parámetros | Hugging Face, ampliamente usado |
| Z-Image-Uncensored (periwinklai) | Modelo sucesor citado en la model card | no disponible | no disponible | no disponible | Hugging Face |
| LoRA NSFW comunitarios sobre SDXL | LoRA NSFW | SDXL | varía (CreativeML OpenRAIL-M habitual) | 1024×1024 típico | Civitai y Hugging Face |

## Limitaciones y advertencias

- Contenido explícito: el modelo está diseñado para generar material sexualmente explícito; su uso requiere verificación de edad y cumplimiento de la normativa de cada país.
- Licencia CreativeML OpenRAIL-M: permite uso comercial con restricciones de uso (no dañino, no discriminatorio); conviene revisar las cláusulas de uso prohibido antes de desplegarlo en producción.
- Modelo base con licencia no comercial: FLUX.1-dev se distribuye bajo una licencia de Black Forest Labs que restringe el uso comercial; el LoRA no altera esa restricción del modelo subyacente.
- Sin documentación de entrenamiento: no se conocen el dataset, el rango ni los hiperparámetros, lo que impide evaluar la calidad, la reproducibilidad o los sesgos introducidos.
- Sesgos desconocidos: los prompts de ejemplo sugieren una representación muy concreta de cuerpos, edades y etnias; no hay análisis de sesgo publicado.
- Riesgo de alucinación visual: como todo modelo de difusión, puede generar anatomías incorrectas, artefactos en manos y rostros, y texto ilegible.
- Proyecto aparentemente abandonado: la model card archiva la información y redirige a un sucesor (Z-Image-Uncensored), por lo que no cabe esperar mantenimiento ni actualizaciones.
- Sin benchmarks ni métricas de calidad: no hay forma objetiva de comparar su rendimiento con otros adaptadores NSFW.
- Repositorio con 0 likes y 218 descargas: comunidad mínima, sin validación independiente documentada.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/botasab/Flux_Lustly.ai_Uncensored_nsfw_v1
- Modelo base FLUX.1-dev: https://huggingface.co/black-forest-labs/FLUX.1-dev
- Modelo sucesor citado en la model card: https://huggingface.co/periwinklai/Z-Image-Uncensored
- Sitio citado en la model card: https://periwinkl.ai
- Librería diffusers: https://github.com/huggingface/diffusers
