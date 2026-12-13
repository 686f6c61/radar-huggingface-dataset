# mradermacher/Qwen4-35B-A3B-Uncensored-RP-DPO-i1-GGUF

## Resumen

`mradermacher/Qwen4-35B-A3B-Uncensored-RP-DPO-i1-GGUF` es un conjunto de cuantizaciones GGUF publicadas por mradermacher sobre el modelo base `Shifusen/Qwen4-35B-A3B-Uncensored-RP-DPO`, un ajuste fino orientado a rol conversacional (RP) sin censura. El nombre sugiere una arquitectura Qwen con nomenclatura MoE (35B de parámetros totales, 3B activos), aunque el dato real de safetensors reportado en el repositorio indica 56.376.690.560 parámetros totales, cifra que no coincide con la etiqueta "35B-A3B" y que conviene tratar con cautela.

El modelo está pensado para generación de texto conversacional de rol, presumiblemente tras un proceso de DPO (según el sufijo "DPO" del nombre) sobre una variante "uncensored" del modelo Qwen4. La publicación es reciente (diciembre de 2026) y, en el momento de redactar esta ficha, no acumula descargas ni likes, por lo que se trata de un artefacto de nicho sin validación comunitaria.

La relevancia práctica es limitada: se distribuye únicamente en formato GGUF cuantizado para inferencia local, sin model card detallada, sin licencia declarada y sin información sobre idiomas, contexto o datos de entrenamiento. Es un candidato a evaluar con precaución para despliegues de rol en local, no para producción crítica.

## Especificaciones técnicas

| Parámetro | Valor |
|---|---|
| Arquitectura | no disponible (el nombre sugiere transformer MoE tipo Qwen, sin confirmar) |
| Parámetros totales | 56.376.690.560 (dato de safetensors); la etiqueta del nombre indica "35B-A3B" |
| Parámetros activos | no disponible (la etiqueta sugiere ~3B, sin confirmar) |
| Longitud de contexto | no disponible |
| Tipos de cuantización | Q2_K, Q2_K_S, IQ1_S, IQ1_M, IQ2_XXS, IQ2_XS, IQ2_S, IQ2_M, IQ3_XXS, IQ3_XS, IQ3_S, IQ3_M, IQ3_L, Q3_K_S, Q3_K_M, Q3_K_L, IQ4_XS, IQ4_NL (small-IQ4_NL), Q4_0, Q4_1, Q4_K_S, Q4_K_M, Q5_K_S, Q5_K_M, Q6_K |
| Idiomas soportados | no disponible |
| Licencia | no disponible |
| Formato de pesos | GGUF (cuantizaciones imatrix/weighted) |

## Arquitectura y entrenamiento

No se dispone de información sobre la arquitectura concreta en la documentación proporcionada. El identificador del modelo base (`Qwen4-35B-A3B`) apunta a una arquitectura de mezcla de expertos (MoE) con aproximadamente 35 mil millones de parámetros totales y 3 mil millones activos por token, pero el recuento real de safetensors (56,4B) contradice esa etiqueta y no se puede resolver con los datos disponibles.

Respecto al entrenamiento, el sufijo "Uncensored-RP-DPO" indica un ajuste fino para rol conversacional sin censura seguido, presumiblemente, de una etapa de optimización por preferencias (DPO). No hay información sobre el número de tokens de entrenamiento, la composición del dataset, el uso de RLHF o las técnicas de alineamiento aplicadas. Las cuantizaciones publicadas por mradermacher emplean el método imatrix (importance matrix) con tensores de salida cuantizados, según los metadatos del repositorio.

## Capacidades

- Generación de texto conversacional orientada a rol (roleplay) y diálogo multi-turno.
- Modo "uncensored": el ajuste elimina total o parcialmente las restricciones de contenido del modelo base, lo que amplía el rango de respuestas pero incrementa el riesgo de contenido inapropiado.
- Se infiere capacidad de razonamiento y código heredada del modelo base Qwen, aunque no está documentada ni verificada.
- Soporte de tool calling / function calling: no disponible (no documentado).
- Soporte de agentes y razonamiento multi-paso: no disponible (no documentado).
- Capacidades multilingües: no disponible (idiomas no declarados).
- Capacidades especiales (thinking mode, visión, audio): no disponible.

## Casos de uso

