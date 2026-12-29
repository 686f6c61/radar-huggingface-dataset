# MobiusDevelopment/Dory2.0-4B-BF16

## Resumen

Dory2.0-4B es un modelo de lenguaje de 4.116.202.816 parámetros (aproximadamente 4B) desarrollado por NVIDIA dentro de su línea Nemotron Labs, distribuido en el Hub por el usuario MobiusDevelopment en formato GGUF BF16 para llama.cpp. Se trata de un modelo de arquitectura híbrida denominada "looped hybrid gated delta product (GDP)" con atención, entrenado con Elastic Latent Recurrence, una técnica que permite aplicar repetidamente un bloque compartido de capas (entre 1 y 4 bucles, k) para aumentar el cómputo por token sin añadir parámetros.

La relevancia del modelo reside en que un único checkpoint puede ajustar su presupuesto de cómputo por petición, mejorando la precisión en razonamiento a medida que se incrementan los bucles, mientras reduce el número de tokens generados. Según la model card, con cuatro bucles AIME25 pasa de 74,8 a 94,6 y SWE-bench Verified de 47,1 a 65,5. Soporta una longitud de contexto de hasta 256K tokens, está orientado a inglés y se publica bajo licencia OpenMDW 1.1, con uso comercial permitido.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Looped hybrid gated delta product (GDP) + atención, con Elastic Latent Recurrence |
| Parametros totales | 4.116.202.816 (~4B) |
| Parametros activos | No es MoE; el cómputo se escala mediante bucles (k de 1 a 4) sobre un bloque compartido |
| Longitud de contexto | Hasta 256K tokens |
| Tipos de cuantizacion | BF16 (GGUF); la model card menciona también NVFP4 y GGUF en el modelo original |
| Idiomas soportados | Inglés (en) |
| Licencia | OpenMDW 1.1 (uso comercial y no comercial permitido) |
| Formato de pesos | GGUF (BF16), para llama.cpp; el modelo original está en BF16 |

## Arquitectura y entrenamiento

Dory2.0-4B emplea una arquitectura híbrida que combina capas de gated delta product (GDP) con atención. El diagrama de la model card describe un bloque de entrada de 14 capas, un bloque compartido de 24 capas que se ejecuta k veces (k entre 1 y 4, elegido por petición) y un bloque de salida de 14 capas antes de la cabeza LM. En cada bucle se suma de nuevo la salida del bloque de entrada (h_in) y se recibe una condición de bucle (c_i) que codifica su posición y el presupuesto de bucles. Esta recurrencia latente elástica permite escalar el cómputo de inferencia sin cambiar de checkpoint.

El entrenamiento se apoya en los datasets de NVIDIA `nvidia/nemotron-pre-training-datasets` y `nvidia/nemotron-post-training-v3`. La model card no detalla el número de tokens de preentrenamiento ni la composición del dataset, y las fechas de corte aparecen como "TODO" en el texto original. Como innovaciones destacables, el modelo soporta caché KV de solo último bucle (last-loop KV caching), que mantiene la memoria de atención en el footprint de un solo bucle independientemente de k, y decodificación autoespeculativa, en la que el mismo checkpoint genera borradores con un bucle y los verifica con un número mayor de bucles.

## Capacidades

- Generación de texto y razonamiento general en inglés.
- Razonamiento matemático avanzado: AIME25, AIME26, IMO-AnswerBench según los benchmarks reportados.
- Razonamiento sobre código y tareas de ingeniería de software (SWE-bench Verified).
- Razonamiento agéntico y de múltiples pasos: la model card cita τ³-Banking y AA-LCR.
- Ajuste del cómputo por petición mediante el número de bucles (k de 1 a 4), sin cambiar de modelo.
- Decodificación autoespeculativa integrada para acelerar la generación.
- Caché KV de último bucle para reducir memoria de atención.
- Modo conversacional (pipeline text-generation, tag conversational).
- No se documentan capacidades de visión, audio ni tool calling explícito en la información disponible.

## Casos de uso

- Razonamiento matemático de alta dificultad: con k=4 el modelo alcanza 94,6 en AIME25, por lo que puede usarse en pipelines de resolución de problemas competición o verificación matemática donde se prioriza precisión sobre latencia.
- Agentes de ingeniería de software: SWE-bench Verified sube de 47,1 (k=1) a 65,5 (k=4), lo que permite integrarlo en flujos de resolución de issues y parcheo de código con presupuesto de cómputo ajustable según la dificultad de la tarea.
- Atención al cliente y conversación multi-turno: la ventana de hasta 256K tokens permite mantener contexto extenso de conversaciones o documentación de soporte en inglés.
- Razonamiento agéntico con múltiples pasos: su rendimiento en τ³-Banking y AA-LCR lo hace adecuado para tareas de planificación y uso de herramientas en entornos simulados, ajustando k según el presupuesto de latencia.
- Despliegue en hardware modesto: al ser un modelo de 4B en GGUF BF16 (repo de 8,2 GB), puede ejecutarse en llama.cpp en GPUs de consumo, sirviendo como alternativa local a modelos de mayor tamaño.
- Inferencia con coste controlado por tarea: la model card indica que con k=2 el coste por tarea resuelta se reduce en la mayoría de benchmarks frente a k=1, útil en servicios donde se factura por tarea completada.
- Decodificación acelerada en producción: la decodificación autoespeculativa con el mismo checkpoint evita desplegar un modelo borrador separado, simplificando la infraestructura de serving.

## Benchmarks y rendimiento

La model card incluye una tabla comparativa con Dory2.0-4B en k=1 a 4 frente a Qwen3.5 4B, Qwen3.5 9B, Gemma4 12B, Gemma4 26B-A4B y Qwen3.6 35B-A3B. Los datos numéricos completos de la tabla no están disponibles en la información proporcionada (la tabla aparece truncada), pero sí se citan los siguientes valores:

| Benchmark | Dory2.0-4B k=1 | Dory2.0-4B k=4 | Notas |
|---|---|---|---|
| AIME25 | 74,8 | 94,6 | Mejor puntuación entre los modelos comparados según la model card |
| SWE-bench Verified | 47,1 | 65,5 | Mejora con el número de bucles |
| τ³-Banking | no disponible | no disponible | La model card indica mejor puntuación entre los comparados |
| AIME26 | no disponible | no disponible | La model card indica mejor puntuación entre los comparados |
| IMO-AnswerBench | no disponible | no disponible | La model card indica mejor puntuación entre los comparados |
| AA-LCR | no disponible | no disponible | La model card indica mejor puntuación entre los comparados |

## Requisitos de hardware

- VRAM estimada: el repo GGUF BF16 ocupa 8,2 GB, por lo que la inferencia en BF16 requiere aproximadamente 8-10 GB de VRAM considerando overhead de contexto y caché KV.
- GPU recomendadas: NVIDIA A100, H100 o GPUs con al menos 12-16 GB de VRAM para BF16 con contexto largo; la model card menciona disponibilidad en NVFP4, lo que reduciría los requisitos en GPUs Blackwell.
- GPU de consumo: cabe en RTX 4090 (24 GB) con margen amplio; en GPUs de 12 GB (RTX 3060 12GB, RTX 4070) es viable en BF16 con contexto moderado, y en 8 GB requeriría cuantización adicional no listada en esta ficha.
- Opciones de despliegue: llama.cpp (formato nativo del repo), y por compatibilidad de endpoints, servidores compatibles con la API de OpenAI; la model card no detalla soporte de vLLM o TGI para esta variante GGUF.
- Latencia y throughput: no disponibles. La decodificación autoespeculativa y la caché KV de último bucle están diseñadas para reducir latencia y memoria, pero no se publican cifras concretas.
- Memoria de atención: con last-loop KV caching, el footprint de KV se mantiene en el de un solo bucle independientemente de k.

## Comparativa con modelos similares

| Modelo | Parámetros | Contexto | Licencia | Disponibilidad | Rendimiento destacado |
|---|---|---|---|---|---|
| Dory2.0-4B | ~4B | 256K | OpenMDW 1.1 | GGUF BF16, NVFP4, BF16 | AIME25 94,6 y SWE-bench Verified 65,5 con k=4 |
| Qwen3.5 4B | ~4B | no disponible | no disponible | no disponible | Comparado en la tabla de la model card; valores no disponibles |
| Qwen3.5 9B | ~9B | no disponible | no disponible | no disponible | Comparado en la tabla; valores no disponibles |
| Gemma4 12B | ~12B | no disponible | no disponible | no disponible | Comparado en la tabla; valores no disponibles |
| Gemma4 26B-A4B | ~26B (MoE, 4B activos) | no disponible | no disponible | no disponible | Comparado en la tabla; valores no disponibles |
| Qwen3.6 35B-A3B | ~35B (MoE, 3B activos) | no disponible | no disponible | no disponible | Comparado en la tabla; valores no disponibles |

La model card afirma que, con cuatro bucles, Dory2.0-4B obtiene la mejor puntuación entre los modelos comparados en τ³-Banking, AIME25, AIME26, IMO-AnswerBench y AA-LCR, incluyendo modelos con muchos más parámetros. No se dispone de los valores numéricos del resto de modelos en la información proporcionada.

## Limitaciones y advertencias

- Idioma: solo soporta inglés; no hay evidencia de rendimiento multilingüe.
- Sesgos: no se documentan análisis de sesgos en la información disponible; al entrenarse con datasets de NVIDIA, puede heredar sesgos de esos corpus.
- Alucinación: no se publican tasas de alucinación ni evaluaciones de fidelidad; como todo modelo generativo, requiere verificación en producción.
- Fechas de corte: la model card marca las fechas de corte de preentrenamiento y postentrenamiento como "TODO", por lo que se desconoce el conocimiento temporal del modelo.
- Licencia: OpenMDW 1.1 permite uso comercial, pero conviene revisar los términos completos del acuerdo antes de desplegarlo.
- Variante GGUF: este repo es una conversión comunitaria (MobiusDevelopment) del modelo original de NVIDIA; la fidelidad respecto al checkpoint oficial no está verificada en la información disponible.
- Contexto largo: aunque se anuncia hasta 256K tokens, no se detallan evaluaciones específicas de recuperación en contextos extensos.
- Cómputo variable: el rendimiento depende fuertemente de k; usar k=4 multiplica el cómputo por token, lo que puede afectar latencia en producción.
- Repo con 0 descargas y 0 likes en el momento de la consulta: ecosistema y soporte comunitario limitados.

## Enlaces

- Hugging Face (esta variante): https://huggingface.co/MobiusDevelopment/Dory2.0-4B-BF16
- Modelo original de NVIDIA: https://huggingface.co/nvidia/NVIDIA-Nemotron-Labs-Dory2.0-4B-BF16
- Blog de NVIDIA Research: https://research.nvidia.com/labs/nemotron/dory2.0/
- Paper (arXiv): https://arxiv.org/abs/2610.12582
- Licencia OpenMDW 1.1: https://openmdw.ai/license/1-1/
- Texto de la licencia: https://raw.githubusercontent.com/OpenMDW/OpenMDW/refs/heads/main/1.1/LICENSE.OpenMDW-1.1
- Página de desarrolladores Nemotron: https://developer.nvidia.com/nemotron
- Discord de NVIDIA AI Developer: https://discord.gg/9xpKQtVvrk
