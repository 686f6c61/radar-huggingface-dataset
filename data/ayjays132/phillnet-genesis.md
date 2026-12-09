# ayjays132/Phillnet-Genesis

## Resumen

Phillnet Genesis es un modelo de generación de texto en inglés de 163.447.296 parámetros desarrollado por Phillip A. Holland (usuario `ayjays132` en Hugging Face). Se presenta como un modelo pequeño orientado a un servicio local unificado que combina decodificador, memoria con verificación de fuentes, constructor web y adaptadores opcionales de imagen y voz bajo una única API local. Su arquitectura es un transformer decoder-only de 30 bloques con contexto de 8.192 tokens y pesos en BF16.

El modelo se distribuye con un enfoque de "servicio" más que de checkpoint aislado: cada respuesta identifica la ruta que la produjo (generación directa, recuperación aumentada o herramientas), y se acompaña de un conjunto de evaluaciones propias del proyecto con resultados públicos y verificables en el repositorio. La licencia es `inherited-private-research-terms`, heredada de un modelo padre, lo que restringe severamente el uso comercial.

Su relevancia actual es limitada pero instructiva: es un ejemplo de modelo de escala muy pequeña (163 M de parámetros) que apuesta por orquestación, RAG y verificación de fuentes en lugar de escala bruta. Los resultados publicados por el autor muestran un rendimiento bajo en tareas crudas (1/16 en un subconjunto de HumanEval, 1/14 en peticiones no familiares) y mucho mejor en tareas con recuperación o verificación (28/30 en memoria con comprobación de fuentes). La fecha de creación indicada en el repositorio es 2026-12-06.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer decoder-only, 30 bloques decodificadores, definición custom (`custom_code`) |
| Parametros totales | 163.447.296 |
| Parametros activos | no disponible (no es MoE) |
| Longitud de contexto | 8.192 tokens |
| Tipos de cuantizacion | no disponible (pesos publicados en BF16) |
| Idiomas soportados | inglés (`en`) |
| Licencia | `inherited-private-research-terms` (heredada de modelo padre, ver `provenance/NOTICE_PARENT.md`) |
| Formato de pesos | safetensors (librería transformers); distribución adicional vía Ollama y ZIP completo |

## Arquitectura y entrenamiento

El modelo es un transformer decoder-only de 30 bloques con 163,45 millones de parámetros en BF16 y una ventana de contexto de 8.192 tokens. La model card indica que la arquitectura requiere `custom_code`, por lo que no es un transformer estándar de la librería sin cargar código propio del repositorio. El servicio "Unified" envuelve el decodificador con módulos adicionales: memoria con verificación de fuentes, constructor web, y adaptadores opcionales de imagen y voz.

El entrenamiento se basa en supervised fine-tuning (SFT) sobre una mezcla de datasets públicos: `nvidia/HelpSteer3`, `nvidia/OpenCodeInstruct`, `google-research-datasets/schema_guided_dstc8`, `NousResearch/hermes-function-calling-v1`, `google-research/mbpp`, `open-r1/OpenR1-Math-220k` y `bespokelabs/Bespoke-Stratos-17k`. No se especifica en la información disponible el número total de tokens de entrenamiento, la composición exacta por proporción, ni si hubo etapas de RLHF o DPO. El autor menciona "Raw SFT 3" como una etapa de fine-tuning supervisado, y el sistema incluye recuperación aumentada (RAG) y verificación contra registros o programas como mecanismo de mejora, no como capacidad puramente paramétrica.

## Capacidades

- Generación de texto en inglés con contexto de hasta 8.192 tokens.
- Tool calling y function calling, con soporte declarado en los tags (`tool-use`) y entrenamiento sobre `hermes-function-calling-v1`.
- Memoria con verificación de fuentes: el servicio puede contrastar respuestas contra un registro y abstenerse cuando el dato no está presente.
- Recuperación aumentada (RAG) integrada, con un modo "PhillNet Recall" que mejora la reproducción de valores concretos.
- Constructor web: generación de sitios y comprobaciones en navegador de escritorio (según la evaluación propia, 12/12 en la muestra "Afterlight Editions").
- Capacidades de código y matemáticas limitadas, derivadas del SFT sobre OpenCodeInstruct, MBPP, OpenR1-Math y Bespoke-Stratos.
- Adaptadores opcionales de imagen y voz mencionados en la model card, aunque sin especificaciones técnicas publicadas.
- Capacidades multilingües: no disponibles; el modelo declara únicamente inglés.
- Modo de razonamiento extendido ("thinking mode"): no disponible en la información proporcionada.

