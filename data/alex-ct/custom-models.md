# Alex-CT/custom-models

## Resumen

Alex-CT/custom-models es un repositorio de compilaciones GGUF personalizadas de tres modelos de la familia Qwen, publicadas por el usuario Alex-CT desde su laboratorio doméstico para que amigos y colaboradores puedan probarlas. No se trata de un modelo entrenado desde cero, sino de una colección de cuantizaciones y adaptaciones de pesos derivadas de Qwen/Qwen4-35B-A3B, Qwen/Qwen3.6-35B-A3B y Qwen/Qwen3.8-27B, todas ellas con licencia Apache-2.0.

El interés técnico del repositorio reside en tres decisiones: el uso de cuantizaciones IQ4_XS y F16 selectivo en el router del MoE, la inclusión de un proyector de visión (mmproj) en Q8_0 para habilitar entrada image-text-to-text, y la incorporación de un borrador MTP (multi-token prediction) con vocabulario reducido a 64k tokens (dv64k) para decodificación especulativa. Las builds están optimizadas para GPUs Pascal y requieren un fork parcheado de llama.cpp, no el runtime upstream.

El modelo principal, Qwen4-35B-A3B-Pascal-IQ4_XS, es un MoE de 35B parámetros totales con 3B activos, orientado a inferencia multimodal en hardware de gama alta pero no necesariamente de datacenter. El repositorio tiene un tamaño de 17,8 GB y los pesos safetensors declarados suman 27.656.242.176 parámetros, dato que no coincide exactamente con los 35B nominales del modelo base y que conviene tratar con cautela.

## Especificaciones técnicas

| Parámetro | Valor |
|---|---|
| Arquitectura | Transformer MoE (mezcla de expertos), multimodal image-text-to-text |
| Parámetros totales | 35B nominales en el modelo base; 27.656.242.176 según safetensors del repo |
| Parámetros activos | 3B (modelos A3B); no aplica a Qwen3.8-27B |
| Longitud de contexto | no disponible |
| Tipos de cuantización | IQ4_XS (flagship), F16 en router ffn_gate_inp, Q8_0 en mmproj, dv64k MTP draft |
| Idiomas soportados | no disponible |
| Licencia | Apache-2.0 |
| Formato de pesos | GGUF (safetensors declarados en metadatos del repo) |

## Arquitectura y entrenamiento

Los tres modelos subyacentes son transformers con arquitectura de mezcla de expertos (MoE) en el caso de las variantes A3B, con 35B parámetros totales y 3B activos por token, lo que reduce el coste computacional de inferencia manteniendo capacidad de representación. La variante Qwen3.8-27B es un modelo denso de 27B parámetros. Todos los builds incluyen un proyector de visión independiente en Q8_0 (mmproj) que habilita entrada de imágenes junto a texto.

El autor no documenta el proceso de entrenamiento de los modelos base (número de tokens, composición del dataset, RLHF/DPO), ya que su aportación se limita a la cuantización y al empaquetado. La innovación técnica destacable es el borrador MTP dv64k: un modelo draft con vocabulario reducido a 64k tokens que se usa para decodificación especulativa, acelerando la generación al proponer varios tokens que el modelo principal verifica en paralelo. El build flagship aplica además optimizaciones específicas para GPUs Pascal y un router en F16 para preservar la precisión del enrutamiento de expertos.

## Capacidades

- Generación de texto conversacional multi-turno.
- Razonamiento y respuesta a instrucciones (modelos base Qwen con post-entrenamiento conversacional).
- Entrada multimodal image-text-to-text mediante el proyector mmproj en Q8_0.
- Decodificación especulativa con borrador MTP dv64k para reducir latencia.
- Compatibilidad con endpoints (tag endpoints_compatible) para despliegue como servicio.
- Soporte de chat template propio (chat_template.jinja en el build flagship).
- Capacidades multilingües: no documentadas en la información disponible.
- Tool calling / function calling: no documentado en la información disponible.

## Casos de uso

- Inferencia multimodal en laboratorio doméstico: el build flagship con mmproj Q8_0 permite procesar imágenes y texto en GPUs Pascal, un escenario habitual en estaciones de trabajo con GTX 1080 Ti o Tesla P40 donde las builds estándar de llama.cpp no aprovechan bien el hardware.
- Despliegue conversacional de bajo coste: el MoE con 3B activos reduce el cómputo por token, lo que permite servir un modelo de 35B nominales en una sola GPU con cuantización IQ4_XS y mantener latencia aceptable para chat interactivo.
- Aceleración de generación con decodificación especulativa: el borrador dv64k permite reducir la latencia en tareas de generación larga, útil en asistentes de escritura o resumen donde el throughput importa más que la precisión absoluta.
- Pruebas de compatibilidad de runtimes: al requerir el fork llama.cpp-pascal con soporte `-lp45` o superior, el repositorio sirve para validar pipelines de inferencia sobre runtimes parcheados antes de migrar a producción.
- Evaluación comparativa de cuantizaciones: los tres builds (IQ4_XS, pas8r8 con router F16, t56gu) permiten medir el impacto de distintas estrategias de cuantización sobre calidad y velocidad en el mismo hardware.
- Prototipado de aplicaciones de visión: el proyector Q8_0 de 583-597 MB facilita añadir comprensión de imágenes a prototipos sin desplegar un modelo multimodal dedicado de mayor tamaño.
- Docencia y experimentación: al ser builds ligeras (15-40 GB) con licencia Apache-2.0, son adecuadas para cursos y talleres donde se enseña cuantización, MoE y decodificación especulativa.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la información disponible.

