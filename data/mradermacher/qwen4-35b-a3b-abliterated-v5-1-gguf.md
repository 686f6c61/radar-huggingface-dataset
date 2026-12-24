# mradermacher/Qwen4-35B-A3B-Abliterated-v5.1-GGUF

## Resumen

Qwen4-35B-A3B-Abliterated-v5.1-GGUF es una reedición en formato GGUF de pesos publicados por mradermacher a partir del modelo original Private-AI-US/Qwen4-35B-A3B-Abliterated-v5.1. Se trata de una variante "abliterated" (con las capas de rechazo suavizadas o eliminadas) de un modelo de la familia Qwen con arquitectura Mixture of Experts, 35B de parámetros nominales, 3B activos por token y nomenclatura que indica 4ª generación de la familia Qwen.

El repositorio contiene únicamente ficheros de cuantización estática en formato GGUF, sin pesos en safetensors ni información adicional sobre el procedimiento de entrenamiento o ajuste. El tamaño total del repositorio es de 36,7 GB y los metadatos del Hub informan de 56.376.690.560 parámetros totales en los pesos.

La relevancia práctica del modelo radica en que permite ejecutar un MoE de gran tamaño en hardware de consumo o en servidores con poca VRAM mediante cuantizaciones que van de Q2_K hasta Q8_0, y en que la variante "abliterated" está orientada a casos de uso con menos restricciones de rechazo conversacional. No hay resultados de benchmarks, licencia ni idiomas declarados en la información disponible.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Mixture of Experts (MoE) tipo transformer, segun nomenclatura 35B-A3B de la familia Qwen; detalles internos no disponibles |
| Parametros totales | 56.376.690.560 segun metadatos del Hub (nominal 35B-A3B en el nombre del modelo) |
| Parametros activos | 3B indicados en el nombre del modelo (A3B); confirmacion oficial no disponible |
| Longitud de contexto | No disponible |
| Tipos de cuantizacion | x-f16, Q2_K, Q3_K_S, Q3_K_M, Q3_K_L, Q4_K_S, Q4_K_M, Q5_K_S, Q5_K_M, Q6_K, Q8_0, IQ4_XS |
| Idiomas soportados | No disponibles |
| Licencia | No disponible |
| Formato de pesos | GGUF (cuantizacion estatica, quantize_version 2, convert_type hf) |

## Arquitectura y entrenamiento

El modelo sigue una arquitectura Mixture of Experts, con 35B parámetros nominales (3B activos por token segun el sufijo A3B) y una familia base identificada como Qwen4. Los metadatos del Hub indican 56.376.690.560 parámetros en los tensores de pesos, aunque no se detalla cómo se distribuyen entre expertos enrutados y parámetros compartidos, ni el número de expertos o el ratio de activación.

No hay información sobre el número de tokens de entrenamiento, la composición del dataset, técnicas de alineación (RLHF, DPO, etc.) ni el proceso específico de "abliteration" aplicado en la variante original Private-AI-US. Tampoco se ha documentado si el MoE utiliza atención lineal, decodificación especulativa o técnicas híbridas. La única información técnica del repositorio corresponde al pipeline de conversión a GGUF: cuantización estática con quantize_version 2 y output_tensor_quantised 1.

## Capacidades

- Generación de texto conversacional, marcado con el tag conversational en el Hub.
- Compatibilidad declarada con endpoints de inferencia (tag endpoints_compatible).
- Razonamiento y generación de código presumibles por la familia Qwen, aunque no verificados en la model card.
- Variante abliterated: reduce los rechazos conversacionales del modelo original, orientada a casos con menos restricciones temáticas.
- Capacidades de tool calling, agentes, matemáticas, multilingüismo o visión: no disponibles en la información proporcionada.

## Casos de uso

