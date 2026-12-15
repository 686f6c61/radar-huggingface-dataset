# kingjones777/Inkling-2-Mini-ROCmFP4-GGUF

## Resumen

Inkling-2-Mini-ROCmFP4-GGUF es una cuantización en formato GGUF del modelo thinkingmachines/Inkling-2-Mini, publicada por el usuario kingjones777. El modelo base es un mixture-of-experts (MoE) con capacidades de visión, de 26.070.385.152 parámetros totales (aproximadamente 26,4B) y unos 3,4B parámetros activos, según indica la model card del repositorio. La cuantización emplea un tipo de tensor propietario denominado ROCmFP4 (A4H8X), diseñado específicamente para el motor Super Roc sobre hardware AMD Strix Halo (Ryzen AI Max+ 395, Radeon 8060S, gfx1151).

El paquete tiene como objetivo ofrecer una inferencia rápida en GPUs integradas de AMD con memoria unificada. El archivo principal, `Inkling-2-Mini-Q4_0-ROCmFP4-A4H8X.gguf`, ocupa 15,26 GB. La model card reporta velocidades de generación de 46,8 a 63,6 tok/s y de procesamiento de prompt de hasta 2.016,9 tok/s en la configuración medida, con soporte de decodificación especulativa mediante los drafters DSpark y DFlash2, así como entrada de imagen mediante un proyector multimodal externo.

La relevancia de esta ficha radica en que documenta una cuantización de baja precisión (4 bits en pesos, 8 bits en activaciones) orientada a un motor concreto y no estándar, lo que implica restricciones importantes de portabilidad que conviene conocer antes de desplegarla.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Mixture-of-experts con bucle (looped MoE) y visión, según la model card del repositorio |
| Parametros totales | 26.070.385.152 (aproximadamente 26,4B) |
| Parametros activos | Aproximadamente 3,4B |
| Longitud de contexto | Hasta 65.536 tokens en la configuración de ejemplo de la model card (se usan también 32.768 y 38.543 en las mediciones) |
| Tipos de cuantizacion | ROCmFP4 (A4H8X) para expertos y proyecciones de atención; Q8_0 para embeddings, cabeza de salida y proyecciones pequeñas; F32 para controladores de bucle, router y normas |
| Idiomas soportados | No disponible |
| Licencia | Apache 2.0 |
| Formato de pesos | GGUF (archivo único de 15,26 GB, sha256 `a0e30fb56ca742a32413832316c53497676018ff4cd9e6463f365d4c0fee66e4`) |

## Arquitectura y entrenamiento

El modelo base es un mixture-of-experts con arquitectura de bucle (looped MoE) y soporte de visión, con aproximadamente 26,4B parámetros totales y unos 3,4B activos por token. La model card del repositorio no detalla la composición del dataset de entrenamiento, el número de tokens vistos ni si se aplicaron técnicas de RLHF o DPO. Tampoco se describen innovaciones de entrenamiento específicas.

La cuantización emplea una mezcla de precisión: los expertos y las proyecciones de atención se almacenan en ROCmFP4 (4 bits con activaciones de 8 bits, variante A4H8X), las proyecciones de gate y output en la variante rápida, los embeddings y la cabeza de salida en Q8_0, y los controladores de bucle, router y normas en F32. Este esquema busca preservar la precisión en los componentes críticos del enrutamiento y el control de bucle mientras reduce el tamaño de los tensores más voluminosos. La model card menciona también un modo de razonamiento configurable mediante `chat-template-kwargs` con el parámetro `reasoning_strength`, que en las mediciones se fija a `"none"`.

## Capacidades

- Generación de texto conversacional y de propósito general.
- Razonamiento con modo de pensamiento configurable (`reasoning_strength`), aunque en las mediciones reportadas se desactiva.
- Procesamiento de imagen mediante el proyector multimodal `mmproj-F16.gguf` (pipeline image-text-to-text).
- Decodificación especulativa con dos drafters distintos: DSpark y DFlash2.
- Soporte de tool calling y function calling: no disponible en la información proporcionada.
- Soporte de agentes y razonamiento multi-paso: no disponible en la información proporcionada.
- Capacidades multilingües: no disponible en la información proporcionada.

