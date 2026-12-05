# 1bit-MONSTER/Zamba2-1.2B-instruct-GGUF

## Resumen

Zamba2-1.2B-instruct-GGUF es una conversión al formato GGUF del modelo Zyphra/Zamba2-1.2B-instruct, publicada por el usuario 1bit-MONSTER para su uso con el motor de inferencia 1bit (que enruta GGUF a través de llama.cpp). El modelo base, desarrollado por Zyphra, es un híbrido Mamba2/atención de 1.727.324.800 parámetros totales, orientado a conversación y ajustado para instrucciones. Esta conversión no modifica los pesos más allá de la cuantización a Q8_0 y la adaptación al formato GGUF.

La relevancia de esta ficha reside en dos aspectos. Por un lado, Zamba2 emplea un bloque híbrido que combina capas de espacio de estados (Mamba2) con capas de atención, lo que reduce el coste de memoria de la caché KV frente a un transformer puro de tamaño comparable. Por otro, la model card documenta una corrección específica del kernel Vulkan `SSM_SCAN` para `d_state = 64`, que según las mediciones del autor elevó el rendimiento de decodificación de 4,3 a 45 tok/s en el checkpoint de 2.7B y de 2,1 a 17 tok/s en el de 7B sobre el mismo hardware.

El repositorio ocupa 1,8 GB y contiene un único fichero `Zamba2-1.2B-instruct-Q8_0.gguf`. La licencia es Apache 2.0, heredada del modelo base. Es importante señalar que la model card advierte de que, en la versión 1bit OS v2026.49-rc1, la ruta de GPU HRX no puede servir esta arquitectura (devuelve error de cómputo por un nodo de copia de estado no soportado), aunque `llama-bench` sigue funcionando.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Híbrida Mamba2/atención (Zamba2) |
| Parametros totales | 1.727.324.800 |
| Parametros activos | no disponible (no es MoE) |
| Longitud de contexto | no disponible |
| Tipos de cuantizacion | Q8_0 (único fichero publicado) |
| Idiomas soportados | no disponible |
| Licencia | Apache 2.0 |
| Formato de pesos | GGUF |

## Arquitectura y entrenamiento

El modelo base Zamba2-1.2B-instruct es un híbrido que intercala capas Mamba2 (modelos de espacio de estados) con capas de atención. La model card de esta conversión identifica explícitamente la arquitectura como "Mamba2/attention hybrid" y etiqueta el repositorio con `mamba`. El soporte de la arquitectura Zamba2 en llama.cpp se incorporó desde el upstream `ggml-org#21412`, según indica el autor de la conversión.

No se dispone de información sobre el número de tokens de entrenamiento, la composición del dataset, ni si el ajuste de instrucciones empleó RLHF, DPO u otra técnica de alineación. Tampoco se detalla el mecanismo de atención (por ejemplo, tamaño de cabeza, número de cabezas KV o uso de atención lineal) ni la configuración exacta de las capas Mamba2 (`d_state`, `d_conv`, expansión). El único detalle técnico concreto documentado es que el kernel Vulkan `SSM_SCAN` de Zamba2 no manejaba correctamente `d_state = 64`, lo que limitaba gravemente la velocidad de decodificación en toda la familia y fue corregido por el equipo del motor 1bit.

## Capacidades

- Generación de texto conversacional: el sufijo `instruct` y la etiqueta `conversational` indican ajuste para diálogo con instrucciones.
- Modelo de espacio de estados híbrido: el uso de capas Mamba2 reduce el coste de la caché de estados frente a un transformer de atención completa del mismo tamaño.
- Inferencia en CPU/GPU mediante llama.cpp y el motor 1bit (ruta GGUF).
- Compatibilidad declarada con endpoints (`endpoints_compatible` en las etiquetas del repositorio).
- Tool calling / function calling: no disponible en la información proporcionada.
- Soporte de agentes y razonamiento multi-paso: no disponible en la información proporcionada.
- Capacidades multilingües: no disponibles en la información proporcionada.
- Modo thinking, visión o audio: no disponible en la información proporcionada.

