# heyhayden/Huihui-Qwen3.8-27B-abliterated-GGUF

## Resumen

Huihui-Qwen3.8-27B-abliterated-GGUF es una versión "abliterated" (sin rechazos) del modelo Qwen3.8-27B de Alibaba, publicada por el usuario heyhayden a partir del trabajo original de huihui-ai. El proceso de abliteration elimina la dirección de activación asociada a los rechazos en el espacio latente del transformer, de modo que el modelo deja de negarse a responder a peticiones que el modelo base rechazaría. El resultado conserva la arquitectura y capacidades del original pero con un comportamiento de alineación alterado.

El modelo base Qwen3.8-27B es un transformer multimodal (image-text-to-text) de 27.320.697.856 parámetros (unos 27,3 mil millones), con atención híbrida y soporte declarado de contexto largo (hasta 1.048.576 tokens mediante RoPE scaling tipo YaRN, según la configuración de ejemplo de la model card). Esta distribución GGUF incluye múltiples variantes de cuantización, desde 2 bits (ternary, IQ2) hasta BF16, además de parches para las cuantizaciones de unsloth y variantes derivadas de otros modelos comunitarios.

La relevancia de esta ficha es doble: por un lado documenta una familia de cuantizaciones GGUF orientadas a ejecución local (llama.cpp, CUDA, Metal, on-device); por otro, advierte de que se trata de un experimento de prueba/validación con ablación parcial en varias de sus variantes (solo determinadas capas fueron ablacionadas), lo que implica un comportamiento irregular y no garantizado. El repositorio ocupa 865,3 GB por acumulación de variantes y no registra descargas ni likes en el momento de la consulta.

## Especificaciones técnicas

| Parámetro | Valor |
|---|---|
| Arquitectura | Transformer multimodal con atención híbrida (hybrid-attention), basado en Qwen3.8-27B; incluye módulo visual (mmproj) y MTP |
| Parámetros totales | 27.320.697.856 (≈27,3 B) |
| Parámetros activos | no disponible (no se indica que sea MoE) |
| Longitud de contexto | 1.048.576 tokens en la configuración de ejemplo (con `--rope-scaling yarn`, `--rope-scale 4`, `--yarn-orig-ctx 262144`); contexto nativo del base no disponible |
| Tipos de cuantización | BF16, Q8_0_L, Q6_K_L, Q5_K_L, Q4_K_L, Q3_K_L, Q2_K_L, UD-IQ1_S a BF16 (unsloth), ternary/2-bit (PrismML), GSQ-RCO, IQ2-mix; pesos de ablación forzados a Q8_0 o BF16 según variante |
| Idiomas soportados | no disponible |
| Licencia | apache-2.0 |
| Formato de pesos | GGUF (con mmproj separado para visión); también referenciado como transformers |

## Arquitectura y entrenamiento

El modelo se construye sobre Qwen3.8-27B, un transformer multimodal de tipo image-text-to-text con atención híbrida y un módulo de proyección visual (mmproj). La model card menciona explícitamente componentes `ssm_out` y `attn_output` entre los pesos objeto de ablación, lo que sugiere una arquitectura que combina capas de atención con capas de tipo state-space (híbrida). No se detallan en la información disponible el número de tokens de entrenamiento, la composición del dataset ni si hubo RLHF o DPO en el modelo base.

La innovación principal de esta distribución es el proceso de abliteration: se calcula una dirección de rechazo en el espacio de activaciones y se proyectan fuera los pesos correspondientes (`token_embd`, `output`, `ffn_down`, `ssm_out`, `attn_output`). En las variantes más recientes solo se ablacionan las capas 17-52 o 22-52 (indexación 0-based), dejando intactas las primeras 15 capas, el módulo MTP y el visual, con el objetivo de preservar rendimiento. Las variantes ternary emplean kernels de atención híbrida específicos del fork PrismML-Eng/llama.cpp y no funcionan en llama.cpp estándar. Adicionalmente se publica un parche (`patch-unsloth`) con 27 pesos nuevos para aplicar la ablación sobre las cuantizaciones de unsloth sin duplicar almacenamiento.

