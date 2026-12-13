# IteraCompute/Qwen4-35B-A3B-MXFP4

## Resumen

Qwen4-35B-A3B-MXFP4 es una cuantización de precisión mixta del modelo multimodal Qwen4-35B-A3B de Alibaba, publicada por IteraCompute. El modelo base es un transformer con arquitectura MoE (mezcla de expertos) que combina 35B de parámetros de expertos enrutados, una tabla de búsqueda n-gram PLE de 20B parámetros y 2B adicionales de cabezales MTP (decodificación especulativa) y codificador de visión, sumando 56,8B parámetros totales según los safetensors del repositorio. Esta build reduce el peso residente en GPU de 67,69 GiB (BF16) a 23,64 GiB, un 65,1% menos, lo que permite servir el modelo en una única GPU de 32 GB como la RTX 5090.

La relevancia de esta ficha radica en que demuestra la viabilidad de ejecutar un modelo multimodal de gran tamaño con atención híbrida en hardware de consumo, manteniendo en BF16 nativo las capas críticas (atención lineal Gated DeltaNet, atención dispersa QSA, hiperconexiones, expertos compartidos, routers, LayerNorms, embeddings, `lm_head`, codificador de visión y tensores MTP) y cuantizando únicamente las 30.720 matrices de expertos enrutados a MXFP4 W4A16 con escalas E8M0.

El formato emplea OCP MXFP4 (`compressed-tensors` `mxfp4-pack-quantized`, `group_size=32`) y es compatible con vLLM sobre NVIDIA Blackwell, Hopper y Ampere (vía Marlin W4A16) y AMD MI350X/MI355X con ROCm. La licencia es Apache 2.0 y el pipeline declarado es image-text-to-text.

## Especificaciones técnicas

| Parámetro | Valor |
|---|---|
| Arquitectura | Transformer MoE híbrido con 30 capas Gated DeltaNet (atención lineal), 10 capas QSA (atención dispersa) con indexador, hiperconexiones de 4 flujos, codificador de visión de 27 bloques y cabezales MTP/NextN |
| Parámetros totales | 56.823.261.843 (35B MoE + 20B tabla PLE + 2B MTP + codificador de visión) |
| Parámetros activos | 3B (denominación A3B del modelo base) |
| Longitud de contexto | no disponible |
| Tipos de cuantización | MXFP4 W4A16 (`group_size=32`, escalas E8M0) para expertos enrutados; FP8-E4M3 para la tabla PLE; BF16 nativo para el resto |
| Idiomas soportados | en, zh, multilingüe |
| Licencia | Apache 2.0 |
| Formato de pesos | safetensors (`compressed-tensors`, `mxfp4-pack-quantized`), servible con vLLM |

## Arquitectura y entrenamiento

El modelo base Qwen4-35B-A3B emplea una arquitectura híbrida que alterna 30 capas de atención lineal Gated DeltaNet con 10 capas de atención dispersa QSA (que incluyen un indexador), conectadas mediante hiperconexiones de 4 flujos. Incorpora expertos compartidos y routers, un codificador de visión de 27 bloques para entrada image-text-to-text, y 31 tensores MTP/NextN para decodificación especulativa. La tabla PLE (n-gram lookup) de 20B parámetros se sirve desde RAM de host o SSD NVMe, por lo que no consume VRAM de GPU.

Esta build de cuantización, realizada por IteraCompute desde el commit fijado `849378c8db0d4537b7c6731738147378729d8920`, aplica una búsqueda de escala E8M0 por bloque de 32 elementos sobre las 30.720 matrices de expertos enrutados, minimizando el error cuadrático de reconstrucción y alcanzando un SQNR de 18,897 dB. Las capas de atención lineal, atención dispersa, hiperconexiones, expertos compartidos, routers, LayerNorms, embeddings, `lm_head`, codificador de visión y tensores MTP permanecen en BF16 byte a byte. La tabla PLE se cuantiza a FP8-E4M3 (19,07 GiB) con `weight_scale = 0.005126953125`, coincidiendo con la build oficial `Qwen/Qwen4-35B-A3B-FP8`. No se dispone de información sobre el dataset de entrenamiento del modelo base ni sobre si se aplicaron RLHF o DPO.

## Capacidades

- Generación de texto y razonamiento multimodal image-text-to-text gracias al codificador de visión de 27 bloques.
- Procesamiento de lenguaje natural multilingüe (inglés, chino y otros idiomas).
- Decodificación especulativa mediante 31 tensores MTP/NextN, que acelera la generación.
- Atención de largo alcance gracias a la combinación de atención lineal Gated DeltaNet y atención dispersa QSA.
- Capacidad de mezcla de expertos con 3B parámetros activos por token, lo que reduce el coste computacional por inferencia.
- Soporte de tool calling y function calling: no disponible en la información proporcionada.
- Soporte de agentes y razonamiento multi-paso: no disponible en la información proporcionada.
- Modo thinking con etiquetas think: no disponible en la información proporcionada.

## Casos de uso

