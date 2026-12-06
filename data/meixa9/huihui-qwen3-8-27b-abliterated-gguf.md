# meixa9/Huihui-Qwen3.8-27B-abliterated-GGUF

## Resumen

Huihui-Qwen3.8-27B-abliterated-GGUF es una versión "abliterated" (sin rechazos) del modelo Qwen/Qwen3.8-27B, publicada por el usuario meixa9 a partir del trabajo original de huihui-ai. La abliteración es una técnica que elimina la dirección de activación asociada a las negativas del modelo, de modo que el modelo deja de rechazar peticiones que el original declinaría. El repositorio incluye pesos en formato GGUF listos para llama.cpp, con soporte multimodal (image-text-to-text) y decodificación especulativa (MTP).

El modelo base Qwen3.8-27B tiene 27.320.697.856 parámetros (unos 27,3 mil millones) y emplea una arquitectura híbrida con atención híbrida (hybrid-attention) y componentes SSM, según los nombres de tensores que aparecen en la model card (ssm_out). El repositorio ocupa 865,3 GB e incluye múltiples series de cuantización: BF16, Q2_K_L a Q6_K_L, Q8_0_L, variantes UD (Unsloth Dynamic), GSQ-RCO, Ternary (Bonsai), Swift y Underdog-Saluki.

La relevancia de esta ficha radica en que documenta un caso de cuantización extrema (2-bit, ternaria) combinada con abliteración parcial por capas, con kernels personalizados que no funcionan en llama.cpp estándar. Es un artefacto experimental más que un modelo de producción, y su licencia Apache 2.0 permite uso comercial, aunque las salvaguardas del modelo original han sido eliminadas.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer híbrido con atención híbrida y componentes SSM; incluye MTP (multi-token prediction) y torre visual (image-text-to-text) |
| Parametros totales | 27.320.697.856 (27,3 B) |
| Parametros activos | no disponible (no se indica que sea MoE) |
| Longitud de contexto | 262.144 tokens nativos; hasta 1.048.576 con RoPE scaling yarn (configuración de ejemplo de la model card) |
| Tipos de cuantizacion | BF16, Q8_0_L, Q6_K_L, Q5_K_L, Q4_K_L, Q3_K_L, Q2_K_L, UD (Unsloth Dynamic, desde UD-IQ1_S hasta BF16), GSQ-RCO, Ternary (2-bit/PTQ1 convertido a Q2_K/Q3_K), Swift, Underdog-Saluki |
| Idiomas soportados | no disponible |
| Licencia | apache-2.0 |
| Formato de pesos | GGUF (safetensors para el modelo base; el repo incluye GGUF y parches) |

## Arquitectura y entrenamiento

El modelo base Qwen3.8-27B emplea una arquitectura híbrida que combina atención con componentes de espacio de estados (SSM), a juzgar por los nombres de tensores citados en la model card (ssm_out, attn_output, ffn_down). Incluye una torre visual para entrada image-text-to-text y un módulo MTP (multi-token prediction) que la model card indica que no ha sido modificado por la abliteración. El contexto nativo es de 262.144 tokens, ampliable a 1.048.576 mediante RoPE scaling yarn con rope-scale 4.

Sobre el entrenamiento del modelo base no se proporciona información en la documentación disponible (número de tokens, composición del dataset, RLHF/DPO). La innovación técnica de este repositorio es la abliteración: se eliminan las direcciones de activación asociadas a rechazos mediante la técnica de remove-refusals-with-transformers, sin usar TransformerLens. En las primeras versiones se retuvieron las 15 primeras capas sin abliterar; en actualizaciones posteriores se abliteran solo las capas 17 a 52 o 22 a 52 (indexación 0-based), dejando el resto intacto para preservar rendimiento. Además, los pesos objetivo de abliteración (token_embd, output, ffn_down, ssm_out, attn_output) se convierten a Q8_0 o BF16 en las cuantizaciones bajas (denominadas K_L y Q8_0_L) para mejorar la calidad de respuesta, lo que rompe la relación habitual entre tamaño y nivel de cuantización.

## Capacidades

- Generación de texto conversacional multi-turno, con soporte de plantilla Jinja (--jinja en llama-server).
- Entrada multimodal image-text-to-text mediante el proyector mmproj (mmproj-model-bf16.gguf).
- Razonamiento multi-paso y decodificación especulativa gracias al módulo MTP del modelo base.
- Contexto largo: hasta 262.144 tokens nativos y 1.048.576 con yarn, adecuado para documentos extensos.
- Capacidades multilingües: no disponibles en la información proporcionada.
- Tool calling / function calling: no confirmado en la documentación disponible.
- Modo "uncensored": el modelo no aplica rechazos por alineación de seguridad, lo que permite generar contenido que el original declinaría.
- Compatible con endpoints (tag endpoints_compatible) y con llama.cpp, CUDA y Metal.

## Casos de uso

