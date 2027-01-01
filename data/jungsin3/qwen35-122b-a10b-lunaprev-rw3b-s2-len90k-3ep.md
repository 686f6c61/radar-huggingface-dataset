# jungsin3/qwen35-122b-a10b-lunaprev-rw3b-s2-len90k-3ep

## Resumen

El modelo `qwen35-122b-a10b-lunaprev-rw3b-s2-len90k-3ep`, publicado por el usuario jungsin3, es un ajuste derivado de la familia Qwen 3.5 con arquitectura MoE, identificado en Hugging Face con el tag `qwen3_5_moe`. Los metadatos del Hub cifran el total de parámetros en 122.562.817.776 (unos 122,6 mil millones); por la nomenclatura del identificador (122b-a10b) se deduce una variante MoE con aproximadamente 10 mil millones de parámetros activos por token, aunque este dato no está confirmado en la información disponible.

El identificador también sugiere un ajuste fino con instrucciones y RLHF en tres rondas o iteraciones (rw3b), una ventana de contexto de 90k tokens (len90k) y tres épocas de entrenamiento (3ep). Se trata de un repositorio de acceso restringido (gated), con 245,1 GB de tamaño y tan solo 1 like y 0 descargas en el momento de la consulta, lo que indica que es una publicación reciente o poco difundida.

Su relevancia es limitada fuera del ámbito de experimentación: no se dispone de model card con datos de entrenamiento, benchmarks ni licencia explícita, por lo que cualquier evaluación rigurosa exige verificar directamente los pesos y el acuerdo de acceso antes de considerarlo en producción.

## Especificaciones técnicas

| Parámetro | Valor |
|---|---|
| Arquitectura | Qwen 3.5 MoE (tag `qwen3_5_moe`); detalles de bloques no disponibles |
| Parámetros totales | 122.562.817.776 (≈122,6 B) |
| Parámetros activos | No disponible (la nomenclatura sugiere ≈10 B) |
| Longitud de contexto | No disponible (el identificador sugiere 90k tokens) |
| Tipos de cuantización | No disponible |
| Idiomas soportados | No disponible |
| Licencia | No disponible |
| Formato de pesos | safetensors |
| Acceso | Restringido (gated): requiere aceptar condiciones en Hugging Face |
| Tamaño del repositorio | 245,1 GB |

## Arquitectura y entrenamiento

La arquitectura corresponde a un transformer disperso con mezcla de expertos (MoE), según el tag `qwen3_5_moe` del Hub. Con 122,6 mil millones de parámetros totales, el diseño está pensado para activar solo una fracción por token, lo que reduce el coste de inferencia frente a un modelo denso del mismo tamaño. No obstante, la información disponible no detalla el número de expertos, la ratio de top-k, el mecanismo de atención ni si incorpora innovaciones como decodificación especulativa o atención lineal.

Tampoco se han publicado detalles del entrenamiento: número de tokens, composición del corpus, técnicas de alineación (SFT, DPO, RLHF) ni proceso de cuantización. El sufijo del identificador sugiere un ajuste con RLHF en tres rondas sobre una ventana ampliada (90k) y tres épocas, pero es una inferencia a partir del nombre y no un dato confirmado en la model card.

## Capacidades

- Generación de texto en inglés y otros idiomas: no confirmado por la model card.
- Razonamiento y matemáticas: presumible por tratarse de un derivado de Qwen 3.5, pero sin datos de evaluación disponibles.
- Generación de código: presumible, sin evidencia publicada en la información consultada.
- Tool calling y function calling: no disponible.
- Soporte de agentes y razonamiento multi-paso: no disponible.
- Capacidades multilingües: no disponibles.
- Modo de pensamiento (etiquetas think): no disponible.

## Casos de uso

