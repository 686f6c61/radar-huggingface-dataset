# guajardo/s25autostudio-npu-pack

## Resumen

`guajardo/s25autostudio-npu-pack` es un paquete de pesos publicado por el usuario guajardo en Hugging Face, distribuido en formatos ONNX y GGUF y etiquetado como compatible con endpoints conversacionales. El repositorio ocupa 16,3 GB y sus metadatos del Hub indican 1.881.825.088 parámetros totales, lo que sitúa el modelo en el entorno de los 1,9 mil millones de parámetros, un rango habitual para inferencia en hardware modesto o aceleradores NPU.

La ficha se redacta a partir de la información pública disponible en el Hub, que es muy limitada: no se especifican arquitectura, licencia, idiomas ni pipeline. La relevancia de este paquete reside en su empaquetado dual ONNX/GGUF, orientado a despliegue en entornos con NPU y en runtimes de inferencia locales, aunque la ausencia de documentación técnica obliga a tratar los datos no confirmados como no disponibles.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | no disponible |
| Parametros totales | 1.881.825.088 (según metadatos del Hub) |
| Parametros activos | no disponible (no se indica que sea MoE) |
| Longitud de contexto | no disponible |
| Tipos de cuantizacion | no disponible (el repo incluye pesos en GGUF y ONNX; no se detallan niveles) |
| Idiomas soportados | no disponible |
| Licencia | no disponible |
| Formato de pesos | ONNX y GGUF (según tags del repositorio) |

## Arquitectura y entrenamiento

No se ha publicado información sobre la arquitectura del modelo en la información disponible. Los tags del repositorio (`onnx`, `gguf`, `endpoints_compatible`, `conversational`) indican que se trata de un modelo conversacional exportado a dos formatos de inferencia, pero no se especifica si la arquitectura subyacente es un transformer denso, un modelo híbrido u otra variante.

Tampoco hay datos sobre el corpus de entrenamiento, el número de tokens procesados, la composición del dataset ni si se aplicaron técnicas de alineación como RLHF o DPO. El recuento de parámetros (aproximadamente 1,9 mil millones) es el único dato estructural disponible y proviene de los metadatos automáticos del Hub.

## Capacidades

- Generación de texto en formato conversacional, según el tag `conversational`.
- Compatibilidad declarada con endpoints de inferencia (`endpoints_compatible`), lo que sugiere soporte para APIs tipo chat completions.
- Exportación a ONNX, orientada a ejecución en runtimes de inferencia y aceleradores NPU.
- Exportación a GGUF, orientada a ejecución con llama.cpp y derivados.
- No se documentan capacidades de tool calling, agentes, razonamiento multi-paso, visión, audio ni modo de razonamiento explícito.
- No se documenta soporte multilingüe.

## Casos de uso

- Despliegue local en equipos con NPU: el paquete ONNX permite ejecutar el modelo en aceleradores neuronales integrados en portátiles y mini-PC compatibles con runtimes ONNX, reduciendo el consumo frente a inferencia en CPU.
- Asistente conversacional embebido: el tag `conversational` y el tamaño de aproximadamente 1,9 mil millones de parámetros lo hacen apto para chatbots ligeros en aplicaciones de escritorio o dispositivos con recursos limitados.
- Integración en servidores de inferencia compatibles con OpenAI: el tag `endpoints_compatible` indica que puede servirse a través de endpoints con esquema de chat completions, facilitando su conexión con clientes existentes.
- Inferencia con llama.cpp u Ollama: la presencia de pesos GGUF permite cargar el modelo en runtimes locales de CPU/GPU sin necesidad de infraestructura dedicada.
- Prototipado de pipelines RAG: al ser un modelo conversacional de tamaño contenido, puede usarse como generador en sistemas de recuperación aumentada en entornos de desarrollo con presupuesto de memoria reducido.
- Evaluación comparativa de formatos: el repositorio ofrece el mismo modelo en ONNX y GGUF, lo que permite medir latencia y throughput entre ambos formatos en un mismo hardware.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la información disponible.

## Requisitos de hardware

- VRAM estimada para inferencia: no disponible de forma oficial. Como referencia orientativa para un modelo de aproximadamente 1,9 mil millones de parámetros, la inferencia en FP16 requeriría del orden de 4 GB de memoria, y en cuantizaciones de 4 bits del orden de 1,5-2 GB; estos valores son estimaciones generales, no datos publicados del repositorio.
- GPU recomendadas: no disponibles. El empaquetado ONNX sugiere orientación a NPU y el GGUF a CPU/GPU de consumo, pero no se documentan modelos concretos.
- Compatibilidad con GPU de consumo: no confirmada; por tamaño, un modelo de este rango cabría previsiblemente en GPUs de consumo con 6-8 GB de VRAM en cuantización, aunque no hay datos oficiales.
- Opciones de despliegue: llama.cpp y derivados (Ollama, entre otros) para los pesos GGUF; runtimes ONNX para los pesos ONNX; servidores compatibles con endpoints de chat según el tag `endpoints_compatible`.
- Latencia y throughput: no disponibles.

## Comparativa con modelos similares

No se dispone de información suficiente para establecer una comparativa fiable: se desconocen la arquitectura, la licencia y el rendimiento del modelo. Como referencia de categoría por tamaño (aproximadamente 1,9 mil millones de parámetros), podrían considerarse modelos abiertos de rango similar, pero no se han proporcionado datos que permitan compararlos con rigor.

| Modelo | Parametros | Contexto | Licencia | Disponibilidad |
|---|---|---|---|---|
| guajardo/s25autostudio-npu-pack | 1.881.825.088 | no disponible | no disponible | Hugging Face (18 descargas) |
| Alternativas de rango similar | no disponible | no disponible | no disponible | no disponible |

## Limitaciones y advertencias

- La información pública es mínima: no hay model card con detalles de entrenamiento, arquitectura ni evaluación.
- Licencia no disponible: no puede asumirse uso comercial permitido; es necesario contactar con el autor antes de desplegarlo en producción.
- Idiomas no declarados: no se puede garantizar el rendimiento en castellano ni en otros idiomas.
- Riesgo de alucinación no evaluado: al no existir benchmarks ni documentación, no hay evidencia sobre la fiabilidad factual del modelo.
- Sesgos desconocidos: sin datos sobre el corpus de entrenamiento no es posible evaluar sesgos.
- Longitud de contexto desconocida: limita el diseño de aplicaciones que dependan de ventanas largas.
- Repositorio con muy poca tracción (18 descargas, 0 likes) y actualizado en diciembre de 2026: conviene verificar la integridad de los pesos y la reproducibilidad antes de usarlo.
- El tamaño del repositorio (16,3 GB) sugiere múltiples artefactos o cuantizaciones; no se detalla su contenido.

## Enlaces

- Repositorio en Hugging Face: https://huggingface.co/guajardo/s25autostudio-npu-pack
