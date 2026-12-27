# hwanchang00/Qwen3.5-27B-1225-BuildPair-Accepted-3ep

## Resumen

Qwen3.5-27B-1225-BuildPair-Accepted-3ep es un ajuste fino completo (SFT a tres epocas) del modelo multimodal Qwen/Qwen3.5-27B, publicado por el usuario hwanchang00. Forma parte de una ablación de Mini-SWE-Agent: concretamente, la condicion "Accepted environment with skills" con pares de tareas validos en ambas condiciones. El ajuste actualiza todas las capas del decodificador de texto y la cabeza de salida, mientras que los pesos de vision y de prediccion multi-token quedan intactos respecto al modelo base.

El modelo tiene 27.781.427.952 parametros (unos 27,8 mil millones) en precision completa y un tamaño de repositorio de 98,9 GB en formato safetensors, compatible con la libreria transformers y la clase `AutoModelForImageTextToText`. El entrenamiento empleo 693 trayectorias por epoca (3 epocas, 132 pasos de optimizador en total) con una ventana de contexto maxima de 262.144 tokens nativos, sobre 8 GPU H200 con paralelismo tensorial de 4 y paralelismo de contexto de 2.

Es relevante ahora porque documenta de forma reproducible una continuacion de SFT sobre un modelo multimodal de ~27,8B con contexto de 256K, incluyendo archivo sin perdida del checkpoint de dos epocas y hashes SHA256, lo que facilita la comparacion controlada entre condiciones del experimento y el estudio de transferencia en tareas de agente (tool calls y razonamiento).

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer multimodal (decodificador de texto + torre de vision) con prediccion multi-token, no MoE; detalles completos de capas no disponibles |
| Parametros totales | 27.781.427.952 (~27,8B) |
| Parametros activos | no disponible (no es MoE) |
| Longitud de contexto | 262.144 tokens (maximo nativo del tokenizer y plantilla de chat) |
| Tipos de cuantizacion | no disponible en la model card (pesos en BF16/FP32 master durante entrenamiento; inferencia compatible con cuantizacion estandar de transformers, sin configuraciones publicadas) |
| Idiomas soportados | no disponible |
| Licencia | apache-2.0 |
| Formato de pesos | safetensors (libreria transformers, clase AutoModelForImageTextToText) |

## Arquitectura y entrenamiento

El modelo parte de Qwen/Qwen3.5-27B (commit 81a287ca484a5e71148f5beb7f367bb5286d70f9) y aplica SFT completo sobre todas las capas del decodificador de texto y la cabeza de salida; los pesos de la torre de vision y de la cabeza de prediccion multi-token no se modifican. La predicacion es image-text-to-text con pipeline text-generation, lo que indica un modelo multimodal capaz de aceptar imagenes y texto.

Los datos de entrenamiento son 693 trayectorias por epoca provenientes del fichero `accepted_with_skill.jsonl.zst` del dataset privado `hwanchang00/data_ablation_1225`, con un total de 79.707.264 tokens de entrada y 47.939.573 tokens de perdida del asistente por epoca. Cada par mantiene las tareas validas en ambas condiciones tras el filtrado y no se truncaron trayectorias. La perdida se calcula unicamente sobre tokens de razonamiento del asistente, contenido, llamadas a herramientas y fin de turno.

El proceso se dividio en dos fases: un primer SFT de dos epocas (88 actualizaciones iniciales) y una continuacion de una epoca adicional (44 actualizaciones) que restaura estado del optimizador, pesos maestros FP32, momentos de Adam, posicion de muestra y estado RNG. La tasa de aprendizaje inicial fue 1e-5 con calentamiento lineal del 3% (3 pasos) y decaimiento coseno hasta 0; en la continuacion se partio de 2,64301632e-06 con decaimiento coseno sin nuevo calentamiento, sobre una curva total de 132 pasos y 4 pasos de calentamiento. El optimizador fue Distributed Fused AdamW (betas 0,9 y 0,999, epsilon 1e-8, weight decay 0, clipping de gradiente 1,0), con lote global de 16 trayectorias, microbatch 1 y empaquetado THD en linea. Precision BF16 mixta con pesos maestros, gradientes y estados de Adam en FP32, recomputacion completa de activaciones, semilla 1234, rebarajada en cada epoca.

