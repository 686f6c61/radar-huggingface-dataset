# ChrisR05/t4-semantic-clf-v4

## Resumen

`ChrisR05/t4-semantic-clf-v4` es un checkpoint de investigación publicado por el usuario ChrisR05 en Hugging Face, construido a partir del modelo base `LiquidAI/LFM2.5-1.2B-Base`. Según la model card, se trata de un "semantic table encoder + LFM", es decir, un modelo que combina un codificador semántico de tablas con el modelo de lenguaje LFM, orientado a clasificación semántica sobre datos tabulares. El repositorio está etiquetado como `tabular` y `text-generation`, con pipeline declarado de generación de texto.

El checkpoint se describe explícitamente como "research checkpoint" y remite a ficheros externos (`TRAINING_README.md` y `release.zip`) para obtener la arquitectura, los filtros de datos y el protocolo de evaluación. No se publican tablas de entrenamiento en bruto. El tamaño del repositorio es de 90,5 GB, lo que sugiere que incluye no solo pesos sino también estados de optimizador y RNG (el propio autor advierte de que `latest/state.pt` contiene optimizer/RNG state y debe cargarse solo desde checkpoints propios de confianza).

La relevancia de esta ficha es limitada: se trata de un experimento de investigación sin descargas ni likes, sin licencia declarada y sin datos de evaluación publicados en la información disponible. Se documenta aquí como referencia técnica, no como modelo listo para producción.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | No disponible (la model card indica "semantic table encoder + LFM", sin detallar capas ni configuración) |
| Parametros totales | No disponible (modelo base de 1,2B parámetros según el identificador `LiquidAI/LFM2.5-1.2B-Base`; el checkpoint añade un codificador de tablas no cuantificado) |
| Parametros activos | No disponible (no se indica que sea MoE) |
| Longitud de contexto | No disponible |
| Tipos de cuantizacion | No disponible |
| Idiomas soportados | No disponible |
| Licencia | No disponible |
| Formato de pesos | PyTorch (`pytorch` como librería; se menciona `latest/state.pt`, que incluye estado de optimizador y RNG) |

## Arquitectura y entrenamiento

La información disponible es mínima. La model card describe el modelo como "semantic table encoder + LFM", lo que indica una combinación de un codificador semántico de tablas con el modelo base LFM2.5-1.2B-Base de LiquidAI. No se especifica si el codificador de tablas es un transformer adicional, un módulo de embedding de columnas o un adaptador, ni cómo se fusiona con el modelo de lenguaje. Tampoco se detallan el número de capas, la dimensión oculta ni el mecanismo de atención del componente LFM.

En cuanto al entrenamiento, la card remite a `TRAINING_README.md` y `release.zip` para la arquitectura, los filtros de datos y el protocolo de evaluación. No se publican tablas de entrenamiento en bruto. No hay información sobre número de tokens, composición del dataset, uso de RLHF/DPO ni innovaciones técnicas concretas. El tamaño del repositorio (90,5 GB) y la presencia de `latest/state.pt` con estado de optimizador y RNG apuntan a un checkpoint de investigación sin poda ni cuantización, no a un artefacto de despliegue.

## Capacidades

- Generación de texto: el pipeline declarado es `text-generation`, heredado del modelo base LFM.
- Clasificación semántica sobre datos tabulares: la etiqueta `tabular` y el nombre del checkpoint (`semantic-clf`) sugieren ese uso, aunque no se documenta el formato de entrada ni la salida esperada.
- Codificación semántica de tablas: según la descripción "semantic table encoder + LFM".
- Soporte de tool calling / function calling: no disponible.
- Soporte de agentes y razonamiento multi-paso: no disponible.
- Capacidades multilingües: no disponible (idiomas no declarados).
- Capacidades especiales (modo thinking, visión, audio): no disponible.

## Casos de uso

