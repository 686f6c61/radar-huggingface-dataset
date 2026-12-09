# DavidAU/Qwen3.8-27B-TURBO-Fable-Cold-Fusion-735-882-Heretic-Uncensored-NEO-CODER-MAX-MTP-GGUF

## Resumen

Qwen3.8-27B-TURBO-Fable-Cold-Fusion-735-882-Heretic-Uncensored-NEO-CODER-MAX-MTP-GGUF es un fine-tune multi-etapa del modelo Qwen3.8 de 27B de parámetros, desarrollado por el usuario independiente DavidAU y publicado en Hugging Face bajo licencia Apache 2.0. El modelo parte de la familia Qwen y se distribuye exclusivamente en formato GGUF, con variantes estándar y MTP (multi-token prediction) generadas mediante imatrix doble. Su propuesta central es reducir drásticamente el consumo de tokens de razonamiento (entre la mitad y una décima parte respecto al Qwen3.8 original) manteniendo la calidad de salida, lo que abarata la inferencia en hardware de consumo.

El autor lo presenta como un modelo "uncensored" y "abliterated" (términos que describen la eliminación de mecanismos de rechazo), orientado a escritura creativa, roleplay, generación de código y razonamiento general. Según la model card, supera al Qwen3.8 27B base en siete benchmarks críticos tanto en cuantización de 4 bits como de 8 bits, con cifras declaradas de 735 en ARC-C en 8 bits y 719 en 4 bits. Estas cifras proceden únicamente de la documentación del autor y no han sido verificadas de forma independiente.

El repositorio acumula más de 1,9 millones de descargas y cerca de 3.700 likes, lo que lo sitúa entre los fine-tunes más populares de su categoría. El tamaño del repositorio es de 492,8 GB, ya que incluye múltiples cuantizaciones. La arquitectura subyacente es la de Qwen3.8, un transformer denso de aproximadamente 26.900 millones de parámetros, con soporte declarado de entrada imagen-texto y 16 idiomas en las etiquetas del modelo.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer denso (base Qwen3.8), fine-tune multi-etapa |
| Parametros totales | 26.895.998.464 (26,9B) |
| Parametros activos | No aplica (modelo denso, no MoE) |
| Longitud de contexto | No disponible en la informacion proporcionada |
| Tipos de cuantizacion | GGUF en 4 bits y 8 bits; variantes regulares y MTP con doble imatrix; variantes "Turbo Brilliance 50x V2 AGI" |
| Idiomas soportados | Etiquetas: ar, zh, en, fr, de, hi, id, it, ja, ko, pl, pt, ru, es, th, vi; la model card declara en y zh |
| Licencia | Apache 2.0 |
| Formato de pesos | GGUF (repositorio de 492,8 GB con multiples cuantizaciones) |

## Arquitectura y entrenamiento

El modelo se construye sobre Qwen3.8, un transformer denso de 26,9B parámetros. El autor describe un proceso de "multi-stage tune" y "multi-state merge" aplicado sobre el modelo base DavidAU/Qwen3.8-27B-TURBO-Fable-Cold-Fusion-735-882-Heretic-Uncensored-NM-DAU, empleando los datasets propios Polar-STRICT y F451-STRICT. El entrenamiento se realizó con Unsloth según la model card, y el autor afirma haberlo llevado a cabo en hardware de consumo. Las técnicas denominadas "Cold Fusion" y "Fable Fusion 711" son métodos de entrenamiento propietarios del autor, sin publicación de detalles técnicos verificables.

La innovación declarada principal es la reducción de tokens de pensamiento: el modelo emplea etiquetas think para el modo de razonamiento, pero genera entre la mitad y una décima parte de los tokens de razonamiento del Qwen3.8 original, según el autor. Las variantes MTP (multi-token prediction) incorporan decodificación multi-token para aumentar el throughput, y las cuantizaciones se generan con doble imatrix (matriz de importancia dual). No se dispone de información sobre el número de tokens de entrenamiento, la composición exacta del dataset ni si se aplicaron fases de RLHF o DPO.

