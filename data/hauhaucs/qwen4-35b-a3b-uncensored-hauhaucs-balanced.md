# HauhauCS/Qwen4-35B-A3B-Uncensored-HauhauCS-Balanced

## Resumen

Qwen4-35B-A3B-Uncensored-HauhauCS-Balanced es una cuantización GGUF de la familia Qwen4-35B-A3B, un modelo MoE multimodal (texto e imagen) de aproximadamente 35 000 millones de parámetros con unos 3 000 millones activos por token, publicado por el usuario HauhauCS sobre el modelo base Qwen/Qwen4-35B-A3B. El autor aplica su perfil de "desensibilización" o *uncensoring* denominado Balanced, orientado a eliminar comportamientos de rechazo en tareas de rol, escritura creativa y conversación, manteniendo las capacidades originales de razonamiento, código, uso de herramientas y visión.

La relevancia de esta ficha radica en que combina dos elementos poco habituales: por un lado, una arquitectura híbrida con capas Gated DeltaNet y Qwen Sparse Attention dentro de un MoE de 256 expertos, con una ventana de contexto nativa de 1 048 576 tokens; por otro, una tabla de embeddings n-gram de 20 000 millones de parámetros ("Engram") que ocupa una parte muy significativa del tamaño de los ficheros. El repositorio acumula 120 931 descargas y 99 *likes*, con licencia Apache 2.0 y pesos únicamente en formato GGUF, lo que lo hace consumible desde llama.cpp y entornos compatibles.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | MoE híbrido: 40 capas con 10 bloques de 3 x (Gated DeltaNet -> MoE) + 1 x (Qwen Sparse Attention -> MoE); 256 expertos, 8 enrutados + 1 compartido, tamano intermedio de experto 512; hidden size 2048; vocabulario 248 320 |
| Parametros totales | 35B (modelo base) + ~20B de tabla de embeddings n-gram (Engram) + ~2B de cabeza MTP; metadatos del Hub: 56 376 690 560 parametros |
| Parametros activos | ~3B por token |
| Longitud de contexto | 1 048 576 tokens nativos |
| Tipos de cuantizacion | Q8_K_P, Q6_K_P, Q5_K_P, Q4_K_P, IQ4_XS, Q3_K_P, IQ3_M, IQ3_XS, Q2_K_P, IQ2_M; proyector de vision en F16 (mmproj) |
| Idiomas soportados | Ingles, chino y multilingue |
| Licencia | Apache 2.0 |
| Formato de pesos | GGUF (solo cuantizaciones); proyector de vision GGUF F16 separado |

## Arquitectura y entrenamiento

El modelo base Qwen4-35B-A3B emplea una arquitectura híbrida de mezcla de expertos (MoE) con 40 capas organizadas en bloques que alternan capas Gated DeltaNet, un mecanismo de atención lineal recurrente, con capas de Qwen Sparse Attention. Cada bloque MoE dispone de 256 expertos, de los que 8 se enrutan más 1 compartido por token, con tamaño intermedio de 512 y un *hidden size* de 2048. El vocabulario está acolchado hasta 248 320 tokens. Adicionalmente incorpora una capa MTP (multi-token prediction) nativa entrenada para *drafting* multi-paso, lo que habilita decodificación especulativa sin modelo borrador independiente.

La particularidad de esta variante es la inclusión de una tabla de embeddings n-gram de aproximadamente 20 000 millones de parámetros (denominada Engram), almacenada en Q8_0 en todos los GGUF y que se contabiliza en el tamaño del fichero pero no en el BPW. Según el autor, no se han modificado los datasets ni las capacidades previstas del modelo base: la intervención se limita a aplicar el perfil Balanced de *uncensoring*, que elimina los rechazos declarados (0 de 465 pruebas de rechazo según la model card) manteniendo posibles preámbulos mínimos o repreguntas en prompts difíciles. No se dispone en la información proporcionada de datos sobre el número de tokens de entrenamiento, la composición del dataset ni el uso de RLHF o DPO en el modelo base.

## Capacidades

