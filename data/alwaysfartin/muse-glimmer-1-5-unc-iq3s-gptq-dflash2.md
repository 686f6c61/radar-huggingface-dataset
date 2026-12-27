# AlwaysFartin/Muse-Glimmer-1.5-Unc-IQ3S-GPTQ-DFlash2

## Resumen

Muse-Glimmer-1.5-Unc-IQ3S-GPTQ-DFlash2 es una cuantización en formato `.rad` (contenedor de Radiance) del modelo Muse-Glimmer 1.5-30B Uncensored, publicada por el usuario AlwaysFartin. El objetivo declarado es ejecutar un modelo de 30B parámetros con decodificación especulativa y torre de visión completa en una única GPU de consumo de 16 GiB de VRAM (medido sobre una AMD RX 907 XT, gfx1201), manteniendo la arquitectura `museglimmer` del checkpoint original.

El paquete integra varias piezas en un solo archivo: pesos de atención y MLP cuantizados a 3 bits con GPTQ y trellis (MLP calibrado con Hessianes de un dataset específico), cabeza LM y embeddings en int8 por grupo de 128, la torre de visión en int8 (609 tensores, 1,82 GiB) y la cabeza borradora DFlash2 de Meta para decodificación especulativa. El modelo base sin censura proviene de OpenUncensored, que aplica una ablación direccional de rango 1 sobre 104 tensores (`o_proj` y `down_proj` en las capas 0-51) para eliminar rechazos.

Es relevante porque demuestra un flujo de cuantización y despliegue pensado para hardware de consumo (16 GiB) con ventana de servicio de hasta 262.144 tokens y caché de prefijo funcional, con métricas publicadas de decodificación (~100-110 t/s) y prefill (~2,8k t/s). El repositorio ocupa 17,3 GB y se publica bajo licencia Apache 2.0.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer `museglimmer` (arquitectura del checkpoint base Muse-Glimmer 1.5-30B) |
| Parametros totales | 30B (según nombre del modelo base; número exacto no disponible) |
| Parametros activos | no disponible (no se indica que sea MoE) |
| Longitud de contexto | Hasta 262.144 tokens de ventana servida (medido con desktop en iGPU; 209.424 con compositor en dGPU) |
| Tipos de cuantizacion | GPTQ u3 trellis (atención sin calibrar, MLP calibrado), RTN i8 g128 (LM head, embeddings, torre de visión), RTN u2/zero-u8 (cabeza borradora) |
| Idiomas soportados | no disponibles |
| Licencia | apache-2.0 |
| Formato de pesos | `.rad` (contenedor Radiance 2, RAD2), ~16,08 GiB |

## Arquitectura y entrenamiento

El modelo base es Muse-Glimmer 1.5-30B, con su arquitectura `museglimmer` y una variante "assistant" de meta-models que aporta la cabeza borradora DFlash2. La cuantización publicada combina: atención en GPTQ u3 con trellis (`tcq=16`, `fwht128`, ganancia 1.12, sin calibrar), MLP (gate_up y down) en GPTQ u3 calibrado con Hessianes derivados del dataset `gostar77/muse-glimmer-30b-iq4r-v4-calibration`, LM head y embeddings en RTN i8 por grupo de 128 con `rule=search`, y la torre de visión en RTN i8 g128.

La modificación sin censura de OpenUncensored consiste en una ablación direccional de rango 1 que edita exactamente 104 tensores (`o_proj` y `down_proj`, capas 0-51) y deja el resto idéntico al BF16 de Meta, minimizando la deriva respecto a los Hessianes capturados. No se dispone de datos sobre el número de tokens de entrenamiento, la composición del dataset ni si hubo RLHF o DPO en el modelo base. El build fue producido con scripts incluidos en el repositorio (`rad-convert`, `rad-info`, verificación de shards safetensors y recibo `--plan-only`) y requiere Radiance ≥ 2.11.

## Capacidades

