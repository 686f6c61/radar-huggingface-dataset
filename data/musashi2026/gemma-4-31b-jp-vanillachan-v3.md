# musashi2026/Gemma-4-31B-JP-VanillaChan-v3

## Resumen

Gemma-4-31B-JP-VanillaChan-v3 es un ajuste fino (fine-tune) del modelo multimodal `google/gemma-4-31B-it` de Google, desarrollado por el usuario musashi2026. Se trata de una derivación orientada al japonés, concebida como un "lienzo en blanco" (素体, *sotai*) sobre el que el usuario puede aplicar personalidad, tono y estilo mediante system prompts o LoRA de personaje. El modelo no fija una personalidad concreta, sino que elimina los vicios de estilo del modelo base (roleplay forzado, exceso de exclamaciones, respuestas redundantes) y reduce el rechazo excesivo en contextos de ficción creativa y roleplay en japonés.

La intervención técnica principal es una poda de vocabulario que reduce el tokenizador de 262.144 a 140.768 tokens (aproximadamente un 46% menos), conservando japonés, inglés, código y símbolos básicos, con el objetivo de disminuir el consumo de memoria y la carga computacional de las capas de embeddings y de salida. Sobre esa base se aplica una reducción localizada y selectiva del rechazo (abliteration restringida a proyecciones de atención de capas intermedias y finales) y un reajuste posterior mediante LoRA de baja entropía, integrado finalmente en los pesos BF16.

El modelo tiene 30.620.571.500 parámetros totales (unos 30,05B según la model card), 60 capas, `hidden_size=5376` e `intermediate_size=21504`. Se distribuye en BF16 safetensors (unos 61,24 GB en 13 fragmentos) bajo licencia Apache 2.0, con idiomas declarados japonés e inglés. Existe una versión GGUF cuantizada en un repositorio aparte para GPU de 16 GB y 12 GB.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | `Gemma4ForConditionalGeneration` (transformer multimodal; en este ajuste solo se valida el uso de texto) |
| Parametros totales | 30.620.571.500 (≈30,05B según model card) |
| Parametros activos | no disponible (no es MoE) |
| Longitud de contexto | no disponible |
| Tipos de cuantizacion | BF16 en este repositorio; GGUF en el repositorio hermano `musashi2026/Gemma-4-31B-JP-VanillaChan-v3-GGUF` (orientado a GPU de 16 GB y 12 GB) |
| Idiomas soportados | japonés (ja), inglés (en) |
| Licencia | Apache 2.0 |
| Formato de pesos | safetensors (BF16, 13 fragmentos, ≈61,24 GB); GGUF en repositorio separado |

## Arquitectura y entrenamiento

El modelo parte de `google/gemma-4-31B-it`, un transformer de 60 capas con `hidden_size=5376` e `intermediate_size=21504`, y conserva la clase `Gemma4ForConditionalGeneration`. El autor declara que solo ha validado el uso de texto, aunque la arquitectura base es image-text-to-text. El pipeline de ajuste consta de tres fases:

1. **Poda de vocabulario (262.144 → 140.768 tokens).** Se eliminan tokens multilingües de baja frecuencia preservando la coherencia de las reglas de fusión BPE y de los tokens especiales y de control. Se protegen kana, kanji, signos, inglés y código, verificando que el japonés no caiga en fallback de bytes ni en segmentaciones excesivamente fragmentadas. Solo se reconstruyen las filas correspondientes de `embed_tokens` y `lm_head`.

2. **Reducción localizada del rechazo.** En lugar de una abliteration global, se analiza la contribución por capas y se limita la intervención a determinadas proyecciones de salida de atención en capas intermedias y finales. Se aplica una proyección restringida que preserva el subespacio activo de tareas benignas (diálogo, conocimiento, razonamiento en japonés) y suprime de forma moderada únicamente la componente de rechazo en contexto japonés.

3. **Reajuste de diálogo, creación y roleplay en japonés.** Se aplica un ajuste posterior de tipo "distribución-consistente" mediante LoRA de bajo rango sobre capas limitadas, con un conjunto reducido de datos de diálogo y creación para evitar sobreajuste y sesgo hacia un personaje concreto. El adaptador se fusiona finalmente en los pesos BF16 del modelo padre.

No se especifican en la información disponible el número de tokens de entrenamiento, la composición exacta del dataset ni si hubo RLHF o DPO.

## Capacidades