## Capacidades

- Generación de texto conversacional multi-turno.
- Procesamiento de imagen y texto (pipeline image-text-to-text, con mmproj).
- Razonamiento y respuesta a instrucciones heredados del modelo base Qwen3.8-27B.
- Comportamiento sin rechazos (uncensored) gracias a la abliteration: no aplica las negativas del modelo alineado original.
- Soporte de contexto largo mediante RoPE scaling YaRN (hasta 1.048.576 tokens en la configuración documentada).
- Compatibilidad con endpoints (`endpoints_compatible`) y con el ecosistema llama.cpp (`--jinja`, plantillas de chat).
- Ejecución on-device en CUDA y Metal según los tags del repositorio.
- Capacidades de tool calling y agentes: no disponible en la información proporcionada (no se documentan explícitamente).
- Modo thinking con etiquetas think: no disponible en la información proporcionada.

## Casos de uso

- Investigación sobre alineación y rechazos: el modelo permite estudiar empíricamente cómo la abliteration afecta a la distribución de respuestas y a las métricas de seguridad, comparando variantes con distinto número de capas ablacionadas (17-52 frente a 22-52).
- Despliegue local en estaciones de trabajo con dos GPU: la configuración BF16 documentada funciona en 2× RTX 6000 Pro con llama-server, lo que sirve para prototipos de inferencia multimodal de 27 B en contexto de 1 M tokens.
- Evaluación de cuantizaciones extremas: las variantes ternary/2-bit y IQ1_S permiten medir la degradación de calidad en regímenes de muy baja precisión y validar kernels experimentales (fork PrismML de llama.cpp).
- Generación de contenido creativo sin restricciones de rechazo: escritura de ficción, guiones o material que el modelo alineado rechazaría, con la advertencia de revisión humana obligatoria.
- Procesamiento de documentos largos con imagen: al ser image-text-to-text con contexto extendido, puede usarse para extraer información de PDF escaneados o capturas en pipelines locales.
- Pruebas de robustez y red teaming: útil como modelo "sin filtros" de referencia para comparar la eficacia de clasificadores de seguridad y guardrails en producción.
- Validación de parches de cuantización: el parche `patch-unsloth` permite a desarrolladores aplicar la ablación sobre cuantizaciones existentes sin descargar variantes completas, útil en pipelines de empaquetado de modelos.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la información disponible.

## Requisitos de hardware

- VRAM estimada para BF16: ≈54,6 GB solo de pesos (27,3 B × 2 bytes), más caché KV; la model card valida 2× RTX 6000 Pro (48 GB cada una) con `-ngl 99` y contexto de 1.048.576 tokens.
- VRAM estimada para Q8_0_L: ≈27-29 GB; viable en una GPU de 32-48 GB (A100 40 GB, RTX 6000 Ada, L40S).
- VRAM estimada para Q4_K_L: ≈15-17 GB; cabe en RTX 4090 (24 GB) y RTX 3090.
- VRAM estimada para Q2_K_L / ternary / IQ1_S: ≈7-10 GB; viable en GPU consumer de 12-16 GB y, con descarga a CPU, en equipos de 16 GB de RAM.
- GPU recomendadas: 2× RTX 6000 Pro (BF16, configuración validada), A100/H100 para serving, RTX 4090/3090 para cuantizaciones 4-8 bits.
- Despliegue: llama.cpp (`llama-server`) para todas las variantes GGUF; las variantes ternary requieren el fork PrismML-Eng/llama.cpp. vLLM, TGI y Ollama no están documentados para estas variantes en la información disponible.
- Latencia y throughput: no disponibles.

## Comparativa con modelos similares