- Generación de texto y razonamiento de largo contexto (hasta 262.144 tokens servidos).
- Código: no hay evaluación específica publicada, pero el autor lo describe como modelo de producción en flotas ("fleet model").
- Visión: torre completa incluida en el archivo (609 tensores, 1,82 GiB); procesa imágenes en data-URI base64 (544² ≈ +363 tokens / 0,34 s de TTFT; 1200² ≈ +1851 tokens / 1,22 s).
- Soporte de multi-turno con caché de prefijo (chunk 2048 frente a intervalo de checkpoint 4096).
- Decodificación especulativa mediante la cabeza borradora DFlash2 de Meta (activa en los picos de 200+ t/s).
- Modo "uncensored" por ablación sobre el base OpenUncensored (eliminación de rechazos).
- Tool calling / function calling: no disponible (no documentado en la ficha).
- Capacidades de agente multi-paso: inferidas por el diseño de caché para turnos repetitivos, pero no documentadas como función explícita.

## Casos de uso

- Sesiones de agente con contexto largo: el diseño de caché de prefijo (0,30-0,62 s por turno repetido a 40-60k tokens frente a ~15 s sin la configuración de chunk 2048) lo hace adecuado para agentes que repiten contexto entre pasos.
- Procesamiento de documentos extensos: la ventana servida de hasta 262.144 tokens permite analizar libros, contratos o expedientes completos en una sola pasada sin trocear.
- Análisis de imágenes en escritorio local: la torre de visión integrada (1,65 GiB en RAM fijada + ~0,4 GiB de KV en tarjeta) permite describir o consultar imágenes en una GPU de 16 GiB, con preguntas de seguimiento sobre la misma imagen sin re-ejecutar el codificador (1,26 s).
- Inferencia local en estaciones con GPU AMD de 16 GiB (RX 907 XT): es el caso objetivo declarado, permitiendo un 30B en una única tarjeta de consumo con `placement: all_vram`.
- Generación creativa sin filtros: la ablación de rechazos del base permite generar contenido que modelos alineados rechazan; aplicable en entornos controlados donde se asume el riesgo editorial.
- Búsqueda y recuperación aumentada (RAG) con caché de prefijo: el reuso de checkpoints de prefijo reduce la latencia de consultas repetidas sobre la misma base documental.
- Asistente de investigación técnica de jornada completa: `weights-disk-tier: true` y la gestión de KV en tarjeta permiten mantener sesiones largas con 413 rápido (0,01 s) ante peticiones fuera de ventana en lugar de degradación lenta.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible.

Métricas de rendimiento propias del despliegue (RX 907 XT, gfx1201):

| Metrica | Valor |
|---|---|
| Decodificación | ~100-110 t/s de mediana; picos de 200+ t/s en contexto corto (DFlash2 activa) |
| Prefill | ~2,8k t/s en frío a 8k; 41k en frío en 16,3 s |
| Turnos repetidos | 0,30-0,62 s a 40-60k de contexto (hits de prefijo con chunk 2048) |
| Ventana servida | 209.424 tokens con compositor en dGPU; 262.144 con escritorio en iGPU (KV medido: 272.064) |
| Imágenes | 544²: +363 tokens / 0,34 s TTFT; 1200²: +1851 tokens / 1,22 s; 6/6 en prueba de hecho plantado |
| Coste de visión | Prefill y decodificación de texto idénticos; torre 1,65 GiB en RAM fijada + ~0,4 GiB de KV en tarjeta |

## Requisitos de hardware

