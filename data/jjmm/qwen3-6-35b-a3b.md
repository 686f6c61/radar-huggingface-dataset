# jjmm/Qwen3.6-35B-A3B

## Resumen

Qwen3.6-35B-A3B es un modelo de lenguaje causal multimodal (texto e imagen) desarrollado por el equipo Qwen de Alibaba, publicado en su primera variante open-weight de la serie 3.6. Se trata de un modelo de arquitectura Mixture of Experts (MoE) con 35.000 millones de parametros totales y aproximadamente 3.000 millones activos por token, lo que permite un rendimiento cercano a modelos densos de mayor tamano con un coste computacional mucho menor en inferencia.

El modelo esta disenado para priorizar la estabilidad y la utilidad en entornos reales, con especial enfasis en el desarrollo de software agentico: razonamiento a nivel de repositorio, flujos de trabajo de frontend y una nueva capacidad de "Thinking Preservation" que retiene el contexto de razonamiento de mensajes historicos para reducir la sobrecarga en desarrollo iterativo. Su contexto nativo de 262.144 tokens, extensible hasta 1.010.000 tokens, lo posiciona como una opcion solida para tareas de contexto largo.

Este repositorio concreto (jjmm/Qwen3.6-35B-A3B) es una copia o espejo del modelo original de Qwen, con licencia Apache 2.0 y formato de pesos safetensors compatible con Transformers, vLLM, SGLang y KTransformers.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer causal con encoder de vision, Mixture of Experts (MoE) y capas hibridas Gated DeltaNet / Gated Attention |
| Parametros totales | 35.951.822.704 (~35B) |
| Parametros activos | ~3B (8 expertos enrutados + 1 compartido de 256) |
| Longitud de contexto | 262.144 tokens nativo, extensible hasta 1.010.000 tokens |
| Tipos de cuantizacion | no disponible (compatible con cuantizacion estandar via Transformers/vLLM/SGLang) |
| Idiomas soportados | no disponible |
| Licencia | Apache 2.0 |
| Formato de pesos | safetensors (Transformers) |

## Arquitectura y entrenamiento

La arquitectura combina capas de atencion lineal Gated DeltaNet con capas de atencion completa Gated Attention en un patron hibrido: 10 bloques de (3 x (Gated DeltaNet -> MoE) -> 1 x (Gated Attention -> MoE)). El modelo tiene 40 capas, dimension oculta de 2048, embedding de tokens de 248.320 (con padding) y un modulo MoE con 256 expertos, de los cuales se activan 8 enrutados mas 1 compartido, con dimension intermedia de experto de 512. Las cabezas de atencion lineal son 32 para V y 16 para QK (dimension 128), mientras que la atencion con compuerta usa 16 cabezas para Q y 2 para KV (dimension 256, RoPE de 64).

El entrenamiento incluye fases de pre-entrenamiento y post-entrenamiento, con Multi-Token Prediction (MTP) entrenado en multiples pasos. El modelo incorpora un encoder de vision para tareas image-text-to-text. No se dispone de datos detallados sobre el numero de tokens de entrenamiento, la composicion del dataset ni si se emplearon tecnicas concretas de RLHF o DPO, ya que esa informacion no aparece en la model card proporcionada.

## Capacidades

- Generacion de texto y razonamiento en conversaciones multi-turno.
- Comprension de imagenes (pipeline image-text-to-text) mediante encoder de vision.
- Programacion y desarrollo de software agentico: razonamiento a nivel de repositorio y flujos de frontend.
- Soporte de tool calling / function calling (compatible con endpoints de Hugging Face).
- Razonamiento multi-paso para agentes.
- Modo de "Thinking Preservation": retencion del contexto de razonamiento de mensajes historicos para desarrollo iterativo.
- Capacidades multilingues: no se detallan los idiomas concretos en la informacion disponible.
- Contexto largo: hasta 262.144 tokens nativos y 1.010.000 extendidos.

## Casos de uso

- Desarrollo de software agentico en repositorios: el modelo puede analizar y modificar codigo a nivel de repositorio completo gracias a su contexto de 262.144 tokens y su entrenamiento especifico en tareas SWE-bench, integrándose en pipelines de CI/CD para revisiones automatizadas.
- Asistentes de programacion con memoria de razonamiento: la capacidad de Thinking Preservation permite mantener el hilo de razonamiento entre iteraciones, reduciendo la repeticion de contexto en sesiones de depuracion o refactorizacion.
- Generacion de interfaces frontend: el enfasis en flujos de trabajo de frontend lo hace adecuado para generar y modificar componentes de interfaz a partir de descripciones o capturas de pantalla (gracias al encoder de vision).
- Analisis de documentos e imagenes largos: con contexto extensible hasta 1M de tokens y soporte de vision, puede procesar informes extensos con figuras, diagramas o capturas.
- Atencion al cliente automatizada multi-turno: gestiona conversaciones largas con contexto amplio, manteniendo coherencia en hilos extensos.
- Automatizacion de tareas de terminal: su rendimiento en Terminal-Bench 2.0 lo hace util para agentes que ejecutan comandos y resuelven tareas de sistema.
- Investigacion y prototipado rapido: al ser Apache 2.0 y compatible con vLLM/SGLang, permite despliegues experimentales sin restricciones de licencia.

