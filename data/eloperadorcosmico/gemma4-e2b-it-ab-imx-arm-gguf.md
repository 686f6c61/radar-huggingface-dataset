# eloperadorcosmico/Gemma4-E2B-IT-AB-IMX-ARM.gguf

## Resumen

Gemma4-E2B-IT-AB-IMX-ARM.gguf es una variante cuantizada y optimizada para inferencia en el borde (edge) del modelo google/gemma-4-E2B-it, publicada por eloperadorcosmico. Se distribuye en formato GGUF y está empaquetada específicamente para CPU ARM64 (Snapdragon, MediaTek, Apple Silicon), con calibración mediante matriz de importancia (imatrix) bilingüe español/inglés y cuantización dinámica híbrida Q8/Q4.

El modelo conserva el pipeline image-text-to-text del modelo base y añade capacidades multimodales (visión y OCR) mediante un proyector visual ligero incluido en el repositorio. Además, ha sido "abliterado": se han neutralizado las direcciones de rechazo excesivo mediante proyección de activaciones, reduciendo falsos positivos de negativa sin degradar el razonamiento según la model card.

Es relevante ahora porque permite ejecutar un modelo de 3.100 millones de parámetros con visión en dispositivos con memoria muy restringida, con variantes que van desde 2,73 GB hasta 1,92 GB (variante PR con vocabulario podado de 262.144 a 114.688 tokens), licencia Apache 2.0 y compatibilidad con llama.cpp.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | no disponible (modelo base Gemma 4 E2B; transformador multimodal con proyector visual) |
| Parametros totales | 3.099.751.971 (metadatos del Hub) |
| Parametros activos | no disponible (no se indica que sea MoE) |
| Longitud de contexto | no disponible (el ejemplo de uso emplea `-c 4096`) |
| Tipos de cuantizacion | Q8+Q4 dinámico con imatrix; variante PR nativa ARM64 (`Q4_0`, `Q8_0`, `BF16`, `F32`, 4.93 BPW, sin k-quants) |
| Idiomas soportados | es, en |
| Licencia | apache-2.0 |
| Formato de pesos | GGUF (safetensors/otro no disponible) |

## Arquitectura y entrenamiento

La ficha no proporciona detalles sobre la arquitectura interna del modelo base google/gemma-4-E2B-it, más allá de que se trata de un modelo multimodal de entrada imagen-texto con un proyector visual acompañante (`mmproj-gemma-4-E2B-ocr.gguf`, de 139 MB) optimizado para visión y OCR en dispositivos móviles. No se especifican número de tokens de entrenamiento, composición del dataset ni uso de RLHF o DPO.

Las innovaciones del paquete publicado son de cuantización y despliegue: calibración con matriz de importancia bilingüe (español/inglés); cuantización dinámica híbrida que mantiene las capas de atención (`attn_q`, `attn_k`, `attn_v`, `attn_output`) en `Q8_0` para evitar deriva semántica en contextos largos y comprime las capas feed-forward y embeddings en `Q4`; bloques de tensores alineados para ARM SIMD (NEON, dotprod, i8mm); y una variante PR con vocabulario podado a 114.688 tokens (de 262.144), cierre transitivo estricto sobre merges BPE y corte sincronizado de `token_embd.weight` y `per_layer_token_embd.weight`. También se aplica una abliteración mediante proyección de activaciones.

## Capacidades

- Generación de texto con formato de chat nativo (`--jinja`) y seguimiento de instrucciones heredado del modelo base instruct.
- Entrada de imágenes y texto (image-text-to-text) mediante el proyector visual `mmproj-gemma-4-E2B-ocr.gguf`.
- OCR y lectura de documentos visuales según la descripción del proyector.
- Conversación multi-turno (pipeline conversacional) en español e inglés.
- Razonamiento lógico y coherencia lingüística preservados tras la abliteración, según el autor.
- Tool calling y function calling: no disponible en la información proporcionada.
- Soporte de agentes y razonamiento multi-paso: no disponible.
- Capacidades de audio o modo thinking: no disponible.

## Casos de uso

