# Dysclexic/Huihui-Qwen3.8-27B-abliterated-GGUF

## Resumen

Huihui-Qwen3.8-27B-abliterated-GGUF es una versión "abliterated" (sin rechazos) del modelo Qwen/Qwen3.8-27B de Alibaba, publicada por el usuario Dysclexic (derivada del trabajo original de huihui-ai). La abliteración es una técnica de intervención sobre los pesos que elimina la dirección de activación asociada a las respuestas de rechazo, de modo que el modelo deja de negarse a responder peticiones que el modelo base rechazaría. El resultado es un modelo de 27.320.697.856 parámetros (~27,3 mil millones) con licencia Apache 2.0, distribuido exclusivamente en formato GGUF para inferencia con llama.cpp.

El repositorio es fundamentalmente una colección de cuantizaciones GGUF derivadas de múltiples linajes: la versión estándar abliterada, parches para las cuantizaciones de unsloth (UD, UD-DW), variantes GSQ-RCO de ISTA-DASLab, la serie Ternary (basada en prism-ml/Ternary-Bonsai-2-27B), y las series Swift y Underdog-Saluki. Incluye además un parche de 27 pesos que permite aplicar la abliteración sobre las cuantizaciones de unsloth sin necesidad de descargar pesos completos. El tag `image-text-to-text` y la presencia de un fichero `mmproj` indican que el modelo conserva capacidad multimodal de entrada de imagen, aunque la model card no detalla la arquitectura de visión.

La relevancia de esta ficha es doble: por un lado, documenta un modelo sin censura para investigación sobre alineación y seguridad; por otro, el repositorio es un caso de estudio de ingeniería de cuantización (conversión selectiva de tensores a Q8_0/BF16 en las capas abliteradas, kernels ternarios propios y contextos de hasta 1.048.576 tokens con YaRN). El tamaño del repo, 865,3 GB, refleja la acumulación de todas las variantes.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer híbrido (attention + SSM, según tensores `ssm_out` en la model card); multimodal image-text-to-text |
| Parametros totales | 27.320.697.856 (~27,3 B) |
| Parametros activos | no disponible (no se indica que sea MoE) |
| Longitud de contexto | hasta 1.048.576 tokens con YaRN (`--rope-scale 4`, `--yarn-orig-ctx 262144`); contexto nativo no disponible |
| Tipos de cuantizacion | BF16, Q8_0, Q8_0_L, Q6_K, Q6_K_L, Q5_K, Q5_K_L, Q4_K, Q4_K_L, Q3_K, Q3_K_L, Q2_K, Q2_K_L, UD-IQ1_S y superiores (linaje unsloth), GSQ-RCO, Ternary (PTQ1/Q2_K/Q3_K), Swift, Underdog-Saluki |
| Idiomas soportados | no disponible |
| Licencia | Apache 2.0 |
| Formato de pesos | GGUF (con fichero `mmproj` separado para visión); el modelo base original en safetensors |

## Arquitectura y entrenamiento

El modelo base es Qwen3.8-27B, un transformer de ~27,3 B parámetros. La model card menciona explícitamente tensores `ssm_out`, lo que apunta a una arquitectura híbrida que combina atención con capas de espacio de estados (SSM), y el tag `hybrid-attention` lo confirma. El pipeline es `image-text-to-text`, con un proyector multimodal (`mmproj`) que se carga por separado en llama.cpp. No se dispone de datos sobre el número de tokens de entrenamiento, la composición del dataset ni si hubo RLHF o DPO; esa información corresponde al modelo base Qwen3.8-27B y no se reproduce en esta model card.

