# Duckets/Qwen4-35B-A3B-Splash-8bit

## Resumen

Qwen4-35B-A3B-Splash-8bit es un empaquetado cuantizado en 8 bits del modelo Qwen4-35B-A3B, un transformer de tipo mezcla de expertos (MoE) multimodal desarrollado por el equipo Qwen (Alibaba). Este paquete concreto lo publica el usuario Duckets bajo el identificador `Duckets/Qwen4-35B-A3B-Splash-8bit` y está pensado para su uso con el motor de inferencia Splash, que implementa decodificación especulativa con un modelo borrador dedicado (DFlash2 de RadixArk). El modelo resuelve el problema de servir un MoE grande y multimodal en hardware con recursos limitados mediante cuantización MXFP8 (8,312 bits por peso) sobre el checkpoint BF16 oficial.

La arquitectura es MoE con 40 capas, 256 expertos y 8 expertos activos por token, además de una torre de visión con 333 claves en el checkpoint. El repositorio ocupa 58,2 GB repartidos en 12 shards, con 55.964.637.075 parámetros totales según los safetensors. La licencia es Apache-2.0, heredada del modelo fuente.

Su relevancia actual radica en que permite ejecutar un modelo multimodal de gran tamaño con decodificación especulativa en el ecosistema MLX (Apple Silicon), con un rendimiento medido de 140,9 tokens por segundo en decodificación en streaming. Es, por tanto, una pieza orientada a despliegue práctico más que a investigación de arquitecturas nuevas.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer MoE multimodal (qwen4_moe), 40 capas, 256 expertos, 8 activos por token |
| Parametros totales | 55.964.637.075 |
| Parametros activos | 8 expertos por token (valor exacto de parametros activos no disponible) |
| Longitud de contexto | no disponible |
| Tipos de cuantizacion | MXFP8 (8,312 bits por peso), grupo 32; existe una variante de 4 bits del mismo pipeline |
| Idiomas soportados | no disponible |
| Licencia | Apache-2.0 (pesos sujetos a la licencia de Qwen; el borrador DFlash2 es de RadixArk) |
| Formato de pesos | safetensors (layout mlx_vlm, 12 shards, 2.449 claves de pesos) |

## Arquitectura y entrenamiento

El modelo base es un transformer de mezcla de expertos con 40 capas, 256 expertos y 8 expertos activos por token, con capacidad multimodal gracias a una torre de visión integrada en el checkpoint (333 claves de pesos de visión). Este paquete concreto se generó convirtiendo el checkpoint BF16 oficial `Qwen/Qwen4-35B-A3B` con mlx_vlm 0.8.1 y el parche `patch_qwen4_moe()` de Unsloth, y cuantizándolo a MXFP8. El layout sigue la convención de mlx_vlm: claves bajo `language_model.` y tensores de expertos apilados por capa en `switch_mlp`. No incluye pesos MTP (multi-token prediction); el paquete empareja su propio borrador externo.

La innovación técnica principal no está en el entrenamiento del modelo base, sino en el pipeline de despliegue: decodificación especulativa con el borrador `RadixArk/Qwen4-35B-A3B-Dflash2`, seleccionado automáticamente por Splash 1.7.6 para esta familia. El modelo base incorpora un modo de razonamiento configurable mediante la plantilla del propio modelo, con niveles low, high, xhigh y off (sin nivel medium). La temperatura de muestreo por defecto de la familia es 1,0, con top_p 0,95 y top_k 20. No se dispone de información sobre el número de tokens de entrenamiento ni sobre la composición del dataset o las fases de RLHF/DPO del modelo original.

## Capacidades

- Generación de texto y razonamiento con modo de esfuerzo configurable (low, high, xhigh, off).
- Capacidad multimodal: procesamiento de imágenes mediante la torre de visión incluida (probada con una sonda de visión correcta según la model card).
- Razonamiento matemático: la model card reporta una batería matemática con 391 aciertos sobre 13 (formato de la prueba no detallado).
- Decodificación especulativa integrada mediante borrador DFlash2, con aceleración de la generación.
- Soporte de decodificación en streaming (140,9 tok/s medidos sobre 400 tokens).
- Capacidades multilingües: no disponibles en la información proporcionada.
- Soporte de tool calling / function calling: no disponible en la información proporcionada.
- Soporte de agentes y razonamiento multi-paso: no disponible explícitamente, aunque la model card menciona el uso con arneses de agente (p. ej. Hermes).

## Casos de uso

- Despliegue local en Apple Silicon: gracias al formato MLX y a la cuantización MXFP8, el modelo puede servirse en equipos con memoria unificada suficiente mediante `splash serve --model Duckets/Qwen4-35B-A3B-Splash-8bit`, sin necesidad de GPUs de datacenter.
- Asistente multimodal en escritorio: la torre de visión permite procesar imágenes junto con texto, útil para aplicaciones de análisis de capturas, documentos escaneados o interfaces gráficas.
- Razonamiento matemático asistido: el modo de esfuerzo xhigh permite activar cadenas de razonamiento largas para problemas de cálculo o demostraciones, ajustando el coste computacional según la tarea.
- Generación de texto en streaming de baja latencia: con 140,9 tok/s medidos, es adecuado para interfaces conversacionales que requieren respuesta progresiva.
- Prototipado de agentes con arnés externo: la model card documenta su uso con arneses tipo Hermes, aunque advierte de un posible bucle de repetición en sesiones largas con el serve DFlash.
- Evaluación comparativa de cuantizaciones: al existir una variante de 4 bits del mismo pipeline, sirve para medir el compromiso entre calidad y velocidad en despliegues MLX.
- Servicio local con decodificación especulativa: útil para equipos que quieran experimentar con borradores DFlash2 sin montar infraestructura de GPU dedicada.

