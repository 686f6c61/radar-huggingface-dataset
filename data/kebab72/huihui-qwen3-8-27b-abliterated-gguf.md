# kebab72/Huihui-Qwen3.8-27B-abliterated-GGUF

## Resumen

Huihui-Qwen3.8-27B-abliterated-GGUF es una versión "abliterated" (sin rechazos, uncensored) del modelo Qwen/Qwen3.8-27B, publicada por el usuario kebab72 en Hugging Face. La abliteración es una técnica que elimina la dirección de activación asociada a las respuestas de rechazo en los transformers, de modo que el modelo deja de negarse a responder ciertas peticiones. El modelo base Qwen3.8-27B es un transformer multimodal (image-text-to-text) de 27.320.697.856 parámetros según los safetensors del repositorio.

El repositorio distribuye exclusivamente pesos en formato GGUF, con múltiples variantes de cuantización que van desde 2 bits (incluyendo variantes ternarias) hasta BF16, y está pensado para su uso con llama.cpp y forks específicos. El tamaño total del repositorio es de 865,3 GB, lo que refleja la acumulación de decenas de variantes cuantizadas y parches.

La relevancia de esta ficha es doble: por un lado, documenta un caso de modelo derivado sin censura con licencia Apache 2.0; por otro, ilustra las prácticas actuales de cuantización extrema (ternaria, 2 bits) y de parcheo de pesos para modelos de gran tamaño. No obstante, el modelo no cuenta con descargas ni likes en el momento de la consulta y su model card es fundamentalmente un registro de cambios técnicos, no una evaluación de capacidades.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer multimodal (image-text-to-text) con hybrid-attention, según tags del autor; detalles exactos no disponibles |
| Parametros totales | 27.320.697.856 |
| Parametros activos | no disponible (no se indica que sea MoE) |
| Longitud de contexto | 262.144 tokens nativos según el ejemplo de llama-server (--yarn-orig-ctx 262144); extensible a 1.048.576 con YaRN (rope-scale 4) |
| Tipos de cuantizacion | BF16, Q8_0_L, Q6_K_L, Q5_K_L, Q4_K_L, Q3_K_L, Q2_K_L, UD (Unsloth Dynamic), GSQ-RCO, Ternary (PTQ1/Q2_K/Q3_K), IQ2-mix, entre otras variantes derivadas |
| Idiomas soportados | no disponible |
| Licencia | apache-2.0 |
| Formato de pesos | GGUF (con mmproj separado para visión en BF16) |

## Arquitectura y entrenamiento

El modelo base Qwen3.8-27B es un transformer multimodal de 27,3 mil millones de parámetros que procesa entradas de imagen y texto (pipeline image-text-to-text). Los tags del autor mencionan "hybrid-attention", lo que sugiere una combinación de mecanismos de atención (posiblemente atención lineal o híbrida junto con atención completa), aunque la model card no detalla la proporción ni el diseño exacto. El ejemplo de despliegue emplea `--rope-scaling yarn` con `--rope-scale 4` sobre una longitud original de 262.144 tokens para alcanzar 1.048.576 tokens de contexto, lo que confirma que el modelo usa RoPE con extensión YaRN.

El proceso de abliteración se aplica sobre los pesos del modelo base: se identifican y eliminan las direcciones de activación responsables de los rechazos. En esta publicación, el autor indica que en las primeras versiones se retuvieron las primeras 15 capas sin ablacionar, y en actualizaciones posteriores solo se ablacionan las capas 17 a 52 o 22 a 52 (indexación 0-based), dejando el resto intacto. Además, se modifican los pesos diana (token_embd, output, ffn_down, ssm_out, attn_output) y se convierten a Q8_0 o BF16 en las variantes de baja precisión para mejorar la calidad de respuesta. No se dispone de información sobre el número de tokens de entrenamiento, la composición del dataset ni si hubo RLHF o DPO en el modelo base.

