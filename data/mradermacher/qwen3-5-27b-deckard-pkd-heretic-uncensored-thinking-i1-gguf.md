# mradermacher/Qwen3.5-27B-Deckard-PKD-Heretic-Uncensored-Thinking-i1-GGUF

## Resumen
`Qwen3.5-27B-Deckard-PKD-Heretic-Uncensored-Thinking-i1-GGUF` es una cuantización GGUF del modelo de 27B `Qwen3.5-27B-Deckard-PKD-Heretic-Uncensored-Thinking`, publicado por el usuario de Hugging Face mradermacher. El modelo base, de DavidAU, está construido sobre Qwen3.5-27B y se presenta como una variante "heretic", "uncensored" y "abliterated", es decir, con las capas de rechazo eliminadas y orientada a escritura creativa, narración y roleplay. El modelo cuenta con 26.895.998.464 parámetros y un contexto máximo no disponible en la información suministrada.

La ficha de mradermacher ofrece un conjunto extenso de cuantizaciones GGUF con calibración imatrix (i1) y denominación "PKD", lo que facilita desplegar un modelo de 27B en GPUs de consumo mediante llama.cpp, Ollama o herramientas compatibles. El interés para desarrolladores e investigadores reside en la combinación de un modelo grande (27B), cuantizaciones agresivas de bajo bit-width (hasta IQ1_S) y un afinado orientado a prosa vivaz y generación de tramas.

La popularidad actual es moderada: 4.799 descargas y 6 likes, con licencia Apache 2.0 y soporte declarado de inglés y chino. El repositorio ocupa 292,9 GB, albergando todas las variantes GGUF.

## Especificaciones técnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer (Qwen3.5-27B), con destilación PKD y ablación "heretic/uncensored" |
| Parametros totales | 26.895.998.464 (~27B) |
| Parametros activos | no disponible (no se indica que sea MoE) |
| Longitud de contexto | no disponible |
| Tipos de cuantizacion | i1 (imatrix) en简体: IQ1_S, IQ1_M, IQ2_XXS, IQ2_XS, IQ2_S, IQ2_M, Q2_K_S, Q2_K, IQ3_XXS, IQ3_XS, Q3_K_S, IQ3_S, IQ3_M, Q3_K_M, Q3_K_L, IQ4_XS, Q4_0, Q4_K_S, Q4_K_M, Q4_K_L, IQ4_NL, Q5_K_S, Q5_K_M, Q6_K (lista parcial, sacada de los tags del autor) |
| Idiomas soportados | inglés (en) y chino (zh) |
| Licencia | Apache 2.0 |
| Formato de pesos | GGUF (cuantizado); el modelo base está en bfloat16/safetensors |
| Modelo base | DavidAU/Qwen3.5-27B-Deckard-PKD-Heretic-Uncensored-Thinking |
| Libreria | transformers (metadato), despliegue principal en llama.cpp |
| Número de descargas / likes | 4.799 / 6 |

## Arquitectura y entrenamiento
La arquitectura es la de Qwen3.5-27B, un transformer de 27B parámetros, sobre el que se ha aplicado una destilación PKD (Probabilistic Knowledge Distillation) y una eliminación selectiva de capas/comportamientos de rechazo ("heretic/abliterated"). El autor del modelo base, DavidAU, ha etiquetado el resultado como "uncensored" y "abliterated", y ha orientado el fine tuning a generación de ficción, prosa vivaz, generación de tramas y roleplay en todos los géneros.

No se dispone en la información proporcionada de detalles sobre número de tokens de entrenamiento, composición del dataset, RLHF/DPO ni innovaciones técnicas concretas del modelo base. Las cuantizaciones GGUF de mradermacher se han generado con calibración imatrix y con los métodos estándar de llama.cpp (IQ1–IQ6, Q2–Q6), sin más innovaciones declaradas.

## Capacidades
- Generación de texto conversacional y multi-turno.
- Escritura creativa y de ficción: cuentos, novelas, ciencia ficción, romance y "todos los géneros" según los tags del autor.
- Generación de tramas y subtramas; continuación de escenas ("scene continue").
- Roleplay y narrativa interactiva con personajes consistentes.
- Prosa detallada ("vivid prosing", "vivid writing").
- Modo de razonamiento: el nombre incluye "Thinking", pero la información disponible no detalla el formato ni las etiquetas exactas del modo thinking.
- Soporte multilingüe limitado a inglés y chino.
- No se declaran capacidades de visión, audio ni tool calling/function calling en la información disponible.
- Uso declarado en "todos los casos de uso" por el autor, aunque la orientación principal es narrativa y de escritura.

## Casos de uso
- Generación de novelas y relatos largos: el modelo puede escribir ficción coherente a lo largo de múltiples capítulos, con subtramas y personajes consistentes; la orientación del fine tuning a "vivid prosing" y "all genres" encaja directamente con este caso.
- Roleplay y juegos de rol interactivos: las etiquetas "roleplaying", "story generation" y "scene continue" indican que el modelo mantiene la inmersión en diálogos multi-turno con personajes y escenarios persistentes.
- Asistencia a guionistas: generación de tramas, subtramas y escenas alternativas; útil para brainstorming de ideas de guion en cine, televisión o videojuegos.
- Generación de contenido para juegos de mesa y RPG narrativo: creación de trasfondos, PNJ y descripciones ambientales mediante prompts estructurados y contexto largo.
- Base para experimentos de investigación sobre "abliteration" y seguridad en LLM: el modelo es un caso de estudio de eliminar capas de rechazo en un modelo de 27B de la familia Qwen, útil para evaluar sesgos y mitigaciones.
- Despliegue local en estaciones de trabajo con GPUs de consumo: gracias a las cuantizaciones IQ2/IQ3/Q4 y al formato GGUF, se puede ejecutar en un único equipo con 12–24 GB de VRAM mediante llama.cpp u Ollama para aplicaciones de escritura personal.
- Prototipado rápido de asistentes creativos multilingües (inglés y chino) sin infraestructura de servidor: útil para demos y pruebas con usuarios.

