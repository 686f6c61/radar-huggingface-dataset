# IteraCompute/GLM-4.6V-NVFP4

## Resumen

GLM-4.6V-NVFP4 es una cuantizacion de precision mixta del modelo multimodal zai-org/GLM-4.6V, publicada por IteraCompute. Se trata de un modelo MoE (mixture of experts) de vision y lenguaje orientado a tareas de agente GUI y comprension de imagen-texto, con 106B parametros totales y 12B activos segun la model card. La cuantizacion emplea el formato NVFP4 (W4A16, group_size=16, escalas FP8-E4M3) mediante compressed-tensors, reduciendo el checkpoint de 200,63 GiB en BF16 a 67,04 GiB (-66,6%).

El objetivo de esta build es permitir el despliegue en una sola GPU de 80-96 GB (H100 o RTX PRO 6000), algo inviable con los pesos BF16 originales. Preserva en BF16 nativo los modulos sensibles: los 181 tensores del codificador visual, las 46 capas de atencion, los 135 expertos compartidos, los 45 routers MoE, embeddings, lm_head, sesgos QKV y layer norms.

Su relevancia actual reside en que combina un modelo frontier multimodal bajo licencia MIT con una cuantizacion 4 bits verificable (SQNR medio de 20,437 dB) pensada para GPUs NVIDIA Blackwell y Hopper.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer MoE multimodal (Glm4vMoeForConditionalGeneration), 46 capas: capa 0 densa + 45 capas MoE con 128 expertos enrutados cada una |
| Parametros totales | 106B (segun model card del modelo base) |
| Parametros activos | 12B |
| Longitud de contexto | no disponible |
| Tipos de cuantizacion | NVFP4 W4A16 (E2M1, group_size=16, escalas FP8-E4M3, weight_global_scale FP32); modulos sensibles en BF16 nativo |
| Idiomas soportados | ingles, chino, multilingue |
| Licencia | MIT |
| Formato de pesos | safetensors (compressed-tensors), 15 shards, 52.672 tensores |

## Arquitectura y entrenamiento

El modelo base zai-org/GLM-4.6V es un MoE multimodal con 46 capas (una densa y 45 MoE con 128 expertos enrutados y expertos compartidos), 17.415 matrices de expertos desplegadas y un codificador visual de 181 tensores. La cuantizacion de IteraCompute aplica NVFP4 a las 17.283 proyecciones lineales 2D, dejando intactos en BF16 el codificador visual completo, las capas de atencion, los routers MoE, los expertos compartidos, embeddings, lm_head, sesgos QKV y layer norms. El artefacto se genero mediante cuantizacion en streaming desde el commit 4e2d47eb0b41c5280d8294b17cef9e94fdcfff46 del modelo base, con validacion estructural (validate_artifact.py), SHA256SUMS y quantization-run.json.

No se dispone de informacion sobre el numero de tokens de entrenamiento, la composicion del dataset ni si se aplicaron tecnicas de RLHF o DPO en el modelo base. La cuantizacion reporta un SQNR medio de 20,437 dB (minimo 20,36 dB) y un RMSE aproximado del 9,51%.

## Capacidades

- Generacion de texto y razonamiento multimodal (image-text-to-text).
- Comprension de imagen, OCR, analisis de layout de documentos y video (el codificador visual se mantiene en BF16 para preservar fidelidad).
- Agente GUI: grounding de interfaz y automatizacion de tareas visuales.
- Razonamiento multi-paso y soporte de agentes.
- Capacidades multilingues (ingles, chino y otros).
- Etiquetas think segun la model card del modelo base.
- Soporte de tool calling / function calling: no disponible en la informacion proporcionada.

## Casos de uso

