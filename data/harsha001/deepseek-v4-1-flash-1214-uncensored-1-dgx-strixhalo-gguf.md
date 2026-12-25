# Harsha001/DeepSeek-V4.1-Flash-1214-Uncensored-1-DGX-StrixHalo-GGUF

## Resumen

DeepSeek-V4.1-Flash-1214-Uncensored-1-DGX-StrixHalo-GGUF es una cuantizacion GGUF de bajo bit del modelo DeepSeek-V4.1-Flash-1214 (desarrollado originalmente por DeepSeek) publicada por el usuario Harsha001. El trabajo no se limita a una cuantizacion convencional: aplica poda de expertos (se conservan 312 de los 384 expertos por capa), cuantizacion mixta de 1 a 2 bits para los expertos y kernels especificos de ROCmFPX para GPUs AMD, con el objetivo de ejecutar un modelo MoE de 646.558.342.704 parametros en una unica maquina Strix Halo de 128 GB de memoria unificada.

La variante tambien incorpora abliteracion (eliminacion de rechazos) y conserva la vision del modelo base, segun la model card. Su relevancia actual es practica: demuestra que un MoE de gran escala puede servirse en hardware AMD de consumo profesional con velocidades de 28 a 30 tokens por segundo, lo que abre la puerta a despliegues locales sin GPUs de datacenter.

El repositorio ocupa 446.1 GB, se distribuye bajo licencia MIT y acumula 46.526 descargas y 10 likes en el Hub. La model card reporta mejoras iterativas entre el 15 y el 23 de diciembre de 2026, pasando de 18.4 a cerca de 28.7 tokens por segundo en prosa.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer MoE (mixture of experts); 384 expertos por capa en el modelo base, 312 tras poda de expertos |
| Parametros totales | 646.558.342.704 (metadatos del Hub) |
| Parametros activos | no disponible |
| Longitud de contexto | no disponible (la model card menciona pruebas con prompts de 5.187 tokens y generaciones de 40.000 tokens, sin declarar ventana maxima) |
| Tipos de cuantizacion | GGUF en bits bajos: builds ROCMIQ_STRIX_FAST (Q4) e IQ1_S_ROCMIQ-E312 (Q5); router en F16, tabla de embeddings en Q8_0, expertos a 1-2 bits |
| Idiomas soportados | no disponible |
| Licencia | MIT |
| Formato de pesos | GGUF (shards; build Q4 de 211 GB y build Q5 de 212.2 GB) |

## Arquitectura y entrenamiento

El modelo base es DeepSeek-V4.1-Flash-1214, un transformer con arquitectura de mezcla de expertos. La cuantizacion de Harsha001 realiza poda de expertos conservando los 312 expertos mas utiles de los 384 de cada capa, y los comprime a 1-2 bits mediante cuantizacion mixta con matrices de importancia (imatrix). Las capas que todos los tokens atraviesan se cuantizan a 4 bits en el build `ROCMIQ_STRIX_FAST` y a 5 bits en el build `IQ1_S_ROCMIQ-E312`; el router se mantiene en F16 y la tabla de embeddings en Q8_0.

No se dispone de informacion sobre el dataset de entrenamiento, el numero de tokens o si el modelo base utilizo RLHF o DPO. La model card indica que la variante se ha sometido a abliteracion para eliminar rechazos. El sistema se apoya en el runtime ROCmFPX (repositorio GitHub de HV3002), con kernels de bajo bit optimizados para GPUs AMD, y la receta de cuantizacion esta publicada en el archivo `RECIPES.md` del repositorio (presets `llama-quantize` `ROCMIQ_STRIX_FAST` y `ROCMIQ_STRIX`). Existe un drafter MTP, aunque la model card desaconseja usarlo en Strix Halo porque reduce la velocidad de decodificacion (19.3 tok/s en codigo y 16.1 en prosa frente a 22.9 sin drafter).

## Capacidades

