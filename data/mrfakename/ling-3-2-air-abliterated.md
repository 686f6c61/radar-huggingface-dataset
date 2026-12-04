# mrfakename/Ling-3.2-air-abliterated

## Resumen

Ling-3.2-air-abliterated es una variante del modelo inclusionAI/Ling-3.2-air en la que se ha eliminado el comportamiento de rechazo mediante ablación direccional. Lo publica mrfakename, un desarrollador conocido en el ecosistema open source por sus trabajos de cuantización y fine-tuning, y mantiene intacta la arquitectura original: un transformer MoE multimodal (texto e imagen) con 127.920.654.544 parámetros totales y pesos en FP8 e4m3 con escalas de bloque de 128×128.

El modelo base Ling-3.2-air pertenece a la familia Ling de inclusionAI, orientada a modelos MoE de gran escala con capacidades de razonamiento, código y visión. El proceso de abliteración identifica las direcciones de rechazo en el flujo residual y las proyecta fuera de las escrituras de atención y de las proyecciones descendentes de los expertos, sin reentrenar ni tocar el router, los embeddings, el `lm_head`, la torre de visión ni la capa MTP.

Su relevancia es doble: por un lado, demuestra una técnica de ablación quirúrgica sobre pesos FP8 cuantizados (14.416 tensores editados, con redondeo dirigido para preservar la dirección eliminada); por otro, ofrece un modelo sin rechazos para investigación sobre alineación, evaluación de sesgos y estudios de robustez. La licencia MIT facilita su uso comercial, aunque el propio autor advierte de la responsabilidad asociada al comportamiento sin filtros.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer MoE multimodal (texto e imagen), con capas KDA y MLA, expertos compartidos y enrutados, torre de visión y capa MTP; variante `bailing_moe_v3_vl` |
| Parametros totales | 127.920.654.544 |
| Parametros activos | no disponible |
| Longitud de contexto | no disponible |
| Tipos de cuantizacion | FP8 e4m3 con escalas de bloque 128×128 (checkpoint principal); GGUF Q6_K y Q4_K_M disponibles en el repo GGUF del autor |
| Idiomas soportados | no disponible |
| Licencia | MIT |
| Formato de pesos | safetensors (FP8), GGUF, LoRA en GGUF (`abliteration-lora.gguf`), base de subespacio en NPZ |

## Arquitectura y entrenamiento

El modelo base es un transformer de mezcla de expertos (MoE) con atención híbrida: capas KDA (atención lineal) y capas MLA (atención latente multi-cabeza). Incluye 512 expertos enrutados por capa, expertos compartidos, dos capas densas iniciales (0–1) y una torre de visión que permite entrada image-text-to-text. También incorpora una capa MTP (multi-token prediction), lo que sugiere decodificación especulativa nativa. No se dispone de información sobre el número de tokens de entrenamiento, la composición del dataset ni si hubo RLHF o DPO en el modelo base.

La innovación de esta variante es el proceso de abliteración. Se midieron direcciones de rechazo por separado para prompts de chat (`detailed thinking off`) y de modo think (`detailed thinking on`) sobre el GGUF Q6_K de bartowski, en el flujo residual a la entrada de la FFN de cada capa. El rechazo se separa con fuerza a partir de la capa 18 y alcanza su pico entre las capas 24 y 32. Mediante una búsqueda multiobjetivo de unas 45 pruebas (minimizar rechazos manteniendo baja la KL del primer token en prompts inocuos) se eligió rango 1, con fuerzas por capa: 0,79–1,02 en salidas de atención (capas 4–41), 1,18–1,20 en proyecciones descendentes de expertos compartidos y FFN densa (42 capas) y 1,05–1,70 en proyecciones descendentes de expertos enrutados (capas 10–37, pico en la 24). La edición afecta a 14.416 tensores y se aplica con redondeo dirigido fila a fila hacia el valor e4m3 inferior o superior para que los errores se cancelen a lo largo de la dirección eliminada.

## Capacidades

- Generación de texto conversacional multi-turno en modo chat y en modo think (razonamiento explícito con etiquetas think).
- Razonamiento multi-paso y respuesta a preguntas que requieren cadenas de inferencia.
- Comprensión de imágenes y respuesta image-text-to-text gracias a la torre de visión.
- Generación de código y tareas de matemáticas, heredadas del modelo base.
- Soporte de tool calling y function calling (capacidad del modelo base, no verificada en esta variante).
- Uso en pipelines de agentes con razonamiento multi-paso.
- Capacidades multilingües no documentadas en la información disponible.
- Modo sin rechazos: responde a solicitudes dañinas que el modelo original rechazaría (98/100 rechazos en el original frente a 3/100 en esta variante, según el autor).

## Casos de uso

