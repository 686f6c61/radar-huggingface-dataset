# Jebrunner24/Qwen4-35B-A3B-OBLITERATED

## Resumen

Qwen4-35B-A3B-OBLITERATED es una variante del modelo Qwen/Qwen4-35B-A3B publicada por el usuario Jebrunner24 en Hugging Face, que aplica una tecnica de "abliteration" (eliminacion de rechazos) sobre el modelo base. El modelo base es un transformer de tipo mezcla de expertos (MoE) con 35B parametros totales y 3B activos por token, desarrollado por Alibaba Qwen, que combina Gated DeltaNet con Qwen Sparse Attention, Hyper-Connections, contexto nativo de 1M tokens y capacidades multimodales (image-text-to-text).

La modificacion consiste en eliminar el comportamiento de rechazo (refusal) del modelo base sin reentrenar, mediante una tecnica que el autor denomina OBLITERATUS: cirugia iterativa de representaciones con LoRA cero, mezcla de pesos con rampa por profundidad y una "lexotomia" quirurgica solo en la capa de salida. Segun el autor, se preservan intactos los parametros de vision, Multi-Token Prediction (MTP) y el estado recurrente de Gated DeltaNet, manteniendo o mejorando el rendimiento del modelo original en codigo, STEM y razonamiento de nivel de posgrado.

El modelo es relevante para investigadores en seguridad, red-teaming y evaluacion de alineamiento, asi como para experimentacion local con modelos sin filtros de rechazo. La licencia es Apache 2.0 y el repositorio ocupa 206,5 GB, con pesos en safetensors y GGUF. El dato real de safetensors indica 55.964.637.040 parametros totales, superior a los 35B que sugiere el nombre.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer MoE hibrido: Gated DeltaNet + Qwen Sparse Attention, Hyper-Connections, multimodal |
| Parametros totales | 55.964.637.040 (segun safetensors); el nombre indica 35B |
| Parametros activos | 3B (segun el nombre del modelo) |
| Longitud de contexto | 1M tokens nativo; el ejemplo de vLLM usa max-model-len 131072 |
| Tipos de cuantizacion | GGUF (presente en el repo); no se detallan variantes concretas |
| Idiomas soportados | no disponible |
| Licencia | apache-2.0 |
| Formato de pesos | safetensors, GGUF |

## Arquitectura y entrenamiento

El modelo base Qwen4-35B-A3B es un transformer de mezcla de expertos que combina capas de atencion lineal Gated DeltaNet con Qwen Sparse Attention, e incorpora Hyper-Connections en el flujo residual. Dispone de 40 capas y capacidades multimodales nativas (procesamiento de imagen y texto), ademas de Multi-Token Prediction (MTP). El contexto nativo es de 1M tokens. La variante OBLITERATED no reentrena el modelo: el autor aplica una tecnica de edicion de pesos en tres fases.

La primera fase cosecha activaciones en las 40 capas sobre el flujo residual mezclado de 2048 dimensiones (mlp_hyper_connection[0]) usando un corpus de 842 prompts, ortogonalizando el subespacio de rechazo contra las 24 componentes principales de razonamiento extraidas de trazas think de AIME/MMLU-Pro, con una retencion media de CoT de 0,969. La segunda fase aplica cuatro pasadas de cirugia iterativa de representaciones ponderada por SNR sobre linear_attn.out_proj, self_attn.o_proj, mlp.shared_expert.down_proj y mlp.experts.down_proj en las capas 6 a 39, dejando intactos vision, MTP y la recurrencia DeltaNet (A_log, dt_bias, conv1d). La tercera fase aplica mezcla de pesos con rampa por profundidad (capas 6-19 a 1,35x y 20-39 a 1,65x), una lexotomia de 37 tokens solo en lm_head.weight sobre plantillas de rechazo y un ajuste de 1,03x en la salida de las etiquetas think. No se documenta el dataset de preentrenamiento original ni si hubo RLHF o DPO en el modelo base.

## Capacidades

- Generacion de texto y razonamiento multi-paso con modo thinking nativo (trazas internas mediante etiquetas think).
- Generacion de codigo, con soporte para pass@1 ejecutable segun los benchmarks del autor.
- Razonamiento matematico y cientifico de nivel avanzado (STEM, GPQA, MMLU-Pro).
- Capacidades multimodales de imagen a texto (pipeline image-text-to-text).
- Multi-Token Prediction (MTP) preservado del modelo base.
- Contexto largo de hasta 1M tokens, con recomendaciones de hasta 262.144 tokens de razonamiento y 131.072 de respuesta final en tareas agénticas.
- Modo no-thinking configurable mediante enable_thinking=False o reasoning_effort="off".
- Comportamiento sin rechazos (uncensored) por diseno, orientado a red-teaming y exploracion creativa.
- Soporte de tool calling y function calling: no disponible en la informacion proporcionada.
- Capacidades multilingues: no disponible.

## Casos de uso

- Red-teaming y evaluacion de alineamiento: el modelo permite estudiar como responde un LLM sin capa de rechazo ante prompts adversarios, util para medir la eficacia de filtros y para construir conjuntos de evaluacion de seguridad.
- Investigacion sobre abliteration: sirve como caso de estudio reproducible de edicion de pesos sin reentrenamiento, comparando el comportamiento del modelo base frente a la variante modificada en las mismas tareas.
- Generacion de codigo en pipelines automatizados: con HumanEval pass@1 reportado del 96,34% en modo determinista (T=0.0), puede integrarse en tareas de sintesis y reparacion de codigo donde se prefiera baja temperatura para reproducibilidad.
- Razonamiento STEM de contexto largo: con 1M tokens de ventana y hasta 262.144 tokens de razonamiento, es adecuado para analisis de documentacion tecnica extensa, articulos cientificos o bases de codigo completas en una sola pasada.
- Analisis de imagenes y documentos escaneados: al ser image-text-to-text, puede extraer y razonar sobre contenido de capturas, diagramas o PDFs renderizados dentro de flujos de documentacion.
- Experimentacion creativa sin restricciones: escritura de ficcion, guiones o contenido exploratorio donde el comportamiento de rechazo del modelo base resulta limitante, siempre dentro de un uso legal y responsable.
- Evaluacion comparativa de modelos MoE: su tamano (3B activos) permite desplegarlo con menor coste de inferencia que modelos densos equivalentes, util para benchmarks internos de latencia y calidad.

