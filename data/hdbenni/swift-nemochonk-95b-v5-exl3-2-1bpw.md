# hdbenni/Swift-NemoChonk-95B-v5-EXL3-2.1bpw

## Resumen

Swift-NemoChonk-95B-v5-EXL3-2.1bpw es una cuantización mixta de precisión extremadamente agresiva (2,13 bits por peso de media) del modelo base mistralai/NemoChonk-Nano-95B-A7B-Preview, publicada por el usuario hdbenni. Se trata de un checkpoint MoE híbrido de aproximadamente 95.000 millones de parámetros totales con unos 7.000 millones activos, diseñado específicamente para ejecutarse íntegramente en la VRAM de una única GPU de consumo de 24 GB (RX 7900 XTX, RTX 3090 o RTX 4090) sin descargar expertos a la memoria RAM del sistema.

El modelo emplea cuantización EXL3-v5 de precisión mixta combinada con técnicas de compresión adicionales como Aligned-REAM-448, reducción de neuronas muertas por capa y un recorte de vocabulario sin pérdida (Lingotrim, de 262.144 a 147.456 tokens). Incluye además una cabeza especulativa FastMTP-v5-208 destilada contra los logits del tronco en BF16, que acelera la decodificación. La ventana de contexto verificada alcanza los 262.144 tokens (256K).

Su relevancia radica en que demuestra que un modelo MoE de escala 95B puede residir por completo en 24 GB de VRAM con contexto de 256K y velocidades de decodificación de 200 a 400 tok/s, algo inusual para este tamaño. La licencia es Apache 2.0 y los idiomas declarados son inglés y alemán.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | MoE híbrido (40 bloques / 72 subcapas: 32 GDP-H3 + 8 NoPE-DSA; 28 capas Latent-MoE enrutadas + 2 densas + cabeza MTP) |
| Parametros totales | ~95B (modelo base); 12.317.605.551 parámetros en los pesos del checkpoint cuantizado |
| Parametros activos | ~7B (A7B) |
| Longitud de contexto | 262.144 tokens (256K), verificado en vivo |
| Tipos de cuantizacion | EXL3-v5 mixta (2,13 bpw de media); backbone protegido 4-6 bits; expertos enrutados 2,133 bpw; cabeza MTP EXL3 2 bits |
| Idiomas soportados | Inglés (en) y alemán (de) |
| Licencia | Apache 2.0 |
| Formato de pesos | safetensors (7 shards), librería megaslot |

## Arquitectura y entrenamiento

El modelo base NemoChonk-Nano-95B-A7B-Preview presenta una arquitectura MoE híbrida de 40 bloques y 72 subcapas, con 32 bloques GDP-H3 y 8 bloques NoPE-DSA. Contiene 28 capas Latent-MoE enrutadas, 2 capas densas y una cabeza MTP (multi-token prediction). El checkpoint cuantizado reduce los expertos del tronco de 14.336 a 12.544 (28 capas × 416-480 expertos, con 6 capas estrechadas a 3328-3968) y la cabeza MTP de 512 a 208 expertos.

La cuantización emplea EXL3-v5 de precisión mixta con Aligned-REAM-448 sobre 12.544 expertos del tronco, reducción de neuronas muertas en 6 de las 28 capas (-396 MiB) y recorte de vocabulario Lingotrim de 262.144 a 147.456 tokens (-43,8%). La cabeza especulativa FastMTP-v5-208 (208 expertos, EXL3 2 bits, 465,1 MiB) fue destilada directamente contra los logits del tronco Swift-v5-BF16, logrando una tasa de aceptación en frío del 66,3% y una aceleración del 39,8%. Los conjuntos de datos citados en la model card son open-r1/OpenR1-Math-220k, nvidia/OpenCodeReasoning, nebius/SWE-rebench-openhands-trajectories, Team-ACE/ToolACE, nvidia/When2Call y nvidia/Nemotron-Terminal-Corpus. No se detalla en la información disponible si hubo RLHF o DPO sobre el modelo base.

## Capacidades

