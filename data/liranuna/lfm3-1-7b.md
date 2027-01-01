# LiraNuna/LFM3-1.7B

## Resumen
LFM3-1.7B es un ajuste fino de tipo *drop-in* en precisión `bf16` sobre el modelo base LiquidAI/LFM3-1.7B, publicado por el usuario LiraNuna en Hugging Face. El objetivo declarado es mejorar el comportamiento de razonamiento conciso, reducir bucles de generación, limpiar el formato de salida y reforzar capacidades de código, matemáticas, seguimiento de instrucciones y uso de herramientas en entornos agénticos, sin alterar el modelo base más allá del ajuste fino. La arquitectura subyacente es la de LFM3 de Liquid AI, un transformer híbrido con capas `ShortConv`, con 1.728.801.536 parámetros totales y soporte declarado para contexto largo de hasta 128K tokens.

El modelo se distribuye en formato `safetensors` para `transformers` y en una colección separada de cuantizaciones GGUF (`BF16`, `Q8_0`, `Q6_K`, `Q5_K_M`, `Q4_K_M`). Su relevancia actual radica en que el autor reporta mejoras verificadas sobre el modelo base en un conjunto amplio de benchmarks públicos y en un paquete de evaluación *holdout* no visto, incluyendo HumanEval, IFEval, AIME 2024/2025, GSM8K y tareas de llamada a herramientas. La licencia es `lfm1.0` (etiquetada como `other`), por lo que su uso comercial requiere revisar los términos del titular de la licencia.

## Especificaciones tecnicas
| Parametro | Valor |
|---|---|
| Arquitectura | Transformer híbrido LFM3 con capas `ShortConv` (modelo base: LiquidAI/LFM3-1.7B) |
| Parametros totales | 1.728.801.536 |
| Parametros activos | No disponible (no se indica que sea MoE) |
| Longitud de contexto | Hasta 128K tokens en tareas de recuperación de contexto largo (según la model card) |
| Tipos de cuantizacion | `BF16`, `Q8_0`, `Q6_K`, `Q5_K_M`, `Q4_K_M` (disponibles en LiraNuna/LFM3-1.7B-GGUF) |
| Idiomas soportados | `en` (inglés); la model card reporta puntuaciones multilingües en MGSM (es, zh, de) pero el campo de idiomas declarado es solo inglés |
| Licencia | `lfm1.0` (etiquetada como `other`) |
| Formato de pesos | `safetensors` (transformers, con `trust_remote_code=True` y `transformers==5.23.0`) y GGUF |

## Arquitectura y entrenamiento
El modelo hereda la arquitectura LFM3 de Liquid AI, descrita en la model card como un transformer híbrido con capas `ShortConv`. El ajuste fino declara mantener intactos el 100% de las capas `ShortConv`, las capas de normalización, los embeddings y las capas inferiores (`L00–L05`), lo que sugiere una intervención limitada a capas superiores y a la cabeza de salida. Se distribuye con código personalizado (`custom_code`), lo que exige `trust_remote_code=True` al cargar con `transformers`.

No se proporcionan detalles sobre el número de tokens de entrenamiento, la composición del dataset ni si se emplearon técnicas como RLHF o DPO. La model card sí documenta una evaluación exhaustiva sobre aproximadamente 16.000 ítems de benchmarks públicos y un paquete *holdout* de 10 suites (`n = 2.813`), con la afirmación de ausencia de contaminación de benchmarks. También se reporta una mejora de perplejidad en WikiText-2 (`16.77` frente a `16.78` del modelo base) y una reducción sustancial de bucles de generación y de relleno no solicitado.

## Capacidades
- Generación de texto conversacional en inglés con formato limpio y respuestas concisas.
- Razonamiento matemático de competición (AIME 2024/2025, AMC 2023) y aritmética simbólica (GSM-Symbolic).
- Generación de código y razonamiento de ejecución (HumanEval, MBPP, MBPP+, CRUXEval-O/CRUXEval-I, MultiPL-E en TypeScript y Ruby).
- Seguimiento de instrucciones estrictas (IFEval, IFBench) y razonamiento de sentido común (MuSR, BBH, FOLIO, DROP).
- Llamada a herramientas y funciones (BFCL Core-4, JSONSchemaBench) con salida JSON validada.
- Comportamiento agéntico multiturno en tareas de terminal y ficheros sobre contexto de 64K.
- Modo de razonamiento con etiquetas think, con reducción declarada de tokens de razonamiento frente al modelo base.
- Recuperación de información en contexto largo hasta 128K tokens.
- Capacidad multilingüe parcial evaluada en MGSM (español, chino, alemán), aunque el idioma declarado oficialmente es solo inglés.
- No se declaran capacidades de visión, audio ni multimodalidad.

