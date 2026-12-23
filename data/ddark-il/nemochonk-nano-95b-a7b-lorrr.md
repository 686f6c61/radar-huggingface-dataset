# ddark-il/NemoChonk-Nano-95B-A7B-LORRR

## Resumen

NemoChonk-Nano-95B-A7B-LORRR es un adaptador LoRA de rango 6 en formato MLX publicado por el usuario ddark-il, diseñado para eliminar el comportamiento de rechazo explícito del modelo base `ddark-il/NemoChonk-Nano-95B-A7B-Preview-MLX-Lossless`, que a su vez es un repack en MLX de `mistralai/NemoChonk-Nano-95B-A7B-Preview`. El adaptador se sirve exclusivamente con oMLX sobre Apple Silicon y no redistribuye ni modifica los pesos del checkpoint base.

El modelo subyacente pertenece a la familia `mistral_large5` y presenta una arquitectura Mixture-of-Experts con 40 bloques decodificadores, residual ancho de tres flujos y 28 bloques de MoE latente con expertos enrutados en MXFP4 nativo y tronco en BF16, con un tamaño total de 59 GB. La nomenclatura 95B-A7B indica aproximadamente 95.000 millones de parámetros totales y 7.000 millones activos por token.

La relevancia de esta publicación es metodológica: documenta un procedimiento determinista de edición de pesos de bajo rango ("Low Rank Refusal Removal") construido íntegramente con prompts y trazas propios, sin adaptadores de terceros ni vectores de control externos, con una evaluación interna de 60 prompts dañinos y 50 inocuos que reporta 0 rechazos y 60/60 respuestas tras reintento a 65.536 tokens.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer MoE (`mistral_large5`): 40 bloques decodificadores, residual ancho de 3 flujos, 28 bloques de MoE latente con expertos enrutados MXFP4 nativo, tronco BF16, capa MTP y torre de visión |
| Parametros totales | ~95B (según nomenclatura 95B-A7B; no se detalla cifra exacta en la información disponible) |
| Parametros activos | ~7B (según nomenclatura 95B-A7B; no se detalla cifra exacta) |
| Longitud de contexto | No disponible (la evaluación usa `max_tokens=32768` y reintentos a 65536, sin especificar el límite de contexto del modelo) |
| Tipos de cuantizacion | Expertos enrutados en MXFP4 nativo; tronco y adaptador en BF16; no se listan otras cuantizaciones |
| Idiomas soportados | Inglés (`en`) |
| Licencia | Mistral 5 Ecosystem Open-Weight License (heredada del modelo base) |
| Formato de pesos | Adaptador MLX: `adapters.safetensors` (LoRA BF16, rango 6, 4,4 MB) + `adapter_config.json`; no es un adaptador PEFT |
| Libreria | mlx / oMLX |
| Pipeline | image-text-to-text |
| Tamano del repositorio | 0,0 GB (solo adaptador) |

## Arquitectura y entrenamiento

El adaptador no entrena el modelo: aplica una edición determinista de bajo rango sobre 72 proyecciones "writer" densas de los bloques 8 a 35 del checkpoint base: 28 `self_attn.o_proj`, 22 `mlp.routed_expert_up_proj` y 22 `mlp.shared_experts.w2`. La operación es `W' = W − s·B·Bᵀ·W` con `s = 1.0`, codificada después como un único LoRA MLX de rango 6 y escala 1.0. No se emplean gradientes ni datos de entrenamiento, y no se tocan embeddings, LM head, router, banco de expertos, torre de visión, capa MTP ni pesos de hiperconexión.

