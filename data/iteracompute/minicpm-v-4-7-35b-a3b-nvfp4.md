# IteraCompute/MiniCPM-V-4.7-35B-A3B-NVFP4

## Resumen

MiniCPM-V-4.7-35B-A3B-NVFP4 es una cuantización NVFP4 (W4A16, `compressed-tensors`) del modelo multimodal `openbmb/MiniCPM-V-4.7-35B-A3B`, publicada por IteraCompute bajo licencia Apache-2.0. El modelo base es un vision-language model (VLM) con arquitectura Mixture-of-Experts (MoE) de 40 capas y 256 expertos enrutados, con un total de 35B parámetros de los que 3B permanecen activos por token (de ahí el sufijo A3B).

El objetivo de esta build es reducir el checkpoint BF16 de 65,59 GiB a 22,46 GiB (−65,8%) para que el modelo quepa en una única GPU de 32 GB (RTX 5090) o en A100/L40S de 40–48 GB, manteniendo intactos en BF16 todos los subsistemas de visión, merger, atención híbrida (Gated DeltaNet y full attention), expertos compartidos y routers. Es relevante ahora porque permite desplegar un VLM MoE de 35B en hardware de consumo de gama alta (Blackwell) sin sacrificar fidelidad en el tower de visión.

La cuantización aplica NVFP4 E2M1 con `group_size=16` y escalas FP8-E4M3 por bloque únicamente a los stacks `FusedMoE` (80 stacks, 20.480 slices de expertos), con una SQNR media de 20,459 dB.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer multimodal MoE híbrido (Gated DeltaNet + full attention), con vision tower y merger; clase `MiniCPMV4_7ForConditionalGeneration` |
| Parametros totales | 35B (etiqueta del modelo; recuento no verificado) |
| Parametros activos | 3B (etiqueta A3B; no verificado) |
| Longitud de contexto | no disponible |
| Tipos de cuantizacion | NVFP4 (E2M1, `group_size=16`, escalas FP8-E4M3, W4A16), `compressed-tensors`; resto de pesos en BF16 nativo |
| Idiomas soportados | en, zh, multilingual |
| Licencia | apache-2.0 |
| Formato de pesos | safetensors (6 shards, 1.312 tensores) |

## Arquitectura y entrenamiento

El modelo base emplea una arquitectura MoE multimodal con 40 capas y 256 expertos enrutados por capa, combinada con atención híbrida: 30 capas de Gated DeltaNet (`linear_attn.*`) y 10 capas de atención completa (`self_attn.*`), además de expertos compartidos (`shared_expert.*`) y routers MoE en cada capa. Incluye un vision tower de 453 tensores y un merger multimodal de 6 tensores para la proyección de características visuales al espacio del lenguaje.

Esta build concreta no reentrena el modelo: es una cuantización post-entrenamiento. Solo se cuantizan a NVFP4 los 80 stacks 3D `FusedMoE` (20.480 slices de expertos, 16,88 GiB), mientras que los 5,59 GiB restantes (vision tower, merger, atención, expertos compartidos, routers, `embed_tokens` y `lm_head`) se conservan en BF16 byte a byte. La cuantización se generó desde el commit fijado `98e79ba972b586ac6146d3505771ce1467e199ba` con verificación estructural previa y `SHA256SUMS` bit-exacto. No se dispone de información sobre datos de entrenamiento, número de tokens ni si el modelo base usó RLHF/DPO.

## Capacidades

- Generación de texto e inferencia multimodal image-text-to-text (pipeline `image-text-to-text`).
- Comprensión de imágenes, documentos (OCR de alta resolución) y vídeo, gracias a la preservación en BF16 del vision tower y del merger.
- Razonamiento y conversación multi-turno (tag `conversational`).
- Capacidades multilingües, con soporte declarado de inglés, chino y otros idiomas (`multilingual`).
- Arquitectura MoE con 3B parámetros activos, lo que reduce el coste computacional por token frente a un denso de 35B.
- Soporte de despliegue en vLLM con `compressed-tensors` y kernels NVFP4 para Blackwell.
- No se ha documentado en la información disponible soporte explícito de tool calling, function calling, modo thinking ni audio.

## Casos de uso

- Procesamiento de documentos y OCR: el vision tower y el merger se mantienen en BF16 nativo, por lo que la extracción de texto de documentos de alta resolución conserva la fidelidad del modelo original mientras el backbone MoE cuantizado reduce el coste de generación.
- Atención al cliente multimodal: el modelo puede gestionar conversaciones multi-turno con entradas de imagen (capturas, fotos de productos) en un único servidor con una RTX 5090 de 32 GB.
- Análisis de vídeo e imágenes en edge o estaciones de trabajo: al caber en 24–32 GB, permite desplegar un VLM de 35B en hardware local para tareas de inspección visual o moderación de contenido.
- Asistentes de accesibilidad: descripción de imágenes y lectura de documentos en tiempo real en un equipo con GPU Blackwell de consumo.
- Pipelines de investigación en visión-lenguaje: evaluación de modelos MoE multimodales en un solo nodo sin necesidad de A100/H100 de 80 GB.
- Prototipado con vLLM: integración directa mediante `compressed-tensors` y kernels NVFP4 en entornos Blackwell, útil para benchmarking de cuantización y despliegue de API compatible con OpenAI.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks de tareas (MMLU, HumanEval, GSM8K, etc.) en la información disponible. La única métrica de calidad reportada es la fidelidad de cuantización:

| Metrica | Valor |
|---|---|
| SQNR media (pesos lineales) | 20,459 dB |
| SQNR mínima | 20,41 dB |
| RMSE | ≈ 9,48% |
| Reducción de tamaño vs BF16 | −65,8% (65,59 GiB → 22,46 GiB) |

## Requisitos de hardware

- VRAM estimada: 22,46 GiB de pesos en safetensors; el repo ocupa 24,1 GB. Con overhead de KV cache y activaciones, el autor indica que funciona en una RTX 5090 de 32 GB o en A100/L40S de 40–48 GB, y de forma ajustada en 24 GB.
- GPU recomendadas: RTX 5090 (32 GB), RTX PRO 6000, B200 (Blackwell con kernels NVFP4); A100/L40S de 40–48 GB.
- GPU de consumo: sí, en RTX 5090 de 32 GB; en 24 GB solo de forma ajustada.
- Despliegue: vLLM con `compressed-tensors` (librería declarada). No se documenta soporte de llama.cpp, Ollama ni TGI en la información disponible.
- Latencia y throughput: no disponibles.

## Comparativa con modelos similares

| Modelo | Parametros | Formato | Tamano | SQNR | Licencia | Hardware objetivo |
|---|---|---|---|---|---|---|
| openbmb/MiniCPM-V-4.7-35B-A3B (BF16) | 35B (A3B) | BF16 | 65,59 GiB | referencia | Apache-2.0 | 1× 80 GB o 2× 48 GB |
| IteraCompute/MiniCPM-V-4.7-35B-A3B-NVFP4 (este) | 35B (A3B) | NVFP4 W4A16 | 22,46 GiB | 20,459 dB | Apache-2.0 | 1× 32 GB RTX 5090 / 40–48 GB |
| IteraCompute/MiniCPM-V-4.7-35B-A3B-MXFP4 | 35B (A3B) | MXFP4 | 21,53 GiB | 18,989 dB | Apache-2.0 | 1× 24–32 GB (Blackwell, Marlin, ROCm) |

La build NVFP4 prioriza fidelidad (mayor SQNR, `group_size=16`) y está orientada a Blackwell; la MXFP4 es ligeramente más pequeña y portable a ROCm/Marlin, con menor SQNR. No se dispone de comparativas con otros VLM MoE de la misma categoría en la información proporcionada.

## Limitaciones y advertencias

- El recuento de parámetros (35B totales, 3B activos) está sin verificar y no debe inferirse el tamaño de pesos ni la VRAM a partir de él.
- La cuantización NVFP4 requiere kernels específicos (Blackwell) y `compressed-tensors`; en GPUs sin soporte NVFP4 el rendimiento o la compatibilidad pueden degradarse.
- La SQNR de 20,459 dB implica una pérdida de fidelidad en los expertos enrutados; no se han publicado evaluaciones de tareas que cuantifiquen el impacto real en precisión.
- Riesgo de alucinación inherente a los VLM; no se documentan mitigaciones específicas.
- Idiomas: soporte declarado de inglés, chino y multilingüe, sin garantías detalladas por idioma.
- Licencia Apache-2.0 permisiva para uso comercial, pero conviene verificar las condiciones del modelo base y de los datos de entrenamiento no documentados.
- No se documenta soporte de tool calling, agentes ni modo thinking; no asumir estas capacidades en producción.
- El modelo tiene pocas descargas (37) y 0 likes en el momento de la consulta, lo que indica una build reciente y poco validada por la comunidad.

## Enlaces

- Hugging Face: https://huggingface.co/IteraCompute/MiniCPM-V-4.7-35B-A3B-NVFP4
- Modelo base: https://huggingface.co/openbmb/MiniCPM-V-4.7-35B-A3B
- Build hermana MXFP4: https://huggingface.co/IteraCompute/MiniCPM-V-4.7-35B-A3B-MXFP4
- Colección de cuantizaciones FP4: https://huggingface.co/collections/IteraCompute/nvfp4-and-mxfp4-open-weight-quantizations-6b17b7402d966c3919ccd775
- Repositorio del pipeline de cuantización: https://github.com/IteraCompute/qwen4-35b-a3b-quant
- Web de IteraCompute: https://iteracompute.com/models/
- IteraBot Desktop: https://iteracompute.com/harness/