Una innovación destacable es la inclusión de una serie "patch-unsloth" que contiene 27 pesos adicionales y permite parchear todas las variantes cuantizadas de unsloth/Qwen3.8-27B-GGUF, desde UD-IQ1_S hasta BF16, ahorrando espacio de almacenamiento. También se distribuyen variantes ternarias que requieren el fork PrismML-Eng/llama.cpp, ya que llama.cpp estándar no puede ejecutarlas.

## Capacidades

- Generación de texto y razonamiento conversacional multi-turno, heredado del modelo base Qwen3.8-27B.
- Procesamiento de imagen y texto (image-text-to-text), con un componente visual mmproj separado en BF16.
- Capacidad de contexto largo: 262.144 tokens nativos y hasta 1.048.576 tokens mediante escalado YaRN.
- Modo "uncensored": la abliteración elimina los rechazos, por lo que el modelo responde a peticiones que el modelo base rechazaría.
- Soporte de tool calling y function calling a través de la plantilla Jinja (`--jinja` en llama-server), aunque no se documenta explícitamente en la model card.
- Capacidades multilingües: no disponibles en la información proporcionada.
- Capacidades de agente y razonamiento multi-paso: no documentadas explícitamente; dependen del modelo base.

## Casos de uso

- Investigación sobre alineación y seguridad: el modelo permite estudiar cómo la abliteración afecta a la distribución de respuestas y a la tasa de rechazos, comparando con el modelo base en tareas controladas.
- Generación creativa sin restricciones: escritura de ficción, guiones o narrativa que aborde temas sensibles, donde el modelo base aplicaría rechazos; adecuado por su licencia Apache 2.0 y su contexto largo.
- Procesamiento de documentos extensos con imágenes: al aceptar image-text-to-text y 262.144 tokens nativos, puede analizar informes escaneados, gráficos y texto conjuntamente en una sola pasada.
- Despliegue en hardware de consumo: las variantes Q2_K_L, Q3_K_L y Q4_K_L permiten ejecutar un modelo de 27B en GPU consumer con VRAM limitada, gracias a la cuantización agresiva y a la conversión de pesos diana a Q8_0.
- Experimentación con cuantización ternaria y de 2 bits: las series Ternary y UD-IQ1_S sirven para evaluar la degradación de calidad en regímenes de muy baja precisión, usando el fork PrismML-Eng/llama.cpp.
- Servicio de inferencia local con llama.cpp: el ejemplo de la model card con `llama-server`, `-ngl 99`, `-fa on` y caché KV en BF16 permite montar un endpoint compatible con la API de OpenAI en dos RTX 6000 Pro.
- Parcheo y reutilización de cuantizaciones existentes: la serie patch-unsloth permite aplicar la abliteración sobre las cuantizaciones de unsloth sin duplicar el almacenamiento, útil en pipelines de investigación que ya usan esos pesos.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible.

## Requisitos de hardware

