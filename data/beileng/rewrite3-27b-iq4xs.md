# beileng/rewrite3-27b-iq4xs

## Resumen

rewrite3-27b-iq4xs es una cuantización GGUF IQ4_XS del modelo rewrite3-27B, un ajuste fino sobre Qwen/Qwen3.8-27B (27.320.697.856 parámetros) orientado específicamente a la reescritura de novelas web chinas. Lo desarrolla el usuario beileng y resuelve un problema muy concreto: tomar texto degradado por generación automática (lo que el autor llama "AIGC 劣化稿", borradores con estilo de plantilla) y reescribirlo en prosa fluida, con voz de autor propia y sin copiar literalmente el original. El modelo incorpora un modo de razonamiento específico para la tarea de reescritura y una cabeza MTP (multi-token prediction) para decodificación especulativa.

La relevancia de esta ficha no está en el rendimiento generalista, sino en el enfoque de evaluación: el autor entrena un discriminador externo (jevnovel3, 0.8B) que puntúa la probabilidad de que una frase sea "mala" (estilo AIGC), y usa esa señal tanto para construir el dataset como para medir la calidad final mediante la métrica JEV. Es un caso poco habitual de modelo especializado con un pipeline de datos y evaluación propios, documentado con números concretos por el autor.

Esta versión concreta ocupa 14,4 GB (13,4 GiB) y está pensada para despliegue local: con 24 GB de VRAM permite 16k de contexto con MTP activado, y con 16 GB permite 8k de contexto si se fuerza `--parallel 1`. La licencia es Apache 2.0 y el único idioma declarado es el chino (zh).

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer derivado de Qwen3.8-27B, con cabeza MTP (multi-token prediction) embebida (`blk.64.nextn.*`) |
| Parametros totales | 27.320.697.856 |
| Parametros activos | no disponible (no se declara como MoE) |
| Longitud de contexto | 16.384 tokens en configuración de referencia con 24 GB de VRAM; 8.192 tokens con 16 GB y `--parallel 1` |
| Tipos de cuantizacion | IQ4_XS (esta versión); el proyecto publica además BF16, Q8_0, FP8 W8A8, NVFP4 W4A4, Q4_K_M, Q3_K_M e IQ3_XS |
| Idiomas soportados | zh (chino) |
| Licencia | Apache 2.0 |
| Formato de pesos | GGUF (repo de 29,9 GB; pesos IQ4_XS de 14,4 GB / 13,4 GiB) |

## Arquitectura y entrenamiento

El modelo parte de Qwen3.8-27B y se ajusta para una tarea de reescritura con cadena de pensamiento específica ("特化改写思维链"), diseñada para mejorar la generalización frente a la generación sin razonamiento. Sobre esa base se añade una cabeza MTP que permite decodificación especulativa en llama.cpp (`--spec-type draft-mtp --spec-draft-n-max 3`), lo que según el autor casi duplica la velocidad respecto a FP8 en la misma máquina (41 s frente a 71 s en la batería de seis prompts).

El pipeline de datos es la parte más singular. La generación anterior (rewrite2) usaba 20.000 pares de entrada degradada por AIGC y salida de novela humana, y presentaba tres problemas documentados por el autor: el modelo tendía a acortar el texto porque el mapeo degradado→original era casi siempre de eliminación; la ausencia de razonamiento provocaba errores lógicos y sensibilidad a la longitud; y el modelo no distinguía realmente el estilo de plantilla, con falsos positivos sobre frases buenas. La corrección introduce jevnovel3 0.8B como clasificador de frases "malas", anotando al final de cada frase la probabilidad de ser texto AIGC; después se usa Claude Opus 5.5 para una primera expansión de detalles sobre el original humano, se vuelve a puntuar con jevnovel3 y se aplican modificaciones puntuales con Spark X 2.6 (讯飞星火), con una nueva pasada de puntuación y una etapa final con Kimi K3. El autor no detalla el número total de tokens de entrenamiento ni la composición exacta del dataset final.

## Capacidades

- Reescritura de prosa china: convierte borradores con estilo de plantilla en texto fluido, con restricción explícita de no copiar más de 15 caracteres consecutivos del original.
- Razonamiento específico de la tarea: incluye una cadena de pensamiento orientada a la reescritura, no un modo de razonamiento general.
- Control de similitud con el original: la model card reporta métricas de "desvinculación" (proporción de ventanas de 5 caracteres que no aparecen en el original) y de copia literal máxima y total.
- Decodificación especulativa MTP integrada, utilizable directamente en llama.cpp.
- Generación de texto en chino con pipeline `text-generation` estándar de transformers.
- No se documentan capacidades de tool calling, function calling, agentes multi-paso, visión, audio ni otros idiomas distintos del chino.

