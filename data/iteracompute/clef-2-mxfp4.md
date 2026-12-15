# IteraCompute/clef-2-MXFP4

## Resumen

clef-2-MXFP4 es una cuantización de precisión mixta en formato OCP MXFP4 de Cloudflare/clef-2, un modelo multimodal de decisión de tipo MoE desarrollado por Cloudflare bajo la familia SystemOne y publicado con licencia Apache-2.0. La build corre a cargo de IteraCompute y se distribuye a través de Hugging Face con el pipeline image-text-to-text, orientada a su despliegue con vLLM.

El modelo base combina capas de atención dispersa QSA, capas Gated DeltaNet, Hyper-Connections y un router MoE con 40 capas y 80 stacks FusedMoE (20.480 slices de expertos). Esta cuantización comprime esos stacks a MXFP4 con group_size=32 y búsqueda de exponente E8M0 por MSE, y reduce la tabla PLE de 20B parámetros de BF16 (38,15 GiB) a FP8-E4M3 (19,07 GiB), dejando el backbone en 23,63 GiB en GPU y 42,70 GiB en disco.

Su relevancia radica en que permite ejecutar un modelo multimodal MoE de gran tamaño en una sola GPU de 32 GB (Blackwell, Marlin o AMD ROCm) manteniendo intactos en BF16 el joint schema head, las capas sensibles (Gated DeltaNet, QSA, routers, expertos compartidos, encoder de visión, embeddings y lm_head) y los tensores mtp, con una SQNR media de 18,907 dB.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | MoE multimodal con capas Gated DeltaNet y QSA (atención dispersa), Hyper-Connections y router MoE; backbone tipo qwen4_moe |
| Parametros totales | no disponible (el recuento de parámetros no está verificado; se menciona una tabla PLE de 20B y 40 capas MoE con 80 stacks FusedMoE y 20.480 slices de expertos) |
| Parametros activos | no disponible |
| Longitud de contexto | no disponible |
| Tipos de cuantizacion | OCP MXFP4 (group_size=32, E8M0 MSE, W4A16) en stacks FusedMoE; FP8-E4M3 en tabla PLE; BF16 nativo en subsistemas sensibles; formato compressed-tensors; compatible con Marlin |
| Idiomas soportados | en, zh, multilingüe |
| Licencia | Apache-2.0 |
| Formato de pesos | safetensors (compressed-tensors), más joint_head.safetensors en BF16 nativo |

## Arquitectura y entrenamiento

El modelo base Cloudflare/clef-2 es un modelo de decisión multimodal con arquitectura MoE que integra 40 capas MoE con 80 stacks FusedMoE (20.480 slices de expertos), 40 expertos compartidos, 40 routers MoE, 30 capas Gated DeltaNet, 10 capas QSA de atención dispersa, 334 Hyper-Connections y un encoder de visión con 333 tensores (model.visual.*). Incluye además 248K embed_tokens, lm_head y 31 tensores mtp.*. La build de IteraCompute se generó desde el commit fijado 0fe0dd34811ce7402715d7f37ea48ae3147394df del modelo base.

La cuantización aplica OCP MXFP4 con búsqueda de escala E8M0 por MSE sobre los bloques de expertos (group_size=32), logrando una SQNR media de 18,907 dB y mínima de 17,76 dB (RMSE aproximado del 11,34 %) en las 40 capas MoE. La tabla PLE de 20B se comprime a FP8-E4M3 (19,07 GiB) y puede residir en RAM del host o en SSD mediante `--engram-config '{"disk_offload":true}'` en vLLM. Todos los subsistemas sensibles permanecen en BF16 nativo, incluido el joint schema head (208,25 MiB) con su joint_head_config.json y joint_schema_model.py sin modificar. No se dispone de información sobre el dataset de entrenamiento, número de tokens ni si hubo RLHF o DPO.

## Capacidades

- Generación de texto y razonamiento multimodal (image-text-to-text) con entrada de imagen y texto.
- Modelo de decisión con salida estructurada (structured-output) mediante el joint schema head nativo en BF16 para probabilidades calibradas.
- Soporte de arquitectura MoE con enrutamiento por expertos y expertos compartidos.
- Capacidades multilingües con soporte declarado de inglés, chino y otros idiomas.
- Compatible con vLLM para despliegue de alto rendimiento y con cuantización compressed-tensors.
- Backbone con capas Gated DeltaNet y atención dispersa QSA, orientado a procesamiento de secuencias largas (longitud de contexto no disponible).
- Tensores mtp.* presentes (posible decodificación especulativa multi-token; no confirmado en la información disponible).
- No se menciona soporte explícito de tool calling, function calling ni modo thinking en la información proporcionada.

## Casos de uso

- Atención al cliente automatizada: el modelo multimodal permite gestionar conversaciones multi-turno con entradas de texto e imagen; su naturaleza de modelo de decisión con salida estructurada lo hace adecuado para clasificar intenciones y generar respuestas calibradas.
- Sistemas de decisión con salida estructurada: el joint schema head en BF16 nativo permite obtener probabilidades calibradas para tareas de enrutamiento, clasificación o scoring en producción.
- Procesamiento de documentos con imágenes: el encoder de visión (333 tensores) permite extraer información de capturas, formularios o documentos escaneados combinados con texto.
- Despliegue en una sola GPU de 32 GB: gracias a los 23,63 GiB de backbone en GPU más 0,20 GiB del joint head, es viable en RTX 5090, A100/L40S de 40-48 GB o GPUs AMD ROCm, con la tabla PLE offloadada a RAM o SSD.
- Inferencia de alto rendimiento con vLLM: la build está preparada para vLLM con compressed-tensors y Marlin, adecuada para servicios que requieran throughput elevado en hardware Blackwell, Hopper/Ampere o ROCm.
- Aplicaciones multilingües en inglés y chino: el soporte declarado de en, zh y multilingüe permite desplegar el modelo en escenarios bilingües o multilingües.
- Evaluación y reproducción de cuantizaciones: al incluir SHA256SUMS, quantization-run.json y el toolkit abierto IteraCompute/qwen4-35b-a3b-quant, sirve como referencia verificable para estudios de compresión MXFP4.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la información disponible. Los únicos datos de rendimiento proporcionados son métricas de fidelidad de cuantización:

| Metrica | Valor |
|---|---|
| SQNR media (lineal) | 18,907 dB |
| SQNR mínima | 17,76 dB |
| RMSE aproximado | 11,34 % |
| Backbone en disco | 42,70 GiB (-59,6 % frente a 105,84 GiB BF16) |
| Backbone residente en GPU | 23,63 GiB |
| Joint head (BF16 nativo) | 0,20 GiB (208,25 MiB) |
| Tabla PLE (FP8-E4M3) | 19,07 GiB (frente a 38,15 GiB en BF16) |

## Requisitos de hardware

- VRAM estimada para inferencia: 23,63 GiB de backbone en GPU más 0,20 GiB del joint head, con la tabla PLE de 19,07 GiB en RAM del host o SSD mediante `--engram-config '{"disk_offload":true}'` en vLLM.
- GPU recomendadas: una sola GPU de 32 GB (RTX 5090 Blackwell), A100/L40S de 40-48 GB, o GPUs AMD ROCm; el modelo base BF16 requiere aproximadamente 67,69 GiB en GPU (1× 96 GB o 2× 48/80 GB).
- Cabe en GPU consumer: sí, en RTX 5090 de 32 GB con la configuración de offload de PLE.
- Opciones de despliegue: vLLM (librería declarada), con soporte de compressed-tensors, Marlin y kernels para Blackwell y ROCm. No se mencionan llama.cpp, Ollama ni TGI en la información disponible.
- Latencia y throughput estimados: no disponibles.

## Comparativa con modelos similares

| Modelo | Backbone en disco | Backbone en GPU | PLE | SQNR media | Licencia | Tier de GPU |
|---|---|---|---|---|---|---|
| Cloudflare/clef-2 (BF16) | 105,84 GiB | ~67,69 GiB (+0,20 GiB head) | 38,15 GiB BF16 | Referencia | Apache-2.0 | 1× 96 GB o 2× 48/80 GB |
| IteraCompute/clef-2-NVFP4 | 43,64 GiB | 24,57 GiB (+0,20 GiB head) | 19,07 GiB FP8-E4M3 | 20,476 dB | Apache-2.0 | 1× 32 GB RTX 5090, 1× 40-48 GB A100/L40S |
| IteraCompute/clef-2-MXFP4 (este) | 42,70 GiB | 23,63 GiB (+0,20 GiB head) | 19,07 GiB FP8-E4M3 | 18,907 dB | Apache-2.0 | 1× 32 GB (Blackwell, Marlin, AMD ROCm) |

La variante NVFP4 ofrece mayor SQNR (20,476 dB frente a 18,907 dB) a cambio de un backbone ligeramente mayor (24,57 GiB frente a 23,63 GiB). La variante MXFP4 es un estándar abierto OCP y añade compatibilidad con AMD ROCm y Marlin. No se dispone de comparativas con otros modelos de la misma categoría fuera de la familia clef-2.

## Limitaciones y advertencias

- Sesgos conocidos: no se documentan sesgos específicos en la información disponible; al ser un modelo entrenado principalmente en inglés y chino, el rendimiento en otros idiomas puede ser inferior.
- Riesgo de alucinación: no se proporcionan datos específicos; como modelo generativo multimodal, existe riesgo inherente de alucinación, especialmente en tareas de visión.
- Limitaciones de contexto o idioma: la longitud de contexto no está disponible; el soporte multilingüe se declara para en, zh y multilingüe sin detalle de cobertura.
- Restricciones de licencia: Apache-2.0 permite uso comercial, pero conviene verificar las condiciones del modelo base Cloudflare/clef-2.
- Caveats para producción: la cuantización MXFP4 introduce una pérdida de fidelidad (SQNR media 18,907 dB, RMSE ~11,34 %); el joint schema head debe mantenerse en BF16 para probabilidades calibradas; la tabla PLE requiere offload a RAM/SSD para caber en 32 GB de VRAM; el modelo está orientado a vLLM y no se documentan alternativas de despliegue.
- El recuento de parámetros no está verificado y no debe inferirse el tamaño de pesos ni la VRAM a partir de él.

## Enlaces

- Hugging Face: https://huggingface.co/IteraCompute/clef-2-MXFP4
- Modelo base: https://huggingface.co/Cloudflare/clef-2
- Variante NVFP4: https://huggingface.co/IteraCompute/clef-2-NVFP4
- Colección HF de cuantizaciones FP4: https://huggingface.co/collections/IteraCompute/nvfp4-and-mxfp4-open-weight-quantizations-6b17b7402d966c3919ccd775
- Toolkit de cuantización: https://github.com/IteraCompute/qwen4-35b-a3b-quant
- Web de IteraCompute: https://iteracompute.com/models/
- IteraBot Desktop: https://iteracompute.com/harness/
