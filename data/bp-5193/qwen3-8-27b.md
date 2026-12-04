# bp-5193/Qwen3.8-27B

## Resumen

Qwen3.8-27B (publicado por el usuario bp-5193 como espejo del trabajo de DavidAU) es un ajuste fino de la familia Qwen 3.8 de 27B de parámetros, orientado a razonamiento, escritura creativa, rol y generación de código, con un proceso de entrenamiento multi-etapa y multi-fusión que el autor denomina "Cold Fusion / Fable Fusion 711". El modelo parte de un checkpoint ya modificado (DavidAU/Qwen3.8-27B-TURBO-Fable-Cold-Fusion-735-882-Heretic-Uncensored-NM-DAU) y se distribuye principalmente en formato GGUF, con variantes "regular", "MTP" (multi-token prediction) y "Turbo Brilliance 50x V2 AGI".

La propuesta central es reducir drásticamente el consumo de tokens de razonamiento (entre la mitad y una décima parte respecto al Qwen 3.8 27B estándar) manteniendo el detalle de salida, además de eliminar los mecanismos de rechazo mediante técnicas de abliteration ("heretic/uncensored"). El autor afirma que supera al Qwen 3.8 27B base en siete benchmarks críticos tanto en cuantización de 4 bits como de 8 bits, con cifras declaradas de 735 en ARC-C (8 bits) y 719 en ARC-C (4 bits).

El modelo declara 26.895.998.464 parámetros (unos 26,9 mil millones) y una licencia Apache 2.0, lo que lo hace atractivo para despliegue comercial sin restricciones adicionales. No obstante, conviene tratar con cautela las afirmaciones de rendimiento del autor, ya que no se acompañan de metodología reproducible ni de resultados verificables de terceros en la información disponible.

## Especificaciones técnicas

| Parámetro | Valor |
|---|---|
| Arquitectura | Transformer decoder-only (familia Qwen 3.8), con soporte de multi-token prediction (MTP) en las variantes correspondientes |
| Parámetros totales | 26.895.998.464 (~26,9 B) |
| Parámetros activos | no disponible (no se indica que sea MoE) |
| Longitud de contexto | no disponible |
| Tipos de cuantización | GGUF en varias precisiones (Q4, Q8 mencionadas explícitamente; "4 bit" y "8 bit" citados en la model card), variantes "regular", "MTP" y "Turbo Brilliance 50x V2 AGI"; bfloat16 en el checkpoint base |
| Idiomas soportados | ar, zh, en, fr, de, hi, id, it, ja, ko, pl, pt, ru, es, th, vi |
| Licencia | Apache 2.0 |
| Formato de pesos | GGUF (repo de 492,8 GB con múltiples cuantizaciones); el modelo base en bfloat16 |

## Arquitectura y entrenamiento

La arquitectura subyacente es la de Qwen 3.8 en su variante de 27B: un transformer decoder-only denso (no se menciona mezcla de expertos) con capacidades multimodales de entrada imagen-texto, según el `pipeline_tag` image-text-to-text. El ajuste fino se construye sobre un checkpoint intermedio del propio DavidAU, que a su vez encadena varias etapas de tuning y fusión de modelos ("multi-stage-tune", "multi-state-merge"). Las variantes MTP incorporan predicción multi-token, lo que puede acelerar la decodificación al proponer varios tokens por paso.

El entrenamiento utiliza los datasets propietarios DavidAU/Polar-STRICT-Datasets y DavidAU/F451-STRICT-Datasets, y según el autor se realizó con Unsloth sobre hardware de consumo. Se aplicaron técnicas de abliteration ("heretic", "uncensored", "abliterated") para eliminar las capas de rechazo del modelo original, y el objetivo declarado del tuning "TURBO" es reducir el número de tokens de pensamiento entre un factor de 2 y 10 sin perder detalle en la salida. No se especifican en la información disponible el número de tokens de entrenamiento, la composición exacta del dataset ni si hubo RLHF o DPO.

## Capacidades

