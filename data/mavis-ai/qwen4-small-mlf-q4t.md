# mavis-ai/Qwen4-Small-MLF-Q4T

## Resumen

Qwen4-Small-MLF-Q4T es una build cuantizada en 4 bits (formato Q4T, con decodificación trellis) del modelo multimodal de mezcla de expertos Qwen4-35B-A3B del equipo Qwen (Alibaba), a la que se le ha fusionado la LoRA Multilingual Fix de LPFchan en la cabeza de salida con fuerza 0.6. La publica mavis-ai como derivado sin entrenamiento adicional, pensado para ejecutarse en R.E.V.I.S., un "Cognitive OS" local para IA multiagente en Mac con Apple Silicon. El modelo base combina 40 capas (30 Gated DeltaNet y 10 Qwen Sparse Attention) con 256 expertos enrutados, 8 activos por token más uno compartido, 35B parámetros totales y 3B activos, además de una tabla de embeddings n-gram de 20B parámetros y un módulo MTP de 2B para decodificación especulativa.

La relevancia de esta ficha es doble: por un lado documenta una variante práctica de un modelo MoE multimodal de contexto muy largo (1.048.576 tokens nativos) en un empaquetado de 21,4 GB; por otro, advierte de que no es un modelo estándar: los expertos enrutados se almacenan como tensores con codificación trellis que requieren kernels específicos, y la tabla n-gram vive en un repositorio aparte. No funciona en mlx-lm, mlx-vlm, transformers ni vLLM, sino únicamente en el motor de inferencia integrado en R.E.V.I.S. sobre macOS 27 o posterior.

Se trata, por tanto, de un artefacto muy especializado: útil para quien ya opera R.E.V.I.S. en un Mac y quiere el modelo con la corrección multilingüe aplicada, y poco adecuado para despliegues convencionales en servidor o en pipelines estándar de Hugging Face.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer híbrido MoE: 40 capas (30 Gated DeltaNet + 10 Qwen Sparse Attention), cada una seguida de mezcla de expertos; hidden size 2048; 256 expertos enrutados con 8 activos por token más 1 compartido; tamaño intermedio de experto 512; más tabla de embeddings n-gram (bigramas y trigramas) leída en la capa 2 y módulo MTP |
| Parametros totales | 14.186.551.187 en safetensors del repo (el modelo base declara 35B totales con 3B activos, más 20B de n-gram y 2B de MTP) |
| Parametros activos | 3B (según el modelo base) |
| Longitud de contexto | 1.048.576 tokens nativos (modelo base) |
| Tipos de cuantizacion | Q4T (4 bits, decodificación trellis) para los expertos enrutados; tabla n-gram disponible en 8 bits afín (grupo 32) o BF16 completa |
| Idiomas soportados | No disponible en la información proporcionada; la LoRA fusionada declara corrección de chino simplificado espurio, empalmes entre escrituras y palabras sueltas en inglés en más de 60 idiomas |
| Licencia | Apache 2.0 |
| Formato de pesos | safetensors con tensores trellis; tabla n-gram en repositorio separado (Q8: 23,04 GB / 21,5 GiB; BF16: 40,96 GB / 38,1 GiB) |

## Arquitectura y entrenamiento

El modelo base Qwen4-35B-A3B es un transformer híbrido de mezcla de expertos con 40 capas: 30 capas Gated DeltaNet (atención lineal con estado recurrente) y 10 capas Qwen Sparse Attention, cada una seguida de un bloque MoE con 256 expertos enrutados, 8 activos por token y un experto compartido, con tamaño intermedio de 512 y hidden size 2048. A esto se suma una tabla de embeddings n-gram de 20B parámetros (bigramas y trigramas, 160.003.584 filas de 128 valores) leída en la capa 2, y un módulo MTP (multi-token prediction) de 2B que actúa como drafter para decodificación especulativa. El vocabulario es de 248.320 tokens y el contexto nativo alcanza 1.048.576 tokens.

