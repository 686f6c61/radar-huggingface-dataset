# kingjones777/Qwen3.6-27B-CoupledWelfare-Curiosity-SuperRoc-GGUF

## Resumen

Qwen3.6-27B-CoupledWelfare-Curiosity-SuperRoc-GGUF es una cuantización en formato GGUF con precisión ROCm-FP4 del modelo base Bioaligned/Qwen3.6-27B-CoupledWelfare-Curiosity, publicada por el usuario kingjones777. No se trata de un modelo entrenado desde cero, sino de un artefacto de despliegue optimizado para ejecutarse en la NPU/GPU integrada de los chips AMD Strix Halo (Ryzen AI Max+ 395, arquitectura gfx1151) mediante el motor de inferencia local Super Roc.

El modelo base pertenece a la familia Qwen3.6 con aproximadamente 26,9 mil millones de parámetros en pesos completos, y esta variante cuantizada ocupa 15,1 GB en disco. Su interés práctico radica en que permite ejecutar un modelo de ~27B con una ventana de contexto de 131.072 tokens en hardware de consumo con memoria unificada (hasta 128 GB en el Ryzen AI Max+ 395), algo que normalmente exige GPUs de datacenter.

La ficha se centra en el artefacto GGUF y su ecosistema de despliegue (Super Roc, Lemonade, ROCmFPX). Los detalles de entrenamiento, composición del dataset y benchmarks del modelo base no están disponibles en la información proporcionada.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer (familia Qwen3.6; detalles específicos no disponibles) |
| Parametros totales | 26.895.998.464 (~26,9B) |
| Parametros activos | No disponible (no se indica que sea MoE) |
| Longitud de contexto | 131.072 tokens (configurado en la orden de ejemplo de Super Roc) |
| Tipos de cuantizacion | ROCm-FP4 (archivo Q4_0-ROCmFP4-FAST-imatrix.gguf) |
| Idiomas soportados | No disponible |
| Licencia | apache-2.0 |
| Formato de pesos | GGUF (cuantización ROCm-FP4) |

## Arquitectura y entrenamiento

No se dispone de información sobre la arquitectura interna del modelo base Qwen3.6-27B-CoupledWelfare-Curiosity más allá de su pertenencia a la familia Qwen3.6 y su tamaño de ~27B parámetros. Tampoco se documentan el número de tokens de entrenamiento, la composición del dataset ni si se aplicaron técnicas de alineamiento como RLHF o DPO.

El artefacto aquí descrito es una cuantización: el autor aplica el formato ROCm-FP4 de ROCmFPX sobre el modelo base y genera un GGUF con cuantización Q4_0 e imatrix (matriz de importancia) para preservar calidad. Según la model card, la perplejidad medida sobre un documento técnico en inglés de 11.000 tokens con contexto de 4096 es de 6,47, frente a 6,40 del Q4_K_M estándar del mismo modelo, lo que indica una degradación mínima por la cuantización. El build está específicamente optimizado para Super Roc 0.20.0 en Strix Halo, con soporte experimental para otras GPUs AMD RDNA 3, RDNA 3.5 y RDNA 4.

## Capacidades

- Generación de texto conversacional (pipeline text-generation, tag conversational).
- Modo de razonamiento opcional: la model card indica que el pensamiento se controla por petición con `chat_template_kwargs.enable_thinking` (etiquetas think desactivables).
- Soporte de tool calling: la model card reporta 7/8 llamadas correctas en modo required y 7/8 en modo auto.
- Caché de prompt: se midió reutilización de 6.961 de 6.985 tokens en el segundo turno.
- Ventana de contexto larga de hasta 131.072 tokens.
- Generación de código: se reportan 13,8 tok/s de media en dos prompts de código.
- Capacidades multilingües: no disponible en la información proporcionada.
- Visión, audio u otras modalidades: no disponible.

## Casos de uso

- Asistente local de programación en un Ryzen AI Max+ 395: el modelo puede ejecutarse íntegramente en la memoria unificada del chip con 131.072 tokens de contexto, permitiendo analizar repositorios completos y mantener conversaciones largas sin salir del equipo.
- Agentes con tool calling en local: la tasa de 7/8 llamadas correctas en modo required y auto permite construir flujos de agente que invocan funciones (búsqueda, cálculo, APIs) sin depender de la nube.
- Procesamiento de documentos técnicos extensos: con 131K de contexto y perplejidad de 6,47 en documentos técnicos en inglés, es adecuado para resumir, extraer y responder preguntas sobre manuales o papers de decenas de miles de tokens.
- Chat multi-turno con caché de prompt: la reutilización de casi todo el prompt en el segundo turno (6.961/6.985 tokens) reduce el coste de conversaciones largas, útil en atención al cliente o asistentes de soporte internos.
- Entorno de desarrollo con Lemonade: la integración documentada (`lemonade pull` y `lemonade chat`) permite usar el modelo desde una interfaz de chat local sin configurar manualmente el servidor de inferencia.
- Evaluación de cuantizaciones ROCm-FP4: investigadores que comparan la calidad de Q4_0-ROCmFP4 frente a Q4_K_M pueden usar este artefacto como referencia reproducible con perplejidad documentada.
- Investigación sobre modelos "Bioaligned" y variantes de alineamiento: el modelo base forma parte de la serie CoupledWelfare-Curiosity, por lo que esta cuantización facilita su estudio en hardware de consumo.

## Benchmarks y rendimiento

