# johnlockejrr/Inkling-2-Mini-Unbound-HGN

## Resumen

Inkling-2-Mini-Unbound-HGN es una variante cuantizada y ajustada del modelo Inkling-2-Mini, publicada por el usuario johnlockejrr en Hugging Face. Se trata de un modelo de generacion de texto de arquitectura MoE (mixture of experts) que combina el modelo base thinkingmachines/Inkling-2-Mini con un ajuste posterior de nokeepai (Inkling-2-Mini-Unbound) y una cuantizacion realizada con la libreria halogen, orientada especificamente a hardware AMD Strix Halo (gfx1151) con ROCm.

La relevancia de esta ficha radica en que el modelo esta optimizado para ejecutarse en GPUs integradas de AMD con arquitectura RDNA 3.5 (Strix Halo), un nicho donde las opciones de inferencia de modelos MoE de cierto tamano son escasas. El repositorio ocupa 18,7 GB, lo que sugiere un modelo de varios miles de millones de parametros cuantizado a precision reducida. El acceso es restringido (gated), por lo que requiere aceptar condiciones en Hugging Face antes de la descarga.

No se dispone de informacion detallada sobre el numero de parametros totales, la longitud de contexto ni los idiomas soportados en la informacion proporcionada. El modelo esta etiquetado como "uncensored" y "abliterated", lo que indica que se ha aplicado una tecnica de eliminacion de rechazos en el ajuste.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | MoE (mixture of experts) |
| Parametros totales | no disponible |
| Parametros activos | no disponible |
| Longitud de contexto | no disponible |
| Tipos de cuantizacion | Cuantizacion halogen (formato propietario de la libreria halogen); precision exacta no disponible |
| Idiomas soportados | no disponible |
| Licencia | Apache 2.0 |
| Formato de pesos | Formato halogen (libreria halogen); no se especifica safetensors ni GGUF |

## Arquitectura y entrenamiento

El modelo se basa en la arquitectura MoE de Inkling-2-Mini, desarrollada por thinkingmachines. La variante Unbound procede de un ajuste realizado por nokeepai, que segun las etiquetas del repositorio incluye tecnicas de "abliteration" (eliminacion de direcciones de rechazo en el espacio de activaciones) para reducir las negativas del modelo a ciertas peticiones. Sobre esa base, johnlockejrr ha aplicado una cuantizacion con la libreria halogen, disenada para ejecutar modelos en GPUs AMD Strix Halo (gfx1151) mediante ROCm.

No se dispone de informacion sobre el numero de tokens de entrenamiento, la composicion del dataset, ni si se aplicaron tecnicas de RLHF o DPO. La etiqueta "inkling2_loop" sugiere algun tipo de mecanismo de bucle o iteracion en la arquitectura, pero no se detalla en la informacion disponible. Tampoco se especifica si el modelo emplea decodificacion especulativa u otras innovaciones tecnicas.

## Capacidades

- Generacion de texto en modo conversacional y de completado.
- Razonamiento y generacion de codigo (capacidades inferidas del pipeline text-generation y del modelo base, no confirmadas explicitamente).
- Soporte de tool calling / function calling: no disponible en la informacion proporcionada.
- Soporte de agentes y razonamiento multi-paso: no disponible.
- Capacidades multilingues: no disponible (idiomas no especificados).
- Modo "uncensored" / "abliterated": el ajuste elimina parcialmente los mecanismos de rechazo, lo que permite generar contenido que el modelo base rechazaria.
- Capacidad de vision o audio: no disponible.

## Casos de uso

