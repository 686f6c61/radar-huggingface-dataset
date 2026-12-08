# GoForceX/Tsuzune-V0-Trials

## Resumen

Tsuzune-V0-Trials es un repositorio de archivo de pesos en formato GGUF publicado por el desarrollador GoForceX bajo licencia MIT. No se trata de un modelo único, sino de una colección de cinco subdirectorios que recogen las mejores variantes experimentales de la familia Tsuzune V0, una línea de modelos orientada a la reescritura de novelas web chinas para eliminar el llamado "estilo AI" (八股) y el "tono de traducción" (翻译腔). El modelo principal, qwen3.5-4b-v5, se construye sobre el checkpoint Qwen/Qwen3.5-4B-Base y cuenta con 4.628.569.635 parámetros totales según los safetensors del repositorio.

El objetivo del modelo es concreto: recibir un fragmento de ficción en chino y devolver una versión reescrita que conserve la trama y los personajes, pero que elimine fórmulas repetitivas, microacciones redundantes, construcciones de negación-afirmación y calcos del inglés. La variante V5 emplea una ruta de entrenamiento que combina SFT con WSD (decaimiento 1-sqrt), NEFTune, perturbación de entrada con un 10% de datos "sucios", Decay Model Soup y una etapa RPO-DPO con máscara de Levenshtein y tres puertas de control (HARPO). El resultado declarado es una tasa de copia literal de frases de alto cliché (HCR) de 0.000 y un error de edición medio (mean_jev) de 0.3097, por debajo del 0.3202 de la respuesta de referencia.

La relevancia actual del proyecto reside en su enfoque de despliegue en dispositivo (端侧): todos los pesos publicados son GGUF cuantizados, con variantes calibradas mediante imatrix que van de 2,6 GB a 4,3 GB, pensadas para ejecutarse en GPUs de consumo. La variante V5 conserva además los 15 tensores nativos de decodificación especulativa MTP (blk.32) del modelo base, lo que permite acelerar la inferencia con llama.cpp.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer denso (base Qwen3.5-4B-Base); variantes secundarias sobre MiniCPM5-2B-Base y Gemma-4 E4B/E2B |
| Parametros totales | 4.628.569.635 (variante principal qwen3.5-4b-v5) |
| Parametros activos | No aplica (modelo denso) |
| Longitud de contexto | 8192 tokens (contexto de inferencia recomendado en llama-server) |
| Tipos de cuantizacion | Q8_0, Q6_K (imatrix), Q5_K_M (imatrix), IQ4_NL (imatrix); Q5_K_M en variantes Gemma |
| Idiomas soportados | Chino (zh) |
| Licencia | MIT |
| Formato de pesos | GGUF (safetensors en el repositorio base según metadatos) |

## Arquitectura y entrenamiento

La variante principal se apoya en Qwen3.5-4B-Base, un transformer denso de aproximadamente 4,6 mil millones de parámetros. El autor declara haber conservado y ajustado conjuntamente los 15 tensores nativos de decodificación especulativa MTP (blk.32) del modelo base, lo que habilita el modo draft-mtp en llama.cpp. La ruta de entrenamiento V5 combina varias técnicas: SFT con decaimiento WSD (1-sqrt), NEFTune para regularizar embeddings, un 10% de perturbación con entradas "sucias", Decay Model Soup para promediar checkpoints y una etapa final de RPO-DPO con máscara de Levenshtein y tres puertas de control (HARPO), seleccionando ckpt-20 como punto de Pareto. El objetivo es un modelo de 0-CoT que genere directamente el texto reescrito sin pasos intermedios de razonamiento.

Las variantes secundarias siguen rutas distintas. La V3.1 introduce un formato de representación intermedia con etiquetas thought y plan como anclas de estado, más un DPO con margen controlado en 35 pasos. La variante minicpm5-2b-v3 usa MiniCPM5-2B-Base con SFT en etapa 1 y RPO-DPO en etapa 2, fusionando el LoRA con escala 0.30. Las variantes gemma4-e4b-v2 y gemma4-e2b-v2 son archivos de prueba sobre Gemma-4 E4B y E2B respectivamente. No se especifican en la información disponible el número exacto de tokens de entrenamiento ni la composición detallada del dataset.

