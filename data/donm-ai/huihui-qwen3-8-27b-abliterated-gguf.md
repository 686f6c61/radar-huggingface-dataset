# Donm-ai/Huihui-Qwen3.8-27B-abliterated-GGUF

## Resumen

Huihui-Qwen3.8-27B-abliterated-GGUF es una versión "abliterated" (sin rechazos) del modelo Qwen/Qwen3.8-27B, publicada por el usuario Donm-ai y derivada del trabajo original de huihui-ai. La técnica de abliteration elimina la dirección de activación asociada a los rechazos en el espacio latente del transformer, de modo que el modelo deja de negarse a responder a determinadas peticiones. El modelo base Qwen3.8-27B cuenta con 27.320.697.856 parámetros reales según los pesos safetensors y una ventana de contexto que el autor documenta hasta 1.048.576 tokens mediante escalado YaRN.

El repositorio es eminentemente una distribución de pesos en formato GGUF con múltiples variantes de cuantización, incluidas series derivadas de otros proyectos (Unsloth, ISTA-DASLab, PrismML, ConwayResearch, ukisai). El pipeline declarado es image-text-to-text, lo que implica capacidades multimodales de entrada imagen y texto, aunque la model card no detalla la arquitectura de visión más allá de mencionar que el componente visual no ha sido modificado.

Es relevante ahora porque combina tres tendencias del ecosistema abierto: modelos de gran contexto con atención híbrida, cuantizaciones agresivas de 2 bits y ternarias para despliegue en dispositivo, y variantes sin censura para investigación sobre alineamiento y seguridad. La licencia Apache 2.0 facilita su uso comercial, aunque las modificaciones de abliteration introducen caveats importantes de calidad y seguridad.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer con atención híbrida (hybrid-attention) y componente multimodal; detalles completos no disponibles |
| Parametros totales | 27.320.697.856 |
| Parametros activos | no disponible (no se indica que sea MoE) |
| Longitud de contexto | hasta 1.048.576 tokens con escalado YaRN (contexto nativo documentado en 262.144 tokens en la configuración de llama.cpp) |
| Tipos de cuantizacion | BF16, Q8_0_L, Q6_K_L, Q5_K_L, Q4_K_L, Q3_K_L, Q2_K_L, UD-IQ1_S, variantes ternarias (PTQ1 convertidas a Q2_K/Q3_K), GSQ-RCO, UD-DW, Swift, Underdog-Saluki |
| Idiomas soportados | no disponible |
| Licencia | Apache 2.0 |
| Formato de pesos | GGUF (safetensors para el modelo base; el repo pesa 865,3 GB por las múltiples variantes) |

## Arquitectura y entrenamiento

El modelo base Qwen3.8-27B emplea una arquitectura transformer con atención híbrida, según las etiquetas del repositorio, y un componente multimodal que procesa imagen y texto. La model card menciona explícitamente que el módulo visual y el MTP (multi-token prediction) no han sido modificados por el proceso de abliteration. No se dispone de información sobre el número de tokens de entrenamiento, la composición del dataset ni si hubo fases de RLHF o DPO en el modelo original.

La innovación principal de esta ficha es el proceso de abliteration aplicado por capas: en las primeras versiones se retuvieron las 15 primeras capas sin ablacionar, y en actualizaciones posteriores se ablacionaron únicamente las capas 17 a 52 o 22 a 52 (indexación base 0), dejando el resto intacto para preservar rendimiento. Además, el autor reconvierte los pesos objetivo de la abliteration (token_embd, output, ffn_down, ssm_out, attn_output) a Q8_0 o BF16 en las cuantizaciones bajas, lo que explica que Q2_K_L pueda ocupar más que Q3_K. Las variantes ternarias requieren un fork específico de llama.cpp (PrismML-Eng/llama.cpp) y no funcionan con llama.cpp estándar.

## Capacidades

- Generación de texto conversacional multi-turno con contexto muy largo (hasta 1M tokens con YaRN).
- Procesamiento de imagen y texto (pipeline image-text-to-text), con el módulo visual sin modificar respecto al base.
- Razonamiento multi-paso y soporte de agentes, heredado del modelo Qwen3.8-27B.
- Tool calling y function calling, presumiblemente vía plantilla Jinja (el ejemplo de llama-server usa --jinja).
- Capacidades multilingües: no documentadas en esta ficha; dependen del modelo base.
- Modo de pensamiento (thinking): no confirmado explícitamente en la información disponible.
- Sin rechazos por abliteration: el modelo no aplica las negativas aprendidas durante el alineamiento del base.
- Variantes de cuantización extrema (2 bits, ternaria) orientadas a despliegue on-device en CUDA y Metal.

## Casos de uso

