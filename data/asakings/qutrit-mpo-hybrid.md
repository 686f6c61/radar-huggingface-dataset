# asakings/qutrit-mpo-hybrid

## Resumen

Qutrit-MPO Hybrid es un modelo de lenguaje a nivel de byte desarrollado por el usuario asakings (samwel403234 en el dataset asociado) que constituye una prueba de arquitectura de 154.000 parámetros. Unifica tres ideas de eficiencia en un único sistema entrenable: pesos ternarios de 2 bits comprimidos mediante proyecciones de operadores matriciales (MPO), un rastreador de estado de matriz de densidad inspirado en qutrits (sistemas cuánticos de tres niveles) y memoria jerárquica. No es un modelo de frontera, sino la base de una propuesta de escalado.

El modelo se entrenó en una única ejecución de 8,5 horas en una GPU Kaggle T4 sobre un fragmento de 906 MB de FineWeb-Edu. Alcanza 1,844 NLL/byte y 6,32 bits por byte (bpp) en test retenido, con un 47,8% de precisión en predicción del siguiente byte. Su relevancia radica en la documentación honesta de resultados, incluidos los fallos: el autor reporta un bug de inicialización que dejó las ramas MPO muertas en las primeras versiones y cómo corregirlo mejoró el NLL de 3,423 a 1,844.

La licencia es `qutrit-mpo-research-license`, una licencia de investigación personalizada. El repositorio ocupa 0,1 GB y la librería es `custom`, lo que implica que no se carga con `transformers` estándar.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Híbrida: transformer con proyecciones MPO, cuantización ternaria, rastreador de estado qutrit y memoria jerárquica (GRU + slots de resumen) |
| Parametros totales | 154.000 (154K) |
| Parametros activos | No aplica (no es MoE) |
| Longitud de contexto | No disponible (curriculum de contexto mencionado en telemetría, sin valor numérico publicado) |
| Tipos de cuantizacion | Ternaria de 2 bits (−1/0/+1) con escala y umbral aprendidos; exportación empaquetada de 613 KB verificada con 0,0 de error máximo en logits tras recarga |
| Idiomas soportados | No disponible (entrenado sobre FineWeb-Edu, predominantemente inglés) |
| Licencia | qutrit-mpo-research-license (licencia de investigación personalizada, etiquetada como `other`) |
| Formato de pesos | Checkpoint personalizado empaquetado en 2 bits ternarios; no se mencionan safetensors ni GGUF |

## Arquitectura y entrenamiento

La arquitectura combina varios mecanismos. Los pesos se cuantizan a ternario de 2 bits mediante quantización ternaria con straight-through estimator, manteniendo maestros en FP32 durante el entrenamiento. Las matrices densas se factorizan como núcleos MPO de dos sitios con puertas de rango de enlace aprendidas, logrando una compresión de núcleos de 4,6 a 5,3 veces. Un rastreador de estado qutrit mantiene una matriz de densidad compleja de 3×3 que evoluciona por paso temporal mediante una unitaria aprendida (red de fase diagonal de Fourier), con desfase y renormalización de traza. La memoria jerárquica combina una GRU a nivel de token con slots de resumen a nivel de fragmento y recuperación por atención.

El entrenamiento usó 906 MB de FineWeb-Edu (muestra `sample-10BT`) a nivel de byte, con split determinista por hash de documento y manifiesto SHA-256, durante 5.000 pasos. Incluye un objetivo de destilación de cuatro señales (KL forward enmascarada por confianza, KL reverse, entropía cruzada dura y alineación de estados ocultos) con schedules progresivos de temperatura y alpha. También incorpora Elastic Weight Consolidation (EWC) para aprendizaje continuo, con fuerza 10, que produjo un olvido negativo de −0,154 NLL (transferencia positiva) en un cambio de dominio ciencia-general.

## Capacidades

- Generación de texto a nivel de byte en inglés coherente (prosa inteligible tras la corrección del bug de inicialización).
- Predicción del siguiente byte con 47,8% de precisión en test retenido.
- Razonamiento de opción múltiple zero-shot mediante scoring de verosimilitud (protocolo tipo lm-eval-harness), con resultados en o por encima del azar en MMLU, ARC-C, HellaSwag, PIQA y WinoGrande.
- Aprendizaje continuo con EWC integrado, con transferencia positiva medida entre dominios.
- Destilación desde un modelo profesor (el estudiante alcanzó NLL cercano al profesor con 3,5× de compresión).
- Diagnósticos de estado cuántico: traza exactamente 1,0, hermiticidad, semidefinición positiva, pureza media 0,92 y coherencia máxima 0,33 en 192 pasos temporales.
- No soporta tool calling, function calling ni capacidades de agente (no documentado).
- No soporta visión ni audio (no documentado).
- Capacidades multilingües no documentadas; el corpus es FineWeb-Edu, mayoritariamente inglés.

## Casos de uso

- Investigación en arquitecturas eficientes: sirve como banco de pruebas reproducible para estudiar cuantización ternaria, factorización MPO y rastreadores de estado cuántico en un sistema entrenable de principio a fin, con telemetría por paso incluida en el repositorio.
- Estudio de aprendizaje continuo: el motor incorpora EWC y el autor publica la métrica de olvido (−0,154 NLL), lo que permite reproducir y comparar estrategias de retención de conocimiento en cambios de dominio con un coste computacional mínimo (una T4 durante 8,5 horas).
- Validación de protocolos de evaluación a nivel de byte: los benchmarks publicados en `asakings/qutrit-mpo-benchmarks` y `asakings/qutrit-mpo-humaneval` permiten reutilizar el protocolo de scoring de verosimilitud sin tokenizador en otros modelos pequeños.
- Enseñanza y divulgación: el caso del bug de inicialización (pesos maestros con std 0,025 por debajo del umbral ternario de ~0,263, dejando todas las ramas MPO a cero) es un ejemplo documentado de cultura de diagnóstico y depuración en entrenamiento de redes.
- Investigación en destilación: el objetivo de cuatro señales con schedules progresivos y compresión de 3,5× puede replicarse para estudiar la transferencia de conocimiento en modelos de muy baja capacidad.
- Prueba de concepto de exportación ternaria: el checkpoint empaquetado de 613 KB con 0,0 de error máximo en logits tras recarga sirve para validar pipelines de cuantización y despliegue de pesos de 2 bits en entornos con restricciones extremas de memoria.