## Casos de uso

- Reescritura de capítulos de novela web: el caso de uso central. Se le pasa un borrador con estilo AIGC y devuelve prosa con voz propia; el autor valida el resultado con la métrica JEV y con la tasa de copia literal, lo que permite fijar umbrales de aceptación automáticos en un pipeline editorial.
- Limpieza de catálogos editoriales generados con IA: plataformas que producen capítulos con modelos generalistas pueden pasar el texto por rewrite3 para reducir la huella de estilo de plantilla antes de publicar, midiendo la mejora con jevnovel3 0.8B como discriminador independiente.
- Despliegue local en estaciones de trabajo con 16 GB de VRAM: la versión IQ4_XS cabe en 8k de contexto con `--parallel 1` y MTP activo (unos 14,7 GiB), lo que permite trabajar con textos largos sin depender de API externa ni enviar material editorial a terceros.
- Servicio de reescritura con throughput ajustado: con 24 GB de VRAM y 16k de contexto, el MTP reduce el tiempo por lote a 41 s frente a 71 s de FP8 en la misma máquina, útil para procesos por lotes de muchos capítulos.
- Investigación sobre estilos de escritura: el par formado por rewrite3 y el discriminador jevnovel3 sirve como banco de pruebas para estudiar hasta qué punto un modelo puede eliminar marcas estilísticas sin perder contenido, con métricas reproducibles (JEV, desvinculación, copia máxima).
- Ajuste de longitud controlado por prompt: el autor señala que el modelo puede alargar el texto ("加料换长度") en algunos casos; en producción se corrige fijando la longitud deseada en el prompt, lo que lo hace apto para encargos con requisitos estrictos de extensión.

## Benchmarks y rendimiento

El autor publica una comparativa propia sobre seis prompts, misma máquina y KV cache en bf16, con la métrica JEV (probabilidad de frase "mala" según jevnovel3 0.8B; menor es mejor) y métricas de copia y desvinculación. No hay resultados de benchmarks estándar (MMLU, HumanEval, GSM8K) en la información disponible.

| Formato | JEV medio ↓ | Desvinculación ↑ | Copia literal máxima (caracteres) ↓ | Copia total ↓ | Longitud del texto | Muestras demasiado largas | Tiempo medio |
|---|---|---|---|---|---|---|---|
| FP8 (W8A8) | 0,0966 | 0,844 | 31,2 | 54,2 | 1036 | 3/6 | 71 s |
| IQ4_XS (GGUF) | 0,0982 | 0,767 | 25,2 | 86,0 | 1007 | 0/6 | 41 s |
| NVFP4 (W4A4) | 0,1016 | 0,804 | 25,5 | 70,2 | 944 | 0/6 | 43 s |

El autor indica que estos datos corresponden a la receta de cuantización v1 y que la v2 (vigente desde el 21 de noviembre de 2026) obtiene un JEV ligeramente mejor o prácticamente igual en pruebas ciegas sobre el mismo lote de peticiones reales, con un peso 1,2 GB menor. BF16 se usa como referencia de calidad pero no se evaluó en esta batería de seis prompts; Q3_K_M, Q4_K_M e IQ3_XS quedan pendientes de prueba.

## Requisitos de hardware

- VRAM estimada: pesos IQ4_XS de 13,4 GiB; con 16k de contexto y MTP se recomienda un mínimo de 24 GB de VRAM; con 8k de contexto y `--parallel 1` se ajusta a unos 14,7 GiB.
- Advertencia de memoria: llama.cpp asigna por defecto cuatro ranuras paralelas para el estado GDN que usa MTP, lo que añade aproximadamente 1,8 GB; es obligatorio `--parallel 1` en configuraciones de 16 GB.
- GPU recomendadas: no se especifican modelos concretos en la información disponible. Por tamaño de memoria, encaja en GPUs de 24 GB (por ejemplo, gama RTX 4090) con 16k de contexto y en GPUs de 16 GB con 8k de contexto y `--parallel 1`.
- Cabe en GPU de consumo: sí, en las condiciones anteriores. El autor descarta Q4_K_M (17,0 GB) para tarjetas de 16 GB y recomienda IQ4_XS en su lugar; para margen adicional propone Q3_K_M (13,7 GB) o IQ3_XS (12,2 GB).
- Despliegue: llama.cpp nightly b12374 o superior con `-fa on` y `--spec-type draft-mtp --spec-draft-n-max 3`. Para vLLM, el autor remite a los repositorios BF16, FP8 o NVFP4 (NVFP4 requiere Blackwell).
- Latencia y throughput: 41 s de media por prompt en la batería de seis (incluyendo razonamiento y texto final) frente a 71 s con FP8 y 43 s con NVFP4, en la misma máquina y con KV cache en bf16.

