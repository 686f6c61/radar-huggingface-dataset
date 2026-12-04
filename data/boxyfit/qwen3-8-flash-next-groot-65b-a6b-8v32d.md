# BoxyFit/Qwen3.8-Flash-Next-Groot-65B-A6B-8V32D

## Resumen

Qwen3.8-Flash-Next-Groot-65B-A6B-8V32D es una cuantización GGUF de tipo "device fit" publicada por BoxyFit sobre el modelo base GrootTeam/Groot-65B-A6B-261023, a su vez derivado de Qwen/Qwen3.8-Flash-Next. El objetivo del pack es permitir que un modelo MoE de clase 65B (116.514.464.640 parámetros totales según safetensors) funcione en un equipo de consumo con 8 GB de VRAM y 32 GB de RAM, un perfil de hardware muy extendido entre jugadores y desarrolladores independientes. La clave está en que el pool completo de expertos enrutados de Groot ocupa 14,9 GiB, frente a los más de 40 GB del modelo Flash-Next original incluso a 1 bit.

El pack 8V32D-FIQ emplea tensores IQ2_XXS para gate/up y IQ4_NL para down de los expertos enrutados (21,7 GB residentes en RAM del host), mientras que una tabla de búsqueda n-gram de 28,8 GB se mapea en memoria y se lee por filas aleatorias de unos 90 bytes, de modo que nunca necesita caber entera. El resultado medido es de 27 a 30 tok/s con hasta 64K de contexto en una RTX 3070 Ti dentro de una máquina de 32 GB, con un pico de RAM de aproximadamente 29,6 GB.

La relevancia actual del modelo es doble: por un lado demuestra que es posible ejecutar MoE grandes en hardware de consumo mediante una reordenación del reparto de memoria entre VRAM y RAM; por otro, expone una limitación de comportamiento del modelo base (tendencia a negar la existencia de productos reales que no recuerda) y propone un contrato de sistema como mitigación. El pack está pensado para llama.cpp, LM Studio y Ollama.

## Especificaciones técnicas

| Parámetro | Valor |
|---|---|
| Arquitectura | MoE (mezcla de expertos) derivada de Qwen3.8-Flash-Next, cuantizada a GGUF |
| Parámetros totales | 116.514.464.640 (116,5B) según safetensors; etiquetado comercial como 65B-A6B |
| Parámetros activos | 6B (según nomenclatura A6B del modelo base) |
| Longitud de contexto | Hasta 64K en 8 GB VRAM + 32 GB RAM; más de 128K con 48 GB RAM + 16 GB VRAM |
| Tipos de cuantización | IQ2_XXS (gate/up de expertos), IQ4_NL (down de expertos y tabla n-gram); variante MTP en IQ2_XXS |
| Idiomas soportados | No disponible |
| Licencia | qwen-community-1.0 (etiquetada como "other" en Hugging Face) |
| Formato de pesos | GGUF (llama.cpp, Ollama, LM Studio) |

## Arquitectura y entrenamiento

El modelo es una cuantización de Groot-65B-A6B-261023, que a su vez parte de Qwen3.8-Flash-Next. Se trata de un transformer con mezcla de expertos enrutados (MoE), con 116,5B parámetros totales y aproximadamente 6B activos por token. Groot es un modelo con poda de expertos ("expert pruned"), lo que reduce el pool de expertos enrutados hasta 14,9 GiB y hace viable su residencia en RAM convencional. No se dispone de información sobre el número de tokens de entrenamiento, la composición del dataset ni si hubo etapas de RLHF o DPO en el modelo base.

La innovación técnica principal del pack no está en el entrenamiento sino en la disposición de los tensores: los expertos enrutados (IQ2_XXS en gate/up, IQ4_NL en down, 21,7 GB) permanecen residentes en RAM del host, mientras que la tabla de búsqueda n-gram de 28,8 GB (IQ4_NL) se mapea en memoria y se lee por filas de unos 90 bytes; un working set de 1M tokens toca solo 337 MB de la tabla, que nunca se carga completa ni llega a la GPU. Las down-projections se fijan en IQ4_NL porque la anchura por experto de Groot es 640 y los bloques IQ2/IQ3 requieren anchuras divisibles por 256. No se incluye cabeza MTP en el pack principal; existe una variante `-MTP` en el mismo repositorio que aporta entre 1,5x y 2x en equipos con expertos residentes en VRAM, aunque en máquinas con expertos en RAM solo rinde un +1% adicional.