- Generación de texto generalista, con etiquetas think para modos de razonamiento explícito y modos de operación diferenciados (la model card menciona "3 modes of operation").
- Razonamiento multi-paso con reducción del consumo de tokens de pensamiento respecto al modelo base.
- Generación de código y tareas de programación (etiquetas "coder", "NEO-CODER MAX" en el nombre).
- Escritura creativa, ficción, narrativa y roleplaying, con énfasis declarado en detalle y estilo.
- Entrada multimodal imagen-texto (pipeline image-text-to-text), aunque no se detalla el alcance exacto de la visión en la información disponible.
- Soporte multilingüe en 16 idiomas: árabe, chino, inglés, francés, alemán, hindi, indonesio, italiano, japonés, coreano, polaco, portugués, ruso, español, tailandés y vietnamita.
- El autor menciona en la pestaña community un rendimiento destacado en tool calling, si bien no se aportan cifras verificables en la información disponible.
- Modo sin censura (abliterated), orientado a evitar rechazos en contenido creativo o sensible.

## Casos de uso

- Escritura creativa y narrativa larga: el ajuste está específicamente orientado a ficción, con ejemplos en la model card de generación de prosa de alta densidad; adecuado para autores que necesitan borradores extensos con voz estilística marcada.
- Roleplaying y juegos de rol conversacionales: la eliminación de rechazos y el énfasis en detalle permiten mantener personajes coherentes en conversaciones multi-turno sin interrupciones por filtros.
- Generación de código en pipelines de desarrollo: las variantes "NEO-CODER" y el soporte declarado de tool calling permiten integrarlo en asistentes de IDE o automatización de tareas de programación, aunque requiere validación propia de la calidad real.
- Asistente de razonamiento con coste reducido: el modo TURBO recorta los tokens de pensamiento, lo que abarata la inferencia en tareas de razonamiento donde la latencia importa (clasificación compleja, análisis de documentos).
- Despliegue local en hardware de consumo: al distribuirse en GGUF de 4 y 8 bits, puede ejecutarse con llama.cpp u Ollama en equipos con GPU de gama alta para consumidores, sin depender de la nube.
- Prototipado de aplicaciones multimodales: el pipeline image-text-to-text permite experimentar con descripción de imágenes o tareas visión-lenguaje, aunque conviene verificar el soporte real de visión en cada cuantización.
- Investigación sobre alineación y censura: al ser un modelo abliterated, sirve como caso de estudio para analizar qué comportamientos se eliminan y con qué consecuencias en seguridad.

## Benchmarks y rendimiento

Los únicos datos disponibles provienen de las afirmaciones del autor en la model card, sin metodología reproducible ni verificación independiente en la información proporcionada. Se presentan tal cual, con la advertencia correspondiente:

| Benchmark | Resultado declarado | Contexto |
|---|---|---|
| ARC-C (8 bits) | 735 | Afirmado como superior al Qwen 3.8 27B base en 144 puntos |
| ARC-C (4 bits) | 719 | Afirmado como superior a 718 en 4 bits |
| ARC-E (8 bits) | superior a 880 | Afirmado como dentro de la "zona de inteligencia" de OpenAI, Claude y Gemini |
| Comparativa global | supera al Qwen 3.8 27B base en 7 benchmarks críticos | También afirma superar a Qwen3.6-35B-A3B, Qwen 3.6 27B y Qwen 3.5 27B en los mismos 7 benchmarks |

No se han publicado resultados verificables de MMLU, HumanEval, GSM8K ni de otros benchmarks estándar en la información disponible. Las cifras de ARC-C y ARC-E deben considerarse declaraciones del autor pendientes de replicación.

## Requisitos de hardware

- VRAM estimada: en cuantización Q4, aproximadamente 16-18 GB para los pesos, más overhead de contexto; en Q8, en torno a 28-30 GB. El checkpoint bfloat16 completo requiere del orden de 54 GB solo para pesos.
- GPU recomendadas: para Q4, una RTX 4090 (24 GB) o RTX 3090 deberían bastar; para Q8, se recomienda A100 40 GB, H100 o RTX 6000 Ada. El modelo base en bf16 requiere A100 80 GB o H100.
- Cabe en GPU de consumo: sí, en cuantización Q4 (y posiblemente Q5) en tarjetas de 24 GB; en Q8 no cabe en GPU de consumo de una sola tarjeta.
- Opciones de despliegue: llama.cpp y Ollama para GGUF; vLLM y TGI para el checkpoint bf16 o cuantizaciones compatibles; las variantes MTP pueden aprovecharse en motores que soporten decodificación especulativa.
- Latencia y throughput: no disponibles. El autor afirma reducción de tokens de pensamiento de 2x a 10x, lo que en la práctica reduce latencia en tareas de razonamiento, pero no se aportan mediciones de tokens por segundo.

