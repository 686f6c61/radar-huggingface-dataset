# Davizig10jojo/qwen2.5-0.5b-sft-final-v3

## Resumen

`qwen2.5-0.5b-sft-final-v3` es un ajuste fino (SFT) del modelo Qwen2.5-0.5B desarrollado por el usuario Davizig10jojo. Se trata de un modelo pequeño (0,5 mil millones de parámetros) orientado a portugués de Brasil, aunque también conserva capacidades en inglés. El modelo parte de un checkpoint intermedio con entrenamiento continuado en portugués (CPT, shard 4, aproximadamente 209 millones de tokens) y se somete a una época de SFT sobre un mix propio de 124.935 ejemplos y 62,3 millones de tokens, con una composición aproximada del 95 % portugués y 5 % inglés.

Su relevancia radica en el objetivo declarado de ejecutarse en dispositivos móviles de gama media (concretamente un Moto G34 5G) mediante llama.cpp y PocketPal, con una cuantización Q4_K_M de 398 MB. Es un caso de estudio de ajuste fino low-resource orientado a despliegue en el borde, no un modelo de propósito general de altas prestaciones. La pérdida de validación reportada por el autor baja de 1,5751 a 1,2251 durante el SFT.

## Especificaciones técnicas

| Parámetro | Valor |
|---|---|
| Arquitectura | Transformer decoder-only basada en Qwen2 (familia Qwen2.5) |
| Parámetros totales | ~0,5 mil millones (0,5B) |
| Parámetros activos | no aplica (no es MoE) |
| Longitud de contexto | no disponible |
| Tipos de cuantización | Q4_K_M (GGUF, 398 MB); otras no documentadas |
| Idiomas soportados | Portugués (pt), inglés (en) |
| Licencia | Apache 2.0 |
| Formato de pesos | GGUF (para llama.cpp); pesos originales no detallados |
| Modelo base | Davizig10jojo/qwen2.5-0.5b-cpt-shard-4 |
| Dataset de SFT | Davizig10jojo/SFT-Mix-PT-BR-v3 (124.935 ejemplos, 62,3M tokens) |

## Arquitectura y entrenamiento

El modelo hereda la arquitectura Qwen2 de la familia Qwen2.5, un transformer decoder-only con atención estándar y tokenizador propio de Qwen2. El pipeline de entrenamiento consta de dos fases documentadas: primero un CPT (continued pre-training) en portugués de Brasil sobre aproximadamente 209 millones de tokens (shard 4), y después un SFT de una época sobre el mix `SFT-Mix-PT-BR-v3`, compuesto por 124.935 ejemplos y 62,3 millones de tokens, con una proporción estimada del 95 % en portugués y 5 % en inglés.

El autor indica un ajuste específico del token terminador `<|endoftext|>` (ID 151643) con un peso 10x en la función de pérdida durante el entrenamiento, con el objetivo de mejorar la parada de generación. La pérdida de validación pasó de 1,5751 a 1,2251 tras el SFT. No se documentan técnicas como RLHF, DPO, decodificación especulativa ni atención lineal.

## Capacidades

- Generación de texto en portugués de Brasil e inglés, con foco en respuestas cortas y conversacionales.
- Parada controlada mediante token terminador `<|endoftext|>` reforzado en entrenamiento; el autor reporta 7/7 respuestas cortas con parada limpia en pruebas locales con `llama-cli`.
- Compatibilidad con plantilla de chat Qwen2.5/ChatML.
- Ejecución en llama.cpp y PocketPal mediante GGUF Q4_K_M.
- No se documenta soporte de tool calling, function calling, agentes, razonamiento multi-paso, visión, audio ni modo thinking.
- Capacidades multilingües limitadas a portugués e inglés; no hay evidencia de otros idiomas.

## Casos de uso