## Capacidades

- Generacion de texto conversacional en un contexto muy largo (hasta 262.144 tokens), incluyendo turnos multiples.
- Razonamiento y cadena de pensamiento: el entrenamiento supervisa explicitamente los tokens de razonamiento del asistente.
- Llamada a herramientas (tool calls): los tokens de llamadas a herramientas forman parte de la perdida, orientado a tareas de agente tipo Mini-SWE-Agent.
- Procesamiento de imagenes y texto (image-text-to-text), aunque la torre de vision no fue entrenada en este SFT.
- Prediccion multi-token heredada del modelo base, no modificada durante el ajuste.
- Resolucion de tareas de agente en multiples pasos con interaccion con entorno (entrenado sobre trayectorias de entorno aceptado).
- Capacidades multilingues: no disponibles en la informacion proporcionada.

## Casos de uso

- Agentes de resolucion de incidencias de software: el modelo se entrenamiento especificamente sobre trayectorias de Mini-SWE-Agent con llamadas a herramientas, por lo que encaja en bucles de agente que inspeccionan repositorios, ejecutan comandos y editan ficheros para cerrar tareas.
- Automatizacion de tareas de mantenimiento de codigo en pipelines internos: gracias a la ventana de 262.144 tokens puede ingerir ficheros grandes o historiales completos y emitir tool calls de lectura/escritura en un solo contexto.
- Comparativa controlada de condiciones de entrenamiento: al ser el checkpoint de tres epocas de un par experimental (con el de dos epocas archivado sin perdida), sirve para medir el efecto de una epoca adicional sobre el rendimiento en tareas de agente.
- Asistentes con historial largo de conversacion: el contexto de 256K permite mantener sesiones extensas o documentos de referencia largos sin resumir, util en soporte tecnico especializado.
- Analisis multimodal de documentacion tecnica: al conservar la torre de vision original, puede recibir capturas de pantalla o diagramas junto a texto en tareas de diagnostico (aunque sin garantias de calidad en vision tras el SFT textual).
- Investigacion sobre perdida selectiva por tipo de token: el modelo documenta el enmascarado de la perdida solo a tokens de razonamiento, contenido, tool calls y fin de turno, util como referencia metodologica para replicar esquemas de SFT sobre trayectorias.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible.

## Requisitos de hardware

- VRAM estimada en BF16 (16 bits): aproximadamente 55,6 GB solo para pesos (27,78B x 2 bytes), mas activaciones y KV cache; en la practica, un nodo de 80 GB o dos GPU de 80 GB son el minimo razonable con paralelismo.
- Cuantizacion de 8 bits: ~28 GB de pesos, factible en una A100/H100 de 80 GB con margen para contexto moderado.
- Cuantizacion de 4 bits: ~14 GB de pesos, posible en RTX 4090 (24 GB) o GPU consumer similares para contextos cortos o moderados; para la ventana completa de 262.144 tokens el coste de KV cache hace inviable una consumer de 24 GB en BF16.
- GPU recomendadas: H200 (entrenamiento documentado con 8 unidades, TP 4, CP 2, recomputacion completa) para ajuste fino; H100 80 GB o A100 80 GB para inferencia en BF16; multi-GPU con `device_map="auto"` para despliegue.
- Opciones de despliegue: la model card muestra carga estandar con `transformers` (`AutoModelForImageTextToText` y `AutoProcessor`); el tag `endpoints_compatible` indica compatibilidad con endpoints de inferencia de Hugging Face. No se documentan configuraciones para vLLM, llama.cpp, Ollama o TGI.
- Latencia y throughput: no disponibles en la informacion proporcionada.
- Descarga: el repo ocupa 98,9 GB; se puede descargar solo el modelo de tres epocas excluyendo `archive/*` (`hf download ... --exclude 'archive/*'`) y el checkpoint de dos epocas se reconstruye desde `archive/Qwen3.5-27B-1225-BuildPair-Accepted-2ep.tar.zst` con verificacion SHA256.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Vision | Licencia | Notas |
|---|---|---|---|---|---|
| Qwen3.5-27B (base) | ~27,8B | no disponible (heredado, hasta 262.144 en el ajuste) | Si | apache-2.0 | Modelo de partida sin SFT de agente |
| Qwen3.5-27B-1225-BuildPair-Accepted-2ep | ~27,8B | 262.144 | Si | apache-2.0 | Checkpoint de dos epocas archivado en el mismo repo; comparacion directa de una epoca adicional |
| Qwen3.5-27B-1225-BuildPair-Accepted-3ep (este) | 27.781.427.952 | 262.144 | Si (torre sin cambios) | apache-2.0 | Tres epocas, 132 pasos de optimizador |