## Capacidades

- Generación de texto general, razonamiento y matemáticas, con modo de pensamiento activable mediante etiquetas think.
- Generación de código: el sufijo CODER del nombre indica ajuste específico para tareas de programación.
- Escritura creativa, ficción, roleplay y narrativa en múltiples géneros, según las etiquetas del modelo.
- Capacidades multimodales declaradas: pipeline image-text-to-text, aunque la model card no detalla la arquitectura de visión.
- Multilingüismo: 16 idiomas en las etiquetas (árabe, chino, inglés, francés, alemán, hindi, indonesio, italiano, japonés, coreano, polaco, portugués, ruso, español, tailandés y vietnamita).
- Modo "uncensored"/"abliterated": ausencia declarada de mecanismos de rechazo, orientado a contenido sin filtros.
- Soporte de tool calling: el autor remite a la pestaña "community" para resultados de terceros, sin datos verificables en la información disponible.
- Variantes MTP para decodificación multi-token, orientadas a reducir latencia.

## Casos de uso

- Escritura creativa y ficción: el modelo está ajustado específicamente para narrativa y roleplay, con un estilo de salida detallado; adecuado para generar borradores de novelas, guiones o diálogos con coherencia de personaje en conversaciones multi-turno.
- Asistencia de programación local: la variante CODER y el soporte GGUF permiten desplegarlo con llama.cpp u Ollama en estaciones de trabajo, generando y revisando código sin depender de APIs externas.
- Razonamiento con presupuesto de tokens ajustado: la reducción declarada de tokens de pensamiento lo hace adecuado para pipelines donde el coste por consulta importa, como clasificación con justificación o extracción estructurada con razonamiento breve.
- Roleplay y personajes conversacionales: la ausencia de rechazos y el ajuste en ficción permiten construir asistentes de personaje sin las interrupciones típicas de los modelos alineados, en entornos controlados.
- Procesamiento multilingüe: con 16 idiomas etiquetados, puede emplearse para traducción asistida, resumen o atención al cliente en mercados hispanohablantes, aunque la calidad por idioma no está documentada.
- Generación de documentación técnica y contenido largo: su ventana de contexto (no confirmada) y su enfoque en detalle lo orientan a producir manuales, artículos o informes extensos con estructura consistente.
- Experimentación e investigación en alineación: al ser un modelo abliterated, sirve como objeto de estudio para comparar comportamientos con y sin mecanismos de rechazo en el mismo backbone.

## Benchmarks y rendimiento

| Benchmark | Resultado declarado | Condiciones |
|---|---|---|
| ARC-C | 735 | Cuantizacion 8 bits, segun el autor |
| ARC-C | 719 | Cuantizacion 4 bits, segun el autor |
| ARC-E | superior a 880 | Cuantizacion 8 bits, segun el autor |
| Resto de benchmarks | No disponible | El autor afirma superar al Qwen3.8 27B base en 7 benchmarks, sin cifras publicadas en la informacion disponible |

No se han publicado resultados verificables de MMLU, HumanEval, GSM8K ni otros benchmarks estándar en la información proporcionada. Las cifras de ARC-C y ARC-E proceden exclusivamente de la model card y no han sido replicadas de forma independiente. El autor menciona en la pestaña "community" resultados de terceros sobre tool calling, pero no se incluyen datos concretos.

## Requisitos de hardware