- Asistente multimodal en hardware de consumo: al ocupar 23,64 GiB de pesos en GPU, el modelo cabe en una RTX 5090 de 32 GB dejando unos 8,4 GiB para caché KV, lo que permite desplegar un asistente image-text-to-text local sin infraestructura de centro de datos.
- Procesamiento de documentos con imagen y texto: el codificador de visión de 27 bloques en BF16 permite extraer y razonar sobre contenido visual (capturas, diagramas, formularios) combinado con texto largo, adecuado para pipelines de digitalización.
- Inferencia de bajo coste con MoE: al activar solo 3B parámetros por token, el coste computacional por petición es reducido, lo que lo hace apto para servicios de generación de texto con alta concurrencia sobre una sola GPU.
- Despliegue en clústeres AMD: la compatibilidad con ROCm en MI350X/MI355X permite servir el modelo en infraestructura AMD sin recompilar, útil para entornos con requisitos de soberanía de hardware.
- Servicio con vLLM y Marlin W4A16: en GPUs Hopper y Ampere (H100, A100, L40S) se puede servir mediante el kernel Marlin, lo que facilita la integración en plataformas de inferencia ya existentes.
- Prototipado e investigación multilingüe: el soporte de inglés, chino y otros idiomas, junto con la licencia Apache 2.0, permite experimentar con el modelo en entornos académicos y de investigación sin restricciones de uso comercial.
- Aplicaciones de razonamiento especulativo: los tensores MTP/NextN en BF16 habilitan decodificación especulativa, útil en escenarios de generación interactiva donde la latencia por token es crítica.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la información disponible. La model card únicamente reporta métricas de fidelidad de cuantización: SQNR de 18,897 dB en expertos enrutados, y una reducción de VRAM del 65,1% frente a BF16 y del 36,0% frente a FP8 oficial.

## Requisitos de hardware

- VRAM estimada para inferencia: 23,64 GiB de pesos residentes en GPU (15,95 GiB de expertos + 7,69 GiB de resto en BF16) más la caché KV. La tabla PLE de 20B (19,07 GiB en FP8) se sirve desde RAM de host o SSD NVMe.
- GPU recomendadas: RTX 5090 (32 GB), RTX PRO 6000, DGX Spark, B200 (Blackwell); H100, A100, L40S (Hopper/Ampere vía Marlin W4A16); AMD MI350X/MI355X con ROCm.
- Cabe en GPU de consumo: sí, en una RTX 5090 de 32 GB, con aproximadamente 8,4 GiB libres para caché KV y concurrencia.
- Opciones de despliegue: vLLM (librería declarada), con soporte de `compressed-tensors` y kernel Marlin W4A16. Otras opciones como llama.cpp, Ollama o TGI no están indicadas en la información disponible.
- Latencia y throughput estimados: no disponibles en la información proporcionada.

## Comparativa con modelos similares

| Modelo | Parámetros totales | Pesos en GPU | Contexto | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| Qwen4-35B-A3B (BF16) | 56,8B | 67,69 GiB | no disponible | Apache 2.0 | Hugging Face |
| Qwen4-35B-A3B-FP8 (oficial) | 56,8B | 36,96 GiB | no disponible | Apache 2.0 | Hugging Face |
| IteraCompute/Qwen4-35B-A3B-NVFP4 | 56,8B | 24,58 GiB | no disponible | Apache 2.0 | Hugging Face |
| IteraCompute/Qwen4-35B-A3B-MXFP4 (esta ficha) | 56,8B | 23,64 GiB | no disponible | Apache 2.0 | Hugging Face |

La comparativa se limita a las variantes del mismo modelo base documentadas en la model card. No se dispone de datos de benchmarks que permitan comparar el rendimiento cualitativo con alternativas de otros autores.

## Limitaciones y advertencias

- La cuantización MXFP4 introduce pérdida de precisión en los expertos enrutados (SQNR de 18,897 dB); aunque las capas críticas permanecen en BF16, puede haber degradación sutil en tareas sensibles a la precisión numérica.
- La tabla PLE se sirve desde RAM o SSD, por lo que el rendimiento depende del ancho de banda de host y del almacenamiento; un SSD lento puede aumentar la latencia.
- No se dispone de información sobre sesgos conocidos del modelo base ni sobre su comportamiento en dominios específicos.
- Riesgo de alucinación: no cuantificado en la información disponible; aplicable el riesgo habitual de los modelos generativos.
- Limitaciones de contexto: la longitud de contexto no está documentada en la información proporcionada.
- Idiomas: el soporte declarado se centra en inglés y chino; el rendimiento en castellano no está verificado en la información disponible.
- Licencia Apache 2.0: permite uso comercial, pero se recomienda verificar los términos del modelo base Qwen4-35B-A3B y de los datasets de entrenamiento originales.
- Compatibilidad de hardware limitada a las plataformas indicadas (Blackwell, Hopper/Ampere vía Marlin, ROCm en MI350X/MI355X); otras GPUs pueden no disponer de kernel optimizado para MXFP4.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/IteraCompute/Qwen4-35B-A3B-MXFP4
- Modelo base: https://huggingface.co/Qwen/Qwen4-35B-A3B
- Variante NVFP4: https://huggingface.co/IteraCompute/Qwen4-35B-A3B-NVFP4
- Repositorio de herramientas de cuantización: https://github.com/IteraCompute/qwen4-35b-a3b-quant
- Colección de modelos FP4 de IteraCompute: https://huggingface.co/collections/IteraCompute/nvfp4-and-mxfp4-open-weight-quantizations-6b17b7402d966c3919ccd775
- Página de modelos de IteraCompute: https://iteracompute.com/models/
- IteraBot Desktop: https://iteracompute.com/harness/