- Inferencia local en equipos con AMD Strix Halo: el modelo esta cuantizado especificamente para GPUs integradas gfx1151 con ROCm, lo que permite ejecutar un MoE de varios miles de millones de parametros en un portatil o mini-PC con este hardware sin necesidad de GPU dedicada.
- Generacion de texto sin restricciones editoriales: el ajuste "uncensored" lo hace adecuado para aplicaciones de escritura creativa o investigacion donde se requiere evitar rechazos por contenido sensible, siempre con las advertencias legales correspondientes.
- Prototipado de asistentes conversacionales en entornos de desarrollo con hardware AMD: al ser un modelo de acceso gated pero con licencia Apache 2.0, puede integrarse en pipelines de prueba internos.
- Experimentacion con arquitecturas MoE en ROCm: util para investigadores que quieran evaluar el rendimiento de un MoE cuantizado con halogen en hardware AMD.
- Fine-tuning posterior sobre la base Unbound: al estar disponible en formato halogen y con licencia permisiva, puede servir como punto de partida para ajustes especificos, aunque la cuantizacion limita la calidad del reentrenamiento.
- Despliegue en entornos con restricciones de memoria: el tamano de 18,7 GB del repositorio sugiere que el modelo cabe en GPUs con 24 GB o menos, lo que facilita su uso en estaciones de trabajo modestas.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible.

## Requisitos de hardware

- VRAM estimada para inferencia: no disponible de forma exacta; el repositorio ocupa 18,7 GB, por lo que se requiere al menos esa cantidad de memoria (o cercana, segun el formato de cuantizacion) para cargar los pesos.
- GPU recomendadas: AMD Strix Halo (gfx1151) con ROCm, segun las etiquetas del repositorio. No se especifican GPUs NVIDIA.
- Cabe en consumer GPU: si, previsiblemente en GPUs con 24 GB o mas (RTX 4090, RX 7900 XTX) si el formato halogen es compatible, aunque la optimizacion declarada es para AMD Strix Halo.
- Opciones de despliegue: libreria halogen (formato propietario); no se menciona compatibilidad con vLLM, llama.cpp, Ollama ni TGI.
- Latencia y throughput estimados: no disponible.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Licencia | Disponibilidad |
|---|---|---|---|---|
| Inkling-2-Mini-Unbound-HGN | no disponible (MoE) | no disponible | Apache 2.0 | Gated en Hugging Face |
| Inkling-2-Mini (thinkingmachines) | no disponible | no disponible | no disponible | Base del modelo |
| Inkling-2-Mini-Unbound (nokeepai) | no disponible | no disponible | no disponible | Base del ajuste |
| halogen-inkling-2-mini (peonist-ai) | no disponible | no disponible | no disponible | Variante halogen previa |

No se dispone de datos suficientes para una comparativa cuantitativa con modelos de la misma categoria.

## Limitaciones y advertencias

- El ajuste "uncensored" y "abliterated" elimina parcialmente los filtros de seguridad, lo que puede generar contenido inapropiado o danino; no es recomendable para aplicaciones de cara al publico sin moderacion adicional.
- Riesgo de alucinacion: no se han publicado evaluaciones de fidelidad; al ser un modelo cuantizado, la precision puede degradarse respecto al modelo base.
- Limitaciones de contexto e idioma: no disponibles; no se especifica la ventana de contexto ni los idiomas soportados.
- Restricciones de licencia: Apache 2.0 permite uso comercial, pero el acceso es gated y requiere aceptar condiciones en Hugging Face; ademas, el modelo base puede tener condiciones adicionales no reflejadas en la informacion disponible.
- Formato halogen propietario: la inferencia requiere la libreria halogen, lo que limita la portabilidad a otros frameworks (vLLM, llama.cpp, etc.).
- Hardware especifico: la cuantizacion esta optimizada para AMD Strix Halo (gfx1151) con ROCm; el rendimiento en otras GPUs puede no estar garantizado.
- El repositorio tiene solo 263 descargas y 1 like, lo que indica una validacion comunitaria muy limitada.

## Enlaces

- Hugging Face: https://huggingface.co/johnlockejrr/Inkling-2-Mini-Unbound-HGN
- Modelo base (thinkingmachines/Inkling-2-Mini): no se proporciona URL directa en la informacion disponible.
- Ajuste Unbound (nokeepai/Inkling-2-Mini-Unbound): no se proporciona URL directa en la informacion disponible.
- Variante halogen previa (peonist-ai/halogen-inkling-2-mini): no se proporciona URL directa en la informacion disponible.
