# bp-5193/Qwen3.8-27B-TURBO-Fable-Cold-Fusion-735-882-Heretic-Uncensored-NEO-CODER-MAX-MTP-GGUF

## Resumen

Qwen3.8-27B-TURBO-Fable-Cold-Fusion-735-882-Heretic-Uncensored-NEO-CODER-MAX-MTP-GGUF es una cuantización GGUF publicada por el usuario bp-5193 sobre un fine-tune de DavidAU, a su vez derivado de la familia Qwen 3.8 de 27B. El modelo se distribuye en formato GGUF (cuantizaciones regulares y "MTP") y está pensado para inferencia en hardware de consumo, con licencia Apache 2.0. La model card original lo presenta como un modelo multi-etapa orientado a razonamiento, código y escritura creativa, con un ajuste específico para reducir el consumo de tokens de pensamiento (etiquetas think) entre un 50 % y un 90 % respecto al Qwen 3.8 base.

El interés técnico principal reside en dos ejes. Por un lado, el ajuste "Heretic/Uncensored/abliterated" elimina parte de las restricciones de contenido del modelo base, lo que cambia el perfil de uso y también los riesgos asociados. Por otro, el autor afirma que el modelo supera al Qwen 3.8 27B base en siete benchmarks críticos y que alcanza 735 en ARC-C en 8 bits y 719 en 4 bits, cifras que, de confirmarse, situarían a un modelo abierto de 27B en el rango de modelos propietarios. Estas afirmaciones proceden únicamente de la model card y no se han verificado de forma independiente en la información disponible.

El repositorio tiene 0 descargas y 0 likes en el momento de la consulta, y el pipeline declarado es image-text-to-text, aunque la model card no documenta capacidades de visión más allá de esa etiqueta. El checkpoint safetensors asociado declara 26.895.998.464 parámetros, es decir, aproximadamente 26,9 mil millones.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer decoder-only (familia Qwen 3.8); detalles de atención y capas no disponibles |
| Parametros totales | 26.895.998.464 (~26,9 B) |
| Parametros activos | no disponible (no se declara MoE) |
| Longitud de contexto | no disponible |
| Tipos de cuantizacion | GGUF en variantes "regular" y "MTP"; se mencionan Q4KS (4 bits) y 8 bits; no se detalla la lista completa de quants |
| Idiomas soportados | ar, zh, en, fr, de, hi, id, it, ja, ko, pl, pt, ru, es, th, vi |
| Licencia | Apache 2.0 |
| Formato de pesos | GGUF (repo); el modelo base se distribuye en bfloat16 y safetensors |

## Arquitectura y entrenamiento

La información disponible no detalla la arquitectura interna del modelo base Qwen 3.8 más allá de su naturaleza transformer decoder-only y su tamaño de ~27B parámetros. El fine-tune de DavidAU se describe como un "multi-stage tune" y "multi-state merge" construido mediante los métodos que el autor denomina "Cold Fusion" y "Fable Fusion 711", con datasets propios (DavidAU/Polar-STRICT-Datasets y DavidAU/F451-STRICT-Datasets). No se especifica el número de tokens de entrenamiento, la composición exacta del dataset ni si se aplicaron fases de RLHF o DPO.

La innovación que el autor destaca es la reducción drástica de tokens de razonamiento: el modelo generaría entre la mitad y una décima parte de los tokens de pensamiento del Qwen 3.8 base, manteniendo (según el autor) la calidad de salida. También se menciona una variante de cuantización denominada "Turbo Brilliance 50x V2 AGI" y el uso de doble imatrix ("DI-MATRIX") para las cuantizaciones GGUF. No hay información verificable sobre decodificación especulativa, atención lineal ni otras técnicas de eficiencia más allá de estas afirmaciones de la model card.

## Capacidades

- Generación de texto general y conversación multi-turno.
- Razonamiento con modo de pensamiento (etiquetas think), con consumo de tokens reducido según el autor.
- Generación de código, reforzada por el sufijo "NEO-CODER" del nombre y las etiquetas "coder".
- Escritura creativa, ficción, narrativa y roleplaying, con etiquetas explícitas para "all genres" y "story".
- Capacidades multilingües declaradas para 16 idiomas, incluidos español, inglés, chino, árabe, hindi, japonés y coreano.
- Soporte de tool calling y function calling: la model card remite a la pestaña "community" para benchmarks de terceros, incluida una afirmación de "el mejor rendimiento de tool calling registrado"; no se aportan cifras en la información disponible.
- Modo "uncensored/abliterated": el modelo ha sido ajustado para reducir rechazos de contenido.
- La etiqueta de pipeline image-text-to-text sugiere entrada de imagen, pero no se documenta en la model card; tratar como no confirmado.

## Casos de uso

- Generación de código en pipelines de desarrollo: el ajuste "NEO-CODER" y el soporte declarado de tool calling permiten integrarlo en asistentes de IDE o agentes que invocan funciones, aunque la falta de benchmarks públicos verificables obliga a validarlo en el propio repositorio antes de producción.
- Escritura creativa y narrativa larga: las etiquetas "creative writing", "fiction" y "roleplaying" indican un ajuste específico para generar ficción con voz estilística marcada; útil para borradores de novela, guiones o contenido de entretenimiento.
- Atención al cliente automatizada: un modelo de ~27B con 16 idiomas declarados puede gestionar conversaciones multi-turno en varios mercados; el contexto máximo debe confirmarse antes de dimensionar la memoria de conversación.
- Razonamiento con coste de tokens controlado: la reducción de tokens de pensamiento declarada (hasta 1/10) abarata la inferencia en tareas de razonamiento, lo que lo hace apto para entornos con presupuesto de cómputo ajustado.
- Despliegue local en estaciones de trabajo: al distribuirse en GGUF, puede ejecutarse con llama.cpp u Ollama en GPUs de consumo, lo que facilita prototipado y uso offline.
- Investigación sobre alineación y censura: al ser un modelo "abliterated", sirve como objeto de estudio para comparar comportamientos de rechazo frente al modelo base, siempre con las salvaguardas adecuadas.
- Generación de contenido multilingüe: útil para localización de textos en los 16 idiomas declarados, con la salvedad de que la calidad por idioma no está documentada.

