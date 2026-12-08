# Morse-AI/Inkling-2-Mini-Uncensored-GGUF

## Resumen

Inkling-2-Mini-Uncensored-GGUF es una cuantizacion en formato GGUF del modelo base Inkling-2-Mini desarrollado por Thinking Machines, publicada por el usuario Morse-AI en Hugging Face. Se trata de una variante "abliterated" o "uncensored" del modelo original, es decir, se han eliminado o atenuado los mecanismos de rechazo y alineacion de seguridad para permitir respuestas sin filtros en escenarios de red-teaming, investigacion de seguridad y generacion de contenido sin restricciones. El modelo conserva la arquitectura del original, descrita en las etiquetas como un transformer con mezcla de expertos (MoE) y diseno "looped-transformer".

El modelo tiene 26.070.385.152 parametros totales segun los pesos en safetensors del modelo base, lo que lo situa en la categoria de modelos de aproximadamente 26B. El repositorio ocupa 27,8 GB y esta empaquetado para su uso con llama.cpp, lo que facilita su despliegue local en hardware de consumo. La licencia declarada es Apache 2.0, aunque el acceso al repositorio esta restringido (gated) y requiere aceptar condiciones en Hugging Face.

La relevancia de esta ficha radica en que combina tres caracteristicas poco habituales: un modelo de ~26B con arquitectura MoE y atencion tipo looped, una version sin censura orientada a investigacion, y un formato GGUF listo para inferencia local. Ademas, el pipeline declarado es image-text-to-text, lo que sugiere capacidades multimodales de vision, aunque no se dispone de documentacion detallada en la informacion proporcionada.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer con mezcla de expertos (MoE) y diseno "looped-transformer" (segun etiquetas del repo) |
| Parametros totales | 26.070.385.152 |
| Parametros activos | no disponible |
| Longitud de contexto | no disponible |
| Tipos de cuantizacion | GGUF (cuantizaciones multiples; niveles concretos no disponibles) |
| Idiomas soportados | no disponible |
| Licencia | Apache 2.0 |
| Formato de pesos | GGUF (llama.cpp); el modelo base en safetensors |
| Modelo base | thinkingmachines/Inkling-2-Mini |
| Pipeline | image-text-to-text (multimodal texto-imagen) |
| Tamano del repositorio | 27,8 GB |
| Acceso | Restringido (gated), requiere aceptar condiciones |
| Descargas | 455 |
| Fecha de creacion | 2026-12-05 |

## Arquitectura y entrenamiento

La informacion disponible indica que el modelo base Inkling-2-Mini emplea una arquitectura de transformer con mezcla de expertos (MoE) y un diseno denominado "looped-transformer", que probablemente implica el reuso iterativo de capas o bloques para aumentar la profundidad efectiva sin incrementar proporcionalmente el numero de parametros. No se dispone de detalles sobre el numero de expertos, el numero de parametros activos por token, la dimension del modelo ni el numero de capas.

Respecto al entrenamiento, no se han proporcionado datos sobre el volumen de tokens, la composicion del dataset, ni si se aplicaron tecnicas de RLHF, DPO u otras fases de alineacion en el modelo base. La variante publicada por Morse-AI es una version "abliterated" o "uncensored", lo que implica que se ha aplicado alguna tecnica de modificacion de pesos (tipicamente abliteration, que proyecta fuera la direccion de rechazo en el espacio de activaciones) para eliminar los comportamientos de negativa del modelo original. No se detalla la metodologia exacta empleada ni el impacto en las capacidades generales.

## Capacidades

- Generacion de texto conversacional y razonamiento, segun las etiquetas "conversational" y "reasoning".
- Soporte de tool calling y function calling, segun las etiquetas "tool-calling" y "function-calling".
- Capacidades agenticas y de razonamiento multi-paso, segun la etiqueta "agentic".
- Procesamiento de imagen y texto (pipeline image-text-to-text), lo que sugiere capacidad de vision.
- Modo sin censura ("uncensored", "abliterated"): responde sin los filtros de seguridad habituales del modelo base.
- Orientado a red-teaming y evaluacion de seguridad, segun la etiqueta "red-teaming".
- Capacidades multilingues: no disponible.

## Casos de uso

