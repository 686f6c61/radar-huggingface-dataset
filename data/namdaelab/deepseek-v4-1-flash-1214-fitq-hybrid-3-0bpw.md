# NamdaeLAB/DeepSeek-V4.1-Flash-1214-FITQ-hybrid-3.0bpw

## Resumen

DeepSeek-V4.1-Flash-1214-FITQ-hybrid-3.0bpw es una cuantizacion modular del modelo base DeepSeek-V4.1-Flash-1214, publicada por NamdaeLAB. No es un modelo entrenado desde cero: se trata de un conjunto de 34 shards safetensors que contienen exclusivamente los expertos enrutados (routed experts) del modelo original, cuantizados con el formato FITQ 1.0 (SyAv) a una media de 3,02 bits por peso (bpw) en los expertos enrutados y aproximadamente 3,17 bpw en el modelo completo, excluyendo las tablas Engram alojadas en host.

El objetivo es reducir el peso del modelo para que quepa en un despliegue de 3 GPU de 80 GB con arquitectura sm_80 (por ejemplo, NVIDIA CMP 170HX 80GB) usando tensor parallelism TP3, con una huella verificada de 72,0 GiB por GPU y 631.026 tokens de cache KV. La cuantizacion emplea un esquema hibrido por capas: las capas sensibles conservan el MXFP4 nativo, las capas tardias de alta sensibilidad usan FITQ t3 a 3,0 bpw y las capas tempranas/intermedias usan FITQ 2.5d3.0. Los tensores no-expertos (atencion, shared experts, embeddings, head, vision, MTP) permanecen en FP8/BF16 del repositorio base.

Es relevante porque permite servir un modelo MoE de gran tamano en hardware de gama profesional antigua (sm_80) con vLLM, y porque su diseno modular es compatible tanto con la version oficial Base como con la version Uncensored del modelo, al modificar esta ultima solo tensores no-expertos.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | MoE (Mixture of Experts) transformer, con capas de atencion, shared experts, vision y DSpark MTP; 40 capas en total, 34 con expertos enrutados cuantizados |
| Parametros totales | no disponible |
| Parametros activos | no disponible |
| Longitud de contexto | no disponible (la cache KV verificada en TP3 es de 631.026 tokens con vision y MTP activados) |
| Tipos de cuantizacion | FITQ 1.0 SyAv t3 (3,0 bpw), FITQ 1.0 SyAv 2.5d3.0 (2,5/3,0 bpw), MXFP4 nativo (4,25 bpw), FP8/BF16 para no-expertos |
| Idiomas soportados | no disponible |
| Licencia | MIT |
| Formato de pesos | safetensors (34 shards + metadatos JSON de verificacion + quantization_config.json) |

## Arquitectura y entrenamiento

El modelo base es un MoE de DeepSeek con 40 capas, del cual 34 contienen expertos enrutados que aqui se cuantizan de forma independiente. La cuantizacion se realiza directamente desde los pesos MXFP4 oficiales de DeepSeek mediante dos tecnicas de calibracion: Fisher de dos lados H_out (128 x 2048 = 262.144 tokens, seed=0, expertos agrupados por secuencia, sumas divididas, mascara KL automatica con CE muestreada de 0,6936) y routed-blend H_in (256 x 2048 = 524.288 tokens, GEMM agrupado en BF16 sobre las 34 capas objetivo). El corpus de calibracion es default_calib.jsonl.gz de FITQ, tokenizado con el tokenizer 1214: 256 x 2048 = 524.288 tokens distribuidos en 21 dominios equilibrados.

El layout hibrido hyb6mx-14t3 reparte las capas en tres niveles: 6 capas sensibles (9, 24, 25, 26, 28, 29) mantienen el MXFP4 nativo sin tocar (4,25 bpw, ~6,75 GiB por shard); 14 capas tardias de alta sensibilidad (21, 22, 23, 27, 30-39) usan FITQ t3 con gate/up/down a 3,0 bpw (~4,8 GiB por shard); y 20 capas tempranas/intermedias (0-8, 10-20) usan FITQ 2.5d3.0 con gate/up a 2,5 bpw y down a 3,0 bpw (~4,3 GiB por shard). La busqueda de trellis usa effort=1x (keep=512 para t2p5, keep=128 para t3), damp=0.01, damp_out=1.0 y block_size=16. Cada shard se verifico con check_fitq_layer.py, con rt_max en torno a 1,16e-07-1,17e-07 y cero NaN/Inf. El hardware de cuantizacion fueron 4 GPU NVIDIA CMP 170HX 80GB (sm_80) y una RTX 5090 32GB (sm_120, hybrid_chol=True).

## Capacidades

- Generacion de texto autoregresiva en modo base (pipeline text-generation).
- Razonamiento y generacion de codigo heredados del modelo base DeepSeek-V4.1-Flash-1214 (no se detallan capacidades especificas en la informacion disponible).
- Soporte multimodal: el layout incluye tensores de vision (no-expertos en FP8/BF16) y DSpark MTP.
- Soporte de MTP (Multi-Token Prediction) integrado en el despliegue vLLM.
- Compatible con la version oficial Base y con la version Uncensored del modelo, al solo cuantizar expertos enrutados.
- Capacidades multilingues: no disponible.
- Tool calling / function calling: no disponible en la informacion proporcionada.

## Casos de uso