## Casos de uso

- Asistente local con verificación de fuentes: desplegado vía Ollama, el modelo puede responder consultas sobre un registro de datos y abstenerse cuando el dato no existe, gracias al módulo de memoria con comprobación (28/30 en la evaluación del autor). Adecuado para entornos de investigación donde la trazabilidad importa más que la fluidez.
- Generación de sitios web sencillos con comprobación en navegador: el servicio "Unified" enruta la petición al constructor web y valida el resultado en un navegador de escritorio; útil para prototipos internos y demos, no para producción crítica.
- Enrutado de peticiones mixtas: el modelo decide entre generación directa, recuperación o herramienta según la petición; encaja en pipelines de agentes ligeros donde se quiere un único punto de entrada local.
- Experimentación académica con modelos pequeños: su tamaño (163 M de parámetros, 0,6 GB de repo) permite iterar en una sola GPU de consumo, útil para estudiar orquestación, RAG y verificación en modelos de baja escala.
- Pruebas de concepto de tool calling y function calling: el SFT sobre `hermes-function-calling-v1` y `schema_guided_dstc8` lo hace apto para validar flujos de llamadas a funciones en un entorno controlado.
- Evaluación de estrategias de abstención: los datos publicados sobre preguntas sin respuesta (0/14 en modo crudo, 11/14 con recuperación integrada, 13/14 con PhillNet Recall) lo convierten en un banco de pruebas para medir cuándo un modelo debe callar.

## Benchmarks y rendimiento

Resultados declarados por el autor en la model card (no verificados de forma independiente). Las métricas son evaluaciones propias del proyecto, no benchmarks estándar de la comunidad.

| Evaluación | Métrica | Resultado |
|---|---|---|
| Unified · frozen transfer | Peticiones completadas del todo (1/14) | 7,14 % |
| Unified · fresh memory | Respuestas con verificación de fuentes correctas (28/30) | 93,33 % |
| Unified · mixed requests, primera exposición | Peticiones superadas (20/26) | 76,92 % |
| Raw SFT 3 · subconjunto público de código | Funciones HumanEval completas (1/16) | 6,25 % |
| Unified · Afterlight Editions | Comprobaciones en navegador de escritorio (12/12) | 100,0 % |

Datos adicionales de la model card (no incluidos en el model-index): en peticiones mixtas con dos paneles, 20/26 y 9/12 en primera exposición, y 26/26 y 12/12 tras correcciones; en respuestas generadas a preguntas de memoria, 0/14 en crudo, 11/14 con recuperación integrada y 13/14 con PhillNet Recall; en tareas de sitio web, divulgación, función Python y dispatch JSON, 0/4 en crudo y 4/4 con enrutado Unified.

## Requisitos de hardware

- VRAM estimada para inferencia: el checkpoint en BF16 ocupa aproximadamente 0,33 GB (163,45 M × 2 bytes); con overhead de activaciones y KV cache para 8.192 tokens, cabe holgadamente en GPUs de consumo con 4-8 GB.
- GPU recomendadas: cualquier GPU moderna con al menos 4 GB de VRAM (RTX 3060, RTX 4060, RTX 4090, A100, H100). El modelo no requiere hardware de gama alta.
- Cabe en GPU de consumo: sí, en la práctica totalidad de GPUs de consumo actuales, e incluso en CPU con llama.cpp u Ollama.
- Opciones de despliegue: transformers (requiere `custom_code` del repositorio), Ollama (soporte declarado en los tags), y potencialmente llama.cpp si se generan pesos GGUF (no publicados en la información disponible). vLLM y TGI no están confirmados para esta arquitectura custom.
- Latencia y throughput estimados: no disponibles en la información proporcionada.

## Comparativa con modelos similares

| Modelo | Parámetros | Contexto | Licencia | Disponibilidad | Notas |
|---|---|---|---|---|---|
| Phillnet Genesis | 163,45 M | 8.192 | `inherited-private-research-terms` | Hugging Face, Ollama | Arquitectura custom, orientado a servicio con RAG y verificación |
| Qwen2.5-0.5B | ~494 M | 32.768 | Apache 2.0 | Hugging Face, Ollama, vLLM | Transformer estándar, multilingüe, uso comercial permitido |
| SmolLM2-135M | 135 M | 8.192 | Apache 2.0 | Hugging Face, llama.cpp | Modelo pequeño de Hugging Face, sin RAG integrado |
| TinyLlama-1.1B | 1,1 B | 2.048 | Apache 2.0 | Hugging Face, llama.cpp | Mayor escala, licencia permisiva |

