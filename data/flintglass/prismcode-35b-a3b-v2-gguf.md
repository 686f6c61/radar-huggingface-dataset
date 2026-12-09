# flintglass/PrismCode-35B-A3B-v2-GGUF

## Resumen

PrismCode-35B-A3B-v2 es un modelo de lenguaje especializado en generación de código, construido sobre una arquitectura de mezcla de expertos (MoE) de la familia Qwen3, con 35.505.251.456 parámetros totales y aproximadamente 3.000 millones de parámetros activos por token. Lo desarrolla el usuario flintglass y se distribuye bajo licencia Apache 2.0. El repositorio que nos ocupa, `flintglass/PrismCode-35B-A3B-v2-GGUF`, contiene cuantizaciones verificadas en formato GGUF del modelo base `flintglass/PrismCode-35B-A3B-v2`, pensadas para su ejecución con llama.cpp y Ollama.

El modelo se posiciona como un referente de precisión en tareas de programación con un coste computacional reducido: el autor declara un 84,98 % macro en EvalPlus Strict, un 90,85 % en HumanEval+ y un 79,10 % en MBPP+, además de un 87,50 % en el conjunto fuera de distribución PrismCode-Hard. La propuesta de valor es clara: rendimiento cercano al de modelos mucho más grandes con solo 3.000 millones de parámetros activos, lo que abarata la inferencia y permite desplegarlo en hardware de consumo.

Este repositorio GGUF es relevante ahora porque ofrece cuantizaciones listas para producción (Q4_K_M de unos 21 GB y Q5_K_M de unos 24 GB) que caben en GPUs de 24 GB de VRAM y en equipos Apple Silicon, con verificación en vivo mediante `llama-cli`. La ficha se centra en este artefacto de cuantización, aunque los datos de arquitectura y entrenamiento provienen del modelo base.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Mezcla de expertos (MoE) de la familia Qwen3 |
| Parametros totales | 35.505.251.456 |
| Parametros activos | Aproximadamente 3.000 millones (según denominación A3B) |
| Longitud de contexto | 16.384 tokens (valor recomendado en el quickstart con `--ctx-size 16384`; el máximo del modelo base no está documentado en la información disponible) |
| Tipos de cuantizacion | Q4_K_M (~21 GB) y Q5_K_M (~24 GB) |
| Idiomas soportados | Inglés (en) |
| Licencia | Apache 2.0 |
| Formato de pesos | GGUF (repositorio de cuantizaciones); el modelo base no especifica formato en la información disponible |

## Arquitectura y entrenamiento

El modelo base emplea una arquitectura transformer con mezcla de expertos (MoE), heredada de la familia Qwen3, en la que solo una fracción de los 35.500 millones de parámetros totales se activa por token (aproximadamente 3.000 millones). Este diseño reduce el coste de cómputo por token sin renunciar a la capacidad total del modelo, lo que explica su velocidad de inferencia en hardware moderado. El repositorio GGUF incluye cuantizaciones K-quant (Q4_K_M y Q5_K_M) generadas y verificadas con llama.cpp.

No se dispone en la información proporcionada de datos sobre el número de tokens de entrenamiento, la composición del dataset, ni si se aplicaron técnicas de RLHF o DPO. Tampoco se documentan innovaciones específicas como decodificación especulativa o atención lineal. El autor menciona que el modelo logra su rendimiento con una reducción del 23 % en tokens generados en el conjunto PrismCode-Hard, lo que sugiere una optimización en la eficiencia de la generación, pero no se detalla el mecanismo.

## Capacidades

- Generación de código en lenguajes de programación, con especial énfasis en Python según las etiquetas del repositorio.
- Resolución de problemas de programación de nivel competitivo y de evaluación estricta (HumanEval+, MBPP+).
- Razonamiento orientado a código y tareas de depuración y corrección.
- Generación de texto conversacional (etiqueta `conversational`).
- Compatibilidad con endpoints mediante llama.cpp y Ollama.
- Soporte de plantillas de chat con `--jinja` en llama-server.
- Capacidades multilingües limitadas al inglés según la model card.
- No se documenta soporte de tool calling, function calling ni capacidades de agente en la información disponible.
- No se documenta visión, audio ni modo de razonamiento extendido (etiquetas think) en la información disponible.

## Casos de uso

