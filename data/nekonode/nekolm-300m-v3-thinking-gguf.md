# nekonode/NekoLM-300M-V3-Thinking-GGUF

## Resumen

NekoLM-300M-V3-Thinking-GGUF es la conversión a formato GGUF del checkpoint de razonamiento de la familia NekoLM-300M-V3, un modelo de lenguaje denso de aproximadamente 300 millones de parámetros (303.350.784 exactamente) entrenado desde cero por el desarrollador independiente nekonode. Se trata de un experimento open source de presupuesto reducido, bilingüe en ruso e inglés, diseñado para ejecutarse localmente en CPU o GPU mediante llama.cpp.

El modelo pertenece a una familia más amplia que incluye variantes Base, Instruct, Thinking, Looped y Vision sobre la misma arquitectura de 300M, además de una generación posterior V4 de 1B con arquitectura MoE y capacidades omni (texto, visión y audio). Esta ficha concreta corresponde únicamente al checkpoint Thinking en GGUF, es decir, la variante que emite trazas de razonamiento mediante etiquetas think antes de la respuesta final.

Su relevancia es fundamentalmente didáctica y experimental: permite estudiar el comportamiento de modelos pequeños a través de pretraining, SFT, trazas de razonamiento y capas con bucles, con un coste de hardware mínimo (alrededor de 320 MB en cuantización Q8_0). No está pensado como sustituto de asistentes de producción de 7B o superiores.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer denso (detalles de capas y atencion no disponibles) |
| Parametros totales | 303.350.784 |
| Parametros activos | No aplica (modelo denso) |
| Longitud de contexto | 2048 tokens (valor usado en el ejemplo de llama-cli de la model card) |
| Tipos de cuantizacion | Q8_0 y F16 |
| Idiomas soportados | Ruso (ru), ingles (en) |
| Licencia | Apache 2.0 |
| Formato de pesos | GGUF (llama.cpp) |

## Arquitectura y entrenamiento

La model card describe el modelo como un transformer denso de aproximadamente 300M de parámetros entrenado desde cero. No se especifican el número de capas, la dimensionalidad del modelo, el número de cabezas de atención ni la composición exacta del dataset de entrenamiento. La familia V3 incluye una variante Looped, lo que sugiere que el autor experimenta con arquitecturas de capas con bucles (looped layers), aunque no se detalla si el checkpoint Thinking incorpora esta técnica.

El entrenamiento se realizó con un presupuesto de cómputo de aficionado ("hobby/indie compute budget"), según indica el propio autor. El pipeline incluye pretraining base, SFT y una fase específica de trazas de razonamiento que da lugar a esta variante Thinking. No se documentan el número de tokens de entrenamiento, la mezcla del dataset, ni si se aplicaron técnicas de RLHF o DPO. La model card menciona explícitamente que el modelo es el resultado de experimentar con "base pretraining, SFT, thinking traces, looped layers y vision" dentro de la familia.

## Capacidades

- Generación de texto conversacional en ruso e inglés, con soporte de diálogo multiturno mediante el modo `-cnv` de llama.cpp.
- Razonamiento con trazas explícitas: emite etiquetas think antes de la respuesta, lo que permite inspeccionar el proceso intermedio.
- Capacidades bilingües limitadas a ruso e inglés; no se documenta soporte de otros idiomas.
- Inferencia local en CPU o GPU gracias a las cuantizaciones Q8_0 (~320 MB) y F16 (~600 MB).
- No se documenta soporte de tool calling, function calling, agentes ni visión en este checkpoint concreto (la visión existe en otra variante de la familia, NekoLM-300M-V3-Vision).
- No se documentan capacidades de audio ni multimodalidad en esta variante.

## Casos de uso

