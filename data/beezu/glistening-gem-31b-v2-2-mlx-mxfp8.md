# beezu/Glistening-Gem-31B-v2.2-mlx-mxfp8

## Resumen

Glistening-Gem-31B-v2.2 es un modelo de lenguaje de 30.697.345.280 parámetros (aproximadamente 31B) obtenido mediante un *merge* de pesos con mergekit, no mediante entrenamiento desde cero. Lo desarrolla el usuario sophosympatheia (la versión aquí descrita es una conversión a formato MLX realizada por el usuario beezu). El modelo parte de google/gemma-4-31B-it como base y combina ingredientes orientados a la creatividad y la escritura: Artemis-31B-v1.2 y Artemis-31B-v1p (TheDrummer), G4-MeroMero-v2-31B y G4-LuneLight-31B (zerofata) y gemma-4-Ortenzya-The-Creative-Wordsmith-31B-it-uncensored-heretic (llmfan46).

El problema que resuelve es concreto: ofrecer una variante de Gemma 4 de 31B con mayor creatividad y coherencia narrativa que el modelo base, a costa de sacrificar el modo de razonamiento (thinking). Según el autor, el thinking de Gemma 4 no funciona bien con este merge, porque los ingredientes que maximizan la creatividad degradan la coherencia del razonamiento. La ficha que nos ocupa es además una cuantización en 8 bits en formato MLX (mxfp8), pensada para ejecución en Apple Silicon.

Es relevante para quien quiera desplegar un modelo de escritura creativa de 31B en un Mac con memoria unificada, ya que el repo ocupa 31,7 GB y usa la librería mlx-lm (versión 0.32.2 para la conversión). La licencia declarada es Apache 2.0 y el único idioma soportado es el inglés.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer (derivada de google/gemma-4-31B-it, sin cambios estructurales por el merge) |
| Parametros totales | 30.697.345.280 (aprox. 31B) |
| Parametros activos | no disponible (no es MoE según la informacion disponible) |
| Longitud de contexto | no disponible |
| Tipos de cuantizacion | 8 bits (mxfp8) en esta version; el modelo base se distribuye en bf16 |
| Idiomas soportados | en (ingles) |
| Licencia | apache-2.0 |
| Formato de pesos | safetensors en formato MLX (libreria mlx-lm) |

## Arquitectura y entrenamiento

El modelo es un transformer derivado de Gemma 4 de 31B, con la misma arquitectura que google/gemma-4-31B-it. No hay entrenamiento adicional: se trata de un merge de pesos con mergekit, lo que significa que los parámetros se combinan matemáticamente a partir de varios modelos donantes sin pasar por un ciclo de preentrenamiento ni de ajuste fino supervisado. Los ingredientes son Artemis-31B-v1.2 y Artemis-31B-v1p (este último una build experimental de TheDrummer nunca publicada en el Hub, reconstruida desquantizando la GGUF de BeaverAI a bf16), G4-MeroMero-v2-31B, G4-LuneLight-31B y gemma-4-Ortenzya-The-Creative-Wordsmith-31B-it-uncensored-heretic.

No se documentan en la información disponible el número de tokens de entrenamiento, la composición del dataset ni si hubo RLHF o DPO, porque al ser un merge esos datos corresponden a los modelos originales y no se detallan. La innovación técnica destacable es la propia receta de merge, orientada a maximizar creatividad y coherencia narrativa, y la conversión a MLX con cuantización mxfp8 para Apple Silicon. El autor advierte que el modo thinking de Gemma 4 no se lleva bien con este merge.

## Capacidades

- Generación de texto en inglés con énfasis en escritura creativa, narrativa y prosa de ficción.
- Conversación multi-turno (pipeline text-generation, etiqueta conversational).
- Estilo y voz ajustables mediante prompting, gracias a la mezcla de ingredientes creativos.
- No se documenta soporte de tool calling ni function calling en la información disponible.
- No se documenta soporte de agentes ni de razonamiento multi-paso; de hecho, el autor desaconseja el modo thinking.
- Capacidades multilingües limitadas al inglés (idioma declarado: en).
- No se documenta visión, audio ni otras modalidades en la información disponible.
- El modelo lleva la etiqueta not-for-all-audiences, lo que sugiere contenido sin filtros; el autor recomienda ajustar samplers (subir Min-P) para estabilizar la salida.

## Casos de uso