## Casos de uso

- Inferencia local en equipos AMD Strix Halo: el modelo está optimizado para Ryzen AI Max+ 395 con 128 GB de memoria unificada, donde el archivo de 15,26 GB cabe holgadamente y permite servir un MoE de 26,4B con contexto de 65.536 tokens en una GPU integrada.
- Atención al cliente automatizada: la ventana de contexto de 65.536 tokens permite mantener conversaciones multi-turno con historial extenso, y las velocidades de generación de 46 a 63 tok/s son suficientes para respuestas interactivas en tiempo real.
- Resumen y análisis de documentos largos: las mediciones con prompts de 9.670 a 9.699 tokens y de 38.543 tokens muestran un rendimiento estable (1.804,7 tok/s de procesamiento de prompt con 38.543 tokens), lo que lo hace adecuado para resumir documentos extensos.
- Asistentes con entrada de imagen: mediante el proyector `mmproj-F16.gguf` se puede procesar imagen junto con texto, útil para tareas de descripción, OCR o análisis visual en local.
- Generación de código en entornos locales: la model card incluye una petición de código entre las pruebas de evaluación, lo que indica que el modelo está pensado para este tipo de tareas, aunque sin métricas específicas de calidad de código.
- Prototipado de agentes con decodificación especulativa: los drafters DSpark y DFlash2 permiten acelerar respuestas greedy (temperatura 0) sin alterar la salida, lo que resulta útil en pipelines deterministas de CI/CD o en entornos de evaluación reproducible.
- Despliegue de un servidor compatible con la API de OpenAI: el comando `superroc serve llm` expone el modelo con `--served-model-name` y plantilla de chat, lo que facilita la integración con clientes existentes.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks de calidad (MMLU, HumanEval, GSM8K, etc.) en la información disponible. La model card solo reporta mediciones de velocidad de inferencia en hardware AMD Strix Halo (Ryzen AI Max+ 395, Radeon 8060S, gfx1151, 128 GB, ROCm 7.2.4), con una petición a la vez, temperatura 0 y caché de prompt fría:

| Configuración | Sin drafter | DSpark | DFlash2 |
|---|---:|---:|---:|
| Nueve prompts cortos (25-32 tokens, hasta 512 generados), release 0.22.5 | 46,8 tok/s | 56,0 tok/s | 62,7 tok/s |
| Nueve prompts cortos, release 0.22.7 | 46,8 tok/s | 56,4 tok/s | 63,6 tok/s |
| Tres peticiones de 2.153-2.182 tokens, 256 generados, release 0.22.5 | 43,8 tok/s | 51,2 tok/s | 52,2 tok/s |
| Tres peticiones de 9.670-9.699 tokens, 256 generados, release 0.22.5 | 41,8 tok/s | 47,3 tok/s | 48,2 tok/s |

Procesamiento de prompt con el drafter DSpark cargado (media de 2 ejecuciones):

| Tokens de prompt | Release 0.22.5 | Release 0.22.4 | Release 0.22.7 |
|---:|---:|---:|---:|
| 2.166 | 1.878,5 tok/s | 1.701,7 tok/s | 1.997,4 tok/s |
| 9.683 | 1.863,6 tok/s | 1.689,0 tok/s | 2.016,9 tok/s |
| 38.543 | 1.638,5 tok/s | 1.472,8 tok/s | 1.804,7 tok/s |

## Requisitos de hardware

