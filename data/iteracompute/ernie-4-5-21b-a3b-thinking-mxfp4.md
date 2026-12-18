# IteraCompute/ERNIE-4.5-21B-A3B-Thinking-MXFP4

## Resumen

ERNIE-4.5-21B-A3B-Thinking-MXFP4 es una cuantizacion en precision mixta OCP MXFP4 del modelo baidu/ERNIE-4.5-21B-A3B-Thinking, publicada por IteraCompute. El modelo base es un transformer MoE disperso de 28 capas con 21.000 millones de parametros totales y 3.000 millones activos, con 64 expertos enrutados y 2 expertos compartidos por capa MoE, especializado en razonamiento mediante cadena de pensamiento. La cuantizacion reduce el checkpoint de 40,66 GiB en BF16 a 12,65 GiB (-68,9 %), lo que permite desplegarlo en una unica GPU de 16-24 GB.

La relevancia de esta variante es que combina la eficiencia del formato MXFP4 (group_size=32 con escalas E8M0) con la preservacion nativa en BF16 de los modulos sensibles: las 28 capas de self-attention, los expertos compartidos, los routers MoE en FP32, los embeddings de 103.000 entradas, el lm_head y todas las RMSNorm. El resultado es un modelo de razonamiento de 21B que cabe en GPUs de consumo y de centro de datos, con soporte para vLLM, kernels Marlin en Hopper/Ampere, Blackwell y AMD ROCm.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer MoE disperso (Ernie4_5_MoeForCausalLM), 28 capas, 64 expertos enrutados + 2 compartidos por capa MoE |
| Parametros totales | 21.000 millones (21B) |
| Parametros activos | 3.000 millones (3B) |
| Longitud de contexto | no disponible |
| Tipos de cuantizacion | OCP MXFP4 con group_size=32 y escalas E8M0; modulos sensibles en BF16/FP32 nativo |
| Idiomas soportados | ingles, chino y multilingue |
| Licencia | Apache-2.0 |
| Formato de pesos | safetensors (compressed-tensors), 3 shards, 10.679 tensores |

## Arquitectura y entrenamiento

El modelo base es un transformer de mezcla de expertos con 28 capas y 64 expertos enrutados mas 2 expertos compartidos por cada capa MoE. El enrutamiento es disperso: solo se activan 3.000 millones de los 21.000 millones de parametros por token, lo que reduce el coste computacional de inferencia manteniendo la capacidad del modelo. Los routers MoE (mlp.gate) y el sesgo de correccion de puntuacion de expertos (moe_statics.e_score_correction_bias) se mantienen en FP32 nativo para no degradar la seleccion de expertos.

La cuantizacion MXFP4 de IteraCompute convierte 5.187 proyecciones elegibles a OCP MXFP4 con group_size=32, seleccionando escalas E8M0 potencia de dos mediante busqueda MSE de 3 candidatos por bloque. La fidelidad media medida es de 18,998 dB de SQNR (minimo 18,80 dB, RMSE aproximado del 11,22 %). Se preservan intactos en BF16 las 28 capas de self-attention, los expertos compartidos, los embeddings de 103.000 entradas, el lm_head y todas las RMSNorm. El build se genero desde el commit fijado 4341bb42644d5422859509fa25d41544c57181f8 del modelo base, con validacion estructural (scripts/validate_artifact.py), SHA256SUMS y quantization-run.json. No se dispone de informacion sobre el dataset de entrenamiento, el numero de tokens ni si se aplicaron tecnicas de RLHF o DPO en el modelo base.

## Capacidades

- Generacion de texto y razonamiento profundo mediante cadena de pensamiento (modo thinking, con etiquetas think).
- Razonamiento multi-paso y descomposicion de problemas complejos.
- Generacion y comprension de codigo.
- Razonamiento matematico.
- Capacidades multilingues, con especial solidez en ingles y chino.
- Soporte de conversaciones multi-turno (pipeline text-generation, tag conversational).
- No se documenta soporte de tool calling, function calling ni capacidades de vision o audio en la informacion disponible.

## Casos de uso

- Razonamiento matemático y resolución de problemas: el modo thinking permite al modelo generar cadenas de razonamiento extensas antes de dar la respuesta, adecuado para problemas de competicion o calculo simbolico en entornos con una sola GPU de 16-24 GB.
- Asistente de programacion local: con 3B parametros activos por token y 12,65 GiB de checkpoint, puede servir como copiloto de codigo en una RTX 4090 o RTX 5090, generando explicaciones y depurando errores sin depender de la nube.
- Analisis y resumen de documentos en ingles y chino: el soporte multilingue y la capacidad de razonamiento permiten procesar informes tecnicos o legales en ambos idiomas.
- Investigacion academica en IA: el checkpoint abierto bajo Apache-2.0 y la reproducibilidad del proceso de cuantizacion permiten estudiar el impacto de MXFP4 en modelos MoE de razonamiento.
- Despliegue en servidores con aceleracion AMD ROCm: la compatibilidad declarada con ROCm y kernels Marlin permite usar el modelo en infraestructura no-NVIDIA.
- Evaluacion comparativa de tecnicas de cuantizacion: al existir una variante gemela NVFP4 del mismo modelo base, sirve para medir la diferencia de fidelidad (18,998 dB frente a 20,441 dB) en tareas reales de razonamiento.
- Prototipado de agentes de razonamiento en local: aunque no se documenta tool calling, el modelo puede integrarse en pipelines de vLLM para tareas de planificacion y descomposicion de problemas.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible.

