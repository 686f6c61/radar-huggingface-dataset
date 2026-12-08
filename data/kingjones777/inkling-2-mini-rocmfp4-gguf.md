# kingjones777/Inkling-2-Mini-ROCmFP4-GGUF

## Resumen

Inkling 2 Mini ROCmFP4 es una cuantización GGUF del modelo thinkingmachines/Inkling-2-Mini, un modelo mixto de expertos (MoE) con visión de 26.070.385.152 parámetros totales (aproximadamente 26,4B) y unos 3,4B parámetros activos por token. El autor de esta build es kingjones777, y su propósito es específico: ofrecer una versión optimizada para el hardware AMD Strix Halo (Ryzen AI Max+ 395, Radeon 8060S, gfx1151) mediante el motor de inferencia Super Roc.

La innovación principal de esta ficha no está en el modelo base, sino en el formato de cuantización ROCmFP4, un tipo de tensor propio de Super Roc que no carga en otros motores como llama.cpp u Ollama. El archivo combina expertos y proyecciones de atención en ROCmFP4, embeddings y cabecera de salida en Q8_0, y controladores de bucle, router y normas en F32, dando un GGUF de 15,26 GB.

Su relevancia actual radica en que permite ejecutar un modelo multimodal MoE de 26B con contexto de 65.536 tokens y decodificación especulativa (drafters DFlash2 y DSpark) en una APU consumer con memoria unificada de 128 GB, con velocidades medidas de generación de hasta 63,6 tok/s en prompts cortos. Es un caso de optimización vertical para un hardware concreto, no una build de propósito general.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Mixture-of-Experts con bucle (looped MoE) y visión; transformer multimodal image-text-to-text |
| Parametros totales | 26.070.385.152 (26,4B) |
| Parametros activos | Aproximadamente 3,4B |
| Longitud de contexto | 65.536 tokens (configurado en el comando de servicio; la build anterior usaba 32.768) |
| Tipos de cuantizacion | ROCmFP4 (expertos y proyecciones de atención), Q8_0 (embeddings, cabecera de salida, proyecciones pequeñas), F32 (controladores de bucle, router, normas) |
| Idiomas soportados | no disponible |
| Licencia | Apache 2.0 |
| Formato de pesos | GGUF (archivo `Inkling-2-Mini-Q4_0-ROCmFP4-A4H8X.gguf`, 15,26 GB, sha256 `a0e30fb56ca742a32413832316c53497676018ff4cd9e6463f365d4c0fee66e4`) |

## Arquitectura y entrenamiento

El modelo base, thinkingmachines/Inkling-2-Mini, es un MoE con mecanismo de bucle (looped mixture-of-experts) que incorpora un codificador visual, según indica la model card de esta build. La arquitectura concreta del transformer subyacente, el número de capas, el número de expertos y el esquema de enrutamiento no se detallan en la información proporcionada. Tampoco se especifican los datos de entrenamiento: número de tokens, composición del dataset, ni si hubo fases de RLHF o DPO. Todo ello debe consultarse en la model card del modelo base, que no está incluida en esta ficha.

La contribución técnica de esta build es la cuantización ROCmFP4 A4H8X para gfx1151, junto con el soporte del motor Super Roc para decodificación especulativa con dos drafters distintos (DFlash2, de 537.695.136 bytes, y DSpark, de 402.278.560 bytes) y un proyector de visión F16 de 639.348.160 bytes. El motor aplica una "receta tuned" que activa fusiones de MoE, atención con bordes rápidos, paralelización QK y plegado de cuantización, entre otras optimizaciones. La decodificación especulativa solo se aplica a peticiones greedy (temperatura 0); las peticiones con muestreo se ejecutan sin drafting.

## Capacidades