## Casos de uso
- Atención al cliente automatizada: el modelo gestiona conversaciones multiturno con hasta 128K tokens de contexto y mantiene formato limpio sin relleno no solicitado, lo que reduce costes de tokens en producción.
- Generación de código en pipelines de CI/CD: con HumanEval reportado en 93,29% y soporte de tool calling, puede integrarse en tareas de generación de parches, documentación de funciones (docstrings de una línea) y comprobaciones automáticas.
- Agentes de terminal y manipulación de ficheros: el modelo reporta 6/8 tareas superadas en un entorno agéntico multiturno de 64K con un 35,9% menos de tokens generados que el modelo base y cero alucinaciones de rutas.
- Tutoría matemática paso a paso: sus resultados en AIME 2024/2025 (56,67% en ambos) y MATH-500 (85,60% a 8K) lo hacen adecuado para asistencia educativa con razonamiento explícito y conciso.
- Validación de esquemas JSON en servicios backend: JSONSchemaBench reportado en 94,50% permite usarlo como generador de salidas estructuradas conformes a esquemas en APIs.
- Extracción de información y respuesta a preguntas sobre documentos: DROP con 84,14 F1 y buen rendimiento en contexto largo lo hacen apto para lectura comprensiva de informes y contratos en inglés.
- Evaluación de agentes y benchmarking interno: el paquete *holdout* de 10 suites y las métricas detalladas por tarea sirven como referencia para comparar variantes de ajuste fino.

## Benchmarks y rendimiento
Los datos siguientes provienen de la model card del autor. Se presentan como comparación entre el modelo ajustado y el modelo base LiquidAI/LFM3-1.7B cuando la model card aporta ambos valores.

| Benchmark | Base | LiraNuna/LFM3-1.7B | Notas |
|---|---|---|---|
| Holdout 10 suites (n=2.813) | 59,39% | 69,27% estricto / 69,97% laxo | +9,88%; 10/10 suites superan al base |
| AIME 2024 (30, 8K) | 43,33% | 56,67% | +13,34 puntos |
| AIME 2025 (30) | no disponible | 56,67% | +20,04% combinado con AMC 2023 |
| AMC 2023 (40) | no disponible | 92,50% | — |
| MuSR-300 (4K) | 57,00% | 66,33% | +9,33 puntos |
| IFEval (541, 8K) | 88,91% / 91,49% | 90,57% estricto / 92,42% laxo | +1,66 / +2,16 puntos |
| IFEval (541, 2K) | no disponible | 83,73% / 87,41% | +26,24% frente al base a 2K |
| MATH-500 completo (8K) | no disponible | 85,60% | Nivel 5: 77,6% |
| MATH-500 completo (2K) | 67,40% | 71,60% | +4,20 puntos |
| GSM8K 5-shot (1.319) | 27,29% estricto | 82,18% estricto / 90,14% flexible | +54,89 puntos en coincidencia estricta |
| MMLU-Pro STEM CoT (400, 4K) | 66,00% | 71,75% | +5,75 puntos |
| BBH-13 completo (3.146, 2K) | 77,81% | 87,22% | +9,41 puntos |
| HumanEval completo (4K) | 85,37% | 93,29% | +7,92 puntos |
| MBPP completo (4K) | no disponible | 72,20% | MBPP+: 73,02% |
| CRUXEval-O / CRUXEval-I (400, 4K) | 51,0% / 38,0% | 75,0% / 65,0% | +24 / +27 puntos |
| JSONSchemaBench | no disponible | 94,50% | +20,00 puntos frente al base |
| GSM-Symbolic | no disponible | 84,80% | +7,60 puntos |
| FOLIO | no disponible | 55,17% | +17,77 puntos |
| DROP | no disponible | 84,14 F1 / 80,0 EM | +6,74 puntos |
| MultiPL-E (TypeScript + Ruby) | no disponible | 74,69% | TypeScript 82,39%, Ruby 67,08% |
| MGSM | no disponible | 74,67% | es 83,3%, zh 78,3%, de 75,0% |
| MMLU-Pro Non-STEM | no disponible | 51,11% | +1,91 puntos |
| BFCL Core-4 completo (1.040) | 87,21% | 88,56% | +1,35 puntos, `enable_thinking=False` |
| WikiText-2 PPL | 16,78 | 16,77 | Mejora mínima de perplejidad |

