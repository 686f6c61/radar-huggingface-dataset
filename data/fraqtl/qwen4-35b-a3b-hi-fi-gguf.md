# fraQtl/Qwen4-35B-A3B-Hi-Fi-GGUF

## Resumen

Qwen4-35B-A3B Hi-Fi GGUF es una cuantización de 4 bits en formato GGUF del modelo multimodal Qwen4-35B-A3B, desarrollado originalmente por el equipo Qwen de Alibaba. La publica el usuario fraQtl, que parte de la cuantización UD-Q4_K_XL de unsloth y aplica su propio redondeo con compensación de error (familia GPTQ) sobre los tensores de compuerta y "up" de los expertos de las capas 0 a 39. El objetivo no es otro que reducir el error de reconstrucción de esos pesos respecto a la cuantización de referencia, manteniendo el resto del archivo byte a byte idéntico.

Se trata de una arquitectura de mezcla de expertos (MoE) con 56.376.690.560 parámetros totales según los pesos en safetensors del modelo base, de los que solo una fracción se activa por token (el sufijo A3B sugiere unos 3.000 millones de parámetros activos). El modelo es image-text-to-text, es decir, acepta imágenes y texto, e incorpora un proyector visual separado (mmproj) en FP16.

La relevancia de esta ficha es doble: por un lado documenta una técnica de redondeo aplicada a cuantizaciones GGUF de modelos MoE; por otro, advierte de que el autor no ha publicado todavía métricas de calidad (KL frente al original, pruebas de respuesta) y de que el soporte de Qwen4 en llama.cpp es experimental. Es, por tanto, un artefacto para evaluar, no para producción sin validación previa.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer con mezcla de expertos (MoE); multimodal image-text-to-text con proyector visual |
| Parametros totales | 56.376.690.560 (según safetensors del modelo base) |
| Parametros activos | Aproximadamente 3.000 millones (deducido del nombre A3B; no confirmado en la información disponible) |
| Longitud de contexto | no disponible |
| Tipos de cuantizacion | GGUF Q4_K_XL (4 bits, formato UD de unsloth); proyector visual mmproj en F16 |
| Idiomas soportados | no disponible |
| Licencia | Apache-2.0 |
| Formato de pesos | GGUF dividido en dos shards (00001-of-00002 y 00002-of-00002) más mmproj-F16.gguf |
| Tamano del repo | 37,1 GB |
| Tamano de los pesos | 36.239.364.384 bytes (dos shards) + 899.283.200 bytes (mmproj) |
| Revision base de la cuantizacion | unsloth/Qwen4-35B-A3B-GGUF, revisión 252c8a4e (UD-Q4_K_XL) |
| Soporte de llama.cpp | build b13023 (soporte experimental de Qwen4) |

## Arquitectura y entrenamiento

El modelo base Qwen4-35B-A3B es un transformer con mezcla de expertos y capacidad multimodal. Esta ficha no dispone de los detalles de entrenamiento del modelo original (número de tokens, composición del dataset, fases de RLHF o DPO), por lo que esos datos deben consultarse en la model card de Qwen/Qwen4-35B-A3B. Lo que sí documenta el autor de la cuantización es el proceso de conversión: se parte del archivo UD-Q4_K_XL de unsloth y se re-redondean 80 tensores (compuerta y "up" de los expertos, bloques 0 a 39) con un redondeo con compensación de error de la familia GPTQ, escribiendo los nuevos códigos sobre las escalas originales de unsloth. El resto del archivo, incluido el shard 2 y el bloque MTP (blk.40), permanece byte a byte idéntico.

La innovación declarada es puramente de cuantización: el error de reconstrucción medio sobre los 80 tensores modificados baja a 0,72 veces el de los códigos de unsloth (0,69 sobre los datos de ajuste), con un 0,6 % de expertos que empeoran. El autor insiste en que esta métrica es una medida de pesos por capa y no de calidad del modelo. El proyector visual mmproj-F16.gguf se copia sin cambios de unsloth. Cabe señalar que el propio autor advierte de que el port de Qwen4 en llama.cpp es experimental: sobre 16 ventanas de texto, la diferencia absoluta media de log-verosimilitud por token entre el bf16 de llama.cpp y la referencia de Hugging Face es de 0,056 (pérdida media 3,429 frente a 3,471).

## Capacidades

- Generación de texto conversacional en formato chat, según la etiqueta "conversational" del repositorio.
- Comprensión de imágenes y texto (pipeline image-text-to-text): descripción de imágenes, respuesta a preguntas visuales y conversación multimodal mediante llama-mtmd-cli.
- Razonamiento y generación de código: capacidades heredadas del modelo base Qwen4-35B-A3B, si bien no se detallan en la información disponible.
- Multilingüismo: no confirmado; la model card no lista idiomas.
- Tool calling y uso como agente: no documentado en la información disponible para esta cuantización.
- Modo de razonamiento explícito (thinking): no documentado en la información disponible.
- Ejecución local en CPU/GPU mediante llama.cpp, con soporte de sharding en dos archivos.

## Casos de uso

