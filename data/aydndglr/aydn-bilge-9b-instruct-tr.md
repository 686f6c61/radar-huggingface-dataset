# aydndglr/aydn-Bilge-9B-Instruct-TR

## Resumen

aydn-Bilge-9B-Instruct-TR es un ajuste fino (fine-tuning) del modelo base BILGEM-AI/Bilge-9B-base, publicado por TÜBİTAK BİLGEM, orientado a la instrucción y conversación en turco. Lo desarrolla el usuario aydndglr mediante QLoRA de 4 bits sobre la arquitectura Qwen3, con el objetivo de transformar un modelo base en un asistente conversacional que sigue instrucciones en turco. Es la primera versión (v0.1) y no ha pasado por una evaluación ni un proceso de seguridad exhaustivos.

El modelo cuenta con 9.031.693.312 parámetros (9,03B) en precisión BF16, entrenado con 13.726 ejemplos de SFT en formato ChatML y una longitud de secuencia de 1.024 tokens. La relevancia de esta ficha radica en que documenta un caso de ajuste fino comunitario sobre un modelo base de un organismo público turco, con una licencia específica (Bilge Community License 1.0) que impone obligaciones de atribución y nomenclatura.

No es un modelo oficial de TÜBİTAK ni de TÜBİTAK BİLGEM, y el autor lo declara explícitamente. Su ámbito es el turco y su uso previsto es la conversación y el seguimiento de instrucciones, no el function calling ni el razonamiento matemático avanzado.

## Especificaciones técnicas

| Parámetro | Valor |
|---|---|
| Arquitectura | Transformer denso basado en Qwen3 |
| Parámetros totales | 9.031.693.312 (9,03B) |
| Parámetros activos | No aplica (modelo denso, no MoE) |
| Longitud de contexto | No disponible (longitud de entrenamiento: 1.024 tokens) |
| Tipos de cuantización | QLoRA 4-bit NF4 con doble cuantización para entrenamiento; versiones GGUF en repo separado |
| Idiomas soportados | Turco (tr) |
| Licencia | bilge-community-1.0 (Bilge Community License 1.0) |
| Formato de pesos | safetensors (transformers); GGUF en repo derivado |

## Arquitectura y entrenamiento

El modelo parte de Bilge-9B-base, un transformer denso de 9,03B parámetros con arquitectura Qwen3 según declara el autor. El ajuste se realizó con QLoRA: cuantización 4-bit NF4 con doble cuantización y cómputo en BF16, rango LoRA r=32, alpha=64, dropout 0,05, aplicado a las proyecciones q/k/v/o/gate/up/down. Se entrenó durante 1 epoch con longitud de secuencia 1.024, micro-batch de 2, acumulación de gradiente 8 (batch efectivo 16), learning rate 1e-4 con scheduler cosine y warmup del 3 %.

El entrenamiento se llevó a cabo en una NVIDIA GeForce RTX 5090 de 32 GB y duró aproximadamente 1,67 horas, sobre 13.726 ejemplos de entrenamiento y 200 de validación. La pérdida se calculó únicamente sobre los tokens de respuesta del asistente, enmascarando los turnos de sistema y usuario. Los datos provienen de una mezcla de cinco conjuntos públicos: AlicanKiraz0/Turkish-SFT-Dataset-v1.0 (MIT), serhatkagans/turkish-chat-sft-v4 (Apache-2.0, excluyendo filas con definiciones de herramientas), zahide/turkish-instructions-220k (Apache-2.0, muestreado), merve/turkish_instructions (Apache-2.0, muestreado) y aydndglr/tr_wiki (CC-BY-SA-3.0, en pequeña proporción para ejemplos de "escribe sobre un tema"). No se menciona RLHF ni DPO; se trata exclusivamente de SFT.

## Capacidades

- Generación de texto conversacional en turco con formato ChatML y etiquetas im_start/im_end.
- Seguimiento de instrucciones (instruction following) en turco, derivado del SFT.
- Conversación multi-turno con rol de sistema, usuario y asistente.
- Redacción de textos breves y respuestas a peticiones generales en turco.
- Capacidad limitada de razonamiento y matemáticas, según advierte el propio autor.
- No incluye soporte de tool calling ni function calling: el autor indica que no se entrenó soporte estructurado de herramientas.
- No incluye modo thinking, visión ni audio.
- Capacidades multilingües limitadas al turco; no se declaran otros idiomas.

## Casos de uso

- Asistente conversacional en turco para atención al cliente: el modelo puede mantener diálogos multi-turno en turco con un formato ChatML definido, adecuado para prototipos de chatbots de soporte en ese idioma.
- Generación de respuestas a preguntas frecuentes: dado su entrenamiento en instrucciones turcas, puede redactar respuestas a consultas habituales en un dominio concreto, siempre con revisión humana.
- Redacción asistida de textos breves en turco: borradores de correos, resúmenes o descripciones a partir de una instrucción, aprovechando el ajuste SFT sobre datos de instrucciones.
- Prototipado rápido de aplicaciones de chat: al ser un modelo de 9B en BF16, puede desplegarse en una GPU de 32 GB para pruebas internas con transformers o llama.cpp.
- Experimentación académica sobre ajuste fino: sirve como caso de estudio de QLoRA sobre un modelo base turco, con hiperparámetros y datos documentados.
- Despliegue en local con GGUF: la versión cuantizada permite ejecutar el modelo en hardware de consumo para pruebas de conversación en turco sin conexión.
- Generación de contenido educativo en turco: elaboración de explicaciones o ejercicios sencillos, con verificación posterior por parte de un humano.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la información disponible. El autor indica explícitamente que aún no se han publicado resultados de evaluación independiente.