- Generación de texto y razonamiento multi-paso, incluyendo tareas de larga cadena de pensamiento (etiquetas think en el modelo base).
- Generación de código y flujos de trabajo agénticos (*agentic coding*), con soporte de *tool calling* y *function calling* según las etiquetas del repositorio.
- Comprensión de imágenes mediante el proyector de visión F16 (pipeline `image-text-to-text`).
- Ventana de contexto nativa de 1 048 576 tokens, apta para documentos extensos y sesiones largas de rol.
- Decodificación especulativa nativa mediante la cabeza MTP, con hasta un 13 % de incremento de velocidad frente al MTP estándar según el autor.
- Multilingüe, con cobertura destacada de inglés y chino.
- Modo conversacional y de rol (*roleplay*) sin rechazos declarados en la variante Balanced.
- Compatible con endpoints estándar (etiqueta `endpoints_compatible`).

## Casos de uso

- **Escritura creativa y roleplay de sesiones largas**: la ventana de 1 048 576 tokens permite mantener personajes, tramas y contexto acumulado durante sesiones extensas sin truncar; el perfil Balanced elimina rechazos en contenido narrativo sensible. El autor recomienda profundidad de *drafting* MTP 2 para escritura creativa y rol.
- **Programación agéntica en producción**: con ~3B parámetros activos por token, la latencia por token es baja pese al tamaño total, y el soporte de *tool calling* permite integrarlo en pipelines de CI/CD o agentes que ejecutan comandos y editan repositorios. El autor recomienda la variante Balanced y profundidad MTP 3 para *agentic coding*.
- **Análisis de documentos extensos con imágenes**: la combinación de contexto de un millón de tokens y proyector de visión permite procesar informes, manuales técnicos o contratos con capturas y tablas en una sola pasada, sin troceado agresivo.
- **Asistentes conversacionales multilingües**: el soporte de inglés, chino y multilingüe encaja en atención al cliente o asistentes internos para equipos con usuarios en ambos idiomas, con contexto largo para historial de conversación.
- **Generación de código con razonamiento previo**: las etiquetas *think* del modelo base permiten encadenar razonamiento antes de emitir código, útil en tareas de depuración o diseño de algoritmos donde importa la traza intermedia.
- **Despliegue en estaciones de trabajo con GPU de consumo**: las cuantizaciones IQ2_M (34,08 GB) e IQ3_XS (36,95 GB) permiten ejecutar el modelo en equipos con 24-48 GB de VRAM o con descarga parcial a CPU, algo inviable en el modelo en precisión completa (431 GB de repositorio).
- **Investigación sobre *uncensoring* y alineación**: el repositorio documenta un perfil de intervención concreto (Balanced) y su tasa de rechazos declarada, lo que lo convierte en material de estudio para comparar comportamientos de rechazo frente al modelo base.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible. La model card solo reporta una métrica interna del autor: 0 de 465 rechazos en las pruebas de *uncensoring* de la variante Balanced, y una mejora de hasta el 13 % de velocidad en decodificación especulativa frente al MTP estándar.

## Requisitos de hardware

- **VRAM estimada para inferencia**: depende de la cuantización. IQ2_M ocupa 34,08 GB (12,32 GB sin Engram), IQ3_M 37,91 GB (16,15 GB sin Engram), Q4_K_P 44,17 GB (22,41 GB sin Engram), Q8_K_P 60,49 GB (38,73 GB sin Engram). Añadir 899 MB si se usa el proyector de visión F16. El contexto de 1 048 576 tokens exige KV cache adicional considerable, no cuantificada en estos tamaños.
- **GPU recomendadas**: para Q8_K_P o Q6_K_P, A100 80 GB o H100 80 GB. Para Q4_K_P o Q5_K_P, dos RTX 4090 de 24 GB o una RTX 6000 Ada / L40S de 48 GB. Para IQ3_M o IQ2_M, una RTX 4090 de 24 GB con descarga parcial de capas a CPU es viable, aunque el autor no publica cifras de latencia en ese escenario.
- **GPU de consumo**: cabe en RTX 4090 (24 GB) solo en cuantizaciones IQ2/IQ3 y con *offload* parcial; no cabe en GPUs de 16 GB o menos sin descarga mayoritaria a RAM. El tamaño sin Engram (12,32 GB en IQ2_M) sugiere que el modelo puede ejecutarse sin la tabla n-gram, aunque la model card no detalla el procedimiento.
- **Opciones de despliegue**: llama.cpp (el autor incluye el comando `llama-server` con `--spec-type draft-mtp`), LM Studio (los K_P pueden mostrar `?` en la columna de cuantización, es un problema de visualización), y cualquier backend compatible con GGUF. El repositorio está marcado como `endpoints_compatible`.
- **Latencia y throughput**: no se publican cifras absolutas. Se conoce únicamente la mejora relativa del 13 % con MTP actualizado frente al MTP estándar, y la recomendación de profundidad de *draft* 2 (rol/escritura) o 3 (código agéntico).