## Benchmarks y rendimiento

Los resultados publicados en la model card (categoria Language / Coding Agent) son los siguientes:

| Benchmark | Qwen3.5-27B | Gemma4-31B | Qwen3.5-35BA3B | Gemma4-26BA4B | Qwen3.6-35BA3B |
|---|---|---|---|---|---|
| SWE-bench Verified | 75.0 | 52.0 | 70.0 | 17.4 | 73.4 |
| SWE-bench Multilingual | 69.3 | 51.7 | 60.3 | 17.3 | 67.2 |
| SWE-bench Pro | 51.2 | 35.7 | 44.6 | 13.8 | 49.5 |
| Terminal-Bench 2.0 | no disponible | no disponible | no disponible | no disponible | no disponible |

Nota: la tabla original fue truncada en la informacion proporcionada; los datos de Terminal-Bench 2.0 y de otras categorias (razonamiento, matematicas, vision, etc.) no estan disponibles en el material recibido. No se han inventado cifras.

## Requisitos de hardware

- VRAM estimada para inferencia: con 35B parametros totales en safetensors (repo de 71,9 GB), la inferencia en precision completa requiere aproximadamente 70-80 GB de VRAM. Con cuantizacion a 8 bits se reduce a ~35-40 GB; a 4 bits, a ~18-22 GB.
- GPU recomendadas: A100 80GB, H100 80GB o H200 para precision completa; multiples RTX 4090 (24GB) en configuracion tensor-parallel para cuantizaciones de 4-8 bits.
- Cabe en consumer GPU: si, en cuantizacion de 4 bits cabe en una RTX 4090 (24GB) o similar, aunque con margen limitado para contexto largo.
- Opciones de despliegue: Hugging Face Transformers, vLLM, SGLang, KTransformers (segun la model card).
- Latencia y throughput estimados: no disponibles en la informacion proporcionada. Al ser MoE con ~3B parametros activos, se espera un throughput notablemente superior al de un modelo denso de 35B, pero no hay cifras publicadas en el material recibido.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | SWE-bench Verified | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| Qwen3.6-35B-A3B | 35B totales / 3B activos | 262.144 (ext. 1.010.000) | 73.4 | Apache 2.0 | Hugging Face |
| Qwen3.5-35B-A3B | 35B totales / 3B activos | no disponible | 70.0 | Apache 2.0 | Hugging Face |
| Qwen3.5-27B | 27B densos | no disponible | 75.0 | Apache 2.0 | Hugging Face |
| Gemma4-31B | 31B | no disponible | 52.0 | no disponible | no disponible |
| Gemma4-26B-A4B | 26B totales / 4B activos | no disponible | 17.4 | no disponible | no disponible |

La comparativa se limita a los datos de la model card; no se dispone de informacion adicional sobre contexto, licencia o disponibilidad de los modelos Gemma4 en el material proporcionado.

## Limitaciones y advertencias

- Sesgos conocidos: no se documentan sesgos especificos en la informacion disponible; como todo modelo entrenado con datos web, es probable que herede sesgos de sus datos de entrenamiento.
- Riesgo de alucinacion: no se cuantifica en la model card; debe asumirse riesgo estandar en tareas generativas, especialmente en contextos muy largos.
- Limitaciones de contexto o idioma: los idiomas soportados no estan listados; aunque el modelo es multilingue por diseno de la familia Qwen, no hay confirmacion explicita en el material recibido.
- Restricciones de licencia: Apache 2.0 permite uso comercial sin restricciones significativas, pero se recomienda revisar el LICENSE del repositorio original de Qwen.
- Caveats para produccion: este repositorio (jjmm/Qwen3.6-35B-A3B) es un espejo con 0 descargas y 0 likes; se recomienda usar el repositorio oficial Qwen/Qwen3.6-35B-A3B para garantizar integridad y soporte. El tamano del repo (71,9 GB) implica requisitos de almacenamiento y ancho de banda considerables. La tabla de benchmarks esta parcialmente truncada en la informacion disponible, por lo que faltan categorias clave (razonamiento, matematicas, vision).

## Enlaces

- Repositorio Hugging Face (espejo): https://huggingface.co/jjmm/Qwen3.6-35B-A3B
- Repositorio oficial: https://huggingface.co/Qwen/Qwen3.6-35B-A3B
- Licencia: https://huggingface.co/Qwen/Qwen3.6-35B-A3B/blob/main/LICENSE
- Blog post: https://qwen.ai/blog?id=qwen3.6-35b-a3b
- Qwen Chat: https://chat.qwen.ai