## Requisitos de hardware

- VRAM estimada en BF16: aproximadamente 18 GB solo para los pesos (9,03B × 2 bytes), más overhead de activaciones y KV cache; se recomienda al menos 24 GB para inferencia cómoda.
- VRAM estimada en cuantización 4-bit (GGUF Q4_K_M): en torno a 5-6 GB para los pesos, más contexto; viable en GPUs de consumo de 8-12 GB.
- GPU recomendadas: A100 40/80 GB, H100 para despliegue en BF16 a escala; RTX 4090 (24 GB) y RTX 5090 (32 GB) para BF16 en una sola GPU; RTX 3060/4060 Ti (12-16 GB) para cuantizaciones GGUF.
- Cabe en GPU de consumo: sí, en cuantización GGUF de 4 bits en GPUs de 8 GB o más; en BF16 requiere 24 GB o más.
- Opciones de despliegue: transformers (código de ejemplo en la model card), llama.cpp con GGUF, text-generation-inference (tag text-generation-inference) y endpoints compatibles.
- Latencia y throughput: no disponibles; no se han publicado mediciones.

## Comparativa con modelos similares

| Modelo | Parámetros | Contexto | Licencia | Disponibilidad | Notas |
|---|---|---|---|---|---|
| aydn-Bilge-9B-Instruct-TR | 9,03B | No disponible (entrenado a 1.024) | bilge-community-1.0 | Hugging Face | Ajuste comunitario en turco sobre Bilge-9B-base |
| BILGEM-AI/Bilge-9B-base | 9,03B | No disponible | bilge-community-1.0 | Hugging Face | Modelo base sin ajuste de instrucciones |
| Qwen3 (familia, 8B) | ~8B | No disponible en esta ficha | Apache-2.0 (según familia Qwen) | Hugging Face | Arquitectura de referencia del modelo base; multilingüe |

No se dispone de datos de rendimiento comparativo entre estos modelos en la información proporcionada.

## Limitaciones y advertencias

- Puede generar alucinaciones; el autor recomienda verificar la información producida.
- No tiene conocimiento de eventos actuales, datos privados ni sistemas en vivo.
- No se entrenó soporte de tool calling ni function calling estructurado.
- La coherencia en contextos largos y el rendimiento en matemáticas y razonamiento pueden ser limitados.
- La alineación de seguridad y el comportamiento de rechazo son limitados; debe evaluarse antes de usarlo en producción.
- No ha pasado por una evaluación ni pruebas de seguridad exhaustivas; es la versión v0.1.
- La licencia bilge-community-1.0 impone obligaciones: el nombre del modelo derivado debe empezar por el nombre del usuario y "Bilge" solo en posición secundaria; cada distribución debe mostrar "Built with Bilge — https://bilge.gov.tr/license"; no debe implicarse vínculo, aprobación o patrocinio de TÜBİTAK o TÜBİTAK BİLGEM.
- El uso comercial está sujeto a los términos de la Bilge Community License 1.0, basada en Apache 2.0 con condiciones adicionales; debe revisarse el texto completo.
- Los datos de tr_wiki están bajo CC-BY-SA-3.0, lo que puede imponer obligaciones de ShareAlike a datasets derivados.
- El modelo no es oficial de TÜBİTAK ni de TÜBİTAK BİLGEM y no está respaldado ni probado por ellos.
- El ámbito lingüístico es el turco; no se garantiza un rendimiento adecuado en otros idiomas.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/aydndglr/aydn-Bilge-9B-Instruct-TR
- Modelo base: https://huggingface.co/BILGEM-AI/Bilge-9B-base
- Licencia Bilge Community 1.0: https://bilge.gov.tr/license
- Versión GGUF: https://huggingface.co/aydndglr/aydn-Bilge-9B-Instruct-TR-GGUF
- Dataset tr_wiki: https://huggingface.co/datasets/aydndglr/tr_wiki
- Dataset Turkish-SFT-Dataset-v1.0: https://huggingface.co/datasets/AlicanKiraz0/Turkish-SFT-Dataset-v1.0
- Dataset turkish-chat-sft-v4: https://huggingface.co/datasets/serhatkagans/turkish-chat-sft-v4
- Dataset turkish-instructions-220k: https://huggingface.co/datasets/zahide/turkish-instructions-220k
- Dataset turkish_instructions: https://huggingface.co/datasets/merve/turkish_instructions
- Paper QLoRA: https://arxiv.org/abs/2305.14314
- Paper Qwen3 Technical Report: https://arxiv.org/abs/2505.09388
