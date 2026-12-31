# Aisaieve/Qwen4-35B-A3B-Heretic-zhstyle

## Resumen

Qwen4-35B-A3B-Heretic-zhstyle es un checkpoint MoE de la familia Qwen4, publicado por el usuario Aisaieve, resultado de fusionar el modelo abliterado `scronkfinkle/Qwen4-35B-A3B-heretic` (BF16) con el LoRA de estilo chino `komeijishiki/Qwen4-35B-A3B-ZhStyle-LoRA`. El resultado es un modelo sin censura orientado a generacion de texto en chino y a estilo de escritura en chino, sin poda de expertos por enrutado de rol (RP).

El checkpoint conserva la arquitectura MoE original de Qwen4-35B-A3B: 40 capas con 256 expertos por capa (top-8 mas 1 experto compartido), torre de vision y una tabla PLE de n-gramas de nivel 20B, con un total de 55,96 mil millones de parametros en BF16 (104,24 GiB en 17 fragmentos safetensors). No se ha reentrenado ni alineado el modelo; la fusion se hizo localmente aplicando `W_new = W + (alpha/r) * (B @ A)` sobre 230 pares de matrices en float32 y escribiendo en BF16.

Es relevante porque muestra el patron habitual de la comunidad open source: derivar variantes sin censura y adaptadas a un idioma concreto a partir de un modelo base Apache-2.0, publicando los pesos y el manifiesto de fusion para reproducibilidad. No obstante, el propio autor advierte de que no es un asistente multilingue general y de que las capacidades fuera del chino no estan garantizadas.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer MoE (familia Qwen4, `qwen4_moe`), 40 capas, 256 expertos por capa (top-8 + 1 compartido), con torre de vision y tabla PLE de n-gramas |
| Parametros totales | 55.964.637.040 (aproximadamente 55,96B), segun `model.safetensors.index.json` |
| Parametros activos | No disponible (el nombre indica A3B, es decir, del orden de 3B activos, pero no consta el dato exacto en la informacion proporcionada) |
| Longitud de contexto | No disponible (el autor menciona que no se ha probado el contexto de 1M) |
| Tipos de cuantizacion | Solo BF16 en este repositorio; no se publican GGUF ni otras cuantizaciones |
| Idiomas soportados | Chino (`zh`) declarado; otros idiomas no probados ni garantizados |
| Licencia | Apache-2.0 |
| Formato de pesos | safetensors (17 fragmentos, 104,24 GiB), BF16 |

## Arquitectura y entrenamiento

El modelo hereda la arquitectura Qwen4 MoE de `Qwen/Qwen4-35B-A3B`: 40 capas de mezcla de expertos con 256 expertos por capa, enrutado top-8 mas un experto compartido, torre de vision para entrada multimodal y una tabla PLE (n-gram embedding) de escala 20B con 128 fragmentos (`ple_embedding.ngram_embedding.shard_*`) y sus proyecciones asociadas. La fusion se aplico sobre 230 pares de matrices (460 tensores) con rangos y alphas variables segun el modulo: `mlp.gate` con r16/alpha32, `linear_attn.out_proj` con r32/alpha16 y el resto con r64/alpha64. No se modifico el router ni la estructura de expertos.

No hubo reentrenamiento ni alineacion adicional en este repositorio. El proceso de abliteracion (eliminacion de rechazos) lo realizo el autor upstream con Heretic v2.2.0.dev0 y ARA, y el LoRA de estilo chino proviene de `komeijishiki`. Se elimino la cabeza MTP (prediccion multi-token): los pesos no incluyen tensores MTP (solo capas 0-39), aunque `config.json` conserva metadatos residuales como `mtp_num_hidden_layers = 1` y `mtp.layer_types`, lo que puede provocar conflictos con frameworks que validen estrictamente la configuracion. Tambien se normalizo `extra_special_tokens` en `tokenizer_config.json` de lista a `{}` para compatibilidad con transformers 4.57.6. El autor indica que no se han hecho pruebas comparativas en BF16 frente al modelo heretic base ni frente al Qwen4 original.

## Capacidades

- Generacion de texto en chino con estilo de escritura afinado mediante LoRA (estilo editorial, narrativo o creativo en chino).
- Conversacion multi-turno en chino mediante plantilla de chat (`chat_template.jinja`).
- Modelo sin censura: no rechaza peticiones, segun la model card.
- Arquitectura multimodal en origen (torre de vision y processor conservados), pero la entrada de imagen no ha sido probada por el autor.
- Soporte de etiquetas think heredado de la arquitectura Qwen4 (no verificado en este checkpoint).
- Capacidades fuera del chino (aritmetica, codigo, conocimiento factual, traduccion, tool calling) no garantizadas segun el propio autor.
- Compatible con `trust_remote_code=True` para el tokenizer y processor personalizados de Qwen4.

## Casos de uso