- Evaluación de técnicas de cuantización: el archivo sirve para comparar el redondeo con compensación de error de fraQtl frente al UD-Q4_K_XL de unsloth midiendo KL de siguiente token y pruebas de respuesta, una vez el autor publique las puntuaciones pendientes.
- Despliegue local de un MoE multimodal en estaciones de trabajo: con 36,2 GB de pesos en Q4, cabe en GPUs de 48 GB o en configuraciones multi-GPU, y permite probar entrada de imagen y texto sin depender de la nube.
- Prototipado de asistentes que describen imágenes: usando llama-mtmd-cli con el mmproj-F16, se puede construir un pipeline de captioning o VQA para validar ideas antes de invertir en infraestructura.
- Investigación sobre cuantización de MoE: los 80 tensores re-redondeados y la metodología descrita permiten reproducir el experimento y estudiar el impacto del redondeo en las compuertas de los expertos.
- Pruebas de compatibilidad con llama.cpp: útil para validar builds recientes con soporte experimental de Qwen4 y detectar regresiones en la carga y la inferencia.
- Benchmarking de latencia en hardware consumer: al ser un GGUF de 4 bits, permite medir throughput en GPUs de gama alta (por ejemplo, RTX 4090 en configuraciones con offload parcial) y comparar con otras cuantizaciones del mismo modelo.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible. El autor declara explícitamente que las métricas de cercanía al modelo original (KL de siguiente token) y las pruebas de respuesta están pendientes, y que no emite ninguna afirmación de calidad hasta disponer de ellas. La única medida publicada es el error de reconstrucción de los 80 tensores modificados (0,72 veces el de unsloth), que no equivale a calidad del modelo.

## Requisitos de hardware

- VRAM estimada para inferencia: los pesos ocupan 36,2 GB; con overhead de contexto y caché KV conviene prever al menos 40-44 GB para contexto moderado, y más si se amplía la ventana.
- GPU recomendadas: A100 80 GB, H100, L40S 48 GB o RTX A6000 48 GB para carga completa; en GPUs de 24 GB (RTX 4090, RTX 3090) es necesario offload parcial a CPU o dividir capas.
- Cabe en GPU consumer: solo de forma parcial; el shard 1 (24,7 GB) ya roza el límite de una RTX 4090 de 24 GB, por lo que se requiere offload o reparto entre varias GPUs.
- Opciones de despliegue: llama.cpp (build b13023 o posterior, con soporte experimental de Qwen4), llama-cli y llama-mtmd-cli para multimodal. No se documenta soporte en vLLM, TGI u Ollama en la información disponible.
- Latencia y throughput: no disponibles; no se han publicado mediciones.

## Comparativa con modelos similares

| Modelo | Parametros totales | Contexto | Cuantizacion | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| fraQtl/Qwen4-35B-A3B-Hi-Fi-GGUF | 56,4 B (MoE, ~3 B activos) | no disponible | Q4_K_XL con redondeo propio | Apache-2.0 | Hugging Face, 0 descargas |
| unsloth/Qwen4-35B-A3B-GGUF (UD-Q4_K_XL) | 56,4 B (MoE) | no disponible | Q4_K_XL estándar | Apache-2.0 | Hugging Face |
| Qwen/Qwen4-35B-A3B (original) | 56,4 B (MoE) | no disponible | BF16 | Apache-2.0 | Hugging Face |

La comparación se limita al mismo modelo en distintas formas de publicación, ya que la información disponible no incluye datos de rendimiento de alternativas de otros fabricantes. La diferencia entre esta cuantización y la de unsloth es el redondeo de 80 tensores; frente al original, la diferencia es la cuantización a 4 bits y el proyector visual en F16.

## Limitaciones y advertencias

- Calidad no validada: el autor no ha publicado KL frente al original ni pruebas de respuesta; no hay ninguna afirmación de calidad respaldada por métricas.
- Soporte experimental en llama.cpp: el port de Qwen4 es reciente y presenta una diferencia media de log-verosimilitud de 0,056 frente a la referencia de Hugging Face, lo que introduce ruido en cualquier evaluación.
- La métrica de error de reconstrucción (0,72×) mide pesos, no comportamiento; un 0,6 % de expertos empeora con el nuevo redondeo.
- Calidad de imagen no medida: el proyector visual es el de unsloth sin cambios, pero el modelo de lenguaje que interpreta la imagen sí ha sido modificado, por lo que los resultados multimodales pueden diferir y no se han evaluado.
- Idiomas no documentados: no se puede garantizar un rendimiento multilingüe concreto.
- Riesgo de alucinación: inherente a los modelos generativos; sin benchmarks no hay forma de acotarlo.
- Licencia Apache-2.0: permite uso comercial, pero conviene revisar el archivo NOTICE y las condiciones del modelo base y de la cuantización de unsloth.
- Repositorio sin tracción: 0 descargas y 0 likes en el momento de la consulta, sin validación por parte de la comunidad.
- Dependencia de dos shards: deben mantenerse en la misma carpeta; el uso de builds antiguos de llama.cpp puede fallar.

## Enlaces

- Repositorio Hugging Face: https://huggingface.co/fraQtl/Qwen4-35B-A3B-Hi-Fi-GGUF
- Modelo base: https://huggingface.co/Qwen/Qwen4-35B-A3B
- Cuantización de referencia de unsloth: https://huggingface.co/unsloth/Qwen4-35B-A3B-GGUF
- llama.cpp: https://github.com/ggml-org/llama.cpp
