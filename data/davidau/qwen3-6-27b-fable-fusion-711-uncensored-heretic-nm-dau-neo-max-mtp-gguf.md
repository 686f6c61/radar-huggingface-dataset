# DavidAU/Qwen3.6-27B-Fable-Fusion-711-Uncensored-Heretic-NM-DAU-NEO-MAX-MTP-GGUF

## Resumen

Qwen3.6-27B-Fable-Fusion-711-Uncensored-Heretic-NM-DAU-NEO-MAX-MTP-GGUF es un fine-tune multietapa del modelo Qwen 3.6 27B desarrollado por DavidAU, publicado en Hugging Face bajo licencia Apache 2.0. Se distribuye exclusivamente en formato GGUF (con variantes "regulares" y "MTP", además de cuantizaciones Neo MAX con imatrix) y está pensado para ejecutarse en hardware de consumo. El modelo parte de una arquitectura transformer densa de aproximadamente 26.900 millones de parámetros y hereda la modalidad image-text-to-text de su base, según declara la model card.

El objetivo declarado del autor es aumentar la inteligencia general y la capacidad de resolución de problemas del modelo base sin degradar sus benchmarks centrales, mediante una combinación de fine-tunes multietapa, merges multiestado y un proceso de "abliteration"/"heretic" que elimina filtros de rechazo (de ahí las etiquetas "uncensored" y "abliterated"). El autor afirma que la variante "711" es el primer fine-tune de su clase en superar 700 puntos en ARC-C tanto en cuantización de 8 bits como de 4 bits, si bien estas cifras provienen únicamente de la model card y no de una evaluación independiente verificable.

El modelo es relevante por su popularidad (más de 289.000 descargas y 2.472 likes en el momento de la consulta) y por su enfoque en escritura creativa, roleplay, razonamiento y usos generales, con soporte declarado de 16 idiomas. No obstante, conviene tratar con cautela las afirmaciones de rendimiento del autor, que no vienen acompañadas de una metodología reproducible en la información disponible.

## Especificaciones técnicas

| Parámetro | Valor |
|---|---|
| Arquitectura | Transformer denso (derivado de Qwen 3.6 27B; detalles internos no disponibles) |
| Parámetros totales | 26.895.998.464 (≈26,9 mil millones) |
| Parámetros activos | No aplica (modelo denso, no MoE) |
| Longitud de contexto | No disponible |
| Tipos de cuantización | GGUF regulares y MTP; cuantizaciones Neo MAX con imatrix (4 bits y 8 bits mencionados explícitamente) |
| Idiomas soportados | Árabe, chino, inglés, francés, alemán, hindi, indonesio, italiano, japonés, coreano, polaco, portugués, ruso, español, tailandés, vietnamita |
| Licencia | Apache 2.0 |
| Formato de pesos | GGUF (repo de 465,1 GB con múltiples cuantizaciones); el modelo base se distribuye en bfloat16 |

## Arquitectura y entrenamiento

La información disponible no detalla la arquitectura interna más allá de que se trata de un transformer derivado de Qwen 3.6 27B, con pipeline image-text-to-text (es decir, con capacidad multimodal de entrada imagen y texto, aunque no se especifican los detalles del codificador visual). El proceso de creación descrito por el autor combina fine-tunes multietapa, múltiples fine-tunes y merges multiestado, con evaluación y benchmarking en cada etapa para controlar la calidad. Los datasets empleados incluyen DavidAU/Polar-STRICT-Datasets y DavidAU/F451-STRICT-Datasets, además de trazas "Fable" (armand0e), trazas ligeras de Claude Opus para razonamiento y datos de GPT-5 vía Polaris (no razonamiento). El modelo ha pasado por un proceso de "heretic"/abliteration (trohrbaugh) orientado a eliminar comportamientos de rechazo.