- Red-teaming y evaluacion de seguridad: el modelo, al estar abliterated, permite generar respuestas que el modelo base rechazaria, lo que lo hace util para probar la robustez de filtros y clasificadores de contenido en pipelines de moderacion.
- Investigacion sobre alineacion: comparar las respuestas del modelo original frente a la variante sin censura permite estudiar que comportamientos se eliminan con la abliteration y como afecta a la coherencia y utilidad general.
- Despliegue local en hardware de consumo: al estar en formato GGUF y pesar 27,8 GB, puede ejecutarse con llama.cpp en equipos con suficiente RAM o VRAM, sin depender de APIs externas.
- Asistentes conversacionales sin restricciones tematicas: para entornos de escritura creativa o roleplay donde se requiere flexibilidad tematica y el modelo base resultaria demasiado restrictivo.
- Agentes con tool calling en local: las etiquetas indican soporte de function calling y comportamiento agentico, lo que permite construir flujos multi-paso que invoquen herramientas externas en un entorno controlado.
- Procesamiento multimodal texto-imagen: el pipeline image-text-to-text sugiere que puede emplearse para tareas de descripcion de imagenes o respuesta a preguntas visuales, aunque no se dispone de documentacion que confirme el alcance real de esta capacidad.
- Generacion de codigo asistida: aunque no hay benchmarks que lo confirmen, el soporte de tool calling y razonamiento lo hace candidato para pipelines de generacion de codigo, con la advertencia de que la ausencia de filtros aumenta el riesgo de sugerencias inseguras.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible.

## Requisitos de hardware

- VRAM/RAM estimada para inferencia: el repositorio GGUF ocupa 27,8 GB, por lo que se necesita al menos esa cantidad de memoria para cargar los pesos en la cuantizacion mas alta disponible; cuantizaciones mas agresivas reducirian el requisito, pero no se detallan los niveles concretos.
- GPU recomendadas: no disponible. Por tamano, una GPU con 24 GB de VRAM (RTX 3090/4090) podria no ser suficiente para la cuantizacion completa y requeriria cuantizaciones mas bajas o offloading a RAM; GPUs de 40-80 GB (A100, H100) manejarian el modelo con holgura.
- Cabe en GPU de consumo: probablemente solo con cuantizaciones reducidas y/o offloading parcial a RAM del sistema; no se dispone de confirmacion.
- Opciones de despliegue: llama.cpp (formato nativo), y por extension herramientas compatibles con GGUF como Ollama o servidores basados en llama-cpp. La etiqueta "endpoints_compatible" sugiere compatibilidad con endpoints tipo OpenAI.
- Latencia y throughput estimados: no disponible.

## Comparativa con modelos similares

No se dispone de informacion suficiente sobre modelos comparables de la misma categoria (MoE de ~26B con variante uncensored en GGUF) en la documentacion proporcionada. La comparativa detallada queda como no disponible.

| Modelo | Parametros | Contexto | Licencia | Formato | Notas |
|---|---|---|---|---|---|
| Inkling-2-Mini-Uncensored (este) | 26,07B | no disponible | Apache 2.0 | GGUF | Variante abliterated, acceso gated |
| Inkling-2-Mini (base) | 26,07B | no disponible | no disponible | safetensors | Modelo original de Thinking Machines |
| Alternativas | no disponible | no disponible | no disponible | no disponible | no disponible |

## Limitaciones y advertencias

- La variante "uncensored/abliterated" elimina los mecanismos de rechazo, lo que implica que puede generar contenido danino, ilegal o eticamente problematico; no es adecuada para aplicaciones de cara al publico sin capas de moderacion adicionales.
- Riesgo de alucinacion: no se dispone de evaluaciones que midan la tasa de alucinacion, y la modificacion de pesos puede degradar la coherencia y fidelidad factual respecto al modelo base.
- No se dispone de informacion sobre sesgos conocidos ni sobre la composicion del dataset de entrenamiento.
- Idiomas soportados no documentados; el rendimiento fuera del ingles (si el modelo base esta centrado en ingles) es incierto.
- Longitud de contexto no documentada, lo que impide garantizar un comportamiento correcto en conversaciones o documentos largos.
- El acceso al repositorio esta restringido (gated): es necesario aceptar condiciones en Hugging Face, lo que puede limitar la redistribucion o el uso automatizado.
- Aunque la licencia declarada es Apache 2.0, la naturaleza del modelo base y las condiciones del acceso gated deben verificarse antes de un uso comercial.
- No hay garantias de soporte ni mantenimiento por parte del autor de la cuantizacion (Morse-AI), que no es el desarrollador original del modelo.
- El pipeline image-text-to-text no esta documentado en detalle; la capacidad multimodal real y su calidad no pueden confirmarse.

## Enlaces

- Repositorio Hugging Face: https://huggingface.co/Morse-AI/Inkling-2-Mini-Uncensored-GGUF
- Modelo base: https://huggingface.co/thinkingmachines/Inkling-2-Mini
- llama.cpp: https://github.com/ggerganov/llama.cpp
- No se han encontrado en la informacion proporcionada papers, blogs, repositorios adicionales ni demos.
