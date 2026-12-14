# lylybig8/Marco-Nano-amh-100k-top8-lora-r16

## Resumen

Marco-Nano-amh-100k-top8-lora-r16 es un checkpoint de ajuste fino (LoRA de rango 16) sobre el modelo base lylybig8/Marco-Nano-Base, publicado por el usuario lylybig8. El nombre del repositorio sugiere un entrenamiento de tipo mixture-of-experts con enrutamiento top-8, sobre un dataset de 100.000 ejemplos en amhárico (código de idioma "amh"), aunque la model card no confirma explícitamente ninguno de estos extremos. El repositorio se presenta como un archivo auditado de pesos finales, checkpoints intermedios y estados de optimizador procedentes de un directorio fuente.

La información disponible es muy escasa: no hay pipeline declarado, no se especifica licencia, no se listan idiomas en los metadatos y la model card se limita a describir la estructura del repositorio y a remitir a un índice externo (Multilingual-MoE-historical-files). El tamaño del repositorio es de 0,2 GB, coherente con un adaptador LoRA más que con un modelo completo, lo que encaja con el sufijo "lora-r16".

Por su naturaleza de checkpoint de entrenamiento y la ausencia de documentación técnica, este modelo debe considerarse un artefacto de investigación o de archivo, no un modelo listo para producción. Cualquier evaluación de capacidades, rendimiento o idoneidad requiere inspeccionar directamente los archivos del repositorio y el modelo base referenciado.

## Especificaciones técnicas

| Parámetro | Valor |
|---|---|
| Arquitectura | no disponible (los tags indican mixture-of-experts; el nombre sugiere enrutamiento top-8) |
| Parámetros totales | no disponible |
| Parámetros activos | no disponible |
| Longitud de contexto | no disponible |
| Tipos de cuantización | no disponible |
| Idiomas soportados | no disponible (el tag "multilingual" y el sufijo "amh" sugieren amhárico entre otros) |
| Licencia | no disponible |
| Formato de pesos | safetensors (adaptador LoRA, rango 16 según el nombre) |

## Arquitectura y entrenamiento

No se dispone de información detallada sobre la arquitectura. Los tags del repositorio incluyen "mixture-of-experts", y el nombre del modelo incorpora "top8", lo que apunta a un transformer con capas MoE y enrutamiento a los 8 expertos principales, aunque no se confirma en la documentación. El sufijo "lora-r16" indica un ajuste fino mediante Low-Rank Adaptation con rango 16, aplicado sobre el modelo base lylybig8/Marco-Nano-Base.

El segmento "amh-100k" del nombre sugiere un conjunto de entrenamiento de 100.000 ejemplos en amhárico, si bien no hay confirmación en la model card. El repositorio contiene pesos finales, checkpoints intermedios retenidos y estados de optimizador/entrenador. La propia model card advierte que los directorios de checkpoint sin archivos de pesos se conservan tal cual y no deben asumirse reanudables, y que los adaptadores de origen pueden conservar rutas de servidor internas, por lo que es necesario cargar explícitamente el repositorio Base público correspondiente.

## Capacidades

- No hay información verificada sobre capacidades específicas del modelo.
- El tag "multilingual" sugiere soporte multilingüe, sin detalle de idiomas.
- El nombre indica un ajuste orientado al amhárico, pero no se documenta el alcance.
- No se confirma soporte de tool calling, function calling ni razonamiento multi-paso.
- No se confirma capacidad de generación de código, matemáticas, visión ni audio.
- No se documenta modo de razonamiento (thinking) ni etiquetas think.
- Al ser un checkpoint de entrenamiento, su uso previsto es la inspección o la continuación del entrenamiento, no la inferencia directa sin el modelo base.

## Casos de uso

- Archivado y auditoría de experimentos: el repositorio conserva pesos, checkpoints y estados de optimizador, útil para reproducir o auditar un entrenamiento LoRA sobre Marco-Nano-Base.
- Investigación en adaptación LoRA multilingüe: permite estudiar el efecto del ajuste de rango 16 sobre un modelo base con arquitectura MoE.
- Estudio de enrutamiento MoE: si se confirma el enrutamiento top-8, sirve para analizar el comportamiento de los expertos tras el ajuste fino.
- Experimentación con idiomas de bajos recursos: el posible enfoque en amhárico lo hace relevante para líneas de investigación en lenguas etíopes.
- Punto de partida para nuevos ajustes: puede cargarse junto al modelo base para continuar el entrenamiento o aplicar adaptadores adicionales.
- Docencia y reproducción de pipelines: útil como ejemplo de estructura de repositorio de checkpoints con manifiesto de carga (UPLOAD_MANIFEST.json).
- No se recomienda su uso en producción ni en aplicaciones de usuario final sin una evaluación previa completa.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la información disponible.

## Requisitos de hardware

- VRAM estimada para inferencia: no disponible; al tratarse de un adaptador LoRA de 0,2 GB, el requisito real vendrá determinado por el modelo base Marco-Nano-Base, cuyas especificaciones no se detallan.
- GPU recomendadas: no disponible.
- Viabilidad en GPU de consumo: no determinable sin conocer el tamaño del modelo base.
- Opciones de despliegue: no documentadas; al ser un adaptador LoRA, requeriría cargarse junto al modelo base (por ejemplo, mediante PEFT) en un framework compatible.
- Latencia y throughput: no disponibles.

## Comparativa con modelos similares

No disponible. No se conocen modelos comparables documentados en la información proporcionada, y el modelo base Marco-Nano-Base carece de especificaciones públicas en esta ficha.

## Limitaciones y advertencias

- Documentación prácticamente inexistente: sin licencia, idiomas, pipeline ni especificaciones técnicas.
- Sin resultados de benchmarks ni evaluación de calidad.
- Riesgo elevado de alucinación y comportamiento impredecible al no haber validación publicada.
- Restricciones de licencia para uso comercial: desconocidas, lo que impide su adopción en producción.
- Los checkpoints intermedios pueden no ser reanudables, según advierte la propia model card.
- Los adaptadores pueden contener rutas de servidor internas; es necesario cargar el repositorio Base público de forma explícita.
- Posible sesgo derivado de un dataset de 100.000 ejemplos en un único idioma (amhárico), no verificado.
- No apto para uso en producción sin auditoría completa de pesos y del modelo base.

## Enlaces

- Repositorio Hugging Face: https://huggingface.co/lylybig8/Marco-Nano-amh-100k-top8-lora-r16
- Modelo base: https://huggingface.co/lylybig8/Marco-Nano-Base
- Índice completo del repositorio: https://huggingface.co/lylybig8/Multilingual-MoE-historical-files