- VRAM: 16 GiB de VRAM mínimos; los pesos estáticos ocupan ~11,9 GiB en tarjeta.
- RAM del sistema: ~8 GiB para embeddings y borrador, más 1,65 GiB fijados si se usa la torre de visión.
- GPU recomendadas: objetivo declarado AMD RX 907 XT (gfx1201); otras GPUs de 16 GiB o más no están validadas en la documentación.
- Consumer GPU: el propio nombre y los tags (`rx-9070-xt`, `16gb-vram`) indican compatibilidad con una GPU de consumo de 16 GiB.
- Despliegue: motor Radiance ≥ 2.11 (plan de arranque idéntico medido en 2.11.0 y 2.13.0); no se documenta soporte de vLLM, llama.cpp, Ollama ni TGI.
- Configuración medida: `placement: all_vram`, `max-model-len: 262144`, `kv-cache-dtype: i8`, `max-num-batched-tokens: 2048` (mitad del intervalo de checkpoint), `checkpoint-interval: 4096`, `weights-disk-tier: true`.
- Latencia y throughput: ~100-110 t/s en decodificación, ~2,8k t/s de prefill en frío a 8k, 0,30-0,62 s por turno repetido a 40-60k de contexto.
- Quirks del motor: la ventana servida es el número de tokens KV en tarjeta (sin nivel de KV en host); las peticiones fuera de ventana se rechazan con 413 en 0,01 s. Un arranque concurrente con residuos del driver puede colapsar la ventana (de 272.064 a 31.824 tokens) con la misma configuración.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Rendimiento publicado | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| Muse-Glimmer 1.5-30B Unc-IQ3S-GPTQ-DFlash2 (esta ficha) | 30B | Hasta 262.144 tokens | ~100-110 t/s decode, ~2,8k t/s prefill (RX 907 XT) | apache-2.0 | Hugging Face (.rad, 17,3 GB) |
| OpenUncensored/Muse-Glimmer-1.5-30B-Uncensored (base) | 30B | no disponible | no disponible | no disponible | Hugging Face |
| meta-models/Muse-Glimmer-1.5-30B-assistant (base) | 30B | no disponible | no disponible | no disponible | Hugging Face |

No se dispone de datos de otros modelos comparables de la misma categoría en la información proporcionada.

## Limitaciones y advertencias

- Modelo "uncensored" por ablación: se han eliminado los rechazos, lo que implica mayor riesgo de contenido inapropiado o peligroso; el control editorial debe recaer en la aplicación.
- Riesgo de alucinación: no se han publicado evaluaciones de calidad, veracidad ni benchmarks; no hay datos para estimar la tasa de alucinación.
- Idiomas soportados no documentados: no se garantiza el rendimiento multilingüe.
- Visión limitada en este build: solo acepta imágenes en data-URI base64; se rechazan URLs remotas y partes `{"type":"image"}`.
- Compatibilidad de motor restringida: requiere Radiance ≥ 2.11; no hay instrucciones para vLLM, llama.cpp, Ollama ni TGI.
- Riesgo de degradación de ventana en arranque: residuos del driver pueden reducir la ventana KV drasticamente (caso medido: 272.064 → 31.824 tokens); hay que revisar la línea de KV del recibo de arranque.
- Ajuste necesario de `max-num-batched-tokens`: con 4096 (igual al intervalo de checkpoint) no se almacenan checkpoints de prefijo reutilizables y cada turno repetido a 40k cuesta ~15 s; debe usarse 2048.
- Calibración solo del MLP: la atención está sin calibrar, lo que puede afectar la calidad frente a una cuantización calibrada completa.
- Licencia Apache 2.0 en este paquete; las licencias y restricciones de los modelos base no están documentadas en la información disponible y deben verificarse por separado antes de uso comercial.
- Repositorio sin descargas ni likes (0/0); el pipeline no está especificado y la validación comunitaria es nula.

## Enlaces

- Hugging Face: https://huggingface.co/AlwaysFartin/Muse-Glimmer-1.5-Unc-IQ3S-GPTQ-DFlash2
- Modelo base sin censura: https://huggingface.co/OpenUncensored/Muse-Glimmer-1.5-30B-Uncensored
- Modelo base asistente: https://huggingface.co/meta-models/Muse-Glimmer-1.5-30B-assistant
- Dataset de calibración: https://huggingface.co/datasets/gostar77/muse-glimmer-30b-iq4r-v4-calibration
- Radiance (motor): https://huggingface.co/stilldeadcode/radiance
