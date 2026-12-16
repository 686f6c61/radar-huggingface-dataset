# GCSA-AiLab/Inkling-2-Mini-Uncensored-GGUF

## Resumen

Inkling-2-Mini-Uncensored-GGUF es una derivacion comunitaria del modelo Inkling 2 Mini de Thinking Machines, publicada por GCSA-AiLab en formato GGUF para su uso con llama.cpp. El modelo base es multimodal (entrada de texto e imagen, salida de texto) y emplea una arquitectura MoE (mixture of experts). Esta version concreta se distribuye en tres niveles de cuantizacion GGUF y requiere un proyector de vision BF16 independiente para el procesamiento de imagenes.

La derivacion se etiqueta como "uncensored" y menciona la herramienta abliterix, lo que indica que se ha aplicado un proceso de abliteracion para reducir los rechazos del modelo base ante determinadas peticiones. El repositorio ocupa 69,4 GB y los metadatos del Hub indican 26.070.385.152 parametros de pesos completos (aproximadamente 26,1 mil millones). La licencia declarada es Apache-2.0, aunque el autor enlaza tambien una politica de uso aceptable del modelo base.

Su relevancia radica en ofrecer una via de despliegue local y cuantizada de un modelo multimodal MoE de tamano medio, compatible con el ecosistema llama.cpp y con endpoints compatibles, lo que facilita su integracion en flujos de inferencia en hardware de consumo o servidores modestos.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | MoE (mixture of experts), multimodal texto-imagen; detalles de capas no disponibles |
| Parametros totales | 26.070.385.152 (~26,1 B) segun metadatos del Hub |
| Parametros activos | no disponible |
| Longitud de contexto | no disponible |
| Tipos de cuantizacion | GGUF en tres niveles (etiquetas: llama.cpp, gguf); niveles concretos no disponibles |
| Idiomas soportados | no disponible |
| Licencia | Apache-2.0 (con politica de uso aceptable enlazada) |
| Formato de pesos | GGUF (llama.cpp); proyector de vision BF16 separado |

## Arquitectura y entrenamiento

El modelo base Inkling 2 Mini emplea una arquitectura MoE con capacidad multimodal: acepta entradas de texto e imagen y genera texto. La model card de esta derivacion no detalla el numero de expertos, la dimension de las capas, la longitud de contexto ni el regimen de entrenamiento (tokens, composicion del dataset, RLHF/DPO). Tampoco se especifica que innovaciones tecnicas concretas incorpora el modelo base.

Lo unico documentado en esta ficha es el proceso de derivacion: cuantizacion a GGUF en tres niveles para llama.cpp y aplicacion de abliteracion (etiqueta "abliterix") para reducir los rechazos del modelo base. El procesamiento de imagenes se realiza mediante un proyector de vision BF16 que se distribuye de forma separada al archivo de pesos cuantizado.

## Capacidades

- Generacion de texto a partir de entradas de texto e imagen (pipeline image-text-to-text).
- Procesamiento multimodal: descripcion de imagenes, respuesta a preguntas sobre imagenes y tareas combinadas texto-imagen.
- Conversacion multi-turno (etiqueta conversational).
- Compatibilidad con endpoints (etiqueta endpoints_compatible).
- Comportamiento "uncensored" derivado de la abliteracion, con menor tasa de rechazos ante peticiones que el modelo base podria declinar.
- Soporte de tool calling / function calling: no disponible en la informacion proporcionada.
- Capacidades de agentes y razonamiento multi-paso: no disponibles en la informacion proporcionada.
- Capacidades multilingues: no disponibles; la model card se publica en varios idiomas (ingles, chino, japones, coreano, frances, portugues), pero no se declara el soporte linguistico del modelo.
- Modo de razonamiento (thinking): no disponible en la informacion proporcionada.

## Casos de uso

- Descripcion y etiquetado de imagenes en local: el modelo puede generar descripciones textuales de imagenes cargadas por el usuario, ejecutandose en llama.cpp sin dependencia de servicios en la nube, lo que resulta adecuado para flujos que requieren privacidad de datos.
- Asistente multimodal de escritorio: integrado en aplicaciones de escritorio mediante llama.cpp, puede responder preguntas sobre capturas de pantalla o documentos escaneados, aprovechando la entrada de imagen y la generacion de texto.
- Analisis de documentos con imagenes: extraccion de informacion de facturas, formularios o graficos mediante la combinacion de entrada visual y salida textual, con la ventaja de que la cuantizacion GGUF reduce el requisito de memoria frente al modelo BF16.
- Prototipado de pipelines multimodal en investigacion: al estar disponible en GGUF con tres niveles de cuantizacion, permite probar rapidamente el comportamiento multimodal en GPUs de consumo antes de escalar a despliegues mayores.
- Generacion de contenido creativo sin filtros restrictivos: la abliteracion reduce los rechazos, lo que puede ser util en entornos de investigacion sobre seguridad de modelos o en aplicaciones creativas que requieren menor intervencion del filtro del modelo base.
- Evaluacion comparativa de cuantizaciones: los tres niveles GGUF permiten medir el compromiso entre calidad de salida y consumo de recursos en un mismo modelo multimodal, util para decidir el nivel de cuantizacion optimo en produccion.
- Despliegue en entornos con restricciones de conectividad: al ser un modelo local en llama.cpp, puede operar en redes aisladas o dispositivos sin acceso a internet, manteniendo capacidades de vision y texto.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible.

