# mradermacher/VesperaRP-V1-12B-i1-GGUF

## Resumen

VesperaRP-V1-12B-i1-GGUF es una cuantización en formato GGUF del modelo VesperaRP-V1-12B, desarrollado por Exo AI y cuantizado por mradermacher. Se trata de un modelo de lenguaje de aproximadamente 11.900 millones de parámetros orientado a roleplay, narrativa y escritura creativa, con un enfoque explícito en conversación multi-turno y generación de ficción. La versión cuantizada emplea el método i1 (imatrix) de mradermacher, que produce cuantizaciones de mejor calidad que las estáticas para el mismo tamaño.

El modelo se presenta como "abliterated" y "uncensored", lo que implica que se han eliminado o reducido los mecanismos de rechazo del modelo base, además de incorporar un modo dual de razonamiento (etiquetas think) y capacidades bilingües centradas en inglés e indonesio. Está construido sobre una base etiquetada como gemma4, lo que sugiere una arquitectura derivada de la familia Gemma, aunque la model card no detalla la arquitectura interna ni la longitud de contexto.

La relevancia de esta ficha radica en que ofrece un abanico de cuantizaciones desde 3,1 GB hasta 9,9 GB, lo que permite desplegar un modelo de 12B en hardware de consumo. Su licencia Apache 2.0 facilita el uso comercial, aunque el contenido sin censura y orientado a roleplay exige precauciones en producción.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Derivada de gemma4 (según tags); detalles internos no disponibles |
| Parametros totales | 11.907.350.576 (~11,9B) |
| Parametros activos | No aplica (no es MoE) |
| Longitud de contexto | No disponible |
| Tipos de cuantizacion | GGUF i1 (imatrix): IQ1_S, IQ1_M, IQ2_XXS, IQ2_XS, IQ2_S, IQ2_M, Q2_K_S, Q2_K, IQ3_XXS, IQ3_XS, IQ3_S, Q3_K_S, IQ3_M, Q3_K_M, Q3_K_L, IQ4_XS, IQ4_NL, Q4_0, Q4_K_S, Q4_K_M, Q4_1, Q5_K_S, Q5_K_M, Q6_K |
| Idiomas soportados | Inglés (en), indonesio (id), multilingüe |
| Licencia | Apache 2.0 |
| Formato de pesos | GGUF (cuantizado); safetensors bf16 en el modelo base |

## Arquitectura y entrenamiento

La model card no proporciona detalles sobre la arquitectura interna del modelo base más allá de la etiqueta gemma4 y gemma4_unified, que apuntan a una familia transformer derivada de Gemma. Tampoco se especifica el número de tokens de entrenamiento ni la composición exacta del dataset. Sí se listan los conjuntos de datos utilizados en el ajuste fino, que incluyen corpus de roleplay (Gryphe/Sonnet3.5-Charcard-Roleplay, grimulkan/LimaRP-augmented), datos de instrucción sin rechazo (anthracite-org/kalo-opus-instruct-22k-no-refusal), narrativa y cadena de pensamiento (Dxniz/Novelist-CoT, taozi555/novel-rp), diálogo multi-personaje (agentlans/multi-character-dialogue), datos de razonamiento multilingüe (CohereLabs/tiny-aya-l2-thinker-multilingual-reasoning), roleplay en indonesio (xyraori/indonesia-roleplay-nsfw) y un corpus general de instrucción (mlabonne/FineTome-100k).

El modelo incorpora una técnica de "abliteration" para eliminar los rechazos, y un modo dual de pensamiento (dual-mode-thinking) que probablemente permite alternar entre respuestas directas y razonamiento explícito mediante etiquetas think. La cuantización i1 de mradermacher utiliza una matriz de importancia (imatrix) para ponderar la cuantización, lo que mejora la calidad frente a cuantizaciones estáticas del mismo tamaño. No se dispone de información sobre el proceso de alineación (RLHF/DPO) ni sobre innovaciones como decodificación especulativa.

## Capacidades

- Generación de texto creativo: narrativa, diálogo y descripciones para roleplay y ficción.
- Roleplay multi-turno: mantiene personajes y contexto conversacional.
- Escritura creativa: relatos, guiones y desarrollo de tramas.
- Modo dual de pensamiento: alternancia entre respuestas directas y razonamiento explícito (etiquetas think).
- Capacidades multilingües: inglés e indonesio como idiomas principales, con soporte multilingüe adicional.
- Conversación sin censura: el modelo ha sido abliterated, por lo que no aplica rechazos por defecto.
- No se documenta soporte de tool calling, function calling, agentes ni visión en la información disponible.

