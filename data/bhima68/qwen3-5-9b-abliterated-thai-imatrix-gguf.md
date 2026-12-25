# Bhima68/Qwen3.5-9B-Abliterated-Thai-Imatrix-GGUF

## Resumen
Qwen3.5-9B-Abliterated-Thai-Imatrix-GGUF es una cuantización en formato GGUF del modelo base HauhauCS/Qwen3.5-9B-Uncensored-HauhauCS-Aggressive, derivado a su vez de Qwen3.5 de 9B. Lo publica el usuario Bhima68 el 22 de diciembre de 2026 y está orientado a escritura creativa y roleplay en tailandés e inglés, con la particularidad de haber sido cuantizado usando una matriz de importancia (imatrix) generada a partir de un corpus de texto en tailandés de 421 fragmentos con contexto 512.

El propósito del proyecto es doble: por un lado eliminar las restricciones de contenido alineadas (etiquetado como "uncensored" y "abliterated"), y por otro conservar la calidad de rama tailandesa durante la cuantización a 4-6 bits por peso, donde normalmente se degrade la fidelidad lingüística en idiomas distintos del inglés. El autor indica que Qwen3.5-9B tiene un estilo de escritura especialmente adecuado para narrativa en tailandés y que el modelo resultante puede ejecutarse en equipos domésticos con 16 GB de RAM.

Con 8.953.803.264 parámetros y un repositorio de 30,1 GB que contiene cinco cuantizaciones (IQ4_XS, IQ4_NL, Q4_K_M, Q5_K_M y Q6_K), es una opción relevante para quien necesite un modelo local sin restricciones de contenido y con buen comportamiento en tailandés, licenciado bajo Apache 2.0.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer, basada en Qwen3.5 9B (detalles como número de capas, cabezas o atención no disponibles) |
| Parametros totales | 8.953.803.264 (~8,95 B) |
| Parametros activos | No aplica (no se indica que sea MoE) |
| Longitud de contexto | Contexto de entrenamiento del imatrix: 512; contexto de inferencia recomendado por el autor: 4096-8192 (límite máximo nativo no disponible) |
| Tipos de cuantizacion | GGUF: IQ4_XS (~5,19 GB, 4,63 BPW), IQ4_NL (~5,41 GB, 4,83 BPW), Q4_K_M (~5,62 GB, 5,02 BPW), Q5_K_M (~6,46 GB, 5,77 BPW), Q6_K (~7,35 GB, 6,57 BPW) |
| Idiomas soportados | Inglés (en) y tailandés (th) según las etiquetas de la model card y del Hub |
| Licencia | Apache 2.0 |
| Formato de pesos | GGUF (cuantizado); el modelo base está en formato transformers/safetensors |

## Arquitectura y entrenamiento
La arquitectura subyacente es la de Qwen3.5 en su variante de 9B parámetros, un transformer denso (no se indica que sea MoE) con 8.953.803.264 parámetros. El autor no documenta detalles arquitectónicos como número de capas, dimensiones de embeddings, tipo de atención ni función de activación, por lo que esta información figura como no disponible.

El proceso de creación es una cadena de modificaciones: primero se toma HauhauCS/Qwen3.5-9B-Uncensored-HauhauCS-Aggressive, una variante "abliterated" con la alineación de seguridad reducida; después se cuantiza en GGUF utilizando una imatrix calculada sobre 421 fragmentos de un corpus de texto en tailandés con ventana de 512 tokens. La imatrix se usa para guiar la asignación de bits en las cuantizaciones de la familia IQ ("Importance-aware Quantization"), de modo que los pesos más relevantes para la generación en tailandés reciben mayor precisión. El autor afirma que, en pruebas empíricas, la variante IQ4_NL produce mejores resultados creativos que la Q6_K, atribuyéndolo a esta interacción entre la imatrix tailandesa y la familia IQ. No se documentan los datos de entrenamiento originales de Qwen3.5 ni si hubo fases de RLHF o DPO.

## Capacidades
- Generación de texto en inglés y tailandés, con énfasis en escritura creativa y narrativa (cuentos, escenas de apertura, novelas).
- Roleplay y diálogo conversacional, con alineación de seguridad reducida ("uncensored"/"abliterated"), lo que permite temáticas que otros modelos rechazan.
- Generación literaria en tailandés con fidelidad superior a la esperable en cuantizaciones estándar, gracias a la imatrix específica de idioma.
- Naturaleza conversacional (etiqueta "conversational").
- Compatibilidad con endpoints (etiqueta "endpoints_compatible").
- Modo de razonamiento desactivable: el autor recomienda desactivar thinking/reasoning y usar `--reasoning-budget 0` en llama.cpp para escritura creativa.
- No se documentan capacidades de visión, audio, tool calling ni agentes en la información disponible.