## Benchmarks y rendimiento

La model card afirma resultados de ARC-C y ARC-E, pero no presenta una tabla completa con metodología verificable. Los únicos datos citados son:

| Benchmark | Valor declarado | Contexto |
|---|---|---|
| ARC-C (8 bits) | 735 | Afirmado por el autor; +144 puntos respecto a Qwen 3.8 27B según la card |
| ARC-C (4 bits) | 719 | Afirmado por el autor |
| ARC-E (8 bits) | >880 | Afirmado por el autor |

No se han publicado resultados verificables de MMLU, HumanEval, GSM8K ni de otros benchmarks estándar en la información disponible. Las cifras anteriores proceden exclusivamente de la model card y no deben tratarse como datos contrastados.

## Requisitos de hardware

- VRAM estimada: un modelo de ~26,9B parámetros en GGUF Q4 requiere aproximadamente 15-17 GB de VRAM; en Q8, alrededor de 28-30 GB. Son estimaciones por tamaño, no datos publicados.
- GPU recomendadas: para Q4, una RTX 4090 (24 GB) o RTX 3090 (24 GB) deberían ser suficientes; para Q8 se recomienda A100 40 GB, H100 o varias GPUs de consumo.
- Cabe en GPU de consumo: sí, en cuantización Q4 o inferior en tarjetas de 16-24 GB; en Q8 requiere 32 GB o más.
- Opciones de despliegue: llama.cpp, Ollama, y servidores compatibles con GGUF; vLLM y TGI no soportan GGUF de forma nativa sin conversión.
- Latencia y throughput: no disponibles.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Licencia | Disponibilidad |
|---|---|---|---|---|
| Este modelo (bp-5193 / DavidAU) | ~26,9 B | no disponible | Apache 2.0 | GGUF en HF, 0 descargas |
| Qwen 3.8 27B (base) | ~27 B | no disponible | según familia Qwen | pesos originales en HF |
| Qwen3.6-35B-A3B | 35 B (MoE, 3 B activos, según la card) | no disponible | no disponible | citado por el autor |
| Qwen 3.5 27B | ~27 B | no disponible | no disponible | citado por el autor |

La model card afirma que este fine-tune supera a los tres modelos anteriores en siete benchmarks, pero no se aportan tablas comparativas detalladas ni metodología. No se dispone de datos independientes para contrastar la comparativa.

## Limitaciones y advertencias

- Las cifras de benchmarks (ARC-C 735/719, ARC-E >880) proceden únicamente del autor y no están verificadas de forma independiente.
- El ajuste "uncensored/abliterated" reduce los rechazos de contenido, lo que incrementa el riesgo de generar material dañino, sesgado o ilegal; requiere filtros externos en producción.
- Riesgo de alucinación inherente a los modelos de ~27B, agravado por la falta de evaluación pública.
- No se documenta la longitud de contexto, dato crítico para aplicaciones de contexto largo.
- La calidad por idioma de los 16 declarados no está evaluada; el español figura en la lista, pero sin métricas.
- El repositorio tiene 0 descargas y 0 likes, y el pipeline declarado (image-text-to-text) no está respaldado por documentación, lo que sugiere metadatos poco fiables.
- La licencia Apache 2.0 permite uso comercial, pero el modelo base y los datasets de entrenamiento pueden imponer condiciones adicionales no detalladas.
- El nombre del modelo acumula múltiples marcas del autor ("Turbo Brilliance 50x V2 AGI") sin respaldo técnico documentado; tratar con escepticismo.

## Enlaces

- Repositorio Hugging Face: https://huggingface.co/bp-5193/Qwen3.8-27B-TURBO-Fable-Cold-Fusion-735-882-Heretic-Uncensored-NEO-CODER-MAX-MTP-GGUF
- Modelo base: https://huggingface.co/DavidAU/Qwen3.8-27B-TURBO-Fable-Cold-Fusion-735-882-Heretic-Uncensored-NM-DAU
- Perfil del autor del fine-tune: https://huggingface.co/DavidAU
- Colección Turbo Brilliance: https://huggingface.co/collections/DavidAU/turbo-brilliance-ai-constructs-50x-reasoning-instruct
- Variante 27B Heretic v2: https://huggingface.co/DavidAU/Qwen3.8-27B-Ultimate-Heretic-Uncensored-Turbo-Brilliance-50x-AGI-NEO-GGUF
- Variante 27B no-Heretic v1: https://huggingface.co/DavidAU/Qwen3.8-27B-Turbo-Brilliance-50X-Reasoning-Instruct-NEO-MAX-MTP-GGUF
- Dataset Polar-STRICT: https://huggingface.co/datasets/DavidAU/Polar-STRICT-Datasets
- Dataset F451-STRICT: https://huggingface.co/datasets/DavidAU/F451-STRICT-Datasets