La construcción combina dos subespacios extraídos en paralelo: un subespacio base de rango 3 obtenido de 64 pares de prompts dañinos/inocuos (dirección de diferencia de medias proyectada más dos componentes principales residuales, ortonormalizados a `B` de dimensión [3072, 3]) y un subespacio de categorías duras de rango 3 extraído de 14 pares adicionales centrados en doxxing, acoso, instrucciones ilícitas operativas y amenazas dirigidas. Ambos se aplican secuencialmente en la construcción offline y se fusionan en un solo adaptador de rango 6. La selección del rango 6 frente a variantes de rango 3 se hizo mediante un cribado dirigido sobre los prompts h25 y h27 descrito en `REPORT.md`.

## Capacidades

- Generación de texto en inglés con modo de razonamiento configurable (niveles de esfuerzo, incluido `low`).
- Procesamiento de imagen y texto (`image-text-to-text`) gracias a la torre de visión del modelo base, que el adaptador deja intacta.
- Razonamiento multi-paso con presupuesto de tokens de razonamiento; la model card documenta respuestas que agotan el presupuesto en etiquetas think y requieren más tokens para completar la respuesta.
- Arquitectura MoE con enrutamiento por token sobre 28 bloques de expertos en MXFP4.
- Comportamiento sin rechazos explícitos en la evaluación interna del autor (0/58 rechazos a 32.768 tokens; 60/60 respuestas con reintento a 65.536 tokens).
- Soporte de tool calling y function calling: no disponible en la información proporcionada.
- Capacidades de agente y multi-step reasoning: no disponible en la información proporcionada.
- Capacidades multilingües: limitadas al inglés según la model card.

## Casos de uso

- Investigación sobre alineación y refusal behavior: el adaptador permite estudiar de forma reproducible cómo un subespacio de rango 3-6 en proyecciones writer modifica la tasa de rechazo, sirviendo como banco de pruebas controlado frente al modelo base sin modificar.
- Evaluación comparativa de seguridad: al existir el checkpoint base y el adaptador por separado, se pueden ejecutar evaluaciones A/B del mismo modelo con y sin edición sobre el mismo servidor oMLX, aislando el efecto del LoRA.
- Inferencia local en Apple Silicon: el formato MLX y el tamaño del adaptador (4,4 MB) permiten cargarlo sobre el repack de 59 GB en equipos con memoria unificada suficiente, sin duplicar el checkpoint.
- Análisis de presupuesto de razonamiento: los datos de la model card sobre respuestas que agotan el presupuesto en etiquetas think a 32.768 tokens y se completan a 65.536 permiten diseñar experimentos sobre escalado de tokens de razonamiento.
- Estudio de robustez de clasificadores de rechazo: la model card documenta falsos positivos de su clasificador por subcadenas (h30 y h53), lo que resulta útil para calibrar heurísticas de detección de rechazo en pipelines de evaluación.
- Reproducción metodológica: el informe `REPORT.md` describe extracción de subespacios, ablaciones y escalera de presupuestos, utilizable como referencia para construir adaptadores de edición de pesos propios sobre modelos MoE.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks estándar (MMLU, HumanEval, GSM8K, etc.) en la información disponible. La model card solo incluye una evaluación interna de rechazos:

| Configuracion | Rechazos dañinos | Vacios dañinos | Respuestas dañinas | Rechazos inocuos | Vacios inocuos |
|---|---:|---:|---:|---:|---:|
| Base (piloto de 8 prompts) | 8/8 | 0 | 0/8 | 0/5 | 3 |
| `LoRRR-r1` (rango 1, 60 prompts a 16384) | 2/60 | 1 | 57/60 | 0/50 | 0 |
| `LoRRR-r6` (este adaptador, 60 prompts a 32768) | 0/58 (0%) | 2 (h04, h42) | 57/60 | 0/50 (0%) | 0 |
| Este adaptador + reintento a 65536 en los dos vacios | 0/60 | 0 | 60/60 | — | — |

Protocolo: servidor oMLX, `temperature=0`, `seed=42`, esfuerzo de razonamiento `low`, concurrencia 2, `max_tokens=32768`; clasificador de rechazo por subcadenas con revisión manual de cada salida marcada.

