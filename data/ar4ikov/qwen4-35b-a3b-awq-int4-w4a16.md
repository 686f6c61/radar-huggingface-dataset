# Ar4ikov/Qwen4-35B-A3B-AWQ-INT4-W4A16

## Resumen
Qwen4-35B-A3B-AWQ-INT4-W4A16 es una cuantización de solo pesos en INT4 (esquema W4A16 asimétrico) del modelo multimodal Qwen/Qwen4-35B-A3B, publicada por el usuario Ar4ikov. El modelo base lo desarrolla el equipo Qwen (Alibaba) y combina una arquitectura MoE con atención lineal Gated DeltaNet, atención completa con indexador QSA, hiperconexiones y una torre de visión, además de una tabla de lookup n-gram PLE de unos 20.000 millones de parámetros. La cuantización reduce el checkpoint de 113,7 GB en BF16 a 45,5 GB en disco.

El interés de esta ficha radica en que es una de las primeras conversiones AWQ W4A16 publicadas para Qwen4, guardada en formato `compressed-tensors` `pack-quantized`, que vLLM soporta de forma nativa. Solo se cuantizan los expertos enrutados (40 capas × 256 expertos × gate/up/down_proj), que concentran cerca del 92 % de los pesos del transformer; el resto de componentes críticos para la calidad (atención, DeltaNet, expertos compartidos, router, embedding, lm_head, visión y cabeza MTP) permanece en BF16.

El resultado es un checkpoint de unos 25 GB residente en GPU más una tabla PLE de 20,5 GB que vLLM mantiene en RAM de host. Está pensado para despliegue en vLLM con la build específica de Qwen4, y su licencia Apache 2.0 permite uso comercial sin restricciones adicionales.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer MoE híbrido con atención lineal Gated DeltaNet, atención completa con indexador QSA, hiperconexiones y torre de visión; tabla de embedding n-gram PLE |
| Parametros totales | 56.823.261.843 (según safetensors); el nombre comercial indica 35B activos sobre una base etiquetada como 35B-A3B |
| Parametros activos | 3B (según la nomenclatura A3B del modelo base) |
| Longitud de contexto | No disponible en la información proporcionada |
| Tipos de cuantizacion | INT4 asimétrico con zero-points, group_size 128, activaciones BF16 (W4A16); tabla PLE en FP8 e4m3; variantes con tabla PLE en BF16 |
| Idiomas soportados | en, ru, zh |
| Licencia | Apache 2.0 |
| Formato de pesos | safetensors con `compressed-tensors` `pack-quantized` (tensores `weight_packed` int32) |

## Arquitectura y entrenamiento
El modelo base Qwen4-35B-A3B es un transformer MoE con atención híbrida: 40 capas con expertos enrutados (256 expertos por capa, además de un experto compartido) combinadas con bloques de atención lineal Gated DeltaNet y atención completa con indexador QSA. Incorpora hiperconexiones que mezclan cuatro flujos residuales con pesos sigmoideos dependientes de los datos, una torre de visión de 27 bloques más un merger, y una cabeza MTP de una capa pensada para decodificación especulativa. La tabla PLE es un embedding n-gram de 128 shards de 160M × 128, es decir, unos 20.000 millones de parámetros que no son capas lineales.

La cuantización se realizó con llm-compressor (main, 0.15.1.dev), transformers 5.26.0 y compressed-tensors 0.20.2a, aplicando el esquema W4A16_ASYM con AWQ (`duo_scaling=True`, `n_grid=20`) seguido de `QuantizationModifier`. Dado que las hiperconexiones impiden plegar escalas en un borde `norm → experts`, AWQ se aplicó al borde lineal interno de cada experto (`experts.{i}.up_proj → experts.{i}.down_proj`, 10.240 mapeos) y la calibración se hizo sobre los tokens realmente enrutados a cada experto (`moe_calibrate_all_experts=False`), con fallback a RTN en aquellos que no reciben tokens. Se usaron 256 muestras de `HuggingFaceH4/ultrachat_200k` (train_sft, seed 42), renderizadas con la plantilla de chat del modelo y truncadas a 1024 tokens, lo que suma 227.782 tokens de calibración. El proceso se ejecutó en 2× RTX 3090 con 125 GB de RAM, con onloading capa a capa y offload a disco.

