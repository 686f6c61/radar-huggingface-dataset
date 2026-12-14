# Morse-AI/Inkling-2-Mini-Uncensored-GGUF

## Resumen

Inkling-2-Mini-Uncensored-GGUF es una versión cuantizada en formato GGUF del modelo Thinking Machines Inkling-2-Mini, publicada por Morse-AI. Se trata de un modelo multimodal (image-text-to-text) con arquitectura MoE y looped transformer, es decir, un transformer con capas recurrentes que reutilizan bloques de atención y feed-forward, lo que permite aumentar la profundidad efectiva sin incrementar linealmente el número de parámetros. El repositorio contiene los pesos en formato GGUF para su uso con llama.cpp, con un tamaño total de 27,8 GB y 26.070.385.152 parámetros en los metadatos del Hub.

La característica diferencial de esta variante es que ha sido sometida a un proceso de "abliteration" (eliminación de rechazos o capa de alineación) que da como resultado un modelo "uncensored". Esto lo orienta a casos de uso de red-teaming, investigación sobre seguridad y generación sin restricciones de contenido, en lugar de despliegues de producción orientados al usuario final. La licencia declarada es Apache 2.0, aunque el acceso al repositorio está restringido (gated) y requiere aceptar condiciones en Hugging Face.

El modelo está etiquetado para conversación, razonamiento, tool calling, function calling y uso agéntico, lo que sugiere soporte para flujos multi-paso con llamadas a herramientas. La fecha de creación (diciembre de 2026) y la actualización posterior indican una publicación reciente dentro del ecosistema de modelos abiertos.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | MoE con looped transformer (transformer con capas recurrentes) |
| Parametros totales | 26.070.385.152 (~26,1 mil millones) |
| Parametros activos | no disponible |
| Longitud de contexto | no disponible |
| Tipos de cuantizacion | GGUF (cuantizaciones derivadas del formato; niveles específicos no disponibles) |
| Idiomas soportados | no disponible |
| Licencia | Apache 2.0 |
| Formato de pesos | GGUF (llama.cpp) |

## Arquitectura y entrenamiento

La arquitectura combina un esquema Mixture-of-Experts (MoE) con un diseño de looped transformer. En un looped transformer, un conjunto de bloques se reutiliza en varias iteraciones, de modo que el modelo gana profundidad computacional efectiva sin multiplicar el número de parámetros. Combinado con MoE, esto permite activar solo una fracción de los expertos por token, reduciendo el coste de inferencia respecto a un modelo denso del mismo tamaño total. El recuento de 26 mil millones de parámetros corresponde a los pesos completos según los metadatos del Hub; el número de parámetros activos por token no se especifica en la información disponible.

No se dispone de datos sobre el número de tokens de entrenamiento, la composición del dataset, ni si se aplicaron fases de RLHF o DPO en el modelo base. La variante publicada por Morse-AI incorpora un proceso de abliteration que elimina la capa de rechazo aprendida durante el alineamiento, lo que cambia el comportamiento conversacional respecto al modelo base thinkingmachines/Inkling-2-Mini. Tampoco se detallan innovaciones adicionales como decodificación especulativa o atención lineal más allá de la arquitectura looped.

## Capacidades

- Generación de texto conversacional multi-turno.
- Razonamiento y resolución de problemas en varios pasos (multi-step reasoning).
- Soporte de tool calling y function calling, según las etiquetas del repositorio.
- Uso agéntico: planificación y ejecución de tareas con llamadas a herramientas.
- Procesamiento de imagen y texto (pipeline image-text-to-text), por lo que acepta entradas visuales junto a instrucciones en lenguaje natural.
- Modo conversacional sin restricciones de contenido derivado del proceso de abliteration.
- Capacidades multilingües: no disponibles en la información proporcionada.
- Modo de razonamiento explícito: no confirmado; las etiquetas mencionan "reasoning" pero no se detalla el mecanismo.

## Casos de uso

