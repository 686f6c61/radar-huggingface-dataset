# master-is-six/Jumping-Coder-Agent-Qwen3.5-9B-Uncensored-MLX-6bit

## Resumen

Jumping-Coder-Agent-Qwen3.5-9B-Uncensored-MLX-6bit es una conversión a formato MLX de 6 bits del modelo Jumping-Coder-Agent-Qwen3.5-9B-Uncensored, publicada por el usuario master-is-six en Hugging Face. Se trata de una cuantización orientada a Apple Silicon que permite ejecutar un modelo de aproximadamente 9.400 millones de parámetros en equipos con chip M-series mediante la librería MLX, con un tamaño de pesos de 7,64 GiB.

El modelo subyacente se presenta como una variante "uncensored" (sin los filtros de alineamiento habituales) especializada en generación de código y comportamiento de agente, construida presumiblemente sobre la familia Qwen 3.5 (según el tag `qwen3_5`). La conversión emplea cuantización afín de 6 bits con `group_size=64`, un esquema que busca preservar la calidad del modelo original reduciendo el espacio en disco y memoria respecto a los pesos en precisión completa.

La relevancia de esta ficha es limitada pero concreta: es una de las pocas publicaciones que combina un modelo de casi 10.000 millones de parámetros, orientación a código y agentes, ausencia de censura y un formato optimizado para Mac. No obstante, el repositorio no incluye información sobre licencia, idiomas, benchmarks ni detalles de entrenamiento, y cuenta con cero descargas y cero likes en el momento de la consulta, lo que indica que es una publicación reciente y sin validación comunitaria.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer (familia Qwen 3.5, segun tag `qwen3_5`); detalles no disponibles |
| Parametros totales | 9.409.813.744 (9,41 mil millones) |
| Parametros activos | no disponible (no se indica que sea MoE) |
| Longitud de contexto | no disponible |
| Tipos de cuantizacion | 6 bits afín (affine), `group_size=64`; unica variante publicada en este repo |
| Idiomas soportados | no disponible |
| Licencia | no disponible |
| Formato de pesos | safetensors en formato MLX (libreria `mlx`); tamano del repo 8,2 GB, pesos 7,64 GiB |

## Arquitectura y entrenamiento

No se dispone de informacion sobre la arquitectura interna del modelo base mas alla del tag `qwen3_5`, que sugiere que deriva de la familia Qwen 3.5 de Alibaba. No se detalla si emplea atencion completa, atencion lineal, mezcla de expertos (MoE) u otras variantes, ni el numero de capas, dimensiones ocultas o cabezas de atencion. Tampoco se documenta el proceso de entrenamiento: numero de tokens, composicion del dataset, tecnicas de alineamiento (RLHF, DPO), ni el procedimiento concreto mediante el cual se elimino la censura (el calificativo "uncensored" no viene acompanado de explicacion tecnica).

La unica innovacion tecnica documentada es la propia conversion a MLX: cuantizacion afín de 6 bits con `group_size=64`, verificada mediante una prueba de carga y decodificacion en vivo con `mlx` antes de la subida. Este esquema de cuantizacion agrupa los pesos en bloques de 64 para calcular escalas y offsets por grupo, lo que reduce el error de cuantizacion frente a esquemas por tensor completo y permite mantener una calidad cercana a la del modelo original con un peso de 7,64 GiB.

## Capacidades

- Generacion de texto y codigo: el nombre del modelo ("Coder") y el tag de agente indican orientacion a programacion, aunque no se documentan lenguajes ni tareas concretas.
- Comportamiento de agente: el calificativo "Agent" sugiere soporte para razonamiento multi-paso y ejecucion de tareas, sin especificacion tecnica en la model card.
- Modo sin censura: la variante "uncensored" implica ausencia o reduccion de los filtros de rechazo del modelo base, lo que permite generar contenido que el modelo original rechazaria.
- Tool calling / function calling: no disponible (no se menciona en la informacion).
- Capacidades multilingues: no disponible (no se declaran idiomas).
- Capacidades especiales (vision, audio, thinking mode): no disponible.
- Ejecucion en Apple Silicon: soporte nativo via MLX, con compatibilidad declarada con LM Studio (backend MLX), `mlx-vlm`, `mlx-lm`, Open WebUI, Claude Code, OpenCode y SillyTavern mediante servidor local compatible con la API de OpenAI.

## Casos de uso

