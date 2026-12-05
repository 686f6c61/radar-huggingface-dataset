# artao/tpn-koth-v4r-c-1205-v1-w4

## Resumen

tpn-koth-v4r-c-1205-v1-w4 es una cuantización GGUF en formato Q8_0 del modelo SmolLM2-135M-Instruct de Hugging Face, publicada por el usuario artao dentro del ecosistema True Performance Network (TPN). No se trata de un modelo entrenado desde cero, sino de una variante cuantizada que participó y ganó la competición "King of the TPN" identificada como koth-v4r-c-1205, versión 1. El modelo base es un transformer decoder-only de 134.515.008 parámetros (~135M) orientado a generación de texto conversacional.

La relevancia de esta ficha es acotada: el interés principal reside en la metodología de evaluación de TPN Workbench, que mide la fidelidad de la cuantización respecto al modelo original token a token mediante divergencia KL, además de un benchmark de conocimiento. Los datos publicados indican una fidelidad del 99,5 % (KL medio de 0,00514 nats) frente a SmolLM2-135M-Instruct en Q8_0, con un incremento de perplejidad del 0,4 %.

No hay información sobre licencia, idiomas soportados ni detalles de entrenamiento más allá de la herencia del modelo base. El tamaño del repositorio es de 0,1 GB y no registra descargas ni likes en el momento de la consulta.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer decoder-only (heredada de SmolLM2-135M-Instruct) |
| Parametros totales | 134.515.008 |
| Parametros activos | no aplica (modelo denso, no MoE) |
| Longitud de contexto | no disponible en la informacion proporcionada (el modelo base SmolLM2-135M-Instruct soporta 8.192 tokens, dato no confirmado en esta ficha) |
| Tipos de cuantizacion | Q8_0 (GGUF); el repositorio contiene el fichero `SmolLM2-135M-Instruct-Q8_0.gguf` |
| Idiomas soportados | no disponible |
| Licencia | no disponible |
| Formato de pesos | GGUF |

## Arquitectura y entrenamiento

El modelo hereda la arquitectura de SmolLM2-135M-Instruct: un transformer decoder-only denso de aproximadamente 135 millones de parámetros. No se ha realizado entrenamiento adicional ni fine-tuning según la información disponible; la model card describe el artefacto como una cuantización del fichero `SmolLM2-135M-Instruct-Q8_0.gguf` procedente del repositorio artao/c53-3 en el commit `3027dc3cf9bfbb4da872279c621cde9efd52d873`.

La innovación declarada no está en el entrenamiento sino en el proceso de selección y medida: la competición koth-v4r-c-1205 evalúa candidatos cuantizados frente a un control F16 sobre un corpus privado, midiendo divergencia KL por capa y fidelidad global. El resultado reportado es un KL de 0,02003 nats en P99 (puntuación KL 0,9802) y un KL medio de 0,00514 nats en la comparación de fidelidad, con una retención del 99,5 % de las predicciones del siguiente token del original. No se dispone de información sobre composición del dataset de entrenamiento original ni sobre técnicas de RLHF o DPO aplicadas al modelo base.

## Capacidades

- Generación de texto conversacional en formato instruct, heredada de SmolLM2-135M-Instruct.
- Razonamiento básico y respuesta a instrucciones de corta longitud, limitado por el tamaño del modelo (135M parámetros).
- Soporte de tool calling / function calling: no disponible en la información proporcionada.
- Soporte de agentes y razonamiento multi-paso: no disponible; el tamaño del modelo hace poco probable un rendimiento robusto en este escenario.
- Capacidades multilingües: no disponible.
- Capacidades especiales (modo thinking, visión, audio): no disponibles.
- Compatibilidad con endpoints: la etiqueta `endpoints_compatible` sugiere despliegue mediante infraestructura compatible con la API de Hugging Face.

## Casos de uso