- Generacion de prosa y ficcion en chino: el modelo incorpora un LoRA de estilo chino disenado para mejorar el registro y la calidad de escritura, por lo que es adecuado para tareas de redaccion narrativa o editorial siempre que se asuma la ausencia de garantias de calidad medidas.
- Experimentacion academica sobre abliteracion y fusion de LoRA: el repositorio incluye `merge_qwen4_zhstyle.py`, `merge_manifest.json`, `SHA256SUMS.txt` y una carpeta `reproduce/`, lo que permite reproducir y auditar la fusion y estudiar el efecto de quitar censura en un MoE.
- Punto de partida para versiones podadas de rol (RP): el autor lo describe como modelo fuente para experimentos de poda de expertos por enrutado en chino, publicados por separado en `Aisaieve/RP-Moe-Pruned-ZH-GGUF`.
- Investigacion sobre el impacto de LoRA de estilo en modelos MoE de gran escala: al conservar el router y la estructura de expertos sin cambios, sirve para comparar el efecto del LoRA en la distribucion de activaciones y en la salida final.
- Generacion de datos sinteticos en chino para tareas de destilacion o ajuste: el modelo no rechaza peticiones, lo que resulta util para generar corpus amplios de texto en chino, con la advertencia de revisar la calidad y el contenido.
- Pruebas de infraestructura de inferencia con Qwen4 MoE en BF16: util para validar la carga con `trust_remote_code=True`, el procesador de Qwen4 y la gestion de 17 fragmentos safetensors en pipelines propios.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible. El autor indica explicitamente que no ha ejecutado MMLU, HumanEval ni otros benchmarks, no ha calculado PPL, no ha hecho evaluaciones ciegas ni puntuaciones humanas independientes.

## Requisitos de hardware

- VRAM estimada para inferencia en BF16: al menos 104,24 GiB solo para los pesos, mas margen para KV cache y activaciones; el autor indica que no ha podido cargarlo por no disponer de 104 GiB de memoria/VRAM.
- GPU recomendadas: no disponible (no hay pruebas publicadas); por tamano, cabria esperar configuraciones multi-GPU con A100/H100 de 80 GiB o H200, pero no esta verificado.
- Cabe en GPU de consumo: no en el rango actual; el modelo en BF16 exige alrededor de 104 GiB solo en pesos.
- Opciones de despliegue: transformers con `trust_remote_code=True` (ruta documentada pero no probada por el autor); no se ha validado vLLM ni SGLang. No hay GGUF en este repositorio; para cuantizar a GGUF con PLE, el autor remite al fragmento PLE de `unsloth/Qwen4-35B-A3B-GGUF` (`Qwen4-35B-A3B-UD-00002-of-00002.gguf`, 20,27 GiB, Q8_0).
- Latencia y throughput: no disponibles.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Licencia | Notas |
|---|---|---|---|---|
| Qwen4-35B-A3B-Heretic-zhstyle (este) | 55,96B totales (MoE, top-8 + 1 compartido) | No disponible | Apache-2.0 | Fusion de heretic + LoRA de estilo chino; sin poda de rol |
| Qwen/Qwen4-35B-A3B | 35B clase MoE (el autor cita 40 capas x 256 expertos) | No disponible | Apache-2.0 | Modelo base original, con MTP y sin abliterar |
| scronkfinkle/Qwen4-35B-A3B-heretic | Igual que el base | No disponible | Apache-2.0 | Version abliterada con Heretic + ARA, BF16 |
| komeijishiki/Qwen4-35B-A3B-ZhStyle-LoRA | Adaptador LoRA | No disponible | Apache-2.0 | LoRA de estilo chino usado en la fusion |
| Aisaieve/RP-Moe-Pruned-ZH-GGUF | No disponible | No disponible | No disponible | Variante podada para rol en chino, dos cuantizaciones GGUF |

## Limitaciones y advertencias

- Modelo sin censura: no rechaza peticiones; la responsabilidad sobre las salidas y el cumplimiento legal recae en el usuario.
- No es un asistente multilingue general: el autor declara que las capacidades fuera del dominio (aritmetica, codigo, conocimiento factual, traduccion, uso de herramientas) y en idiomas distintos del chino no estan garantizadas.
- No es un modelo especializado en rol: no se aplico poda de expertos por enrutado.
- Evaluacion inexistente: sin benchmarks, sin PPL, sin evaluaciones ciegas ni humanas; no hay evidencia de que mejore al modelo base.
- Cabeza MTP eliminada: no se puede activar; los metadatos residuales en `config.json` pueden causar errores en frameworks que validen la configuracion.
- Entrada de imagen no probada: la torre de vision y el processor se conservan del upstream, pero no se ha validado la multimodalidad.
- Contexto de 1M no probado; longitud de contexto efectiva no disponible.
- Ruta de carga en transformers documentada pero no ejecutada por el autor, al no disponer de memoria suficiente.
- Sin GGUF en este repositorio; para cuantizar y usar PLE en GGUF hay que tomar el fragmento PLE de Unsloth y aplicar cuantizacion propia.
- Riesgo de alucinacion: no se ha medido; al estar orientado a generacion creativa en chino, conviene validar las salidas en cualquier uso factual.
- Sesgos y comportamiento tras la abliteracion: no hay evaluaciones publicadas sobre sesgos, adherencia a instrucciones ni degradacion de capacidades tras quitar la censura.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/Aisaieve/Qwen4-35B-A3B-Heretic-zhstyle
- Modelo base original: https://huggingface.co/Qwen/Qwen4-35B-A3B
- Base abliterada: https://huggingface.co/scronkfinkle/Qwen4-35B-A3B-heretic
- LoRA de estilo chino: https://huggingface.co/komeijishiki/Qwen4-35B-A3B-ZhStyle-LoRA
- Fragmento PLE GGUF (Unsloth): https://huggingface.co/unsloth/Qwen4-35B-A3B-GGUF
- Variante podada para rol en chino: https://huggingface.co/Aisaieve/RP-Moe-Pruned-ZH-GGUF
