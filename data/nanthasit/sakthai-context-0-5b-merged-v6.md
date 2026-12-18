# Nanthasit/sakthai-context-0.5b-merged-v6

## Resumen

SakThai Context 0.5B — Merged v6 es un ajuste fino (fine-tuning) del modelo base Qwen/Qwen2.5-0.5B-Instruct, desarrollado por el usuario Nanthasit dentro del proyecto House of Sak. El modelo está orientado a generación de texto en inglés con capacidades específicas de tool calling y function calling, pensado para escenarios de agentes conversacionales.

Se trata de una fusión de pesos completos (full-weight merge) del modelo base con el adaptador LoRA de rango 16 `sakthai-context-0.5b-tools-sft-v6`, entrenado sobre el dataset `sakthai-cycle-suite-v1` v1.4.0 en inglés, en una Google Colab T4 con precisión fp16 y 2 épocas. Con 494 millones de parámetros, es un modelo compacto que busca ofrecer capacidades de selección de herramientas y llamadas a funciones en un tamaño reducido, desplegable en hardware de consumo.

Su relevancia radica en que demuestra que es posible obtener un rendimiento razonable en tareas de tool calling con un modelo de menos de 0,5B de parámetros, lo que facilita el despliegue en entornos con recursos limitados. La licencia Apache 2.0 permite uso comercial sin restricciones significativas.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer decoder-only (Qwen2) |
| Parametros totales | 494.032.768 (~0,5B) |
| Parametros activos | No aplica (no es MoE) |
| Longitud de contexto | No disponible en la informacion proporcionada |
| Tipos de cuantizacion | No disponible en la informacion proporcionada |
| Idiomas soportados | Ingles (en) |
| Licencia | Apache 2.0 |
| Formato de pesos | safetensors (libreria transformers) |

## Arquitectura y entrenamiento

El modelo hereda la arquitectura Qwen2 del modelo base Qwen/Qwen2.5-0.5B-Instruct, un transformer decoder-only con 494 millones de parámetros. El ajuste se realizó mediante LoRA de rango 16 sobre el modelo base, y posteriormente se fusionaron los pesos del adaptador con los del modelo base para producir un modelo de pesos completos listo para inferencia estándar.

El entrenamiento se llevó a cabo sobre el dataset `sakthai-cycle-suite-v1` v1.4.0, en inglés exclusivamente, durante 2 épocas en una GPU Colab T4 con precisión fp16. El modelo está etiquetado con las categorías tool-calling, function-calling, agent, zero-leak, merged y conversational. No se dispone de información sobre el número total de tokens de entrenamiento, la composición detallada del dataset ni si se aplicaron técnicas de RLHF o DPO.

## Capacidades

- Generación de texto conversacional en inglés.
- Selección de herramientas (tool selection) y llamada a funciones (function calling), con métricas reportadas en BFCL v3.
- Soporte para escenarios de agentes y razonamiento multi-paso orientado a la elección de herramientas.
- Capacidad de manejar casos de irrelevancia en la selección de herramientas (métrica de irrelevance en BFCL v3).
- Etiquetado como "zero-leak" y "conversational", orientado a conversaciones con contexto.
- No se documentan capacidades de visión, audio, matemáticas avanzadas ni razonamiento general fuera del ámbito de tool calling.

## Casos de uso

- Asistentes de agentes con selección de herramientas: el modelo puede elegir qué función invocar ante una consulta del usuario, gracias a su entrenamiento específico en tool calling y su rendimiento del 83,6% en selección en bench-v2. Es adecuado para entornos donde los recursos de cómputo son limitados.
- Enrutamiento de peticiones en pipelines de microservicios: se puede usar como clasificador ligero que decide qué API o función llamar según la entrada del usuario, aprovechando su tamaño de 0,5B para baja latencia.
- Chatbots conversacionales en inglés: soporta generación de texto conversacional multi-turno, adecuado para asistentes simples donde no se requiere razonamiento complejo.
- Integración en entornos de desarrollo con function calling: puede integrarse en flujos donde el modelo selecciona funciones de una lista definida, útil para prototipos de agentes en CI/CD o herramientas internas.
- Despliegue en dispositivos con recursos limitados: al tener 494 millones de parámetros, es viable ejecutarlo en GPUs de consumo o incluso en CPU con cuantización, aunque no se documentan los formatos de cuantización soportados.
- Evaluación comparativa de modelos pequeños para tool calling: sirve como referencia en el SakThai Leaderboard para comparar variantes de la familia 0.5B en tareas de selección de herramientas.
- Filtrado de consultas irrelevantes: el modelo reporta métricas de irrelevance en BFCL v3, por lo que puede emplearse para descartar peticiones que no corresponden a ninguna herramienta disponible.

## Benchmarks y rendimiento

