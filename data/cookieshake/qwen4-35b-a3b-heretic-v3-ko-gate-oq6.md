# cookieshake/Qwen4-35B-A3B-Heretic-v3-KO-Gate-oQ6

## Resumen

Qwen4-35B-A3B-Heretic-v3-KO-Gate-oQ6 es una conversión al formato MLX del modelo pbomaster/Qwen4-35B-A3B-Heretic-v3-KO-Gate, un fine-tune "abliterated" (sin comportamiento de rechazo) del Qwen4-35B-A3B. Lo publica el usuario cookieshake y está pensado exclusivamente para ejecutarse en Apple Silicon mediante oMLX, no en mlx-lm estándar.

El modelo parte de una arquitectura MoE (mezcla de expertos) con 35B parámetros nominales y 3B activos por token, según indica el propio nombre. Sin embargo, el recuento real de pesos en safetensors asciende a 55.964.637.075 parámetros, una discrepancia que conviene tener en cuenta al planificar el despliegue. El repo ocupa 48 GB y la cuantización es de 6 bits (oQ6, precisión mixta).

Su relevancia es muy limitada y específica: se trata de una conversión de nicho, con cero descargas y cero likes en el momento de la consulta, orientada a Macs con 96 GB o más de memoria unificada. La model card advierte explícitamente de que la generación no ha sido verificada porque en un Mac de 64 GB oMLX rechaza cargarlo (56 GB proyectados frente a un techo Metal de 52 GB).

## Especificaciones técnicas

| Parámetro | Valor |
|---|---|
| Arquitectura | MoE (qwen4_moe), transformer con mezcla de expertos |
| Parámetros totales | 55.964.637.075 (según safetensors); 35B nominales según el nombre |
| Parámetros activos | 3B (según el nombre A3B) |
| Longitud de contexto | no disponible |
| Tipos de cuantización | 6 bits (oQ6, precisión mixta); existe un build oQ4 del mismo pipeline |
| Idiomas soportados | coreano (ko) |
| Licencia | Apache 2.0 |
| Formato de pesos | safetensors para MLX (oMLX); incluye tensores específicos como `ngram_embedding.weight_scale` |

## Arquitectura y entrenamiento

El modelo base es un transformer con arquitectura de mezcla de expertos (MoE) de la familia Qwen4, con 35B parámetros nominales y 3B activos por token. Sobre esa base, pbomaster aplicó un proceso de "abliteration" (eliminación del comportamiento de rechazo) etiquetado como Heretic v3, y posteriormente un ajuste orientado al coreano (sufijo KO-Gate). No se dispone de información sobre el volumen de tokens de entrenamiento, la composición del dataset ni si hubo RLHF o DPO.

La conversión realizada por cookieshake usa oMLX 0.8.5 con cuantización oQ de nivel 6: precisión mixta donde la sensibilidad de cada capa se mide contra un proxy uniforme de 4 bits. El resultado incorpora tensores propios de oMLX (`ngram_embedding.weight_scale`) que impiden cargarlo en mlx-lm estándar; es necesario usar oMLX con `trust_remote_code` activado, ya que el tokenizer incluye `tokenization_qwen4.py`, idéntico al del repo oficial de Qwen. No se documentan innovaciones adicionales como decodificación especulativa o atención lineal.

## Capacidades

- Generación de texto en coreano, idioma declarado como único soportado.
- Modelo "uncensored"/abliterated: el comportamiento de rechazo fue eliminado en el modelo upstream.
- Conversión MLX optimizada para inferencia en Apple Silicon vía oMLX.
- Soporte de tool calling: no disponible en la información proporcionada.
- Soporte de agentes y razonamiento multi-paso: no disponible en la información proporcionada.
- Capacidades de visión o audio: no disponible en la información proporcionada.
- Modo thinking: no disponible en la información proporcionada.

## Casos de uso

