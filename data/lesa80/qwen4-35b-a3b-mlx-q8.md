# lesa80/Qwen4-35B-A3B-MLX-Q8

## Resumen

Qwen4-35B-A3B-MLX-Q8 es una cuantización a 8 bits para Apple Silicon del modelo Qwen4-35B-A3B, una variante MoE multimodal (texto e imagen) de la familia Qwen. La conversión ha sido publicada por el usuario lesa80 en Hugging Face y emplea el framework MLX, optimizado para ejecutar modelos en hardware de Apple (chips M-series) con memoria unificada. El modelo base mantiene la arquitectura mixture-of-experts con 3 mil millones de parámetros activos por token, lo que permite un buen equilibrio entre calidad y velocidad de inferencia.

La cuantización usa esquema affine de 8 bits para los pesos de texto y conserva los pesos del codificador de visión en BF16, además de los expertos MoE, los embeddings n-gram y la cabecera MTP (multi-token prediction) incluida en el directorio `mtp/`. Esto la convierte en una opción interesante para quienes quieren ejecutar un modelo multimodal con razonamiento y visión en un Mac con suficiente memoria unificada.

La verificación de inferencia (texto e imagen) se ha realizado en un Apple M5 Max con MLX-VLM 0.8.2 y vMLX 1.6.88. La decodificación MTP requiere soporte en tiempo de ejecución para la arquitectura `qwen4_moe`, por lo que es necesario usar versiones actualizadas de estas librerías. El modelo se distribuye bajo licencia Apache-2.0, lo que permite uso comercial sin restricciones relevantes.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer MoE multimodal (arquitectura qwen4_moe) con codificador de visión y cabecera MTP |
| Parametros totales | 55.964.637.075 (según safetensors del repo); 58,56 GiB de pesos en la cuantización |
| Parametros activos | 3B por token (indicado por la convención de nomenclatura A3B; no disponible el dato exacto en la model card) |
| Longitud de contexto | no disponible |
| Tipos de cuantizacion | 8-bit affine (MLX) para pesos de texto; BF16 para codificador de visión y cabecera MTP |
| Idiomas soportados | no disponible |
| Licencia | Apache-2.0 |
| Formato de pesos | safetensors (MLX) |

## Arquitectura y entrenamiento

El modelo base, Qwen4-35B-A3B, es un transformer mixture-of-experts multimodal: combina un codificador de visión para procesar imágenes con un bloque de lenguaje MoE en el que, de los aproximadamente 35 mil millones de parámetros, solo unos 3 mil millones se activan por token. Esta cuantización conserva además los embeddings n-gram, una técnica que puede usarse para acelerar la decodificación mediante predicción de n-gramas, y una cabecera MTP (multi-token prediction) en BF16 almacenada en el directorio `mtp/`, que permite decodificación especulativa de varios tokens por paso si el runtime lo soporta.

La cuantización de lesa80 aplica un esquema affine de 8 bits a los pesos de lenguaje mediante MLX, manteniendo en BF16 las partes más sensibles a la precisión (visor y MTP head). No se dispone de información sobre los datos de entrenamiento del modelo base (número de tokens, composición del corpus, RLHF/DPO) en la documentación proporcionada.

## Capacidades

- Comprensión y generación de texto conversacional (pipeline image-text-to-text, tags de conversación).
- Comprensión de imágenes (vision): el codificador de visión se conserva en BF16, con inferencia de texto e imagen verificada con MLX-VLM.
- Decodificación acelerada mediante MTP (multi-token prediction), sujeta a soporte del runtime para `qwen4_moe`.
- Predicción especulativa vía embeddings n-gram conservados en la conversión.
- Ejecución optimizada en Apple Silicon mediante MLX, MLX-VLM y vMLX.
- Capacidades de tool calling, agentes, razonamiento y matemáticas: no disponible (no documentadas en la model card).

## Casos de uso

