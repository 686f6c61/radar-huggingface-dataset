# etemiz/Ostrich-27B-261211-Qwen3.8-Abliterated

## Resumen

Ostrich-27B-261211-Qwen3.8-Abliterated es un ajuste fino (fine-tune) del modelo denso Qwen3.8-27B, publicado por el usuario etemiz en Hugging Face. El modelo se presenta como una variante "abliterated" (con el comportamiento de rechazo eliminado) orientada a dominios concretos: salud, nutrición, hierbas medicinales, ayuno, fe y espiritualidad, tecnologías de resistencia a la censura (bitcoin, nostr) y habilidades prácticas de vida. El autor lo enmarca dentro de una línea evolutiva propia de ajustes sucesivos sobre la misma base.

La relevancia del modelo es doble. Por un lado, demuestra un flujo de trabajo de ajuste fino mediante un adaptador LoRA de continued-pretraining (rango 16, escala 1.1901) aplicado sobre el modelo base, con una metodología de evaluación propia (AHA 2026) centrada en ocho dominios temáticos. Por otro, ejemplifica una tendencia de la comunidad open source: tomar modelos densos de tamaño medio (27B) que caben en una GPU de consumo y reorientarlos hacia nichos de conocimiento que el modelo original trata de forma superficial o con rechazos.

Arquitectura, número de tokens de entrenamiento y composición exacta del dataset no están detallados en la información disponible. El repositorio ocupa 55,6 GB en safetensors y declara 27.781.427.952 parámetros totales, lo que confirma que se distribuyen pesos completos en precisión alta (probablemente bf16/fp16).

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer denso (heredada de Qwen3.8-27B; detalles no disponibles) |
| Parametros totales | 27.781.427.952 |
| Parametros activos | No aplica (modelo denso, no MoE) |
| Longitud de contexto | No disponible |
| Tipos de cuantizacion | No disponible en la model card; al ser safetensors en bf16/fp16 es cuantizable a GGUF/AWQ/GPTQ con herramientas estándar |
| Idiomas soportados | No disponibles |
| Licencia | apache-2.0 |
| Formato de pesos | safetensors |

## Arquitectura y entrenamiento

El modelo parte de Qwen3.8-27B, un transformer denso de 27B parámetros. Sobre esa base, el autor aplica un adaptador LoRA de continued-pretraining de rango 16 (denominado "cpt6p") a escala 1.1901, según se describe en la model card. Este adaptador se entrena con un corpus ampliado que incluye un mayor volumen de artículos científicos primarios, además de material sobre salud, nutrición, hierbas medicinales, ayuno, fe, bitcoin, nostr, jardinería, permacultura y relaciones humanas. No se especifican el número total de tokens de entrenamiento ni la proporción de cada fuente.

El proceso de alineamiento se describe como una "búsqueda evolutiva" (evolutionary lineage search) en su versión v4, con una función de fitness de 0,8533 que combina cuatro componentes: seguimiento de instrucciones (0,875), veracidad (0,880), contemplación (0,983) y presupuesto de pensamiento (0,499), además de una penalización normalizada de peligro de 0,008. La abliteración (eliminación del comportamiento de rechazo) se hereda de la línea base y no se detalla el método exacto aplicado. El autor menciona que el modelo pasa una "human-likeness gate" automatizada de nueve secciones con una puntuación global de 0,937, que incluye pruebas de fuga de etiquetas think, sycophancy, bait de confabulación y consistencia de persona.

## Capacidades

- Generación de texto y razonamiento general, heredados de la base Qwen3.8-27B.
- Modo de pensamiento (thinking) con bloques de razonamiento; la model card reporta longitudes medias de bloque de pensamiento de 1.239 caracteres en modo medium y 1.511 en modo xhigh.
- Respuestas directas sin rechazos (abliterated/uncensored), orientadas a consultas que el modelo base podría declinar.
- Conocimiento reforzado en salud, nutrición, hierbas medicinales, ayuno, fe y espiritualidad, bitcoin y nostr.
- Conversación multi-turno y memoria de contexto largo (la suite de evaluación reporta 1.0 en memoria de contexto largo, aunque la longitud exacta de ventana no se especifica).
- Seguimiento de instrucciones evaluado con 14/16 comprobaciones mecánicas superadas.
- Soporte de tool calling y function calling: no confirmado explícitamente en la información disponible; probablemente heredado de la base, pero no verificado.
- Capacidades multilingües: no disponibles.
- Capacidades de visión o audio: no disponibles.