El autor declara explícitamente que no se hizo "benchmaxing" y que el objetivo era mejorar el seguimiento de instrucciones y la resolución de problemas sin dañar el modelo base. No se especifican el número de tokens de entrenamiento, la composición exacta del dataset ni si se aplicaron técnicas de RLHF o DPO. Tampoco se documentan innovaciones arquitectónicas propias más allá del etiquetado "MTP" (multi-token prediction) en las cuantizaciones, cuyo funcionamiento concreto no se describe en la información proporcionada.

## Capacidades

- Generación de texto general, razonamiento y resolución de problemas, con modo de pensamiento (etiquetas think) según las etiquetas de la model card.
- Escritura creativa en múltiples géneros: ficción, relatos, narrativa larga y roleplay.
- Programación y tareas de "coder" (declarado en las etiquetas del modelo).
- Entrada multimodal imagen-texto (pipeline image-text-to-text).
- Multilingüismo declarado en 16 idiomas.
- Comportamiento "uncensored"/"abliterated": menor tendencia a rechazar peticiones.
- Soporte de tool calling / function calling: no disponible en la información.
- Soporte de agentes y razonamiento multietapa: no disponible en la información.

## Casos de uso

- Escritura creativa y narrativa: el modelo está afinado específicamente para ficción, relatos y todos los géneros, por lo que resulta adecuado para generar borradores de novelas, cuentos o guiones con coherencia de estilo y sin filtros de contenido que interrumpan la generación.
- Roleplay y personajes conversacionales: su entrenamiento orientado a roleplay y su naturaleza "uncensored" lo hacen apropiado para construir personajes con personalidad consistente en aplicaciones de entretenimiento o simulación.
- Asistente de programación local: al estar disponible en GGUF y ejecutarse en hardware de consumo, puede integrarse en editores o terminales mediante llama.cpp u Ollama para autocompletado y explicación de código sin depender de la nube.
- Razonamiento asistido en local: su modo de pensamiento permite usarlo para tareas de análisis, depuración lógica o resolución de problemas matemáticos en entornos con requisitos de privacidad, al no enviar datos a servicios externos.
- Procesamiento de documentos con imágenes: gracias a su pipeline image-text-to-text, puede emplearse para describir imágenes, extraer información de capturas o combinar contexto visual y textual en tareas de documentación.
- Atención al cliente y conversación multilingüe: con soporte declarado de 16 idiomas, puede desplegarse como backend conversacional para usuarios en distintos mercados, siempre que se añadan capas de moderación propias.
- Generación de contenido editorial y marketing: útil para producir variantes de textos, eslóganes o descripciones de producto en varios idiomas, con la ventaja de ejecutarse en infraestructura propia.

## Benchmarks y rendimiento

La model card afirma que el modelo supera al Qwen 3.6 27B base en 6 de 7 benchmarks y lo iguala en el séptimo, y que supera los 7 benchmarks del Qwen3.6-35B-A3B. También declara haber superado los 700 puntos en ARC-C tanto en 8 bits como en 4 bits. Sin embargo, no se proporcionan en la información disponible las tablas numéricas completas ni la metodología de evaluación, por lo que no es posible presentar una tabla de resultados verificable.

No se han publicado resultados de benchmarks detallados y reproducibles en la información disponible.

## Requisitos de hardware

- VRAM estimada: no disponible de forma oficial; para un modelo denso de ~27B, las cuantizaciones de 4 bits suelen requerir del orden de 16-18 GB y las de 8 bits en torno a 28-30 GB, aunque estas cifras son estimaciones generales y no datos del autor.
- GPU recomendadas: no especificadas por el autor; por tamaño, una RTX 4090 (24 GB) podría ejecutar cuantizaciones de 4 bits, mientras que las de 8 bits requerirían A100/H100 o configuraciones multi-GPU.
- ¿Cabe en GPU de consumo? Sí, previsiblemente en cuantizaciones de 4 bits en GPUs con 24 GB o más; no confirmado oficialmente.
- Opciones de despliegue: llama.cpp, Ollama, y otros runners compatibles con GGUF; compatibilidad con vLLM o TGI no confirmada para este formato.
- Latencia y throughput: no disponibles.