## Capacidades

- Generación de texto conversacional multi-turno, con pipeline declarado como text-generation.
- Razonamiento y respuesta a preguntas, condicionado por la poda de expertos del modelo base.
- Soporte de tool calling y function calling, incentivado explícitamente por el contrato de sistema recomendado.
- Uso en flujos agénticos con búsqueda o consulta a fuentes externas cuando el modelo no está seguro de un dato.
- Capacidad multilingüe: no disponible en la información proporcionada.
- Sin soporte de visión, audio ni otras modalidades según la información disponible.
- Modo "thinking" o etiquetas think: no disponible en la información proporcionada.
- Compatible con endpoints y con el ecosistema llama.cpp/Ollama/LM Studio.

## Casos de uso

- Asistente local en PC de consumo: un desarrollador con una RTX 3070 Ti y 32 GB de RAM puede ejecutar el modelo a 27-30 tok/s con hasta 64K de contexto, suficiente para chat técnico y redacción de documentos largos sin depender de la nube.
- Atención al cliente automatizada con contexto largo: la ventana de 64K permite mantener conversaciones multi-turno con historial extenso y documentación de producto adjunta, aunque requiere el contrato de sistema para evitar negaciones erróneas sobre referencias de producto.
- Agente con tool calling en escritorio: el contrato recomienda llamar a herramientas de búsqueda antes de responder sobre productos o datos actuales, lo que encaja en asistentes que consultan catálogos, precios o documentación interna.
- Generación de código asistida en local: el modelo puede integrarse en editores y pipelines mediante llama.cpp u Ollama, aprovechando la latencia de 27-30 tok/s en hardware de consumo para autocompletado y revisión de parches.
- Procesamiento por lotes en CPU: en modo solo CPU con 128K de contexto el rendimiento cae a 5,3 tok/s, adecuado para tareas batch (resumen, clasificación, extracción) donde la latencia no es crítica.
- Prototipado e investigación de MoE en hardware modesto: el pack sirve para estudiar el comportamiento de un MoE de 116,5B parámetros con 6B activos sin acceso a GPUs de datacenter, comparando recetas de cuantización y el efecto de la poda de expertos.
- Despliegue en estaciones de trabajo con 48 GB de RAM y 16 GB de VRAM: permite contextos superiores a 128K con velocidad "fast" según la model card, útil para análisis de repositorios o corpus extensos.

## Benchmarks y rendimiento

| Métrica | Resultado |
|---|---|
| Perplejidad wikitext-2 test (n_ctx 2048, 145 chunks) | 8,436 ± 0,059 (FIQ) |
| Perplejidad wikitext-2 test, pack GyroM comparable | 8,411 ± 0,058 |
| Perplejidad wikitext-2 test, profesor Q8_0 | 7,414 ± 0,051 |
| Throughput en RTX 3070 Ti + 32 GB RAM | 27-30 tok/s |
| Throughput solo CPU, 128K contexto | 5,3 tok/s |
| Pico de RAM medido | ~29,6 GB |
| Ganancia frente a GyroM en llama.cpp | +41% más rápido |
| Ganancia de GyroM frente a FIQ en Strata | +18% en decodificación |

No se han publicado resultados de benchmarks estándar (MMLU, HumanEval, GSM8K) en la información disponible.

## Requisitos de hardware

