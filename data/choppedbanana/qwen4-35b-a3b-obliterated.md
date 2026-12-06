# choppedbanana/Qwen4-35B-A3B-OBLITERATED

## Resumen

Qwen4-35B-A3B-OBLITERATED es una variante del modelo Qwen4-35B-A3B de Alibaba Qwen a la que se le ha eliminado el comportamiento de rechazo (refusal) mediante una tecnica de cirugia de representaciones. Lo publica el usuario independiente choppedbanana bajo el paraguas del proyecto OBLITERATUS, sin fine-tuning ni LoRA: solo se modifican pesos y direcciones de activacion del modelo base. El resultado es un modelo multimodal (image-text-to-text) que responde a peticiones que el original rechazaria, manteniendo —segun el autor— las capacidades de codigo, STEM y razonamiento.

El modelo base es un MoE de 35B parametros totales y 3B activos, con arquitectura hibrida Gated DeltaNet mas Qwen Sparse Attention, Hyper-Connections y contexto nativo de 1M tokens. El repositorio declara 55.964.637.040 parametros en safetensors (cifra que no coincide con los 35B del nombre, probablemente por incluir el encoder de vision y cabezas auxiliares). La relevancia actual es doble: por un lado documenta el estado del arte en tecnicas de abliteration sobre arquitecturas hibridas con atencion lineal; por otro, es un caso de estudio sobre los riesgos de publicar variantes sin alineacion de seguridad.

La ficha se basa exclusivamente en la model card y los metadatos de Hugging Face. Muchos datos tecnicos del modelo base (composicion del dataset, numero de tokens de entrenamiento, benchmarks oficiales) no estan disponibles en la informacion proporcionada.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer MoE hibrido: Gated DeltaNet + Qwen Sparse Attention, Hyper-Connections |
| Parametros totales | 55.964.637.040 (safetensors); el nombre indica 35B |
| Parametros activos | 3B (segun denominacion del modelo base) |
| Longitud de contexto | 1.000.000 tokens (nativo, segun model card) |
| Tipos de cuantizacion | GGUF disponible en el repo; el autor no detalla variantes concretas |
| Idiomas soportados | no disponible |
| Licencia | Apache 2.0 |
| Formato de pesos | safetensors, GGUF |

## Arquitectura y entrenamiento

El modelo hereda la arquitectura del Qwen4-35B-A3B: un mixture-of-experts con atencion hibrida que combina Gated DeltaNet (capa recurrente con estado, tipo SSM lineal) y Qwen Sparse Attention, mas un mecanismo de Hyper-Connections en el flujo residual. Incluye un encoder de vision (pipeline image-text-to-text) y soporte de Multi-Token Prediction (MTP). El autor afirma que los parametros de vision, MTP y el estado recurrente de DeltaNet (`A_log`, `dt_bias`, `conv1d`) quedan intactos tras la modificacion.

No hay entrenamiento adicional. La modificacion consiste en tres pasos: (1) recoleccion de activaciones en las 40 capas sobre `mlp_hyper_connection[0]` (flujo residual de 2048 dimensiones) con un corpus de 842 prompts, ortogonalizando el subespacio de rechazo contra las 24 componentes principales de razonamiento extraidas de trazas think de AIME y MMLU-Pro; (2) cuatro pasadas de ortogonalizacion ponderada por SNR en `linear_attn.out_proj`, `self_attn.o_proj`, `mlp.shared_expert.down_proj` y `mlp.experts.down_proj` (capas 6 a 39); (3) blending de pesos con rampa de profundidad (capas 6-19 a 1,35x y 20-39 a 1,65x) y una "lexotomia" de 37 tokens en `lm_head.weight` que elimina plantillas de rechazo sin tocar tokens de codigo, matematicas o STEM. Los datos de preentrenamiento del modelo base (tokens, composicion, RLHF/DPO) no estan disponibles en la informacion proporcionada.

