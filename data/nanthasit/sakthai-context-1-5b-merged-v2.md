# Nanthasit/sakthai-context-1.5b-merged-v2

## Resumen
SakThai Context 1.5B Merged V2 es un checkpoint fusionado de pesos completos derivado de Qwen2.5-1.5B-Instruct, desarrollado por Nanthasit dentro de la familia SakThai. Está ajustado específicamente para generación estructurada de llamadas a herramientas y funciones (tool calling y function calling), con salida en etiquetas de tipo tool y tool_call, y orientado a inferencia en CPU y dispositivos de borde.

El modelo ocupa el hueco de peso medio entre las variantes de 0.5B y 3B de la misma familia: ofrece más fiabilidad en el rellenado de argumentos y en el comportamiento multiturno que la versión de 0.5B, manteniendo un tamaño manejable en equipos con 4-8 GB de RAM. Incluye pesos en safetensors (BF16) y GGUF Q4_K_M, y declara compatibilidad con llama.cpp, Ollama y transformers.

Es relevante ahora porque el propio autor lo marca como obsoleto y recomienda modelos posteriores de la familia (3B y 0.5B) entrenados sobre un conjunto de datos sin fugas, con puntuaciones muy superiores en BFCL v3. Por tanto, debe considerarse una referencia histórica o de evaluación, no una opción de producción.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer decoder-only (familia Qwen2, base Qwen2.5-1.5B-Instruct) |
| Parametros totales | 1.543.714.304 (1.5B) |
| Parametros activos | No aplica (modelo denso) |
| Longitud de contexto | No disponible en la informacion proporcionada |
| Tipos de cuantizacion | BF16 safetensors y GGUF Q4_K_M |
| Idiomas soportados | Ingles (en) |
| Licencia | Apache 2.0 |
| Formato de pesos | safetensors y GGUF |

## Arquitectura y entrenamiento
El modelo parte de Qwen2.5-1.5B-Instruct, un transformer decoder-only denso de 1.5B parámetros, y se ha obtenido mediante fusión de pesos completos (merged full-weight checkpoint) tras un ajuste supervisado orientado a tool calling y function calling. La salida estructurada se entrena con etiquetas de tipo tool y tool_call, lo que permite emitir llamadas a funciones en formato parseable.

Los conjuntos de datos declarados son Nanthasit/sakthai-combined-v6, Nanthasit/sakthai-combined-v7 y Nanthasit/sakthai-irrelevance-supplement; este último sugiere un refuerzo para que el modelo no invoque herramientas cuando la consulta es irrelevante. No se dispone de datos sobre número de tokens de entrenamiento, composición detallada del dataset ni uso de RLHF o DPO. El autor indica que esta versión queda sustituida por modelos entrenados sobre Nanthasit/sakthai-cycle-suite-v1, lo que implica que la versión actual presenta fugas o problemas de generalización en la evaluación.

## Capacidades
- Generación de texto conversacional en inglés, heredada de Qwen2.5-1.5B-Instruct.
- Llamada a herramientas y funciones con salida estructurada en etiquetas de tipo tool y tool_call.
- Selección de herramienta y rellenado de argumentos en escenarios de una o varias herramientas.
- Comportamiento multiturno y de agente con razonamiento de varios pasos, según los casos de uso declarados por el autor.
- Capacidad de abstenerse de invocar herramientas ante consultas irrelevantes, gracias al conjunto de datos de suplemento de irrelevancia.
- Ejecución en CPU y dispositivos de borde mediante llama.cpp y Ollama.
- No se declaran capacidades de visión, audio, modo de razonamiento explícito ni multilingüismo más allá del inglés.

## Casos de uso
- Enrutado de herramientas en asistentes locales: el modelo puede decidir qué función invocar y con qué argumentos en un asistente de escritorio que corre en CPU, usando GGUF Q4_K_M con llama.cpp.
- Automatización de agentes de borde en equipos con 4-8 GB de RAM: adecuado para prototipos de agentes que necesitan llamadas a herramientas sin depender de GPU, aunque con precisión de selección limitada.
- Evaluación comparativa de pipelines de tool calling: sirve como línea base de 1.5B para medir mejoras frente a versiones posteriores de la familia SakThai en tareas de selección y rellenado de argumentos.
- Integración en flujos de CI/CD para validar formato JSON de llamadas: el modelo declara una tasa del 100% de JSON válido en una prueba interna de humo, lo que permite usarlo como generador de llamadas sintácticamente correctas en pruebas.
- Asistentes conversacionales en inglés con invocación ocasional de funciones: útil cuando la mayoría de turnos son conversacionales y solo algunos requieren llamar a una herramienta.
- Investigación sobre fusión de pesos y ajuste de modelos pequeños para function calling: el checkpoint permite reproducir el proceso de merge y comparar el efecto del ajuste supervisado sobre Qwen2.5-1.5B-Instruct.