- Experimentación con modelos MoE de gran tamaño: el modelo es adecuado para investigadores que quieran evaluar el comportamiento de una variante ajustada de Qwen 3.5 MoE con 122,6 B de parámetros, siempre que acepten las condiciones de acceso restringido.
- Ajuste fino adicional (fine-tuning): al publicarse en safetensors con 245,1 GB, puede servir como punto de partida para especializaciones sobre una base MoE ya preentrenada, si la licencia lo permite (no confirmada).
- Evaluación comparativa de ajustes RLHF: el sufijo rw3b permite compararlo frente a otras variantes del mismo autor o de la familia Qwen 3.5 para medir el efecto de las rondas de RLHF.
- Investigación sobre ventanas de contexto largas: si se confirma la ventana de 90k tokens, sería útil para tareas de resumen de documentos extensos o análisis de repositorios de código.
- Despliegue en clústeres con GPUs de alta gama: su tamaño lo hace apto para servicios de inferencia en nodos multi-GPU (por ejemplo, 8×A100/H100), no para entornos de consumo.
- Generación asistida con verificación humana: cualquier uso en producción exigiría validación manual por la ausencia de benchmarks y de documentación sobre sesgos.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la información disponible.

## Requisitos de hardware

- VRAM estimada: no disponible en la documentación; como referencia orientativa, un MoE de 122,6 B en FP16/BF16 requiere del orden de 245 GB de memoria (coherente con el tamaño del repo), mientras que cuantizaciones a 8 bits o 4 bits lo reducirían aproximadamente a la mitad o a un cuarto, sin datos oficiales.
- GPU recomendadas: no disponibles; por el tamaño, serían necesarios nodos multi-GPU tipo A100 80 GB, H100 80 GB o equivalentes.
- GPU de consumo: improbable que quepa en una RTX 4090 (24 GB) incluso cuantizado a 4 bits, dado el tamaño base; no confirmado.
- Opciones de despliegue: no disponibles; no se documenta soporte para vLLM, llama.cpp, Ollama o TGI.
- Latencia y throughput: no disponibles.

## Comparativa con modelos similares

| Modelo | Parámetros | Contexto | Licencia | Acceso | Notas |
|---|---|---|---|---|---|
| jungsin3/qwen35-122b-a10b-lunaprev-rw3b-s2-len90k-3ep | 122,6 B totales (activos no confirmados) | No disponible (posible 90k) | No disponible | Restringido (gated) | Ajuste comunitario de Qwen 3.5 MoE |
| Qwen 3.5 MoE (base, oficial) | No disponible en esta búsqueda | No disponible | No disponible | No disponible | Modelo de referencia del que deriva |
| Otras variantes MoE de ~100 B (p. ej., Mixtral 8x22B) | 176 B totales, 44 B activos | 64k | Apache 2.0 | Público | Solo como referencia genérica de categoría; no verificada en esta búsqueda |

La comparación detallada con modelos concretos no está disponible en la información proporcionada.

## Limitaciones y advertencias

- Licencia no especificada: no hay información sobre uso comercial, por lo que no debe asumirse autorización para producción.
- Repositorio de acceso restringido (gated): es obligatorio aceptar las condiciones en Hugging Face antes de descargar.
- Ausencia de model card y de benchmarks: no hay evidencia publicada de calidad, sesgos ni de comportamiento en tareas concretas.
- Riesgo de alucinación no evaluado: al ser un ajuste comunitario no verificado, el riesgo es desconocido.
- Idioma y cobertura lingüística sin confirmar.
- Ventana de contexto de 90k únicamente inferida del identificador; podría no corresponder a la longitud real de entrenamiento.
- Publicación con 0 descargas y 1 like a fecha de actualización: trazabilidad y mantenimiento inciertos.
- Tamaño del repositorio (245,1 GB) implica requisitos de almacenamiento y ancho de banda considerables.
- No se recomienda su uso en producción sin una evaluación externa previa.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/jungsin3/qwen35-122b-a10b-lunaprev-rw3b-s2-len90k-3ep
- No se han encontrado otros enlaces (papers, blogs, repositorios o demos) en la información disponible.