## Requisitos de hardware
- VRAM estimada para inferencia en `bf16` con 1,73B parámetros: aproximadamente 3,5–4 GB para pesos más overhead de caché KV; el contexto de 128K puede elevar sustancialmente el consumo de memoria por la caché de atención.
- Cuantizaciones GGUF reducen la huella: `Q4_K_M` se estima en torno a 1,1–1,3 GB de pesos, `Q8_0` en torno a 2 GB.
- Cabe en GPU de consumo: cualquier tarjeta con 4 GB o más de VRAM para `bf16` en contextos cortos, y 2–3 GB para cuantizaciones `Q4_K_M` o `Q5_K_M`. Ejemplos razonables: RTX 3060 6/8/12 GB, RTX 4060 8 GB, RTX 4090 24 GB.
- GPU de centro de datos recomendadas para mayor contexto y concurrencia: A100 40/80 GB, H100, L40S. No se proporcionan datos específicos de throughput en la model card.
- Opciones de despliegue: `transformers` con `trust_remote_code=True` y fijando `transformers==5.23.0`; GGUF en `llama.cpp`, Ollama y servidores compatibles; vLLM y TGI no se mencionan explícitamente en la información disponible, por lo que su compatibilidad no está confirmada.
- Latencia y throughput estimados: no disponibles en la información proporcionada. La model card sí indica una reducción del 35,9% en tokens generados en tareas agénticas respecto al base, lo que implica un ahorro proporcional en coste de inferencia.

## Comparativa con modelos similares
| Modelo | Parámetros | Contexto | Licencia | Disponibilidad | Notas |
|---|---|---|---|---|---|
| LiraNuna/LFM3-1.7B | 1,73B | hasta 128K | lfm1.0 (`other`) | HF, GGUF | Ajuste fino del base; benchmarks completos en la model card |
| LiquidAI/LFM3-1.7B | 1,73B | no especificado en la información disponible | lfm1.0 (`other`) | HF | Modelo base; el ajuste reporta +9,88% en holdout y mejoras en código y matemáticas |
| Otros modelos de 1,7B-2B de la misma categoría | no disponible | no disponible | no disponible | no disponible | No se dispone de datos de modelos comparables en la información proporcionada |

La comparación más directa y bien documentada es con el modelo base LiquidAI/LFM3-1.7B, y en todas las métricas reportadas el ajuste iguala o supera al base, con énfasis en matemáticas de competición, formato limpio y reducción de bucles.

## Limitaciones y advertencias
- Idiomas: el campo `language` declara únicamente inglés. Aunque se reportan puntuaciones en MGSM multilingüe, no hay garantía de calidad fuera del inglés.
- Riesgo de alucinación: en tareas de generación abierta o en contextos muy largos (128K) el modelo puede producir contenido incorrecto; la model card menciona ausencia de alucinaciones de rutas en tareas agénticas concretas, no de forma general.
- Licencia `lfm1.0` (etiquetada como `other`): no es una licencia estándar permisiva; antes de uso comercial es necesario revisar los términos de `LICENSE` en el repositorio y en el modelo base LiquidAI.
- Compatibilidad con `transformers`: la model card advierte que `transformers==5.24.1` rompe el manejo de `past_key_values` y la caché de `ShortConv` en generación multi-token; se requiere fijar `transformers==5.23.0`.
- Carga con código personalizado: el uso de `trust_remote_code=True` implica ejecutar código del repositorio, con el riesgo de seguridad asociado.
- Tamaño del repositorio: 58,8 GB, debido a múltiples artefactos y cuantizaciones; el almacenamiento local debe planificarse en consecuencia.
- Los resultados de benchmarks son autoreportados por el autor del modelo; no se ha verificado de forma independiente en la información disponible.
-
 En producción agéntica, el modelo puede generar etiquetas de herramienta erróneas; la model card reporta cero herramientas alucinadas en MMLU-Pro STEM, pero conviene validar el formato de salida de forma estricta.

## Enlaces
- Hugging Face del modelo: https://huggingface.co/LiraNuna/LFM3-1.7B
- Cuantizaciones GGUF del autor: https://huggingface.co/LiraNuna/LFM3-1.7B-GGUF
- Modelo base: https://huggingface.co/LiquidAI/LFM3-1.7B
- Licencia (referenciada como `LICENSE` en el repositorio del modelo): https://huggingface.co/LiraNuna/LFM3-1.7B/blob/main/LICENSE