La innovación principal es la abliteración: se calcula la dirección de rechazo a partir de las diferencias de activación entre prompts dañinos y benignos y se proyecta fuera de los pesos. En este repositorio la intervención se aplica de forma parcial: en la serie UD solo se ablacionan las capas 17 a 52 (índice 0-based), y en las series GSQ-RCO, Ternary, Swift y Underdog-Saluki solo las capas 22 a 52, dejando intactas las primeras capas y el módulo MTP y la torre visual. La cuantización es no estándar: los tensores objetivo de la abliteración (`token_embd`, `output`, `ffn_down`, `ssm_out`, `attn_output`) se convierten a Q8_0 (sufijo `_L`) o BF16 en Q8_0_L para preservar la calidad de la respuesta, lo que puede hacer que Q2_K_L pese más que Q3_K o Q4_K. La serie Ternary requiere los kernels de atención híbrida ternaria del fork PrismML-Eng/llama.cpp; llama.cpp estándar no ejecuta esos ficheros.

## Capacidades

- Generación de texto conversacional multi-turno, con modo conversacional (`conversational`) y plantilla Jinja (`--jinja`).
- Entrada de imagen (image-text-to-text) mediante el proyector `mmproj` en llama.cpp.
- Razonamiento multi-paso y contexto muy largo: hasta 1.048.576 tokens con escalado YaRN.
- Respuestas sin rechazo por diseño (abliterated/uncensored): no aplica las políticas de rechazo del modelo base.
- Soporte de tool calling y function calling: no confirmado explícitamente en la model card; disponible en el modelo base Qwen3.8-27B, pero no verificado tras la abliteración.
- Capacidades multilingües: no disponibles en la información proporcionada.
- Capacidad de "thinking mode" con etiquetas think: no confirmada en esta model card.
- Ejecución en dispositivo (on-device) gracias a las variantes de 2 bits y ternarias, con soporte CUDA y Metal.

## Casos de uso

- Investigación sobre alineación y seguridad: comparar las respuestas del modelo base y de la versión abliterada ante el mismo conjunto de prompts permite medir qué comportamientos dependen de la dirección de rechazo y cuantificar el coste en capacidades de la intervención.
- Despliegue local con contexto masivo: con los parámetros de llama.cpp documentados (contexto de 1.048.576 tokens, `-fa on`, caché K/V en BF16) se puede procesar documentación técnica extensa o bases de código completas en una sola ventana, en un servidor con 2× RTX 6000 Pro.
- Procesamiento de documentos con imagen: el pipeline image-text-to-text y el `mmproj` permiten extraer y razonar sobre texto en capturas, diagramas o páginas escaneadas sin un pipeline OCR separado.
- Generación creativa sin filtros: escritura de ficción, guiones o contenido con temáticas sensibles donde los rechazos del modelo base interrumpirían el flujo; requiere revisión humana por la ausencia de salvaguardas.
- Evaluación de cuantizaciones: el repositorio ofrece la misma intervención en múltiples esquemas (Q2_K_L a BF16, ternario, GSQ-RCO), lo que permite estudiar la degradación de calidad por bits y comparar kernels en hardware consumer.
- Prototipado on-device: las variantes de 2 bits y ternarias están pensadas para ejecutarse en hardware limitado con CUDA o Metal, útil para demos de asistente local sin conexión.
- Análisis de datos sensibles en local: al ejecutarse con llama.cpp en hardware propio, permite procesar información confidencial sin enviarla a una API externa.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la información disponible. La model card no incluye métricas de MMLU, HumanEval, GSM8K ni comparaciones cuantitativas con el modelo base; solo advierte de que la abliteración parcial "ayuda a retener más rendimiento del modelo original", sin cifras.

## Requisitos de hardware