## Capacidades

- Reescritura de ficción en chino: transforma fragmentos de novela web eliminando clichés, redundancias, microacciones vacías, calcos del inglés y construcciones de negación-afirmación.
- Generación directa sin cadena de pensamiento en la variante V5: produce el texto final sin etiquetas think, thought ni plan, lo que reduce la latencia y simplifica el filtrado en streaming.
- Preservación de contenido: mantiene trama, personajes y escenario; conserva etiquetas HTML/frontend, dialectos y diálogos en lenguas extranjeras presentes en el original.
- Decodificación especulativa nativa: los tensores MTP permiten acelerar la generación con llama.cpp mediante draft-mtp.
- Formato conversacional: plantilla ChatML estándar con un mensaje de usuario que prefija la instrucción de edición y el texto a reescribir.
- Modo con anclas de estado (variantes V3/V3.1): emite primero un contrato de edición global y un esqueleto por segmentos antes del texto reescrito.
- No se declaran capacidades de tool calling, function calling, agentes multi-paso, visión, audio ni matemáticas avanzadas.

## Casos de uso

- Reescritura editorial de novelas web: el modelo recibe un capítulo y devuelve una versión pulida que elimina fórmulas repetitivas; su entrenamiento específico en anti-cliché lo hace adecuado para editoriales digitales y plataformas de serialización.
- Preprocesado de manuscritos antes de publicación: integrado en un pipeline previo al editor humano, reduce el trabajo de corrección de estilo en textos generados o traducidos automáticamente.
- Despliegue en dispositivo para escritores: con la cuantización IQ4_NL (2,6 GB) o Q5_K_M (3,0 GB) cabe en GPUs de consumo de 8 GB, permitiendo reescritura local sin enviar manuscritos a servicios en la nube.
- Servicio de edición por lotes: con llama-server y los parámetros recomendados (-ngl 99 -fa on -c 8192) se puede procesar grandes volúmenes de fragmentos con un throughput declarado de ~65,8 tok/s en una RTX 4070 Laptop con MTP activado.
- Limpieza de traducciones automáticas: el modelo está entrenado para eliminar el tono de traducción, por lo que encaja en flujos de postedición de textos traducidos del inglés al chino.
- Filtrado y control de calidad: la métrica HCR (tasa de copia de frases de alto cliché) permite usar el modelo como reescritor de control en sistemas que detectan y corrigen salida estereotipada de otros LLM.
- Prototipado rápido de asistentes de escritura: la licencia MIT y el formato GGUF facilitan la integración en herramientas de escritorio y plugins de editores.

## Benchmarks y rendimiento

| Metrica | Resultado declarado | Referencia |
|---|---|---|
| mean_jev (12 fragmentos de máximo cliché) | 0.3097 | Respuesta de referencia: 0.3202 |
| HCR (tasa de copia de frases de alto cliché) | 0.000 | — |
| Throughput V5 Q8_0 con MTP (RTX 4070 Laptop) | ~65,8 tok/s | — |
| Throughput V3.1 (llama.cpp local) | ~44–50 tok/s | — |
| Throughput minicpm5-2b-v3 | ~78–86 tok/s | — |
| HCR minicpm5-2b-v3 (antes/después) | 66% → 28% | — |
| val_dirty medio minicpm5-2b-v3 | 0.330 | — |

No se han publicado resultados de benchmarks estándar (MMLU, HumanEval, GSM8K) en la información disponible.

## Requisitos de hardware

