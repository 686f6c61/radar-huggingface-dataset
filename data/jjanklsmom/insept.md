# Jjanklsmom/insept

## Resumen

`insept` es un proyecto experimental de modelo de lenguaje desarrollado por el usuario Jjanklsmom, publicado en Hugging Face bajo el identificador `Jjanklsmom/insept`. Se trata de un modelo de generación de texto orientado a roleplay y preguntas y respuestas en tailandés e inglés, construido desde cero ("scratch") con arquitectura transformer tipo GPT-2 y un tokenizador BPE a nivel de byte personalizado de 65.636 entradas. El autor lo describe explícitamente como un proyecto experimental, no como un asistente de producción.

El repositorio incluye varios checkpoints densos de distintos tamaños (186M, 93M y aproximadamente 995M parámetros), cuantizaciones GGUF en Q8_0 y Q4_K_M, y un checkpoint de Q&A separado. El modelo más grande, `insept_1b`, tiene 995.312.640 parámetros con `dim=1536`, 28 capas, 12 cabezas y contexto de 256 tokens, entrenado solo 30 pasos SGD sobre una T4, por lo que está claramente infraentrenado. El autor admite que la fluidez, el Q&A factual, la seguridad de contenido y el contexto largo no funcionan de forma fiable.

Es relevante ahora únicamente como artefacto de investigación y experimentación sobre tokenización tailandesa, formatos de roleplay y cuantización GGUF, no como alternativa a modelos de propósito general.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer causal tipo GPT-2 (`ScratchGPT`), denso; variante MoE dispersa no publicada |
| Parametros totales | 995.312.640 (`insept_1b`); otros checkpoints: 186.069.504, 92.693.504 (Q&A) |
| Parametros activos | No aplica (modelo denso); MoE de 356.310.576 params no publicado |
| Longitud de contexto | 256 tokens (`insept_1b` y `ScratchGPT` 186M); 512 tokens en checkpoint Q&A |
| Tipos de cuantizacion | GGUF Q8_0, Q4_K_M, F16/F32 mixto (no FP8/FP4 IEEE) |
| Idiomas soportados | Tailandés (th), inglés (en) |
| Licencia | `other` en Hugging Face; MIT para el trabajo del proyecto; derechos de datos y modelo no completamente aclarados |
| Formato de pesos | GGUF (llama.cpp), PyTorch `.pt` |

## Arquitectura y entrenamiento

El modelo principal se basa en `ScratchGPT`, un transformer causal `norm_first` con embedding de tokens compartido, embedding posicional absoluto aprendido, activación GELU, 12 capas (en la variante de 186M) o 28 capas (en `insept_1b`), y tokens de chat con formato `<|...|>` más `[BOS]/[EOS]`. No utiliza pesos preentrenados ni LoRA en el entrenamiento scratch. El tokenizador es un BPE a nivel de byte con 65.636 entradas (65.536 BPE + 100 emojis), diseñado para tailandés con vocabulario amplio, jerga y diccionario.

El entrenamiento es extremadamente limitado: `insept_1b` se entrenó durante 30 pasos SGD en una GPU T4, y la variante de 186M se entrenó sobre aproximadamente 735.000 tokens sintéticos, listas de palabras, plantillas de poemas y conversaciones sintéticas. El checkpoint de Q&A (`ScratchGPT`, `vocab=65.636`, `dim=512`, 8 capas, 8 cabezas, `seq=512`, 92.693.504 params) se entrenó 1 época sobre datos reales de Q&A con `val_loss=0.18612` (solo pérdida LM). Existe un modelo MoE disperso de 356.310.576 parámetros (4 expertos, top-1) entrenado 100 pasos, pero su checkpoint no se guardó ni publicó. El autor también menciona un MoE a nivel de salida sobre dos checkpoints densos con solo router, sin fusión de pesos.

## Capacidades

- Generación de texto en tailandés e inglés con tokenizador personalizado que cubre jerga y vocabulario tailandés amplio.
- Formato de roleplay con etiquetas de emoción, Markdown y emojis.
- Inferencia con caché KV en `llama.cpp`.
- Recuperación, memoria y andamiaje de seguridad (según el autor, presentes en el código pero no garantizados en la salida).
- Recetas LoRA/QLoRA documentadas (no aplicadas al modelo publicado).
- Cuantización GGUF y compatibilidad con `llama.cpp` / `llama-server`.
- Soporte de tool calling: no disponible.
- Soporte de agentes y razonamiento multi-paso: no disponible.
- Capacidades multilingües: limitadas a tailandés e inglés.
- Modo de razonamiento ("thinking"): no disponible.
- Visión o audio: no disponible.

## Casos de uso