- VRAM estimada: el archivo GGUF ocupa 15,26 GB, por lo que se necesita al menos esa cantidad de memoria más el espacio del contexto y del proyector de visión (639 MB adicionales si se usa imagen). En Strix Halo la memoria es unificada (128 GB en la configuración medida), por lo que el modelo cabe sin problemas.
- GPU recomendadas: AMD Ryzen AI Max+ 395 con Radeon 8060S (gfx1151) es el hardware objetivo y el único con mediciones publicadas. No hay datos para otras GPUs.
- Cabe en GPU de consumo: sí, en el sentido de que 15,26 GB cabe en GPUs de consumo con 16 GB o más de VRAM, pero el formato ROCmFP4 solo es compatible con el motor Super Roc y está orientado a AMD Strix Halo; no se ha verificado su funcionamiento en otras GPUs.
- Opciones de despliegue: exclusivamente Super Roc (release 0.22.7 o posterior). La model card indica explícitamente que el archivo no carga en otros motores. Se requiere el drafter DFlash2 o DSpark y el proyector `mmproj-F16.gguf` para visión, ambos de repositorios externos.
- Latencia y throughput: 46,8-63,6 tok/s de generación y 1.804,7-2.016,9 tok/s de procesamiento de prompt en la configuración medida (una petición a la vez, temperatura 0).

## Comparativa con modelos similares

No se dispone de datos de benchmarks de calidad ni de especificaciones de modelos comparables en la información proporcionada. La única comparación posible es con el modelo base sin cuantizar (thinkingmachines/Inkling-2-Mini), del que no se detallan parámetros, contexto ni licencia en la información disponible.

| Modelo | Parámetros | Contexto | Licencia | Disponibilidad |
|---|---|---|---|---|
| Inkling-2-Mini-ROCmFP4-GGUF | 26,4B totales, ~3,4B activos | Hasta 65.536 tokens (configuración de ejemplo) | Apache 2.0 | Hugging Face, requiere Super Roc |
| thinkingmachines/Inkling-2-Mini | No disponible | No disponible | No disponible | Hugging Face (modelo base) |

## Limitaciones y advertencias

- Portabilidad muy restringida: el archivo usa el tipo de tensor ROCmFP4, que solo funciona con el motor Super Roc y no carga en llama.cpp, vLLM, Ollama ni otros motores. Esto limita enormemente su uso fuera de AMD Strix Halo.
- Requiere release 0.22.7 o posterior de Super Roc: las versiones anteriores a 0.22.6 podían calcular mal parte de un prompt si otro programa usaba la GPU al mismo tiempo.
- `--prompt-lookup` no está soportado para este modelo (el motor devuelve el error `inkling2_loop does not support --prompt-lookup yet`).
- La decodificación especulativa solo funciona con peticiones greedy (temperatura 0); las peticiones con muestreo se ejecutan sin drafting.
- La receta `tuned` cambió el redondeo en el pase de prompt en la release 0.22.5, por lo que las respuestas pueden diferir respecto a 0.22.4 (ratio de perplejidad de 0,9997 y 1,0004 en dos textos de 4K).
- No hay información sobre sesgos, riesgo de alucinación, idiomas soportados ni calidad en tareas concretas; la model card no incluye benchmarks de calidad.
- La licencia Apache 2.0 permite uso comercial, pero las restricciones técnicas del motor Super Roc (licencia y mantenimiento del propio motor) deben verificarse por separado.
- Las mediciones de rendimiento se hicieron con una sola petición a la vez y caché de prompt fría; el rendimiento en concurrencia no está documentado.
- El modelo depende de artefactos externos (drafters y proyector de visión de otros repositorios), lo que añade complejidad al despliegue.

## Enlaces

- Repositorio Hugging Face: https://huggingface.co/kingjones777/Inkling-2-Mini-ROCmFP4-GGUF
- Modelo base: https://huggingface.co/thinkingmachines/Inkling-2-Mini
- Motor Super Roc: https://github.com/kingjones30/superroc
- Releases de Super Roc: https://github.com/kingjones30/superroc/releases
- Drafter DFlash2: https://huggingface.co/loom-fun/Inkling-2-Mini-inco-dflash2-GGUF
- Drafter DSpark y proyector de visión: https://huggingface.co/unsloth/Inkling-2-Mini-GGUF