- VRAM estimada: 8 GB de GPU como mínimo para el escenario medido; los expertos enrutados (21,7 GB) residen en RAM del host, no en VRAM.
- RAM del sistema: 32 GB como mínimo para 64K de contexto (pico ~29,6 GB); 48 GB recomendados para contextos superiores a 128K.
- GPU recomendadas: RTX 3070 Ti (8 GB) es la referencia medida; cualquier GPU con 8 GB o más sirve para el escenario base; con 16 GB de VRAM se obtiene mayor velocidad y contexto.
- Cabe en GPU de consumo: sí, en el sentido de que solo requiere 8 GB de VRAM, siempre que el host disponga de 32 GB de RAM.
- Opciones de despliegue: llama.cpp (con `-ot per_layer_token_embd=CPU` si la RAM está ajustada), Ollama vía Modelfile con `FROM` y `SYSTEM:`, LM Studio con el contrato en el campo de system prompt; variante MTP con `--spec-type mtp` en llama.cpp.
- Latencia y throughput: 27-30 tok/s en el escenario 8V32D; 5,3 tok/s en CPU pura a 128K; el pack es un 41% más rápido que GyroM en llama.cpp pero un 18% más lento en decodificación en Strata.
- Tamaño en disco: 55,8 GB para el pack principal.

## Comparativa con modelos similares

| Modelo / pack | Tamaño en disco | 32 GB RAM + 8 GB GPU | Notas |
|---|---|---|---|
| Groot-65B-A6B 8V32D-FIQ (este pack) | 55,8 GB | Sí, 27-30 tok/s | Expertos enrutados en RAM, tabla n-gram mapeada |
| unsloth UD-Q4_K_XL (Flash-Next) | 111,3 GB | No, requiere ~64 GB | Cuantización de mayor calidad del modelo original |
| unsloth UD-Q2_K_XL (Flash-Next) | 79,6 GB | No, requiere ~64 GB | Cuantización de 2 bits del original |
| ISTA-DASLab GSQ-RCO IQ2_XS (Flash-Next) | 68,0 GB | No, requiere ~48-64 GB | Cuantización de 2 bits alternativa |
| unsloth UD-IQ1_S (Flash-Next) | 66,4 GB | No, requiere ~48 GB | La rung más pequeña popular del original |

La diferencia clave no es solo el tamaño sino la forma de la memoria: los expertos enrutados de Flash-Next siguen ocupando más de 40 GB incluso a 1 bit, mientras que el pool completo de Groot son 14,9 GiB. Un benchmark independiente de tres motores midió Flash-Next fijando 45-48 GiB en una máquina de 64 GB.

## Limitaciones y advertencias

- Tendencia a negar la existencia de productos, modelos o referencias reales que no recuerda, y a inventar reglas sobre líneas de producto; el comportamiento proviene de los pesos podados de Groot y también aparece en el profesor Q8_0, por lo que no es un artefacto de la cuantización.
- Se recomienda encarecidamente usar el contrato de sistema incluido en la model card para convertir negaciones confiadas en respuestas prudentes y llamadas a herramientas.
- Riesgo de alucinación en temas específicos por la poda de expertos; no se dispone de datos de deriva por dominio (pruebas en curso según el autor).
- Idiomas soportados no documentados; no se garantiza calidad fuera del inglés.
- Licencia qwen-community-1.0 (etiquetada como "other"): conviene revisar los términos exactos del enlace antes de uso comercial.
- Sin cabeza MTP en el pack principal; la variante MTP requiere VRAM adicional para el contexto de borrador.
- En CPU pura el rendimiento cae a 5,3 tok/s a 128K de contexto, insuficiente para chat interactivo.
- El pack está optimizado para llama.cpp; en Strata el pack GyroM del mismo autor es un 18% más rápido en decodificación.
- El etiquetado de cuantización en los nombres de fichero (Q2_0/IQ2_XXS) es la etiqueta estándar de Hugging Face para que el Hub indexe los ficheros, no la receta real de tensores.

## Enlaces

- Repositorio del pack: https://huggingface.co/BoxyFit/Qwen3.8-Flash-Next-Groot-65B-A6B-8V32D
- Modelo base Groot: https://huggingface.co/GrootTeam/Groot-65B-A6B-261023
- Modelo original Qwen3.8-Flash-Next: https://huggingface.co/Qwen/Qwen3.8-Flash-Next
- Licencia Qwen Community 1.0: https://huggingface.co/Qwen/Qwen3.8-Flash-Next/blob/main/LICENSE
- Pack GyroM del mismo autor: https://huggingface.co/BoxyFit/Groot-65B-A6B-GyroM
- Benchmark independiente citado (r/LocalLLM, u/dmr48, 2026-11-15): no disponible como enlace directo en la información proporcionada.
