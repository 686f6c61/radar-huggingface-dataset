# chrisjaustin/Inkling-2-Mini-SHI4-GGUF

## Resumen

Inkling-2-Mini SHI4 + DSpark GGUF es una distribución cuantizada del modelo de lenguaje Inkling-2-Mini, desarrollado originalmente por Thinking Machines Lab, junto con el modelo borrador DSpark de Intuit para decodificación especulativa. Esta versión concreta la publica chrisjaustin y está empaquetada en formatos propietarios del motor Shifter, diseñados específicamente para inferencia con Vulkan puro sobre GPUs integradas AMD RDNA3 (Radeon 780M, `gfx1103`).

El modelo base es un transformer MoE con 24 capas físicas y 48 capas virtuales en bucle, 128 expertos enrutados con 8 activos por token, y una ventana de contexto que el runtime gestiona mediante KV cache paginada dispersa de hasta 200K tokens. El paquete incluye dos ficheros: el modelo objetivo en formato SHI4-G8 (expertos MoE a ~4,5 bpw con rotación Hadamard normalizada H128) y proyecciones densas en int8-channel, y un modelo borrador DSpark de 3 capas con tablas de Markov preplegadas para decodificación especulativa con K=7.

La relevancia de esta ficha es doble: por un lado documenta una técnica de cuantización poco habitual (Shifter, con rotación Hadamard y formato planar de 4 bits) y, por otro, demuestra que un MoE de ~14,43 GiB puede ejecutarse en una GPU integrada con 16,70 GiB residentes en Vulkan, alcanzando 41,7 tok/s en código gracias a la decodificación especulativa. No obstante, los ficheros no son compatibles con llama.cpp estándar y requieren el motor shifter-780m.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer MoE con capas en bucle (24 físicas / 48 virtuales), 128 expertos enrutados, 8 activos |
| Parametros totales | no disponible |
| Parametros activos | 8 de 128 expertos por token (proporción no disponible) |
| Longitud de contexto | 200.000 tokens (KV cache paginada dispersa) |
| Tipos de cuantizacion | SHI4-G8 (4 bits planar con rotación Hadamard H128) para expertos MoE; int8-channel para proyecciones densas; F32/BF16 para control, normas, conv y router |
| Idiomas soportados | no disponible |
| Licencia | Apache 2.0 |
| Formato de pesos | GGUF con formatos propietarios Shifter (`shi4-g8`, `int8-channel`, `markov.fold.*`); no compatible con llama.cpp estándar |

## Arquitectura y entrenamiento

El modelo base Inkling-2-Mini emplea una arquitectura transformer con mezcla de expertos (MoE) y una disposición de capas en bucle: 24 capas físicas que se reutilizan para dar lugar a 48 capas virtuales. Cada capa contiene 128 expertos enrutados, de los cuales se activan 8 por token, lo que reduce el coste computacional por token manteniendo una capacidad de parámetros elevada. El modelo borrador DSpark añade un bloque de 3 capas con tablas de transición de Markov preplegadas (`markov.fold.*`) y salida anticipada adaptativa por confianza, con una longitud máxima de borrador K=7 sobre el vocabulario completo de 200.058 tokens.

La información disponible no detalla el número de tokens de entrenamiento, la composición del dataset ni si hubo fases de RLHF o DPO. La innovación técnica destacable de esta distribución es la cuantización Shifter: los expertos MoE se almacenan en formato planar de 4 bits con rotación Hadamard normalizada H128, lo que preserva un coseno de pesos de ~0,9963 y un coseno de activaciones protegidas A8 de ~0,996. Las proyecciones densas (atención q/k/v/gate/rel/output, embeddings y lm_head) usan int8 por canal de salida con escala de fila BF16, con coseno de pesos de ~0,9999. El modelo borrador se empaqueta íntegramente en int8-channel con las tablas de Markov precalculadas para evitar coste en tiempo de inferencia.

## Capacidades