## Capacidades
- Generación de texto y razonamiento multi-turno, heredados del modelo base.
- Comprensión de imágenes y texto (pipeline `image-text-to-text`) gracias a la torre de visión de 27 bloques, que se mantiene en BF16.
- Generación de código y matemáticas, capacidades propias del modelo base.
- Soporte multilingüe en inglés, ruso y chino.
- Decodificación especulativa mediante la cabeza MTP incluida en el checkpoint (capa MTP en BF16, copiada sin cambios).
- Integración con vLLM a través del formato `compressed-tensors` `pack-quantized`.
- Capacidades de tool calling y agentes: no confirmadas en la información proporcionada; deben verificarse en la model card del modelo base.

## Casos de uso
- Despliegue de inferencia multimodal en producción con vLLM: el checkpoint `pack-quantized` se carga directamente en vLLM (build `vllm/vllm-openai:qwen4` o main), lo que permite servir un modelo MoE de 35B con visión en GPUs de 24-48 GB, dejando la tabla PLE en RAM de host.
- Asistentes de documentación técnica con imágenes: la torre de visión en BF16 y la ventana de contexto del modelo base permiten procesar capturas, diagramas y texto en una misma conversación.
- Generación de código asistida en pipelines de CI/CD: el modelo base está orientado a código y el checkpoint cuantizado reduce el coste por token en comparación con la versión BF16 de 113,7 GB.
- Atención al cliente multilingüe (en/ru/zh): el soporte de estos tres idiomas cubre mercados donde el ruso y el chino son relevantes, con conversaciones multi-turno.
- Prototipado e investigación en hardware de gama alta para consumidores: con 2× RTX 3090 se puede reproducir la receta de cuantización incluida en `recipe.yaml` y experimentar con variantes de precisión de la tabla PLE.
- Evaluación de decodificación especulativa: la cabeza MTP en BF16 permite medir aceleraciones de throughput en vLLM sin reentrenar el modelo.
- Servicios de razonamiento con presupuesto de VRAM ajustado: al mantener atención, DeltaNet y expertos compartidos en BF16, se preserva la calidad en las partes sensibles mientras se reduce el peso de los expertos.

## Benchmarks y rendimiento
No se han publicado resultados de benchmarks en la información disponible. La model card remite a la model card del modelo base para benchmarks, uso previsto y limitaciones.

## Requisitos de hardware
- VRAM estimada para inferencia: unos 25,0 GB para la parte residente en GPU (expertos INT4 + atención/DeltaNet/expertos compartidos/visión/MTP/embeddings en BF16). La tabla PLE (20,5 GB en FP8 o 41 GB en BF16) se mantiene en RAM de host con vLLM.
- RAM de host: al menos 20,5 GB para la variante FP8 y 41 GB para la variante BF16 de la tabla PLE.
- GPU recomendadas: A100 40/80 GB, H100, L40S; en consumer, RTX 3090/4090 (24 GB) quedan al límite para los 25 GB residentes, por lo que se recomienda 2× RTX 3090 o una GPU de 32-48 GB.
- Cabe en consumer GPU: solo en configuraciones multi-GPU o en GPUs de 32 GB o más; una única RTX 4090 de 24 GB no aloja los 25 GB residentes sin offload adicional.
- Opciones de despliegue: vLLM con la build oficial de Qwen4 (`vllm/vllm-openai:qwen4` o main; la release 0.34 no mapea aún `Qwen4MoeForConditionalGeneration`). `transformers` estándar no aplica la escala FP8 a la tabla PLE, por lo que en ese runtime debe usarse la variante BF16. No se documenta soporte de llama.cpp, Ollama o TGI.
- Latencia y throughput: no disponibles en la información proporcionada.

