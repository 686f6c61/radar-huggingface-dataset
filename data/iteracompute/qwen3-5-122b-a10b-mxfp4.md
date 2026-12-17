# IteraCompute/Qwen3.5-122B-A10B-MXFP4

## Resumen

IteraCompute/Qwen3.5-122B-A10B-MXFP4 es una cuantizacion de precision mixta en formato OCP MXFP4 del modelo multimodal Qwen3.5-122B-A10B, publicada por IteraCompute sobre el checkpoint base de Qwen (licencia Apache-2.0). El modelo original es un Mixture of Experts (MoE) multimodal de 122.000 millones de parametros totales y 10.000 millones activos, con 48 capas, 256 expertos enrutados y arquitectura hibrida que combina Gated DeltaNet con atencion completa. La cuantizacion reduce el peso de 232,99 GiB en BF16 a 74,37 GiB (-68,1 %), lo que permite ejecutar un modelo de esta escala en una sola GPU de 80-96 GB.

La relevancia practica es directa: el checkpoint original en BF16 exige al menos 4 GPU de 80 GB (o 2 H200 de 141 GB), mientras que esta variante MXFP4 cabe en una RTX PRO 6000 de 96 GB, una B200 o una GPU AMD ROCm (MI350X/MI355X), y puede servirse en Hopper (H100) y Ampere (A100) mediante Marlin W4A16 en vLLM. Solo se cuantizan los expertos enrutados (FusedMoE); el resto del modelo (atencion hibrida, vision, MTP, expertos compartidos, routers, embeddings y lm_head) permanece en BF16 nativo.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer MoE multimodal hibrida (Gated DeltaNet + atencion completa), 48 capas, 256 expertos enrutados, MTP |
| Parametros totales | 122B (segun nombre del modelo base; recuento no verificado) |
| Parametros activos | 10B (segun nombre del modelo base) |
| Longitud de contexto | no disponible |
| Tipos de cuantizacion | OCP MXFP4 (group_size=32, escalas E8M0 con busqueda MSE de 3 candidatos) en expertos enrutados; BF16 nativo en el resto; compatible con Marlin W4A16 |
| Idiomas soportados | en, zh, multilingual |
| Licencia | Apache-2.0 |
| Formato de pesos | safetensors (compressed-tensors), 18 shards, 2.045 tensores; 74,37 GiB (79,85 GB) |

## Arquitectura y entrenamiento

El checkpoint base Qwen3.5-122B-A10B emplea una arquitectura MoE multimodal con 48 capas que alternan entre capas Gated DeltaNet (atencion lineal) y capas de atencion completa, segun describe la model card de la cuantizacion. Incluye 256 expertos enrutados, 196 expertos compartidos y gates, 48 routers MoE, un modulo de vision (`model.visual.*`, 333 tensores) y cabezas MTP (multi-token prediction, 785 tensores). No se proporcionan en la informacion disponible datos sobre el numero de tokens de entrenamiento, la composicion del dataset ni si hubo fases de RLHF o DPO.

La innovacion de esta publicacion es la cuantizacion: los 24.576 slices de expertos enrutados se comprimen a MXFP4 con bloques de 32 pesos y una busqueda MSE de tres candidatos de escala E8M0 (`{E_base-1, E_base, E_base+1}`), obteniendo un SQNR medio de 19,150 dB (minimo 18,42 dB, RMSE aproximado del 11,03 %). El resultado son 57,38 GiB en expertos cuantizados mas 16,99 GiB en BF16 preservado. La model card menciona tambien etiquetas think para el modo de razonamiento del modelo base.

## Capacidades

- Generacion de texto y razonamiento multimodal (pipeline image-text-to-text).
- Razonamiento y modo de pensamiento (etiquetas think segun la model card).
- Generacion de codigo (tag `coding`).
- Entrada de imagen y texto combinados mediante el modulo de vision preservado en BF16.
- Capacidades multilingues (en, zh, multilingual).
- Prediccion multi-token (MTP) para decodificacion especulativa.
- Soporte de tool calling y function calling: no disponible en la informacion proporcionada.
- Soporte de agentes y razonamiento multi-paso: no disponible en la informacion proporcionada.

## Casos de uso

