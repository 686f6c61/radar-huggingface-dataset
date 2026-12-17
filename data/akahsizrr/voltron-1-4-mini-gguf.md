# Akahsizrr/voltron-1.4-mini-GGUF

## Resumen

Voltron-1.4 Mini es un modelo de lenguaje de 1,73B parámetros activos desarrollado por Akahsizrr, derivado de LiquidAI/LFM3-1.7B y distribuido en formato GGUF para inferencia local mediante llama.cpp, LM Studio y Ollama. Emplea la arquitectura `Lfm3ForCausalLM` (familia Liquid Foundation Model 3) con soporte nativo de `lfm3` en llama.cpp a partir del build b12128.

El repositorio contiene únicamente las cuantizaciones GGUF del backbone Voltron-1.4 Mini, orientadas a inferencia rápida sin dependencias. El motor completo TransmuteLM M8.5 (SSD/mmap N-Gram + Topos-Morphism Engine) que acompaña a la suite de benchmarks de 24K se distribuye por separado en el repositorio base Akahsizrr/voltron-1.4-mini. El modelo está afinado para código, razonamiento, matemáticas, ciencia e instrucciones, con una ventana de contexto de 32.768 tokens según los comandos de ejemplo de la model card.

Su relevancia radica en ofrecer un modelo compacto (1,25 GB en Q4_K_M) con rendimiento declarado de 111,1 tok/s en una RTX 3060 y resultados de benchmark notables para su tamaño (HumanEval 97,0% pass@1, MATH-500 94,4%), lo que lo hace apto para despliegue en hardware de consumo y entornos con recursos limitados.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Lfm3ForCausalLM (familia Liquid Foundation Model 3) |
| Parametros totales | 1.990.945.600 (~1,99B según metadatos del Hub); 1,73B activos según la model card |
| Parametros activos | 1,73B |
| Longitud de contexto | 32.768 tokens (según `-c 32768` en los ejemplos de la model card) |
| Tipos de cuantizacion | BF16, Q8_0, Q6_K, Q5_K_M, Q4_K_M, Q4_K_S, IQ4_XS, Q3_K_M, Q2_K |
| Idiomas soportados | no disponible |
| Licencia | other (LFM Open License, derivada de LiquidAI/LFM3-1.7B) |
| Formato de pesos | GGUF (safetensors no disponible en este repositorio) |

## Arquitectura y entrenamiento

El modelo se basa en la arquitectura `Lfm3ForCausalLM` de la familia Liquid Foundation Model 3, con 1,73B parámetros activos y un total de ~1,99B según los metadatos del Hub. La model card no detalla la composición interna de la arquitectura (atención, capas, mecanismos híbridos) ni el proceso de entrenamiento (número de tokens, composición del dataset, uso de RLHF/DPO).

La innovación destacable del ecosistema Voltron-1.4 Mini es el motor TransmuteLM M8.5 (SSD/mmap N-Gram + Topos-Morphism Engine), que se emplea para la suite de benchmarks de 24K y se distribuye en el repositorio base Akahsizrr/voltron-1.4-mini, no en este repositorio GGUF. Los archivos GGUF contienen únicamente el backbone cuantizado para inferencia local rápida y sin dependencias. La model card indica que las cuantizaciones se construyeron con soporte nativo `lfm3` en llama.cpp (build b12128 o superior) y se verificaron localmente.

## Capacidades

- Generación de texto conversacional (pipeline text-generation, etiqueta conversational).
- Razonamiento y resolución de problemas, según las etiquetas reasoning, math y science.
- Generación de código: HumanEval 97,0% pass@1 y LiveCodeBench test6 47,7% pass@1 según la model card.
- Matemáticas: MATH-500 94,4% y AIME 2026 61,7% de precisión.
- Seguimiento de instrucciones: IFEval Strict 93,8%, Loose 96,7%, Loose@5 99,5%.
- Soporte de conversación multi-turno mediante `llama-cli -cnv` y servidor compatible con OpenAI (`llama-server`).
- Capacidades multilingües: no disponibles (el campo de idiomas del Hub está vacío).
- Tool calling / function calling: no disponible en la información proporcionada.
- Capacidades de visión o audio: no disponibles.
- Modo de razonamiento con etiquetas think: no disponible en la información proporcionada.

## Casos de uso

- Asistente de código en local: el modelo puede generar y completar código con HumanEval 97,0% pass@1, integrándose en editores o pipelines mediante `llama-server` con API compatible con OpenAI, sin salida a la nube.
- Resolución de problemas matemáticos y científicos: con MATH-500 94,4% y GPQA Diamond 63,6%, es adecuado para tutores o asistentes de estudio que operan en local sobre hardware de consumo.
- Atención al cliente automatizada: la ventana de 32.768 tokens y el modo conversacional (`-cnv`) permiten gestionar conversaciones multi-turno con contexto largo en una máquina con GPU de gama media.
- Despliegue en edge y dispositivos con poca memoria: las cuantizaciones Q3_K_M (1,03 GB) y Q2_K (836 MB) permiten ejecutar el modelo en equipos con 1-2 GB de VRAM o en Apple Silicon con memoria unificada.
- Generación de texto en producción con throughput alto: los 111,1 tok/s en Q4_K_M sobre una RTX 3060 lo hacen viable para servicios de generación de texto de baja latencia en una sola GPU de consumo.
- Evaluación de seguimiento de instrucciones: con IFEval Loose 99,5%, puede usarse como modelo de referencia para tareas de instrucción estricta en prototipos y pruebas de pipelines.
- Prototipado rápido con Ollama o LM Studio: la disponibilidad de GGUF y el comando `ollama run hf.co/Akahsizrr/voltron-1.4-mini-GGUF:Q4_K_M` facilitan pruebas sin infraestructura dedicada.