## Comparativa con modelos similares

| Modelo | Parámetros | Contexto | Licencia | Formato | Notas |
|---|---|---|---|---|---|
| Qwen3.6-27B-Fable-Fusion-711 (este) | ~26,9 B | No disponible | Apache 2.0 | GGUF | Fine-tune multietapa, uncensored, 16 idiomas |
| Qwen 3.6 27B (base) | ~27 B | No disponible | No disponible en la información | bfloat16 / otros | Modelo de referencia del que deriva |
| Qwen3.6-35B-A3B | ~35 B (MoE) | No disponible | No disponible en la información | No disponible | Según el autor, superado en los 7 benchmarks |
| Qwen3.5-9B-The-Defiant (DavidAU) | ~9 B | No disponible | No disponible en la información | GGUF | Versión menor del mismo linaje, más ligera |

Los datos de rendimiento comparativo proceden únicamente de las afirmaciones del autor y no se han podido verificar de forma independiente en la información disponible.

## Limitaciones y advertencias

- El proceso de "abliteration"/"heretic" elimina filtros de rechazo, lo que puede facilitar la generación de contenido sensible, ofensivo o inseguro; requiere moderación externa en producción.
- Riesgo de alucinación inherente a los modelos de lenguaje; no se documentan evaluaciones de fidelidad factual.
- Las afirmaciones de rendimiento (superar 700 en ARC-C, batir al base en 6 de 7 benchmarks) provienen solo de la model card y no están respaldadas por una evaluación independiente reproducible en la información disponible.
- No se especifica la longitud de contexto, lo que dificulta planificar cargas con documentos largos.
- El rendimiento multilingüe está declarado por etiquetas, pero no se aportan métricas por idioma.
- El repo es muy grande (465,1 GB) por acumular múltiples cuantizaciones; conviene descargar solo el archivo GGUF necesario.
- Aunque la licencia es Apache 2.0, el modelo base Qwen 3.6 puede tener sus propias condiciones; conviene revisar la licencia de la base antes de uso comercial.
- No hay información sobre tool calling ni soporte de agentes, lo que limita su uso en pipelines automatizados complejos sin trabajo adicional.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/DavidAU/Qwen3.6-27B-Fable-Fusion-711-Uncensored-Heretic-NM-DAU-NEO-MAX-MTP-GGUF
- Modelo base (bf16): https://huggingface.co/DavidAU/Qwen3.6-27B-Fable-Fusion-711-Uncensored-Heretic-NM-DAU-MTP
- Perfil del autor: https://huggingface.co/DavidAU
- Colecciones del autor: https://huggingface.co/DavidAU/collections
- Versión 40B Eleanor-DECKARD: https://huggingface.co/DavidAU/Qwen3.6-40B-Fable-Fusion-6-Core-Deckard-Eleanor-Heretic-Uncensored-NM-DAU-NEO-MAX-MTP-GGUF
- Versión 40B Grand Intelligence: https://huggingface.co/DavidAU/Qwen3.6-40B-Grand-Intelligence-Fable-Fusion-Uncensored-Heretic-NM-DAU-NEO-MAX-MTP-GGUF
- Qwen3.8 27B Cold Fusion: https://huggingface.co/DavidAU/Qwen3.8-27B-Cold-Fusion-GAIN-V1.1-NM-DAU-NEO-MAX-MTP-GGUF
- Modelo de control 9B: https://huggingface.co/DavidAU/Qwen3.5-9B-The-Defiant-Fable-Uncensored-Heretic-NEO-IMATRIX-MAX-MTP-GGUF
- Dataset Polaris: https://huggingface.co/datasets/DavidAU/Polar-STRICT-Datasets
- Dataset F451: https://huggingface.co/datasets/DavidAU/F451-STRICT-Datasets