| Modelo | Parámetros | Contexto | Licencia | Formato | Notas |
|---|---|---|---|---|---|
| Huihui-Qwen3.8-27B-abliterated-GGUF (este) | 27,3 B | hasta 1.048.576 (YaRN) | apache-2.0 | GGUF | Sin rechazos, ablación parcial, multimodal |
| Qwen/Qwen3.8-27B (base) | 27,3 B | no disponible | apache-2.0 | safetensors/GGUF | Alineado, con rechazos, referencia de calidad |
| huihui-ai/Huihui-Qwen3.8-27B-abliterated-GGUF (original) | 27,3 B | no disponible | apache-2.0 | GGUF | Fuente de esta réplica; misma técnica |
| unsloth/Qwen3.8-27B-GGUF | 27,3 B | no disponible | apache-2.0 | GGUF (UD) | Cuantizaciones dinámicas de referencia, sin ablación |

## Limitaciones y advertencias

- La abliteration es un proceso tosco y de prueba de concepto: elimina rechazos pero puede degradar capacidades, coherencia y seguridad del modelo base.
- Varias variantes solo ablacionan las capas 17-52 o 22-52; el comportamiento es heterogéneo entre variantes y no está validado con benchmarks.
- Riesgo elevado de generar contenido dañino, sesgado o inexacto; no apto para producción sin guardrails externos y revisión humana.
- Riesgo de alucinación incrementado respecto al modelo alineado, especialmente en cuantizaciones de 2 bits y en las variantes ternary.
- Las cuantizaciones no son estándar: los pesos de ablación se fuerzan a Q8_0 o BF16, por lo que Q2_K_L puede ocupar más que Q3_K o Q4_K, y los tamaños no coinciden con los GGUF convencionales.
- Las variantes ternary no funcionan en llama.cpp estándar; requieren el fork PrismML-Eng/llama.cpp.
- El contexto de 1 M tokens depende de parámetros manuales de YaRN (`--rope-scale 4`, `--yarn-orig-ctx 262144`) y del override de `qwen2.context_length`; no es el contexto nativo garantizado.
- Idiomas soportados no documentados; el comportamiento multilingüe no está verificado en esta distribución.
- Licencia apache-2.0 permite uso comercial, pero la responsabilidad legal y ética del contenido generado sin filtros recae en el desplegador.
- Repositorio de 865,3 GB con múltiples variantes y parches; conviene descargar solo los ficheros necesarios.
- Sin descargas ni likes registrados: ausencia de validación comunitaria.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/heyhayden/Huihui-Qwen3.8-27B-abliterated-GGUF
- Modelo base: https://huggingface.co/Qwen/Qwen3.8-27B
- Repositorio original de huihui-ai: https://huggingface.co/huihui-ai/Huihui-Qwen3.8-27B-abliterated-GGUF
- Técnica de abliteration (remove-refusals-with-transformers): https://github.com/Sumandora/remove-refusals-with-transformers
- Cuantizaciones unsloth: https://huggingface.co/unsloth/Qwen3.8-27B-GGUF
- Parche unsloth: https://huggingface.co/huihui-ai/Huihui-Qwen3.8-27B-abliterated-GGUF/tree/main/patch-unsloth
- Variante ternary (PrismML): https://huggingface.co/prism-ml/Ternary-Bonsai-2-27B-gguf
- Fork de llama.cpp con kernels ternary: https://github.com/PrismML-Eng/llama.cpp
- GSQ-RCO (ISTA-DASLab): https://huggingface.co/ISTA-DASLab/Qwen3.8-27B-GSQ-RCO-GGUF
- Underdog-Saluki (ConwayResearch): https://huggingface.co/ConwayResearch/Underdog-Saluki-27B-1.0
- Swift-1.5 (ukisai): https://huggingface.co/ukisai/Swift-1.5-Qwen3.8-27B-GSQ-RCO-GGUF