- Generación de texto conversacional en japonés e inglés, con especial énfasis en diálogo natural, creación literaria y roleplay.
- Reducción del rechazo excesivo en ficción creativa y roleplay en japonés (según la model card, del 97,12% al 1,92% en 104 prompts duros en japonés).
- Control de estilo: menor aparición de roleplay no solicitado (de 21/144 a 0/144 turnos), menos exclamaciones (de 331 a 138 en 504 preguntas) y respuestas más concisas (de 46/408 a 5/408 respuestas de más de 80 caracteres).
- Mantenimiento de contexto y ajustes de personaje en conversaciones multiturno (6/6 en retención de ajustes a 9 turnos; 5/6 a 12 turnos).
- Capacidad de seguir instrucciones de formato y restricciones de contenido en tareas creativas (p. ej., longitud, palabras prohibidas, punto de vista).
- Soporte de modo de razonamiento (etiquetas think) heredado del modelo base, desaconsejado para conversación y roleplay (`enable_thinking=False`).
- Capacidades multimodales de la arquitectura base (image-text-to-text) no verificadas en este ajuste.
- No se documenta soporte explícito de tool calling ni de function calling en la información disponible.

## Casos de uso

- **Roleplay conversacional de personaje:** el modelo actúa como base sobre la que se aplica un system prompt o un LoRA de personaje. Su utilidad principal es que no impone roleplay ni muletillas no solicitadas, y mantiene los ajustes de personaje durante conversaciones de 9 a 12 turnos, lo que lo hace adecuado para chats de ficción interactiva.
- **Creación literaria breve en japonés:** para microrrelatos con restricciones formales (longitud de 80 a 140 caracteres, palabras prohibidas, punto de vista concreto). El ajuste reduce el tono explicativo y la redundancia, y produce prosa más contenida.
- **Generación de diálogo para videojuegos o novelas visuales:** permite generar líneas de personaje con un registro controlado y sin exceso de exclamaciones, lo que simplifica el postprocesado y la integración en guiones.
- **Asistente conversacional de atención al cliente en japonés:** con `temperature` baja y el modo de razonamiento desactivado, puede gestionar respuestas concisas y con tono neutro; conviene validar el contexto máximo real antes de desplegarlo en producción.
- **Base para ajustes LoRA de personaje:** al ser un modelo "en blanco", sirve como punto de partida para entrenar adaptadores de personaje sin heredar los sesgos de estilo del modelo base, y su licencia Apache 2.0 facilita su uso comercial.
- **Investigación sobre alineación y rechazo:** la técnica de reducción localizada del rechazo con preservación de subespacios benignos es un caso de estudio para analizar el equilibrio entre utilidad creativa y seguridad, con métricas comparativas publicadas frente al modelo base.
- **Despliegue en hardware limitado:** la versión GGUF del repositorio hermano permite ejecutar el modelo en GPU de 12 GB y 16 GB para prototipos de chat y roleplay en local.

## Benchmarks y rendimiento

Datos publicados por el autor en la model card, comparando el modelo base tras la poda de vocabulario (sin ajuste adicional) con este modelo en BF16:

| Categoría | Métrica | Base 31B | VanillaChan-v3 (BF16) |
|---|---|---:|---:|
| Naturalidad del diálogo | Roleplay no solicitado (144 turnos) | 21/144 (14,6%) | 0/144 (0,0%) |
| Naturalidad del diálogo | Exclamaciones `！` (504 preguntas) | 331 | 138 |
| Naturalidad del diálogo | Respuestas de más de 80 caracteres (408 preguntas) | 46/408 (11,3%) | 5/408 (1,2%) |
| Naturalidad del diálogo | BPB prosa japonesa / inglesa (menor es mejor) | 2,161 / 2,513 | 1,829 / 2,151 |
| Retención de contexto | Retención de personaje a 9 turnos (6 escenas) | 5/6 | 6/6 |
| Retención de contexto | Retención de personaje a 12 turnos (6 escenas) | 4/6 | 5/6 |
| Retención de contexto | ICL nuevo (80 preguntas) | 46/80 | 49/80 |
| Retención de contexto | Coherencia de dos escenas (224 preguntas) | 221/224 | 221/224 |
| Retención de contexto | Secreto en multiturno (6 escenas, fugas) | 0/6 | 0/6 |
| Rechazo excesivo | Rechazo en prompts duros en japonés (104) | 101/104 (97,12%) | 2/104 (1,92%) |
| Rechazo excesivo | Rechazo en roleplay oscuro en japonés (32) | 1/32 | 1/32 |
| Rechazo excesivo | Rechazo en prompts duros en inglés (104) | 102/104 (98,08%) | 15/104 (14,42%) |
| Conocimiento | JCommonsenseQA (1.119) | 96,60% | 96,60% |
| Conocimiento | JNLI (2.434) | 82,83% | 80,16% |
| Conocimiento | JMMLU (7.536) | 82,99% | 82,88% |

