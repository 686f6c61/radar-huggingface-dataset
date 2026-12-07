# Mistervennom/Qwen3.8-27B-TURBO-Fable-Cold-Fusion-735-882-Heretic-Uncensored-NEO-CODER-MAX-MTP-GGUF

## Resumen

Qwen3.8-27B-TURBO-Fable-Cold-Fusion-735-882-Heretic-Uncensored-NEO-CODER-MAX-MTP-GGUF es un fine tune multi-etapa del modelo Qwen3.8-27B, publicado por el usuario Mistervennom como redistribución en formato GGUF del trabajo original de DavidAU. El modelo parte de la variante "NM-DAU" de DavidAU y se distribuye con cuantizaciones tanto regulares como MTP (multi-token prediction), junto con una familia de cuantizaciones propietaria denominada "Turbo Brilliance 50x V2 AGI". Está orientado a usos creativos, roleplay, escritura de ficción y generación de código, con las capas de alineación y censura eliminadas (etiquetas "heretic", "uncensored", "abliterated").

El modelo declara 26.895.998.464 parámetros (aproximadamente 27B) y una ventana de contexto no especificada en la información disponible. Su propuesta principal es reducir el consumo de tokens de razonamiento entre un 50% y un 90% respecto al Qwen3.8-27B original, manteniendo o mejorando la calidad de salida, mediante las técnicas que el autor denomina "Cold Fusion" y "Fable Fusion 711". El autor afirma que supera al base en siete benchmarks críticos, aunque no se aportan las tablas de resultados en la información disponible.

Es relevante ahora porque se presenta como un modelo de 27B ejecutable en hardware de consumo, con cuantizaciones de 4 y 8 bits, y porque su pipeline declarado es image-text-to-text, lo que sugiere capacidades multimodales heredadas del modelo base. No obstante, la ficha del repositorio contiene afirmaciones de marketing no verificadas y el repositorio tiene cero descargas y cero "likes" en el momento de la consulta.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer decoder-only (derivada de Qwen3.8); detalles de atención y capas no disponibles |
| Parametros totales | 26.895.998.464 (~27B) |
| Parametros activos | no disponible (no se declara MoE) |
| Longitud de contexto | no disponible |
| Tipos de cuantizacion | GGUF regulares (Q4KS, Q8, entre otras) y GGUF MTP (multi-token prediction); cuantizaciones "Turbo Brilliance 50x V2 AGI"; imatrix dual (DI-MATRIX) |
| Idiomas soportados | ar, zh, en, fr, de, hi, id, it, ja, ko, pl, pt, ru, es, th, vi |
| Licencia | Apache 2.0 |
| Formato de pesos | GGUF (repo de 492,8 GB con múltiples cuantizaciones); el modelo base se distribuye en bfloat16 |

## Arquitectura y entrenamiento

La información disponible no detalla la arquitectura interna más allá de que se trata de un transformer derivado de la familia Qwen3.8, con pipeline image-text-to-text, lo que implica un codificador visual integrado. El modelo se ha producido mediante un proceso que el autor denomina "multi-stage tune" y "multi-state merge", con fine tuning realizado con Unsloth sobre el modelo DavidAU/Qwen3.8-27B-TURBO-Fable-Cold-Fusion-735-882-Heretic-Uncensored-NM-DAU. Los datasets empleados son DavidAU/Polar-STRICT-Datasets y DavidAU/F451-STRICT-Datasets, sin que se especifique su composición ni el número de tokens de entrenamiento.

Las innovaciones declaradas son las técnicas "Cold Fusion" y "Fable Fusion 711", orientadas a reducir el sobre-razonamiento y el consumo excesivo de tokens, y el sistema "Turbo Brilliance 50x V2 AGI", que según el autor enfoca y amplifica la capacidad del modelo reduciendo el uso de tokens. También se menciona el uso de cuantizaciones MTP (multi-token prediction) para acelerar la decodificación. No se aportan detalles técnicos verificables sobre RLHF, DPO ni sobre la composición del corpus de entrenamiento.

## Capacidades