## Benchmarks y rendimiento

| Benchmark | Metrica | Valor | Verificado |
|---|---|---|---|
| SakThai Bench v2 | Selection Accuracy | 34.9 | No (metadatos) / Si (model card) |
| SakThai Bench v2 | Arguments Accuracy | 44.2 | No (metadatos) / Si (model card) |
| SakThai Bench v2 | Strict Accuracy | 34.2 | No (metadatos) / Si (model card) |
| Internal tool-call smoke test | multi-tool correctness (pass@3) | 100.0 | No (metadatos) / Si (model card) |
| Internal tool-call smoke test | valid JSON rate | 100.0 | No (metadatos) / Si (model card) |

El autor añade en la model card una advertencia de que, en evaluaciones BF16 verificadas en diciembre de 2026, esta versión obtuvo un 6.0% de precisión estricta en sakthai-bench-v2 y un 1.4% de AST en BFCL v3. No se han publicado resultados de benchmarks estándar como MMLU, HumanEval o GSM8K en la información disponible.

## Requisitos de hardware
- VRAM estimada: alrededor de 3.1 GB en BF16 (tamaño del repositorio); aproximadamente 1 GB o menos en GGUF Q4_K_M.
- GPU recomendadas: no se especifican; el modelo está orientado a CPU y dispositivos de borde, por lo que cualquier GPU con 4 GB o más puede ejecutarlo en BF16.
- Cabe en GPU de consumo: sí, en tarjetas con 4 GB o más en BF16 y en prácticamente cualquier GPU en Q4_K_M.
- Opciones de despliegue: transformers (torch>=2.2, transformers>=4.45, sentencepiece>=0.2, protobuf>=3.20, accelerate>=0.27), llama.cpp (llama-cpp-python>=0.2.80), Ollama y text-generation-inference.
- Latencia y throughput: el autor indica aproximadamente 15 tokens por segundo en inferencia CPU con GGUF Q4_K_M.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | BFCL v3 AST | bench-v2 selection | Licencia | Disponibilidad |
|---|---|---|---|---|---|---|
| SakThai Context 1.5B Merged V2 (este) | 1.5B | No disponible | 1.4% (segun aviso del autor) | 34.9% | Apache 2.0 | Hugging Face |
| SakThai Context 1.5B Tools SFT v3 | 1.5B (LoRA) | No disponible | 61.4% | 90.2% | No disponible | Hugging Face |
| SakThai Context 3B Merged v3 | 3B | No disponible | 74.3% | 88.6% | No disponible | Hugging Face |
| SakThai Context 0.5B Merged v8 | 0.5B | No disponible | 47.6% | 84.4% | No disponible | Hugging Face |

## Limitaciones y advertencias
- El autor marca explícitamente el modelo como obsoleto y recomienda no usarlo en producción para tool calling.
- Las métricas declaradas en los metadatos (34.9% de selección, 44.2% de argumentos, 34.2% estricta) contrastan con las cifras verificadas en BF16 de diciembre de 2026 (6.0% estricta en bench-v2 y 1.4% AST en BFCL v3), lo que indica sobreajuste o fugas en la evaluación original.
- La precisión de selección de herramienta es baja, por lo que puede invocar funciones incorrectas o rellenar argumentos erróneos en escenarios reales.
- Riesgo de alucinación en argumentos y en la elección de herramientas cuando el esquema de funciones es complejo.
- Soporte únicamente en inglés; no se declaran capacidades multilingües.
- No se especifica la longitud de contexto, lo que impide planificar despliegues con conversaciones largas.
- La licencia Apache 2.0 permite uso comercial, pero el estado obsoleto y el bajo rendimiento verificado desaconsejan su uso en producción.
- Los resultados del smoke test interno (100% en multi-tool correctness y JSON válido) proceden de una prueba propia del autor y no de un benchmark externo.
