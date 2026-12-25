# lzc0525/LWM-QA-Baselines

## Resumen

LWM-QA-Baselines es un repositorio de investigación publicado por el usuario lzc0525 que agrupa checkpoints, resultados de evaluación y predicciones de una familia de modelos de question-answering multihop construida sobre Qwen/Qwen3-1.7B. El repositorio compara una línea base sin ajuste con dos enfoques de adaptación: SFT con LoRA a tasa de aprendizaje 3e-6 durante una época y una arquitectura experimental denominada LWM (Linear Attention / working memory) con atención lineal, 512 slots de memoria y dos saltos de grafo sobre el backbone congelado.

El problema que aborda es el razonamiento multihop sobre dominios como HotpotQA, MuSiQue y 2WikiMultiHopQA, donde el modelo debe encadenar evidencia de varios documentos antes de emitir una respuesta. La relevancia práctica del repositorio no reside tanto en un modelo listo para producción como en una comparativa reproducible de baselines: incluye evaluación oficial de los conjuntos de desarrollo, prompts de evaluación, generaciones greedy con un límite de 512 tokens y métricas EM y F1 por token.

El tamaño total del repositorio es de 33,6 GB, lo que refleja que contiene múltiples checkpoints, exportaciones y snapshots de código además de los pesos. Varias ejecuciones (LoRA, LWM 512 slots, SFT+LWM y SFT+LA) aparecen como en cola o en entrenamiento en el momento de la última actualización, por lo que los resultados disponibles corresponden a las tres filas históricas.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer decoder-only (Qwen3-1.7B) con variantes experimentales de atención lineal y capa LWM (memoria de trabajo) |
| Parametros totales | 1,7 mil millones (backbone Qwen3-1.7B) más los módulos adaptadores añadidos |
| Parametros activos | No aplica (no es un modelo MoE) |
| Longitud de contexto | 512 tokens en evaluación (límite de generación greedy); contexto nativo del backbone no disponible |
| Tipos de cuantizacion | Los checkpoints se distribuyen en safetensors en precisión completa o bf16; no se documentan variantes cuantizadas |
| Idiomas soportados | Inglés (etiqueta `en`) |
| Licencia | No disponible |
| Formato de pesos | safetensors (exportación Transformers) y artefactos de campaña |

## Arquitectura y entrenamiento

El modelo parte de Qwen3-1.7B como backbone congelado y añade dos tipos de adaptación. La variante LWM emplea una capa de atención lineal con ancho 2048, 512 slots, 16 relaciones, ancho de consulta 128, dos saltos de grafo, inyección en las capas 8, 16 y 24, lookback de 64, Graph factor-softmax, Graph Q/K RMSNorm, temperatura 0.5 y lectura normalizada por residuo; la compuerta de escritura y el teacher futuro están desactivados. Las ejecuciones nuevas reciben 4.237 actualizaciones con batch global de 64 y semilla 7310, lo que equivale a unas tres pasadas sobre 90.388 documentos. La línea base de atención lineal histórica usó una sola pasada con inyección en las capas 4, 8, 12, 16, 20 y 24.

El entrenamiento de SFT se realizó con LoRA y tasa de aprendizaje 3e-6 durante una época sobre cadenas de razonamiento generadas a partir de HotpotQA (HotpotQA CoT). Las variantes que combinan SFT con LWM o LA añaden una época adicional de entrenamiento del backbone a las tres épocas del método. La evaluación solicita razonamiento y respuesta final, con generación greedy sin razonamiento y límite de 512 tokens. Las métricas EM y F1 por token se reportan en porcentaje.

## Capacidades

- Generación de respuestas a preguntas multihop a partir de contexto documental.
- Producción de cadenas de razonamiento antes de la respuesta final, solicitada mediante prompt.
- Evaluación comparativa reproducible sobre HotpotQA, MuSiQue y 2WikiMultiHopQA.
- Variantes de adaptación paramétrica eficiente: LoRA y módulos de atención lineal/memoria de trabajo.
- No se documentan capacidades de tool calling, function calling, agentes multi-paso, visión, audio ni modo thinking nativo; la evaluación desactiva el razonamiento en la generación greedy.
- Soporte multilingüe limitado al inglés.

## Casos de uso

- Investigación en razonamiento multihop: el repositorio ofrece un protocolo de evaluación completo (prompt, límite de tokens, métricas EM y F1) que permite reproducir y comparar métodos de atención lineal frente a SFT sobre HotpotQA, MuSiQue y 2WikiMultiHopQA.
- Desarrollo de baselines académicos: los checkpoints de `models/base` y `models/sft-lr3e-6-e1` sirven como punto de partida fijo y archivable para nuevos experimentos de memoria o atención.
- Estudio de eficiencia de atención lineal: las configuraciones de LWM (512 slots, dos saltos de grafo, inyección en capas concretas) permiten aislar el efecto de cada hiperparámetro sobre la exactitud en dominios de varios saltos.
- Validación de pipelines de evaluación: el repositorio incluye predicciones, snapshots de código y manifiestos de verificación que se pueden reutilizar para auditar la reproducibilidad de experimentos.
- Formación y docencia: la comparativa entre el backbone sin ajustar, la atención lineal y SFT permite ilustrar el impacto cuantitativo de cada técnica en exactitud de respuesta.
- Selección de arquitecturas para prototipos de QA sobre documentación técnica en inglés: dado el tamaño de 1,7B y el límite de 512 tokens, el modelo puede usarse como prototipo en entornos con GPU única para evaluar un esquema de razonamiento multihop antes de escalar.