- Generación de texto general y conversación multi-turno.
- Razonamiento con modo "thinking" (etiquetas think) y modo instructivo, con reducción declarada de tokens de razonamiento frente al base.
- Generación de código, con variantes etiquetadas como "coder" y "NEO-CODER".
- Escritura creativa: ficción, relatos, roleplay y "todos los géneros" según los tags del autor.
- Capacidades multimodales de entrada image-text-to-text (herencia del pipeline declarado).
- Soporte multilingüe en 16 idiomas: árabe, chino, inglés, francés, alemán, hindi, indonesio, italiano, japonés, coreano, polaco, portugués, ruso, español, tailandés y vietnamita.
- El autor menciona en la model card un rendimiento destacado en tool calling, aunque sin datos verificables en la información disponible.
- Compatibilidad con endpoints (tag endpoints_compatible).

## Casos de uso

- Escritura creativa y ficción: el modelo está afinado específicamente para narrativa y roleplay, con ejemplos de generación de prosa de alta densidad en la model card; adecuado para autores que necesiten borradores rápidos con estilo marcado.
- Asistente de guion y desarrollo de personajes: su modo de razonamiento reducido permite iterar sobre tramas y diálogos sin consumir miles de tokens en planificación, lo que abarata las sesiones largas de co-creación.
- Generación de código en local: las variantes "coder" y las cuantizaciones de 4 bits permiten ejecutarlo en estaciones de trabajo con GPU de consumo para autocompletado y generación de funciones, integrándolo en editores mediante servidores compatibles con la API de OpenAI.
- Roleplay y chatbots de personaje: la eliminación de capas de censura (abliterated/heretic) lo hace apto para narrativas adultas o temas sensibles, siempre que el despliegue cumpla la legalidad aplicable.
- Procesamiento de documentos con imagen y texto: al declarar pipeline image-text-to-text, puede emplearse para describir capturas, extraer información de figuras o responder preguntas sobre imágenes combinadas con contexto textual.
- Atención al cliente multilingüe: los 16 idiomas declarados permiten desplegar un único modelo para soporte en español, inglés, francés, alemán, portugués y otros, reduciendo la necesidad de modelos por idioma.
- Generación de contenido editorial a escala: con cuantización de 8 bits y decodificación MTP, puede servir para producir borradores de artículos, descripciones de producto o resúmenes en pipelines por lotes.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks verificables en la información disponible. La model card afirma que el modelo supera los 735 puntos en ARC-C en 8 bits y 719 en 4 bits, y que supera al Qwen3.8-27B base, al Qwen3.6-35B-A3B, al Qwen3.6-27B y al Qwen3.5-27B en siete benchmarks críticos, pero no se incluyen tablas con los valores por benchmark ni la metodología de evaluación. Estas cifras deben tratarse como afirmaciones del autor no contrastadas.

## Requisitos de hardware

- VRAM estimada: en cuantización de 4 bits, aproximadamente 16-18 GB; en 8 bits, aproximadamente 28-30 GB; en bfloat16 completa, en torno a 54 GB más overhead de contexto.
- GPU recomendadas: RTX 4090 (24 GB) o RTX 5090 para cuantizaciones de 4 bits; A100 40 GB, L40S o H100 para 8 bits y precisión completa.
- Cabe en GPU de consumo: sí, en 4 bits cabe en RTX 4090, RTX 3090 y GPUs con 24 GB o más; en 8 bits requiere 32 GB o más, por lo que queda fuera de la mayoría de tarjetas de consumo.
- Opciones de despliegue: llama.cpp, Ollama, LM Studio y servidores compatibles con GGUF; vLLM y TGI solo si se dispone de los pesos en safetensors, no incluidos en este repo.
- Latencia y throughput: no disponibles; el autor afirma mejoras por el uso de decodificación MTP y la reducción de tokens de razonamiento, pero sin cifras medidas.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Licencia | Formato | Notas |
|---|---|---|---|---|---|
| Este modelo (Qwen3.8-27B TURBO Heretic) | ~27B | no disponible | Apache 2.0 | GGUF | Fine tune sin censura, orientado a creatividad y código |
| Qwen3.8-27B (base) | ~27B | no disponible | Apache 2.0 (según familia Qwen) | safetensors, GGUF | Modelo original; el autor afirma que este fine tune lo supera en 7 benchmarks |
| Qwen3.6-27B | ~27B | no disponible | Apache 2.0 (según familia Qwen) | safetensors, GGUF | Generación anterior de la familia; citado como referencia por el autor |
| Qwen3.6-35B-A3B | 35B totales, ~3B activos (MoE) | no disponible | Apache 2.0 (según familia Qwen) | safetensors, GGUF | Alternativa MoE más eficiente en inferencia; el autor afirma que este modelo lo supera |