La comparación es aproximada: Phillnet Genesis no compite en benchmarks estándar con estos modelos (no publica MMLU, GSM8K ni HumanEval completo más allá de la muestra de 16 funciones). Su diferenciador es el servicio orquestado con verificación de fuentes, no el rendimiento paramétrico puro. La licencia restrictiva es un obstáculo importante frente a las alternativas Apache 2.0.

## Limitaciones y advertencias

- Licencia `inherited-private-research-terms`: restringe el uso comercial y hereda términos privados de un modelo padre; revisar `provenance/NOTICE_PARENT.md` antes de cualquier uso.
- Rendimiento crudo muy bajo en tareas estándar: 1/16 en el subconjunto de HumanEval y 1/14 en peticiones no familiares completadas del todo.
- Riesgo elevado de alucinación en generación directa: la propia model card reporta 0/14 en respuestas crudas a preguntas de memoria, y el modelo falla sistemáticamente en las seis preguntas sobre hechos ausentes o retirados incluso con recuperación.
- Solo inglés: no hay soporte multilingüe declarado.
- Arquitectura custom (`custom_code`): requiere cargar código del repositorio; no es compatible de forma directa con todos los motores de inferencia (vLLM, TGI) sin adaptación.
- Benchmarks no verificados: todos los resultados son evaluaciones internas del proyecto, con `verified: false` en el model-index; no hay comparación independiente con MMLU, GSM8K u otros benchmarks estándar.
- Contexto limitado a 8.192 tokens, inferior al de alternativas contemporáneas de tamaño similar.
- Adaptadores de imagen y voz mencionados sin especificaciones ni evaluación publicada.
- Fecha de creación en el repositorio (2026-12-06) y escasa tracción (0 descargas, 1 like) sugieren un proyecto de investigación personal, no un modelo con adopción comunitaria.

## Enlaces

- Hugging Face: https://huggingface.co/ayjays132/Phillnet-Genesis
- Descarga completa del modelo (ZIP): https://huggingface.co/ayjays132/Phillnet-Genesis/resolve/main/releases/Phillnet_Genesis_Unified_Full.zip?download=true
- Aviso de licencia heredada: https://huggingface.co/ayjays132/Phillnet-Genesis/blob/main/provenance/NOTICE_PARENT.md
- Scorecard interactivo (HTML): https://huggingface.co/ayjays132/Phillnet-Genesis/resolve/main/showcase/scorecard/index.html?download=true
- Informe completo: https://huggingface.co/ayjays132/Phillnet-Genesis/blob/main/REPORT.md
- Resultados estructurados del scorecard: https://huggingface.co/ayjays132/Phillnet-Genesis/blob/main/showcase/scorecard/results.json
- Evidencia de transferencia congelada: https://huggingface.co/ayjays132/Phillnet-Genesis/blob/main/unified/evidence/final_transfer_results.json
- Evidencia de memoria: https://huggingface.co/ayjays132/Phillnet-Genesis/blob/main/unified/evidence/memory.json
- Evidencia de peticiones mixtas: https://huggingface.co/ayjays132/Phillnet-Genesis/blob/main/unified/evidence/mixed_holdout.json
- Protocolo de peticiones mixtas: https://huggingface.co/ayjays132/Phillnet-Genesis/blob/main/unified/evidence/MIXED_HOLDOUT.md
- Resultados de SFT 3: https://huggingface.co/ayjays132/Phillnet-Genesis/blob/main/SFT3_RESULTS.md
- Comparativa de recuperación (Recall): https://huggingface.co/ayjays132/Phillnet-Genesis/blob/main/recall/results.json
- Resultados crudos de tareas nativas: https://huggingface.co/ayjays132/Phillnet-Genesis/blob/main/showcase/NATIVE_RECHECK.json
- Resultados enrutados de tareas previas: https://huggingface.co/ayjays132/Phillnet-Genesis/blob/main/unified/evidence/previous_tasks.json
- Comprobaciones de navegador: https://huggingface.co/ayjays132/Phillnet-Genesis/blob/main/showcase/web/browser-checks.json