## Benchmarks y rendimiento

| Modelo | HotpotQA EM | HotpotQA F1 | MuSiQue EM | MuSiQue F1 | 2Wiki EM | 2Wiki F1 |
| --- | ---: | ---: | ---: | ---: | ---: | ---: |
| Base, evaluación histórica | 15,40851 | 36,17700 | 6,61978 | 18,88614 | 14,91730 | 35,72774 |
| Linear Attention, una época histórica | 57,04254 | 70,92379 | 29,87174 | 39,78962 | 51,98791 | 60,70589 |
| SFT, LR 3e-6, una época | 61,93113 | 75,92159 | 38,18784 | 48,64033 | 55,13677 | 64,55992 |

Las filas de Base y Linear Attention proceden del monitor de desarrollo completo del 15-12-2026. Los resultados de las ejecuciones nuevas (LoRA, LWM 512 slots, SFT+LWM, SFT+LA) no estaban disponibles en el momento de la última actualización del repositorio. Nota del autor: la copia de 2Wiki omite el fichero de alias de respuestas de los autores.

## Requisitos de hardware

- VRAM estimada para inferencia de un modelo de 1,7B en bf16: aproximadamente 3,4 GB solo de pesos, más overhead de activaciones y KV cache; en fp32 se duplica.
- GPU recomendadas: una RTX 4090 (24 GB) o RTX 3090 (24 GB) resulta suficiente para inferencia del backbone; el entrenamiento con LWM (anchos de 2048, 512 slots) puede requerir más memoria por las estructuras de grafo.
- Cabe en GPU consumer: sí, en GPU con 8-16 GB en precisión reducida; en bf16 son necesarios al menos 6-8 GB efectivos.
- Opciones de despliegue: los checkpoints se exportan en formato Transformers (safetensors), compatible con pipelines de Hugging Face, vLLM y TGI; no se documenta conversión a GGUF ni soporte en Ollama o llama.cpp.
- Latencia y throughput estimados: no disponibles en la información proporcionada. El repositorio usa generación greedy con tope de 512 tokens para evaluación.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | HotpotQA F1 | MuSiQue F1 | Licencia | Disponibilidad |
|---|---:|---|---:|---:|---|---|
| LWM-QA-Baselines (SFT, 1 época) | 1,7B | 512 tokens en evaluación | 75,92 | 48,64 | no disponible | Hugging Face (lzc0525/LWM-QA-Baselines) |
| Qwen3-1.7B base | 1,7B | no disponible | 36,18 | 18,89 | no disponible en la información | Hugging Face (Qwen/Qwen3-1.7B) |
| Linear Attention (línea base del repo) | 1,7B | 512 tokens en evaluación | 70,92 | 39,79 | no disponible | Histórico, checkpoint en recuperación |
| Otros modelos multihop comparables | no disponible | no disponible | no disponible | no disponible | no disponible | no disponible |

No se dispone de datos de benchmarks de modelos externos comparables en la información proporcionada.

## Limitaciones y advertencias

- Licencia no disponible: no se puede confirmar el uso comercial del repositorio ni de los checkpoints derivados.
- El límite de 512 tokens de generación restringe la longitud de cadenas de razonamiento y la cantidad de evidencia que el modelo puede procesar en una sola llamada.
- Los resultados de MuSiQue son notablemente inferiores a los de HotpotQA incluso en la mejor configuración (48,64 F1 frente a 75,92), lo que sugiere debilidad en razonamiento composicional profundo.
- Los checkpoints de LWM 512 slots, LoRA, SFT+LWM y SFT+LA están en cola o en entrenamiento: no hay métricas validadas para esas variantes.
- El checkpoint histórico de Linear Attention está pendiente de recuperación, por lo que su reproducción no es directa.
- La evaluación de 2WikiMultiHopQA ejecutada en el repositorio omite el fichero de alias de respuestas de los autores originales, lo que puede infravalorar la exactitud frente a la publicada por terceros.
- Modelo entrenado y evaluado solo en inglés; no se documenta comportamiento en otros idiomas.
- Riesgo de alucinación inherente a un backbone de 1,7B entrenado con cadenas de razonamiento generadas automáticamente; no se reportan análisis de calibración ni de fidelidad del razonamiento.
- Repositorio de investigación con 0 descargas y un único like: no hay evidencia de uso en producción ni de mantenimiento continuado.
- El repositorio fue renombrado el 25-12-2026 desde K13-QA-ValueNorm-S2048-E3-SFT-LR3e-6-E1-Wright-20261223, lo que puede romper referencias externas.

## Enlaces

- Hugging Face: https://huggingface.co/lzc0525/LWM-QA-Baselines
- Modelo base: https://huggingface.co/Qwen/Qwen3-1.7B
- No se han encontrado otros enlaces (papers, blogs, repositorios o demos) en la información proporcionada.