- Asistente conversacional en móvil de gama media: el modelo cabe en 398 MB en Q4_K_M y está pensado para ejecutarse en un Moto G34 5G con PocketPal, lo que permite respuestas cortas sin conexión.
- Chatbot de atención al cliente en portugués de Brasil para consultas breves: adecuado por su entrenamiento mayoritariamente en pt-BR y su parada controlada en respuestas cortas.
- Generación de respuestas FAQ y soporte de primer nivel en aplicaciones móviles sin backend: el tamaño reducido permite inferencia local con baja huella de memoria.
- Prototipado de pipelines de ajuste fino low-resource: sirve como referencia reproducible de CPT + SFT en un modelo de 0,5B con dataset propio documentado.
- Tareas de texto corto en portugués (resúmenes breves, reformulaciones, clasificación simple) en entornos con recursos limitados.
- Evaluación de técnicas de parada de generación (peso del token EOS, stop strings) en modelos pequeños desplegados con llama.cpp.
- Base para experimentos académicos sobre adaptación lingüística de modelos Qwen2.5 a portugués con presupuesto de cómputo reducido.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la información disponible. El autor solo reporta métricas de entrenamiento (pérdida de validación 1,5751 → 1,2251) y una verificación cualitativa local (7/7 respuestas cortas con parada limpia en `llama-cli`).

## Requisitos de hardware

- VRAM estimada para inferencia: ~0,4 GB en Q4_K_M (archivo GGUF de 398 MB); en fp16 el modelo de 0,5B requeriría aproximadamente 1 GB de pesos más overhead.
- GPU recomendadas: cualquier GPU consumer con al menos 2 GB de VRAM; también CPU.
- Cabe en GPU consumer: sí, en cualquier RTX o iGPU moderna; el autor lo ejecuta en un smartphone Moto G34 5G.
- Opciones de despliegue: llama.cpp, PocketPal (móvil), y potencialmente Ollama o servidores compatibles con GGUF; no se documenta vLLM ni TGI.
- Latencia y throughput estimados: no disponibles; el autor no publica cifras de tokens por segundo.
- Recomendación del autor: limitar `N Predict` a ~200 tokens en PocketPal, usar plantilla Qwen2.5/ChatML y stop strings `<|endoftext|>` y `<|im_end|>`.

## Comparativa con modelos similares

| Modelo | Parámetros | Contexto | Licencia | Disponibilidad | Notas |
|---|---|---|---|---|---|
| qwen2.5-0.5b-sft-final-v3 | ~0,5B | no disponible | Apache 2.0 | Hugging Face (0 descargas, 0 likes) | SFT en pt-BR, GGUF Q4_K_M 398 MB |
| Qwen2.5-0.5B (original) | ~0,5B | 32K (según documentación oficial de Qwen2.5) | Apache 2.0 | Hugging Face (oficial) | Base multilingüe sin ajuste específico en pt-BR |
| Qwen2.5-1.5B (original) | ~1,5B | 32K (según documentación oficial de Qwen2.5) | Apache 2.0 | Hugging Face (oficial) | Mayor capacidad, requiere más memoria |

La comparativa con el Qwen2.5-0.5B original se basa en datos públicos de la familia Qwen2.5; no se dispone de benchmarks del ajuste fino para comparar rendimiento real.

## Limitaciones y advertencias

- Modelo de 0,5B: el propio autor advierte de poemas repetitivos, errores en hechos y cálculos complejos.
- Riesgo de fuga de identidad: el autor señala que puede responder "desenvolvido pela OpenAI" pese a estar basado en Qwen.
- Respuestas largas en decodificación greedy pueden no detenerse hasta el límite; se recomienda fijar `N Predict` (~200 tokens) y stop strings.
- Riesgo de alucinación elevado por el tamaño reducido; el autor recomienda verificar información importante en otras fuentes.
- Cobertura lingüística limitada a portugués e inglés; no hay evidencia de otros idiomas.
- Longitud de contexto no documentada; no asumir ventanas largas.
- Licencia Apache 2.0 permite uso comercial, pero el modelo no ha sido evaluado con benchmarks públicos ni tiene tracción (0 descargas, 0 likes), por lo que su fiabilidad en producción no está validada.
- Modelo base intermedio (`qwen2.5-0.5b-cpt-shard-4`) de autor particular; la trazabilidad del dataset de CPT y SFT depende de la documentación del autor.

## Enlaces

- Hugging Face: https://huggingface.co/Davizig10jojo/qwen2.5-0.5b-sft-final-v3
- Modelo base: https://huggingface.co/Davizig10jojo/qwen2.5-0.5b-cpt-shard-4
- Dataset de SFT: https://huggingface.co/datasets/Davizig10jojo/SFT-Mix-PT-BR-v3
- No se han encontrado papers, blogs, repositorios ni demos adicionales en la información disponible.