## Casos de uso

- Roleplay conversacional: el modelo puede mantener interacciones multi-turno con personajes consistentes, gracias a su ajuste sobre datasets de roleplay y diálogo multi-personaje.
- Generación de ficción serializada: adecuado para escribir capítulos de novelas o relatos con continuidad, apoyado por los datasets de narrativa y cadena de pensamiento.
- Asistente de escritura creativa: ayuda a desarrollar tramas, diálogos y descripciones en un entorno sin restricciones de contenido, útil para autores que exploran temas sensibles.
- Simulación de personajes para videojuegos o narrativa interactiva: su capacidad de mantener contexto y estilo lo hace apto para motores de diálogo en juegos de rol.
- Generación de contenido en indonesio: uno de los pocos modelos de 12B con ajuste específico en roleplay indonesio, útil para comunidades locales.
- Prototipado de chatbots de entretenimiento: despliegue en local con cuantizaciones Q4_K_M (7,5 GB) para pruebas de concepto en hardware de consumo.
- Investigación sobre modelos sin censura: útil para estudiar el comportamiento de modelos abliterated y sus implicaciones éticas.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la información disponible.

## Requisitos de hardware

- VRAM estimada para inferencia: desde ~3,1 GB (IQ1_S) hasta ~9,9 GB (Q6_K); la cuantización recomendada Q4_K_M ocupa 7,5 GB.
- GPU recomendadas: RTX 3060 12 GB, RTX 4070, RTX 4090 para cuantizaciones altas; A100 o H100 para el modelo base en bf16 (~24 GB).
- Cabe en GPU de consumo: sí, en tarjetas con 8-12 GB de VRAM usando cuantizaciones Q4 o inferiores; Q5_K_M (8,6 GB) requiere 10-12 GB.
- Opciones de despliegue: llama.cpp, Ollama, LM Studio, text-generation-webui; también es compatible con endpoints (tag endpoints_compatible).
- Latencia y throughput: no disponibles.

## Comparativa con modelos similares

| Modelo | Parámetros | Contexto | Licencia | Enfoque |
|---|---|---|---|---|
| VesperaRP-V1-12B-i1-GGUF | ~11,9B | No disponible | Apache 2.0 | Roleplay, sin censura, bilingüe |
| mradermacher/Qwen3-30B-A3B-abliterated-GGUF | 30B (MoE, 3B activos) | No disponible | No disponible | Sin censura, propósito general |
| Modelos de roleplay de 12B (p. ej., variantes de Gemma) | ~12B | Variable | Variable | Roleplay y narrativa |

No se dispone de datos de rendimiento comparativo para establecer una comparación cuantitativa.

## Limitaciones y advertencias

- Modelo abliterated y uncensored: puede generar contenido explícito, ofensivo o inapropiado; no es apto para entornos sin moderación.
- Riesgo de alucinación: como todo modelo generativo, puede inventar hechos, especialmente en contextos de ficción.
- Sesgos: los datasets de roleplay y narrativa pueden introducir sesgos de género, culturales y de representación.
- Limitaciones de idioma: el ajuste se centra en inglés e indonesio; el rendimiento en castellano no está garantizado.
- Longitud de contexto no documentada: no se puede asegurar el manejo de conversaciones muy largas.
- Licencia Apache 2.0 permite uso comercial, pero el contenido generado puede infringir políticas de plataformas o normativas.
- La cuantización i1 puede degradar la calidad en niveles muy bajos (IQ1, IQ2); se recomienda Q4_K_M o superior para producción.

## Enlaces

- Hugging Face: https://huggingface.co/mradermacher/VesperaRP-V1-12B-i1-GGUF
- Modelo base: https://huggingface.co/ExoAI0/VesperaRP-V1-12B
- Cuantizaciones estáticas: https://huggingface.co/mradermacher/VesperaRP-V1-12B-GGUF
- Página de descargas: https://hf.tst.eu/model#VesperaRP-V1-12B-i1-GGUF
- Repositorio de mradermacher: https://github.com/mradermacher
