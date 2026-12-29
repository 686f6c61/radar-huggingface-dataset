# alphawolfdev/Sundance-26B-A4B-it-qat-DPO-GGUF

## Resumen

Sundance-26B-A4B-it-qat-DPO es un ajuste (fine-tune) de tipo DPO sobre la variante cuantizada QAT q4_0 de Gemma 4 de 26B con arquitectura MoE (A4B significa 4.000 millones de parámetros activos), publicada por el usuario de Hugging Face `alphawolfdev`. El modelo está especializado en escritura creativa y roleplay de personajes, con una afinidad marcada por escenarios de frontera del siglo XIX, y cubre inglés y español.

Su relevancia reside en combinar una base de razonamiento moderno (la familia Gemma 4) con tres conjuntos de datos literarios propios: 4.000 muestras de narrativa fronteriza bilingüe, 4.000 del *Irish Penny Journal* y 4.000 de literatura para adultos. El resultado es un modelo con voz de época, menos rechazos que la versión instruct estándar y capacidad de chain of thought (CoT) para planificar tramas y motivaciones.

Los GGUFs publicados rondan los 14,4-15,4 GB en cuantización Q4_0, lo que permite ejecutarlo en GPUs de 16 GB con `--n-cpu-moe` para descargar parcialmente capas MoE a CPU. La información sobre arquitectura interna, contexto y licencia no se detalla en la model card más allá de la referencia a la base.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer MoE (familia Gemma 4, heredada de la base `gemma-4-26B-A4B-it-qat`) |
| Parametros totales | 25.233.142.046 (~25,2B) |
| Parametros activos | ~4B (designación A4B) |
| Longitud de contexto | no disponible |
| Tipos de cuantizacion | GGUF Q4_0 (~14,4 GB) y Q4_0-Q8_0 (~15,4 GB); base entrenada en QAT q4_0 |
| Idiomas soportados | Inglés (en), español (es) |
| Licencia | no disponible |
| Formato de pesos | GGUF (los pesos completos se publican en un repo separado, formato no especificado) |

## Arquitectura y entrenamiento

La arquitectura no se describe en detalle en la model card. Por la denominación y el modelo base, se trata de una arquitectura Mixture of Experts (MoE) de la familia Gemma 4: 25,2B de parámetros totales con aproximadamente 4B activos por token. El modelo parte de una variante base cuantizada mediante Quantization-Aware Training (QAT) en Q4_0 y posteriormente descensurada ("uncensored-heretic-v2"), lo que sugiere un ajuste para reducir rechazos antes del DPO final.

El entrenamiento posterior combina tres datasets de 4.000 muestras cada uno: Timberline (narrativa fronteriza bilingüe de libros del siglo XIX en inglés y español), Penny (prosa y folklore del *Irish Penny Journal*) y Nifty (literatura para adultos bilingüe). No se especifican hiperparámetros, número de tokens totales ni metodología exacta de DPO. Como innovación práctica, la model card destaca la conservación de la capacidad de chain of thought (la mención a la habilidad de planificar motivaciones y mantener consistencia antes de responder) y recomienda desactivar DRY sampling cuando el CoT está activo para no penalizar la reutilización de frases entre el razonamiento y la respuesta final.

## Capacidades

- Generación de texto narrativo y escritura creativa en inglés y español, con especial soltura en prosa y diálogo de época (siglo XIX, frontera, Victoriano).
- Roleplay de personajes multi-turno con voz consistente, gestión de rasgos, registros y diálogos característicos.
- Chain of thought retenido: el modelo planifica motivaciones, escenas y consistencia antes de redactar la respuesta.
- Temas maduros y conflicto explícito sin rechazos rígidos (orientado a jurisdicción creativa de adultos).
- Producción de formatos de época: cartas, entradas de diario, descripciones ambientales, diálogos.
- Adaptación a otros géneros narrativos más allá de la frontera: misterio, gótico, aventura, romance y ficción especulativa o contemporánea.
- Soporte conversacional multi-turno (etiqueta `conversational` en el Hub).
- No se documentan capacidades de tool calling, visión ni audio en la información disponible.

## Casos de uso

- Roleplay narrativo de frontera del siglo XIX: el modelo mantiene personajes con voz de época a lo largo de conversaciones multi-turno; la base MoE con 4B activos y el CoT retenido permiten consistencia en registros y motivaciones durante sesiones largas.
- Escritura de ficción histórica bilingüe: útil para generar borradores de capítulos, descripciones de paisajes y diálogos verosímiles en inglés o español, con cambios de idioma naturales dentro de una misma escena.
- Simulaciones de mesa (juegos de rol de lápiz y papel): el modelo actúa como narrador y árbitro de escenas con voz consistente, produciendo diálogo de PNJ y descripciones inmersivas en formato de diario o carta.
- Generación de contenido para proyectos de audiolibro o podcast narrativo: produce textos largos con cadencia pausada y giros de época que luego se pasan a TTS.
- Diseño de juegos narrativos y aventuras conversacionales: el modelo puede encarnar NPCs y generar variantes de diálogo según la rama argumental, gracias a su CoT que planifica antes de responder.
- Creación literaria para adultos y proyectos editoriales independientes: con ajuste DPO-SFW y entrenamiento con material maduro, evita rechazos innecesarios en tramas oscuras o explícitas manteniendo coherencia narrativa.
- Prototipado de personajes bilingües: útil para escritores y guionistas que necesitan rápidamente borradores con voz diferenciada antes de una revisión humana.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible.

