# Lucasgitguy-co/K2-Horizon-4x0.9B-MoE-heretic-GGUF

## Resumen

K2-Horizon-4x0.9B-MoE-heretic-GGUF es la distribución en formato GGUF del modelo K2-Horizon-4x0.9B-MoE-heretic, un modelo de lenguaje de tipo mezcla de expertos (MoE) desarrollado por Lucasgitguy-co a partir del modelo denso K2-Horizon-0.9B de IFM. El modelo emplea una arquitectura denominada `k2-horizon` en llama.cpp, con 4 expertos por capa y enrutamiento top-1 mediante router softmax, sumando 3.060 millones de parámetros totales con 1.080 millones activos por token. Está pensado para generación de texto conversacional y razonamiento, con una ventana de contexto de 128K tokens extendida mediante YaRN.

La variante "heretic" hace referencia al proceso de abliteración aplicado con la herramienta Heretic de Philipp Emanuel Weidmann, que elimina en gran medida los rechazos del modelo base. Esto lo convierte en un modelo sin censura (uncensored) orientado a usos donde los rechazos del modelo original resultan limitantes. La licencia es Apache-2.0 y los idiomas declarados son inglés y chino.

Este repositorio concreto contiene exclusivamente los archivos cuantizados en GGUF para su uso con llama.cpp, no los pesos originales en safetensors. Es relevante porque permite ejecutar un modelo de 3B con contexto de 128K en hardware de consumo, aunque con la advertencia de que los cuatro expertos son casi idénticos al modelo denso de 0.9B, por lo que el comportamiento efectivo se aproxima al de un modelo denso de menos de 1B de parámetros.

## Especificaciones técnicas

| Parámetro | Valor |
|---|---|
| Arquitectura | `k2-horizon` (MoE, 4 expertos por capa, enrutamiento top-1, router softmax) |
| Parámetros totales | 3.060.266.496 (3,06B) |
| Parámetros activos | 1,08B por token |
| Longitud de contexto | 128K (YaRN) |
| Tipos de cuantización | BF16, Q8_0, Q6_K, Q5_K_M, Q4_K_M, Q4_K_S, Q3_K_M (Q2_K generado pero retirado) |
| Idiomas soportados | en, zh |
| Licencia | Apache-2.0 |
| Formato de pesos | GGUF (llama.cpp) |

## Arquitectura y entrenamiento

El modelo sigue una arquitectura de mezcla de expertos con 4 expertos por capa y enrutamiento top-1 mediante una función de compuerta softmax (`router_score_func: softmax`). El modelo base procede de K2-Horizon-0.9B de IFM, que incluye checkpoints de aprendizaje por refuerzo (RL). Los cuatro expertos se construyeron a partir de esos checkpoints de RL de IFM, que difieren del checkpoint `main` en aproximadamente el 0,05% de sus pesos, lo que da lugar a expertos casi idénticos entre sí.

Sobre esa base se aplicó abliteración con la herramienta Heretic para eliminar los rechazos, dando lugar a la variante "heretic". El modelo es de razonamiento: genera etiquetas think antes de responder, y con `--jinja` en llama-server el pensamiento se devuelve en el campo `reasoning_content` y la respuesta en `content`. La conversión a GGUF se realizó con `convert_hf_to_gguf.py` de llama.cpp (commit a4d4f2f) y la cuantización con `llama-quantize` de llama.cpp 0.9.0. No se dispone de datos sobre el número de tokens de entrenamiento ni sobre la composición del dataset.

## Capacidades

- Generación de texto conversacional multi-turno.
- Razonamiento explícito mediante etiquetas think antes de la respuesta final.
- Soporte de plantilla de chat embebida, compatible con `--jinja` en llama.cpp.
- Razonamiento separado en `reasoning_content` y respuesta en `content` al usar llama-server.
- Capacidades multilingües limitadas a inglés y chino.
- Modelo sin censura: los rechazos se han eliminado en gran medida (3 de cada 100 en el conjunto de prueba de Heretic para el modelo bf16).
- No se documenta soporte de tool calling, function calling, agentes, visión ni audio en la información disponible.

## Casos de uso

- Razonamiento matemático breve en local: el modelo resuelve operaciones simples como 17*3 mostrando el razonamiento en `reasoning_content` y la respuesta en `content`, útil para asistentes de cálculo integrados en aplicaciones de escritorio.
- Generación de texto creativo sin restricciones: al estar abliterado, resulta adecuado para escritura de ficción o contenido donde el modelo base rechazaría peticiones, siempre bajo responsabilidad del usuario.
- Asistente conversacional en inglés o chino sobre hardware de consumo: con cuantización Q5_K_M (2,18 GB) puede ejecutarse en portátiles y equipos sin GPU dedicada mediante llama.cpp.
- Procesamiento de documentos largos: la ventana de 128K tokens con YaRN permite resumir o analizar textos extensos en una sola pasada, dentro de las limitaciones de un modelo de 1,08B activos.
- Experimentación con arquitecturas MoE: sirve como banco de pruebas para estudiar el comportamiento de un MoE con expertos casi idénticos frente a su base densa, comparando perplejidad y divergencia KL entre cuantizaciones.
- Despliegue de servidor compatible con OpenAI: mediante `llama-server` se expone un endpoint `/v1/chat/completions` que permite integrar el modelo en aplicaciones existentes que ya consumen la API de OpenAI.
- Evaluación de cuantizaciones: el repositorio incluye mediciones de perplejidad y KLD por cuantización, útil para quienes necesitan elegir el equilibrio entre tamaño y fidelidad en producción.

## Benchmarks y rendimiento

La model card proporciona mediciones de perplejidad y divergencia KL frente a BF16, no benchmarks estándar como MMLU o HumanEval. Se presentan a continuación los datos disponibles:

| Archivo | Tamaño | Perplejidad | KLD vs BF16 | Mismo token top | Notas |
|---|---|---|---|---|---|
| BF16 | 6,12 GB | 5,371 | 0 | 100% | referencia, sin pérdida |
| Q8_0 | 3,25 GB | 5,377 (+0,1%) | 0,0010 | 98,7% | casi sin pérdida |
| Q6_K | 2,51 GB | 5,399 (+0,6%) | 0,0099 | 95,7% | muy cercano a BF16 |
| Q5_K_M | 2,18 GB | 5,434 (+1,2%) | 0,0320 | 92,6% | recomendado |
| Q4_K_M | 1,87 GB | 5,745 (+7,0%) | 0,1189 | 87,0% | pérdida apreciable |
| Q4_K_S | 1,76 GB | 5,906 (+10,0%) | 0,1381 | 85,9% | pérdida apreciable |
| Q3_K_M | 1,49 GB | 6,763 (+26,0%) | 0,2998 | 79,2% | pérdida elevada, solo si la memoria es muy escasa |

Las mediciones se realizaron con `llama-perplexity --kl-divergence` sobre 40 fragmentos de 512 tokens de texto técnico en inglés (README y documentación de llama.cpp). La cuantización Q2_K se generó pero se retiró por su perplejidad de 28,9 (5,4 veces la de BF16) y solo un 50% de coincidencia en el token top. No se han publicado resultados de benchmarks estándar en la información disponible.

## Requisitos de hardware

- VRAM estimada para inferencia: aproximadamente 2,2 GB para Q5_K_M, 1,9 GB para Q4_K_M y 1,5 GB para Q3_K_M, más el espacio para el contexto KV según la longitud de secuencia.
- GPU recomendadas: cualquier GPU con al menos 2-3 GB de VRAM para las cuantizaciones pequeñas; no se especifican modelos concretos en la información disponible.
- Cabe en GPU de consumo: sí, las cuantizaciones Q5_K_M y Q4_K_M caben en GPUs de gama baja y en equipos con memoria unificada. Las pruebas se realizaron únicamente en un Apple M4 con Metal.
- Opciones de despliegue: llama.cpp 0.9.0 (build 12110) o superior, mediante `llama-cli` y `llama-server`. Ollama, LM Studio y otras aplicaciones basadas en llama.cpp solo funcionarán cuando incluyan una versión de llama.cpp con soporte para `k2-horizon`; ninguna fue probada.
- Latencia y throughput: no disponibles en la información proporcionada.

## Comparativa con modelos similares

No se dispone de datos de benchmarks comparativos con otros modelos en la información proporcionada. A continuación se comparan características estructurales con alternativas de la misma categoría:

| Modelo | Parámetros | Activos | Contexto | Licencia | Formato |
|---|---|---|---|---|---|
| K2-Horizon-4x0.9B-MoE-heretic | 3,06B | 1,08B | 128K | Apache-2.0 | GGUF |
| K2-Horizon-0.9B (base denso de IFM) | 0,9B | 0,9B | no disponible | Apache-2.0 | safetensors |
| Qwen2.5-1.5B-Instruct | 1,5B | 1,5B | 32K | Apache-2.0 | safetensors, GGUF |

La comparación con Qwen2.5-1.5B-Instruct se incluye como referencia de tamaño y licencia, pero no se dispone de mediciones de rendimiento que permitan contrastar capacidades. El modelo base denso de IFM es el comparable más directo, dado que los cuatro expertos del MoE derivan de sus checkpoints de RL.

## Limitaciones y advertencias

- Expertos casi idénticos: los cuatro expertos difieren del checkpoint `main` en aproximadamente el 0,05% de los pesos, por lo que el modelo se comporta casi exactamente como el denso de 0,9B base, pero con 3 veces su tamaño. El coste computacional y de memoria no se traduce en una ganancia proporcional de capacidad.
- Arquitectura nueva: versiones antiguas de llama.cpp fallan con `unknown model architecture: 'k2-horizon'`. Es necesario llama.cpp 0.9.0 (build 12110) o superior.
- Compatibilidad limitada: Ollama, LM Studio y otras aplicaciones basadas en llama.cpp no fueron probadas y solo funcionarán cuando incluyan soporte para `k2-horizon`.
- Modelo sin censura: los rechazos se han eliminado en gran medida (3 de cada 100 en el conjunto de prueba de Heretic para el bf16). El usuario es responsable del uso que haga de las salidas.
- Sensibilidad a la cuantización: con solo 1,08B parámetros activos, el modelo pierde fidelidad rápidamente por debajo de Q5_K_M. Q4_K_M ya presenta un 7% de aumento de perplejidad y Q3_K_M un 26%.
- Idiomas limitados: solo inglés y chino; no se garantiza un rendimiento adecuado en castellano.
- Riesgo de alucinación: no se documenta, pero es esperable en un modelo de menos de 1B de parámetros activos.
- Datos de rechazo y ARC-Easy solo disponibles para el modelo bf16; las cuantizaciones se midieron únicamente con perplejidad y KLD.
- Pruebas realizadas solo en Apple M4 (Metal); no hay datos de rendimiento en otras plataformas.

## Enlaces

- Repositorio GGUF: https://huggingface.co/Lucasgitguy-co/K2-Horizon-4x0.9B-MoE-heretic-GGUF
- Modelo base: https://huggingface.co/Lucasgitguy-co/K2-Horizon-4x0.9B-MoE-heretic
- Modelo denso original de IFM: https://huggingface.co/IFM
- Heretic (abliteración): https://github.com/p-e-w/heretic
- llama.cpp: https://github.com/ggml-org/llama.cpp
