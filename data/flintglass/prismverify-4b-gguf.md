# flintglass/PrismVerify-4B-GGUF

## Resumen

PrismVerify-4B-GGUF es la distribución cuantizada en formato GGUF del modelo PrismVerify-4B, un juez especializado de groundedness y detección de alucinaciones para pipelines de generación aumentada por recuperación (RAG). Lo desarrolla flintglass y está construido sobre Qwen3-4B-Instruct-2507, un transformer denso de aproximadamente 4.022 millones de parámetros con licencia Apache 2.0. El modelo no genera texto libre: su tarea es verificar cada afirmación factual y cálculo numérico de una respuesta frente a un contexto recuperado y devolver un objeto JSON estructurado con el razonamiento, los fragmentos no soportados literales, el tipo de error y un veredicto binario.

Su relevancia actual radica en que convierte la evaluación de fidelidad RAG en un paso determinista y parseable dentro de producción, ejecutable en hardware de consumo. Las cuantizaciones van desde 2,4 GB (Q4_K_M) hasta 4,0 GB (Q8_0), lo que permite desplegarlo en portátiles, CPU y GPUs con 4 GB o más de VRAM mediante llama.cpp u Ollama. El entrenamiento combina SFT de parámetros completos con DPO verificable en línea, y el modelo base reporta un F1 medio de 0,804 en cuatro benchmarks frente al 0,720 del Qwen3-4B-Instruct-2507 original.

La ficha se centra en los pesos GGUF publicados; los datos de benchmarks corresponden al modelo fuente en BF16, tal como indica el autor.

## Especificaciones técnicas

| Parámetro | Valor |
|---|---|
| Arquitectura | Transformer denso (derivado de Qwen3-4B-Instruct-2507) |
| Parámetros totales | 4.022.468.096 |
| Parámetros activos | no disponible (no es MoE) |
| Longitud de contexto | no disponible en la información proporcionada (se evalúa a 6,5K en LongRAG-8K) |
| Tipos de cuantización | Q4_K_M (2,4 GB), Q5_K_M (2,7 GB), Q6_K (3,1 GB), Q8_0 (4,0 GB) |
| Idiomas soportados | inglés (en) |
| Licencia | Apache 2.0 |
| Formato de pesos | GGUF (modelo base en BF16/safetensors) |

## Arquitectura y entrenamiento

El modelo parte de Qwen3-4B-Instruct-2507, un transformer denso de tipo decoder-only, y se especializa mediante un proceso en dos fases: SFT de parámetros completos seguido de DPO verificable en línea (Online Verifiable DPO). Esta combinación de RLVR orientada a la verificación entrena al modelo para producir salidas estructuradas y comprobables, no para conversar de forma abierta. La innovación principal no está en la arquitectura subyacente, sino en el formato de salida: un objeto JSON con los campos `reasoning`, `unsupported_spans` (citas literales del texto no respaldado), `error_type` (`none`, `contradiction`, `unsupported`, `both`) y `verdict` (`FAITHFUL`, `HALLUCINATED`).

El autor reporta una tasa de JSON válido del 99,9% en el modelo BF16, frente al 83,5% del Qwen3-4B-Instruct-2507 base, lo que indica que el entrenamiento optimiza explícitamente la adherencia al esquema. No se detalla en la información disponible el volumen de tokens de entrenamiento ni la composición exacta del dataset.

## Capacidades

- Verificación de fidelidad: compara cada afirmación y cálculo numérico de una respuesta contra un contexto dado y emite veredicto binario.
- Detección de alucinaciones: distingue entre contradicción explícita con el contexto y afirmación no soportada por él.
- Salida JSON estructurada con razonamiento y fragmentos no soportados literales, apta para parseo automático.
- Evaluación de pipelines RAG: pensado como juez dentro de flujos de recuperación-generación.
- Verificación numérica: comprueba cálculos presentes en la respuesta frente a los datos del contexto.
- Soporte de contexto largo: evaluado en LongRAG-8K con ventana de 6,5K tokens.
- Despliegue local: compatible con llama.cpp y Ollama, con ejecución en CPU y GPU.
- Idiomas: únicamente inglés.
- Tool calling / function calling: no disponible.
- Capacidades de agente multi-paso: no disponible.
- Visión o audio: no disponible.

## Casos de uso

- Evaluación automatizada de RAG en producción: el modelo actúa como juez que recibe contexto, pregunta opcional y respuesta generada, y devuelve un veredicto JSON que puede registrarse o disparar alertas cuando la tasa de `HALLUCINATED` supera un umbral.
- Puerta de calidad antes de mostrar respuestas al usuario: con la cuantización Q4_K_M (2,4 GB) puede ejecutarse en el mismo servidor que el generador y filtrar respuestas no fieles antes de enviarlas, aprovechando su alta tasa de JSON válido.
- Auditoría de bases de conocimiento: procesar por lotes pares contexto-respuesta históricos para identificar qué documentos o plantillas generan más contradicciones, usando el campo `error_type` para clasificar la causa.
- Verificación de cálculos en informes financieros o técnicos: el modelo comprueba cifras de la respuesta contra las del contexto, útil en resúmenes de informes donde un número mal citado es crítico.
- Evaluación de modelos generadores en CI: integrar PrismVerify como test de regresión de fidelidad al cambiar de modelo o de prompt en un pipeline RAG, comparando el F1 agregado entre versiones.
- Despliegue en portátil para investigación: con Q4_K_M o Q5_K_M cabe en GPUs de 4 GB o en CPU, lo que permite a investigadores evaluar datasets de groundedness sin infraestructura dedicada.
- Filtrado de datasets de entrenamiento: marcar respuestas no fieles en corpus sintéticos antes de usarlos para fine-tuning, usando los `unsupported_spans` como señal de localización del error.