- Escritura de ficción y narrativa larga: el merge está optimizado para creatividad y coherencia, por lo que encaja en la generación de relatos, capítulos y diálogos con voz consistente a lo largo de varios turnos.
- Generación de personajes y roleplay: la mezcla de ingredientes creativos y la etiqueta not-for-all-audiences lo hacen adecuado para personajes con personalidad marcada en entornos controlados y con moderación propia.
- Redacción publicitaria y copy creativo: para producir variantes de eslóganes, textos de campaña y borradores de marketing en inglés que luego un humano pule.
- Ideación y brainstorming: generar listas de ideas, tramas alternativas o enfoques narrativos donde la diversidad de la mezcla aporta valor frente a un modelo base más plano.
- Asistencia a guionistas y escritores en local: al estar en formato MLX y ocupar 31,7 GB, se puede ejecutar en un Mac con memoria unificada suficiente, sin depender de la nube, para sesiones de escritura privadas.
- Prototipado de experiencias conversacionales creativas: chatbots de entretenimiento, generadores de historias interactivas o demos de escritura asistida donde el tono importa más que la precisión factual.
- Reescritura y adaptación de estilo: transformar un texto existente a un registro más literario o a una voz concreta, aprovechando la sensibilidad estilística del merge.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible.

## Requisitos de hardware

- VRAM/memoria estimada: el repo pesa 31,7 GB en mxfp8 (8 bits), por lo que la inferencia requiere al menos unos 32 GB de memoria para los pesos, más overhead de contexto y KV cache.
- GPU recomendadas: al ser formato MLX, está pensado para Apple Silicon (series M1/M2/M3/M4 con memoria unificada de 32 GB o más, idealmente 48-64 GB para contexto amplio). No es ejecutable directamente en CUDA sin reconvertir.
- ¿Cabe en GPU de consumo? En el ecosistema Apple, sí en equipos con 32 GB o más de memoria unificada; en GPUs NVIDIA de consumo (24 GB) no cabe en 8 bits sin cuantización adicional.
- Opciones de despliegue: mlx-lm (librería nativa del repo), y en general el ecosistema MLX de Apple. Para CUDA habría que usar la versión bf16 original o convertir a GGUF.
- Latencia y throughput: no disponible en la información proporcionada.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Enfoque | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| Glistening-Gem-31B-v2.2 (este, MLX mxfp8) | ~31B | no disponible | Merge creativo sobre Gemma 4 | apache-2.0 | Hugging Face (MLX) |
| google/gemma-4-31B-it (base) | ~31B | no disponible | Modelo instructivo generalista con thinking | licencia Gemma (no disponible el detalle) | Hugging Face |
| sophosympatheia/Glistening-Gem-31B-v2.2 (original) | ~31B | no disponible | Merge creativo en bf16 | apache-2.0 | Hugging Face |
| TheDrummer/Artemis-31B-v1.2 (ingrediente) | ~31B | no disponible | Modelo creativo/roleplay | no disponible | Hugging Face |

La comparación se limita a modelos del mismo tamaño y familia porque no se dispone de datos de rendimiento que permitan contrastar benchmarks. La diferencia clave frente al base es el sesgo hacia creatividad y la renuncia al thinking; frente al original, esta versión solo cambia el formato (MLX mxfp8) y el peso del repo.

## Limitaciones y advertencias

- El modo thinking de Gemma 4 no funciona bien con este modelo; el autor recomienda no usarlo.
- Riesgo de artefactos en la generación; el autor sugiere subir Min-P y usar ajustes de sampler conservadores como punto de partida.
- Solo inglés; no hay soporte multilingüe declarado.
- Etiqueta not-for-all-audiences: puede producir contenido sensible o sin filtros; requiere moderación en producción.
- Al ser un merge sin entrenamiento adicional, no hay garantías de alineación ni de precisión factual; el riesgo de alucinación es el propio de un modelo creativo.
- Licencia Apache 2.0 declarada, pero conviene verificar las licencias de los modelos donantes (Gemma 4 tiene su propia licencia) antes de un uso comercial.
- Solo 21 descargas y 0 likes en el momento de la consulta: poca validación comunitaria.
- El formato MLX limita el despliegue a Apple Silicon; para otros entornos hay que reconvertir.
- Longitud de contexto no documentada; no asumir ventanas largas sin verificar.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/beezu/Glistening-Gem-31B-v2.2-mlx-mxfp8
- Modelo base del merge: https://huggingface.co/sophosympatheia/Glistening-Gem-31B-v2.2
- Modelo base original: https://huggingface.co/google/gemma-4-31B-it
- Ingrediente Artemis-31B-v1.2: https://huggingface.co/TheDrummer/Artemis-31B-v1.2
- Ingrediente Artemis-31B-v1p (GGUF): https://huggingface.co/BeaverAI/Artemis-31B-v1p-GGUF
- Ingrediente G4-MeroMero-v2-31B: https://huggingface.co/zerofata/G4-MeroMero-v2-31B
- Ingrediente G4-LuneLight-31B: https://huggingface.co/zerofata/G4-LuneLight-31B
- Ingrediente Ortenzya The Creative Wordsmith: https://huggingface.co/llmfan46/gemma-4-Ortenzya-The-Creative-Wordsmith-31B-it-uncensored-heretic
- Paper de referencia citado en las etiquetas (arXiv 2406.11617): https://arxiv.org/abs/2406.11617