- Automatizacion de agentes GUI: el modelo puede interpretar capturas de pantalla y localizar elementos de interfaz para ejecutar acciones, gracias a su entrenamiento como gui-agent y al codificador visual preservado en BF16.
- Procesamiento de documentos con OCR: extraccion de texto y estructura de documentos escaneados o PDF, aprovechando la fidelidad del codificador visual en BF16.
- Atencion al cliente multimodal: gestion de conversaciones donde el usuario adjunta imagenes o capturas, con respuestas en ingles, chino y otros idiomas.
- Analisis de video: descripcion y extraccion de informacion de clips, gracias al soporte multimodal del modelo base.
- Despliegue en una sola GPU: inferencia en 1x H100 80 GB o 1x RTX PRO 6000 96 GB mediante vLLM con tensor-parallel-size 1, adecuado para entornos con presupuesto de VRAM limitado.
- Investigacion en cuantizacion: referencia reproducible (SHA256SUMS, quantization-run.json) para estudiar el impacto de NVFP4 W4A16 en modelos MoE multimodales.
- Asistente de escritorio: integracion en aplicaciones tipo IteraBot Desktop para tareas de vision y automatizacion local.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible. La unica metrica de rendimiento reportada es la fidelidad de cuantizacion: SQNR medio de 20,437 dB (minimo 20,36 dB) y RMSE aproximado del 9,51% sobre las proyecciones lineales cuantizadas.

## Requisitos de hardware

- VRAM estimada para inferencia: el checkpoint ocupa 67,04 GiB (71,98 GB); se recomienda 1x GPU de 80 GB (H100) o 96 GB (RTX PRO 6000) para incluir KV cache y overhead.
- GPU recomendadas: NVIDIA H100 80 GB, RTX PRO 6000 96 GB; el formato NVFP4 esta orientado a NVIDIA Blackwell (RTX 5090, PRO 6000, B200) y Hopper.
- No cabe en GPUs consumer de 24 GB (RTX 4090) ni en 48 GB.
- Opciones de despliegue: vLLM (libreria declarada, tensor-parallel-size 1); no se indica soporte de llama.cpp, Ollama ni TGI.
- Latencia y throughput estimados: no disponible.
- Alternativa para GPUs no NVIDIA: la build hermana IteraCompute/GLM-4.6V-MXFP4 (64,13 GiB) soporta Blackwell, Marlin en Hopper/Ampere y AMD ROCm.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Tamano checkpoint | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| zai-org/GLM-4.6V (BF16) | 106B totales / 12B activos | no disponible | 200,63 GiB | MIT | Hugging Face |
| IteraCompute/GLM-4.6V-NVFP4 | 106B totales / 12B activos | no disponible | 67,04 GiB | MIT | Hugging Face |
| IteraCompute/GLM-4.6V-MXFP4 | 106B totales / 12B activos | no disponible | 64,13 GiB | MIT | Hugging Face |

No se dispone de informacion sobre otros modelos comparables de la misma categoria en la informacion proporcionada.

## Limitaciones y advertencias

- La cuantizacion NVFP4 introduce perdida de precision (RMSE aproximado del 9,51%); puede degradar tareas sensibles a precision numerica.
- El formato NVFP4 requiere hardware NVIDIA Blackwell o Hopper; no es portable a GPUs AMD u otras arquitecturas (para ello existe la build MXFP4).
- No se han publicado benchmarks que validen el rendimiento tras la cuantizacion frente al modelo BF16.
- Riesgo de alucinacion inherente a los modelos de lenguaje multimodal; no se dispone de evaluaciones especificas.
- Sesgos conocidos: no disponible.
- Longitud de contexto: no disponible en la informacion proporcionada.
- Licencia MIT permite uso comercial, pero conviene verificar los terminos del modelo base zai-org/GLM-4.6V.
- El recuento de parametros no esta verificado por la plataforma; no debe inferirse el tamano de pesos ni la VRAM a partir de el.

## Enlaces

- Hugging Face: https://huggingface.co/IteraCompute/GLM-4.6V-NVFP4
- Modelo base: https://huggingface.co/zai-org/GLM-4.6V
- Build hermana MXFP4: https://huggingface.co/IteraCompute/GLM-4.6V-MXFP4
- Coleccion de cuantizaciones FP4: https://huggingface.co/collections/IteraCompute/nvfp4-and-mxfp4-open-weight-quantizations-6b17b7402d966c3919ccd775
- Web de IteraCompute: https://iteracompute.com/models/
- IteraBot Desktop: https://iteracompute.com/harness/