- Investigación sobre alineación y seguridad: el modelo sirve para estudiar cómo la abliteración afecta a las respuestas y qué capacidades se preservan al eliminar la dirección de rechazo, comparando capas abliteradas frente a no abliteradas.
- Evaluación de cuantización extrema: las variantes Ternary (2-bit) y UD-IQ1_S permiten medir la degradación de calidad en regímenes de muy baja precisión, con kernels personalizados del fork PrismML-eng/llama.cpp.
- Procesamiento de documentos largos en local: con 262.144 tokens de contexto nativo y hasta 1.048.576 con yarn, se puede resumir o extraer información de corpus extensos en una sola pasada.
- Análisis de imágenes con texto: la torre visual y el proyector mmproj permiten describir, transcribir o razonar sobre imágenes en un pipeline local con llama-server.
- Generación creativa sin restricciones de contenido: para guionización, ficción o divulgación donde el modelo original rechazaría ciertos temas, con la advertencia de que no hay filtros de seguridad.
- Despliegue en hardware de consumo: las variantes Q2_K_L y UD-IQ1_S reducen el peso para ejecutarse en GPU con poca VRAM o en CPU, aunque con pérdida de calidad y necesidad de verificar compatibilidad de kernels.
- Pruebas de robustez y red-teaming: al carecer de rechazos, es útil como generador adversario para evaluar clasificadores de contenido y sistemas de moderación.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la información disponible.

## Requisitos de hardware

- VRAM estimada: BF16 requiere aproximadamente 54,6 GB solo para pesos (27,3 B × 2 bytes), más caché KV y proyector visual; la model card propone 2× RTX 6000 Pro para BF16 con contexto de 1M. Las variantes Q2_K_L y UD-IQ1_S reducen el peso a una fracción, pero el tamaño exacto no se detalla.
- GPU recomendadas: 2× RTX 6000 Pro para BF16 con contexto completo; A100 80 GB o H100 para despliegues de mayor throughput; RTX 4090 (24 GB) solo viable con cuantizaciones muy bajas (Q2_K_L, UD-IQ1_S) y contexto reducido.
- Cabe en GPU de consumo: sí, con cuantizaciones de 2-4 bits, asumiendo pérdida de calidad y posible incompatibilidad de kernels.
- Opciones de despliegue: llama.cpp / llama-server (con --jinja, -fa on, --rope-scaling yarn); el fork PrismML-eng/llama.cpp es obligatorio para las variantes Ternary; no se confirma soporte en vLLM, TGI u Ollama.
- Latencia y throughput: no disponibles en la información proporcionada.

## Comparativa con modelos similares

| Modelo | Parámetros | Contexto | Licencia | Disponibilidad | Notas |
|---|---|---|---|---|---|
| Huihui-Qwen3.8-27B-abliterated-GGUF | 27,3 B | 262.144 (1.048.576 con yarn) | Apache 2.0 | GGUF en HF | Sin rechazos, multimodal, múltiples cuantizaciones |
| Qwen/Qwen3.8-27B (base) | 27,3 B | 262.144 | Apache 2.0 | HF (safetensors) | Con alineación de seguridad, sin abliterar |
| huihui-ai/Huihui-Qwen3.8-27B-abliterated | 27,3 B | 262.144 | Apache 2.0 | HF | Versión abliterada original de la que deriva este repo |
| unsloth/Qwen3.8-27B-GGUF | 27,3 B | 262.144 | Apache 2.0 | GGUF en HF | Cuantizaciones UD estándar, sin abliterar |

## Limitaciones y advertencias

- La abliteración elimina los rechazos de seguridad: el modelo puede generar contenido dañino, ilegal o sesgado sin filtro, lo que lo hace inadecuado para aplicaciones de cara al público sin moderación externa.
- Es una implementación "cruda, proof-of-concept" según la propia model card; la calidad puede degradarse respecto al modelo base, especialmente en cuantizaciones bajas.
- Las variantes Ternary requieren el fork PrismML-eng/llama.cpp; llama.cpp estándar no ejecutará esos archivos.
- La abliteración parcial por capas (solo capas 17-52 o 22-52) deja parte del comportamiento original intacto, por lo que los resultados pueden ser inconsistentes entre series.
- Riesgo de alucinación: no se han publicado evaluaciones de fidelidad; el contexto largo con yarn puede degradar la precisión en posiciones lejanas.
- Idiomas soportados no documentados: no hay garantía de calidad multilingüe.
- El repositorio ocupa 865,3 GB, lo que exige almacenamiento considerable si se descargan varias series.
- Licencia Apache 2.0 permite uso comercial, pero el autor no ofrece garantías y la responsabilidad del contenido generado recae en el usuario.
- Sin descargas ni likes en el momento de la consulta: no hay evidencia de validación por la comunidad.

## Enlaces

- Repositorio Hugging Face: https://huggingface.co/meixa9/Huihui-Qwen3.8-27B-abliterated-GGUF
- Modelo base: https://huggingface.co/Qwen/Qwen3.8-27B
- Repo original de huihui-ai: https://huggingface.co/huihui-ai/Huihui-Qwen3.8-27B-abliterated-GGUF
- Técnica de abliteración: https://github.com/Sumandora/remove-refusals-with-transformers
- Cuantizaciones Unsloth: https://huggingface.co/unsloth/Qwen3.8-27B-GGUF
- Fork llama.cpp con kernels ternarios: https://github.com/PrismML-Eng/llama.cpp
- Variante Ternary Bonsai: https://huggingface.co/prism-ml/Ternary-Bonsai-2-27B-gguf
- Variante GSQ-RCO: https://huggingface.co/ISTA-DASLab/Qwen3.8-27B-GSQ-RCO-GGUF
- Variante Swift: https://huggingface.co/ukisai/Swift-1.5-Qwen3.8-27B-GSQ-RCO-GGUF
- Variante Underdog-Saluki: https://huggingface.co/ConwayResearch/Underdog-Saluki-27B-1.0