No se dispone en la informacion proporcionada de modelos adicionales comparables con datos verificados de benchmark; la unica comparativa solida es frente al modelo base y al checkpoint de dos epocas de la misma ablacion.

## Limitaciones y advertencias

- Es un modelo de investigacion derivado de una ablacion pequena (693 trayectorias por epoca); puede sobreajustar al dominio y formato de Mini-SWE-Agent y degradar capacidades generales no cubiertas por los datos de SFT.
- La perdida se calcula solo sobre tokens del asistente y no se documenta mezcla con datos generales; existe riesgo de deriva en tareas fuera del dominio del conjunto de trayectorias.
- La torre de vision no se actualiza: las capacidades de imagen heredadas pueden verse desalineadas respecto al decodificador tras el SFT.
- Riesgo de alucinacion en tool calls y en razonamientos largos: no se publican tasas de exito ni evaluaciones de fiabilidad.
- Idiomas soportados no documentados; no hay garantia de rendimiento multilingue.
- Contexto maximo declarado de 262.144 tokens, pero no se publica el coste de memoria ni el rendimiento real a longitudes extremas.
- Licencia apache-2.0 permite uso comercial, pero debe respetarse la licencia y condiciones del modelo base Qwen3.5-27B y del dataset utilizado (dataset marcado como privado), que no se detallan en la model card.
- Modelo sin descargas ni likes en el momento de la consulta y sin benchmarks publicados: debe considerarse experimental y verificar su comportamiento antes de uso en produccion.
- El checkout de tres epocas se continua desde el de dos epocas con una tasa de aprendizaje ya decaida; el resultado no es equivalente a reentrenar tres epocas desde cero con el mismo calendario.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/hwanchang00/Qwen3.5-27B-1225-BuildPair-Accepted-3ep
- Modelo base: https://huggingface.co/Qwen/Qwen3.5-27B/tree/81a287ca484a5e71148f5beb7f367bb5286d70f9
- Checkpoint de dos epocas: https://huggingface.co/hwanchang00/Qwen3.5-27B-1225-BuildPair-Accepted-2ep
- Archivo sin perdida del checkpoint de dos epocas: https://huggingface.co/hwanchang00/Qwen3.5-27B-1225-BuildPair-Accepted-3ep/resolve/main/archive/Qwen3.5-27B-1225-BuildPair-Accepted-2ep.tar.zst
- Manifest de hashes: https://huggingface.co/hwanchang00/Qwen3.5-27B-1225-BuildPair-Accepted-3ep/blob/main/archive/manifest.json
- Dataset de trayectorias: https://huggingface.co/datasets/hwanchang00/data_ablation_1225/blob/f7421f5426412c68e1d0bcf2f3f279b1d6e0a7a1/build_stage/trajectories/accepted_with_skill.jsonl.zst