- Despliegue de un MoE de 122B en una unica GPU de 80-96 GB: con 74,37 GiB de pesos, permite servir el modelo en una RTX PRO 6000, B200 o MI350X sin repartir el checkpoint entre varias GPU, reduciendo la complejidad de infraestructura.
- Analisis de documentos con imagenes: el modulo de vision en BF16 permite procesar capturas, graficos o paginas escaneadas junto con texto en un mismo prompt, util para extraccion de datos de informes o facturas.
- Asistencia de programacion: el tag `coding` y el modo de razonamiento lo hacen adecuado para generacion y revision de codigo, aunque el soporte de tool calling no esta confirmado en la informacion disponible.
- Razonamiento multi-paso en produccion: las etiquetas think permiten activar cadenas de razonamiento para tareas de analisis, con MTP para acelerar la decodificacion.
- Atencion multilingue ingles-chino: los idiomas declarados (en, zh, multilingual) lo orientan a aplicaciones de traduccion, resumen y atencion al cliente en esos mercados.
- Migracion desde BF16 en clusters Hopper/Ampere: mediante Marlin W4A16 en vLLM se puede servir esta cuantizacion en H100 o A100 existentes, reduciendo el numero de GPU necesarias frente al checkpoint BF16.
- Evaluacion comparativa de cuantizaciones: sirve como referencia para medir el impacto de MXFP4 frente a NVFP4 (la variante hermana con SQNR de 20,773 dB) en tareas reales de vision y lenguaje.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible. La unica metrica de calidad reportada es la fidelidad de reconstruccion de la cuantizacion: SQNR medio de 19,150 dB (minimo 18,42 dB, RMSE aproximado del 11,03 %) para los pesos lineales cuantizados.

## Requisitos de hardware

- VRAM estimada para inferencia: 74,37 GiB (79,85 GB) solo en pesos; hay que sumar la cache KV y el overhead de activaciones, por lo que una GPU de 80 GB queda muy justa y se recomienda 96 GB o mas.
- GPU recomendadas: NVIDIA Blackwell (RTX PRO 6000 96 GB, B200) y AMD ROCm (MI350X/MI355X) de forma nativa; Hopper (H100) y Ampere (A100) mediante Marlin W4A16 en vLLM.
- GPU de consumo: no cabe en GPU de consumo (24 GB); el checkpoint BF16 exigiria 4x 80 GB o 2x H200 de 141 GB.
- Opciones de despliegue: vLLM (libreria declarada), con soporte compressed-tensors y Marlin W4A16; no se mencionan llama.cpp, Ollama ni TGI.
- Latencia y throughput estimados: no disponible.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Tamano en disco | SQNR / calidad | Licencia | Hardware minimo |
|---|---|---|---|---|---|---|
| Qwen/Qwen3.5-122B-A10B (BF16) | 122B totales / 10B activos | no disponible | 232,99 GiB | Referencia | Apache-2.0 | 4x 80 GB o 2x 141 GB |
| IteraCompute/Qwen3.5-122B-A10B-MXFP4 | 122B totales / 10B activos | no disponible | 74,37 GiB | 19,150 dB SQNR | Apache-2.0 | 1x 80-96 GB (Blackwell, Marlin, ROCm) |
| IteraCompute/Qwen3.5-122B-A10B-NVFP4 | 122B totales / 10B activos | no disponible | 77,74 GiB | 20,773 dB SQNR | Apache-2.0 | 1x 96 GB RTX PRO 6000 o 1x 80 GB H100 |

La variante NVFP4 ofrece mayor fidelidad (+1,5 dB de SQNR) gracias a bloques de 16 pesos y escalas FP8-E4M3, pero MXFP4 prioriza compatibilidad entre fabricantes (OCP) y margen de VRAM en GPU de 80 GB.

## Limitaciones y advertencias

- La cuantizacion introduce un error de reconstruccion medio del 11,03 % (RMSE) en los expertos enrutados; el impacto en tareas concretas no esta medido en la informacion disponible.
- La model card no reporta sesgos conocidos ni evaluaciones de alucinacion del modelo base.
- La longitud de contexto no se especifica; no se debe asumir un valor concreto.
- Los idiomas declarados son en, zh y multilingual; no hay confirmacion de rendimiento en castellano.
- El recuento de parametros no ha sido verificado por la plataforma; el tamano de 122B-A10B procede del nombre del modelo base.
- Aunque la licencia Apache-2.0 permite uso comercial, conviene revisar las condiciones del modelo base Qwen3.5-122B-A10B antes de desplegar en produccion.
- El soporte de tool calling y agentes no esta documentado en la informacion disponible.
- El repo tiene muy poca traccion (2 descargas, 0 likes) en el momento de la consulta; la validacion en produccion corre por cuenta del usuario.
- Servir el modelo requiere vLLM con soporte compressed-tensors; en H100/A100 el rendimiento dependera de la implementacion Marlin W4A16.

## Enlaces

- Hugging Face: https://huggingface.co/IteraCompute/Qwen3.5-122B-A10B-MXFP4
- Modelo base: https://huggingface.co/Qwen/Qwen3.5-122B-A10B
- Variante NVFP4: https://huggingface.co/IteraCompute/Qwen3.5-122B-A10B-NVFP4
- Coleccion de cuantizaciones FP4 de IteraCompute: https://huggingface.co/collections/IteraCompute/nvfp4-and-mxfp4-open-weight-quantizations-6b17b7402d966c3919ccd775
- Web de IteraCompute: https://iteracompute.com/models/
- IteraBot Desktop: https://iteracompute.com/harness/
