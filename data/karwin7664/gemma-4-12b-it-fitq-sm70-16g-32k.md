# karwin7664/gemma-4-12B-it-FITQ-sm70-16G-32k

## Resumen

gemma-4-12B-it-FITQ-sm70-16G-32k es un checkpoint cuantizado del modelo google/gemma-4-12B-it, publicado por el usuario karwin7664 mediante el formato propietario FITQ 1.0 (Fewest-Instruction Trellis Quantization). Se trata de una conversión automática realizada en la infraestructura EPYC2 FITQ Model Factory, que parte del modelo base de Google de 12.000 millones de parámetros y lo reempaqueta en un fichero `.fitq` de 10,87 GB con un bitrate mixto automático y una ventana de contexto objetivo de 32k tokens.

El propósito del checkpoint es ofrecer una versión del modelo base optimizada para GPUs NVIDIA Volta (sm_70), con un objetivo declarado de 16 GiB de VRAM y cuantización de KV cache a 8 bits. El formato FITQ 1.0 se presenta como determinista y portable entre hardware, de modo que el mismo fichero puede ejecutarse en runtimes CUDA sm_80, sm_86, sm_89, sm_90 y sm_120, además de Metal, aunque el dimensionado de VRAM y KV está ajustado específicamente para Volta.

La relevancia de esta ficha es limitada pero concreta: permite ejecutar un modelo multimodal any-to-any de 12B en hardware Volta (como la Tesla V100) con un presupuesto de memoria ajustado, algo que con los pesos originales en precisión completa resultaría inviable. No obstante, el repositorio no incluye información sobre idiomas soportados, datos de entrenamiento ni resultados de benchmarks, y su adopción es prácticamente nula (0 descargas, 0 likes en el momento de la consulta).

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | no disponible (modelo base gemma-4-12B-it; el formato FITQ no detalla la arquitectura interna) |
| Parametros totales | 12B (según el nombre del modelo base) |
| Parametros activos | no disponible |
| Longitud de contexto | 32k tokens (contexto objetivo declarado en la conversión) |
| Tipos de cuantizacion | FITQ 1.0 con bitrate mixto automático (Auto mixed-width); KV cache q8 |
| Idiomas soportados | no disponible |
| Licencia | apache-2.0 (heredada del modelo base) |
| Formato de pesos | `.fitq` (FITQ 1.0), 10,87 GB |

## Arquitectura y entrenamiento

No se dispone de información sobre la arquitectura interna del modelo base google/gemma-4-12B-it en la información proporcionada; la model card del checkpoint cuantizado no describe la arquitectura (transformer, MoE u otra), ni los datos de entrenamiento, número de tokens, composición del dataset o procesos de alineación como RLHF o DPO. La única información técnica disponible se refiere al proceso de cuantización.

El checkpoint se ha generado con FITQ 1.0 (Fewest-Instruction Trellis Quantization), un formato de cuantización por trellis que produce ficheros deterministas y portables entre hardware. La conversión se realizó en EPYC2 (3× Tesla V100 sm_70) usando el fork público wjsghk7664/fitq-Volta, derivado de Morrowmake/fitq y compatible bit a bit con la especificación FITQ 1.0. El resultado es un fichero de 10,87 GB con bitrate mixto automático y verificación de integridad superada (`fitq verify PASS`, SHA-256 b8716b5f80f22345f88e52f2...). La model card advierte que, para inferencia nativa rápida en V100, se recomienda el formato VoltaXceed FITQ-128 GGUF en lugar de este `.fitq`.

## Capacidades

- Generación de texto y conversación multi-turno (pipeline declarado any-to-any, heredado del modelo base).
- Procesamiento multimodal any-to-any, según el `pipeline_tag` del repositorio; no se detallan las modalidades concretas soportadas.
- Razonamiento, código y matemáticas: no disponible en la información proporcionada.
- Soporte de tool calling / function calling: no disponible.
- Soporte de agentes y razonamiento multi-paso: no disponible.
- Capacidades multilingües: no disponible (el campo de idiomas no está cumplimentado).
- Modo thinking u otras capacidades especiales: no disponible.

## Casos de uso