## Benchmarks y rendimiento
No se han publicado resultados de benchmarks en la información disponible.

## Requisitos de hardware
- VRAM estimada según cuantización (tamaños de archivo GGUF proporcionados): IQ1_S ~6,3 GB; IQ1_M ~6,9 GB; IQ2_XXS ~7,8 GB; IQ2_XS ~8,5 GB; IQ2_S ~8,8 GB; IQ2_M ~9,5 GB; Q2_K_S ~9,8 GB; Q2_K ~10,2 GB; IQ3_XXS ~10,8 GB; IQ3_XS ~11,7 GB; Q3_K_S ~12,2 GB; IQ3_S ~12,2 GB; IQ3_M ~12,7 GB; Q3_K_M ~13,4 GB; Q3_K_L ~14,1 GB; IQ4_XS ~14,8 GB; Q4_0 ~15,6 GB; Q4_K_S en adelante más altos.
- Cabe en GPUs de consumo con 16 GB de VRAM (RTX 4060 Ti 16 GB, RTX 4080) usando IQ3/IQ4; en 24 GB (RTX 3090, RTX 4090) caben también Q4_K_M y Q5_K_S con el contexto moderado.
- Para Q6_K o contextos muy largos se recomienda una A100 40 GB, H100, o combinar GPU + CPU mediante offloading.
- Opciones de despliegue: llama.cpp, Ollama, LM Studio, koboldcpp y otros clientes GGUF; también puede importarse con `transformers` si se dispone del repo completo.
- Latencia y throughput estimados: no disponibles (no se han publicado mediciones en la información suministrada).

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Rendimiento | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| mradermacher/Qwen3.5-27B-Deckard-PKD-Heretic-Uncensored-Thinking-i1-GGUF | 27B | no disponible | sin benchmarks publicados en la info | Apache 2.0 | GGUF en HF; 4.799 descargas |
| DavidAU/Qwen3.5-27B-Deckard-PKD-Heretic-Uncensored-Thinking | 27B | no disponible | sin benchmarks publicados en la info | Apache 2.0 | bfloat16/safetensors en HF |
| mradermacher/Qwen3.5-27B-Deckard-PKD-Heretic-Uncensored-Thinking-GGUF | 27B | no disponible | cuantizaciones estáticas equivalentes | Apache 2.0 | GGUF en HF |
| Qwen3.5-27B (base oficial) | 27B | no disponible | no disponible | Apache 2.0 (según información no contrastada aquí) | oficial en HF |

Alternativas comparables dentro del mismo tamaño: modelos de 27–32B en GGUF como los de la familia Qwen 3.5 sin afinado "uncensored" o destilaciones variantes. No se dispone de datos de benchmark en la información proporcionada para comparar rendimiento numérico.

## Limitaciones y advertencias
- Al ser una variante "uncensored/abliterated", puede producir contenido sensible o no apropiado en producción; requiere moderación y filtros externos.
- Riesgo de alucinación: no hay datos publicados de benchmarks ni evaluación de fidelidad; la generación creativa suele maximizar la coherencia narrativa sobre la precisión factual.
- Contexto máximo no confirmado; aplicaciones con ventanas muy largas deben validarse empíricamente.
- Multilingüe limitado a en y zh; soporte de español no declarado.
- Licencia Apache 2.0: en principio permite uso comercial con atribución, pero las cuantizaciones heredan el licenciamiento del modelo base; conviene revisar los términos del autor original (DavidAU) antes de usar en producción.
- Las cuantizaciones por debajo de Q3 (especialmente IQ1/IQ2) degradan calidad; el propio autor las etiqueta como "for the desperate" o "very low quality".
- El modelo base está etiquetado como fine tune y destilación PKD, sin detalles técnicos del entrenamiento; la reproducibilidad y robustez ante prompts adversarios no están verificadas.

## Enlaces
- Repositorio Hugging Face (GGUF): https://huggingface.co/mradermacher/Qwen3.5-27B-Deckard-PKD-Heretic-Uncensored-Thinking-i1-GGUF
- Página de descargas del autor: https://hf.tst.eu/model#Qwen3.5-27B-Deckard-PKD-Heretic-Uncensored-Thinking-i1-GGUF
- Cuantizaciones estáticas: https://huggingface.co/mradermacher/Qwen3.5-27B-Deckard-PKD-Heretic-Uncensored-Thinking-GGUF
- Modelo base: https://huggingface.co/DavidAU/Qwen3.5-27B-Deckard-PKD-Heretic-Uncensored-Thinking
- Guía de uso GGUF de TheBloke: https://huggingface.co/TheBloke/KafkaLM-70B-German-V0.1-GGUF
- Imatrix file: https://huggingface.co/mradermacher/Qwen3.5-27B-Deckard-PKD-Heretic-Uncensored-Thinking-i1-GGUF/resolve/main/Qwen3.5-27B-Deckard-PKD-Heretic-Uncensored-Thinking.imatrix.gguf
