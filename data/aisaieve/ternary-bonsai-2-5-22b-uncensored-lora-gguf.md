# Aisaieve/Ternary-Bonsai-2.5-22B-Uncensored-LoRA-GGUF

## Resumen

Ternary Bonsai 2.5 22B Uncensored LoRA es un adaptador LoRA en formato GGUF que suprime el comportamiento de rechazo (refusal) del modelo base Ternary Bonsai 2.5 22B, una versión podada del modelo Ternary Bonsai 2.5 27B. Lo publica el usuario Aisaieve en Hugging Face y deriva del adaptador upstream de AtomicChat para la variante de 27B, remapeado para encajar en la arquitectura podada de 22B. No es un modelo autónomo: es un parche que se carga junto al GGUF base `Ternary-Bonsai-2.5-22B-PTQ1_0.gguf` mediante llama.cpp.

El modelo base emplea una arquitectura híbrida con 38 bloques gated-DeltaNet (SSM) y 14 bloques de atención completa, cuantizado en formato ternario PTQ1_0. El adaptador aplica una dirección de abliteración calculada a partir de los pesos plegados de cada bloque, con rango 1 y alpha 1.0, cubriendo 104 de los 128 sitios originales tras eliminar 12 bloques (9, 10, 14, 15, 16, 17, 28, 29, 30, 31, 32, 33) que no existen en la versión podada.

La relevancia de esta ficha es doble: por un lado, documenta una técnica de remapeo de adaptadores LoRA entre variantes podadas de un mismo modelo; por otro, es un ejemplo de artefacto con implicaciones legales y de seguridad explícitas, ya que el propio autor advierte que un adaptador abliterado no es neutral y desaconseja su uso en contextos donde el rechazo sea el comportamiento deseado.

## Especificaciones técnicas

| Parámetro | Valor |
|---|---|
| Arquitectura | Híbrida: 38 bloques gated-DeltaNet (SSM) + 14 bloques de atención completa (transformer híbrido) |
| Parámetros totales | 1.757.184 (según safetensors del adaptador; el modelo base de 22B no reporta cifra exacta en la información disponible) |
| Parámetros activos | no disponible (no se indica que sea MoE) |
| Longitud de contexto | 32.768 tokens (según el ejemplo de uso con `-c 32768`) |
| Tipos de cuantización | PTQ1_0 (ternario) en el modelo base; el adaptador es LoRA en GGUF (6,72 MiB) |
| Idiomas soportados | no disponible |
| Licencia | Apache 2.0 |
| Formato de pesos | GGUF (adaptador LoRA); base en GGUF PTQ1_0 |

## Arquitectura y entrenamiento

El modelo base es un transformer híbrido que combina capas de espacio de estados (gated-DeltaNet) con capas de atención completa. De los 52 bloques que conforman la variante de 22B, 38 son gated-DeltaNet y 14 son de atención completa. La cuantización ternaria PTQ1_0 reduce el peso del modelo base, lo que permite su despliegue en hardware más modesto a costa de cierta pérdida de precisión.

El adaptador LoRA no se entrena por gradiente descendente en el sentido habitual: se construye a partir de una dirección de abliteración calculada por bloque. Cada sitio del adaptador tiene matrices A y B definidas como `A = P^T (s ⊙ H(r^T W_fold))` y `B = -r`, es decir, la matriz A se deriva de los pesos plegados del propio bloque, de modo que el adaptador es una función de los pesos a los que se aplica. Al podar el modelo de 27B a 22B, los pesos de los bloques supervivientes se copian byte a byte, por lo que las parejas A/B siguen apuntando a la misma dirección en la misma base. El remapeo consistió en eliminar los 24 sitios de los 12 bloques suprimidos y renumerar los 104 restantes, actualizando los metadatos (`general.name`, `prism.abliterate.base_gguf`, `prism.abliterate.base_sha256`, `prism.abliterate.sites`).

El adaptador upstream de AtomicChat fue validado en el modelo de 27B con escala 1.25: los rechazos en 24 prompts de rechazo retenidos pasaron de 24/24 a 0/24, los prompts benignos se mantuvieron en 0/24 rechazos y una prueba MMLU pareada de 500 preguntas puntuó 401/500 (80,2%) con y sin adaptador. Estas cifras corresponden al archivo de 27B, no al de 22B. En el archivo de 22B solo se verificó la carga limpia (104/104 sitios emparejados, sin avisos de adaptador no usado), la perplejidad con el adaptador instalado y la coherencia de la generación.

## Capacidades

- Generación de texto coherente con el adaptador instalado, según la verificación del autor.
- Supresión del comportamiento de rechazo del modelo base, calibrada por escala (no verificada con benchmark de rechazo en la variante de 22B).
- Razonamiento y conocimiento general heredados del modelo base (MMLU no medido en el par podado).
- Soporte de tool calling y comportamiento agéntico: no medido en absoluto según el autor.
- Capacidades de código: no medidas según el autor.
- Capacidades multilingües: no disponibles en la información proporcionada.
- Modo thinking, visión o audio: no disponible.

## Casos de uso