## Requisitos de hardware

- VRAM estimada: el build flagship IQ4_XS ocupa 40 GB en disco, por lo que requiere al menos 40-48 GB de VRAM para cargar el modelo completo más el mmproj (586 MB); el build Qwen3.6 pas8r8 (19 GB) y el Qwen3.8-27B t56gu (15 GB) caben en GPUs de 24 GB.
- GPU recomendadas: el flagship está optimizado para Pascal (GTX 1080 Ti, Tesla P40, P100); los builds menores pueden ejecutarse en RTX 3090, RTX 4090 (24 GB) y A100/H100 para mayor throughput.
- Cabe en consumer GPU: sí para los builds de 15-19 GB en RTX 3090/4090; el flagship de 40 GB no cabe en consumer de 24 GB y requiere multi-GPU o GPUs de 48 GB.
- Opciones de despliegue: llama.cpp con el fork https://github.com/AlexSkellington/llama.cpp-pascal (runtime `-lp45` o superior); no compatible con llama.cpp upstream según el autor. Ollama, vLLM y TGI no están documentados para estos builds.
- Latencia y throughput: no disponibles; la decodificación especulativa con dv64k está pensada para reducirlos, pero no se aportan cifras.

## Comparativa con modelos similares

| Modelo | Parámetros | Activos | Contexto | Licencia | Formato | Disponibilidad |
|---|---|---|---|---|---|---|
| Alex-CT/custom-models (Qwen4-35B-A3B-Pascal) | 35B | 3B | no disponible | Apache-2.0 | GGUF | Hugging Face, requiere fork |
| Qwen/Qwen4-35B-A3B (base) | 35B | 3B | no disponible | Apache-2.0 | safetensors | Hugging Face oficial |
| Qwen/Qwen3.6-35B-A3B (base) | 35B | 3B | no disponible | Apache-2.0 | safetensors | Hugging Face oficial |
| Qwen/Qwen3.8-27B (base) | 27B | denso | no disponible | Apache-2.0 | safetensors | Hugging Face oficial |

La comparativa relevante es contra los modelos base: las builds de Alex-CT añaden cuantización GGUF, proyector de visión y borrador MTP, pero dependen de un runtime parcheado y no aportan mejoras de calidad sobre el original. Frente a cuantizaciones GGUF oficiales de Qwen, la diferencia está en las optimizaciones para Pascal y en el borrador especulativo, no en el modelo en sí.

## Limitaciones y advertencias

- Repositorio de autor individual con 0 descargas y 0 likes: no hay validación comunitaria ni garantías de mantenimiento.
- Requiere un fork no oficial de llama.cpp; el runtime upstream no soporta la decodificación especulativa MTP dv64k ni las optimizaciones Pascal.
- Los metadatos de parámetros (27,6B en safetensors) no coinciden con los 35B nominales del modelo base; conviene verificar la integridad de los pesos antes de usarlos en producción.
- No se documentan sesgos, datos de entrenamiento ni evaluaciones de seguridad; el riesgo de alucinación es el del modelo base, sin mitigaciones adicionales.
- Idiomas soportados no disponibles; no se garantiza calidad multilingüe más allá de la del modelo Qwen original.
- La licencia Apache-2.0 permite uso comercial, pero las builds heredan las condiciones de los modelos base; verificar la licencia de cada Qwen subyacente.
- El build flagship de 40 GB exige hardware de gama alta; los builds menores pierden precisión por cuantización (IQ4_XS, t56gu) sin datos publicados sobre la degradación resultante.
- No hay benchmarks ni métricas de latencia/throughput publicadas, lo que impide estimar el rendimiento real en producción.

## Enlaces

- Repositorio Hugging Face: https://huggingface.co/Alex-CT/custom-models
- Fork de llama.cpp requerido: https://github.com/AlexSkellington/llama.cpp-pascal
- Modelo base Qwen4-35B-A3B: https://huggingface.co/Qwen/Qwen4-35B-A3B
- Modelo base Qwen3.6-35B-A3B: https://huggingface.co/Qwen/Qwen3.6-35B-A3B
- Modelo base Qwen3.8-27B: https://huggingface.co/Qwen/Qwen3.8-27B
