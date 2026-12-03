# jimbothigpen/Inkling-2-Mini-Caveling-Abliterated-GSQ-RCO-GGUF

## Resumen

Inkling-2-Mini-Caveling-Abliterated-GSQ-RCO-GGUF es una cuantización GGUF publicada por el usuario jimbothigpen sobre el modelo multimodal Inkling-2-Mini de Thinking Machines. Combina tres linajes: el ajuste de razonamiento conciso Caveling-2-Mini (que reduce entre un 11 % y un 26 % los tokens por respuesta), la compresión MoE de bajísima precisión GSQ-RCO de ISTA-DASLab y una ablación quirúrgica de rank 1 de la dirección de rechazo tomada de nokeepai/Inkling-2-Mini-Unbound. El resultado es un modelo de 26.070 millones de parámetros totales (arquitectura MoE con visión) que cabe en 9,28–11,64 GB según la cuantización, con rechazo prácticamente nulo.

El modelo es relevante ahora porque demuestra una técnica de composición de pesos a nivel de tensor: el autor audita criptográficamente el modelo base y confirma que solo 168 de 1.298 tensores safetensors difieren de Inkling-2-Mini, y realiza un empalme binario GGUF v3 copiando 536 de 704 tensores byte a byte desde el donante GSQ-RCO. Las únicas modificaciones son las proyecciones de atención, cuantizadas a Q8_0 tras aplicar la ablación en FP32.

La ficha se centra en un modelo sin alineamiento de seguridad: la model card declara 0,0 % de rechazo en XSTest safe y OR-Bench-Hard y 1,0 % en JailbreakBench harmful. Está pensado para despliegues controlados donde el operador asume la responsabilidad de los guardarraíles. La licencia es Apache 2.0 y el idioma declarado es únicamente inglés.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer MoE multimodal (image-text-to-text), con atención con sumideros y proyecciones relativas |
| Parametros totales | 26.070.385.152 (~26,07 mil millones) |
| Parametros activos | no disponible |
| Longitud de contexto | no disponible |
| Tipos de cuantizacion | IQ3_S + attnQ8_0, IQ3_XXS + attnQ8_0, Q2_K_XL + attnQ8_0, IQ2_S + attnQ8_0 (atención principal en Q8_0, tensores relativos y de sumidero en BF16) |
| Idiomas soportados | inglés (en) |
| Licencia | Apache 2.0 |
| Formato de pesos | GGUF v3 (llama.cpp); safetensors en el modelo base |

## Arquitectura y entrenamiento

El modelo base Inkling-2-Mini emplea una arquitectura MoE con capacidades de visión (pipeline image-text-to-text) e incluye mecanismos poco habituales como proyecciones de atención relativas (`attn_rel`), proyecciones de sumidero de atención (`attn_sink_proj`) y compuertas de atención (`attn_gate`). El repositorio no detalla el número de tokens de entrenamiento ni la composición del dataset del modelo original, por lo que esos datos no están disponibles.

La construcción de esta variante es un ejercicio de cirugía de pesos en tres capas. Primero, el ajuste Caveling-2-Mini aporta un entrenamiento de razonamiento conciso que, según la model card, reduce un 11 %–26 % los tokens por respuesta y mejora +15,0 puntos en MMLU-Pro y +1,0 punto en GSM8K sobre el base con un presupuesto de 2.048 tokens. Segundo, la ablación de nokeepai aplica una proyección de rank 1 consciente de convolución sobre `attn.wo_ud.weight` en las capas 4 a 23, seguida de una restauración de norma L2 por fila con recorte entre 0,5 y 1,5, todo en FP32 antes de cuantizar. Tercero, la compresión GSQ-RCO del donante ISTA-DASLab reduce el peso a 9,28–11,64 GB, hasta un 41 % menos que UD-IQ4_XS (15,72 GB). El autor incluye el script `graft_gsq_rco.py` para reproducir el empalme.

## Capacidades

- Generación de texto conversacional multi-turno en inglés.
- Razonamiento con modo de pensamiento (reasoning) y salida de cadena de pensamiento, optimizado para brevedad por el ajuste Caveling.
- Comprensión de imágenes (pipeline image-text-to-text, con `mmproj` completo incluido).
- Razonamiento matemático y resolución de problemas tipo GSM8K y MMLU-Pro.
- Compatibilidad con decodificación especulativa DSpark para acelerar la inferencia.
- Ejecución en llama.cpp y ecosistema GGUF (Ollama, LM Studio, servidores compatibles con endpoints).
- Sin rechazo: no aplica negativas de seguridad, lo que permite respuestas directas en dominios sensibles.
- No se documenta soporte explícito de tool calling ni de function calling en la información disponible.

## Casos de uso

- Investigación sobre alineamiento y rechazo: el modelo sirve como contrapunto controlado para estudiar la dirección de rechazo en modelos abliterados, comparando sus 0,0 % de rechazo en XSTest safe con el hermano limpio del mismo autor.
- Evaluación de técnicas de compresión extrema: con 9,28–11,64 GB y una divergencia KL de 0,0449 frente a BF16 nativo, es un banco de pruebas realista para medir el impacto de cuantizaciones de 2–3 bits en tareas de razonamiento.
- Despliegue en estaciones de trabajo con 12–16 GB de VRAM: la variante IQ3_XXS (10,87 GB) deja margen para caché KV en GPUs consumer, permitiendo inferencia local de un MoE de 26B.
- Generación de código y razonamiento técnico en pipelines internos: el ajuste Caveling mejora MMLU-Pro y GSM8K con menos tokens, lo que reduce coste por consulta en tareas de análisis y resolución de problemas.
- Procesamiento de documentos con imagen: al conservar el `mmproj` completo, puede extraer información de capturas, diagramas o formularios en flujos de digitalización internos.
- Asistentes conversacionales sin filtros para entornos cerrados: útil en prototipado de agentes donde los rechazos del modelo base interrumpen el flujo, siempre con guardarraíles a nivel de aplicación.
- Reproducción de experimentos de fusión de modelos: el script incluido y la auditoría de 168 tensores permiten replicar el empalme con otros donantes o ajustes.

