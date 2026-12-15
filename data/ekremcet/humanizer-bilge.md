# ekremcet/humanizer-bilge

## Resumen

Humanizer Bilge (`ekremcet/humanizer-bilge`) es un modelo de lenguaje de 9.031 millones de parámetros especializado en la edición de texto en turco para eliminar marcas estilísticas típicas de texto generado por IA. Está desarrollado por el usuario de Hugging Face `ekremcet` como un fine-tune independiente de la comunidad sobre el modelo base turco `BILGEM-AI/Bilge-9B-base` de TÜBİTAK BİLGEM, y no constituye una publicación oficial de dicha institución. Su arquitectura subyacente es `Qwen3ForCausalLM`, un transformer causal denso con 9.03B parámetros.

El modelo resuelve un problema concreto: reescribir texto en turco que presenta patrones artificiales (formato markdown excesivo, emojis, guiones largos, transiciones cliché, listas rígidas) para convertirlo en prosa natural, preservando cifras, fechas, nombres propios y significado. El entrenamiento combina SFT con currículo de back-translation sobre texto humano turco anterior a 2022, DPO multiobjetivo e interpolación de pesos WARP (`0.75 DPO + 0.25 R2→R3 SFT`). Es relevante ahora porque los detectores de texto generado por IA se han vuelto comunes y este modelo reporta una reducción de la tasa de detección de BERTurk del 100% al 32% en ensayos markdown largos no vistos, mientras mantiene un 97.7% de retención numérica.

El contexto máximo, los tipos de cuantización publicados y los idiomas adicionales al turco no están documentados en la información disponible.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer causal denso (`Qwen3ForCausalLM`) |
| Parametros totales | 9.031.693.312 (9.03B) |
| Parametros activos | No aplica (modelo denso) |
| Longitud de contexto | No disponible |
| Tipos de cuantizacion | No disponible (pesos publicados en BF16) |
| Idiomas soportados | Turco (`tr`) |
| Licencia | `bilge-community-1.0` (etiquetada como `other` en el Hub) |
| Formato de pesos | `safetensors` (repo de 18.1 GB) |

## Arquitectura y entrenamiento

El modelo parte de `BILGEM-AI/Bilge-9B-base`, una arquitectura Qwen3 densa de 9.03B parámetros orientada al turco, y se afina en tres fases según la model card: SFT con currículo de back-translation sobre texto humano turco anterior a 2022, DPO multiobjetivo para alinear preferencias de estilo, e interpolación en el espacio de pesos mediante WARP, combinando `0.75` de los pesos DPO con `0.25` de los pesos del SFT R2→R3. El objetivo de la interpolación es preservar capacidad mientras se mantiene el estilo humanizado.

El autor indica que el modelo se distribuye con una plantilla de chat ChatML verificada y un `generation_config.json` con `repetition_penalty=1.0`, para evitar la deriva de parada EOS causada por penalizar el token `<|im_end|>` cuando la penalización supera 1.0. La model card advierte de que el modelo base requiere `transformers>=5.0`. No se documentan datos como número de tokens de entrenamiento, composición exacta del dataset ni detalles de RLHF más allá del DPO mencionado.

## Capacidades

- Generación de texto en turco y reescritura editorial con preservación de información.
- Eliminación de marcas estilísticas de IA: formato markdown excesivo, emojis, guiones largos, encabezados artificiales y transiciones cliché.
- Preservación de cifras, fechas y nombres propios, con tasas reportadas del 97.7% en texto Trendyol LLM no visto, 96.1% en AI Dev retenido y 87.4% en ensayos markdown largos.
- Preservación semántica alta: similitud E5 reportada de 0.966–0.988 y 0.920–0.958 con `Bilge-embedding-1B`.
- Conversación multi-turno mediante plantilla ChatML con rol de sistema.
- Reducción de falsos positivos en texto humano real: 0.0% de tasa de detección BERTurk y Lexical en texto humano turco.
- Evasión de detectores de IA: reduce la tasa de detección BERTurk del 100% al 32% en ensayos markdown largos no vistos.
- No dispone de vision, audio, tool calling ni modo de razonamiento extendido documentados.

## Casos de uso

- Reescritura de correos corporativos: el modelo convierte borradores generados por IA con formato rígido en correos naturales manteniendo fechas, importes y nombres, como se muestra en el ejemplo de la model card con un correo sobre lanzamiento Q3 y presupuesto de 120.000 TL.
- Limpieza de mensajes de mensajería: elimina emojis, guiones largos y aperturas cliché en mensajes informales, útil para equipos que redactan comunicaciones con asistencia de IA y necesitan tono humano.
- Publicación de contenido editorial: reduce la detección por parte de detectores BERTurk en ensayos markdown largos, adecuado para blogs y newsletters en turco que requieren estilo natural.
- Normalización de textos de marketing: preserva cifras y nombres de producto en textos comerciales generados automáticamente; la model card reporta 0.0% de fuga de markdown y emojis en texto Trendyol LLM.
- Postprocesado de salidas de otros LLM en pipelines turcos: se integra como etapa final tras un generador, aplicando la plantilla ChatML con un prompt de sistema que instruye a reescribir sin añadir información.
- Revisión de documentación interna: reescribe manuales y guías generadas con IA manteniendo fechas, números de versión y referencias técnicas, con retención numérica reportada del 96.1% en AI Dev.
- Evaluación de robustez de detectores: sirve como referencia para medir la tasa de falsos positivos de detectores de IA en turco, dado que reporta 0.0% de detección sobre texto humano real.

