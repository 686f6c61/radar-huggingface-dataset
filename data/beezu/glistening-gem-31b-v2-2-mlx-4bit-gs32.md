# beezu/Glistening-Gem-31B-v2.2-mlx-4bit-gs32

## Resumen

Glistening-Gem-31B-v2.2 es un modelo de lenguaje de 31 000 millones de parámetros obtenido mediante fusión (merge) de modelos, desarrollado por sophosympatheia sobre la base de google/gemma-4-31B-it. La versión aquí descrita es una conversión a formato MLX cuantizada a 4 bits con tamaño de grupo 32, publicada por el usuario beezu para su ejecución eficiente en hardware Apple Silicon. El modelo está orientado a generación de texto creativo y conversación, no a tareas de razonamiento analítico.

La ficha corresponde a un artefacto de cuantización, no al modelo original: el peso real es una mezcla de cinco ingredientes (Artemis-31B-v1.2, Artemis-31B-v1p, G4-MeroMero-v2-31B, G4-LuneLight-31B y gemma-4-Ortenzya-The-Creative-Wordsmith-31B-it-uncensored-heretic) combinados con mergekit. El resultado busca mejorar la creatividad y la coherencia respecto a versiones anteriores de la saga Glistening Gem. Su relevancia actual es limitada: se trata de un modelo de nicho, con 25 descargas y 1 like, pensado para experimentación creativa local en Mac.

La licencia declarada es Apache 2.0, aunque el modelo hereda restricciones de sus ingredientes (algunos marcados como uncensored o not-for-all-audiences), lo que conviene verificar antes de cualquier uso comercial. Solo se declara soporte de inglés.

## Especificaciones técnicas

| Parámetro | Valor |
|---|---|
| Arquitectura | Transformer decoder-only (familia Gemma 4, según modelo base google/gemma-4-31B-it); detalles exactos no disponibles |
| Parámetros totales | 30 697 345 280 (~30,7 B) |
| Parámetros activos | no disponible (no se indica que sea MoE) |
| Longitud de contexto | no disponible |
| Tipos de cuantización | 4 bits con group size 32 (MLX) |
| Idiomas soportados | en (inglés) |
| Licencia | apache-2.0 |
| Formato de pesos | safetensors en formato MLX (librería mlx-lm 0.32.2) |

## Arquitectura y entrenamiento

El modelo es una fusión de pesos (weight merge) realizada con mergekit sobre la base google/gemma-4-31B-it. No hay entrenamiento adicional documentado: la model card describe únicamente la composición del merge y menciona que uno de los ingredientes (Artemis-31B-v1p) nunca se publicó en el Hub y tuvo que recuperarse dequantizando la cuantización GGUF de BeaverAI a bf16 para poder participar en la mezcla. No se especifican número de tokens de entrenamiento, composición del dataset ni etapas de RLHF/DPO, ya que el proceso es de merging y no de preentrenamiento o ajuste fino supervisado.

La versión de esta ficha aplica una cuantización MLX de 4 bits con group size 32 mediante mlx-lm 0.32.2. El autor de la cuantización no documenta calibración ni evaluación de degradación por cuantización. La model card original advierte que el modo de razonamiento (thinking) de Gemma 4 no funciona bien en este modelo, porque los ingredientes del merge priorizan creatividad y ello degrada la coherencia del razonamiento; recomienda no usarlo. También sugiere subir Min-P si aparecen artefactos en la generación.

## Capacidades

- Generación de texto y conversación multi-turno en inglés.
- Escritura creativa: relatos, prosa, diálogo y estilo narrativo, que es el objetivo declarado del merge.
- Roleplay y personajes, dado el perfil de los modelos ingredientes (varios de ellos orientados a creatividad y contenido sin censura).
- No se documenta soporte de tool calling ni function calling.
- No se documenta soporte de agentes ni razonamiento multi-paso.
- Capacidades multilingües: solo inglés declarado.
- Modo thinking: existe en la arquitectura base, pero el autor recomienda explícitamente no usarlo.
- Sin capacidades de visión ni audio documentadas.

## Casos de uso

- Escritura creativa asistida: generación de relatos, capítulos y borradores literarios en inglés, aprovechando el sesgo creativo del merge para producir prosa variada y con voz propia.
- Roleplay y ficción interactiva: conversaciones de personaje con contexto narrativo, donde el modelo destaca por coherencia estilística más que por precisión factual.
- Generación de diálogos para guiones o videojuegos: producción de líneas de personaje y variantes de diálogo en inglés para prototipado rápido.
- Experimentación local en Apple Silicon: al estar en formato MLX 4 bits, permite probar un modelo de ~31 B en equipos Mac con memoria unificada suficiente, sin GPU dedicada.
- Investigación sobre merging de modelos: sirve como caso de estudio de cómo se comporta un merge de cinco ingredientes tras cuantización agresiva a 4 bits.
- Generación de texto de relleno y variaciones estilísticas: para tareas donde se busca diversidad expresiva y no exactitud, como descripciones de producto o textos de marketing en inglés.
- Base para ajuste fino creativo: punto de partida para LoRA o fine-tuning orientado a estilo, dado que la licencia Apache 2.0 lo permite (sujeto a revisión de ingredientes).

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la información disponible.