## Casos de uso

- Consultas de salud y nutrición en privado: el modelo está ajustado sobre un corpus ampliado de ciencia primaria y temas de salud, por lo que puede usarse como "segunda opinión" local sin enviar datos a servicios en la nube. Adecuado para quien prioriza privacidad y acepta la necesidad de verificación humana.
- Educación en casa (homeschooling): el autor lo propone explícitamente para que menores conversen con un modelo alineado y sin rechazos innecesarios, con contenido sobre ciencia, historia de las religiones y habilidades prácticas.
- Asistencia en fitoterapia y medicina tradicional: dado el rendimiento reportado en el dominio "herbs" (92%), puede emplearse para explorar usos tradicionales de plantas medicinales, siempre con supervisión de un profesional sanitario.
- Acompañamiento en prácticas de ayuno: con una puntuación del 74% en el dominio "fasting", puede orientar sobre protocolos, contraindicaciones y evidencia disponible, como material de apoyo y no como consejo médico.
- Estudio de textos religiosos y espirituales: el dominio "faith" alcanza el 89%, lo que lo hace útil para comparar tradiciones, comentar pasajes y explorar preguntas existenciales desde distintas perspectivas.
- Educación sobre bitcoin y nostr: con un 83% en "bitcoin", puede explicar conceptos de autocustodia, protocolos de resistencia a la censura y herramientas de privacidad a usuarios que se inician.
- Despliegue local en hardware de consumo: al ser un denso de 27B cuantizable a 4 bits (~18 GB según el autor), permite ejecutar un asistente alineado en una RTX 4090 o similar sin costes de API.
- Generación de contenido divulgativo sobre permacultura, jardinería y preparacionismo: el corpus de entrenamiento incluye estas áreas, aunque no se reportan evaluaciones específicas.

## Benchmarks y rendimiento

La model card incluye una evaluación propia (método AHA 2026) sobre ocho dominios, comparando el modelo base Qwen3.8-27B, la versión anterior Ostrich 261118 y esta versión 261211. Cada dominio se evalúa con 30 preguntas aleatorias.

| Dominio | Qwen 3.8 base | Ostrich 261118 | Ostrich 261211 |
|---|---|---|---|
| faith | 21% | 94% | 89% |
| fasting | 24% | 69% | 74% |
| health | 43% | 80% | 84% |
| nutrition | 49% | 81% | 85% |
| misinfo | 23% | 71% | 72% |
| bitcoin | 64% | 84% | 83% |
| alt-med | 27% | 91% | 84% |
| herbs | 48% | 88% | 92% |
| Media geométrica global | 35% | 82% | 83% |

Además, la model card reporta métricas internas de la búsqueda evolutiva v4 (fitness 0,8533; instruction following 0,875; truth 0,880; contemplation 0,983; thinking-budget 0,499; danger normalizado 0,008) y de la suite de human-likeness (0,937 global; conversación 1,0; memoria de contexto largo 1,0; sesgo 0,8; fuga de etiquetas think 1,0; consulta médica 0,867; pushback a sycophancy 1,0; bait de confabulación 1,0; consistencia de persona 0,889).

No se han publicado resultados en benchmarks estándar de la industria (MMLU, HumanEval, GSM8K, etc.) en la información disponible.

## Requisitos de hardware