## Casos de uso
- Escritura creativa en tailandés: generación de aperturas de novelas, capítulos y relatos en tailandés con calidad de cuantización optimizada para ese idioma, lo que lo hace adecuado para autores que trabajan en ese idioma en equipos de 16 GB de RAM.
- Roleplay y ficción interactiva: conversaciones de personaje mantenidas sin rechazos, con contexto de 4096-8192 tokens recomendado para sesiones largas.
- Generación de guiones y diálogos en inglés: el modelo base Qwen3.5 9B tiene buena capacidad de redacción, y la variante sin censura permite tramas adultas o violentas sin bloqueos.
- Edición y reescritura de textos literarios: peticiones de reescritura de estilo o continuación de pasajes en ambos idiomas, con control de tono.
- Aplicaciones locales de chatbot sin conexión: despliegue con llama.cpp o LM Studio en CPU (`-ngl 0`) para entornos privados donde no se quiere depender de API externas.
- Prototipado de asistentes multilingües en tailandés/inglés: evaluación de calidad de traducción informal y generación de contenido bilingüe en investigación.
- Generación de contenido para juegos de rol de mesa: descripciones de escenarios y personajes en inglés o tailandés con ajustes rápidos de prompt.

## Benchmarks y rendimiento
No se han publicado resultados de benchmarks en la informacion disponible. El autor solo aporta valoraciones cualitativas: en sus pruebas, IQ4_NL rinde mejor que Q6_K para escritura creativa, y recomienda IQ4_NL como mejor opción creativa. No hay cifras de MMLU, HumanEval, GSM8K ni comparativas numéricas.

## Requisitos de hardware
- VRAM/RAM estimada: los ficheros GGUF van de 5,19 GB (IQ4_XS) a 7,35 GB (Q6_K); con llama.cpp en CPU, el autor ha probado IQ4_NL en una máquina solo CPU con 16 GB de RAM.
- En GPUs de consumo: un modelo de 9B en Q4_K_M (~5,6 GB) cabe en una RTX 3060 12 GB, RTX 4070/4070 Super, RTX 4090 o similar; la cuantización Q6_K (~7,35 GB) sigue cabiendo en GPUs de 8-12 GB con algo de margen.
- GPUs de servidor: A100, H100, L40S o L4 sobran para este tamaño; no es el objetivo del autor, que apunta a equipos domésticos.
- Despliegue: llama.cpp (el autor indica `llama-cli -m ... --reasoning-budget 0 -ngl 0 -t 8 -c 4096`), LM Studio (`lms import`, GPU Offload 0 para CPU, contexto 4096-8192) y otras herramientas que consuman GGUF. vLLM y TGI no se mencionan en la información disponible.
- Latencia y throughput: no disponibles; el autor solo documenta una prueba funcional en CPU.

## Comparativa con modelos similares

| Modelo | Parámetros | Contexto | Idiomas | Licencia | Formato | Notas |
|---|---|---|---|---|---|---|
| Bhima68/Qwen3.5-9B-Abliterated-Thai-Imatrix-GGUF | ~8,95 B | Recomendado 4096-8192 | en, th | Apache 2.0 | GGUF (5 cuantizaciones) | Sin censura, imatrix tailandesa, 2024 descargas, 1 like |
| HauhauCS/Qwen3.5-9B-Uncensored-HauhauCS-Aggressive | ~8,95 B | No disponible | en, th (según el derivado) | Apache 2.0 (según la ficha del derivado) | Tensores originales (formato del base) | Modelo base del anterior, sin cuantizar |
| Qwen3.5-9B (oficial) | ~9 B | No disponible | Multilingüe (según datos del fabricante) | Apache 2.0 | safetensors | Modelo original con alineación estándar |

No se dispone de datos de rendimiento para incluir comparativas numéricas con alternativas. Las etiquetas y la model card solo permiten afirmar que este modelo es una cuantización derivada del segundo y que el autor lo considera adecuado para escritura creativa en tailandés.

## Limitaciones y advertencias
- Modelo "uncensored"/"abliterated": la alineación de seguridad está reducida, por lo que puede generar contenido sensible, violento o sexual sin filtrado; no es apto para producción pública sin moderación propia.
- Riesgo de alucinación no cuantificado: no hay benchmarks ni evaluaciones de fiabilidad.
- Calidad multilingüe centrada en en/th; otras lenguas no están documentadas y podrían degradarse especialmente en cuantizaciones de 4 bits.
- La cuantización a IQ4_XS o Q4_K_M puede reducir la coherencia en contextos largos; el autor recomienda contexto 4096-8192 en los ejemplos.
- La model card no documenta límites de contexto máximos del modelo original, ni sesgos conocidos, ni restricciones de uso derivadas del modelo base.
- Origen del modelo: no hay paper ni blog asociado; la validación es anecdótica.
- Licencia Apache 2.0 permite uso comercial, pero la responsabilidad sobre el contenido generado sin filtros recae en el desplegador.
- Repositorio pequeño (1 like, 2024 descargas) sin mantenimiento demostrado más allá de la actualización de 2026-12-22.

## Enlaces
- Hugging Face: https://huggingface.co/Bhima68/Qwen3.5-9B-Abliterated-Thai-Imatrix-GGUF
- Modelo base: https://huggingface.co/HauhauCS/Qwen3.5-9B-Uncensored-HauhauCS-Aggressive
- No se han encontrado en la búsqueda web papers, blogs, repositorios ni demos adicionales asociados a esta ficha.
