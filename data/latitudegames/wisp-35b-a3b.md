# LatitudeGames/Wisp-35B-A3B

## Resumen

Wisp-35B-A3B es un ajuste fino estilístico de Qwen4 35B-A3B desarrollado por LatitudeGames (el equipo detrás de AI Dungeon) sobre el StyleTune de Gryphe Padar, que a su vez parte de una versión sin censura de Qwen4 35B-A3B. Su objetivo no es mejorar el conocimiento ni el razonamiento del modelo base, sino cambiar su voz narrativa: producir prosa más expresiva y con menos clichés en contextos de roleplay y aventuras de texto.

La innovación técnica es deliberadamente mínima: solo se entrena un tensor, la proyección de salida `lm_head`, congelando el resto del modelo. El resto de pesos es idéntico al StyleTune original. El modelo se publica bajo licencia Apache 2.0, con pesos en safetensors y una versión GGUF cuantizada disponible por separado.

Es relevante porque demuestra que un ajuste de estilo muy barato (un único tensor) puede reducir mediblemente la repetición de clichés en generación narrativa, manteniendo las capacidades del modelo base intactas.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | MoE tipo Qwen4 (tag `qwen4_moe`); detalles internos no disponibles |
| Parametros totales | 56.823.261.843 según metadatos del Hub (la denominación 35B-A3B sugiere ~35B totales y ~3B activos, no confirmado en la información) |
| Parametros activos | ~3B (inferido del nombre A3B; no confirmado en la información) |
| Longitud de contexto | no disponible |
| Tipos de cuantizacion | GGUF disponible en repositorio separado (niveles concretos no disponibles) |
| Idiomas soportados | inglés (`en`) |
| Licencia | Apache 2.0 |
| Formato de pesos | safetensors (repo de 113,7 GB); GGUF en repo aparte |

## Arquitectura y entrenamiento

El modelo base es Qwen4-35B-A3B, un transformer de mezcla de expertos (MoE) según la etiqueta `qwen4_moe`. Wisp no modifica la arquitectura: parte de Qwen4-35B-A3B-StyleTune de Gryphe Padar (que a su vez se entrena sobre Qwen4-35B-A3B-Uncensored de OpenUncensored, una versión modificada del Qwen4 original) y congela todos los pesos salvo `lm_head`.

El entrenamiento de Wisp se realizó exclusivamente con datos narrativos (100% narrativo) sobre ese único tensor. No se dispone de información sobre número de tokens, composición del dataset ni uso de RLHF/DPO. La evaluación se hizo con 200 prompts de roleplay comparando con el modelo base: con el modo de razonamiento desactivado reduce un 58% los clichés por cada 100 palabras (de 0,954 a 0,400) con solo un 20,8% de vocabulario de trigramas compartido; con el modo de razonamiento activado reduce un 35% (de 0,358 a 0,232) con un 28,4% de trigramas compartidos.

## Capacidades

- Generación de texto narrativo y prosa creativa con estilo menos formulaico que el modelo base.
- Roleplay y aventuras de texto (caso de uso principal declarado).
- Modo de razonamiento (thinking) heredado del base, con etiquetas think nativas del template de Qwen4.
- Capacidades generales del Qwen4 35B-A3B base: razonamiento, código y matemáticas se conservan sin cambios (no se detallan en la información).
- Soporte multilingüe limitado al inglés según los metadatos.
- No se indica soporte de tool calling, agentes, visión ni audio en la información disponible.

## Casos de uso

- Aventuras de texto interactivas: el modelo está ajustado específicamente para narrativa ramificada y prosa expresiva, y se ofrece en producción gratuita en aidungeon.com; es adecuado porque el ajuste de `lm_head` reduce clichés sin tocar el razonamiento del base.
- Roleplay multijugador en aplicaciones de ficción interactiva: la evaluación con 200 prompts de roleplay muestra una caída del 58% en clichés con razonamiento desactivado, lo que mejora la variedad de respuestas en sesiones largas.
- Generación de ficción y relatos cortos con voz estilística consistente: al cambiar solo la capa de salida, el estilo se mantiene estable sin degradar la coherencia del base.
- Prototipado de narradores automáticos en videojuegos: se puede desplegar con llama.cpp u Ollama usando los GGUF publicados y ajustar temperatura (1.0), min_p (0.1) y presence_penalty (0.25) según recomienda el autor.
- Investigación sobre ajuste de estilo eficiente: sirve como caso de estudio de fine-tuning de un solo tensor (`lm_head`) con datos 100% narrativos y métricas de trigramas compartidos.
- Evaluación comparativa de estilos narrativos: permite contrastar el efecto de un style-tune mínimo frente al StyleTune completo de Gryphe usando los mismos prompts de roleplay.