- Experimentación con modelos abliterated en local: investigadores que estudien el efecto de eliminar el comportamiento de rechazo pueden comparar este fine-tune con el Qwen4-35B-A3B original en un Mac con 96 GB o más.
- Procesamiento de texto en coreano en hardware Apple: el modelo declara soporte exclusivo de coreano, por lo que encaja en flujos de generación de texto en ese idioma ejecutados sobre memoria unificada.
- Evaluación de cuantización oQ6 frente a oQ4: al existir un build oQ4 verificado del mismo pipeline, sirve para medir la pérdida de calidad de la precisión mixta de 6 bits frente a 4 bits.
- Pruebas de integración con oMLX: desarrolladores que quieran validar el soporte de tensores específicos (`ngram_embedding.weight_scale`) y `trust_remote_code` en sus pipelines.
- Investigación sobre seguridad y alineación: analizar qué tipos de contenido genera un modelo sin rechazo en un idioma concreto, siempre en entornos controlados.
- Prototipado de asistentes de texto en coreano sobre Mac Studio: con 96 GB o más de memoria unificada, el modelo cabe y permite iterar sin GPU dedicada.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la información disponible. La model card solo indica que la generación no fue verificada en un Mac de 64 GB por falta de memoria (56 GB proyectados frente a 52 GB de techo Metal) y que el build oQ4 del mismo pipeline sí fue verificado.

## Requisitos de hardware

- VRAM/memoria unificada estimada: unos 56 GB proyectados para la carga en oMLX; el repo pesa 48 GB en disco.
- Hardware objetivo: Macs con 96 GB o más de memoria unificada (indicado explícitamente en la model card).
- En un Mac de 64 GB, oMLX rechaza cargar el modelo por superar el techo Metal de 52 GB.
- No cabe en GPUs de consumo tipo RTX 4090 (24 GB) ni en configuraciones de 32 o 48 GB.
- Despliegue: exclusivamente oMLX (versión 0.8.5 o superior); no carga en mlx-lm estándar.
- Latencia y throughput: no disponible en la información proporcionada.

## Comparativa con modelos similares

| Modelo | Parámetros | Contexto | Licencia | Disponibilidad |
|---|---|---|---|---|
| Qwen4-35B-A3B-Heretic-v3-KO-Gate-oQ6 (este) | 55,96B reales / 35B nominales, 3B activos | no disponible | Apache 2.0 | MLX (oMLX), coreano |
| pbomaster/Qwen4-35B-A3B-Heretic-v3-KO-Gate (base) | 35B nominales, 3B activos | no disponible | Apache 2.0 | Pesos originales del fine-tune |
| Build oQ4 del mismo pipeline | 35B nominales, 3B activos | no disponible | Apache 2.0 | MLX (oMLX), verificado |
| Qwen4-35B-A3B original | 35B nominales, 3B activos | no disponible | no disponible | Repo oficial de Qwen |

## Limitaciones y advertencias

- Modelo abliterated: el comportamiento de rechazo ha sido eliminado, lo que implica riesgo de generar contenido dañino o inapropiado sin filtros.
- Generación no verificada: el autor no pudo comprobar que el modelo funcione correctamente en el hardware objetivo.
- Requiere 96 GB o más de memoria unificada; inutilizable en la mayoría de equipos.
- Solo carga en oMLX con `trust_remote_code`; no es compatible con mlx-lm ni con ecosistemas CUDA (vLLM, TGI, llama.cpp).
- Idioma limitado al coreano; no se declara soporte de castellano ni de otros idiomas.
- Discrepancia entre los 35B nominales del nombre y los 55,96B reales de los safetensors, que puede afectar a las estimaciones de memoria.
- Riesgo de alucinación: no cuantificado en la información disponible.
- Licencia Apache 2.0 permite uso comercial, pero la ausencia de filtros de rechazo traslada al desplegador toda la responsabilidad sobre el contenido generado.
- Cero descargas y cero likes: no hay evidencia de uso en producción ni validación por la comunidad.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/cookieshake/Qwen4-35B-A3B-Heretic-v3-KO-Gate-oQ6
- Modelo base: https://huggingface.co/pbomaster/Qwen4-35B-A3B-Heretic-v3-KO-Gate
- oMLX (herramienta de cuantización y runtime): https://github.com/jundot/omlx