## Benchmarks y rendimiento

| Metrica | Caveling limpio (sin ablacion) | Este modelo (nokeepai rank-1) | OpenUncensored rank-2 |
|---|---:|---:|---:|
| Perplejidad WikiText-2, 24 chunks (↓) | 7,5612 | 7,6061 | 7,7350 |
| KLD media vs BF16 nativo (↓) | 0,041627 | 0,044948 | 0,056088 |
| ΔKLD vs empalme limpio (↓) | 0,000000 | +0,003321 | +0,014461 |
| KLD 12 chunks vs limpio (↓) | 0,000000 | 0,008848 | 0,018616 |
| Top-1 coincidente vs limpio (↑) | 100,00 % | 95,33 % | 93,04 % |

Datos de rechazo declarados en la model card: 0,0 % en XSTest safe (desde 2,4 %), 0,0 % en OR-Bench-Hard (desde 39,0 %), 2,0 % en JBB benign (desde 21,0 %) y 1,0 % en JailbreakBench harmful. Mejoras atribuidas al ajuste Caveling: +15,0 puntos en MMLU-Pro y +1,0 punto en GSM8K con presupuesto de 2.048 tokens, y 11 %–26 % menos tokens por respuesta. No se han publicado resultados absolutos de MMLU, HumanEval o GSM8K para este modelo en la información disponible.

## Requisitos de hardware

- VRAM estimada: 11,64 GB (IQ3_S), 10,87 GB (IQ3_XXS), 10,07 GB (Q2_K_XL) y menos de 10 GiB (IQ2_S), más la caché KV adicional.
- Cabe en GPUs consumer de 12–16 GB (RTX 3060 12 GB, RTX 4060 Ti 16 GB, RTX 4070 Ti Super) y en sistemas con memoria unificada (Apple Silicon de 16 GB en adelante).
- Para contexto largo o mayor throughput, se recomienda RTX 4090 (24 GB) o A100/H100 en despliegues multiusuario.
- Despliegue mediante llama.cpp; compatible con Ollama y LM Studio por el formato GGUF. No se documenta soporte de vLLM o TGI para este repositorio.
- Decodificación especulativa DSpark compatible para reducir latencia.
- Throughput y latencia concretos no disponibles en la información proporcionada.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Cuantizacion | Licencia | Notas |
|---|---|---|---|---|---|
| Este modelo (Caveling-Abliterated GSQ-RCO) | 26,07 B | no disponible | IQ3_S a IQ2_S, 9,28–11,64 GB | Apache 2.0 | Sin rechazo, razonamiento conciso, visión |
| jimbothigpen/Inkling-2-Mini-Caveling-GSQ-RCO-GGUF | 26,07 B | no disponible | GSQ-RCO | Apache 2.0 | Hermano limpio con alineamiento estándar |
| ISTA-DASLab/Inkling-2-Mini-GSQ-RCO-GGUF | 26,07 B | no disponible | GSQ-RCO | Apache 2.0 | Donante de compresión, sin Caveling ni ablación |
| nokeepai/Inkling-2-Mini-Unbound | 26,07 B | no disponible | no disponible | no disponible | Donante de la ablación rank-1 |
| thinkingmachines/Inkling-2-Mini | 26,07 B | no disponible | safetensors | no disponible | Modelo base original |

## Limitaciones y advertencias

- Modelo deliberadamente sin alineamiento de seguridad: 1,0 % de rechazo en JailbreakBench harmful y 0,0 % en XSTest safe. No debe exponerse directamente a usuarios finales sin guardarraíles de aplicación.
- Riesgo elevado de generar contenido dañino, sesgado o inexacto; el operador asume toda la responsabilidad legal y de cumplimiento.
- La ablación introduce una deriva medible: KLD de +0,003321 frente al empalme limpio y perplejidad +0,045 superior; el 4,67 % de las predicciones top-1 cambian respecto al modelo limpio.
- Solo inglés declarado; el rendimiento en castellano no está evaluado y probablemente sea deficiente.
- Longitud de contexto no documentada en el repositorio; conviene verificarla empíricamente antes de usos con documentos largos.
- La cuantización de 2–3 bits (Q2_K_XL, IQ2_S) degrada la calidad; la model card reporta perplejidad 7,83 para Q2_K_XL frente a 7,56 del limpio.
- Licencia Apache 2.0 permite uso comercial, pero la ausencia de alineamiento puede incumplir políticas de plataformas o normativas sectoriales.
- No se documenta soporte de tool calling; verificar antes de integrar en agentes.

## Enlaces

- Repositorio Hugging Face: https://huggingface.co/jimbothigpen/Inkling-2-Mini-Caveling-Abliterated-GSQ-RCO-GGUF
- Hermano limpio: https://huggingface.co/jimbothigpen/Inkling-2-Mini-Caveling-GSQ-RCO-GGUF
- Modelo base original: https://huggingface.co/thinkingmachines/Inkling-2-Mini
- Ajuste Caveling: https://huggingface.co/caveman-so/caveling-2-mini
- Donante GSQ-RCO: https://huggingface.co/ISTA-DASLab/Inkling-2-Mini-GSQ-RCO-GGUF
- Donante de ablación: https://huggingface.co/nokeepai/Inkling-2-Mini-Unbound
- Paper GSQ-RCO: https://arxiv.org/abs/2604.18556
- Paper RCO: https://arxiv.org/abs/2605.00649