- VRAM estimada para inferencia: en BF16, aproximadamente 54,6 GB solo para pesos (27,3B × 2 bytes), más caché KV y el mmproj visual; en Q8_0_L, unos 27 GB; en Q4_K_L, unos 14-16 GB; en Q2_K_L, unos 8-10 GB, aunque el autor advierte que Q2_K_L puede ser mayor que Q3_K y Q4_K por la conversión de pesos diana a Q8_0.
- GPU recomendadas: el ejemplo oficial usa 2× RTX 6000 Pro para BF16 con contexto de 1M; para cuantizaciones Q4/Q5, una RTX 4090 (24 GB) o RTX 3090 (24 GB) es suficiente; para Q8_0_L se recomienda A100 40 GB, H100 o RTX 6000 Ada.
- Cabe en GPU consumer: sí, en variantes Q2_K_L a Q5_K_L en GPUs de 12-24 GB; las variantes ternarias y de 2 bits están pensadas para "on-device" según los tags.
- Opciones de despliegue: llama.cpp (llama-server), forks específicos para pesos ternarios (PrismML-Eng/llama.cpp), y compatibilidad con endpoints según el tag `endpoints_compatible`; no se documenta soporte para vLLM, TGI u Ollama.
- Latencia y throughput estimados: no disponibles.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Licencia | Formato | Notas |
|---|---|---|---|---|---|
| kebab72/Huihui-Qwen3.8-27B-abliterated-GGUF | 27,3B | 262.144 nativo / 1.048.576 con YaRN | Apache 2.0 | GGUF | Sin censura, multimodal, múltiples cuantizaciones |
| Qwen/Qwen3.8-27B (base) | 27,3B | no disponible | Apache 2.0 | safetensors | Modelo original con alineación y rechazos |
| huihui-ai/Huihui-Qwen3.8-27B-abliterated-GGUF | 27,3B | no disponible | Apache 2.0 | GGUF | Repositorio de referencia del que deriva esta publicación |
| unsloth/Qwen3.8-27B-GGUF | 27,3B | no disponible | Apache 2.0 | GGUF (UD) | Cuantizaciones dinámicas compatibles con el parche patch-unsloth |

## Limitaciones y advertencias

- La abliteración es una técnica tosca y de prueba de concepto según el propio autor; puede degradar capacidades del modelo base y no garantiza eliminar todos los rechazos.
- Riesgo elevado de alucinación y de respuestas dañinas: al eliminar los mecanismos de rechazo, el modelo puede generar contenido inseguro, ofensivo o factualmente incorrecto sin advertencia.
- Sesgos conocidos: no documentados en la información disponible; se heredan los del modelo base, que no se detallan.
- Idiomas soportados: no disponibles; no se puede confirmar el rendimiento multilingüe.
- Restricciones de licencia: Apache 2.0 permite uso comercial, pero el usuario asume la responsabilidad legal y ética del contenido generado sin censura.
- Las variantes ternarias requieren un fork específico de llama.cpp (PrismML-Eng/llama.cpp); llama.cpp estándar no las ejecuta.
- El tamaño de las cuantizaciones no es estándar: Q2_K_L puede ser mayor que Q3_K y Q4_K por la conversión de pesos diana a Q8_0.
- El repositorio tiene 0 descargas y 0 likes, y la model card es un registro de cambios sin evaluación de calidad; no hay validación independiente.
- El contexto de 1M tokens requiere configuración manual de YaRN y hardware con VRAM suficiente; no es el comportamiento por defecto.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/kebab72/Huihui-Qwen3.8-27B-abliterated-GGUF
- Modelo base: https://huggingface.co/Qwen/Qwen3.8-27B
- Repositorio de referencia huihui-ai: https://huggingface.co/huihui-ai/Huihui-Qwen3.8-27B-abliterated-GGUF
- Cuantizaciones Unsloth: https://huggingface.co/unsloth/Qwen3.8-27B-GGUF
- Técnica de abliteración: https://github.com/Sumandora/remove-refusals-with-transformers
- Fork llama.cpp para pesos ternarios: https://github.com/PrismML-Eng/llama.cpp
- Pesos ternarios de origen: https://huggingface.co/prism-ml/Ternary-Bonsai-2-27B-gguf
- GSQ-RCO de origen: https://huggingface.co/ISTA-DASLab/Qwen3.8-27B-GSQ-RCO-GGUF
- Underdog-Saluki de origen: https://huggingface.co/ConwayResearch/Underdog-Saluki-27B-1.0
- Swift-1.5 de origen: https://huggingface.co/ukisai/Swift-1.5-Qwen3.8-27B-GSQ-RCO-GGUF
- Instrucciones del parche: https://huggingface.co/huihui-ai/Huihui-Qwen3.8-27B-abliterated-GGUF/tree/main/patch-unsloth