- Red-teaming y evaluación de seguridad: el modelo, al estar abliterated, permite generar respuestas que un modelo alineado rechazaría, lo que sirve para probar filtros, clasificadores de contenido y sistemas de moderación en pipelines de investigación.
- Investigación sobre alineamiento y abliteration: comparar las respuestas del modelo base con esta variante permite estudiar qué comportamientos se eliminan y cómo afecta al rendimiento en tareas neutras.
- Asistente conversacional local sin conexión: al estar en GGUF y ser compatible con llama.cpp, puede ejecutarse en estaciones de trabajo sin enviar datos a la nube, útil para prototipos de privacidad.
- Automatización agéntica con herramientas: las etiquetas de tool calling y agentic permiten integrarlo en flujos donde el modelo decide qué función invocar, por ejemplo consultas a APIs internas o gestión de ficheros.
- Procesamiento de documentos con imagen: al aceptar image-text-to-text, puede extraer información de capturas, diagramas o formularios combinando visión y texto en una sola llamada.
- Generación de contenido creativo sin filtros: escritura de ficción, guiones o material de rol donde las restricciones de contenido del modelo base resultan limitantes.
- Evaluación comparativa de cuantizaciones GGUF: el repositorio permite medir degradación de calidad y latencia entre distintos niveles de cuantización sobre una arquitectura MoE looped.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible.

## Requisitos de hardware

- VRAM estimada: con 26,1 mil millones de parámetros, una cuantización de 4 bits ronda los 14-16 GB de VRAM; una de 8 bits se acerca a los 27-28 GB. Los niveles exactos incluidos en el repositorio no están disponibles.
- GPU recomendadas: para cuantizaciones de 4 bits, una RTX 4090 (24 GB) o RTX 3090 (24 GB) pueden alojar el modelo; para 8 bits se requiere A100 40 GB, H100 o configuraciones multi-GPU.
- Compatibilidad con GPU de consumo: sí, en cuantizaciones de 4 bits o inferiores cabe en GPUs de 24 GB; en 16 GB (RTX 4080, 4070 Ti Super) probablemente requiera offload parcial a CPU.
- Opciones de despliegue: llama.cpp (nativo por el formato GGUF), Ollama, servidores compatibles con la API de llama.cpp y endpoints compatibles según la etiqueta endpoints_compatible.
- Latencia y throughput: no disponibles; al ser MoE, el throughput depende del número de expertos activos, dato no publicado.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Licencia | Formato | Notas |
|---|---|---|---|---|---|
| Inkling-2-Mini-Uncensored (este) | ~26,1 B (MoE) | no disponible | Apache 2.0 | GGUF | Variante abliterated, multimodal, gated |
| thinkingmachines/Inkling-2-Mini (base) | ~26,1 B (MoE) | no disponible | no disponible | no disponible | Modelo original alineado, sin abliteration |
| Alternativas abliterated de tamano similar | no disponible | no disponible | no disponible | no disponible | No se dispone de datos verificables en la información proporcionada |

## Limitaciones y advertencias

- El proceso de abliteration elimina los rechazos de seguridad, por lo que el modelo puede generar contenido dañino, ilegal o sesgado; no es apto para aplicaciones de cara al usuario sin moderación externa.
- Riesgo elevado de alucinación, especialmente en tareas de razonamiento o datos factuales, agravado por la falta de benchmarks publicados.
- Acceso restringido (gated): es necesario aceptar condiciones en Hugging Face antes de descargar los pesos, lo que puede limitar la automatización en CI/CD.
- La licencia Apache 2.0 se declara en el repositorio, pero al derivar de un modelo base con condiciones propias conviene verificar los términos del modelo original antes de un uso comercial.
- Idiomas soportados y longitud de contexto no documentados; no se puede garantizar un rendimiento fiable en castellano ni en contextos largos.
- El tamaño del repositorio (27,8 GB) y el número de parámetros implican requisitos de hardware considerables para inferencia local.
- No hay datos de benchmarks que permitan comparar su calidad frente al modelo base o frente a alternativas de la misma categoría.

## Enlaces

- Repositorio Hugging Face: https://huggingface.co/Morse-AI/Inkling-2-Mini-Uncensored-GGUF
- Modelo base: https://huggingface.co/thinkingmachines/Inkling-2-Mini