- Asistente de programación en el IDE: el modelo puede autocompletar funciones y generar fragmentos de código en Python con alta precisión, gracias a su rendimiento del 90,85 % en HumanEval+ y su bajo coste de inferencia con 3.000 millones de parámetros activos.
- Generación de tests unitarios: dado un fragmento de código, el modelo puede producir casos de prueba y aserciones, aprovechando su entrenamiento en tareas de evaluación estricta como MBPP+.
- Corrección y refactorización de código: puede recibir un bloque de código y devolver una versión corregida o reestructurada, útil en pipelines de revisión automática de pull requests.
- Chatbot técnico de soporte para desarrolladores: con 16.384 tokens de contexto, puede mantener conversaciones multi-turno sobre APIs, errores de compilación y patrones de diseño, siempre en inglés.
- Generación de documentación técnica: a partir de firmas de funciones o módulos, el modelo puede redactar docstrings y descripciones de API en inglés.
- Despliegue local en estaciones de trabajo: gracias a las cuantizaciones Q4_K_M y Q5_K_M, puede ejecutarse con llama.cpp u Ollama en equipos con 24 GB de VRAM o Apple Silicon, lo que permite uso offline y privacidad de código propietario.
- Evaluación automatizada de soluciones de código: el modelo puede actuar como generador de soluciones candidatas en entornos de evaluación tipo EvalPlus, con una reducción del 23 % en tokens generados según el autor.

## Benchmarks y rendimiento

| Benchmark | Resultado declarado |
|---|---|
| EvalPlus Strict (macro) | 84,98 % |
| HumanEval+ | 90,85 % |
| MBPP+ | 79,10 % |
| PrismCode-Hard (OOD) | 87,50 % (+5,16 pts, -23 % tokens) |

Los datos provienen de la model card del autor y fueron verificados en vivo con `llama-cli` según la misma fuente. No se dispone de resultados de benchmarks adicionales (MMLU, GSM8K u otros) en la información proporcionada.

## Requisitos de hardware

- VRAM estimada: unos 21 GB para Q4_K_M y unos 24 GB para Q5_K_M, según los tamaños de archivo indicados por el autor.
- GPU recomendadas: tarjetas con 24 GB de VRAM o más, como RTX 4090, A100 o H100; el autor indica que Q4_K_M es adecuado para 24 GB de VRAM.
- Cabe en GPU de consumo: sí, en RTX 4090 (24 GB) con Q4_K_M; Q5_K_M requiere 32 GB o más de RAM según el autor.
- Apple Silicon: el autor recomienda Q4_K_M para Apple Silicon.
- Opciones de despliegue: llama.cpp (`llama-server`), Ollama y cualquier runtime compatible con GGUF.
- Latencia y throughput: no se proporcionan cifras concretas; el autor destaca la "velocidad de MoE con 3B activos" como ventaja, pero sin mediciones numéricas.

## Comparativa con modelos similares

No se dispone en la información proporcionada de datos sobre modelos comparables de la misma categoría (MoE de ~35B con ~3B activos especializados en código) para establecer una comparativa rigurosa. La comparación con alternativas como Qwen3-Coder, DeepSeek-Coder o CodeLlama requeriría datos de parámetros, contexto y benchmarks que no se han facilitado. Por tanto, la comparativa se indica como no disponible.

## Limitaciones y advertencias

- El modelo solo declara soporte de inglés; no se garantiza un rendimiento adecuado en castellano u otros idiomas.
- No se documentan sesgos conocidos, pero al ser un modelo entrenado principalmente con datos de código y texto en inglés, puede reproducir sesgos presentes en esos datos.
- Riesgo de alucinación inherente a los modelos generativos: puede producir código sintácticamente correcto pero funcionalmente incorrecto o APIs inexistentes.
- La longitud de contexto recomendada es de 16.384 tokens; superar ese límite puede degradar la calidad de la generación.
- Aunque la licencia es Apache 2.0 y permite uso comercial, el modelo base y las cuantizaciones deben verificarse por el usuario para cumplir con las obligaciones de atribución.
- El repositorio tiene pocas descargas (564) y cero likes, lo que sugiere una adopción limitada y poca validación comunitaria independiente.
- No se documentan capacidades de tool calling ni de agente, por lo que no debe asumirse su disponibilidad en producción.
- Las cuantizaciones Q4_K_M y Q5_K_M introducen pérdida de precisión respecto al modelo base; para tareas críticas conviene validar los resultados.

## Enlaces

- Repositorio GGUF: https://huggingface.co/flintglass/PrismCode-35B-A3B-v2-GGUF
- Modelo base: https://huggingface.co/flintglass/PrismCode-35B-A3B-v2
- llama.cpp: https://github.com/ggerganov/llama.cpp
- Ollama: https://ollama.com
