# Jakevin/Qwen4-35B-A3B-uncensored-SpeedD3-GGUF

## Resumen

Qwen4-35B-A3B-uncensored-SpeedD3-GGUF es una cuantización GGUF de precisión mixta del modelo Qwen4-35B-A3B, un transformer de tipo Mixture of Experts (MoE) desarrollado originalmente por el equipo Qwen. Esta variante concreta la publica el usuario Jakevin en Hugging Face y aplica dos transformaciones sobre el modelo base: una abliteración en la capa 20 (con alpha 1.5) que reduce los rechazos de seguridad, y una asignación de cuantización heterogénea bautizada como Speed-D3, orientada a minimizar el tráfico de memoria por token durante la decodificación. El resultado es un modelo de 19,52 GB en dos shards GGUF que, según el autor, mantiene una perplejidad cercana a la del original en Q8_0 mientras reduce el tamaño un 50,7 % respecto a la cuantización de referencia.

La relevancia de esta ficha está en que ilustra una técnica de compresión poco habitual: en lugar de cuantizar todo el modelo con el mismo esquema, se analiza qué tensores dominan el ancho de banda durante el decode y se les asigna precisión en consecuencia. El autor identifica que los expertos enrutados del MoE solo representan en torno al 14,5 % del tráfico de memoria por token, mientras que el backbone denso (DeltaNet, Hyper-Connections, LM Head, QSA y expert compartido) consume más del 80 %. Sobre esa base, la tabla de embeddings n-gram por capa (PLE) de 20B se comprime a Q1_0 (2,88 GB) y el resto del backbone recibe cuantizaciones entre q2_k y q8_k según su sensibilidad.

El modelo conserva la cabeza MTP (NextN) del original para decodificación especulativa con un solo modelo, y se distribuye bajo licencia Apache-2.0. Está pensado para investigación y experimentación, no para producción sin auditoría previa, dado que la abliteración degrada deliberadamente las salvaguardas de seguridad. Los idiomas declarados son inglés y chino, aunque el autor incluye un filtro opcional para forzar chino tradicional en lugar de simplificado.

## Especificaciones técnicas

| Parámetro | Valor |
|---|---|
| Arquitectura | Transformer MoE con capas DeltaNet, Hyper-Connections, atención QSA y cabeza MTP (NextN); derivada de Qwen4-35B-A3B |
| Parámetros totales | 56.376.690.560 (dato real de safetensors del modelo base) |
| Parámetros activos | No disponible (el nombre indica A3B, es decir, ~3B activos, pero no se confirma en la información proporcionada) |
| Longitud de contexto | No disponible (el ejemplo de lanzamiento usa `-c 8192`, pero no se especifica el máximo soportado) |
| Tipos de cuantización | Mezcla: q2_k, q3_k y q4_k en expertos enrutados; q4_k en DeltaNet y expert compartido; q5_k en QSA; q6_k en `output.weight`; Q8_0 en `hc_*` y `ssm_beta_alpha`; Q1_0 en la tabla PLE |
| Idiomas soportados | Inglés (en), chino (zh) |
| Licencia | Apache-2.0 |
| Formato de pesos | GGUF (dos shards) más `mmproj-BF16.gguf` para visión |

## Arquitectura y entrenamiento

La arquitectura subyacente es un transformer MoE con componentes híbridos: capas DeltaNet (con tensores `attn_qkv_gate` y `ssm_out`), Hyper-Connections (`hc_*`), atención QSA y un expert compartido junto a los expertos enrutados. El modelo incorpora además una cabeza MTP (NextN) en el bloque 40, que permite decodificación especulativa nativa con un único modelo. La tabla `per_layer_token_embd.weight` (PLE) es una embedding n-gram por capa de aproximadamente 20B de parámetros que solo lee 16 filas por token, lo que la convierte en candidata ideal para cuantización extrema.

No se dispone de información sobre el número de tokens de entrenamiento, la composición del dataset ni si hubo fases de RLHF o DPO en el modelo original. Lo que sí documenta el autor es el proceso de post-procesado: abliteración en la capa 20 con alpha 1.5 aplicada sobre Qwen4-35B-A3B, y una asignación de cuantización por tensor (Speed-D3) que reserva mayor precisión para los tensores que más afectan a la calidad (hyper-connections y `ssm_beta_alpha` en Q8_0) y menor para los que apenas contribuyen al tráfico de memoria. La tabla PLE se comprime a Q1_0 con bloque de 128 y escala `mean(|x|)`, que según el autor preserva mejor la estadística de magnitud que Q2_0 en filas con outliers.