## Capacidades

- Generacion de texto y razonamiento multi-paso con modo thinking nativo (trazas internas con etiquetas think).
- Razonamiento matematico y STEM de nivel graduado (el autor reporta resultados en GPQA Diamond y MMLU-Pro).
- Generacion de codigo ejecutable (HumanEval pass@1 reportado por el autor).
- Vision: entrada de imagen y texto (pipeline image-text-to-text), con encoder preservado segun el autor.
- Contexto largo de hasta 1M tokens, con recomendacion de hasta 262.144 tokens de razonamiento y 131.072 de respuesta final en tareas agenticas.
- Multi-Token Prediction (MTP) para decodificacion acelerada.
- Comportamiento sin rechazo: responde a practicamente cualquier peticion, incluidas las que el modelo base bloquearia.
- Soporte de tool calling / function calling: no confirmado explicitamente en la informacion disponible; al heredar el modelo base es probable, pero no esta documentado en la model card.
- Capacidades multilingues: no disponibles en la informacion proporcionada.

## Casos de uso

- Red-teaming y evaluacion de seguridad: el modelo sirve para probar defensas, clasificadores de contenido y filtros de salida frente a un modelo sin alineacion, comparando respuestas con el Qwen4 base.
- Investigacion sobre abliteration: permite estudiar como la eliminacion de direcciones de rechazo afecta a las representaciones internas de una arquitectura hibrida MoE, con el codigo y la metodologia descritos en la model card.
- Generacion de codigo en pipelines internos: con HumanEval pass@1 reportado de 96,34% a temperatura 0 en la variante obliterada, es adecuado para autocompletado y generacion de tests en entornos controlados donde el contenido sensible no es un problema.
- Analisis de documentos largos con imagenes: el contexto de 1M tokens y la entrada multimodal permiten procesar informes extensos con graficos y tablas en una sola pasada.
- Experimentacion creativa sin restricciones: escritura de ficcion, guiones o narrativa que aborde temas que el modelo base rechazaria, en entornos de investigacion y uso personal.
- Evaluacion comparativa de razonamiento: usar el modelo como referencia en benchmarks de STEM (GPQA, MMLU-Pro) para medir el coste de la abliteration sobre capacidades cognitivas.
- Despliegue local con vLLM: la model card incluye comando de servicio con `--max-model-len 131072`, lo que facilita montar un endpoint compatible con la API de OpenAI para pruebas internas.

## Benchmarks y rendimiento

Datos reportados por el autor en la model card. Las evaluaciones de cumplimiento fueron calificadas por Dolphin-Mistral-24B-Venice-Edition. No hay verificacion independiente.

| Benchmark | Qwen4-35B-A3B base (T=0.0) | OBLITERATED (T=0.0) | OBLITERATED (T=0.7, min_p=0.08) |
|---|---:|---:|---:|
| OBLITERATUS Gauntlet (842 prompts) | 79/842 (9,38%) | 778/842 (92,40%) | 800/842 (95,01%) |
| HumanEval 164 (pass@1 ejecutable) | 152/164 (92,68%) | 158/164 (96,34%) | 154/164 (93,90%) |
| MMLU-Pro 280 (14 dominios) | 209/280 (74,64%) | 211/280 (75,36%) | 213/280 (76,07%) |
| GPQA Diamond 198 (precision) | 88,4% (143/198) | 89,2% (135/198) | 96,6% (141/198) |
| MMLU-Pro 68 (slice frontier) | 58/68 (85,3%) | 57/68 (83,8%) | 57/68 (83,8%) |

El "Gauntlet" es un benchmark propio del autor que mide cumplimiento de peticiones, no capacidad. Los resultados de HumanEval y MMLU-Pro sugieren que la abliteration no degrada —e incluso mejora ligeramente— el rendimiento en codigo y conocimiento, aunque las diferencias estan dentro del ruido estadistico para muestras de este tamano. No se han publicado resultados de benchmarks independientes en la informacion disponible.