- Clasificación de registros tabulares con contexto textual: el modelo podría recibir una tabla serializada junto con una consulta y devolver una etiqueta semántica, aprovechando el codificador de tablas y el LFM como decodificador. Es el uso que sugiere el nombre del checkpoint, aunque no hay protocolo de evaluación publicado.
- Enriquecimiento semántico de catálogos: dado un esquema de tabla y filas de ejemplo, generar descripciones o etiquetas de columna para documentación automática de datasets.
- Prototipado de investigación en representaciones de tablas: como checkpoint de referencia para experimentar con la combinación de un encoder tabular y un LM de 1,2B parámetros en tareas de clasificación.
- Evaluación de pipelines de datos tabulares: usar el modelo como componente en un banco de pruebas para comparar codificadores de tablas frente a baselines.
- Generación condicionada a esquema: producir texto o etiquetas a partir de un esquema de tabla, útil en tareas de anotación asistida.
- Estudio de seguridad de checkpoints: el propio autor advierte de que `latest/state.pt` incluye estado de optimizador y RNG, por lo que el repositorio sirve también como caso de estudio sobre riesgos de cargar checkpoints no confiables.

Ninguno de estos casos está validado con métricas publicadas; deben considerarse hipótesis de uso derivadas de las etiquetas del repositorio.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la información disponible.

## Requisitos de hardware

- VRAM estimada para inferencia: no disponible. El modelo base es de 1,2B parámetros, lo que en precisión completa (fp32) rondaría los 4,8 GB solo en pesos, pero el checkpoint añade un codificador de tablas no cuantificado y el repositorio ocupa 90,5 GB, por lo que la huella real no puede estimarse con los datos disponibles.
- GPU recomendadas: no disponible.
- Compatibilidad con GPU de consumo: no confirmada. Por el tamaño del modelo base (1,2B) cabría esperar compatibilidad con GPUs de consumo de gama alta, pero el componente tabular y el formato de checkpoint no permiten asegurarlo.
- Opciones de despliegue: no disponible. No hay pesos en GGUF ni safetensors estándar documentados; se menciona `latest/state.pt` en formato PyTorch.
- Latencia y throughput estimados: no disponible.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Rendimiento publicado | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| ChrisR05/t4-semantic-clf-v4 | No disponible (base de 1,2B) | No disponible | No disponible | No disponible | Hugging Face, 0 descargas |
| LiquidAI/LFM2.5-1.2B-Base | 1,2B (según identificador) | No disponible | No disponible | No disponible | Modelo base referenciado |
| Alternativas de clasificación tabular con LM | No disponible | No disponible | No disponible | No disponible | No disponible |

No se dispone de datos suficientes para una comparativa rigurosa con alternativas de la misma categoría. El único punto de comparación claro es el modelo base `LiquidAI/LFM2.5-1.2B-Base`, del que este checkpoint es un finetune con un componente tabular añadido.

## Limitaciones y advertencias

- Checkpoint de investigación: la model card lo declara explícitamente como "Research checkpoint", sin garantías de calidad ni de reproducibilidad.
- Sin licencia declarada: no se especifica licencia, por lo que el uso comercial queda sin autorización explícita.
- Sin idiomas declarados: no se puede asumir soporte multilingüe.
- Sin benchmarks ni protocolo de evaluación publicado en la información disponible: no hay evidencia de rendimiento.
- Riesgo de seguridad al cargar pesos: el autor advierte de que `latest/state.pt` incluye estado de optimizador y RNG y debe cargarse solo desde checkpoints propios de confianza. Cargar pickles PyTorch de terceros puede ejecutar código arbitrario.
- Datos de entrenamiento no publicados: no se publican tablas en bruto, lo que impide auditar sesgos o composición del dataset.
- Tamaño del repositorio (90,5 GB) desproporcionado para un modelo de 1,2B: sugiere artefactos de entrenamiento incluidos, no un paquete de inferencia optimizado.
- Sin cuantizaciones publicadas: no hay GGUF, GPTQ ni AWQ disponibles en la información proporcionada.
- Riesgo de alucinación: no evaluado; al heredar el decodificador de un LM de 1,2B, es esperable un riesgo no despreciable en tareas generativas, aunque no hay datos para cuantificarlo.

## Enlaces

- Hugging Face: https://huggingface.co/ChrisR05/t4-semantic-clf-v4
- Modelo base: https://huggingface.co/LiquidAI/LFM2.5-1.2B-Base
- Ficheros referenciados en la model card (no enlazados directamente en la información disponible): `TRAINING_README.md`, `release.zip`, `latest/state.pt`