- Generación de texto conversacional multi-turno, con soporte de plantilla de chat y parámetro de fuerza de razonamiento (`reasoning_strength`).
- Entrada de imágenes mediante el proyector de visión mmproj-F16, con pipeline image-text-to-text.
- Razonamiento y generación de código, evidenciado por los benchmarks internos de prompts de resumen, prosa y código.
- Decodificación especulativa con drafters DFlash2 y DSpark, que acelera la generación greedy sin alterar la salida (15 de 15 respuestas idénticas con y sin drafter).
- Contexto largo de hasta 65.536 tokens, con procesamiento de prompt medido hasta 38.543 tokens.
- Capacidades multilingües: no disponibles en la información proporcionada.
- Tool calling y function calling: no disponible en la información proporcionada.
- Capacidades de agente y razonamiento multi-paso: no disponible en la información proporcionada.

## Casos de uso

- Asistente conversacional local en estación de trabajo AMD Strix Halo: el modelo se sirve con Super Roc y contexto de 65.536 tokens, lo que permite mantener conversaciones largas con historial extenso en una APU con 128 GB de memoria unificada, sin depender de GPU dedicada.
- Análisis de documentos e imágenes en local: con el proyector de visión cargado, se pueden enviar capturas, diagramas o páginas escaneadas junto a preguntas de texto, adecuado para entornos con requisitos de privacidad donde no se quiere enviar contenido a la nube.
- Generación de código en flujos de desarrollo: los benchmarks internos incluyen peticiones de código sostenidas a 2.153-2.182 tokens con 52,7 tok/s usando DFlash2, lo que lo hace viable como autocompletado o generación de funciones en un IDE local.
- Resumen de textos largos: con procesamiento de prompt de 1.804,7 tok/s a 38.543 tokens, es adecuado para resumir informes o transcripciones extensas en una sola pasada dentro de la ventana de contexto.
- Prototipado de agentes con razonamiento controlado: el parámetro `reasoning_strength` permite desactivar el razonamiento extendido para respuestas rápidas o activarlo para tareas que lo requieran, útil en pipelines de evaluación de agentes.
- Servicio de inferencia compatible con endpoints: la etiqueta `endpoints_compatible` y el servidor `superroc serve llm` permiten exponer el modelo como API compatible con clientes OpenAI, integrándolo en aplicaciones existentes.
- Experimentación con decodificación especulativa: investigadores pueden comparar DFlash2 y DSpark sobre el mismo modelo y hardware, con métricas reproducibles de tok/s y verificación de equivalencia greedy.

## Benchmarks y rendimiento

Rendimiento medido en AMD Ryzen AI Max+ 395 (Radeon 8060S, gfx1151), 128 GB, ROCm 7.2.4, una petición a la vez, temperatura 0, caché de prompt fría, receta tuned y reasoning strength none. Generación en tok/s, media de 3 ejecuciones:

| Prompts | Sin drafter | DSpark | DFlash2 |
|---|---:|---:|---:|
| Nueve prompts cortos, 25-32 tokens, hasta 512 generados (media) | 46,8 | 56,4 | 63,6 |
| Resumen, prosa y código sobre 2.153-2.182 tokens, 256 generados | 43,8 | 51,6 | 52,7 |
| Los mismos tres sobre 9.670-9.699 tokens, 256 generados | 42,0 | 47,5 | 48,7 |

Procesamiento de prompt con drafter DSpark cargado (release 0.22.7), 256 tokens generados, media de 2 ejecuciones:

| Tokens de prompt | 0.22.7 | 0.22.5 | 0.22.4 |
|---:|---:|---:|---:|
| 2.166 | 1.997,4 tok/s | 1.878,5 tok/s | 1.701,7 tok/s |
| 9.683 | 2.016,9 tok/s | 1.863,6 tok/s | 1.689,0 tok/s |
| 38.543 | 1.804,7 tok/s | 1.638,5 tok/s | 1.472,8 tok/s |

No se han publicado resultados de benchmarks estándar (MMLU, HumanEval, GSM8K) en la información disponible.

## Requisitos de hardware

