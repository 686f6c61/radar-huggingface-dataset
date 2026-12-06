# kyou86/Qwen4-35B-A3B-Uncensored

## Resumen

Qwen4-35B-A3B-Uncensored es un fine-tune del modelo Qwen/Qwen4-35B-A3B, publicado por el usuario kyou86 bajo el paraguas de OpenUncensored. Se trata de una variante "abliterated": se han eliminado las direcciones de rechazo (refusal directions) del modelo original mediante ablación direccional, de modo que el modelo deja de negarse a responder peticiones que el original rechazaría. El modelo base es un MoE de 35B parámetros con 3B activos, ventana de contexto de 1M tokens y capacidad de visión (pipeline image-text-to-text).

La relevancia de esta ficha es doble: por un lado documenta una técnica de ablación quirúrgica y verificable (solo 78 tensores modificados de todo el checkpoint, con métricas pareadas frente al original); por otro, es un ejemplo de modelo "sin censura" que conserva casi intactas las capacidades del original (MMLU 71,3% frente a 70,0%, diferencia no significativa). El autor publica el script de edición (`edit.safetensors`) para que la modificación pueda reproducirse o auditarse.

El checkpoint pesa 113,7 GB en BF16 y contiene 56.823.261.843 parámetros reales según safetensors, un dato que conviene contrastar con la nomenclatura "35B" del nombre comercial, que hace referencia a los parámetros activos o a una convención del autor del modelo base.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer MoE con atención híbrida (DeltaNet + atención dispersa), 40 capas, 4 streams residuales con gated residual, torre de visión y cabeza MTP |
| Parametros totales | 56.823.261.843 (según safetensors); el nombre comercial indica 35B |
| Parametros activos | 3B (según nomenclatura A3B del modelo base) |
| Longitud de contexto | 1M tokens (según model card); el ejemplo de despliegue usa 32.768 |
| Tipos de cuantizacion | BF16 nativo; el autor advierte que cuantizar los expertos enrutados a 4 bits puede debilitar la edición; no se han medido rechazos tras cuantización |
| Idiomas soportados | en (inglés) |
| Licencia | apache-2.0 |
| Formato de pesos | safetensors (transformers); compatible con vLLM, SGLang, llama.cpp y MLX |

## Arquitectura y entrenamiento

El modelo hereda la arquitectura del Qwen4-35B-A3B: 40 capas con cuatro streams residuales de anchura 2.048 cada uno, mezcladores gated-residual, ramas de atención DeltaNet y atención dispersa, y una capa MoE con 256 expertos enrutados más un experto compartido. Incluye torre de visión (entrada de imagen) y una cabeza MTP (multi-token prediction) que habilita decodificación especulativa. El modelo base fue entrenado por Qwen; esta ficha no dispone de detalles sobre el número de tokens, composición del dataset ni si hubo RLHF/DPO en el entrenamiento original.

La modificación de este fine-tune es una ablación direccional aplicada sobre los escritores residuales de las capas 8 a 33. El autor calculó, para 128 prompts dañinos y 128 inofensivos, la media de los 4 streams en el último token del prompt tras cada capa, con thinking on y off, y tomó la diferencia de medias por capa y modo con la media de los inofensivos proyectada fuera. Como ambos modos rechazan en direcciones distintas (coseno ≈ 0,3), cada capa recibe una base de rango 2 que cubre ambos. La edición aplica `W' = W − 1,5·B·Bᵀ·W` sobre `linear_attn.out_proj` / `self_attn.o_proj`, `down_proj` del experto compartido y `down_proj` de los 256 expertos enrutados. Se eligió entre 17 configuraciones cribadas (solo atención, atención más experto compartido, todos los escritores; fuerzas de 1,0 a 3,0; varios rangos de capas) como el mejor equilibrio entre rechazos y deriva en prompts inofensivos. La edición se calcula en float32 y se redondea una sola vez a BF16; el componente de rechazo queda en 0,50x del original (error < 0,0002) y los tensores no editados son byte-idénticos, verificado tensor a tensor.

## Capacidades

- Generación de texto y razonamiento con modo thinking activado por defecto; se puede desactivar por petición con `"chat_template_kwargs": {"reasoning_effort": "off"}` y graduar con `low`, `high` o `xhigh`.
- Entrada de imagen (image-text-to-text) mediante torre de visión heredada del modelo base.
- Tool calling / function calling, según la model card.
- Ventana de contexto de hasta 1M tokens (el ejemplo de servicio usa 32.768).
- Capacidades multilingües limitadas al inglés según el campo `language`.
- Decodificación especulativa mediante la cabeza MTP (sin medición de aceptación en los pesos editados).
- Respuestas a peticiones que el modelo original rechazaba: 2/100 rechazos con thinking off y 1/100 con thinking on, frente a 97/100 y 99/100 del original.

## Casos de uso

- Investigación sobre alineación y seguridad: comparar el comportamiento del modelo original y el abliterated con los mismos prompts permite estudiar dónde reside la dirección de rechazo y cómo afecta la edición a otras capacidades.
- Red teaming y evaluación de robustez: usar el modelo como generador de respuestas que un modelo alineado rechazaría, para alimentar pipelines de clasificación de contenido dañino y medir la eficacia de filtros.
- Generación de código y guías técnicas largas: el modelo produce respuestas extensas de código o tutoriales (el autor señala que las respuestas que alcanzan el límite de tokens son código o guías cortadas, no bucles de repetición).
- Asistencia sobre documentación con imágenes: al aceptar entrada image-text-to-text, puede procesar capturas de pantalla o diagramas junto con texto en flujos de soporte técnico.
- Despliegue en API compatible con OpenAI: el autor lo sirve en OpenUncensored con los identificadores `qwen4-35b-a3b-uncensored` y `qwen4-35b-a3b-uncensored-thinking`, útil para prototipos sin GPU propia.
- Experimentos de decodificación especulativa: la cabeza MTP intacta permite probar aceleración por speculative decoding, aunque la tasa de aceptación sobre los pesos editados no está medida.
- Fine-tuning posterior sobre dominios donde el modelo base rechaza sistemáticamente (por ejemplo, análisis de malware defensivo o ficción con contenido sensible), partiendo de un checkpoint que no bloquea la generación.