- Despliegue en infraestructura Volta existente: el checkpoint está dimensionado para 16 GiB de VRAM en GPUs sm_70 (Tesla V100), lo que permite reutilizar servidores Volta ya amortizados para servir un modelo de 12B sin adquirir hardware Ampere o superior.
- Inferencia con contexto largo en memoria ajustada: la ventana objetivo de 32k tokens con KV cache q8 encaja en escenarios de análisis de documentos extensos, resúmenes de contratos o revisión de código en repositorios grandes sobre una única V100.
- Prototipado de pipelines multimodales: al declararse como any-to-any, sirve para experimentar con entradas y salidas de distintas modalidades en entornos de investigación con presupuesto limitado, aunque las modalidades concretas deben validarse contra el modelo base.
- Evaluación comparativa de formatos de cuantización: útil para medir la pérdida de calidad de FITQ 1.0 frente a los pesos originales o frente a GGUF, dado que el fichero es determinista y verificable por SHA-256.
- Servicio de chat interno o asistente de documentación: con 12B parámetros y 32k de contexto, puede cubrir asistentes conversacionales de uso interno donde la latencia no sea crítica.
- Reproducibilidad de experimentos: la verificación de integridad y la naturaleza determinista del formato permiten replicar exactamente el mismo artefacto en distintos nodos, útil en entornos de auditoría o investigación reproducible.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible.

## Requisitos de hardware

- VRAM estimada: 16 GiB para el objetivo declarado (sm_70, KV cache q8, contexto 32k). El fichero de pesos ocupa 10,87 GB, por lo que el margen restante se destina a KV cache y buffers de ejecución.
- GPU objetivo: NVIDIA Volta (sm_70), típicamente Tesla V100 de 16 GB.
- GPUs compatibles por portabilidad del formato: sm_80, sm_86, sm_89, sm_90 y sm_120 en CUDA, además de Metal; el dimensionado de VRAM/KV/TP está ajustado a Volta.
- GPU de consumo: no disponible; no se confirma compatibilidad con RTX 4090 u otras consumer, y el formato `.fitq` requiere el runtime FITQ, no llama.cpp ni Ollama de forma nativa.
- Opciones de despliegue: runtime FITQ (fork wjsghk7664/fitq-Volta para Volta; Morrowmake/fitq como base). Para V100 se recomienda alternativamente el formato VoltaXceed FITQ-128 GGUF.
- Latencia y throughput: no disponible.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Formato | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| gemma-4-12B-it-FITQ-sm70-16G-32k | 12B | 32k | `.fitq` (10,87 GB) | apache-2.0 | Hugging Face, 0 descargas |
| google/gemma-4-12B-it (original) | 12B | no disponible | safetensors (precisión completa) | apache-2.0 | Hugging Face (oficial) |
| VoltaXceed FITQ-128 GGUF (recomendado por el autor para V100) | 12B (derivado) | no disponible | GGUF | no disponible | no disponible |

La comparación con alternativas de otros fabricantes no está disponible en la información proporcionada.

## Limitaciones y advertencias

- Ausencia total de datos de evaluación: no hay benchmarks, ni comparación de perplejidad frente al modelo original, por lo que se desconoce la degradación introducida por la cuantización FITQ 1.0.
- La model card reconoce implícitamente que el `.fitq` para sm_70 se genera "por compatibilidad" y recomienda VoltaXceed FITQ-128 GGUF para inferencia rápida nativa en V100; el rendimiento de este checkpoint en Volta puede no ser óptimo.
- El formato `.fitq` requiere un runtime específico (FITQ), lo que limita la integración con ecosistemas estándar como vLLM, TGI, llama.cpp u Ollama.
- Idiomas soportados no declarados: no es posible garantizar calidad en castellano ni en otros idiomas sin validación empírica.
- Riesgo de alucinación y sesgos: no documentados para este checkpoint; deben asumirse los del modelo base, que tampoco se detallan aquí.
- Repositorio sin tracción: 0 descargas y 0 likes, sin issues ni validación comunitaria; la autoría es de un usuario individual, no de Google.
- La licencia apache-2.0 se hereda del modelo base según la model card, pero conviene verificar los términos upstream de google/gemma-4-12B-it antes de un uso comercial, ya que las condiciones de los modelos Gemma han variado históricamente entre versiones.
- El hash SHA-256 está truncado en la model card; la verificación completa requiere consultar `SHA256SUMS.txt` en el repositorio.

## Enlaces

- Repositorio Hugging Face: https://huggingface.co/karwin7664/gemma-4-12B-it-FITQ-sm70-16G-32k
- Modelo base: https://huggingface.co/google/gemma-4-12B-it
- Especificación del formato FITQ 1.0: https://github.com/Morrowmake/fitq/blob/main/FORMAT.md
- Repositorio FITQ base: https://github.com/Morrowmake/fitq
- Fork para Volta: https://github.com/wjsghk7664/fitq-Volta
- Fichero de sumas de verificación: https://huggingface.co/karwin7664/gemma-4-12B-it-FITQ-sm70-16G-32k/blob/main/SHA256SUMS.txt