- VRAM/memoria: el GGUF pesa 15,26 GB; con el proyector de visión (639 MB) y un drafter (402-538 MB) el consumo total ronda los 16,3 GB. En Strix Halo se usa memoria unificada de 128 GB.
- GPU objetivo: AMD Ryzen AI Max+ 395 con Radeon 8060S (gfx1151), ROCm 7.2.4. No hay datos de funcionamiento en otras GPU.
- GPU consumer: no cabe en GPU consumer de 8-16 GB de VRAM dedicada; está diseñado para APU con memoria unificada grande.
- Motor de despliegue: exclusivamente Super Roc (release 0.22.7 o superior); no carga en llama.cpp, Ollama, vLLM ni TGI. Los drafters y el proyector de visión provienen de otros repositorios (loom-fun y unsloth).
- Throughput medido: 42-63,6 tok/s de generación según drafter y longitud de prompt; 1.804-2.017 tok/s de procesamiento de prompt.
- Limitación del motor: `--prompt-lookup` se rechaza al cargar (`inkling2_loop does not support --prompt-lookup yet`). Las releases anteriores a 0.22.6 podían calcular mal parte del prompt si otro programa usaba la GPU a la vez.

## Comparativa con modelos similares

| Modelo | Parámetros | Activos | Contexto | Licencia | Formato/motor |
|---|---|---|---|---|---|
| Inkling 2 Mini ROCmFP4 (esta build) | 26,4B | ~3,4B | 65.536 | Apache 2.0 | GGUF ROCmFP4 / Super Roc |
| thinkingmachines/Inkling-2-Mini (base) | 26,4B | ~3,4B | no disponible | Apache 2.0 | safetensors / transformers |
| unsloth/Inkling-2-Mini-GGUF | 26,4B | ~3,4B | no disponible | Apache 2.0 | GGUF estándar / llama.cpp |
| loom-fun/Inkling-2-Mini-inco-dflash2-GGUF | no disponible | no disponible | no disponible | no disponible | GGUF drafter / Super Roc |

La comparativa se limita a variantes del mismo modelo base, ya que la información proporcionada no incluye modelos de otros desarrolladores con los que contrastar rendimiento. No hay datos de benchmarks comparativos entre estas variantes más allá de las métricas de velocidad de esta build.

## Limitaciones y advertencias

- Dependencia exclusiva de Super Roc: el formato ROCmFP4 no es portable; no se puede usar en llama.cpp, Ollama, vLLM ni TGI, lo que limita su despliegue a hardware AMD gfx1151.
- Versión mínima del motor: requiere Super Roc 0.22.7 o posterior; las releases anteriores a 0.22.6 podían calcular mal parte del prompt con uso concurrente de GPU.
- Decodificación especulativa solo en greedy: las peticiones con muestreo se ejecutan sin drafter, por lo que la aceleración no aplica a flujos con temperatura mayor que cero.
- Sin soporte de `--prompt-lookup`, lo que limita ciertas optimizaciones de caché de prompt.
- Idiomas soportados no documentados en la información disponible; no se puede garantizar calidad multilingüe.
- Sesgos conocidos y riesgo de alucinación: no documentados en la información proporcionada; aplican los del modelo base, no evaluados aquí.
- Licencia Apache 2.0 permite uso comercial, pero el ecosistema de drafters y proyector de visión proviene de repositorios de terceros cuyas licencias no se detallan en esta información.
- Los benchmarks de velocidad son internos del autor y específicos de una única configuración de hardware; no son comparables con evaluaciones estándar de calidad.
- Cambios de redondeo en la receta tuned de 0.22.5 pueden alterar respuestas respecto a 0.22.4 (ratio de perplejidad 0,9997 y 1,0004 en dos textos de 4K).

## Enlaces

- Repositorio Hugging Face: https://huggingface.co/kingjones777/Inkling-2-Mini-ROCmFP4-GGUF
- Modelo base: https://huggingface.co/thinkingmachines/Inkling-2-Mini
- Motor Super Roc: https://github.com/kingjones30/superroc
- Releases de Super Roc: https://github.com/kingjones30/superroc/releases
- Drafter DFlash2: https://huggingface.co/loom-fun/Inkling-2-Mini-inco-dflash2-GGUF
- Drafter DSpark y proyector de visión: https://huggingface.co/unsloth/Inkling-2-Mini-GGUF