- Generación de texto general con modo de razonamiento configurable mediante `reasoning_effort` continuo (0,0–0,99) o discreto (`none`, `minimal`, `low`, `medium`, `high`, `max`).
- Razonamiento multi-paso: el modo de razonamiento extendido permite cadenas de pensamiento más largas y verificables.
- Generación de código: los benchmarks del autor muestran la mayor tasa de aceptación especulativa en tareas de código (78,5%), lo que sugiere un ajuste fuerte hacia este dominio.
- Matemáticas: tasa de aceptación especulativa del 58,5%, coherente con capacidad de razonamiento simbólico y aritmético.
- Decodificación especulativa integrada: el borrador DSpark permite verificación sin pérdida (lossless) de hasta 7 tokens por ronda.
- Servidor compatible con la API de OpenAI (`/v1/chat/completions`), lo que facilita la integración con clientes existentes.
- Soporte de contexto largo efectivo: KV cache paginada dispersa hasta 200K tokens con rendimiento medido a posición 4.000.
- Capacidades multilingües: no disponible en la información proporcionada.
- Tool calling / function calling: no disponible en la información proporcionada.
- Visión o audio: no disponible en la información proporcionada.

## Casos de uso

- Asistente de código en estación de trabajo con GPU integrada: un desarrollador con un Ryzen 7 8745HS y Radeon 780M puede ejecutar el modelo en local a 41,7 tok/s en código, suficiente para autocompletado interactivo y generación de funciones sin depender de la nube.
- Generación de código en pipelines de CI/CD: el servidor compatible con OpenAI permite integrar el modelo como paso de revisión o generación de parches en flujos automatizados, con la ventaja de que todo el procesamiento ocurre en hardware local.
- Razonamiento matemático asistido: con `reasoning_effort` en `high` o `max` y la tasa de aceptación especulativa del 58,5% en matemáticas, es adecuado para resolver problemas paso a paso en entornos educativos o de validación simbólica.
- Procesamiento de documentos largos: la ventana de 200K tokens con KV cache paginada permite resumir o extraer información de contratos, informes o expedientes completos en una sola pasada, con un throughput de prefill de ~707 tok/s.
- Prototipado de agentes con razonamiento multi-paso: el modo de razonamiento continuo y la API compatible con OpenAI facilitan construir bucles de agente con control fino del esfuerzo computacional por consulta.
- Despliegue en entornos con restricciones de privacidad: al ejecutarse íntegramente en local sobre Vulkan, es apto para organizaciones que no pueden enviar datos a APIs externas, como sanidad, legal o administración pública.
- Investigación en cuantización y decodificación especulativa: el paquete sirve como referencia reproducible para estudiar el impacto de SHI4-G8 y DSpark sobre la calidad y la latencia en GPUs integradas.

## Benchmarks y rendimiento

Rendimiento medido por el autor en AMD Radeon 780M (Ryzen 7 8745HS, DDR5-5600, RADV) con 16,70 GiB residentes y borrador DSpark de 405,5 MiB:

| Carga de trabajo | Baseline (1 tok) | Con DSpark (K=7) | Aceleración |
|---|---:|---:|---:|
| Prefill (4.000 tokens) | 707–715 tok/s | 702,1 tok/s | — |
| Código (255 tokens, contexto corto) | 18,9 tok/s | 41,7 tok/s (6,38 tok/ronda, 78,5% aceptación) | 2,21× |
| Matemáticas (255 tokens, contexto corto) | no disponible | 34,2 tok/s (4,55 tok/ronda, 58,5% aceptación) | 1,81× |
| Prosa (255 tokens, contexto corto) | 18,9 tok/s | 21,2 tok/s (2,30 tok/ronda, 38,2% aceptación) | 1,12× |
| Contexto largo (pos=4.000, 255 tokens) | 17,6 tok/s | 21,2 tok/s (2,71 tok/ronda, 43,9% aceptación) | 1,20× |

No se han publicado resultados de benchmarks de calidad (MMLU, HumanEval, GSM8K u otros) en la información disponible.

## Requisitos de hardware

- VRAM estimada: 16,70 GiB residentes en Vulkan para el modelo objetivo con KV cache paginada dispersa a 200K; el borrador DSpark ocupa 405,5 MiB adicionales y 96 MiB de KV.
- GPU objetivo: AMD Radeon 780M (RDNA3, `gfx1103`) con Vulkan RADV. El motor shifter-780m está específicamente optimizado para esta iGPU.
- GPU dedicadas: no se documenta compatibilidad con A100, H100 o RTX 4090; el formato Shifter y el motor están orientados a RDNA3 integrada.
- ¿Cabe en GPU de consumo? Sí, en el sentido de que está diseñado para una iGPU de portátil con memoria unificada DDR5; no requiere GPU dedicada.
- Memoria del sistema: el modelo necesita al menos 16,70 GiB accesibles por la GPU integrada, por lo que se recomienda un equipo con 32 GB de RAM o más.
- Opciones de despliegue: exclusivamente `shifter-780m` (C++20, `glslc`, `libvulkan`). No es compatible con llama.cpp, vLLM, TGI, Ollama ni otros runtimes estándar.
- Latencia y throughput: prefill de ~702–715 tok/s; decodificación de 18,9 tok/s en baseline y hasta 41,7 tok/s en código con DSpark; 21,2 tok/s en prosa y contexto largo.