## Requisitos de hardware

- VRAM/memoria estimada: el repositorio ocupa 19,2 GB en 4 bits; se necesita al menos esa cantidad de memoria unificada o VRAM, más overhead de contexto, por lo que conviene disponer de 24 GB o más.
- GPU recomendadas: no hay datos específicos del autor; por tamaño, encaja en Apple Silicon con memoria unificada de 32 GB o superior (M2 Pro/Max, M3 Pro/Max, M4 Pro/Max). En GPU NVIDIA, una RTX 4090 (24 GB) o A100/H100 serían suficientes, pero el formato MLX está pensado para Apple Silicon y no para CUDA.
- ¿Cabe en GPU consumer? Sí, en GPUs con 24 GB o más, aunque el formato MLX limita su uso práctico a Mac.
- Opciones de despliegue: mlx-lm (librería declarada), con soporte de servidor local de mlx-lm; para otros backends habría que reconvertir el modelo.
- Latencia y throughput: no disponibles.

## Comparativa con modelos similares

| Modelo | Parámetros | Contexto | Licencia | Formato | Disponibilidad |
|---|---|---|---|---|---|
| Glistening-Gem-31B-v2.2 (MLX 4 bits, este) | ~30,7 B | no disponible | apache-2.0 | MLX safetensors 4 bits | Hugging Face (25 descargas) |
| sophosympatheia/Glistening-Gem-31B-v2.2 (original) | ~31 B | no disponible | apache-2.0 | safetensors bf16 | Hugging Face |
| google/gemma-4-31B-it (base) | ~31 B | no disponible | Gemma license | safetensors | Hugging Face |
| TheDrummer/Artemis-31B-v1.2 (ingrediente) | ~31 B | no disponible | no disponible | safetensors | Hugging Face |

No se dispone de datos de rendimiento comparativo entre estos modelos en la información proporcionada.

## Limitaciones y advertencias

- Modelo de nicho con muy poca tracción: 25 descargas y 1 like, sin validación comunitaria.
- El modo thinking no es fiable y el autor recomienda no usarlo; el merge prioriza creatividad sobre coherencia de razonamiento.
- Riesgo de artefactos en la generación; el autor sugiere subir Min-P para estabilizar.
- Solo inglés declarado; no hay soporte multilingüe documentado.
- No se documentan capacidades de tool calling, agentes ni matemáticas, por lo que no es adecuado para pipelines de producción que las requieran.
- Riesgo de alucinación elevado en tareas factuales, dado el perfil creativo del merge.
- La licencia Apache 2.0 declarada debe contrastarse con las licencias de los cinco ingredientes, varios de ellos marcados como uncensored o not-for-all-audiences; el uso comercial requiere revisión jurídica.
- El formato MLX limita el despliegue a ecosistema Apple; para CUDA habría que reconvertir.
- La cuantización a 4 bits con group size 32 puede degradar la calidad respecto al modelo original en bf16; no hay evaluación publicada del impacto.
- Fecha de creación del repositorio (2026-12-02) posterior a la fecha actual de referencia; conviene verificar la vigencia del artefacto.

## Enlaces

- Repositorio Hugging Face: https://huggingface.co/beezu/Glistening-Gem-31B-v2.2-mlx-4bit-gs32
- Modelo original: https://huggingface.co/sophosympatheia/Glistening-Gem-31B-v2.2
- Modelo base: https://huggingface.co/google/gemma-4-31B-it
- Ingrediente Artemis-31B-v1.2: https://huggingface.co/TheDrummer/Artemis-31B-v1.2
- Ingrediente Artemis-31B-v1p (GGUF): https://huggingface.co/BeaverAI/Artemis-31B-v1p-GGUF
- Ingrediente G4-MeroMero-v2-31B: https://huggingface.co/zerofata/G4-MeroMero-v2-31B
- Ingrediente G4-LuneLight-31B: https://huggingface.co/zerofata/G4-LuneLight-31B
- Ingrediente Ortenzya-The-Creative-Wordsmith: https://huggingface.co/llmfan46/gemma-4-Ortenzya-The-Creative-Wordsmith-31B-it-uncensored-heretic
- Paper de referencia (arxiv:2406.11617): https://arxiv.org/abs/2406.11617