## Casos de uso

- Despliegue en entornos con recursos limitados: con 1,73 mil millones de parámetros y un fichero Q8_0 de aproximadamente 1,8 GB, el modelo puede ejecutarse en equipos de consumo y en servidores modestos, lo que lo hace adecuado para prototipos y pruebas locales de asistentes conversacionales.
- Experimentación con arquitecturas híbridas SSM/atención: investigadores que quieran evaluar el comportamiento de Mamba2 frente a transformers puros pueden usar este checkpoint como referencia de 1.2B con licencia permisiva.
- Generación de texto en pipelines por lotes: la velocidad de prefill medida (pp512 de 3302 tok/s en Strix Halo con Vulkan) permite procesar prompts largos de forma eficiente en tareas de resumen o clasificación por lotes.
- Chat de baja latencia en hardware integrado: la decodificación de 83,4 tok/s (tg128, Q8_0, Strix Halo/Vulkan) es suficiente para interacción conversacional fluida en un iGPU de gama alta.
- Base para ajuste fino posterior: al ser Apache 2.0 y de tamaño reducido, sirve como punto de partida para fine-tuning específico de dominio antes de cuantizar de nuevo a GGUF.
- Evaluación comparativa de motores de inferencia: útil para medir el rendimiento de llama.cpp, el motor 1bit u otras implementaciones sobre arquitecturas no transformer, dado que la model card documenta métricas reproducibles con `llama-bench`.
- Integración en aplicaciones de escritorio o edge: el tamaño del fichero y la licencia permisiva facilitan su empaquetado en aplicaciones locales sin dependencia de la nube.

## Benchmarks y rendimiento

La model card solo publica métricas de rendimiento de inferencia (no benchmarks de calidad como MMLU, HumanEval o GSM8K). Se reproducen a continuación:

| Metrica | Valor | Condiciones |
|---|---|---|
| pp512 | 3302 tok/s | Strix Halo, Vulkan, Q8_0, este checkpoint |
| tg128 | 83,4 tok/s | Strix Halo, Vulkan, Q8_0, este checkpoint |
| Decodificación antes del fix (2.7B) | 4,3 tok/s | Mismo hardware, kernel Vulkan sin corregir |
| Decodificación después del fix (2.7B) | 45 tok/s | Mismo hardware, kernel Vulkan corregido |
| Decodificación antes del fix (7B) | 2,1 tok/s | Mismo hardware, kernel Vulkan sin corregir |
| Decodificación después del fix (7B) | 17 tok/s | Mismo hardware, kernel Vulkan corregido |

Advertencia del autor: las cifras de pp512 y tg128 se midieron en 2026-09 con el backend Vulkan del motor, que desde entonces ha sido eliminado; el motor ahora ejecuta este fichero por la ruta HRX GPU y las cifras de HRX están pendientes de remedición. No se han publicado resultados de benchmarks de calidad (MMLU, HumanEval, GSM8K, etc.) en la información disponible.

## Requisitos de hardware