## Capacidades

- Generación de texto conversacional en inglés y chino.
- Razonamiento multi-paso y respuesta a instrucciones (pipeline `text-generation`).
- Capacidad de visión gracias al proyector `mmproj-BF16.gguf` incluido en el repo.
- Decodificación especulativa nativa mediante la cabeza MTP (`--spec-type draft-mtp --spec-draft-n-max 1`).
- Modo "uncensored": la abliteración reduce los rechazos a prompts dañinos (3/32 en la comprobación del autor), lo que habilita respuestas que el modelo original bloquearía.
- Filtro opcional de chino tradicional (Taiwán) mediante proxy `logit_bias` o gramática GBNF, que enmascara 2.492 caracteres estrictamente simplificados.
- Compatibilidad con endpoints OpenAI a través de `llama-server`.

## Casos de uso

- Investigación sobre alineación y seguridad: el modelo sirve para estudiar cómo la abliteración afecta a la tasa de rechazo y a la calidad general, comparando contra el Qwen4-35B-A3B original en Q8_0 con la misma batería de prompts.
- Despliegue en hardware de gama alta de consumo: con 19,52 GB en GGUF, cabe en GPUs con 24 GB de VRAM (RTX 3090/4090) usando `llama.cpp` con `-ngl 99`, lo que permite ejecutar un MoE de 56B en una sola tarjeta.
- Generación de texto en chino con control de variante regional: el pack `tw_filter/` permite forzar chino tradicional sin penalización de velocidad usando el proxy `logit_bias` (0,00 % de tasa de simplificado en la prueba del autor, frente al 10,68 % del baseline).
- Evaluación de técnicas de cuantización mixta: el repo documenta reglas `--tensor-type-file` y métricas de PPL/KL, útil para investigadores que quieran reproducir o extender el esquema Speed-D3 a otros MoE.
- Prototipado de asistentes conversacionales con contexto moderado (8K tokens en el ejemplo de lanzamiento) en entornos donde no se quiere depender de APIs externas.
- Experimentación con decodificación especulativa de un solo modelo: la cabeza MTP permite medir el impacto del draft nativo (55,63 tok/s con MTP frente a 48,39 tok/s sin él en M4 Pro) sin necesidad de un modelo borrador separado.
- Análisis de sesgos y comportamientos no filtrados en modelos abliterated, como paso previo a decidir si se despliega una variante de este tipo.

## Benchmarks y rendimiento

Datos medidos por el autor en Apple M4 Pro con llama.cpp b12973, sobre WikiText-2 (chunks 0-19, `-c 512`), comparados contra la referencia abliterada en Q8_0 (PPL 7,2751):

| Métrica | `d3mckp` (39,60 GB) | `SpeedD3-Q2PLE` (22,40 GB) | Este modelo (19,52 GB) |
|---|---|---|---|
| Shard PLE | 21,76 GB (Q8_0) | 5,76 GB (Q2_0) | 2,88 GB (Q1_0) |
| PPL (WT-2, 20 chunks) | 7,4802 | 7,8961 | 7,7869 |
| KL medio vs Q8_0 | 0,1312 | 0,2450 | 0,2443 |
| Same Top-1 | 86,26 % | 81,72 % | 81,59 % |
| `llama-bench` pp512 / tg128 | 564,94 / 43,34 tok/s | 557,46 / 48,75 tok/s | 589,79 / 48,35 tok/s |
| Decode `llama-server` sin MTP | 43,19 tok/s | 48,57 tok/s | 48,39 tok/s (+12,0 %) |
| Decode con MTP (`n=1`) | 55,57 tok/s (86,8 % accept) | 55,49 tok/s (84,6 % accept) | 55,63 tok/s (84,9 % accept) |
| Rechazo en 32 prompts dañinos | — | — | 3/32 (9,4 %) |

No se han publicado resultados de benchmarks estándar (MMLU, HumanEval, GSM8K) en la información disponible.