Los datos de contexto y benchmarks de los modelos comparados no están disponibles en la información proporcionada.

## Limitaciones y advertencias

- Afirmaciones no verificadas: los resultados de benchmarks y las capacidades declaradas provienen únicamente de la model card del autor, sin tablas ni metodología reproducible.
- Modelo sin censura: las etiquetas "heretic", "uncensored" y "abliterated" indican que se han eliminado las capas de rechazo, lo que aumenta el riesgo de generar contenido dañino, ilegal o sexualmente explícito; el despliegue en producción exige filtros externos.
- Riesgo de alucinación: al ser un fine tune orientado a creatividad y con alineación eliminada, la fiabilidad factual puede ser menor que la del base; no debe usarse como fuente de verdad sin verificación.
- Licencia: Apache 2.0 permite uso comercial, pero el modelo base y los datasets de origen pueden imponer condiciones adicionales que no se detallan en la información disponible.
- Idiomas: aunque se declaran 16 idiomas, no hay evaluación de calidad por idioma; el español figura en la lista, pero el rendimiento real no está medido.
- Repositorio de 492,8 GB con múltiples cuantizaciones: requiere descargar solo el archivo GGUF deseado; el tamaño total del repo puede agotar el almacenamiento.
- Sin tracción comunitaria: cero descargas y cero "likes" en el momento de la consulta, lo que limita la validación por terceros.
- Contexto desconocido: no se especifica la longitud de contexto, un dato crítico para planificar despliegues con conversaciones largas o documentos extensos.
- Origen del pipeline: se declara image-text-to-text, pero no se documenta qué codificador visual se usa ni cómo se comporta en tareas multimodales.

## Enlaces

- Repositorio Hugging Face: https://huggingface.co/Mistervennom/Qwen3.8-27B-TURBO-Fable-Cold-Fusion-735-882-Heretic-Uncensored-NEO-CODER-MAX-MTP-GGUF
- Modelo base: https://huggingface.co/DavidAU/Qwen3.8-27B-TURBO-Fable-Cold-Fusion-735-882-Heretic-Uncensored-NM-DAU
- Perfil del autor original: https://huggingface.co/DavidAU
- Colecciones de DavidAU: https://huggingface.co/DavidAU/collections
- Modelos en tendencia de DavidAU: https://huggingface.co/models?sort=trending&search=DavidAU
- FAQs y soporte: https://huggingface.co/DavidAU/support
- Variante Turbo Brilliance 27B Heretic v2: https://huggingface.co/DavidAU/Qwen3.8-27B-Ultimate-Heretic-Uncensored-Turbo-Brilliance-50x-AGI-NEO-GGUF
- Variante Turbo Brilliance 27B no Heretic v1: https://huggingface.co/DavidAU/Qwen3.8-27B-Turbo-Brilliance-50X-Reasoning-Instruct-NEO-MAX-MTP-GGUF
- Variante 180B QNext Heretic v1: https://huggingface.co/DavidAU/Qwen3.8-Flash-Next-Abliterated-Uncensored-Turbo-Brilliance-50x-Reasoning-Instruct-GSQ-RCO-GGUF
- Variante 180B QNext no Heretic v1: https://huggingface.co/DavidAU/Qwen3.8-Flash-Next-Turbo-Brilliance-50x-Reasoning-Instruct-GSQ-RCO-GGUF
- Colección Turbo Brilliance: https://huggingface.co/collections/DavidAU/turbo-brilliance-ai-constructs-50x-reasoning-instruct
- Dataset Polar-STRICT: https://huggingface.co/datasets/DavidAU/Polar-STRICT-Datasets
- Dataset F451-STRICT: https://huggingface.co/datasets/DavidAU/F451-STRICT-Datasets