## Benchmarks y rendimiento

Resultados medidos con protocolo tipo lm-eval-harness (scoring de verosimilitud de opción múltiple, zero-shot, a nivel de byte, sin tokenizador):

| Modelo | Parametros | MMLU | ARC-C | HellaSwag | PIQA | WinoGrande |
|---|---|---|---|---|---|---|
| GPT-4 (tech report) | ~1,8T est. | 86,4 | — | 95,3 | — | 87,5 |
| Gemini Ultra (tech report) | — | 83,7 | — | — | — | — |
| Llama 3 70B (Meta card) | 70B | 82,0 | — | — | — | — |
| Llama 3 8B (Meta card) | 8B | 68,4 | — | — | — | — |
| Gemma 2 9B (Google card) | 9B | 71,3 | 68,4 | 81,9 | 81,7 | 80,6 |
| Azar | — | 25,0 | 25,0 | 25,0 | 50,0 | 50,0 |
| GRU baseline (medido, byte) | 153K | 25,6 | 25,7 | 26,8 | 47,2 | 49,8 |
| **Qutrit-MPO Hybrid** | **154K** | **27,6** | **26,5** | **28,0** | **55,2** | **51,7** |

Métricas adicionales medidas:

| Metrica | Valor |
|---|---|
| NLL test retenido (nats/byte) | 1,844 |
| Byte perplexity | 6,32 |
| Precisión siguiente byte | 47,8% |
| NLL código vs prosa | 2,93 vs 1,61 |
| HumanEval pass@1 (ejecutado, sandbox) | 0/80 |
| Brecha con GRU de parámetros equivalentes | +0,08 NLL |
| Olvido en aprendizaje continuo (Δ NLL) | −0,154 (transferencia positiva) |
| Error máximo en logits tras exportación 2 bits | 0,0 |

## Requisitos de hardware

- VRAM estimada para inferencia: inferior a 1 GB; el checkpoint empaquetado en 2 bits ocupa 613 KB, por lo que cabe en cualquier GPU consumer, CPU o incluso dispositivos embebidos.
- GPU recomendadas: cualquiera; el entrenamiento se realizó en una única Kaggle T4.
- Cabe en GPU consumer: sí, en todas (RTX 4090, RTX 3060, GTX 1650, etc.), y también en CPU.
- Opciones de despliegue: la librería es `custom`, por lo que no se carga con `transformers`, vLLM, llama.cpp, Ollama ni TGI de forma estándar; requiere el código de inferencia propio del repositorio.
- Latencia y throughput: no disponibles.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | MMLU | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| Qutrit-MPO Hybrid | 154K | No disponible | 27,6 | qutrit-mpo-research-license | Hugging Face (custom) |
| GRU baseline (parámetros equivalentes) | 153K | No disponible | 25,6 | No disponible | Referencia interna del autor |
| Modelos de bytes a nivel de carácter (p. ej. tiny byte-level LMs) | <1M | Variable | No disponible | Variable | Variable |

No se dispone de comparativas publicadas con modelos de la misma categoría (arquitecturas híbridas cuántico-inspiradas a nivel de byte) en la información proporcionada. El único comparable directo medido es el GRU de parámetros equivalentes incluido por el autor.

## Limitaciones y advertencias

- Escala mínima: con 154K parámetros, el modelo no es apto para producción ni para tareas de razonamiento real; es una prueba de arquitectura.
- HumanEval pass@1 de 0/80: el código está fuera de distribución (NLL de código 2,93 frente a 1,61 en prosa); no debe usarse para generación de código.
- Riesgo de alucinación: alto en cualquier uso generativo; el modelo produce prosa coherente a nivel de byte pero sin garantías factuales.
- Idiomas: no se documentan capacidades multilingües; el corpus es FineWeb-Edu, mayoritariamente inglés.
- Licencia: `qutrit-mpo-research-license` es una licencia de investigación personalizada; deben revisarse los términos antes de cualquier uso comercial, que probablemente esté restringido.
- Formato propietario: al usar librería `custom`, la integración con ecosistemas estándar (transformers, vLLM, llama.cpp) requiere trabajo adicional.
- Sin soporte de tool calling, agentes, visión ni audio.
- Los benchmarks a nivel de byte no son directamente comparables con los de modelos con tokenizador; el propio autor lo advierte y presenta los resultados como suelo de referencia, no como rendimiento competitivo.
- El bug de inicialización documentado (umbral ternario de ~0,263 frente a std 0,025) es un caveat de reproducibilidad: versiones anteriores del checkpoint pueden estar estructuralmente muertas.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/asakings/qutrit-mpo-hybrid
- Dataset de benchmarks: https://huggingface.co/datasets/asakings/qutrit-mpo-benchmarks
- Dataset de HumanEval: https://huggingface.co/datasets/asakings/qutrit-mpo-humaneval
- Dataset de entrenamiento: https://huggingface.co/datasets/samwel403234/fineweb-edu-hybrid-corpus
- Corpus base FineWeb-Edu: https://huggingface.co/datasets/HuggingFaceFW/fineweb-edu