Sobre esta base, mavis-ai aplica una cuantización sin datos a 4 bits en formato Q4T con decodificación trellis y fusiona la LoRA Multilingual Fix de LPFchan (Global v3.2) en la cabeza de salida con fuerza 0.6. Según la model card del adaptador, se trata de una LoRA de rango 37 solo sobre la capa de salida, resuelta en un paso mediante regresión ridge sobre las activaciones del propio modelo, sin entrenamiento por gradiente. mavis-ai no realizó ningún entrenamiento y no reprodujo las cifras del adaptador. Las revisiones de origen citadas son `c06f0c19d9411aba77f8d5948f69ae825c7161cb` (pesos BF16 de Qwen4-35B-A3B) y `b34eb577a3a488f593a992c8f7a2f82cbf940a67` (LoRA Global v3.2).

## Capacidades

- Generación de texto multimodal: el pipeline declarado es image-text-to-text, por lo que acepta imágenes y texto como entrada.
- Razonamiento y generación de texto de propósito general, heredados del modelo base Qwen4-35B-A3B.
- Contexto muy largo: hasta 1.048.576 tokens nativos, adecuado para documentos extensos y conversaciones multi-turno prolongadas.
- Decodificación especulativa mediante el módulo MTP incluido en el paquete, que acelera la generación.
- Corrección multilingüe: la LoRA fusionada busca reducir chino simplificado espurio, empalmes entre escrituras y palabras sueltas en inglés en más de 60 idiomas (según la descripción de LPFchan, aplicada aquí a fuerza 0.6).
- Soporte de tool calling y function calling: no disponible en la información proporcionada.
- Soporte de agentes y razonamiento multi-paso: no disponible en la información proporcionada; el modelo está empaquetado para R.E.V.I.S., descrito como sistema multiagente, pero la model card no detalla capacidades de agente.
- Modo thinking, visión o audio: no disponible en la información proporcionada, salvo la entrada de imagen implícita en el pipeline image-text-to-text.

## Casos de uso

- Asistente local en Mac con Apple Silicon: el paquete está diseñado para el motor de R.E.V.I.S. en macOS 27 o posterior, de modo que un usuario puede ejecutar un MoE multimodal de 35B (3B activos) en local sin depender de la nube, siempre que cumpla los requisitos de memoria del sistema.
- Análisis de documentos largos: con 1.048.576 tokens de contexto nativo, el modelo puede ingerir informes, expedientes o bases de código completas en una sola pasada y responder preguntas sobre ellos.
- Generación y revisión de texto multilingüe: la fusión de la LoRA Multilingual Fix a fuerza 0.6 está pensada para reducir contaminación de chino simplificado y mezclas de escrituras, lo que resulta útil en flujos de traducción o redacción en más de 60 idiomas.
- Procesamiento de imágenes con texto asociado: al ser image-text-to-text, puede describir capturas, extraer información de diagramas o responder preguntas sobre imágenes dentro de una conversación.
- Agentes locales en el escritorio: integrado en R.E.V.I.S. como "Cognitive OS" multiagente, el modelo puede servir de motor de razonamiento para tareas encadenadas en local, manteniendo los datos en la máquina.
- Experimentación con cuantización trellis: investigadores interesados en formatos Q4T y decodificación trellis pueden usar este paquete como referencia de cómo se comporta un MoE multimodal de este tamaño en 4 bits, comparándolo con la tabla n-gram en Q8 o BF16.
- Prototipado de decodificación especulativa: el MTP drafter incluido permite medir el impacto del speculative decoding en latencia sobre hardware Apple Silicon.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible.

La model card menciona que las cifras de KLD y velocidad se midieron con la tabla n-gram Q8, pero no incluye los valores numéricos.

## Requisitos de hardware

- VRAM/memoria unificada estimada: el repo de pesos ocupa 21,4 GB; a ello hay que sumar la tabla n-gram obligatoria (21,5 GiB en Q8 o 38,1 GiB en BF16). En la práctica se necesita memoria unificada suficiente para pesos + tabla + estado de conversación + caché KV, muy por encima de los 21,4 GB del paquete.
- GPU recomendadas: no aplica en el sentido habitual; el motor de R.E.V.I.S. está orientado a Apple Silicon (memoria unificada). No se documentan GPU NVIDIA ni AMD.
- ¿Cabe en GPU de consumo? No hay datos para GPU de consumo convencionales; en Apple Silicon, solo en configuraciones de memoria unificada alta, dado el tamaño combinado de pesos y tabla n-gram.
- Opciones de despliegue: exclusivamente el motor de inferencia integrado en R.E.V.I.S. sobre macOS 27 o posterior. No es compatible con mlx-lm, mlx-vlm, transformers ni vLLM.
- Latencia y throughput: no disponibles; la model card indica que las cifras de velocidad se midieron con la tabla Q8, pero no las reproduce.