## Comparativa con modelos similares

| Modelo | Parametros | Activos | Contexto | Licencia | Formato | Notas |
|---|---|---|---|---|---|---|
| Qwen4-35B-A3B-Uncensored-HauhauCS-Balanced | 35B + ~20B Engram + ~2B MTP | ~3B | 1 048 576 | Apache 2.0 | GGUF | Variante *uncensored* Balanced, visión vía mmproj F16, MTP nativo |
| Qwen/Qwen4-35B-A3B (base) | 35B + ~20B Engram + ~2B MTP | ~3B | 1 048 576 | Apache 2.0 | safetensors (modelo base) | Modelo original con alineación de seguridad estándar |
| Alternativas MoE de ~30-40B con ~3B activos | no disponible | no disponible | no disponible | no disponible | no disponible | No se dispone de datos comparativos en la información proporcionada |

No hay en la información proporcionada resultados de benchmarks que permitan comparar el rendimiento de esta variante frente al modelo base ni frente a otras alternativas de la misma categoría.

## Limitaciones y advertencias

- **Ausencia de filtros de seguridad**: el perfil Balanced elimina los rechazos declarados (0/465), por lo que el modelo puede generar contenido sensible, ofensivo o potencialmente dañino sin advertencia. No es adecuado para aplicaciones orientadas al público sin una capa de moderación propia.
- **Riesgo de alucinación**: no se han publicado evaluaciones de fidelidad o *hallucination rate*; como todo modelo generativo, puede producir afirmaciones incorrectas con aparente seguridad, especialmente en contexto largo donde la atención se diluye.
- **Preámbulos residuales**: el autor advierte de que en prompts difíciles puede aparecer un preámbulo mínimo o una repregunta, pese a la tasa declarada de cero rechazos.
- **Tamaño real superior al nominal**: la tabla Engram de ~20B parámetros añade entre 12 y 22 GB según cuantización. Los usuarios deben planificar VRAM para el tamaño completo del fichero, no solo para los 35B del MoE.
- **Solo GGUF**: el repositorio no ofrece safetensors ni pesos en precisión completa; el ajuste fino o la integración en frameworks que requieran pesos nativos no es directa.
- **Contexto de 1M tokens**: no se documenta el comportamiento degradado a longitudes extremas ni el consumo de KV cache en ese régimen; el contexto máximo no implica calidad constante en toda la ventana.
- **Idiomas**: la cobertura declarada se centra en inglés y chino; el rendimiento en castellano no está documentado y debe validarse empíricamente.
- **Estado del proyecto**: el autor indica que el modelo está "activamente siendo refinado", por lo que los ficheros pueden cambiar y no hay garantía de estabilidad de versiones.
- **Compatibilidad de herramientas**: los cuantizados K_P pueden no ser reconocidos por el widget de compatibilidad de hardware de Hugging Face ni por la columna de cuantización de LM Studio; es un problema de visualización, no de carga.
- **Licencia**: Apache 2.0 permite uso comercial, pero el modelo base y los datos de entrenamiento originales pueden tener condiciones adicionales no detalladas en esta ficha.

## Enlaces

- Repositorio Hugging Face: https://huggingface.co/HauhauCS/Qwen4-35B-A3B-Uncensored-HauhauCS-Balanced
- Modelo base: https://huggingface.co/Qwen/Qwen4-35B-A3B
- Discord del autor: https://discord.gg/SZ5vacTXYf
- Fichero Q8_K_P: https://huggingface.co/HauhauCS/Qwen4-35B-A3B-Uncensored-HauhauCS-Balanced/resolve/main/Qwen4-35B-A3B-Uncensored-HauhauCS-Balanced-Q8_K_P.gguf
- Fichero Q4_K_P: https://huggingface.co/HauhauCS/Qwen4-35B-A3B-Uncensored-HauhauCS-Balanced/resolve/main/Qwen4-35B-A3B-Uncensored-HauhauCS-Balanced-Q4_K_P.gguf
- Proyector de visión F16: https://huggingface.co/HauhauCS/Qwen4-35B-A3B-Uncensored-HauhauCS-Balanced/resolve/main/mmproj-Qwen4-35B-A3B-Uncensored-HauhauCS-Balanced-f16.gguf