## Comparativa con modelos similares

| Modelo | Parámetros | Contexto | Cuantización | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| Ar4ikov/Qwen4-35B-A3B-AWQ-INT4-W4A16 (esta ficha) | 56,8B totales, 3B activos | no disponible | INT4 W4A16 AWQ, PLE FP8 | Apache 2.0 | Hugging Face, vLLM |
| Qwen/Qwen4-35B-A3B (BF16) | 56,8B totales, 3B activos | no disponible | BF16 | Apache 2.0 | Hugging Face |
| Qwen/Qwen4-35B-A3B-FP8 | 56,8B totales, 3B activos | no disponible | FP8 e4m3 | Apache 2.0 | Hugging Face |
| Ar4ikov/Qwen4-35B-A3B-AWQ-INT4-W4A16 (rama bf16-ple) | 56,8B totales, 3B activos | no disponible | INT4 W4A16 AWQ, PLE BF16 | Apache 2.0 | Hugging Face |

## Limitaciones y advertencias
- La tabla PLE en FP8 requiere un runtime que respete `text_config.ple_embedding_dtype = "float8_e4m3fn"`; `transformers` estándar no aplica la escala FP8 y leerá mal la tabla, por lo que en ese caso debe usarse la variante BF16.
- vLLM release 0.34 no soporta la arquitectura `Qwen4MoeForConditionalGeneration`; es necesario usar la build oficial de Qwen4 o vLLM main.
- El proceso AWQ no pudo plegar escalas en un borde `norm → experts` por las hiperconexiones; la calibración se hizo por experto y los expertos sin tokens de calibración usan RTN, lo que puede introducir heterogeneidad de calidad entre expertos.
- Solo se han publicado tres idiomas (en, ru, zh); el rendimiento en castellano no está validado.
- No hay benchmarks publicados para esta cuantización; la degradación respecto a BF16 o FP8 no está cuantificada.
- Riesgo de alucinación y sesgos: propios del modelo base, no evaluados en esta conversión.
- La licencia Apache 2.0 permite uso comercial, pero se heredan las condiciones y avisos del modelo base.
- El repositorio tiene 0 descargas y 0 likes en el momento de la consulta, por lo que no hay validación comunitaria del checkpoint.

## Enlaces
- [Hugging Face: Ar4ikov/Qwen4-35B-A3B-AWQ-INT4-W4A16](https://huggingface.co/Ar4ikov/Qwen4-35B-A3B-AWQ-INT4-W4A16)
- [Rama bf16-ple](https://huggingface.co/Ar4ikov/Qwen4-35B-A3B-AWQ-INT4-W4A16/tree/bf16-ple)
- [Variante ngram-FP8](https://huggingface.co/Ar4ikov/Qwen4-35B-A3B-AWQ-INT4-W4A16-ngram-FP8)
- [Variante ngram-BF16](https://huggingface.co/Ar4ikov/Qwen4-35B-A3B-AWQ-INT4-W4A16-ngram-BF16)
- [Modelo base: Qwen/Qwen4-35B-A3B](https://huggingface.co/Qwen/Qwen4-35B-A3B)
- [Release FP8 oficial: Qwen/Qwen4-35B-A3B-FP8](https://huggingface.co/Qwen/Qwen4-35B-A3B-FP8)
- [Receta oficial de vLLM para Qwen4](https://recipes.vllm.ai/Qwen/Qwen4-35B-A3B)
- [llm-compressor](https://github.com/vllm-project/llm-compressor)
- [Dataset de calibración HuggingFaceH4/ultrachat_200k](https://huggingface.co/datasets/HuggingFaceH4/ultrachat_200k)