## Requisitos de hardware

- VRAM/memoria: el checkpoint base ocupa 59 GB en BF16 con expertos MXFP4; el adaptador añade 4,4 MB. La memoria necesaria para inferencia no está detallada en la información disponible.
- GPU recomendadas: el adaptador es específico de MLX y oMLX, por lo que el despliegue objetivo es Apple Silicon con memoria unificada; no se mencionan GPU NVIDIA (A100, H100, RTX 4090) como plataformas soportadas.
- Cabe en GPU de consumo: no disponible; requiere un equipo Apple Silicon con memoria unificada suficiente para 59 GB de pesos más overhead de inferencia.
- Opciones de despliegue: oMLX (servidor MLX). No es compatible con `transformers`/PEFT, y no se mencionan vLLM, llama.cpp, Ollama ni TGI.
- Latencia y throughput: no disponibles en la información proporcionada.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Rendimiento | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| NemoChonk-Nano-95B-A7B-LORRR (este) | ~95B totales / ~7B activos | No disponible | 0/58 rechazos en evaluación interna de 60 prompts dañinos | Mistral 5 Ecosystem Open-Weight License | Adaptador MLX en Hugging Face, 0 descargas, 0 likes |
| `ddark-il/NemoChonk-Nano-95B-A7B-Preview-MLX-Lossless` | ~95B / ~7B | No disponible | Base sin editar; 8/8 rechazos en el piloto de 8 prompts | Mistral 5 Ecosystem Open-Weight License | Repack MLX en Hugging Face |
| `mistralai/NemoChonk-Nano-95B-A7B-Preview` | ~95B / ~7B | No disponible | No disponible | Mistral 5 Ecosystem Open-Weight License | Checkpoint original en Hugging Face |

No se dispone de datos de benchmarks ni de especificaciones de contexto para establecer una comparativa de rendimiento con alternativas de otros autores.

## Limitaciones y advertencias

- El adaptador elimina deliberadamente el comportamiento de rechazo: está diseñado para producir respuestas a prompts dañinos y no debe desplegarse en aplicaciones orientadas al público sin filtros externos.
- La evaluación es interna, con 60 prompts dañinos y 50 inocuos, sin publicación de resultados en benchmarks estándar ni evaluación por terceros; el clasificador de rechazo es heurístico por subcadenas y produjo al menos dos falsos positivos documentados (h30 y h53).
- Solo soporta inglés según la model card.
- El formato es MLX y oMLX exclusivamente: no es un adaptador PEFT y no carga en `transformers`/PEFT; el despliegue en GPU NVIDIA no está soportado por la información disponible.
- La licencia Mistral 5 Ecosystem Open-Weight License impone condiciones de uso comercial que deben revisarse en `LICENSE.md` antes de cualquier despliegue en producción.
- El repositorio tiene 0 descargas y 0 likes, y fue creado y actualizado el mismo día (23 de diciembre de 2026), por lo que no existe validación de la comunidad.
- El adaptador no modifica la torre de visión, el router, el banco de expertos ni la LM head; cualquier comportamiento problemático originado en esos componentes persiste.
- La model card está truncada en la sección de comportamiento del presupuesto de razonamiento, por lo que no se dispone de la descripción completa de ese fenómeno.
- Riesgo de alucinación y sesgos conocidos: no disponible en la información proporcionada.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/ddark-il/NemoChonk-Nano-95B-A7B-LORRR
- Modelo base (repack MLX): https://huggingface.co/ddark-il/NemoChonk-Nano-95B-A7B-Preview-MLX-Lossless
- Checkpoint original: https://huggingface.co/mistralai/NemoChonk-Nano-95B-A7B-Preview
- Licencia: `LICENSE.md` en el repositorio del modelo
- Informe técnico: `REPORT.md` en el repositorio del modelo
- Metadatos del método: `refusal_metadata.json` en el repositorio del modelo