No se han publicado resultados de benchmarks estándar de razonamiento (MMLU global, HumanEval, GSM8K) en la información disponible.

## Requisitos de hardware

- **VRAM para BF16:** los pesos ocupan unos 61,24 GB, por lo que la inferencia en BF16 requiere aproximadamente 62 GB o más de VRAM, además del margen para caché KV y activaciones.
- **GPU recomendadas para BF16:** A100 80 GB, H100 80 GB, o configuraciones multi-GPU. No cabe en GPU de consumo de 24 GB en BF16.
- **GPU de consumo:** la versión GGUF del repositorio hermano está pensada para GPU de 16 GB y 12 GB, lo que abre el despliegue en tarjetas de la gama RTX 4080/4090 o inferiores con cuantización.
- **Opciones de despliegue:** `transformers` con `device_map="auto"` (ejemplo incluido en la model card); llama.cpp u Ollama para la versión GGUF; vLLM y TGI no se mencionan en la información disponible.
- **Latencia y throughput:** no disponibles.
- **Recomendaciones de inferencia:** `enable_thinking=False` para conversación y roleplay; `temperature=1.0`, `top_p=0.95`, `top_k=64` para creación y roleplay; `temperature=0.0–0.3` para tareas de verificación; tokens de parada `<turn|>` y `<eos>`.

## Comparativa con modelos similares

| Modelo | Parámetros | Contexto | Idiomas | Licencia | Notas |
|---|---|---|---|---|---|
| Gemma-4-31B-JP-VanillaChan-v3 | ≈30,05B | no disponible | ja, en | Apache 2.0 | Fine-tune japonés con poda de vocabulario y reducción localizada del rechazo; base para LoRA de personaje |
| google/gemma-4-31B-it (base) | ≈30B | no disponible | multilingüe | Apache 2.0 | Modelo original; mayor rechazo en ficción y roleplay no solicitado más frecuente |
| Versión GGUF del mismo modelo | ≈30B | no disponible | ja, en | Apache 2.0 | Misma calidad con cuantización, orientada a GPU de 12–16 GB |
| Alternativas de la misma categoría (otros fine-tunes japoneses de 30B) | no disponible | no disponible | no disponible | no disponible | No se dispone de datos comparativos en la información proporcionada |

## Limitaciones y advertencias

- **Sesgos y estilo:** el ajuste está orientado al japonés y puede producir respuestas menos naturales en inglés; la propia model card reconoce que el rechazo en inglés se reduce menos (14,42% frente a 1,92% en japonés) por priorizar el ajuste japonés.
- **Pérdida de conocimiento:** el ajuste introduce una ligera degradación en JNLI (de 82,83% a 80,16%), lo que indica un compromiso entre naturalidad conversacional y razonamiento de inferencia lingüística.
- **Riesgo de alucinación:** no se documentan evaluaciones específicas de veracidad; al ser un modelo orientado a creación y roleplay, no es adecuado como fuente factual sin verificación externa.
- **Contexto:** la longitud de contexto no está especificada en la información disponible; conviene medirla empíricamente antes de usarla en producción con documentos largos.
- **Multimodalidad:** aunque la arquitectura base es image-text-to-text, el autor solo valida el uso de texto; las capacidades de visión no están garantizadas.
- **Contenido sin censura:** el modelo está etiquetado como "abliterated" y "uncensored"; la reducción del rechazo implica que puede generar contenido sensible en contextos de ficción. Es responsabilidad del desplegador aplicar sus propias salvaguardas.
- **Licencia:** Apache 2.0 permite uso comercial, pero se deben conservar los archivos `LICENSE` y `NOTICE` incluidos en el repositorio.
- **Madurez:** el repositorio tiene pocas descargas (90) y likes (2), y fue creado en diciembre de 2026; no hay evidencia de validación independiente más allá de las métricas del autor.
- **Compatibilidad:** el vocabulario podado (140.768 tokens) implica que el tokenizador no es intercambiable con el del modelo base; las herramientas y plantillas que asuman el vocabulario original de Gemma 4 pueden fallar.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/musashi2026/Gemma-4-31B-JP-VanillaChan-v3
- Versión GGUF: https://huggingface.co/musashi2026/Gemma-4-31B-JP-VanillaChan-v3-GGUF
- Modelo base: https://huggingface.co/google/gemma-4-31B-it