- Asistencia de programacion en local sobre Mac: el modelo puede desplegarse con `python -m mlx_lm.server --model ... --port 8080` y usarse desde editores o IDEs que consuman la API de OpenAI, aprovechando los 7,64 GiB de pesos para caber en memoria unificada de equipos M-series con 16 GB o mas.
- Desarrollo de agentes autonomos en entornos controlados: al no tener filtros de censura, resulta adecuado para experimentar con prompts y flujos de agente que un modelo alineado rechazaria, siempre en contextos de investigacion y con supervision humana.
- Prototipado de pipelines de generacion de codigo sin conexion: al ejecutarse integramente en local, permite trabajar con codigo propietario sin enviarlo a servicios en la nube.
- Integracion con LM Studio y Open WebUI: el formato MLX y la compatibilidad declarada permiten montar una interfaz conversacional local sin infraestructura adicional.
- Uso en Claude Code / OpenCode / SillyTavern: la model card indica compatibilidad mediante servidor local compatible con OpenAI, lo que habilita flujos de asistencia conversacional y de codigo sobre estos clientes.
- Investigacion sobre alineamiento y censura: la variante "uncensored" permite estudiar diferencias de comportamiento respecto al modelo base en tareas de generacion sensible, comparando respuestas con y sin filtros.
- Evaluacion de cuantizacion en Apple Silicon: util para medir la perdida de calidad de un esquema de 6 bits con `group_size=64` frente a los pesos originales en tareas de codigo.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible.

## Requisitos de hardware

- VRAM / memoria unificada estimada: los pesos ocupan 7,64 GiB; se recomienda un minimo de 16 GB de memoria unificada para dejar margen al contexto y a los buffers de inferencia.
- GPU recomendadas: exclusivamente Apple Silicon (chips M1, M2, M3, M4 y variantes Pro/Max/Ultra), dado que el formato es MLX. No es compatible con GPU NVIDIA o AMD mediante CUDA/ROCm en este formato.
- Cabe en GPU de consumo: si, en equipos Mac con memoria unificada de 16 GB o superior; en configuraciones de 8 GB el margen es muy ajustado y probablemente insuficiente.
- Opciones de despliegue: `mlx-lm` (`python -m mlx_lm.server`), `mlx-vlm`, LM Studio con backend MLX, y servidores locales compatibles con la API de OpenAI para Open WebUI, Claude Code, OpenCode y SillyTavern.
- Latencia y throughput: no disponible (no se publican mediciones).

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Formato | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| Jumping-Coder-Agent-Qwen3.5-9B-Uncensored-MLX-6bit | 9,41 mil millones | no disponible | MLX 6 bits | no disponible | Hugging Face (0 descargas) |
| Modelo base: Jumping-Coder-Agent-Qwen3.5-9B-Uncensored | no disponible | no disponible | safetensors (presumiblemente) | no disponible | Hugging Face |
| Familia Qwen 3.5 (referencia) | no disponible | no disponible | multiples | no disponible | Hugging Face |

No se dispone de datos suficientes para establecer una comparativa cuantitativa con alternativas de la misma categoria; la informacion proporcionada no incluye benchmarks, contexto ni licencia del modelo base ni de sus competidores directos.

## Limitaciones y advertencias

- Ausencia total de documentacion: no se especifican licencia, idiomas, contexto, regimen de entrenamiento ni benchmarks, lo que impide evaluar su idoneidad para produccion.
- Riesgo de alucinacion: no cuantificado; al ser una variante "uncensored", la ausencia de filtros puede aumentar la probabilidad de generar afirmaciones erroneas o contenido danino sin advertencia.
- Restricciones de licencia: al no declararse licencia, no puede asumirse permiso para uso comercial; es necesario contactar con el autor o consultar el modelo base.
- Sesgos conocidos: no documentados; la eliminacion de censura puede amplificar sesgos presentes en los datos de entrenamiento originales.
- Limitaciones de contexto e idioma: desconocidas; no se declara ventana de contexto ni cobertura linguistica.
- Compatibilidad restringida: el formato MLX solo funciona en Apple Silicon; no es portable a CUDA, ROCm ni CPU convencional sin reconversion.
- Validacion nula: cero descargas y cero likes en el momento de la consulta; no hay evidencia de uso comunitario ni de que la conversion mantenga la calidad del modelo original mas alla del smoke test declarado.
- Uso responsable: el caracter "uncensored" exige supervision humana y un marco de uso claramente definido, especialmente en aplicaciones orientadas al publico.

## Enlaces

- Repositorio Hugging Face: https://huggingface.co/master-is-six/Jumping-Coder-Agent-Qwen3.5-9B-Uncensored-MLX-6bit
- Modelo base: https://huggingface.co/master-is-six/Jumping-Coder-Agent-Qwen3.5-9B-Uncensored
- Libreria MLX: no disponible en la informacion proporcionada
- Paper, blog o demo: no disponible en la informacion proporcionada