- Investigación sobre tokenización tailandesa: el tokenizador BPE de 65.636 entradas con cobertura de jerga y emojis puede servir para estudiar cómo afecta el vocabulario a la representación del tailandés en modelos pequeños.
- Experimentación con formatos de roleplay: las etiquetas de emoción, Markdown y emojis permiten probar pipelines de generación de diálogo con estructura, aunque la fluidez no esté garantizada.
- Pruebas de cuantización GGUF: los ficheros Q8_0 y Q4_K_M permiten validar flujos de conversión y carga en `llama.cpp` y `llama-server` con modelos pequeños.
- Benchmark de referencia negativa: el checkpoint Q&A con `exact_match=0` y `token_f1=0.00428` sobre n=50 sirve como caso de estudio de evaluación insuficiente y sobreajuste a pérdida LM.
- Docencia sobre entrenamiento desde cero: ilustra el impacto de entrenar solo 30 pasos SGD y por qué no produce un asistente útil.
- Prototipado de andamiaje de recuperación y memoria: el código de retrieval y memoria puede reutilizarse como base para experimentos de RAG en tailandés, sin asumir calidad de salida.
- Pruebas de integración con la API compatible de endpoints de Hugging Face: el tag `endpoints_compatible` permite validar conectores de cliente.

## Benchmarks y rendimiento

| Metrica | Valor | Notas |
|---|---|---|
| `val_loss` (Q&A) | 0.18612 | Solo pérdida LM, no corrección de respuestas |
| `exact_match` (Q&A, n=50) | 0 | Evaluación generativa real |
| `token_f1` (Q&A, n=50) | 0.00428 | Evaluación generativa real |

No se han publicado resultados de benchmarks estándar (MMLU, HumanEval, GSM8K) en la información disponible. El autor indica que no hay evaluación de seguridad, humana ni de alucinación.

## Requisitos de hardware

- VRAM estimada para `insept_1b` en FP16: aproximadamente 2 GB de pesos más caché KV para contexto de 256 tokens; en Q4_K_M, alrededor de 0,5-0,7 GB.
- VRAM estimada para `insept_FP16.gguf` (376 MB) y `insept_Q4_K_M.gguf` (129 MB): menos de 1 GB en ambos casos.
- GPU recomendadas: cualquier GPU consumer moderna (RTX 3060, RTX 4090) es suficiente; también funciona en CPU. El autor entrenó en T4.
- Cabe en GPU consumer: sí, en prácticamente cualquier GPU con 4 GB o más, y en CPU.
- Opciones de despliegue: `llama.cpp`, `llama-server`, GGUF compatible con el lector de `llama.cpp`; el tag `endpoints_compatible` sugiere compatibilidad con endpoints de Hugging Face.
- Latencia y throughput estimados: no disponible.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Licencia | Estado |
|---|---|---|---|---|
| `insept` (Jjanklsmom) | 995M (1b), 186M, 93M | 256 (512 en Q&A) | other / MIT proyecto | Experimental, infraentrenado |
| GPT-2 (OpenAI) | 124M-1.5B | 1024 | MIT | Producción histórica, inglés |
| Qwen2.5-0.5B | 494M | 32.768 | Apache 2.0 | Producción, multilingüe |
| Typhoon (SCB 10X) | 1.5B-8B | variable | Apache 2.0 / otros | Producción, tailandés |

`insept` no es comparable en rendimiento con modelos de producción del mismo tamaño: carece de preentrenamiento a escala y de evaluación estándar. Su única ventaja diferencial es el tokenizador tailandés personalizado y el andamiaje de roleplay.

## Limitaciones y advertencias

- El autor declara explícitamente que el modelo no es un asistente de producción y que la salida puede ser incoherente, malformada o indeseada.
- Sin garantía de seguridad de contenido: no hay filtro de salida dañina ni evaluación de seguridad.
- Riesgo alto de alucinación: `exact_match=0` y `token_f1=0.00428` en Q&A generativo.
- Contexto muy limitado (256 tokens, 512 en Q&A), insuficiente para conversaciones multi-turno largas.
- Entrenamiento mínimo (30 pasos SGD en `insept_1b`, ~735k tokens sintéticos en 186M): fluidez y coherencia no fiables.
- Licencia `other` en Hugging Face y derechos de datos de terceros (vocabulario tailandés recolectado, jerga, datos sintéticos) no completamente aclarados; no apto para uso comercial sin revisión legal.
- Checkpoint original "salvado/incompleto": `head.weight` fue inyectado/atado y no se recuperó el checkpoint remoto completo.
- El MoE disperso de 356M no está publicado; el MoE a nivel de salida es solo un router sin fusión de pesos.
- Las cuantizaciones Q8_0 y Q4_K_M son cuantizaciones de bloque enteras, no FP8/FP4; menor precisión no implica mayor inteligencia.
- No hay soporte de tool calling, agentes, visión, audio ni modo de razonamiento.
- Idiomas limitados a tailandés e inglés; sin evaluación multilingüe más allá de eso.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/Jjanklsmom/insept
- Repositorio fuente (privado según el autor): https://github.com/wippsanrinthailand80-commits/insept
- Release GitHub con Q4_K_M (tag `insept-demo`): no disponible como URL directa en la información proporcionada
- Documentación referenciada en la model card: `PUBLISHING.md`, `MODEL_UPLOAD.md`, `QA_EXPERIMENTS.md`, `FORMAT.md` (dentro del repositorio fuente)
- Fuentes de datos Q&A: `data/DATASET_SOURCES.md` (dentro del repositorio fuente)