## Benchmarks y rendimiento

Los resultados publicados en la model card corresponden a la configuración completa BF16 + motor M8.5 con presupuesto de 24K, no necesariamente a los GGUF de este repositorio:

| Benchmark | Voltron-1.3 Mini | Voltron-1.4 Mini | Delta vs 1.3 |
|---|---|---|---|
| LiveCodeBench test6 pass@1 | 39,0% | 47,7% | +8,7 pp |
| LiveCodeBench test6 pass@5 | 48,0% | 61,7% | +13,7 pp |
| HumanEval pass@1 | 95,1% | 97,0% | +1,8 pp |
| MATH-500 | 94,4% | 94,4% | +0,0 pp |
| GPQA Diamond | 62,1% | 63,6% | +1,5 pp |
| AIME 2026 Accuracy / pass@any | 57,5% / 80,0% | 61,7% / 80,0% | +4,2 pp / +0,0 pp |
| IFEval Strict / Loose / Loose@5 | 92,8% / 94,7% / 99,1% | 93,8% / 96,7% / 99,5% | +1,0 / +2,0 / +0,4 pp |

No se han publicado resultados de benchmarks específicos para las cuantizaciones GGUF de este repositorio en la información disponible.

## Requisitos de hardware

- VRAM estimada para inferencia (según tamaño del archivo GGUF):
  - Q2_K: 836 MB
  - Q3_K_M: 1,03 GB
  - IQ4_XS: 1,15 GB
  - Q4_K_S: 1,20 GB
  - Q4_K_M: 1,25 GB (recomendado por defecto)
  - Q5_K_M: 1,44 GB
  - Q6_K: 1,64 GB
  - Q8_0: 2,12 GB
  - BF16: 3,99 GB
- GPU recomendadas: RTX 3060 verificada en la model card con 111,1 tok/s en Q4_K_M. No se especifican otras GPU.
- Cabe en GPU de consumo: sí, desde GPUs con ~1-2 GB de VRAM efectiva en cuantizaciones bajas; Q8_0 requiere 4 GB+ de VRAM o Apple Silicon según la model card.
- Opciones de despliegue: llama.cpp (build b12128 o superior con soporte `lfm3`), llama-cli, llama-server (API compatible con OpenAI), LM Studio, Ollama.
- Latencia y throughput estimados: 111,1 tok/s de generación en Q4_K_M sobre RTX 3060 (dato verificado localmente según la model card). No se proporcionan datos de latencia para otras cuantizaciones o GPU.

## Comparativa con modelos similares

No se dispone de datos comparativos con modelos de la misma categoría en la información proporcionada. El modelo base LiquidAI/LFM3-1.7B es el único comparable directo conocido, pero no se incluyen sus métricas en la model card de este repositorio.

| Modelo | Parámetros | Contexto | Licencia | Disponibilidad |
|---|---|---|---|---|
| Voltron-1.4 Mini (este) | 1,73B activos / ~1,99B totales | 32.768 tokens | LFM Open License | GGUF en este repo; BF16 en repo base |
| LiquidAI/LFM3-1.7B | 1,7B (según nombre) | no disponible | LFM Open License | Hugging Face |
| Otros modelos comparables | no disponible | no disponible | no disponible | no disponible |

## Limitaciones y advertencias

- Sesgos conocidos: no disponibles en la información proporcionada.
- Riesgo de alucinación: no se documenta; como modelo de 1,73B parámetros activos, es esperable un riesgo relevante en tareas de conocimiento abierto y matemáticas complejas, aunque los benchmarks declarados son altos.
- Limitaciones de contexto o idioma: el campo de idiomas del Hub está vacío; no se especifica cobertura multilingüe. El contexto máximo documentado es de 32.768 tokens.
- Restricciones de licencia: licencia "other" (LFM Open License); es necesario revisar los términos completos de la LFM Open License antes de uso comercial, ya que la model card no detalla las condiciones.
- Caveat importante: los benchmarks publicados corresponden a la configuración BF16 + motor TransmuteLM M8.5 con presupuesto de 24K, que no está incluida en este repositorio GGUF. El rendimiento de los GGUF puede diferir.
- El modelo requiere una versión reciente de llama.cpp (b12128 o superior) con soporte `lfm3`; versiones anteriores no cargarán los archivos.
- Las cuantizaciones Q2_K y Q3_K_M pueden degradar la calidad en matemáticas y código, según advierte la propia model card.
- El repositorio tiene 0 descargas y 1 like en el momento de la consulta; no hay evidencia comunitaria de uso en producción.

## Enlaces

- Repositorio GGUF: https://huggingface.co/Akahsizrr/voltron-1.4-mini-GGUF
- Repositorio base Voltron-1.4 Mini: https://huggingface.co/Akahsizrr/voltron-1.4-mini
- Modelo base LiquidAI/LFM3-1.7B: https://huggingface.co/LiquidAI/LFM3-1.7B
