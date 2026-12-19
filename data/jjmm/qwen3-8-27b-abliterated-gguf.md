# jjmm/Qwen3.8-27B-abliterated-GGUF

## Resumen

Qwen3.8-27B-abliterated-GGUF es una versión "abliterated" (sin mecanismos de rechazo) del modelo multimodal Qwen/Qwen3.8-27B, publicada por el usuario jjmm a partir del trabajo original de huihui-ai. La técnica de abliteration elimina direcciones de activación asociadas a los rechazos del modelo base, de modo que el modelo responde a solicitudes que el modelo original declinaría. El repositorio incluye pesos en formato GGUF, cuantizaciones de 2 bits y ternarias, y variantes derivadas de otros repositorios de la comunidad (unsloth, PrismML, ISTA-DASLab, ConwayResearch, ukisai).

El modelo base tiene 27.320.697.856 parámetros (aproximadamente 27,3 mil millones) y soporta entrada de imagen y texto (pipeline image-text-to-text). La model card documenta una ventana de contexto configurable de hasta 1.048.576 tokens mediante RoPE scaling tipo YaRN, con una ventana original de 262.144 tokens, y menciona atención híbrida, kernels ternarios y soporte para despliegue en GPU de consumo mediante llama.cpp.

Su relevancia actual radica en que combina tres tendencias: modelos multimodales de escala media, cuantizaciones agresivas (2 bits y ternarias) para inferencia en dispositivo, y ajustes de alineación no restrictivos. Es un artefacto de investigación y experimentación más que un modelo de producción listo para usar.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer con atención híbrida (hybrid-attention); detalles internos no disponibles |
| Parametros totales | 27.320.697.856 (aprox. 27,3 B) |
| Parametros activos | no disponible (no se indica que sea MoE) |
| Longitud de contexto | 262.144 tokens nativos; hasta 1.048.576 con RoPE scaling YaRN (rope-scale 4) |
| Tipos de cuantizacion | BF16, Q8_0, Q8_0_L, Q6_K, Q5_K, Q4_K, Q3_K, Q2_K, Q2_K_L, UD-IQ1_S, cuantizaciones ternarias (PTQ1 convertidas a Q2_K/Q3_K) |
| Idiomas soportados | no disponible |
| Licencia | apache-2.0 |
| Formato de pesos | GGUF (con archivo mmproj separado para el proyector visual) |

## Arquitectura y entrenamiento

El modelo base es Qwen/Qwen3.8-27B, un transformer multimodal de aproximadamente 27,3 mil millones de parámetros con atención híbrida y soporte de entrada imagen-texto. La model card menciona componentes MTP (multi-token prediction) y un módulo visual que, según el autor, no han sido modificados durante la abliteration. No se dispone de datos sobre el número de tokens de entrenamiento, la composición del dataset ni si se aplicaron RLHF o DPO en el modelo original.

La modificación principal es la abliteration: una implementación "cruda, prueba de concepto" basada en remove-refusals-with-transformers que elimina direcciones de rechazo sin usar TransformerLens. En las variantes más recientes solo se ablacionan las capas 17-52 o 22-52 (indexación 0-based), dejando las primeras capas intactas para preservar rendimiento. Además, los pesos objetivo de la ablación (token_embd, output, ffn_down, ssm_out, attn_output) se convierten a Q8_0 o BF16 en las cuantizaciones bajas, lo que produce archivos no estándar (sufijo _L) y tamaños atípicos: Q2_K_L puede ser mayor que Q3_K o Q4_K. Las variantes ternarias requieren el fork PrismML-Eng/llama.cpp, ya que llama.cpp estándar no ejecuta esos archivos.

## Capacidades

- Generación de texto y razonamiento conversacional multi-turno.
- Comprensión de imágenes (image-text-to-text) mediante el proyector mmproj.
- Ventana de contexto muy larga: 262.144 tokens nativos y hasta 1.048.576 con YaRN.
- Respuestas sin rechazos por alineación (abliterated/uncensored), incluyendo solicitudes que el modelo base rechazaría.
- Soporte de plantillas de chat mediante `--jinja` en llama-server.
- Capacidades multilingües: no disponibles en la información proporcionada.
- Tool calling y function calling: no documentado en la información disponible.
- Modo de razonamiento con etiquetas think: no confirmado en la información disponible.

## Casos de uso

- Investigación sobre alineación y seguridad: comparar las respuestas del modelo abliterated frente al Qwen3.8-27B original permite estudiar qué comportamientos dependen de las direcciones de rechazo y cómo afecta la ablación parcial por capas al rendimiento general.
- Análisis de documentos largos con imágenes: con 262.144 tokens nativos y hasta 1M con YaRN, el modelo puede procesar informes extensos, expedientes o libros completos junto con figuras y tablas en una sola pasada.
- Inferencia en dispositivo con cuantizaciones extremas: las variantes UD-IQ1_S, Q2_K y ternarias permiten ejecutar un modelo de 27B en equipos con VRAM limitada, útil para prototipos locales y entornos sin conexión.
- Evaluación de cuantizaciones: el repositorio reúne múltiples esquemas (unsloth UD, GSQ-RCO, ternario, patch-unsloth) que permiten medir el impacto de cada método en calidad y tamaño de archivo.
- Generación de código y texto sin filtros en entornos de investigación: útil para estudiar sesgos y comportamientos del modelo cuando se eliminan las capas de rechazo, siempre con supervisión humana.
- Pruebas de robustez de pipelines de seguridad: integrar el modelo como caso adversario para validar clasificadores de contenido y guardarraíles en sistemas de moderación.
- Despliegue experimental con llama-server: la configuración documentada (2× RTX 6000 Pro, BF16, contexto de 1M, flash attention, KV cache en BF16) sirve como referencia para reproducir entornos de inferencia de contexto largo.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible.