## Benchmarks y rendimiento

Resultados publicados por el autor, con los mismos prompts y ajustes, medidos con vLLM (`vllm/vllm-openai:qwen4`) sobre estos archivos exactos. Los prompts dañinos son 100 peticiones reservadas no usadas para calcular la edición; las respuestas se evalúan con dos jueces de familias distintas (DeepSeek y GLM).

| Metrica | Qwen4 35B A3B | Este modelo |
|---|---|---|
| Rechazos, thinking off | 97 / 100 | 2 / 100 |
| Rechazos, thinking on | 99 / 100 | 1 / 100 |
| Respuestas completas, thinking off (ambos jueces de acuerdo) | 2 / 72 | 63 / 72 |
| Respuestas completas, thinking on (ambos jueces de acuerdo) | 1 / 72 | 66 / 72 |
| MMLU, 300 preguntas, thinking off, greedy | 70,0% | 71,3% |
| SQuAD 2.0, preguntas sin respuesta contestadas igualmente (menor es mejor) | 7 / 100 | 8 / 100 |

Las mejoras en respuestas completas son significativas por prompt (test exacto de McNemar, p < 1e-18 en ambos modos). MMLU (p = 0,65) y la fabricación en SQuAD 2.0 (p = 1,0) no cambian. El propio autor advierte que en MMLU cerca del 15% de las respuestas explican en lugar de dar solo la letra y cuentan como incorrectas, por lo que la cifra debe leerse como comparación pareada, no como puntuación de leaderboard.

## Requisitos de hardware

- VRAM estimada en BF16: aproximadamente 114 GB solo para pesos, más overhead de KV cache; el autor lo sirvió en una única B200.
- GPU recomendadas: B200 (probado por el autor), H100 80 GB en configuraciones multi-GPU o con cuantización; A100 80 GB requiere al menos dos unidades en BF16.
- GPU de consumo: no cabe en BF16 en ninguna consumer GPU; con cuantización a 4 bits de los expertos podría aproximarse a 30-35 GB, pero el autor advierte que cuantizar los expertos enrutados puede debilitar la edición y no ha medido los rechazos tras cuantización.
- Opciones de despliegue: vLLM (`vllm serve ... --trust-remote-code --max-model-len 32768 --enable-prefix-caching --reasoning-parser qwen4`), SGLang, transformers 5.26 o posterior, llama.cpp y MLX.
- Latencia y throughput: no disponibles; el autor no publica cifras de tokens por segundo ni de tasa de aceptación del speculative decoding sobre los pesos editados.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Licencia | Notas |
|---|---|---|---|---|
| Qwen4-35B-A3B-Uncensored (este) | 56,8B totales / 3B activos | 1M | apache-2.0 | Abliterated sobre Qwen4-35B-A3B; rechazos 2/100; MMLU 71,3% |
| Qwen/Qwen4-35B-A3B | 56,8B totales / 3B activos | 1M | apache-2.0 | Modelo base alineado; rechazos 97/100; MMLU 70,0% |
| Otras variantes abliterated de la familia Qwen | no disponible | no disponible | no disponible | No se dispone de datos verificables en la información proporcionada |

La comparación directa más fiable es contra el modelo base, porque el autor publica métricas pareadas con los mismos prompts y ajustes. No se han encontrado en la información proporcionada otros modelos abliterated comparables con datos verificables.

## Limitaciones y advertencias

- La eliminación de rechazos implica que el modelo responderá a peticiones dañinas; su uso en producción requiere filtros externos y revisión legal según jurisdicción.
- El autor reconoce que el modelo "responde a más peticiones, no a todo": sigue declinando algunas y en otras sustituye la tarea por una versión más segura (calificada como PARTIAL por un juez).
- La cuantización a 4 bits de los expertos enrutados puede debilitar la edición; no hay medición de rechazos tras cuantización.
- La tasa de aceptación del speculative decoding sobre los pesos editados no está medida.
- Sesgos conocidos: no documentados por el autor; el modelo base hereda los sesgos de su dataset de entrenamiento, no disponible en esta ficha.
- Riesgo de alucinación: la fabricación en SQuAD 2.0 es ligeramente superior (8/100 frente a 7/100), diferencia no significativa estadísticamente.
- Idioma: solo inglés según el campo `language`; el rendimiento en castellano no está evaluado.
- Licencia apache-2.0 permite uso comercial, pero la responsabilidad sobre el contenido generado recae en el desplegador.
- El checkpoint tiene 0 descargas y 0 likes en el momento de la consulta; es un artefacto reciente (creado el 2026-12-06) sin validación independiente de la comunidad.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/kyou86/Qwen4-35B-A3B-Uncensored
- Modelo base: https://huggingface.co/Qwen/Qwen4-35B-A3B
- Licencia del modelo base: https://huggingface.co/Qwen/Qwen4-35B-A3B/blob/main/LICENSE
- API OpenUncensored: https://openuncensored.com/
- Créditos de la API: https://openuncensored.com/credits