- Chat multimodal local en Mac: ejecutar conversaciones con entrada de texto e imágenes íntegramente en un Apple Silicon con memoria unificada, sin depender de la nube, gracias a la conversión MLX verificada en M5 Max.
- Análisis de documentos con imágenes: extraer información de capturas, gráficos o PDFs escaneados usando el codificador de visión en BF16, que mantiene precisión en la parte visual.
- Generación de texto con alta calidad y coste computacional bajo: al activar solo ~3B de parámetros por token, la inferencia es rápida en portátiles de gama alta, adecuada para asistentes personales locales.
- Experimentación con decodificación especulativa: la cabecera MTP y los embeddings n-gram permiten probar técnicas de aceleración de generación multi-token en entornos de investigación con vMLX.
- Prototipado de aplicaciones multimodales en local: integración con MLX-VLM 0.8.2 para construir demos de visión y lenguaje sin GPU dedicada.
- Base para fine-tuning posterior en Apple Silicon: al conservar la estructura completa del modelo (expertos MoE, embeddings), sirve como punto de partida para adaptaciones ligeras con MLX.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible.

## Requisitos de hardware

- Memoria necesaria: los pesos ocupan 58,56 GiB, por lo que se necesita un Apple Silicon con al menos 64 GB de memoria unificada para ejecutarlo con holgura (con 48 GB sería muy ajustado e inviable en la práctica).
- Hardware verificado: Apple M5 Max con MLX-VLM 0.8.2 y vMLX 1.6.88, usando el launcher de compatibilidad incluido en el repo.
- No cabe en GPUs de consumo típicas (RTX 4090 con 24 GB): el formato es MLX, específico de Apple Silicon, y el tamaño supera ampliamente la VRAM de tarjetas de consumo.
- Despliegue: MLX, MLX-VLM 0.8.2, vMLX 1.6.88. La decodificación MTP requiere soporte del runtime para la arquitectura `qwen4_moe`.
- Latencia y throughput: no disponible (no se publican mediciones; el MoE con 3B activos sugiere buena velocidad en chips M-series de gama alta).

## Comparativa con modelos similares

| Modelo | Parametros | Activos | Formato | Multimodal | Licencia |
|---|---|---|---|---|---|
| Qwen4-35B-A3B-MLX-Q8 (esta ficha) | ~56B | ~3B | MLX safetensors 8-bit | Sí (visión) | Apache-2.0 |
| Qwen/Qwen4-35B-A3B (base) | ~35B (denominación) | ~3B | Safetensors BF16 | Sí (visión) | Apache-2.0 |
| Alternativas comparables | no disponible | no disponible | no disponible | no disponible | no disponible |

Nota: la denominación "35B" del modelo base contrasta con los 55,96 mil millones de parámetros reales contados en los safetensors de esta conversión, diferencia atribuible a la inclusión del codificador de visión, la cabecera MTP y/o al criterio de recuento; no hay documentación que lo aclare.

## Limitaciones y advertencias

- Requisito de memoria muy elevado: con 58,56 GiB de pesos, solo es viable en Macs con 64 GB o más de memoria unificada.
- Dependencia del runtime: la decodificación MTP requiere soporte explícito para `qwen4_moe`; con runtimes desactualizados puede no funcionar o degradar el rendimiento.
- Cuantización de terceros: la conversión no es oficial de Qwen; aunque el esquema 8-bit affine minimiza la pérdida, puede haber ligera degradación respecto al modelo base en BF16.
- Información incompleta: longitud de contexto, idiomas soportados, benchmarks y detalles de entrenamiento no están documentados; conviene verificarlos en el modelo base antes de producción.
- Riesgo de alucinación y sesgos: inherentes a los LLM; no hay información específica de mitigaciones en la model card.
- Uso comercial: permitido por la licencia Apache-2.0 sin restricciones destacables, aunque deben respetarse los términos de la licencia y cualquier condición del modelo base Qwen.

## Enlaces

- Ficha del modelo cuantizado: https://huggingface.co/lesa80/Qwen4-35B-A3B-MLX-Q8
- Modelo base (upstream): https://huggingface.co/Qwen/Qwen4-35B-A3B/tree/849378c8db0d4537b7c6731738147378729d8920