## Comparativa con modelos similares

| Modelo | Parámetros | Contexto | Licencia | Formato | Notas |
|---|---|---|---|---|---|
| Qwen3.8-27B (este ajuste) | ~26,9 B | no disponible | Apache 2.0 | GGUF, bf16 | Ajuste "uncensored" con reducción de tokens de pensamiento |
| Qwen 3.8 27B base | ~27 B | no disponible | Apache 2.0 (según familia Qwen) | safetensors, GGUF | Referencia del autor; afirma que este ajuste lo supera en 7 benchmarks |
| Qwen3.6-35B-A3B | 35 B totales, ~3 B activos (MoE) | no disponible | Apache 2.0 (según familia Qwen) | safetensors, GGUF | Citado por el autor como superado en sus 7 benchmarks |
| Qwen 3.6 27B | ~27 B | no disponible | Apache 2.0 (según familia Qwen) | safetensors, GGUF | Citado por el autor como superado en sus 7 benchmarks |

La comparativa se limita a los modelos que el propio autor menciona; no se dispone de datos independientes que permitan contrastar las afirmaciones. Para alternativas de código abierto de tamaño similar con contexto largo, conviene evaluar directamente los modelos base de la familia Qwen y sus variantes oficiales.

## Limitaciones y advertencias

- Las cifras de benchmarks (ARC-C 735/719, ARC-E superior a 880) son afirmaciones del autor sin metodología pública ni replicación independiente; deben tratarse con escepticismo.
- El proceso de abliteration elimina los mecanismos de rechazo, lo que incrementa el riesgo de generar contenido dañino, ofensivo o ilegal; no es adecuado para aplicaciones orientadas al público sin capas de moderación adicionales.
- Riesgo de alucinación inherente a los modelos de ~27B, agravado por el énfasis en escritura creativa y por la reducción de tokens de pensamiento, que puede recortar la verificación interna.
- No se especifica la longitud de contexto soportada, lo que impide planificar casos de uso con documentos largos sin pruebas previas.
- El modelo es un ajuste comunitario sobre un checkpoint intermedio de otro autor; la trazabilidad del entrenamiento y la calidad de los datasets propietarios no son verificables.
- El repositorio ocupa 492,8 GB por acumulación de cuantizaciones; la descarga completa no es práctica y conviene seleccionar un único archivo GGUF.
- La licencia Apache 2.0 permite uso comercial, pero el autor no ofrece garantías sobre el comportamiento del modelo ni sobre posibles reclamaciones derivadas del contenido generado sin censura.
- El soporte multimodal imagen-texto se declara en el pipeline, pero no se detalla su alcance ni se confirma en todas las cuantizaciones.
- El modelo se publicó con 0 descargas y 0 likes en el momento de la consulta, sin validación de la comunidad.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/bp-5193/Qwen3.8-27B
- Modelo base: https://huggingface.co/DavidAU/Qwen3.8-27B-TURBO-Fable-Cold-Fusion-735-882-Heretic-Uncensored-NM-DAU
- Perfil del autor original: https://huggingface.co/DavidAU
- Colecciones de DavidAU: https://huggingface.co/DavidAU/collections
- Variante Turbo Brilliance 27B Heretic v2: https://huggingface.co/DavidAU/Qwen3.8-27B-Ultimate-Heretic-Uncensored-Turbo-Brilliance-50x-AGI-NEO-GGUF
- Variante Turbo Brilliance 27B no-Heretic v1: https://huggingface.co/DavidAU/Qwen3.8-27B-Turbo-Brilliance-50X-Reasoning-Instruct-NEO-MAX-MTP-GGUF
- Colección Turbo Brilliance: https://huggingface.co/collections/DavidAU/turbo-brilliance-ai-constructs-50x-reasoning-instruct
- Dataset Polar-STRICT: https://huggingface.co/datasets/DavidAU/Polar-STRICT-Datasets
- Dataset F451-STRICT: https://huggingface.co/datasets/DavidAU/F451-STRICT-Datasets
- Página de soporte del autor: https://huggingface.co/DavidAU/support