- Roleplay conversacional local: el modelo está ajustado específicamente para mantener personajes y narrativa multi-turno; se usaría con llama.cpp u Ollama en una máquina con suficiente memoria para la cuantización elegida.
- Prototipado de chatbots de ficción interactiva: permite iterar sobre guiones y personalidades sin depender de APIs externas, aunque la falta de licencia clara limita su uso comercial.
- Investigación sobre alineamiento y censura: útil para estudiar el efecto de ajustes "uncensored" y DPO comparando respuestas frente al modelo base.
- Generación de narrativa asistida: redacción de diálogos y escenas de ficción con contexto conversacional, usando cuantizaciones Q5_K_M o Q6_K para preservar calidad.
- Evaluación de cuantizaciones: el repositorio ofrece un espectro amplio (de IQ1_S a Q6_K) que permite medir la degradación de calidad en distintos niveles de compresión sobre hardware consumer.
- Experimentación con despliegue GGUF: integrable en pipelines de llama.cpp, Ollama o servidores compatibles con la API de OpenAI (tag `endpoints_compatible`), útil para probar infraestructura de inferencia local.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la información disponible.

## Requisitos de hardware

- VRAM estimada: depende de la cuantización. Con ~56B parámetros totales, una cuantización Q4_K_M requeriría del orden de 32-35 GB de memoria; Q2_K en torno a 18-20 GB; Q6_K por encima de 45 GB. Estas cifras son estimaciones basadas en el recuento de parámetros y no están confirmadas por el autor.
- GPU recomendadas: A100 80 GB o H100 para cuantizaciones altas; RTX 4090 (24 GB) solo permite cuantizaciones bajas (Q2/IQ2) o descarga parcial a RAM.
- Cabe en GPU consumer: sí, en configuraciones con 24 GB o más usando cuantizaciones Q2-Q4, con posible offload a CPU/RAM.
- Opciones de despliegue: llama.cpp, Ollama, servidores compatibles con la API de OpenAI (tag `endpoints_compatible`); vLLM y TGI no soportan GGUF de forma nativa para este caso.
- Latencia y throughput: no disponibles.

## Comparativa con modelos similares

| Modelo | Parámetros | Contexto | Licencia | Formato | Notas |
|---|---|---|---|---|---|
| Qwen4-35B-A3B-Uncensored-RP-DPO (i1-GGUF) | 56,4B (safetensors) / etiqueta 35B-A3B | no disponible | no disponible | GGUF | Ajuste RP sin censura, sin benchmarks |
| Modelo base Qwen4-35B-A3B | ~35B (según etiqueta) | no disponible | no disponible | safetensors/GGUF | Referencia de arquitectura, sin datos verificados |
| Alternativas de rol sin censura de la familia Qwen/Llama | variable | variable | variable | GGUF | No se dispone de datos concretos en la información proporcionada |

No se dispone de información suficiente para establecer una comparativa cuantitativa fiable con alternativas concretas.

## Limitaciones y advertencias

- Licencia no declarada: no se puede garantizar el uso comercial ni la redistribución; tratar como no apto para producción hasta confirmar términos.
- Modelo "uncensored": puede generar contenido ofensivo, sexual, violento o ilegal; requiere moderación externa en cualquier despliegue público.
- Sin benchmarks ni validación comunitaria (0 descargas, 0 likes): el rendimiento real es desconocido.
- Discrepancia entre el nombre (35B-A3B) y el recuento de safetensors (56,4B): riesgo de expectativas erróneas sobre tamaño y requisitos de memoria.
- Sin información sobre contexto máximo, idiomas o datos de entrenamiento: difícil planificar despliegues multilingües o de contexto largo.
- Riesgo elevado de alucinación y de deriva de personaje en conversaciones largas, habitual en ajustes de rol sin evaluación publicada.
- Solo disponible en GGUF cuantizado: no hay pesos completos en el repositorio, lo que limita el reajuste fino y la evaluación de precisión completa.

## Enlaces

- Repositorio Hugging Face: https://huggingface.co/mradermacher/Qwen4-35B-A3B-Uncensored-RP-DPO-i1-GGUF
- Modelo base del ajuste: https://huggingface.co/Shifusen/Qwen4-35B-A3B-Uncensored-RP-DPO
- Perfil del autor de las cuantizaciones: https://huggingface.co/mradermacher