## Benchmarks y rendimiento

Los datos disponibles son métricas internas del autor sobre conjuntos propios, no benchmarks estándar (MMLU, HumanEval, GSM8K). Se presentan tal como aparecen en la model card.

| Metrica | humanizer-bilge | humanizer-tr-8b | Notas |
|---|---|---|---|
| Tasa de deteccion BERTurk en ensayos markdown largos no vistos | 32% (desde 100%) | 42% | 10 puntos mejor |
| Tasa de deteccion Lexical en ensayos markdown largos no vistos | 45% (desde 87%) | 55% | 10 puntos mejor |
| Fuga de markdown/emoji | 1.7% (0.0% en Trendyol y Dev) | No disponible | |
| Retencion numerica en texto Trendyol LLM no visto | 97.7% | No disponible | 0.0% fuga markdown/emoji |
| Retencion numerica en AI Dev retenido | 96.1% | No disponible | |
| Retencion numerica en ensayos markdown largos | 87.4% | No disponible | |
| Similitud semantica E5 | 0.966–0.988 | No disponible | 0.920–0.958 con Bilge-embedding-1B |
| Tasa de deteccion BERTurk en texto humano real | 0.0% | No disponible | 0.988 similitud E5 |

## Requisitos de hardware

- VRAM estimada para inferencia en BF16: aproximadamente 18 GB de pesos más overhead de activaciones y KV cache, por encima de 20 GB en la práctica.
- VRAM estimada en cuantización de 8 bits: alrededor de 9–10 GB; en 4 bits, alrededor de 5–6 GB. No se publican versiones cuantizadas oficiales en el repositorio.
- GPU recomendadas para BF16: A100 40GB, H100, L40S o RTX 4090 (24 GB) para inferencia con margen ajustado.
- En GPU de consumo: cabe en RTX 4090 en BF16 con contexto moderado; en RTX 3090/4080 (16 GB) requiere cuantización.
- Opciones de despliegue: `transformers>=5.0` con `device_map="auto"`, text-generation-inference (el Hub marca `text-generation-inference` y `endpoints_compatible`). No se documentan recetas para llama.cpp, Ollama ni vLLM.
- Latencia y throughput: no disponibles.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Enfoque | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| ekremcet/humanizer-bilge | 9.03B | No disponible | Humanizador turco sobre Bilge-9B | bilge-community-1.0 | Hugging Face, 0 descargas, 0 likes |
| ekremcet/humanizer-tr-8b | No disponible | No disponible | Humanizador turco sobre Gemma 4 8B | No disponible | Hugging Face |
| ekremcet/humanizer-tr | No disponible | No disponible | Humanizador turco ligero para navegador | No disponible | Hugging Face |
| BILGEM-AI/Bilge-9B-base | 9.03B | No disponible | Modelo base turco Qwen3 | No disponible | Hugging Face |

La comparativa se limita a los modelos citados en la model card; no se dispone de datos de benchmarks públicos frente a otros humanizadores turcos.

## Limitaciones y advertencias

- Modelo especializado exclusivamente en turco; no se documenta soporte para otros idiomas.
- La finalidad declarada es evadir detectores de texto generado por IA, lo que puede entrar en conflicto con políticas de uso de plataformas, editoriales o instituciones educativas y con normativa de transparencia sobre contenido sintético.
- Licencia `bilge-community-1.0` con restricciones no detalladas en la información disponible; es necesario revisar el archivo `LICENSE` antes de uso comercial.
- Fine-tune independiente de la comunidad, no oficial de TÜBİTAK BİLGEM; no hay garantía de soporte ni de mantenimiento.
- Repositorio con 0 descargas y 0 likes en el momento de la consulta: no hay validación externa ni reportes de terceros.
- Riesgo de alucinación y de alteración semántica en textos muy largos: la retención numérica baja al 87.4% en ensayos markdown largos, frente al 97.7% en textos Trendyol.
- Requiere `transformers>=5.0`; con versiones anteriores el modelo base puede no cargar correctamente.
- El uso de `repetition_penalty` distinto de 1.0 degrada la parada EOS y puede generar salidas truncadas o repetitivas.
- No se documentan sesgos específicos, pero al estar entrenado solo con texto turco anterior a 2022 puede reflejar sesgos de ese corpus y quedar desactualizado en vocabulario y referencias recientes.
- No se dispone de información sobre longitud de contexto máxima, por lo que textos muy largos pueden requerir troceado.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/ekremcet/humanizer-bilge
- Modelo base: https://huggingface.co/BILGEM-AI/Bilge-9B-base
- Hermano Gemma 4 8B: https://huggingface.co/ekremcet/humanizer-tr-8b
- Modelo ligero para navegador: https://huggingface.co/ekremcet/humanizer-tr
- Licencia: archivo `LICENSE` dentro del repositorio del modelo
- No se han encontrado papers, blogs, repositorios adicionales ni demos en la información disponible.