## Requisitos de hardware

- VRAM estimada para inferencia: 12,65 GiB de pesos (13,58 GB) mas overhead de KV cache y activaciones; el autor indica que cabe en una GPU de 16-24 GB.
- GPU recomendadas: RTX 5090, RTX 4090, L4 (16-24 GB); el checkpoint BF16 de referencia requiere L40S de 48 GB o A100 de 80 GB.
- Compatibilidad: NVIDIA Blackwell, Hopper/Ampere mediante kernels Marlin y AMD ROCm.
- Cabe en GPU de consumo: si, en RTX 4090 y RTX 5090 (16-24 GB).
- Opciones de despliegue: vLLM (libreria declarada), kernels Marlin para Ampere/Hopper, soporte Blackwell y ROCm. No se mencionan llama.cpp, Ollama ni TGI en la informacion disponible.
- Latencia y throughput: no disponible.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Formato | Licencia | GPU objetivo |
|---|---|---|---|---|---|
| IteraCompute/ERNIE-4.5-21B-A3B-Thinking-MXFP4 | 21B totales / 3B activos | no disponible | MXFP4 + BF16 sensible, 12,65 GiB | Apache-2.0 | 1x 16-24 GB (Blackwell, Marlin, ROCm) |
| IteraCompute/ERNIE-4.5-21B-A3B-Thinking-NVFP4 | 21B totales / 3B activos | no disponible | NVFP4 + BF16 sensible, 13,25 GiB | Apache-2.0 | 1x 16-24 GB (RTX 5090, 4090, L4) |
| baidu/ERNIE-4.5-21B-A3B-Thinking (BF16) | 21B totales / 3B activos | no disponible | BF16, 40,66 GiB | Apache-2.0 | 1x 48 GB L40S / 80 GB A100 |

La variante NVFP4 ofrece mayor fidelidad de reconstruccion (20,441 dB frente a 18,998 dB) gracias a group_size=16 y escalas FP8-E4M3, pero esta orientada a NVIDIA Blackwell. La variante MXFP4 sacrifica algo de fidelidad a cambio de compatibilidad cruzada con Blackwell, Hopper/Ampere mediante Marlin y AMD ROCm.

## Limitaciones y advertencias

- La cuantizacion MXFP4 introduce perdida de fidelidad en las proyecciones cuantizadas (SQNR medio de 18,998 dB, RMSE aproximado del 11,22 %), lo que puede degradar tareas de razonamiento muy sensible respecto al modelo BF16.
- El modelo base es de tipo thinking: genera cadenas de razonamiento extensas que aumentan la latencia y el consumo de tokens de salida.
- Riesgo de alucinacion inherente a los modelos de lenguaje, no cuantificado en la informacion disponible.
- La longitud de contexto no esta documentada en la ficha; no debe asumirse un valor concreto en produccion.
- Los idiomas principales son ingles y chino; el rendimiento en castellano no esta verificado.
- La licencia Apache-2.0 permite uso comercial, pero el modelo se distribuye sin garantias y la responsabilidad de validacion en produccion recae en el integrador.
- No se documenta soporte de tool calling ni function calling, lo que limita su uso directo en pipelines de agentes que dependan de esas capacidades.
- El repositorio tiene 0 descargas y 0 likes en el momento de la consulta; no hay evidencia publica de validacion por terceros.

## Enlaces

- Hugging Face (este modelo): https://huggingface.co/IteraCompute/ERNIE-4.5-21B-A3B-Thinking-MXFP4
- Modelo base: https://huggingface.co/baidu/ERNIE-4.5-21B-A3B-Thinking
- Variante NVFP4: https://huggingface.co/IteraCompute/ERNIE-4.5-21B-A3B-Thinking-NVFP4
- Coleccion de cuantizaciones FP4 de IteraCompute: https://huggingface.co/collections/IteraCompute/nvfp4-and-mxfp4-open-weight-quantizations-6b17b7402d966c3919ccd775
- Sitio de IteraCompute: https://iteracompute.com/models/
- IteraBot Desktop: https://iteracompute.com/harness/