## Benchmarks y rendimiento

| Metrica | Base | Wisp | Variacion |
|---|---|---|---|
| Clichés por 100 palabras (thinking off) | 0,954 | 0,400 | -58% |
| Clichés por 100 palabras (thinking on) | 0,358 | 0,232 | -35% |
| Vocabulario de trigramas compartido (thinking off) | — | 20,8% | — |
| Vocabulario de trigramas compartido (thinking on) | — | 28,4% | — |

Evaluación sobre 200 prompts de roleplay. No se han publicado resultados de benchmarks estándar (MMLU, HumanEval, GSM8K) en la información disponible.

## Requisitos de hardware

- VRAM estimada: no disponible en la información; con 56,8B parámetros en safetensors (repo de 113,7 GB) la inferencia en BF16 requiere aproximadamente 114 GB de VRAM, y en cuantizaciones GGUF de 4 bits rondaría los 30-35 GB (estimación orientativa, no confirmada por el autor).
- GPU recomendadas: no disponibles; por tamaño, encaja en A100 80GB o H100 en precisión completa y en GPUs consumer de 24 GB solo con cuantización agresiva.
- Despliegue: el autor enlaza pesos GGUF para llama.cpp/Ollama; no se mencionan vLLM ni TGI.
- Latencia y throughput: no disponibles.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Enfoque | Licencia |
|---|---|---|---|---|
| Wisp-35B-A3B | 56,8B (metadatos) | no disponible | Style-tune de `lm_head` sobre Qwen4 | Apache 2.0 |
| Qwen4-35B-A3B-StyleTune (Gryphe) | mismos pesos base | no disponible | Style-tune completo del base | no disponible |
| Qwen4-35B-A3B-Uncensored (OpenUncensored) | mismos pesos base | no disponible | Versión sin censura del Qwen4 original | no disponible |
| Qwen4-35B-A3B (original) | ~35B (A3B) | no disponible | Modelo base | no disponible |

No se dispone de datos de benchmarks comparativos frente a alternativas de otros fabricantes en la información proporcionada.

## Limitaciones y advertencias

- Wisp cambia cómo escribe el modelo, no lo que sabe ni cómo razona: hereda todas las fortalezas y debilidades del base en tareas no estilísticas.
- Solo soporta inglés según los metadatos; no hay evidencia de buen rendimiento en otros idiomas.
- Riesgo de alucinación no evaluado en la información disponible; al ser un ajuste de estilo, el riesgo es el del modelo base.
- El modelo parte de una versión "Uncensored" del base, por lo que puede producir contenido sin los filtros del Qwen4 original; conviene revisar políticas de contenido antes de usarlo en producción.
- Licencia Apache 2.0 permite uso comercial, pero el modelo base y sus derivados pueden tener condiciones propias no detalladas aquí.
- Metadatos inconsistentes: el Hub reporta 56,8B parámetros totales frente a la denominación 35B-A3B; verificar antes de dimensionar infraestructura.
- Solo 4 descargas y 0 likes en el momento de la consulta: ecosistema y soporte comunitario muy limitados.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/LatitudeGames/Wisp-35B-A3B
- Pesos GGUF: https://huggingface.co/LatitudeGames/Wisp-35B-A3B-GGUF
- Modelo base (StyleTune de Gryphe): https://huggingface.co/Gryphe/Qwen4-35B-A3B-StyleTune
- Base del StyleTune (Uncensored): https://huggingface.co/OpenUncensored/Qwen4-35B-A3B-Uncensored
- Perfil de Gryphe Padar: https://huggingface.co/Gryphe
- Demo gratuita (AI Dungeon): https://aidungeon.com/