- Despliegue en infraestructura sm_80 de gama profesional: el modelo esta disenado para servirse en 3 GPU de 80 GB (CMP 170HX) con TP3 y 72,0 GiB por GPU, lo que permite ejecutar un MoE grande en hardware no-Ampere/Hopper con kernels vLLM especificos sm_80.
- Servicio de inferencia de contexto largo: la cache KV verificada de 631.026 tokens en TP3 con vision y MTP activados permite atender conversaciones o documentos extensos sin fragmentar el contexto.
- Sustitucion modular en pipelines existentes: al contener solo los expertos enrutados, los shards se pueden combinar con el checkpoint Base oficial o con la variante Uncensored sin reentrenar ni recuantizar los tensores no-expertos.
- Experimentacion con cuantizacion hibrida: util para investigadores que quieran comparar el impacto de MXFP4 nativo frente a FITQ t3 y FITQ 2.5d3.0 por capas en un MoE real.
- Evaluacion de vLLM sm_80: sirve como banco de pruebas para validar kernels de tensor parallelism TP3 y el soporte de vision y MTP en GPUs sm_80.
- Base para despliegues con requisitos de memoria ajustados: la media de 3,02 bpw en expertos enrutados reduce el peso del repo a 162,5 GB, frente a los pesos FP8/BF16 originales, y las tablas Engram (~189 GiB) se alojan en RAM de host o NVMe.
- Integracion en entornos de investigacion con licencia MIT: al heredar licencia MIT del modelo base, permite uso academico y comercial sin restricciones adicionales conocidas.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible.

## Requisitos de hardware

- VRAM estimada: 72,0 GiB por GPU en configuracion TP3 sobre 3 GPU de 80 GB (verificado con vLLM y sm_80).
- GPU recomendadas: 3 x NVIDIA CMP 170HX 80GB (sm_80) como configuracion de referencia; el hardware de cuantizacion incluyo tambien una RTX 5090 32GB (sm_120) para el paso hybrid_chol.
- Cabe en consumer GPU: no en configuracion completa; el repo pesa 162,5 GB y el despliegue verificado requiere 3 GPU de 80 GB. No se documenta una configuracion de una sola GPU consumer.
- Opciones de despliegue: vLLM (libreria declarada, con el preset ds41-flash-3x80gb v4 y kernels sm_80); no se mencionan llama.cpp, Ollama ni TGI.
- Cache KV: 631.026 tokens GPU con vision y DSpark MTP activados en TP3.
- Almacenamiento: las tablas Engram n-gram de las capas 1 y 14 (shards 47-48) se alojan en RAM de host / NVMe y ocupan aproximadamente 189 GiB.
- Latencia y throughput: no disponible.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Cuantizacion | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| DeepSeek-V4.1-Flash-1214-FITQ-hybrid-3.0bpw (este) | no disponible (MoE, 40 capas) | no disponible | FITQ 1.0 hibrido ~3,02 bpw en expertos | MIT | Hugging Face, vLLM |
| deepseek-ai/DeepSeek-V4.1-Flash-1214 (base oficial) | no disponible | no disponible | MXFP4 nativo + FP8/BF16 | MIT | Hugging Face |
| NamdaeLAB/DeepSeek-V4.1-Flash-1214-Uncensored-FITQ-hybrid-3.0bpw | no disponible | no disponible | FITQ 1.0 hibrido ~3,02 bpw | MIT | Hugging Face |
| OpenUncensored/DeepSeek-V4.1-Flash-1214-Uncensored | no disponible | no disponible | FP8/BF16 (modifica 124 tensores no-expertos) | no disponible | Hugging Face |

## Limitaciones y advertencias

- Es un repositorio de cuantizacion parcial: solo contiene los 34 shards de expertos enrutados; requiere combinar con el checkpoint Base o Uncensored para obtener un modelo servible completo.
- Las tablas Engram n-gram (~189 GiB) no estan incluidas y deben residir en RAM de host o NVMe, lo que anade requisitos de memoria del sistema fuera de la GPU.
- El despliegue verificado depende de kernels vLLM especificos para sm_80 del proyecto ds41-flash-3x80gb; en otras arquitecturas o versiones de vLLM el soporte no esta garantizado.
- La cuantizacion a ~3 bpw en expertos enrutados puede degradar la calidad frente al modelo base; no se publican benchmarks que cuantifiquen la perdida.
- No se dispone de informacion sobre sesgos, idiomas soportados ni riesgos de alucinacion especificos de esta cuantizacion.
- La licencia MIT del modelo base se hereda, pero conviene verificar las condiciones de los proyectos de terceros (FITQ, ds41-flash-3x80gb), tambien MIT segun la model card.
- El repo tiene 0 descargas y 0 likes en el momento de la consulta, y fue creado en diciembre de 2026; se trata de una publicacion reciente sin validacion comunitaria extensa.
- La variante Uncensored modifica 124 tensores no-expertos; su comportamiento y riesgos no estan documentados en esta ficha.

## Enlaces

- Hugging Face (este modelo): https://huggingface.co/NamdaeLAB/DeepSeek-V4.1-Flash-1214-FITQ-hybrid-3.0bpw
- Modelo base: https://huggingface.co/deepseek-ai/DeepSeek-V4.1-Flash-1214
- Variante Uncensored FITQ: https://huggingface.co/NamdaeLAB/DeepSeek-V4.1-Flash-1214-Uncensored-FITQ-hybrid-3.0bpw
- Modelo Uncensored base: https://huggingface.co/OpenUncensored/DeepSeek-V4.1-Flash-1214-Uncensored
- FITQ (formato y framework Fisher de dos lados): https://github.com/Morrowmake/fitq
- Preset 3x80GB y kernels vLLM sm_80: https://github.com/Mbelli1/ds41-flash-3x80gb