## Benchmarks y rendimiento

| Metrica | Resultado | Contexto |
|---|---|---|
| Carga de pesos | 27,6 s | Prueba en vivo con Splash 1.7.6, 2026-12-04 |
| Bateria matematica | 391 / 13 correctos | Formato de la prueba no detallado en la model card |
| Sonda de vision | correcta | Prueba en vivo, 2026-12-04 |
| Decodificacion en streaming | 140,9 tok/s | Sobre 400 tokens, con especulacion activa (684 borradores, 268 aceptados) |
| Decodificacion (paquete 4 bits, referencia) | 194,6 tok/s | Misma prueba, paquete de 4 bits del mismo pipeline |

No se han publicado resultados de benchmarks estandar (MMLU, HumanEval, GSM8K) en la información disponible.

## Requisitos de hardware

- VRAM/memoria estimada: el repositorio pesa 58,2 GB en MXFP8; se necesita al menos esa cantidad de memoria unificada o VRAM, más margen para el borrador DFlash2 y el contexto.
- GPU recomendadas: el formato es MLX, por lo que el hardware objetivo son chips de Apple Silicon (series M con memoria unificada amplia). No se documenta soporte para A100, H100 ni RTX 4090 en esta información.
- ¿Cabe en GPU de consumo? No hay datos que confirmen compatibilidad con GPUs de consumo tipo RTX; el paquete está diseñado para MLX.
- Opciones de despliegue: Splash 1.7.6 o superior (standalone). LM Studio con su pack Splash 1.7.4 no incluye la familia `qwen4_moe`, por lo que el paquete no se puede seleccionar ahí todavía; se espera compatibilidad cuando LM Studio actualice su pack. El motor MLX de LM Studio aún no carga las etiquetas `qwen4_moe` de este paquete.
- Latencia y throughput: 140,9 tok/s en decodificación en streaming con especulación activa; carga de pesos en 27,6 s (mediciones de la model card).

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Cuantizacion | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| Duckets/Qwen4-35B-A3B-Splash-8bit | 55,96 B (MoE, 8 activos) | no disponible | MXFP8 | Apache-2.0 | Hugging Face, Splash |
| Duckets/Qwen4-35B-A3B-Splash-4bit | mismo modelo base | no disponible | 4 bits | Apache-2.0 | Hugging Face, Splash |
| Qwen/Qwen4-35B-A3B (base) | 55,96 B (MoE, 8 activos) | no disponible | BF16 | Apache-2.0 | Hugging Face |

No se dispone de datos de rendimiento comparativos entre estas variantes más allá del throughput de decodificación (140,9 tok/s en 8 bits frente a 194,6 tok/s en 4 bits).

## Limitaciones y advertencias

- El paquete no incluye pesos MTP; depende de un borrador externo (DFlash2) para la decodificación especulativa.
- Con arneses de agente que reinyectan el razonamiento previo en el historial (p. ej. Hermes), las sesiones largas con el serve DFlash pueden entrar en un bucle de repetición dentro del bloque de razonamiento (verificado el 2026-12-04). El serve GGUF del mismo modelo con MTP habilitado no muestra este comportamiento.
- No se puede seleccionar en LM Studio con el pack Splash 1.7.4, que no incluye la familia `qwen4_moe`; requiere Splash standalone 1.7.6 o superior.
- El motor MLX de LM Studio aún no carga las etiquetas `qwen4_moe` de este paquete; se espera con mlx-vlm 0.8.3 o posterior.
- La model card advierte de que una copia parcheada del borrador (`is_causal: false`, `num_target_layers: 40`) ralentiza los ciclos de borrador/verificación de Splash; debe usarse el borrador RadixArk sin parchear.
- Riesgo de alucinación y sesgos: no documentados en la información disponible.
- Idiomas soportados: no disponibles.
- Restricciones de licencia: Apache-2.0 para el paquete, pero los pesos conservan la licencia de Qwen y el borrador DFlash2 es de RadixArk; conviene revisar ambas para uso comercial.

## Enlaces

- Repositorio Hugging Face: https://huggingface.co/Duckets/Qwen4-35B-A3B-Splash-8bit
- Variante de 4 bits: https://huggingface.co/Duckets/Qwen4-35B-A3B-Splash-4bit
- Modelo base: https://huggingface.co/Qwen/Qwen4-35B-A3B
- Borrador DFlash2: https://huggingface.co/RadixArk/Qwen4-35B-A3B-Dflash2
- Paquete MLX de referencia: https://huggingface.co/Duckets/Qwen4-35B-A3B-MLX-mxfp4