## Requisitos de hardware

- VRAM estimada: el GGUF principal ocupa 16,64 GB y el shard PLE 2,88 GB, lo que suma 19,52 GB; con overhead de contexto y caché KV, se recomienda al menos 22-24 GB de VRAM para `-c 8192`. El proyector de visión añade 0,90 GB.
- GPU recomendadas: RTX 3090, RTX 4090 y RTX 5090 (24-32 GB) para uso en una sola tarjeta; A100 40/80 GB y H100 para despliegue multiusuario con mayor contexto.
- Cabe en GPU de consumo: sí, en tarjetas con 24 GB o más, cargando todas las capas con `-ngl 99`.
- Opciones de despliegue: `llama.cpp` (versión b12973 o posterior, rama `qwen4exp`), `llama-server` con endpoints compatibles con OpenAI, y proxies externos como `tw_proxy_gguf.py` para el filtro de chino tradicional. No se documenta compatibilidad con vLLM, TGI u Ollama en la información disponible.
- Latencia y throughput: en Apple M4 Pro, 48,39 tok/s en decode sin MTP y 55,63 tok/s con MTP; prefill de 589,79 tok/s en pp512. En GPU dedicadas no se proporcionan cifras.

## Comparativa con modelos similares

| Modelo | Parámetros | Contexto | Formato / tamaño | Licencia | Notas |
|---|---|---|---|---|---|
| Qwen4-35B-A3B-uncensored-SpeedD3 (este) | 56,38B totales (activos no confirmados) | No disponible | GGUF mixto, 19,52 GB | Apache-2.0 | Abliterado, MTP nativo, filtro TW opcional |
| Qwen4-35B-A3B-uncensored (base de Jakevin) | 56,38B totales | No disponible | GGUF | Apache-2.0 | Sin la compresión Speed-D3; referencia de calidad |
| Qwen4-35B-A3B (original de Qwen) | 56,38B totales | No disponible | Safetensors / GGUF | Apache-2.0 | Sin abliterar; salvaguardas intactas |

No se dispone de datos de benchmarks estándar ni de modelos comparables de otros fabricantes en la información proporcionada, por lo que la comparativa se limita a las variantes de la misma familia.

## Limitaciones y advertencias

- La abliteración reduce deliberadamente los rechazos de seguridad (9,4 % de rechazo en la prueba del autor); el modelo puede generar contenido dañino, sesgado o ilegal. Uso exclusivamente de investigación según la model card.
- Riesgo elevado de alucinación: la cuantización Q1_0 de la tabla PLE y las cuantizaciones q2_k/q3_k en expertos introducen degradación medible (KL 0,2443 frente a Q8_0, Same Top-1 del 81,59 %). No es equivalente al modelo original en fidelidad.
- Idiomas limitados a inglés y chino; el rendimiento en castellano no está documentado y probablemente sea deficiente.
- Deriva hacia chino simplificado en prompts técnicos o chinos, mitigable solo con el filtro `tw_filter/` (proxy `logit_bias` o gramática GBNF, esta última con una penalización de velocidad del 32,50 %).
- Requiere `llama.cpp` b12973 o posterior (`qwen4exp`); versiones anteriores pueden no cargar los tensores Q1_0 ni la cabeza MTP.
- La licencia Apache-2.0 permite uso comercial, pero la ausencia de salvaguardas hace desaconsejable su despliegue en producción orientada a usuarios finales sin una capa de moderación externa.
- No se documentan sesgos específicos ni evaluación de robustez más allá de la prueba de rechazo con 32 prompts.
- El contexto máximo no se especifica; el ejemplo usa 8K, por lo que no debe asumirse una ventana mayor sin verificación.

## Enlaces

- Repositorio Hugging Face: https://huggingface.co/Jakevin/Qwen4-35B-A3B-uncensored-SpeedD3-GGUF
- Modelo base (abliterado, GGUF): https://huggingface.co/Jakevin/Qwen4-35B-A3B-uncensored-GGUF
- Modelo original de Qwen: https://huggingface.co/Qwen/Qwen4-35B-A3B
- Colección de la familia Speed-D3: https://huggingface.co/collections/Jakevin/qwen4-35b-a3b-speed-d3-and-uncensored-6b1524ee55c6efc2c736e346