- VRAM estimada: el BF16 de 27,3 B requiere aproximadamente 55 GB de pesos más caché K/V; con contexto de 1M y caché BF16 la huella crece de forma significativa. Las variantes Q4_K rondan los 15-17 GB, Q2_K_L puede superar a Q3_K por la conversión selectiva a Q8_0, y las ternarias de 2 bits son las más ligeras.
- GPU recomendadas: la model card valida BF16 con contexto de 1M en 2× RTX 6000 Pro. Para cuantizaciones de 4 bits es razonable una RTX 4090 (24 GB) o A100/H100 para mayor throughput; no se proporcionan cifras de latencia.
- GPU consumer: sí, en principio las variantes Q4_K y menores caben en GPUs de 24 GB; las de 2 bits y ternarias apuntan a hardware aún más limitado, aunque no se especifican modelos concretos.
- Opciones de despliegue: llama.cpp (`llama-server`) con `--jinja`, `-fa on`, `--rope-scaling yarn`; el fork PrismML-Eng/llama.cpp es obligatorio para la serie Ternary. El tag `endpoints_compatible` sugiere compatibilidad con endpoints tipo OpenAI. No se mencionan vLLM, TGI ni Ollama.
- Latencia y throughput: no disponibles.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Licencia | Formato | Notas |
|---|---|---|---|---|---|
| Huihui-Qwen3.8-27B-abliterated (este) | ~27,3 B | hasta 1.048.576 con YaRN | Apache 2.0 | GGUF | Sin rechazos, multimodal, múltiples linajes de cuantización |
| Qwen/Qwen3.8-27B (base) | ~27,3 B | no disponible | Apache 2.0 | safetensors | Modelo original con alineación y rechazos; referencia de calidad |
| unsloth/Qwen3.8-27B-GGUF | ~27,3 B | no disponible | Apache 2.0 | GGUF (UD-IQ1_S a BF16) | Cuantizaciones dinámicas del base, sin abliterar; compatible con el parche de este repo |
| prism-ml/Ternary-Bonsai-2-27B-gguf | ~27 B | no disponible | no disponible | GGUF ternario | Requiere kernels propios; origen de la serie Ternary |

No se dispone de datos de rendimiento comparado entre estas variantes en la información proporcionada.

## Limitaciones y advertencias

- La abliteración elimina los rechazos por diseño: el modelo puede generar contenido dañino, ilegal o inseguro sin salvaguardas. No es apto para producción orientada al público sin filtros externos.
- La intervención es parcial (capas 17-52 o 22-52 según la serie) y la model card la describe como "prueba de concepto cruda"; la calidad puede degradarse respecto al base, especialmente en razonamiento y en las cuantizaciones más agresivas.
- La cuantización no es estándar: los tensores abliterados se convierten a Q8_0/BF16, por lo que los tamaños de fichero no siguen el orden habitual y Q2_K_L puede pesar más que Q3_K.
- La serie Ternary solo funciona con el fork PrismML-Eng/llama.cpp; llama.cpp estándar fallará al cargar esos ficheros.
- Riesgo de alucinación: no cuantificado en la model card; la abliteración puede aumentar la confianza del modelo en respuestas sin fundamento.
- Idiomas soportados no documentados; no se puede garantizar el comportamiento multilingüe tras la intervención.
- Tool calling y modo thinking no confirmados tras la abliteración.
- El repo ocupa 865,3 GB; conviene descargar solo la variante necesaria.
- Licencia Apache 2.0 permite uso comercial, pero la responsabilidad legal y ética del contenido generado recae en el usuario.

## Enlaces

- Repositorio Hugging Face: https://huggingface.co/Dysclexic/Huihui-Qwen3.8-27B-abliterated-GGUF
- Modelo base: https://huggingface.co/Qwen/Qwen3.8-27B
- Repositorio original de huihui-ai: https://huggingface.co/huihui-ai/Huihui-Qwen3.8-27B-abliterated-GGUF
- Técnica de abliteración (remove-refusals-with-transformers): https://github.com/Sumandora/remove-refusals-with-transformers
- Cuantizaciones unsloth: https://huggingface.co/unsloth/Qwen3.8-27B-GGUF
- GSQ-RCO (ISTA-DASLab): https://huggingface.co/ISTA-DASLab/Qwen3.8-27B-GSQ-RCO-GGUF
- Ternary Bonsai (prism-ml): https://huggingface.co/prism-ml/Ternary-Bonsai-2-27B-gguf
- Fork de llama.cpp con kernels ternarios: https://github.com/PrismML-Eng/llama.cpp
- Swift-1.5 (ukisai): https://huggingface.co/ukisai/Swift-1.5-Qwen3.8-27B-GSQ-RCO-GGUF
- Underdog-Saluki (ConwayResearch): https://huggingface.co/ConwayResearch/Underdog-Saluki-27B-1.0