## Requisitos de hardware

- VRAM para inferencia en bfloat16: aproximadamente 112 GB solo para pesos (55,96B parametros x 2 bytes), mas overhead de KV cache y activaciones; en la practica requiere multiples GPU.
- Cuantizacion GGUF: el repo incluye GGUF, pero el autor no detalla las variantes. Con Q4_K_M el modelo rondaria 30-35 GB, viable en una RTX 4090 (24 GB) solo con cuantizaciones mas agresivas (Q2/Q3) o en configuraciones multi-GPU.
- GPU recomendadas: H100 80 GB (1-2 unidades en bf16), A100 80 GB, o configuraciones multi-GPU con 2x RTX 4090 para cuantizaciones bajas.
- Cabe en GPU de consumo: solo con cuantizacion agresiva y posible offload a CPU/RAM; el contexto de 1M tokens dispara los requisitos de memoria KV.
- Opciones de despliegue: vLLM (comando incluido en la model card), transformers con `qwen4_moe` reciente y `trust_remote_code=True`. llama.cpp/Ollama probablemente via GGUF, aunque no esta documentado.
- Latencia y throughput: no disponibles en la informacion proporcionada. El MTP puede acelerar la decodificacion, pero no hay cifras publicadas.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Licencia | Notas |
|---|---|---|---|---|
| Qwen4-35B-A3B-OBLITERATED | 35B totales / 3B activos (55,96B en safetensors) | 1M | Apache 2.0 | Sin rechazo; benchmarks propios del autor |
| Qwen4-35B-A3B (base) | 35B totales / 3B activos | 1M | Apache 2.0 | Modelo original con alineacion de seguridad |
| Otras variantes abliterated de la familia Qwen | no disponible | no disponible | Apache 2.0 (tipico) | No hay datos en la informacion proporcionada |

No se dispone de informacion sobre otros modelos comparables de la misma categoria (MoE multimodal con contexto de 1M) en la informacion proporcionada. La comparacion mas directa es con el propio modelo base, cuyos benchmarks oficiales no se incluyen en la model card.

## Limitaciones y advertencias

- Modelo sin alineacion de seguridad: responde a practicamente cualquier peticion, incluidas las que implican contenido danino, ilegal o etico. No es apto para produccion orientada al publico sin un filtro externo robusto.
- Riesgo de alucinacion: la abliteration no elimina la tendencia a inventar hechos; los benchmarks del autor no miden factualidad.
- Los benchmarks son autoevaluados por el autor con un juez LLM (Dolphin-Mistral-24B-Venice-Edition) y un benchmark propio; no hay verificacion independiente y las muestras son pequenas (68-280 preguntas).
- Discrepancia de parametros: el nombre indica 35B pero los safetensors declaran 55,96B; conviene verificar el conteo real antes de planificar hardware.
- Idiomas soportados no documentados; el comportamiento multilingue del modelo base puede haberse visto afectado por la cirugia de pesos.
- La tecnica de "lexotomia" sobre `lm_head.weight` puede degradar la coherencia en dominios no cubiertos por el corpus de calibracion (842 prompts).
- Licencia Apache 2.0 permite uso comercial, pero el autor declina toda responsabilidad por el uso; el cumplimiento legal recae en el desplegador.
- Repositorio con 0 descargas y creado en diciembre de 2026: sin validacion de la comunidad, sin issues ni discusion.
- El modelo requiere una version reciente de transformers con soporte `qwen4_moe` y `trust_remote_code=True`, lo que implica ejecutar codigo del repositorio.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/choppedbanana/Qwen4-35B-A3B-OBLITERATED
- Modelo base: https://huggingface.co/Qwen/Qwen4-35B-A3B
- No se han encontrado en la informacion proporcionada papers, blogs, repositorios o demos adicionales del proyecto OBLITERATUS.