- Generación de texto con contexto largo verificado hasta 262.144 tokens (256K).
- Recuperación de agujas (needle retrieval) exacta en ventanas de 32K a 252K, incluyendo consultas de 2 saltos y conflictos de versión.
- Razonamiento y matemáticas (el dataset OpenR1-Math-220k figura entre los datos citados).
- Generación de código, con datasets de razonamiento de código y trayectorias de SWE-rebench.
- Tool calling / function calling con precisión de abstención (no llamar a la herramienta cuando no procede).
- Razonamiento multi-paso y soporte de agentes (trayectorias de OpenHands y corpus de terminal).
- Capacidades multilingües limitadas a inglés y alemán.
- Decodificación especulativa acelerada mediante cabeza FastMTP-v5-208 integrada.
- Runtime steering opcional mediante nemochonk_decensor_map.safetensors (288 KiB de VRAM, 12/40 bloques, rango 2).
- No se declaran capacidades de visión ni audio en la información disponible.

## Casos de uso

- Atención al cliente automatizada con contexto largo: el modelo puede gestionar conversaciones multi-turno y recuperar información exacta dentro de ventanas de hasta 256K tokens, lo que permite mantener historiales extensos, documentación de producto y políticas sin truncar el contexto.
- Generación de código en producción: su entrenamiento con OpenCodeReasoning y trayectorias SWE-rebench, junto al soporte de tool calling, lo hace adecuado para pipelines de CI/CD que requieran generar parches, invocar herramientas y abstenerse cuando la tarea no proceda.
- Agentes autónomos de terminal: el corpus Nemotron-Terminal-Corpus respalda el uso en tareas de línea de comandos multi-paso, donde el modelo planifica comandos y verifica resultados dentro de una ventana de contexto amplia.
- Análisis de documentos extensos en alemán e inglés: con 256K de contexto y recuperación exacta verificada hasta 252K, puede resumir o responder preguntas sobre contratos, informes técnicos o bases de conocimiento largas.
- Asistentes con function calling fiable: la precisión de abstención (30/30 en el test de no-llamada) lo hace apto para entornos donde una llamada errónea a una herramienta tiene coste, como sistemas de facturación o gestión de incidencias.
- Despliegue en estaciones de trabajo con GPU de consumo: al caber en 24 GB de VRAM con decodificación de 200-400 tok/s, permite prototipar y servir modelos de escala 95B en hardware asequible (RX 7900 XTX, RTX 3090/4090) sin infraestructura de centro de datos.
- Evaluación de modelos MoE cuantizados en investigación: útil para estudiar el impacto de cuantizaciones extremas (2,13 bpw) en tareas de razonamiento y recuperación de contexto largo.

## Benchmarks y rendimiento

Los siguientes resultados son los declarados por el autor del modelo en el model-index de la model card (no verificados de forma independiente):

| Tarea | Dataset | Metrica | Valor |
|---|---|---|---|
| Long-Context Needle Retrieval (32K-128K, Single + 2-Hop + Version-Conflict) | MegaSlot 30-Needle Long-Context Gate (32K/64K/128K) | Exact Recall (30/30) | 100 |
| Ultra-Long-Context Needle Retrieval (200K-252K) | MegaSlot 256K Ceiling Needle Gate (200K/252K) | Exact Recall (7/7) | 100 |
| Tool Calling & Abstention Precision | MegaSlot 60-Prompt Tool + Don't-Call Gate | Overall Pass (60/60, 30/30 Valid JSON + 30/30 Abstention) | 100 |

No se han publicado resultados de benchmarks estándar (MMLU, HumanEval, GSM8K, etc.) en la información disponible.

## Requisitos de hardware