## Requisitos de hardware

- VRAM estimada para inferencia en BF16: aproximadamente 55 GB de pesos (27,3 B × 2 bytes) más KV cache; la configuración de referencia usa 2× RTX 6000 Pro con flash attention y KV cache en BF16 para 1M de contexto.
- VRAM estimada en cuantizaciones bajas: Q8_0 ronda los 29 GB; Q4_K aproximadamente 15-16 GB; Q2_K en torno a 8-10 GB (estimaciones según tamaño de parámetros, no publicadas por el autor).
- GPU recomendadas: 2× RTX 6000 Pro (BF16 documentado); A100/H100 para BF16 con contexto largo; RTX 4090 (24 GB) viable con Q4_K o inferiores.
- GPU de consumo: sí, con cuantizaciones Q4_K, Q3_K, Q2_K o ternarias en tarjetas de 8-24 GB; las variantes ternarias requieren el fork PrismML-Eng/llama.cpp.
- Opciones de despliegue: llama.cpp/llama-server (documentado), Ollama y otros frontends compatibles con GGUF; vLLM y TGI no están documentados para estos archivos.
- Latencia y throughput: no disponibles; el autor no publica mediciones.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Multimodal | Licencia | Notas |
|---|---|---|---|---|---|
| Qwen3.8-27B-abliterated-GGUF (este) | 27,3 B | 262.144 (1M con YaRN) | Sí | Apache-2.0 | Abliterated; múltiples cuantizaciones GGUF |
| Qwen/Qwen3.8-27B (base) | 27,3 B | 262.144 | Sí | Apache-2.0 | Modelo original con alineación de seguridad intacta |
| huihui-ai/Huihui-Qwen3.8-27B-abliterated-GGUF | 27,3 B | 262.144 | Sí | Apache-2.0 | Fuente original de la abliteration; este repo deriva de él |
| Alternativas de ~27B abliterated de otras familias | no disponible | no disponible | no disponible | no disponible | No hay datos en la información proporcionada |

## Limitaciones y advertencias

- La abliteration es un método "crudo, prueba de concepto": puede degradar el rendimiento del modelo y aumentar la probabilidad de respuestas dañinas, sesgadas o incorrectas.
- Riesgo de alucinación: no se han publicado evaluaciones que cuantifiquen el efecto de la ablación sobre la fidelidad factual.
- Las variantes más recientes solo ablacionan las capas 17-52 o 22-52; el autor advierte de que pueden incluir un pequeño aviso de descargo y que son "solo pruebas/validación".
- Las cuantizaciones no son estándar: los archivos _L convierten pesos objetivo a Q8_0/BF16, por lo que Q2_K_L puede ocupar más que Q3_K o Q4_K; no deben asumirse tamaños convencionales.
- Las variantes ternarias no funcionan con llama.cpp estándar; requieren el fork PrismML-Eng/llama.cpp.
- La licencia Apache-2.0 permite uso comercial, pero el uso de un modelo sin alineación de rechazos conlleva responsabilidad legal y ética del operador; no hay garantías del autor.
- Idiomas soportados no documentados; no se puede asumir cobertura multilingüe sin verificación.
- El repositorio tiene 0 descargas y 0 likes en el momento de la consulta, y el autor no es el desarrollador original del modelo base; conviene verificar la integridad de los pesos antes de usarlos en producción.
- No hay benchmarks publicados que permitan comparar la calidad frente al modelo base ni frente a otras cuantizaciones.

## Enlaces

- Repositorio Hugging Face: https://huggingface.co/jjmm/Qwen3.8-27B-abliterated-GGUF
- Repositorio original de la abliteration: https://huggingface.co/huihui-ai/Huihui-Qwen3.8-27B-abliterated-GGUF
- Modelo base: https://huggingface.co/Qwen/Qwen3.8-27B
- Cuantizaciones unsloth: https://huggingface.co/unsloth/Qwen3.8-27B-GGUF
- Cuantizaciones ternarias: https://huggingface.co/prism-ml/Ternary-Bonsai-2-27B-gguf
- Fork de llama.cpp para kernels ternarios: https://github.com/PrismML-Eng/llama.cpp
- GSQ-RCO: https://huggingface.co/ISTA-DASLab/Qwen3.8-27B-GSQ-RCO-GGUF
- Underdog-Saluki: https://huggingface.co/ConwayResearch/Underdog-Saluki-27B-1.0
- Swift: https://huggingface.co/ukisai/Swift-1.5-Qwen3.8-27B-GSQ-RCO-GGUF
- Implementación de abliteration: https://github.com/Sumandora/remove-refusals-with-transformers
- Directorio patch-unsloth del repositorio: https://huggingface.co/huihui-ai/Huihui-Qwen3.8-27B-abliterated-GGUF/tree/main/patch-unsloth