| Benchmark | Metrica | Resultado |
|---|---|---|
| bench-v2 (n=500) | seleccion (sel) | 83,6% |
| bench-v2 (n=500) | strict | 34,7% |
| bench-v2 (n=500) | partial | 46,1% |
| bench-v2 (n=500) | held-out | 87,8% |
| bench-v2 (n=500) | degen | 0 |
| BFCL v3 (non-live AST + irrelevance, n=1240) | sel_macro | 79,56% |
| BFCL v3 (non-live AST + irrelevance, n=1240) | ast_macro | 43,38% |
| BFCL v3 (non-live AST + irrelevance, n=1240) | overall_sel | 76,05% |
| BFCL v3 (non-live AST + irrelevance, n=1240) | overall_ast | 46,85% |

Los resultados de BFCL v3 se obtuvieron en 304,8 segundos en una Google Colab T4. No se han publicado resultados de MMLU, HumanEval, GSM8K ni otros benchmarks generales en la información disponible.

## Requisitos de hardware

- VRAM estimada para inferencia: al tratarse de un modelo de 494 millones de parámetros en fp16, se estiman aproximadamente 1 GB de VRAM para los pesos, más overhead de activaciones y contexto. Con cuantización a 8 bits o 4 bits podría reducirse por debajo de 1 GB, aunque no se documentan formatos de cuantización soportados.
- GPU recomendadas: cualquier GPU con al menos 2 GB de VRAM es suficiente en fp16. El entrenamiento se realizó en una Colab T4 (16 GB), pero la inferencia cabe en GPUs de consumo como GTX 1650, RTX 3050, RTX 4060 o superiores.
- Cabe en GPU de consumo: sí, en la mayoría de GPUs consumer actuales e incluso en algunas integradas con suficiente memoria compartida.
- Opciones de despliegue: el modelo es compatible con transformers y text-generation-inference (TGI), según los tags del Hub. No se documenta compatibilidad con llama.cpp, Ollama o vLLM, aunque al ser un modelo Qwen2 en safetensors podría convertirse a GGUF.
- Latencia y throughput estimados: no disponible en la información proporcionada. El benchmark BFCL v3 tardó 304,8 segundos para n=1240 en una Colab T4, lo que da una referencia aproximada de ~4 evaluaciones por segundo en esa GPU, aunque no es una medida directa de throughput de inferencia.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Licencia | Enfoque |
|---|---|---|---|---|
| SakThai Context 0.5B — Merged v6 | 494M | No disponible | Apache 2.0 | Tool calling / agentes en ingles |
| Qwen/Qwen2.5-0.5B-Instruct (base) | ~494M | No disponible | Apache 2.0 | Instrucciones generales |
| SakThai Context 0.5B — Merged v8 | No disponible | No disponible | Apache 2.0 | Version posterior de la misma familia |

El modelo base Qwen2.5-0.5B-Instruct es la referencia directa, con la misma arquitectura y tamaño, pero sin el ajuste específico para tool calling. La versión v8 de la misma familia SakThai se menciona en la model card como la más reciente, aunque no se proporcionan sus especificaciones completas en la información disponible. No se dispone de datos de benchmarks comparativos entre estas variantes en la información proporcionada.

## Limitaciones y advertencias

- Sesgos conocidos: no se documentan sesgos específicos en la información disponible; al derivar de Qwen2.5, puede heredar los sesgos del modelo base.
- Riesgo de alucinación: como todo modelo de 0,5B, el riesgo de alucinación es elevado en tareas de razonamiento general y generación de contenido factual. Su entrenamiento se centra en tool calling, no en conocimiento factual.
- Limitaciones de contexto o idioma: el modelo solo soporta inglés (en). No se documenta la longitud de contexto, pero al derivar de Qwen2.5-0.5B-Instruct es probable que herede su ventana de contexto, aunque no se confirma en la información disponible.
- Restricciones de licencia: la licencia Apache 2.0 permite uso comercial, modificación y redistribución sin restricciones significativas, siempre que se incluya el aviso de licencia y atribución.
- Caveats para producción: el rendimiento en strict (34,7%) y ast_macro (43,38%) es bajo, lo que indica que la generación exacta de llamadas a funciones puede ser imprecisa. No se recomienda para producción sin validación exhaustiva de las salidas de tool calling. La ausencia de documentación sobre cuantización y contexto limita su integración en pipelines existentes. El modelo tiene 0 descargas y 0 likes en el Hub, lo que sugiere que no ha sido ampliamente validado por la comunidad.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/Nanthasit/sakthai-context-0.5b-merged-v6
- Adaptador LoRA v6: https://huggingface.co/Nanthasit/sakthai-context-0.5b-tools-sft-v6
- Versión v8 (adapter): https://huggingface.co/Nanthasit/sakthai-context-0.5b-tools-sft-v8
- Versión v8 (merged): https://huggingface.co/Nanthasit/sakthai-context-0.5b-merged-v8
- SakThai Leaderboard: https://huggingface.co/spaces/Nanthasit/sakthai-leaderboard
- Dataset sakthai-cycle-suite-v1 (v1.4.0): https://huggingface.co/datasets/Nanthasit/sakthai-cycle-suite-v1
- Modelo base: https://huggingface.co/Qwen/Qwen2.5-0.5B-Instruct