## Comparativa con modelos similares

No se dispone de datos de benchmarks de terceros ni de modelos comparables evaluados con las mismas métricas. La comparación más informativa disponible es interna, entre las propias cuantizaciones del proyecto:

| Versión | Peso | JEV medio ↓ | Tiempo medio | Notas |
|---|---|---|---|---|
| BF16 | 54,7 GB | no evaluado en esta batería | no disponible | Referencia de calidad |
| FP8 W8A8 | 35,9 GB | 0,0966 | 71 s | Mejor JEV y desvinculación; opción principal del autor |
| IQ4_XS (esta) | 14,4 GB | 0,0982 | 41 s | Casi el doble de rápido que FP8; 16 GB de VRAM con 8k |
| NVFP4 W4A4 | 19,7 GB | 0,1016 | 43 s | Requiere Blackwell; mejor uso de memoria en esa arquitectura |
| Q4_K_M | 17,0 GB | no disponible | no disponible | No cabe en 16 GB según el autor |
| Q3_K_M | 13,7 GB | no disponible | no disponible | Margen para 16 GB |
| IQ3_XS | 12,2 GB | no disponible | no disponible | VRAM muy limitada |

Frente a modelos generalistas de tamaño similar (la base Qwen3.8-27B), no hay datos publicados en la información disponible que permitan comparar en reescritura china con la métrica JEV; se trata de una evaluación propietaria del autor.

## Limitaciones y advertencias

- Modelo de un solo idioma: solo chino (zh). No hay evidencia de calidad en castellano ni en otras lenguas.
- Especialización estrecha: está entrenado para reescritura de novela web; no se documentan capacidades de código, matemáticas, tool calling ni agentes, y no debería asumirse que las conserva de la base.
- Métrica propietaria: el JEV lo produce un discriminador del propio autor (jevnovel3 0.8B), no un benchmark independiente; los números no son comparables con evaluaciones de terceros.
- Riesgo de alargamiento: el autor reconoce que en ocasiones "加料" (añade material) y alarga el texto respecto al original; hay que fijar la longitud en el prompt si es un requisito.
- Riesgo de copia: aunque la restricción del proyecto prohíbe copiar más de 15 caracteres consecutivos, la tabla muestra una copia literal máxima de 25,2 caracteres en IQ4_XS, por encima de esa restricción; conviene verificar similitud en producción.
- Trazabilidad de la cadena de datos: el pipeline de entrenamiento usa modelos de terceros (Claude Opus 5.5, Spark X 2.6, Kimi K3) para expandir y corregir; el autor no detalla volúmenes ni filtros finales, lo que dificulta auditar sesgos del dataset.
- Licencia Apache 2.0, que permite uso comercial, pero el modelo base Qwen3.8-27B tiene sus propias condiciones que deben revisarse por separado.
- Fecha de creación futura en los metadatos (2026-11-14) y dependencia de una versión nightly concreta de llama.cpp (b12374 o superior) para el soporte MTP; versiones anteriores pueden no cargar la cabeza `blk.64.nextn.*`.
- Alucinación: no se han publicado evaluaciones de fidelidad factual; en reescritura el riesgo relevante es la invención de detalles al expandir el texto, precisamente lo que el pipeline de datos intentaba evitar.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/beileng/rewrite3-27b-iq4xs
- Repositorio del autor en Hugging Face (versión IQ4_XS referenciada en la model card): https://huggingface.co/aikexue170/rewrite3-27b-iq4xs
- Versión BF16: https://huggingface.co/aikexue170/rewrite3-27b-bf16
- Versión Q8_0: https://huggingface.co/aikexue170/rewrite3-27b-q8_0
- Versión FP8: https://huggingface.co/aikexue170/rewrite3-27b-fp8
- Versión NVFP4: https://huggingface.co/aikexue170/rewrite3-27b-nvfp4
- Versión Q4_K_M: https://huggingface.co/aikexue170/rewrite3-27b-q4km
- Versión Q3_K_M: https://huggingface.co/aikexue170/rewrite3-27b-q3km
- Versión IQ3_XS: https://huggingface.co/aikexue170/rewrite3-27b-iq3xs
- Espejo en ModelScope: https://modelscope.cn/models/alkaid55555/rewrite3-27b-iq4xs
- Modelo base: https://huggingface.co/Qwen/Qwen3.8-27B