## Requisitos de hardware

- VRAM estimada para inferencia: no disponible de forma explicita; con 26,1 B de parametros totales, la cuantizacion GGUF reduce el peso en memoria respecto al BF16, pero los niveles concretos y sus tamanos no se detallan en la informacion proporcionada.
- GPU recomendadas: no disponibles en la informacion proporcionada.
- Cabe en GPU de consumo: no disponible; depende del nivel de cuantizacion GGUF seleccionado, que no se especifica.
- Opciones de despliegue: llama.cpp (libreria declarada), GGUF; etiqueta endpoints_compatible. Otras opciones (vLLM, Ollama, TGI) no se mencionan en la informacion disponible.
- Latencia y throughput estimados: no disponibles.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Multimodal | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| Inkling-2-Mini-Uncensored-GGUF | ~26,1 B (MoE) | no disponible | Si (texto-imagen) | Apache-2.0 | GGUF en Hugging Face |
| Inkling 2 Mini (base) | no disponible | no disponible | Si (texto-imagen) | no disponible | Hugging Face (thinkingmachines) |
| Alternativas de mismo tamano | no disponible | no disponible | no disponible | no disponible | no disponible |

No se dispone de datos suficientes para comparar con modelos alternativos concretos de la misma categoria; la informacion proporcionada solo incluye el modelo base y esta derivacion.

## Limitaciones y advertencias

- La abliteracion puede degradar la calidad del modelo en tareas que dependen de matices de seguridad o de rechazo fundamentado, y puede aumentar la probabilidad de generar contenido inapropiado; debe evaluarse antes de uso en produccion.
- Riesgo de alucinacion: no se han publicado evaluaciones de fidelidad ni benchmarks que cuantifiquen este riesgo.
- Longitud de contexto no documentada: no se puede garantizar el rendimiento en conversaciones o documentos largos.
- Idiomas soportados no declarados: no hay garantia de calidad multilingue.
- Restricciones de licencia: Apache-2.0 permite uso comercial, pero el autor enlaza una politica de uso aceptable del modelo base que puede imponer condiciones adicionales; conviene revisarla antes de desplegar.
- El proyector de vision es un archivo BF16 separado, lo que anade complejidad de despliegue y requisitos de memoria adicionales para el modo multimodal.
- Los niveles concretos de cuantizacion GGUF y sus tamanos no estan documentados en la informacion disponible, lo que dificulta planificar el hardware.
- Modelo derivado de comunidad con 0 likes y 1231 descargas en el momento de la consulta; no hay evidencia de validacion extensa por terceros.

## Enlaces

- Repositorio Hugging Face: https://huggingface.co/GCSA-AiLab/Inkling-2-Mini-Uncensored-GGUF
- Modelo base: https://huggingface.co/thinkingmachines/Inkling-2-Mini
- Archivos del repositorio: https://huggingface.co/GCSA-AiLab/Inkling-2-Mini-Uncensored-GGUF/tree/main
- README en ingles: https://huggingface.co/GCSA-AiLab/Inkling-2-Mini-Uncensored-GGUF/blob/main/README.en.md
- README en chino simplificado: https://huggingface.co/GCSA-AiLab/Inkling-2-Mini-Uncensored-GGUF/blob/main/README.zh-CN.md
- README en chino tradicional: https://huggingface.co/GCSA-AiLab/Inkling-2-Mini-Uncensored-GGUF/blob/main/README.zh-Hant.md
- Guia en japones: https://huggingface.co/GCSA-AiLab/Inkling-2-Mini-Uncensored-GGUF/blob/main/docs/ja.md
- Guia en coreano: https://huggingface.co/GCSA-AiLab/Inkling-2-Mini-Uncensored-GGUF/blob/main/docs/ko.md
- Guia en frances: https://huggingface.co/GCSA-AiLab/Inkling-2-Mini-Uncensored-GGUF/blob/main/docs/fr.md
- Guia en portugues: https://huggingface.co/GCSA-AiLab/Inkling-2-Mini-Uncensored-GGUF/blob/main/docs/pt.md
- Licencia Apache-2.0: https://www.apache.org/licenses/LICENSE-2.0
- Politica de uso aceptable: https://thinkingmachines.ai/model-acceptable-use-policy/