## Benchmarks y rendimiento

Resultados del modelo fuente en BF16, según la model card:

| Modelo | RAGTruth F1↑ | HaluEval F1↑ | DocNLI F1↑ | LongRAG-8K F1↑ (@6,5K) | Media 4-bench F1↑ | JSON válido |
|---|---:|---:|---:|---:|---:|---:|
| Flintglass PrismVerify-4B | 0,821 | 0,701 | 0,739 | 0,955 (0,954) | 0,804 | 99,9% |
| Qwen3-4B-Instruct-2507 (base) | 0,680 | 0,699 | 0,612 | 0,890 (0,832) | 0,720 | 83,5% |
| KRLabsOrg/lettucedect-large | 0,777 | 0,634 | 0,579 | 0,798 (0,761) | 0,697 | — |
| vectara/HHEM-2.1-Open | 0,613 | 0,629 | 0,492 | OOM (>178 GB) | — | — |

No se han publicado resultados de benchmarks específicos para las cuantizaciones GGUF en la información disponible; los datos anteriores corresponden al modelo BF16.

## Requisitos de hardware

- VRAM estimada: 2,4 GB (Q4_K_M), 2,7 GB (Q5_K_M), 3,1 GB (Q6_K), 4,0 GB (Q8_0), más overhead de contexto.
- GPU recomendadas: cualquier GPU con 4 GB o más de VRAM para Q4_K_M; para Q8_0 se recomienda 6 GB o más. El autor menciona explícitamente portátiles, CPU y GPUs de 4 GB o más.
- GPU de consumo: sí, cabe en tarjetas de gama media y en portátiles; también puede ejecutarse en CPU.
- Opciones de despliegue: llama.cpp (CLI), Ollama (`ollama run hf.co/flintglass/PrismVerify-4B-GGUF:Q4_K_M`), y cualquier runtime compatible con GGUF. El autor recomienda temperatura 0 para uso determinista.
- Latencia y throughput: no disponibles en la información proporcionada.

## Comparativa con modelos similares

| Modelo | Parámetros | Contexto | F1 medio (4-bench) | JSON válido | Licencia | Formato local |
|---|---|---|---|---|---|---|
| PrismVerify-4B | 4,02B | no disponible | 0,804 | 99,9% | Apache 2.0 | GGUF (Q4 a Q8) |
| Qwen3-4B-Instruct-2507 | 4B | no disponible | 0,720 | 83,5% | Apache 2.0 | safetensors |
| lettucedect-large | no disponible | no disponible | 0,697 | — | no disponible | no disponible |
| HHEM-2.1-Open | no disponible | no disponible | no disponible (OOM en LongRAG-8K) | — | no disponible | no disponible |

PrismVerify-4B supera a las alternativas en los cuatro benchmarks reportados y es el único de la comparativa con pesos GGUF publicados y salida JSON estructurada con fragmentos no soportados.

## Limitaciones y advertencias

- Solo soporta inglés; no debe usarse para verificar contenido en castellano u otros idiomas.
- Es un juez de fidelidad, no un generador: no está diseñado para conversación abierta ni para producir respuestas.
- Los benchmarks publicados corresponden al modelo BF16; las cuantizaciones Q4_K_M y Q5_K_M pueden degradar ligeramente la precisión, aunque el autor las presenta como aptas para evaluación local.
- Riesgo de alucinación del propio juez: como todo modelo, puede emitir veredictos incorrectos, especialmente con contextos ambiguos o afirmaciones que requieren conocimiento externo.
- La ventana de contexto efectiva no está documentada; la evaluación más larga reportada es de 6,5K tokens, por lo que contextos muy extensos podrían degradar el rendimiento.
- Licencia Apache 2.0 permite uso comercial, pero conviene conservar los avisos de atribución del modelo base Qwen3-4B-Instruct-2507.
- El uso recomendado es con temperatura 0; valores superiores pueden romper el formato JSON.
- No dispone de tool calling ni capacidades multimodales, lo que limita su integración en flujos de agente complejos.

## Enlaces

- Modelo GGUF en Hugging Face: https://huggingface.co/flintglass/PrismVerify-4B-GGUF
- Modelo base en Hugging Face: https://huggingface.co/flintglass/PrismVerify-4B
- Modelo Qwen3-4B-Instruct-2507: https://huggingface.co/Qwen/Qwen3-4B-Instruct-2507
- lettucedect-large: https://huggingface.co/KRLabsOrg/lettucedect-large
- HHEM-2.1-Open: https://huggingface.co/vectara/HHEM-2.1-Open
- llama.cpp: https://github.com/ggml-org/llama.cpp
- Ollama: https://ollama.com