- Investigación sobre alineamiento y seguridad: el modelo permite estudiar qué comportamientos se eliminan con abliteration y cómo afecta a la calidad, comparando capas ablacionadas frente a no ablacionadas.
- Despliegue en dispositivo con cuantización ternaria o de 2 bits: las variantes PrismML y UD-IQ1_S permiten ejecutar un modelo de 27B en hardware con memoria limitada usando el fork de llama.cpp adecuado.
- Procesamiento de documentos largos con imagen: al aceptar image-text-to-text y contexto de hasta 1M tokens, sirve para analizar informes escaneados, gráficos y texto extenso en una sola pasada.
- Atención al cliente sin restricciones de contenido: en entornos controlados donde se requiere responder a consultas sensibles sin rechazos automáticos, con revisión humana posterior.
- Generación de código en pipelines internos: el soporte de tool calling y la plantilla Jinja permiten integrarlo en flujos de CI/CD para autocompletar, revisar o transformar código.
- Experimentación con cuantizaciones híbridas: el repositorio ofrece series GSQ-RCO, UD-DW, Swift y Underdog-Saluki para comparar calidad y tamaño en un mismo modelo base.
- Servicio local con llama-server: el ejemplo de la model card con dos RTX 6000 Pro y --rope-scaling yarn sirve como receta reproducible para servir el modelo con contexto de 1M tokens.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible.

## Requisitos de hardware

- VRAM estimada: el ejemplo oficial usa BF16 con 2× RTX 6000 Pro para contexto de 1M tokens; en Q8_0_L se reduce aproximadamente a la mitad, y las variantes Q4_K_L, Q3_K_L y Q2_K_L permiten bajar progresivamente, aunque el autor advierte que Q2_K_L puede ser mayor que Q3_K por la reconversión de pesos a Q8_0.
- GPU recomendadas: RTX 6000 Pro (ejemplo oficial), A100/H100 para BF16 con contexto largo; RTX 4090 viable en cuantizaciones Q4 o inferiores con contexto reducido.
- Cabe en GPU de consumo: sí, en cuantizaciones Q4_K_L o inferiores y con contexto moderado; las variantes ternarias y de 2 bits están pensadas para on-device.
- Opciones de despliegue: llama.cpp (llama-server) con --jinja; para las variantes ternarias es obligatorio el fork PrismML-Eng/llama.cpp; el repositorio declara compatibilidad con endpoints; vLLM y TGI no están confirmados para estas variantes GGUF.
- Latencia y throughput: no disponibles.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Licencia | Formato | Notas |
|---|---|---|---|---|---|
| Huihui-Qwen3.8-27B-abliterated-GGUF | 27,3B | hasta 1M con YaRN | Apache 2.0 | GGUF | Sin rechazos, multimodal, múltiples cuantizaciones |
| Qwen/Qwen3.8-27B (base) | 27,3B | hasta 1M con YaRN | Apache 2.0 | safetensors | Con alineamiento y rechazos; referencia de calidad |
| unsloth/Qwen3.8-27B-GGUF | 27,3B | hasta 1M con YaRN | Apache 2.0 | GGUF | Cuantizaciones UD estándar, sin abliteration |
| huihui-ai/Huihui-Qwen3.8-27B-abliterated-GGUF | 27,3B | hasta 1M con YaRN | Apache 2.0 | GGUF | Origen de la técnica; Donm-ai añade series derivadas |

## Limitaciones y advertencias

- La abliteration es una técnica tosca y de prueba de concepto según el propio autor; puede degradar la coherencia y la calidad en tareas que dependen de matices de seguridad.
- Riesgo elevado de generar contenido dañino, ofensivo o inexacto sin filtros; no apto para producción orientada al público sin moderación externa.
- Riesgo de alucinación heredado del modelo base, no mitigado por la abliteration.
- Idiomas soportados no documentados; el comportamiento multilingüe depende del base y puede variar.
- Las variantes ternarias requieren un fork de llama.cpp y no funcionan con la versión estándar, lo que complica el despliegue.
- El tamaño del repositorio (865,3 GB) y la mezcla de cuantizaciones no estándar (K_L, Q8_0_L) pueden confundir la selección de archivos; verificar el tensor_types antes de descargar.
- Las series Swift, Underdog-Saluki, Ternary y GSQ-RCO solo ablacionan capas 22-52, por lo que el comportamiento sin rechazos es parcial y puede incluir avisos del autor.
- Aunque la licencia es Apache 2.0, el uso comercial de un modelo sin rechazos exige auditoría legal y de seguridad propia.

## Enlaces

- Hugging Face: https://huggingface.co/Donm-ai/Huihui-Qwen3.8-27B-abliterated-GGUF
- Modelo base: https://huggingface.co/Qwen/Qwen3.8-27B
- Repositorio original de huihui-ai: https://huggingface.co/huihui-ai/Huihui-Qwen3.8-27B-abliterated-GGUF
- Técnica remove-refusals-with-transformers: https://github.com/Sumandora/remove-refusals-with-transformers
- Cuantizaciones Unsloth: https://huggingface.co/unsloth/Qwen3.8-27B-GGUF
- GSQ-RCO (ISTA-DASLab): https://huggingface.co/ISTA-DASLab/Qwen3.8-27B-GSQ-RCO-GGUF
- Ternary Bonsai (PrismML): https://huggingface.co/prism-ml/Ternary-Bonsai-2-27B-gguf
- Fork llama.cpp con kernels ternarios: https://github.com/PrismML-Eng/llama.cpp
- Underdog-Saluki (ConwayResearch): https://huggingface.co/ConwayResearch/Underdog-Saluki-27B-1.0
- Swift-1.5 (ukisai): https://huggingface.co/ukisai/Swift-1.5-Qwen3.8-27B-GSQ-RCO-GGUF