## Comparativa con modelos similares

No se dispone de datos de benchmarks de calidad ni de especificaciones completas de modelos comparables en la información proporcionada. La comparación se limita a aspectos estructurales y de despliegue:

| Modelo | Parámetros | Contexto | Licencia | Runtime | Disponibilidad |
|---|---|---|---|---|---|
| Inkling-2-Mini SHI4 + DSpark (esta ficha) | MoE 128 expertos, 8 activos; totales no disponibles | 200K | Apache 2.0 | shifter-780m (Vulkan, RDNA3) | Hugging Face, 0 descargas |
| thinkingmachines/Inkling-2-Mini (base) | MoE 128 expertos, 8 activos | no disponible | Apache 2.0 | no disponible | Hugging Face |
| intuit/Inkling-2-Mini-dspark (borrador) | 3 capas, K=7 | no disponible | Apache 2.0 | no disponible | Hugging Face |
| unsloth/Inkling-2-Mini-GGUF (origen de la cuantización) | MoE 128 expertos, 8 activos | no disponible | Apache 2.0 | llama.cpp y compatibles | Hugging Face |

No se dispone de datos para comparar con modelos de otras familias (por ejemplo, Llama, Qwen o Mistral) en la información proporcionada.

## Limitaciones y advertencias

- Compatibilidad restringida: los ficheros usan formatos Shifter propietarios (`shi4-g8`, `int8-channel`, `markov.fold.*`) y no funcionan en llama.cpp estándar ni en la mayoría de runtimes convencionales.
- Hardware objetivo muy específico: el motor shifter-780m está optimizado para AMD RDNA3 integrada (`gfx1103`); no se documenta su funcionamiento en otras GPUs.
- Modelo recién publicado: 0 descargas y 0 likes en el momento de la ficha, sin validación comunitaria independiente.
- Idiomas soportados no documentados: no se puede garantizar calidad multilingüe ni comportamiento en castellano.
- Riesgo de alucinación: no se han publicado evaluaciones de fidelidad ni de tasas de alucinación; como todo modelo generativo, requiere verificación en producción.
- Sesgos: no se documentan sesgos conocidos ni procesos de alineación (RLHF/DPO) en la información disponible.
- Cuantización agresiva: los expertos MoE están a ~4,5 bpw con coseno de pesos de ~0,9963; aunque la pérdida es baja, no es una cuantización sin pérdida y puede degradar tareas sensibles.
- Decodificación especulativa no uniforme: la aceleración depende mucho del dominio (2,21× en código frente a 1,12× en prosa), por lo que el rendimiento en texto libre es limitado.
- Licencia Apache 2.0: permite uso comercial, pero conviene verificar las licencias de los modelos base y del motor shifter-780m por separado.
- Dependencia de Vulkan y DDR5: el rendimiento medido asume DDR5-5600 y RADV; configuraciones inferiores pueden degradar notablemente el throughput.

## Enlaces

- Hugging Face (esta distribución): https://huggingface.co/chrisjaustin/Inkling-2-Mini-SHI4-GGUF
- Modelo base: https://huggingface.co/thinkingmachines/Inkling-2-Mini
- Modelo borrador DSpark: https://huggingface.co/intuit/Inkling-2-Mini-dspark
- Cuantización GGUF de origen: https://huggingface.co/unsloth/Inkling-2-Mini-GGUF
- Motor de inferencia shifter-780m: https://github.com/busterwood/shifter-780m
- Repositorio de Shifter (Yufeng Huang): https://github.com/yufenghuang/shifter
- Paper de Shifter / formato SQ-SHI: https://arxiv.org/abs/2611.33080
- Perfil del autor de Shifter: https://huggingface.co/hif1000