- Experimentación educativa con razonamiento en modelos pequeños: permite observar cómo un modelo de 300M genera trazas think y comparar la calidad del razonamiento frente a la respuesta directa, útil en cursos y talleres sobre LLMs.
- Pruebas locales de llama.cpp en hardware modesto: con ~320 MB en Q8_0 se puede validar un pipeline de inferencia completo (descarga, carga, generación) en un portátil sin GPU dedicada.
- Prototipado rápido de interfaces conversacionales en ruso o inglés: sirve para validar flujos de UI y lógica de chat antes de invertir en un modelo mayor.
- Evaluación de técnicas de cuantización: comparar Q8_0 frente a F16 en un modelo pequeño permite medir el impacto de la cuantización en la coherencia del razonamiento con un coste de cómputo mínimo.
- Investigación sobre modelos bilingües de bajo presupuesto: estudiar el equilibrio ruso/inglés en un modelo entrenado desde cero con recursos limitados.
- Docencia sobre limitaciones de modelos pequeños: usar sus errores factuales y fallos en cadenas de razonamiento largas como material para enseñar a evaluar críticamente las salidas de un LLM.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible.

## Requisitos de hardware

- VRAM estimada para inferencia: aproximadamente 320 MB en Q8_0 y 600 MB en F16, más el overhead del contexto (2048 tokens).
- Cabe en cualquier GPU de consumo moderna (RTX 3060, RTX 4060, RTX 4090) e incluso en GPUs integradas con suficiente memoria compartida.
- Funciona en CPU pura mediante llama.cpp, que es el caso de uso principal indicado por el autor.
- Despliegue recomendado: llama.cpp (`llama-cli`, `llama-server`); también debería funcionar en Ollama y otros frontends compatibles con GGUF, aunque no se documenta explícitamente.
- Parámetros de generación sugeridos por el autor: temperatura 0.5 y repeat penalty 1.15.
- Latencia y throughput: no disponibles en la información proporcionada.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Idiomas | Licencia | Formato |
|---|---|---|---|---|---|
| NekoLM-300M-V3-Thinking-GGUF | 303M | 2048 | ru, en | Apache 2.0 | GGUF |
| Qwen2.5-0.5B-Instruct | ~500M | 32K (según versión) | multilingüe | Apache 2.0 | safetensors, GGUF |
| SmolLM2-360M-Instruct | ~360M | 8K | en (principalmente) | Apache 2.0 | safetensors, GGUF |
| NekoLM-300M-V3-Instruct-GGUF | 303M | no disponible | ru, en | Apache 2.0 | GGUF |

Los modelos comparables de la misma escala (Qwen2.5-0.5B, SmolLM2-360M) ofrecen contextos más largos y, en el caso de Qwen, mayor cobertura idiomática, aunque no se dispone de benchmarks de NekoLM para comparar rendimiento de forma cuantitativa.

## Limitaciones y advertencias

- Modelo entrenado con presupuesto de cómputo de aficionado: el propio autor advierte que cometerá errores factuales y tendrá dificultades con programación compleja y cadenas de razonamiento largas.
- Riesgo elevado de alucinación, especialmente en conocimiento factual y tareas de código.
- Contexto limitado a 2048 tokens, insuficiente para documentos largos o conversaciones extensas.
- Solo soporta ruso e inglés; no se documenta cobertura de castellano.
- No apto para producción como asistente general: el autor lo describe explícitamente como material para experimentación, no como sustituto de modelos de 7B o superiores.
- Licencia Apache 2.0 permite uso comercial, pero las limitaciones técnicas hacen desaconsejable su uso en entornos de producción reales.
- No se documentan sesgos específicos, pero un modelo bilingüe entrenado con datos no especificados puede presentar sesgos culturales y lingüísticos no evaluados.
- El checkpoint Thinking puede generar trazas de razonamiento que no siempre conducen a respuestas correctas, lo que complica su integración en pipelines automatizados.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/nekonode/NekoLM-300M-V3-Thinking-GGUF
- Checkpoint Thinking original (safetensors): https://huggingface.co/nekonode/NekoLM-300M-V3-Thinking
- Variante Base: https://huggingface.co/nekonode/NekoLM-300M-V3-Base
- Variante Instruct: https://huggingface.co/nekonode/NekoLM-300M-V3-Instruct
- Variante Instruct GGUF: https://huggingface.co/nekonode/NekoLM-300M-V3-Instruct-GGUF
- Variante Looped: https://huggingface.co/nekonode/NekoLM-300M-V3-Looped
- Variante Vision: https://huggingface.co/nekonode/NekoLM-300M-V3-Vision
- Generación V4 (1B MoE Omni): https://huggingface.co/nekonode/NekoLM-1B-V4-Omni-Instruct
- llama.cpp: https://github.com/ggml-org/llama.cpp