- VRAM estimada: en cuantización Q4, aproximadamente 15-17 GB para los pesos, más overhead de contexto; en Q8, en torno a 28-30 GB.
- GPU de consumo: cabe en una RTX 4090 (24 GB) en Q4 con contexto moderado; en Q8 requiere GPUs de 32 GB o reparto entre varias.
- GPU profesionales: A100 40/80 GB, H100 o L40S para Q8 con contexto largo y mayor throughput.
- Despliegue: llama.cpp, Ollama, LM Studio y servidores compatibles con GGUF; las variantes MTP requieren runtimes que soporten decodificación multi-token.
- Latencia y throughput: no disponibles de forma medida; el autor afirma que las variantes TURBO reducen el tiempo de generación al recortar tokens de pensamiento, sin cifras de tokens por segundo.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Licencia | Formato | Notas |
|---|---|---|---|---|---|
| Este modelo (DavidAU) | 26,9B | No disponible | Apache 2.0 | GGUF | Fine-tune uncensored con reduccion de tokens de pensamiento |
| Qwen3.8 27B (base) | 27B | No disponible | Apache 2.0 | Safetensors, GGUF | Modelo original; el autor afirma que este fine-tune lo supera en 7 benchmarks |
| Qwen3.6 27B | 27B | No disponible | Apache 2.0 | Safetensors, GGUF | Generacion anterior de la familia; el autor afirma superarlo en benchmarks |
| Qwen3.6-35B-A3B | 35B totales (MoE) | No disponible | Apache 2.0 | Safetensors, GGUF | Alternativa MoE de mayor tamano; el autor afirma superarlo en benchmarks |

Los datos de la comparativa proceden de las afirmaciones del autor; no se dispone de evaluaciones independientes que confirmen las diferencias de rendimiento.

## Limitaciones y advertencias

- Modelo "uncensored"/"abliterated": no aplica filtros de seguridad, por lo que puede generar contenido ofensivo, ilegal o dañino; no es apto para aplicaciones orientadas al público sin capas de moderación externas.
- Riesgo de alucinación: como todo modelo de lenguaje, puede inventar hechos, citas o APIs; la ausencia de rechazos agrava el riesgo de respuestas seguras pero falsas.
- Benchmarks no verificados: las cifras de ARC-C y ARC-E provienen solo de la model card; no hay evaluación independiente publicada en la información disponible.
- Idiomas: aunque se etiquetan 16 idiomas, la model card solo declara en y zh; la calidad en español y otros idiomas no está documentada.
- Contexto: la longitud de contexto no se especifica, lo que impide planificar cargas de trabajo con documentos largos.
- Licencia: Apache 2.0 permite uso comercial, pero el usuario asume la responsabilidad legal del contenido generado por un modelo sin alineación.
- Repositorio de 492,8 GB: la descarga completa es costosa; conviene seleccionar solo la cuantización necesaria.
- Procedencia del entrenamiento: los métodos "Cold Fusion" y "Fable Fusion" no están documentados técnicamente, lo que dificulta auditar sesgos o composición de datos.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/DavidAU/Qwen3.8-27B-TURBO-Fable-Cold-Fusion-735-882-Heretic-Uncensored-NEO-CODER-MAX-MTP-GGUF
- Modelo base: https://huggingface.co/DavidAU/Qwen3.8-27B-TURBO-Fable-Cold-Fusion-735-882-Heretic-Uncensored-NM-DAU
- Perfil del autor: https://huggingface.co/DavidAU
- Colecciones del autor: https://huggingface.co/DavidAU/collections
- FAQs del autor: https://huggingface.co/DavidAU/support
- Dataset Polar-STRICT: https://huggingface.co/datasets/DavidAU/Polar-STRICT-Datasets
- Dataset F451-STRICT: https://huggingface.co/datasets/DavidAU/F451-STRICT-Datasets
- Variante Turbo Brilliance 50x (27B Heretic): https://huggingface.co/DavidAU/Qwen3.8-27B-Ultimate-Heretic-Uncensored-Turbo-Brilliance-50x-AGI-NEO-GGUF
- Coleccion Turbo Brilliance: https://huggingface.co/collections/DavidAU/turbo-brilliance-ai-constructs-50x-reasoning-instruct