- Generacion de texto conversacional en formato de chat.
- Vision: la model card indica explicitamente que la capacidad de vision esta incluida.
- Razonamiento y generacion de codigo: la model card reporta mediciones separadas de velocidad para prosa y codigo.
- Razonamiento multi-paso y agentes: no se detalla en la informacion disponible.
- Soporte de tool calling o function calling: no disponible en la informacion proporcionada.
- Multilingue: no disponible.
- Comportamiento sin rechazos (uncensored) mediante abliteracion: segun la model card, se han eliminado los rechazos del modelo base.
- Compatibilidad con endpoints: el tag `endpoints_compatible` aparece en los metadatos del Hub.
- Modo de pensamiento (thinking): no disponible.

## Casos de uso

- Asistente local en estacion de trabajo AMD con 128 GB: el modelo se ejecuta en una unica maquina Strix Halo (por ejemplo, Minisforum MS-S1 MAX) con unos 93.5 GiB de VRAM en el build Q4, lo que permite un asistente conversacional privado sin conexion a la nube.
- Generacion de codigo asistida sin red: con 27.8 a 28.6 tok/s en codigo segun la model card, es adecuado para autocompletado y generacion de funciones en entornos con requisitos de confidencialidad.
- Analisis de documentos con vision: al conservar la capacidad de vision, puede procesar capturas, diagramas o documentos escaneados junto con texto en una misma conversacion.
- Investigacion sobre cuantizacion de bajo bit: el repositorio incluye la receta (`RECIPES.md`) y presets de `llama-quantize`, lo que sirve como caso de estudio reproducible para tecnicas de poda de expertos y cuantizacion mixta.
- Servicio de chat sin filtros para dominios sensibles: la abliteracion elimina los rechazos, lo que puede interesar en investigacion sobre seguridad, red teaming o analisis de contenido, siempre con evaluacion de riesgos por parte del operador.
- Prototipado de aplicaciones MoE en hardware de gama consumer/prosumer: permite medir temperatura, latencia y memoria en un entorno acotado antes de decidir un despliegue en cluster con `vLLM` o `TGI` sobre GPUs de datacenter.
- Punto de servicio compatible con endpoints: por el tag `endpoints_compatible`, puede integrarse como backend en un endpoint HTTP compatible con la API de chat para herramientas de desarrollo ya existentes.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible. La model card solo proporciona metricas de velocidad de inferencia y divergencia de cuantizacion:

| Metrica | Valor |
|---|---|
| Velocidad, build Q4 (`ROCMIQ_STRIX_FAST`) | 27.8 tok/s en codigo, 28.1 tok/s en prosa (blueandhack, Strix Halo 128 GB) |
| Velocidad tras prompt de 5.187 tokens | 24.4 tok/s (27.8 base; 26.1 con los ultimos kernels) |
| Velocidad, build Q5 (`IQ1_S_ROCMIQ-E312`) | 22.9 tok/s (medido el 20 de diciembre con kernels anteriores) |
| Velocidad con generaciones muy largas | alrededor de 25 tok/s de media sobre 40.000 tokens |
| Beta media | 18.4 tok/s (15 de diciembre) |
| Divergencia KL frente al modelo completo | 0.545 (Q4) y 0.530 (Q5), medido en CPU |
| Tiempo de carga | 45 segundos |

## Requisitos de hardware