- Asistente conversacional autoalojado: el modelo puede desplegarse con llama.cpp o servidores compatibles GGUF en entornos locales donde no se quiera depender de APIs externas; su condición de MoE con 3B activos reduce el coste computacional por token frente a un modelo denso equivalente.
- Experimentación con MoE en hardware consumidor: la disponibilidad de cuantizaciones desde Q2_K hasta Q8_0 permite investigar el comportamiento de un MoE grande en GPU de 16-24 GB por capas o con offloading, comparando la degradación entre cuantizaciones.
- Estudios de alineación y seguridad: la condición de abliterated lo convierte en material útil para investigar cómo la modificación de capas de rechazo afecta a la utilidad y al cumplimiento de instrucciones frente al modelo base.
- Generación de texto en pipelines de procesamiento por lotes: su formato GGUF y el tamaño moderado de los ficheros cuantizados facilitan la integración en servidores con llama.cpp o endpoints compatibles para tareas de redacción y resumen.
- Prototipado de agentes y function calling: si el modelo hereda las capacidades de la familia Qwen, los quants Q4_K_M o Q5_K_M servirían como base para pruebas de agentes locales antes de migrar a pesos en mayor precisión.
- Evaluación comparativa de cuantizaciones: el repositorio ofrece doce variantes de precisión, útil para medir perplejidad y calidad percibida entre Q2_K, Q3_K_M y Q8_0 sobre el mismo modelo.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la información disponible.

## Requisitos de hardware

- VRAM estimada: entre aproximadamente 12-15 GB para Q2_K y 20-25 GB para Q4_K_M según el tamaño del repo (36,7 GB totales repartidos entre variantes); Q8_0 puede superar los 40 GB. Cifras estimadas a partir del tamaño de ficheros típico GGUF, no confirmadas por el autor.
- GPU recomendadas: A100 40/80 GB o H100 para pesos Q8_0 o x-f16; RTX 4090 o A6000 para Q4_K_M y Q5_K_M con offloading parcial.
- Cabe en GPU de consumidor: sí, en Q2_K y Q3_K_M sobre RTX 3090/4090 (24 GB) o en Q4_K_S con offloading; en GPUs de 16 GB probablemente solo las cuantizaciones más agresivas con exchange de memoria.
- Opciones de despliegue: llama.cpp, Ollama, LM Studio y servidores compatibles con GGUF; el tag endpoints_compatible sugiere compatibilidad con endpoints estándar. vLLM y TGI no están confirmados para GGUF de MoE.
- Latencia y throughput: no disponibles.

## Comparativa con modelos similares

| Modelo | Parametros totales / activos | Contexto | Rendimiento | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| Qwen4-35B-A3B-Abliterated-v5.1-GGUF (este) | 35B / 3B (nominales) | No disponible | No disponible | No disponible | GGUF en Hugging Face |
| Qwen4-35B-A3B (base) | 35B / 3B (nominales) | No disponible | No disponible | No disponible | No confirmada en esta ficha |
| Private-AI-US/Qwen4-35B-A3B-Abliterated-v5.1 | 35B / 3B (nominales) | No disponible | No disponible | No disponible | Pesos originales en Hugging Face |
| MoE alternativos de ~30B (p. ej. Mixtral 8x7B) | 46,7B / 12,9B | 32K | Datos públicos fuera del alcance de esta ficha | Apache 2.0 | GGUF disponible |

Los datos de contexto, rendimiento y licencia de las alternativas de la familia Qwen no están disponibles en la información proporcionada; la comparación detallada con them queda pendiente de verificación.

## Limitaciones y advertencias

- La variante "abliterated" elimina o suaviza capas de rechazo: aumenta el riesgo de contenido sensible, sesgos y respuestas inadecuadas respecto al modelo base.
- Licencia no disponible: no puede confirmarse el permiso de uso comercial ni la obligatoriedad de atribución.
- Idiomas no disponibles: el soporte multilingüe no puede verificarse.
- Longitud de contexto no documentada: no se recomienda su uso en casos que dependan de ventanas largas sin validación previa.
- Riesgo de alucinación inherente a modelos generativos; agravado por las cuantizaciones de baja precisión (Q2_K, Q3_K_S).
- La model card no proporciona información de entrenamiento ni evaluaciones: la calidad no está respaldada por benchmarks publicados.
- Metadatos de parámetros (56.376.690.560) no coinciden con el nominal 35B: debe verificarse la configuración real del modelo antes de planificar despliegues.
- Repositorio con 0 descargas y 0 likes: sin evidencia de uso comunitario ni de mantenimiento a largo plazo.

## Enlaces

- Repositorio GGUF: https://huggingface.co/mradermacher/Qwen4-35B-A3B-Abliterated-v5.1-GGUF
- Modelo original: https://huggingface.co/Private-AI-US/Qwen4-35B-A3B-Abliterated-v5.1