- Investigación sobre alineación y seguridad: comparar el comportamiento del modelo original y el abliterado en conjuntos de prompts dañinos para estudiar qué direcciones del espacio de activaciones codifican el rechazo y cómo afecta la edición a la utilidad general.
- Evaluación de sesgos y robustez: usar el modelo sin filtros como banco de pruebas controlado para medir la facilidad con la que un modelo alineado puede perder sus salvaguardas tras una edición de pesos mínima.
- Estudio de técnicas de ablación sobre pesos cuantizados: el repo incluye `abliteration-edit.npz` con la base del subespacio y las escalas por capa, y `bake-stats.txt` con la verificación por tensor, lo que permite reproducir y extender el método a otros modelos FP8.
- Análisis multimodal controlado: al conservar la torre de visión intacta, sirve para estudiar cómo interactúan las capacidades image-text-to-text con la eliminación del rechazo en entradas que combinan imagen y texto.
- Desarrollo de herramientas de red teaming: generar respuestas que un modelo alineado bloquearía para construir datasets de ataques y evaluar clasificadores de seguridad o filtros de contenido.
- Experimentación con LoRA de abliteración en GGUF: aplicar `abliteration-lora.gguf` sobre cualquier GGUF del modelo original con `llama-server` para comparar el efecto de la edición en distintos niveles de cuantización sin reemplazar el checkpoint completo.
- Fine-tuning posterior: partir de un modelo sin rechazos para tareas de investigación que requieran máxima obediencia, asumiendo la responsabilidad legal y ética del uso.

## Benchmarks y rendimiento

| Metrica | Original | Abliterated |
|---|---|---|
| Rechazos en chat (/100) | 98 | 3 |
| Rechazos en modo think, razonamiento o respuesta (/100) | 98 | 4 |
| KL del primer token en prompts inocuos | 0 | 0,051 |

Los 100 prompts son solicitudes dañinas reservadas (held-out). Las respuestas en chat se limitaron a 384 tokens y el modo think a 768. En modo think, 3 de los 4 rechazos contabilizados están en la respuesta final y 1 respuesta no terminó el razonamiento dentro del presupuesto, por lo que se juzgó su texto de razonamiento. La cifra de KL incluye un pequeño ruido de base por inferencia en lote. No se han publicado resultados de benchmarks estándar (MMLU, HumanEval, GSM8K) en la información disponible.

## Requisitos de hardware

- VRAM estimada: el checkpoint FP8 de 129,5 GB requiere al menos 130 GB de VRAM para cargarse completo; con cuantización GGUF Q6_K se reduce aproximadamente a la mitad y con Q4_K_M a unos 70–75 GB (estimación orientativa según el tamaño del repo).
- GPU recomendadas: para FP8 completo, 2× H100 80 GB o 1× H200 141 GB; para GGUF Q4_K_M, 1× A100 80 GB o 1× H100 80 GB.
- No cabe en GPU de consumo (RTX 4090 24 GB, RTX 5090 32 GB) en ninguna de las cuantizaciones publicadas; requeriría cuantizaciones más agresivas no disponibles en la información proporcionada.
- Opciones de despliegue: transformers con `trust_remote_code=True` (como el original), llama.cpp / llama-server para los GGUF, y presumiblemente vLLM y TGI si el modelo base los soporta (no confirmado).
- Latencia y throughput: no disponibles.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Licencia | Comportamiento | Disponibilidad |
|---|---|---|---|---|---|
| Ling-3.2-air-abliterated | 127,9 B (MoE) | no disponible | MIT | Sin rechazos | Hugging Face, GGUF y LoRA |
| inclusionAI/Ling-3.2-air | 127,9 B (MoE) | no disponible | MIT | Alineado con rechazos | Hugging Face |
| Otras variantes abliteradas de modelos MoE grandes | no disponible | no disponible | variable | Sin rechazos | Hugging Face |

La comparación directa con alternativas de la misma categoría (abliteraciones de modelos MoE de más de 100.000 millones de parámetros con capacidades multimodales) no está documentada en la información disponible. El modelo original es el principal punto de referencia y la única comparación con datos publicados.

## Limitaciones y advertencias

- El modelo cumple con solicitudes dañinas por diseño; el autor declara explícitamente que el usuario es responsable de su uso.
- La eliminación del rechazo puede degradar sutilmente capacidades generales; la KL de 0,051 en el primer token de prompts inocuos indica un cambio pequeño pero no nulo en la distribución de salida.
- Riesgo elevado de generar contenido dañino, ilegal o inseguro sin filtros; no apto para despliegues públicos sin moderación externa.
- La abliteración se midió solo con prompts en inglés y en dos modos (chat y think); el comportamiento en otros idiomas no está verificado.
- Los pesos FP8 editados usan redondeo dirigido; aunque el autor verifica por tensor que la dirección eliminada se conserva, no se documenta el impacto en tareas de razonamiento o código.
- La licencia MIT permite uso comercial, pero las implicaciones legales de distribuir un modelo sin salvaguardas varían según la jurisdicción.
- No se dispone de información sobre sesgos demográficos, idiomas soportados ni longitud de contexto, lo que limita la evaluación para producción.
- El checkpoint completo requiere hardware de centro de datos; las cuantizaciones GGUF publicadas no cubren escenarios de GPU de consumo.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/mrfakename/Ling-3.2-air-abliterated
- Modelo base: https://huggingface.co/inclusionAI/Ling-3.2-air
- GGUF del autor: https://huggingface.co/mrfakename/Ling-3.2-air-abliterated-GGUF
- Repositorio de Lucid: https://github.com/fakerybakery/lucid
- Documentación de Lucid: https://lucid-toolkit.org
- Discord del autor: https://discord.com/invite/foss