- VRAM (memoria unificada) sin contexto: 93.5 GiB para el build Q4 y 94.9 GiB para el build Q5.
- GPU recomendada: AMD Strix Halo con 128 GB de memoria unificada (por ejemplo, Minisforum MS-S1 MAX); es el hardware para el que se ha disenado y validado el build.
- GPUs de datacenter (A100, H100) o RTX 4090: no se reportan pruebas en la informacion disponible; los 93.5 GiB sin contexto descartan una unica RTX 4090 (24 GB) y las variantes de 80 GB de A100/H100, por lo que requeririan multiproceso o un modelo base mas pequeno.
- Motores de despliegue: el modelo esta pensado para ROCmFPX sobre `llama.cpp` (formato GGUF), con flags `-lm dio -lzm on` (no usar `-lm mmap`, que puede provocar un fallo del driver).
- Rendimiento estimado: 28 a 30 tok/s en generacion; 27.8 tok/s en codigo y 28.1 en prosa; latencia dependiente del driver (Vulkan RADV o ROCm), del sistema operativo y de la longitud del prompt; no se han medido todavia Windows ni ROCm con este archivo.
- Recomendacion de optimizacion: no usar el drafter MTP en Strix Halo (reduce la velocidad), y reconstruir ROCmFPX desde `main` (commit `8d665d579` o posterior) para obtener los kernels mejorados.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Licencia | Hardware objetivo | Rendimiento reportado |
|---|---|---|---|---|---|
| DeepSeek-V4.1-Flash-1214-Uncensored-1-DGX-StrixHalo-GGUF | 646.558.342.704 (MoE, poda a 312/384 expertos por capa) | no disponible | MIT | Strix Halo 128 GB | 28-30 tok/s |
| DeepSeek-V4.1-Flash-1214 (base, deepseek-ai) | tamano no disponible en la informacion | no disponible | no disponible | GPUs de datacenter | no disponible |
| Build anterior Q5 de Harsha001 (`IQ1_S_ROCMIQ-E312`) | mismo modelo base, cuantizacion de 5 bits | no disponible | MIT | Strix Halo 128 GB | 22.9 tok/s |

La informacion proporcionada no incluye otros modelos comparables dentro de la misma categoria (MoE abliterado de bajo bit para hardware AMD), por lo que la comparativa se limita a variantes del mismo modelo.

## Limitaciones y advertencias

- La abliteracion elimina los rechazos, lo que incrementa el riesgo de generar contenido inapropiado o peligroso; cualquier despliegue en produccion requiere filtros adicionales y politicas de uso.
- La cuantizacion de 1 a 2 bits introduce divergencia respecto al modelo completo (KL de 0.545 en Q4 y 0.530 en Q5 medidos en CPU); las respuestas pueden degradarse en tareas de precision fina.
- El build Q4 diverge ligeramente mas que Q5; conviene validar calidad en la tarea concreta antes de elegir.
- No hay benchmarks publicados de MMLU, HumanEval o GSM8K, ni evaluaciones de alucinacion o sesgo.
- No hay informacion sobre idiomas soportados ni sobre la calidad en castellano.
- La velocidad depende fuertemente del driver, del sistema operativo y de la longitud del prompt; no se ha medido en Windows ni en ROCm con este archivo.
- El drafter MTP degrada el rendimiento en Strix Halo; no usarlo.
- El uso de `-lm mmap` puede provocar cuelgues del driver; usar `-lm dio -lzm on`.
- Los archivos han cambiado en varias ocasiones; el autor recomienda descargar de nuevo el shard 1 si se descargo antes del 22 de diciembre de 2026 y actualizar antes del 20 de diciembre.
- La licencia MIT cubre los pesos publicados, pero la base DeepSeek puede tener condiciones propias de uso derivadas del modelo original; verificar los terminos de DeepSeek antes de uso comercial.
- El modelo base es de 646.558.342.704 parametros; el despliegue en hardware distinto de Strix Halo no esta validado.

## Enlaces

- Repositorio en Hugging Face: https://huggingface.co/Harsha001/DeepSeek-V4.1-Flash-1214-Uncensored-1-DGX-StrixHalo-GGUF
- Repositorio del runtime ROCmFPX: https://github.com/HV3002/ROCmFPX
- Receta de cuantizacion (RECIPES.md): https://github.com/HV3002/ROCmFPX/blob/main/tools/strix-bed/RECIPES.md
- Discusion con mediciones de rendimiento: https://huggingface.co/Harsha001/DeepSeek-V4.1-Flash-1214-Uncensored-ROCmFPX-StrixHalo-GGUF/discussions/2
- Discusion adicional de usuario: https://huggingface.co/Harsha001/DeepSeek-V4.1-Flash-1214-Uncensored-ROCmFPX-StrixHalo-GGUF/discussions/3
- Referencias citadas en los tags: `arxiv:2604.18556` y `arxiv:2605.00649` (no se proporciona enlace directo en la informacion disponible)
- Modelo base: deepseek-ai/DeepSeek-V4.1-Flash-1214 (no se proporciona URL directa en la informacion disponible)