- Pruebas de infraestructura de inferencia: el modelo, de 0,1 GB y formato GGUF Q8_0, sirve para validar pipelines de despliegue con llama.cpp u Ollama antes de escalar a modelos mayores, gracias a su reducido consumo de memoria (589.824 KB medidos en GPU según la model card).
- Evaluación de fidelidad de cuantizaciones: útil como referencia para comparar metodologías de cuantización, dado que TPN publica métricas de KL por capa y retención de predicciones.
- Generación de texto embebida en dispositivos de recursos limitados: con ~135M parámetros y Q8_0, puede ejecutarse en CPU o GPUs de gama baja para tareas de completado corto.
- Prototipado de asistentes conversacionales simples: adecuado para validar flujos de diálogo multi-turno antes de sustituir por un modelo mayor, aunque con calidad limitada por el tamaño.
- Docencia y experimentación: modelo pequeño y de bajo coste para demostrar conceptos de cuantización, divergencia KL y evaluación con lm-eval.
- Benchmarking comparativo de cuantizaciones: permite reproducir la comparación Q8_0 frente a F16 documentada en la model card y contrastar la pérdida de perplejidad (+0,4 %).

## Benchmarks y rendimiento

Los únicos datos publicados en la información disponible son los de TPN Workbench:

| Benchmark | Puntuación | ± stderr | Configuración | Fecha |
|---|---:|---:|---|---|
| Fluid Knowledge · Q8_0 | 1,9 | – | 0-shot | 2026-12-02 |

| Chequeo de fidelidad | Comparado con | Cuantización | KL medio | Retención | Perplejidad | Fecha |
|---|---|---|---:|---:|---:|---|
| Comparación | SmolLM2-135M-Instruct @ 12fd25f | Q8_0 | 0,00514 | 99,5 % | +0,4 % | 2026-11-17 |

No se han publicado resultados de benchmarks estándar (MMLU, HumanEval, GSM8K) en la información disponible.

## Requisitos de hardware

- VRAM estimada: 589.824 KB (~576 MB) medidos en GPU según la model card, coherente con un Q8_0 de ~135M parámetros.
- GPU recomendadas: cualquier GPU con al menos 1 GB de VRAM libre; no requiere A100 ni H100. Cabe holgadamente en RTX 4090, RTX 3060, GTX 1650 y similares.
- Cabe en GPU de consumo: sí, en prácticamente cualquier GPU consumer e incluso en CPU.
- Opciones de despliegue: llama.cpp, Ollama, y cualquier runtime compatible con GGUF; la etiqueta `endpoints_compatible` sugiere también despliegue vía endpoints de Hugging Face.
- Latencia y throughput: no disponibles en la información proporcionada.

## Comparativa con modelos similares

| Modelo | Parámetros | Contexto | Formato | Licencia | Notas |
|---|---:|---|---|---|---|
| tpn-koth-v4r-c-1205-v1-w4 | 134,5M | no disponible | GGUF Q8_0 | no disponible | Cuantización de SmolLM2-135M-Instruct con fidelidad medida |
| SmolLM2-135M-Instruct | 135M | 8.192 tokens (según documentación del modelo base, no confirmado aquí) | safetensors | Apache 2.0 (según el modelo base, no confirmado en esta ficha) | Modelo original de referencia |
| SmolLM2-360M-Instruct | 360M | 8.192 tokens (según documentación del modelo base) | safetensors, GGUF | Apache 2.0 | Alternativa de mayor tamaño de la misma familia |

No se dispone de datos de rendimiento comparables entre estos modelos en la información proporcionada.

## Limitaciones y advertencias

- Licencia no declarada: no se puede confirmar si el uso comercial está permitido; conviene verificar la licencia del modelo base (SmolLM2-135M-Instruct) antes de usarlo en producción.
- Idiomas soportados no documentados: se desconoce la cobertura multilingüe real.
- Riesgo de alucinación elevado por el tamaño reducido (135M parámetros); no apto para tareas que requieran precisión factual.
- Contexto y calidad conversacional limitados en comparación con modelos de mayor tamaño.
- Modelo sin descargas ni validación comunitaria en el momento de la consulta; procede de una competición interna de TPN y su adopción general no está contrastada.
- Los benchmarks publicados (Fluid Knowledge 1,9; KL medio 0,00514) proceden de la propia plataforma TPN y no son directamente comparables con evaluaciones estándar de la industria.
- La fecha de creación indicada (2026-12-05) es futura respecto a la fecha habitual de consulta; conviene verificar la integridad del repositorio.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/artao/tpn-koth-v4r-c-1205-v1-w4
- Modelo base: https://huggingface.co/HuggingFaceTB/SmolLM2-135M-Instruct
- Repositorio de origen de la cuantización: https://huggingface.co/artao/c53-3
- Plataforma TPN Workbench: https://bench.trueperformancenetwork.com
- Modelos TPN Workbench en Hugging Face: https://huggingface.co/models?other=tpn-workbench