- VRAM estimada para inferencia: ~22,10 GiB en el runtime MegaSlot (19,81 GiB de expertos enrutados empaquetados + 2,05 GiB de backbone protegido), dentro de un arena de --vram-arena-mib 23300; los embeddings BF16 (864 MiB) van mapeados en host sin ocupar VRAM.
- GPU recomendadas: una única GPU de 24 GB, como AMD Radeon RX 7900 XTX o NVIDIA RTX 3090/4090. El modelo base oficial en MXFP4 requiere 1× 80 GB o 3× 24 GB; este checkpoint reduce el requisito a 1× 24 GB.
- Cabe en GPU de consumo: sí, en tarjetas de 24 GB de VRAM.
- Opciones de despliegue: librería MegaSlot (https://github.com/BenjaminHornung/MegaSlot), con decodificación especulativa FastMTP y soporte de contexto de 256K. No se declara compatibilidad con vLLM, llama.cpp, Ollama ni TGI en la información disponible.
- Latencia y throughput estimados (RX 7900 XTX): 143,2 tok/s en decodificación pura M=1; 200,3 tok/s en frío con FastMTP-v5; 296,8 tok/s de media y 270,0 tok/s ponderado en caliente, con picos de 407,5 tok/s en generación de código; prefill de más de 3.000 tok/s a 64K.
- Tamaño en disco: 22,98 GiB (24,67 GB) en 7 shards safetensors; un 61,0% menos que el base oficial MXFP4 (58,98 GiB) y un 87,0% menos que BF16 (177,31 GiB).

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Cuantizacion / Tamaño | Licencia | Hardware minimo |
|---|---|---|---|---|---|
| Swift-NemoChonk-95B-v5-EXL3-2.1bpw (este) | ~95B totales, ~7B activos | 256K | EXL3 mixta 2,13 bpw, 22,98 GiB | Apache 2.0 | 1× 24 GB |
| mistralai/NemoChonk-Nano-95B-A7B-Preview (oficial MXFP4) | ~95B totales, ~7B activos | no disponible en la informacion | MXFP4 4,25 bpw, 58,98 GiB | Apache 2.0 | 1× 80 GB o 3× 24 GB |
| NemoChonk-Nano-95B-A7B-Preview en BF16 (referencia) | ~95B totales, ~7B activos | no disponible en la informacion | BF16, 177,31 GiB | Apache 2.0 | 3× 80 GB |

No se dispone de datos de benchmarks comparativos con otros modelos de la misma categoría en la información proporcionada.

## Limitaciones y advertencias

- La cuantización a 2,13 bpw de media es extremadamente agresiva; aunque el autor reporta 100% en sus pruebas de recuperación y tool calling, no se han verificado de forma independiente y pueden aparecer degradaciones en tareas de razonamiento complejo no cubiertas por esos tests.
- Los benchmarks declarados proceden de conjuntos personalizados del autor (MegaSlot) y figuran como no verificados.
- Riesgo de alucinación inherente a los modelos de lenguaje; la cuantización extrema puede incrementarlo en dominios fuera de los datos de entrenamiento.
- Idiomas soportados limitados a inglés y alemán; el rendimiento en castellano no está documentado.
- El modelo requiere la librería MegaSlot y no se declara compatibilidad con runtimes estándar como vLLM, llama.cpp u Ollama, lo que restringe las opciones de despliegue.
- El recorte de vocabulario Lingotrim (262.144 a 147.456 tokens) puede afectar a tokens poco frecuentes o de idiomas no cubiertos.
- La reducción de expertos del tronco (14.336 a 12.544) y de la cabeza MTP (512 a 208) implica pérdida de capacidad respecto al modelo base.
- La licencia Apache 2.0 permite uso comercial, pero el modelo base y los datasets de entrenamiento pueden tener sus propias condiciones que conviene revisar.
- El mapa de steering opcional (nemochonk_decensor_map) modifica el comportamiento en tiempo de ejecución; su efecto no está cuantificado en la información disponible.
- El repositorio tiene 2 descargas y 0 likes en el momento de la consulta, lo que indica una validación comunitaria muy limitada.

## Enlaces

- Hugging Face: https://huggingface.co/hdbenni/Swift-NemoChonk-95B-v5-EXL3-2.1bpw
- Modelo base: https://huggingface.co/mistralai/NemoChonk-Nano-95B-A7B-Preview
- Repositorio MegaSlot: https://github.com/BenjaminHornung/MegaSlot