## Comparativa con modelos similares

| Modelo | Parámetros | Contexto | Licencia | Disponibilidad | Notas |
|---|---|---|---|---|---|
| Qwen4-Small-MLF-Q4T (este) | 14,19B en safetensors; base 35B/3B activos + 20B n-gram + 2B MTP | 1.048.576 | Apache 2.0 | Solo motor R.E.V.I.S. en macOS 27+; requiere repo n-gram aparte | Cuantización Q4T trellis con LoRA multilingüe fusionada a 0.6 |
| Qwen/Qwen4-35B-A3B (base) | 35B totales / 3B activos + 20B n-gram + 2B MTP | 1.048.576 | Apache 2.0 | Pesos BF16 en Hugging Face; motor según ecosistema del autor | Sin la corrección multilingüe de LPFchan |
| LPFchan/Qwen4-35B-A3B-Multilingual-Fix-LoRA | LoRA rango 37 sobre capa de salida | No aplica | Apache 2.0 | Hugging Face | Adaptador aplicable sobre el base; este paquete lo fusiona a 0.6 |

No se dispone de datos de benchmarks para comparar el rendimiento numérico con alternativas de la misma categoría.

## Limitaciones y advertencias

- Compatibilidad restringida: no funciona en mlx-lm, mlx-vlm, transformers ni vLLM; solo en el motor de R.E.V.I.S. sobre macOS 27 o posterior. La versión concreta de R.E.V.I.S. que soporta este paquete no se indica en la model card.
- Dependencia externa obligatoria: sin la tabla n-gram (`mavis-ai/Qwen4-Small-NGram-Q8` o `mavis-ai/Qwen4-Small-NGram`) colocada junto al paquete, la carga se rechaza con el código `unsupportedProfile`. Una tabla dentro del directorio del paquete tampoco se lee.
- Riesgo de alucinación: no cuantificado en la información disponible; como todo modelo generativo, es susceptible de inventar datos, especialmente en contextos muy largos.
- Sesgos: no documentados en la información proporcionada.
- Idiomas: la lista oficial de idiomas soportados no está disponible; la corrección multilingüe se basa en la descripción del autor de la LoRA y no fue reproducida por mavis-ai.
- La fusión de la LoRA se aplica a fuerza 0.6, no a 1.0, por lo que los efectos de corrección pueden diferir de las cifras publicadas por LPFchan.
- Licencia Apache 2.0 permite uso comercial, pero los derechos del modelo base y del adaptador permanecen con sus autores; conviene revisar el archivo LICENSE del repo.
- Sin garantías de producción: mavis-ai no realizó entrenamiento alguno y no ofrece cifras de latencia, throughput ni calidad reproducidas para este paquete.
- El tamaño real de memoria necesario supera ampliamente los 21,4 GB del repo por la tabla n-gram y el estado de inferencia; planificar el hardware en consecuencia.

## Enlaces

- Repositorio Hugging Face: https://huggingface.co/mavis-ai/Qwen4-Small-MLF-Q4T
- Modelo base: https://huggingface.co/Qwen/Qwen4-35B-A3B
- LoRA Multilingual Fix: https://huggingface.co/LPFchan/Qwen4-35B-A3B-Multilingual-Fix-LoRA
- Tabla n-gram Q8: https://huggingface.co/mavis-ai/Qwen4-Small-NGram-Q8
- Tabla n-gram BF16: https://huggingface.co/mavis-ai/Qwen4-Small-NGram
- Sitio oficial de R.E.V.I.S.: https://mavis-ai.co.jp/revis/
- X de mavis-ai: https://x.com/mavis_ai_jp