## Requisitos de hardware

- VRAM estimada para inferencia: el GGUF Q4_0 (~14,4 GB) y el Q4_0-Q8_0 (~15,4 GB) caben ajustadamente en GPUs de 16 GB. La model card recomienda añadir `--n-cpu-moe 3` o `4` en `llama-server` / `llama.cpp` para liberar ~1,2-1,6 GB de VRAM y dar margen a contextos largos y multi-turno, con "casi ninguna pérdida de velocidad".
- GPU recomendadas: RTX 4080/4090, RTX 5080 y GPUs de 16 GB o superiores. En GPUs de 24 GB o más (A10, L4, A100, H100) se puede cargar completo sin descargar capas MoE a CPU.
- Cabe en GPU consumer: sí, en modelos de 16 GB o más. Con menos VRAM (12 GB, por ejemplo) habría que descargar más expertos a CPU y el rendimiento caería apreciablemente.
- Opciones de despliegue: `llama.cpp` / `llama-server` (probado y recomendado por el autor); otros runners con soporte GGUF y MoE (por ejemplo, Ollama o text-generation-webui) pueden ejecutarlo con la misma estrategia de offload; vLLM requeriría pesos no-GGUF (repo full model aparte).
- Latencia y throughput estimados: no disponible; el autor solo indica "casi ninguna pérdida de velocidad" al descargar 3-4 expertos MoE a CPU en GPUs de 16 GB.

## Comparativa con modelos similares

No se dispone de más datos sobre los modelos comparables que la referencia al modelo base y a sus hermanos del propio autor, por lo que los datos cuantitativos no están disponibles.

| Modelo | Parametros | Contexto | Especialidad | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| Sundance-26B-A4B-it-qat-DPO-GGUF (este) | 25,2B (4B activos) | no disponible | Escritura creativa y roleplay siglo XIX, en/es | no disponible | GGUF en HF, 6.869 descargas |
| gemma-4-26B-A4B-it-qat-q4_0-unquantized-uncensored-heretic-v2 (base) | 25,2B (4B activos) | no disponible | Base sin ajuste DPO literario | no disponible | Hugging Face |
| Sundance-26B-A4B-it-qat-DPO-DPO (full model) | 25,2B (4B activos) | no disponible | Mismo modelo sin cuantizar GGUF | no disponible | Hugging Face |
| Sundance-26B-A4B-it-qat-DPO-Q4_0 (GGUF hermano) | 25,2B (4B activos) | no disponible | Idéntico a este pero sin la variante Q4_0-Q8_0 | no disponible | Hugging Face |

## Limitaciones y advertencias

- Modelo destinado a audiencia adulta (18+): la model card indica explícitamente que fue entrenado con literatura adulta y fuentes sin censura; la etiqueta del Hub es `not-for-all-audiences`. No es apto para producción orientada a menores ni para contextos donde el contenido sensible sea rechazable.
- Licencia no declarada en el Hub: sin licencia explícita no se puede asumir permiso de uso comercial. El usuario debe contactar al autor o adoptar la licencia del modelo base Gemma 4.
- Riesgo de alucinación inherente a modelos de lenguaje. En narrativa histórica, puede inventar personajes, fechas o detalles de época; la verificación editorial humana es imprescindible.
- Sesgos: el entrenamiento se apoya en literatura del siglo XIX (frontera americana e *Irish Penny Journal*) y puede reproducir estereotipos, lenguajes y actitudes de época; conviene revisar los textos generados antes de publicarlos.
- Ventana de contexto no documentada: los ajustes recomendados para conversaciones multi-turno y CoT implican un coste de VRAM adicional que no se cuantifica en la model card.
- El CoT retenido escribe etiquetas think en la salida (según la model card); las integraciones cliente deben filtrarlas antes de mostrar el texto al usuario.
- Con DRY sampling activo y CoT habilitado la calidad puede degradarse (la propia model card lo advierte); hay que ajustar parámetros de muestreo con cuidado.
- Cobertura lingüística limitada a inglés y español; fuera de esos idiomas la calidad cae y no hay garantiza.
- Contenido generado sobre temática madura: en cualquier despliegue en producción se debe aplicar filtrado de salida o marcar contextos de uso.

## Enlaces

- Hugging Face (este repo): https://huggingface.co/alphawolfdev/Sundance-26B-A4B-it-qat-DPO-GGUF
- Modelo base: https://huggingface.co/alphawolfdev/gemma-4-26B-A4B-it-qat-q4_0-unquantized-uncensored-heretic-v2
- Full model: https://huggingface.co/alphawolfdev/Sundance-26B-A4B-it-qat-DPO-DPO
- GGUF compacto: https://huggingface.co/alphawolfdev/Sundance-26B-A4B-it-qat-DPO-DPO-DPO-GGUF
- Dataset Timberline: https://huggingface.co/datasets/alphawolfdev/Timberline-Bilingual-Western-Frontier-Narrative-Dataset
- Dataset Penny (Irish Penny Journal): https://huggingface.co/datasets/alphawolfdev/The-Irish-Penny-Journal
- Dataset DPO-SFW: https://huggingface.co/datasets/alphawolfdev/Sundance-26B-DPO-SFW