La model card no publica benchmarks estándar (MMLU, HumanEval, GSM8K, etc.). Los únicos datos de rendimiento disponibles son métricas de inferencia y perplejidad:

| Metrica | Valor |
|---|---|
| Perplejidad (documento técnico 11K, contexto 4096) | 6,47 (Q4_K_M del mismo modelo: 6,40) |
| Tiempo de carga | 5 s |
| Prompt tok/s (p1k) | 534,5 |
| Prompt tok/s (p8k) | 516,5 |
| Generación tok/s (p1k) | 16,11 |
| Generación tok/s (p8k) | 49,06 |
| Generación de código tok/s | 13,8 (media de 2 prompts) |
| Tool calls (required / auto) | 7/8 / 7/8 |
| Caché de prompt turno 2 | 6.961 / 6.985 tokens |
| Contexto cargado | 131.072 tokens |

Medido en Ryzen AI Max+ 395, 128 GB, Super Roc 0.20.0, una petición a la vez, el 2026-11-23. No se han publicado resultados de benchmarks de calidad (MMLU, HumanEval, GSM8K) en la información disponible.

## Requisitos de hardware

- VRAM/memoria estimada: el archivo GGUF ocupa 15,1 GB; se necesita al menos esa cantidad de memoria para cargarlo completo. En Strix Halo se usa memoria unificada del sistema (hasta 128 GB).
- GPU recomendadas: Ryzen AI Max+ 395 (gfx1151) es el objetivo principal y el único con velocidades medidas. Hay un build de vista previa para RDNA 3 (gfx1100, gfx1101, gfx1102, gfx1103), RDNA 3.5 (gfx1150, gfx1152) y RDNA 4 (gfx1200, gfx1201), sin velocidades publicadas.
- GPU de consumo: cabe en GPUs con 16 GB o más de VRAM si el backend soporta ROCm-FP4; en GPUs con menos memoria el motor puede mantener algunas capas en memoria del sistema a menor velocidad.
- Opciones de despliegue: Super Roc (motor principal, con servidor OpenAI-compatible en `superroc serve`), Lemonade (integrado vía `llamacpp.rocm_bin`), y builds de ROCmFPX para llama.cpp/ggml.
- Latencia y throughput: 534,5 tok/s de prompt y 16,11 tok/s de generación con p1k en Ryzen AI Max+ 395; 49,06 tok/s de generación con p8k; carga en 5 s. El drafter de decodificación especulativa está desactivado en las mediciones.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Licencia | Disponibilidad |
|---|---|---|---|---|
| Qwen3.6-27B-CoupledWelfare-Curiosity-SuperRoc-GGUF (esta ficha) | ~26,9B | 131.072 | apache-2.0 | GGUF ROCm-FP4 para Super Roc |
| Bioaligned/Qwen3.6-27B-CoupledWelfare-Curiosity (base) | ~26,9B | No disponible | No disponible | Pesos originales en HF |
| Q4_K_M estándar del mismo modelo | ~26,9B | No disponible | apache-2.0 (según este repo) | GGUF Q4_K_M para llama.cpp |

No se dispone de información sobre otros modelos comparables de la misma categoría en la documentación proporcionada. La comparación más directa es con el modelo base y con la cuantización Q4_K_M estándar, donde esta variante muestra una perplejidad de 6,47 frente a 6,40, es decir, una diferencia de 0,07 puntos.

## Limitaciones y advertencias

- El artefacto está optimizado específicamente para Super Roc en Strix Halo; en otras GPUs AMD el soporte es experimental y no hay velocidades publicadas.
- Solo se ha medido con una petición a la vez; no hay datos de concurrencia ni de throughput agregado.
- La cuantización Q4_0-ROCmFP4 introduce una degradación ligera de calidad (perplejidad 6,47 frente a 6,40 del Q4_K_M).
- No hay datos sobre sesgos, idiomas soportados ni comportamiento multilingüe.
- No se han publicado benchmarks de calidad estándar (MMLU, HumanEval, etc.), por lo que no se puede comparar objetivamente con otros modelos de su tamaño.
- La licencia apache-2.0 figura en los metadatos del repo, pero no se documentan restricciones adicionales del modelo base Bioaligned/Qwen3.6-27B-CoupledWelfare-Curiosity.
- El modo de razonamiento (etiquetas think) está desactivado por defecto en la orden de ejemplo; debe activarse por petición con `chat_template_kwargs.enable_thinking`.
- El modelo base pertenece a una serie experimental ("CoupledWelfare-Curiosity") de la que no se documentan detalles de entrenamiento ni evaluación.
- Riesgo de alucinación: no se han publicado evaluaciones de fiabilidad; como cualquier modelo de lenguaje, puede generar contenido incorrecto.

## Enlaces

- Repositorio Hugging Face: https://huggingface.co/kingjones777/Qwen3.6-27B-CoupledWelfare-Curiosity-SuperRoc-GGUF
- Modelo base: https://huggingface.co/Bioaligned/Qwen3.6-27B-CoupledWelfare-Curiosity
- Motor Super Roc: https://github.com/kingjones30/superroc
- Builds AMD Preview 1: https://github.com/kingjones30/superroc/releases/tag/amd-preview-1
- Issue de reporte de compatibilidad AMD: https://github.com/kingjones30/superroc/issues/4
- Documentación de Lemonade: https://github.com/kingjones30/superroc/blob/main/docs/LEMONADE.md
- ROCmFPX: https://github.com/charlie12345/ROCmFPX