- VRAM estimada: el fichero Q8_0 ocupa aproximadamente 1,8 GB, por lo que la inferencia requiere del orden de 2 GB de memoria para pesos, más la memoria de la caché de estados Mamba2 y del contexto (no cuantificada en la información disponible).
- GPU recomendadas: no disponible en la información proporcionada; el autor solo documenta mediciones en Strix Halo (iGPU AMD) con Vulkan.
- GPU de consumo: por tamaño, cabe en cualquier GPU con 4 GB o más de VRAM; no se han publicado pruebas específicas en RTX 4090, RTX 3060 u otras.
- Despliegue: motor 1bit (`1bit serve -m Zamba2-1.2B-instruct-Q8_0.gguf --device hrx`) y llama.cpp (soporte Zamba2 incorporado desde `ggml-org#21412`). No se confirma compatibilidad con vLLM, Ollama o TGI en la información disponible.
- Latencia y throughput: pp512 de 3302 tok/s y tg128 de 83,4 tok/s en Strix Halo con Vulkan y Q8_0 (medición de 2026-09, backend posteriormente retirado). En la ruta HRX de 1bit OS v2026.49-rc1 la arquitectura no se sirve correctamente (error de cómputo), aunque `llama-bench` sigue funcionando.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Licencia | Formato | Notas |
|---|---|---|---|---|---|
| Zamba2-1.2B-instruct-GGUF (este) | 1,73B | no disponible | Apache 2.0 | GGUF Q8_0 | Híbrido Mamba2/atención; conversión de terceros |
| Zyphra/Zamba2-1.2B-instruct | 1,73B | no disponible | Apache 2.0 | safetensors | Modelo base original; pesos completos |
| Zamba2-2.7B-instruct | no disponible | no disponible | Apache 2.0 | no disponible | Misma familia; el autor reporta 45 tok/s tras el fix Vulkan |
| Zamba2-7B-instruct | no disponible | no disponible | Apache 2.0 | no disponible | Misma familia; el autor reporta 17 tok/s tras el fix Vulkan |

No se dispone de datos de benchmarks de calidad que permitan comparar el rendimiento de Zamba2-1.2B-instruct con alternativas transformer de tamaño similar (por ejemplo, Qwen2.5-1.5B o Llama-3.2-1B); por tanto, la comparación se limita a parámetros, licencia y disponibilidad.

## Limitaciones y advertencias

- Estado de soporte del motor: en 1bit OS v2026.49-rc1 la GPU HRX no puede servir esta arquitectura; toda petición devuelve "Compute error" por un nodo de copia de estado no soportado (incidencia engine#3491). El fix para esa clase de nodo (llama.cpp#510) está en el motor posterior a rc1, pero no se ha revalidado con Zamba2.
- Métricas obsoletas: las cifras de rendimiento publicadas se obtuvieron con el backend Vulkan, ya eliminado del motor; las mediciones en HRX están pendientes.
- Sesgos conocidos: no documentados en la información disponible.
- Riesgo de alucinación: no cuantificado; al ser un modelo de 1,2B ajustado para instrucciones, cabe esperar una tasa de alucinación superior a la de modelos de mayor tamaño, aunque no hay datos que lo confirmen.
- Contexto e idiomas: la longitud de contexto y los idiomas soportados no se especifican, lo que impide garantizar su comportamiento en contextos largos o en castellano.
- Cuantización única: solo se publica Q8_0; no hay variantes Q4_K_M, Q5_K_M ni otras que reduzcan aún más el uso de memoria.
- Licencia: Apache 2.0 permite uso comercial y modificación, siempre que se conserve el aviso de atribución al modelo base Zyphra.
- Conversión de terceros: el repositorio pertenece a 1bit-MONSTER, no a Zyphra; la calidad de la conversión GGUF depende del autor y no está avalada por el desarrollador original.
- Para producción: conviene validar la ruta de inferencia elegida (llama.cpp frente al motor 1bit) y verificar el comportamiento en la tarea concreta antes de desplegar, dado el estado inestable del soporte HRX.

## Enlaces

- Repositorio Hugging Face de esta conversión: https://huggingface.co/1bit-MONSTER/Zamba2-1.2B-instruct-GGUF
- Modelo base: https://huggingface.co/Zyphra/Zamba2-1.2B-instruct
- Motor 1bit: https://github.com/1bit-MONSTER/engine
- Incidencia de error de cómputo en HRX: https://github.com/1bit-MONSTER/engine/issues/3491
- Pull request del fix de nodo de copia de estado: https://github.com/1bit-MONSTER/llama.cpp/pull/510
- Soporte upstream de Zamba2 en llama.cpp: `ggml-org#21412` (referencia citada en la model card, sin URL directa en la información disponible)
- Familias de modelos del autor: https://huggingface.co/1bit-MONSTER#families
- Punto de entrada del autor: https://huggingface.co/1bit-MONSTER#start-here