- VRAM estimada para inferencia: ~4,5–5 GB para Q8_0 (4,3 GB de pesos), ~3,5–4 GB para Q6_K (3,4 GB), ~3,2–3,8 GB para Q5_K_M (3,0 GB) y ~2,8–3,2 GB para IQ4_NL (2,6 GB), asumiendo contexto de 8192 tokens y overhead de KV cache.
- GPU recomendadas: RTX 4070 Laptop (medición declarada), RTX 3060 12 GB, RTX 4060 Ti 16 GB, RTX 4090; para servidor, A100 o H100 si se requiere mayor concurrencia.
- Cabe en GPU de consumo: sí, desde 8 GB de VRAM con las cuantizaciones Q5_K_M o IQ4_NL; Q8_0 requiere al menos 6 GB libres.
- Opciones de despliegue: llama.cpp (llama-server), Ollama y cualquier runtime compatible con GGUF; el repositorio declara endpoints_compatible.
- Parámetros de lanzamiento recomendados: -ngl 99 -fa on -c 8192 --spec-type draft-mtp --spec-draft-n-max 2.
- Muestreo recomendado V5: temperature 0.70, dynatemp_range 0.25, min_p 0.06, top_p 1.00, repeat_penalty 1.00.
- Latencia y throughput: ~65,8 tok/s en RTX 4070 Laptop para V5 Q8_0 con MTP; ~44–50 tok/s para V3.1; ~78–86 tok/s para MiniCPM5-2B V3.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Enfoque | Licencia | Formato |
|---|---|---|---|---|---|
| Tsuzune-V0 qwen3.5-4b-v5 | ~4,6 B | 8192 | Reescritura anti-cliché en chino | MIT | GGUF |
| Tsuzune-V0 minicpm5-2b-v3 | ~2 B | 8192 | Reescritura anti-cliché en chino | MIT | GGUF |
| Qwen3.5-4B-Base | ~4 B | no disponible | Modelo base generalista | no disponible | safetensors |
| MiniCPM5-2B-Base | ~2 B | no disponible | Modelo base generalista | no disponible | safetensors |

La comparación con modelos generalistas de la misma categoría no está disponible en la información proporcionada; los datos de rendimiento de los modelos base no se incluyen en la model card.

## Limitaciones y advertencias

- Especialización estrecha: el modelo está entrenado exclusivamente para reescritura de ficción en chino; su rendimiento en otras tareas (código, matemáticas, razonamiento general) no está documentado y probablemente sea deficiente.
- Monolingüe: solo declara soporte de chino (zh); no se garantiza calidad en otros idiomas.
- Riesgo de alucinación y deriva argumental: aunque la instrucción prohíbe añadir o alterar la trama, un modelo de este tamaño puede introducir detalles inconsistentes o inventar escenarios no presentes en el original.
- Contexto limitado a 8192 tokens: fragmentos largos deben dividirse, lo que puede romper la coherencia entre segmentos.
- Repositorio de pruebas: el nombre "Trials" y la estructura de archivo indican que son pesos experimentales, no una versión estable de producción.
- Sin datos de sesgos: no se documentan evaluaciones de sesgo de género, político o cultural.
- Licencia MIT: permite uso comercial y modificación, pero el autor no ofrece garantías ni soporte.
- Dependencia de llama.cpp: el aprovechamiento de MTP y de las cuantizaciones imatrix requiere versiones recientes de llama.cpp; otros runtimes pueden no soportar estas optimizaciones.
- Fecha de creación futura (2026-12-05) en los metadatos: conviene verificar la procedencia y el estado real del repositorio antes de usarlo en producción.

## Enlaces

- Repositorio en Hugging Face: https://huggingface.co/GoForceX/Tsuzune-V0-Trials
- Modelo base principal: https://huggingface.co/Qwen/Qwen3.5-4B-Base
- Modelo base de la variante 2B: https://huggingface.co/OpenBMB/MiniCPM5-2B-Base
- llama.cpp (runtime recomendado): https://github.com/ggml-org/llama.cpp
- No se han encontrado en la información proporcionada papers, blogs, demos ni repositorios adicionales del autor.