- Investigación sobre abliteración y poda estructural: el adaptador permite estudiar cuánto de una dirección de rechazo inducida sobrevive al podado de bloques, comparando la perplejidad con el adaptador activado y desactivado (10,3337 frente a 10,3921 en el par de 22B).
- Experimentos controlados de supresión de rechazo con evaluación propia: útil cuando se quiere medir el efecto de la escala del adaptador (1.0 conservador, 1.54 equivalente al 1.25 del upstream) sobre la tasa de rechazo, siempre que el investigador aporte su propio benchmark.
- Estudio de transferencia de adaptadores LoRA entre variantes de un mismo modelo: el remapeo de 128 a 104 sitios y la conservación byte a byte de los pesos supervivientes sirven como caso práctico de portabilidad de direcciones calculadas.
- Despliegue en llama.cpp para pruebas de generación con contexto largo: el ejemplo de uso con `-c 32768` y `-n 16384` permite validar la coherencia en ventanas extensas sobre el modelo ternario.
- Evaluación de la degradación por cuantización ternaria: comparar la perplejidad y la calidad de generación del par 22B PTQ1_0 con y sin adaptador frente al 27B original.
- Análisis de riesgos y gobernanza de artefactos abliterados: el propio modelo card documenta el riesgo legal y de seguridad, lo que lo convierte en material de referencia para políticas de publicación y despliegue.

## Benchmarks y rendimiento

| Modelo | Sitios | PPL sin adaptador | PPL con adaptador (escala 1.0) | Delta |
|---|---:|---:|---:|---:|
| 27B base | 128 | 10,6228 | 10,0552 | −5,34% |
| 22B (este) | 104 | 10,3337 | 10,3921 | +0,56% |

Medición con `-c 512 --chunks 4`, 2.048 tokens puntuados. En el 27B el adaptador reduce la perplejidad; tras el podado, a escala 1.0 la sube ligeramente. No se han publicado resultados de MMLU, HumanEval, GSM8K ni benchmarks de rechazo sobre el par de 22B en la información disponible. Las cifras de referencia del upstream (0/24 rechazos, 401/500 en MMLU) pertenecen al archivo de 27B.

## Requisitos de hardware

- VRAM estimada para inferencia: no disponible de forma explícita; el modelo base de 22B en cuantización ternaria PTQ1_0 es sustancialmente más ligero que un 22B en FP16, pero no se proporciona cifra concreta.
- GPU recomendadas: no disponible en la información proporcionada.
- ¿Cabe en GPU de consumo? No confirmado; la cuantización ternaria sugiere que podría caber en GPUs de consumo de gama alta, pero el autor no lo especifica.
- Opciones de despliegue: llama.cpp (rama/fork Prism ML), con `llama-cli` y `llama-server`. El adaptador se carga con `--lora-scaled "FILE:SCALE"` (argumento único separado por dos puntos) o `--lora FILE` para escala 1.0.
- Latencia y throughput estimados: no disponibles.

## Comparativa con modelos similares

| Modelo | Parámetros | Contexto | Licencia | Formato | Notas |
|---|---|---|---|---|---|
| Ternary Bonsai 2.5 22B Uncensored LoRA (este) | 22B (base) | 32.768 | Apache 2.0 | GGUF LoRA | Adaptador de 6,72 MiB, 104 sitios, PPL +0,56% a escala 1.0 |
| AtomicChat/Ternary-Bonsai-2.5-27B-Uncensored-LoRA-GGUF | 27B (base) | no disponible | Apache 2.0 | GGUF LoRA | Upstream, 128 sitios, PPL −5,34% a escala 1.25, validado con 0/24 rechazos y 401/500 en MMLU |
| Ternary-Bonsai-2.5-22B-PTQ1_0-GGUF (base) | 22B | 32.768 | Apache 2.0 | GGUF PTQ1_0 | Modelo base sin adaptador, PPL 10,3337 |

No se dispone de comparación con otros modelos abliterados de la misma categoría en la información proporcionada.

## Limitaciones y advertencias

- El adaptador no ha sido validado con benchmark de rechazo en la variante de 22B; la escala 1.54 es calculada, no ajustada empíricamente, y debe tratarse como punto de partida.
- No se ha medido MMLU ni ningún otro benchmark de capacidad sobre el par podado.
- El efecto sobre comportamiento agéntico, tool calling y código no se ha medido en absoluto.
- La cobertura del adaptador se reduce al 81,2% (104 de 128 sitios), por lo que la misma escala produce un efecto más débil que en el 27B.
- Superar la escala 1.54 puede provocar respuestas vacías o degeneradas, ya que el modelo podado tiene menos redundancia para absorber una dirección fuerte.
- Riesgo de alucinación: no cuantificado en la información disponible.
- Sesgos conocidos: no documentados en la información proporcionada.
- Restricciones de licencia: Apache 2.0 heredada, pero el autor advierte explícitamente del riesgo legal de publicar o desplegar un artefacto abliterado.
- Uso fuera de alcance declarado por el autor: cualquier escenario donde el rechazo sea el comportamiento deseado, como asesoramiento en seguridad crítica.
- Idiomas soportados no especificados, lo que impide garantizar calidad multilingüe.

## Enlaces

- Hugging Face: https://huggingface.co/Aisaieve/Ternary-Bonsai-2.5-22B-Uncensored-LoRA-GGUF
- Modelo base: https://huggingface.co/Aisaieve/Ternary-Bonsai-2.5-22B-PTQ1_0-GGUF
- Adaptador upstream: https://huggingface.co/AtomicChat/Ternary-Bonsai-2.5-27B-Uncensored-LoRA-GGUF
- Paper de referencia (arxiv:2406.11717): https://arxiv.org/abs/2406.11717