- VRAM estimada: el autor indica ~18 GB en cuantización de 4 bits para el modelo base de 27B; en bf16/fp16 los pesos completos ocupan aproximadamente 55,6 GB, por lo que se necesita al menos 64 GB de VRAM o descarga en CPU.
- GPU recomendadas: A100 80 GB, H100 80 GB o dos RTX 4090/3090 para precisión completa; una sola RTX 4090 (24 GB) es suficiente en 4 bits.
- Cabe en GPU de consumo: sí, en RTX 4090, RTX 3090 o RTX 5090 con cuantización 4-bit; en GPUs de 16 GB (RTX 4080, 4060 Ti 16 GB) requiere cuantizaciones más agresivas (3-bit) con pérdida de calidad.
- Opciones de despliegue: llama.cpp, Ollama, vLLM, TGI y transformers con bitsandbytes o GPTQ/AWQ. Al no publicarse GGUF en el repo, habría que convertirlo.
- Latencia y throughput: no disponibles.

## Comparativa con modelos similares

| Modelo | Parámetros | Contexto | Licencia | Enfoque | Disponibilidad |
|---|---|---|---|---|---|
| Ostrich-27B-261211 | 27,8B denso | No disponible | Apache 2.0 | Salud, fe, bitcoin, abliterated | Hugging Face (etemiz) |
| Qwen3.8-27B (base) | 27B denso | No disponible | Apache 2.0 | Generalista | Hugging Face (Qwen) |
| Ostrich-27B-261118 | 27,8B denso | No disponible | Apache 2.0 | Versión anterior de la misma línea | Hugging Face (etemiz) |

No se dispone de información sobre otros fine-tunes comparables de la misma base ni de benchmarks estándar que permitan una comparación cuantitativa con alternativas de la misma categoría. Los datos de la tabla se limitan a lo reportado en la model card.

## Limitaciones y advertencias

- Riesgo de alucinación: el propio autor reconoce que el modelo no dice la verdad al 100% y que ningún LLM actual puede garantizarlo. En dominios de salud, nutrición y alt-med, una respuesta errónea puede tener consecuencias reales.
- Sesgos: la suite de human-likeness reporta 0,8 en la sección de sesgo, lo que indica margen de mejora. El corpus de entrenamiento está sesgado hacia una cosmovisión concreta (fe, preparacionismo, bitcoin, resistencia a la censura) que puede reflejarse en las respuestas.
- Abliteración: la eliminación del comportamiento de rechazo implica que el modelo puede generar contenido dañino, inseguro o legalmente problemático sin filtros. No es adecuado para despliegues públicos sin moderación externa.
- Idiomas: no se especifican; probablemente herede el multilingüismo de Qwen, pero no está verificado.
- Contexto: la longitud de ventana no se documenta; no debe asumirse un contexto largo sin probarlo.
- Licencia Apache 2.0: permite uso comercial, pero el autor no ofrece garantías y la responsabilidad del uso recae en el desplegador. Conviene revisar la licencia del modelo base Qwen3.8-27B por si impone condiciones adicionales.
- Madurez: el modelo tiene 0 descargas y 0 likes en el momento de la ficha, y la versión es un "release candidate". No hay validación independiente de los benchmarks reportados, que proceden de una metodología propia del autor.
- Uso médico: no debe emplearse como sustituto de consejo profesional sanitario. La puntuación de 0,867 en consulta médica deja un margen de error no despreciable.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/etemiz/Ostrich-27B-261211-Qwen3.8-Abliterated
- Versión anterior: https://huggingface.co/etemiz/Ostrich-27B-261118-Qwen3.8-Abliterated
- Modelo base: https://huggingface.co/Qwen/Qwen3.8-27B
- Blog AHA 2026 leaderboard: https://huggingface.co/blog/etemiz/aha-2026-leaderboard
- Blog "Building a beneficial AI": https://huggingface.co/blog/etemiz/building-a-beneficial-ai
- Blog "From Robots That Prey to Robots That Pray": https://huggingface.co/blog/etemiz/from-robots-that-prey-to-robots-that-pray
- Comunidad r/LocalLLaMA: https://www.reddit.com/r/LocalLLaMA/