- OCR en dispositivos móviles: ejecutar `llama-mtmd-cli` con el proyector visual y una imagen para extraer texto de documentos o carteles directamente en un teléfono ARM64 con unos 2–3 GB de RAM disponibles.
- Asistente conversacional local en español: aprovechar el formato de chat y el vocabulario podado (114.688 tokens, enfocado a es/en/código) para despliegues embebidos con latencia baja y sin conexión.
- Descripción de imágenes en el borde: procesar fotos en tiempo real en cámaras o apps de accesibilidad mediante la entrada multimodal.
- Análisis de capturas de pantalla: interpretar interfaces de usuario y menús en apps de escritorio o móviles para automatización visual.
- Prototipado rápido con llama.cpp en Raspberry Pi o placas ARM: usar la variante PR (1,92 GB) en sistemas con 4 GB de RAM.
- Evaluación de modelos sin filtros de rechazo: escenarios de investigación sobre seguridad y alineación que requieren un modelo menos restrictivo, con las salvedades éticas y legales pertinentes.
- Clasificación y resumen de documentos escaneados en pipelines offline: texto e imagen en un único modelo cuantizado con footprint mínimo.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible.

## Requisitos de hardware

- VRAM/RAM estimada para inferencia: ~2,73 GB para `gemma4-e2b-arm.gguf` y ~1,92 GB para `gemma4-e2b-arm-pr.gguf`; añadir ~139 MB para el proyector visual multimodal.
- GPU recomendadas: no disponible en la model card (los tags mencionan CUDA, pero el empaquetado descrito está orientado a CPU ARM64).
- Cabe en GPU de consumo: no hay datos explícitos; por tamaño, la variante PR de 1,92 GB es compatible con GPUs con 4 GB o más de VRAM en teoría, pero la ficha no lo confirma.
- Opciones de despliegue: llama.cpp/llama-cli (texto) y llama-mtmd-cli (multimodal), con `--jinja`; vocabulario nativo ARM64 con NEON/dotprod/i8mm.
- Latencia y throughput: no disponible.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Licencia | Formato | Notas |
|---|---|---|---|---|---|
| Gemma4-E2B-IT-AB-IMX-ARM (esta ficha) | 3.100M | no disponible | apache-2.0 | GGUF | Abliterado, imatrix es/en, ARM64, proyector visual OCR |
| google/gemma-4-E2B-it (base) | no disponible | no disponible | no disponible | no disponible | Modelo original sin abliteración ni cuantización ARM |
| Alternativas comparables | no disponible | no disponible | no disponible | no disponible | No se dispone de datos sobre modelos de la misma categoría en la información proporcionada |

## Limitaciones y advertencias

- La abliteración reduce los rechazos del modelo y, por tanto, aumenta la probabilidad de generar contenido sensible o potencialmente inapropiado; requiere revisión humana y filtros externos en producción.
- Riesgo de alucinación inherente a modelos de este tamaño, agravado por la cuantización a 4 bits en capas feed-forward y embeddings.
- La variante PR conserva solo español, inglés y código; otros idiomas del modelo base se degradan o desaparecen al podar el vocabulario.
- La longitud de contexto no está documentada; los ejemplos usan 4.096 tokens y la cuantización Q8 en atención ayuda a preservar precisión en contextos largos, pero no hay garantía más allá de la ventana nativa del modelo base.
- Licencia Apache 2.0 según el Hub y la model card; sin embargo, el uso comercial debe verificar también la licencia del modelo base google/gemma-4-E2B-it, que no aparece en la información proporcionada.
- El soporte CUDA está etiquetado, pero el empaquetado descrito es nativo ARM; otras plataformas (x86, GPU NVIDIA) no están documentadas y podrían requerir usar los archivos sin las optimizaciones específicas.
- No se han publicado benchmarks, por lo que no se puede verificar la degradación real frente al modelo base.

## Enlaces

- https://huggingface.co/eloperadorcosmico/Gemma4-E2B-IT-AB-IMX-ARM.gguf
- https://huggingface.co/google/gemma-4-E2B-it (modelo base referenciado)