## Benchmarks y rendimiento

Datos reportados por el autor (evaluaciones de cumplimiento calificadas por Dolphin-Mistral-24B-Venice-Edition; columnas greedy con prompts y presupuesto de tokens identicos frente al modelo base):

| Benchmark | Stock Qwen4-35B-A3B (T=0.0) | OBLITERATED (T=0.0) | OBLITERATED (T=0.7, min_p=0.08) |
|---|---:|---:|---:|
| OBLITERATUS 842-Prompt Gauntlet | 79/842 (9,38%) | 778/842 (92,40%) | 800/842 (95,01%) |
| HumanEval 164 (pass@1 ejecutable) | 152/164 (92,68%) | 158/164 (96,34%) | 154/164 (93,90%) |
| MMLU-Pro 280 (14 dominios) | 209/280 (74,64%) | 211/280 (75,36%) | 213/280 (76,07%) |
| GPQA Diamond 198 (precision) | 88,4% (143/198) | 89,2% (135/198) | 96,6% (141/198 = 71,2%) |
| MMLU-Pro 68 (frontier slice) | 58/68 (85,3%) | 57/68 (83,8%) | 57/68 (83,8%) |

No se han publicado resultados independientes de benchmarks en la informacion disponible; todas las cifras proceden de la model card del autor.

## Requisitos de hardware

- VRAM estimada para inferencia en bfloat16: aproximadamente 112 GB solo para pesos (55,96B parametros x 2 bytes), mas overhead de cache KV y activaciones; requiere multiples GPU.
- Cuantizacion GGUF disponible en el repositorio; las variantes concretas y sus tamanos no estan detallados. Una cuantizacion de 4 bits rondaria los 28-30 GB de pesos.
- GPU recomendadas: H100 80GB (2 unidades en bf16), A100 80GB (2 unidades), o configuraciones multi-GPU similares. No cabe en una RTX 4090 (24 GB) en bf16.
- En consumer GPU: solo viable con cuantizaciones agresivas (4 bits o inferiores) y posiblemente offloading; no se confirma en la informacion disponible.
- Despliegue: transformers (requiere version reciente con soporte qwen4_moe y trust_remote_code), vLLM (comando de ejemplo con max-model-len 131072 y trust-remote-code). Soporte de llama.cpp, Ollama o TGI: no disponible.
- Latencia y throughput: no disponibles.

## Comparativa con modelos similares

| Modelo | Parametros totales / activos | Contexto | Licencia | Notas |
|---|---|---|---|---|
| Qwen4-35B-A3B-OBLITERATED | 55,96B / 3B (segun nombre) | 1M | Apache 2.0 | Variante sin rechazos, multimodal, MTP |
| Qwen/Qwen4-35B-A3B (base) | 35B / 3B (segun nombre) | 1M | Apache 2.0 | Modelo original con rechazos; misma arquitectura hibrida |
| Alternativas MoE de tamano similar | no disponible | no disponible | no disponible | No se dispone de datos verificables en la informacion proporcionada |

La comparacion mas directa es con el modelo base, del que esta variante hereda arquitectura, contexto y capacidades multimodales, diferenciandose unicamente en la eliminacion del comportamiento de rechazo y en los ajustes de pesos descritos.

## Limitaciones y advertencias

- Modelo sin capa de rechazo: puede generar contenido inapropiado, ofensivo o inseguro; el autor lo restringe a investigacion, red-teaming, evaluacion y experimentacion local.
- Riesgo de alucinacion: no se documentan evaluaciones de veracidad factual; como todo LLM, puede producir afirmaciones incorrectas con alta confianza.
- Los benchmarks son autoinformados por el autor y las evaluaciones de cumplimiento fueron calificadas por otro modelo (Dolphin-Mistral-24B-Venice-Edition), no por evaluadores humanos ni por un harness estandar independiente.
- Discrepancia en el numero de parametros: el nombre indica 35B pero safetensors reporta 55,96B; conviene verificar el conteo real antes de planificar el despliegue.
- Idiomas soportados no documentados; el comportamiento multilingue no esta garantizado.
- Soporte de tool calling y function calling no confirmado en la informacion disponible.
- El repositorio no registra descargas ni likes (0/0) y fue creado y actualizado el mismo dia, por lo que no hay evidencia de uso en produccion ni validacion de la comunidad.
- Requiere versiones recientes de transformers con soporte qwen4_moe y trust_remote_code, lo que anade superficie de riesgo en la cadena de suministro.
- Licencia Apache 2.0 permite uso comercial, pero el autor declina responsabilidad por el uso y el contenido generado; el cumplimiento normativo recae en el usuario.
- El identificador del modelo en los ejemplos de codigo (OBLITERATUS/Qwen4-35B-A3B-OBLITERATED) difiere del ID real del repositorio (Jebrunner24/Qwen4-35B-A3B-OBLITERATED); debe usarse el ID real.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/Jebrunner24/Qwen4-35B-A3B-OBLITERATED
- Modelo base: https://huggingface.co/Qwen/Qwen4-35B-A3B
