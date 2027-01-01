# IteraCompute/Uni-Merge-Qwen3.5-9B-General-10in1-NVFP4

## Resumen
Uni-Merge-Qwen3.5-9B-General-10in1-NVFP4 es una cuantizacion en formato NVFP4 (compressed-tensors) del modelo multimodal Uni-Merge-Qwen3.5-9B-General-10in1 de inclusionAI, publicada por IteraCompute. El modelo base es un transformer hibrido de 9B (Gated DeltaNet + atencion completa) que fusiona diez checkpoints de dominio general y pertenece a la clase Qwen3_5ForConditionalGeneration. La cuantizacion reduce los pesos de 17,98 GiB a 8,73 GiB (-51,5 %), manteniendo en BF16/FP32 los modulos sensibles (codificador visual, cabeza especulativa MTP, gates de DeltaNet, embeddings y normas). Segun la model card, es la primera cuantizacion NVFP4 compressed-tensors de este modelo publicado, con el objetivo de ejecutarlo en una unica GPU de consumo de 8-12 GB mediante vLLM con pesos W4A16 (Marlin/Blackwell). Los parametros numericos detallados (totales y activos) no se declaran en la informacion disponible.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer hibrido: Gated DeltaNet + atencion completa (Qwen3_5, multimodal VLM) |
| Parametros totales | No disponible (el recuento de parametros del hub no esta verificado; la model card solo indica "9B" en el nombre) |
| Parametros activos | No disponible (no se indica si es MoE) |
| Longitud de contexto | No disponible (el ejemplo de despliegue usa --max-model-len 16384) |
| Tipos de cuantizacion | NVFP4 (E2M1, grupo 16, escala de bloque FP8 E4M3 + escala global FP32), W4A16; 200 matrices lineales cuantizadas, 5,11 GiB en BF16/FP32 preservados |
| Idiomas soportados | Ingles (en) y chino (zh) |
| Licencia | Apache-2.0 (heredada del modelo base) |
| Formato de pesos | safetensors (compressed-tensors), 2 shards, 9,4 GB de repo (8,73 GiB de pesos) |

## Arquitectura y entrenamiento
La arquitectura es un modelo multimodal VLM basado en Qwen3_5 (clase Qwen3_5ForConditionalGeneration) con una combinacion de mecanismos: capas de Gated DeltaNet (lineales/estado recurrente) alternadas con atencion completa clasica, mas un codificador visual (model.visual.*); la model card tambien menciona modulos de audio entre los protegidos, aunque no se detalla su presencia. El modelo base se obtiene mediante model merging de 10 checkpoints de dominio general, y la version publicada por IteraCompute es una cuantizacion solo de pesos (weight-only) en dos niveles, NVFP4 con escala de bloque FP8 y escala global FP32, aplicada a 200 matrices lineales (3,62 GiB empaquetados). Los datos de entrenamiento originales (numero de tokens, composicion del dataset, uso de RLHF/DPO) no estan disponibles en la informacion proporcionada. Como innovaciones tecnicas del proceso de cuantizacion, la card destaca la proteccion de modulos sensibles (codificador visual, cabeza especulativa MTP, gates de DeltaNet, embeddings, lm_head y normas) que permanecen en BF16/FP32, y una verificacion de integridad (SHA256SUMS, cero valores NaN/Inf, divisibilidad de grupos y formas de las escalas). El SQNR medio medido de reconstruccion de pesos es 20,469 dB (minimo 20,44 dB; RMSE equivalente 9,47 %), calculado sobre 1.175 tensores de salida frente a la revision upstream `4333adf6`.

## Capacidades
- Generacion de texto conversacional e instrucciones (pipeline image-text-to-text).
- Procesamiento multimodal imagen + texto, con codificador visual propio.
- Capacidades de razonamiento y codigo propias del modelo base Qwen3.5, aunque no se documentan benchmarks especificos en esta ficha.
- Compatible con tool calling / function calling si el modelo base y la plantilla de chat de Qwen3.5 lo soportan (no se detalla explicitamente en la informacion disponible).
- Soporte de agentes y razonamiento multi-paso a traves de la plantilla conversacional de Qwen3.5 (no detallado).
- Multilingue limitado a ingles y chino.
- Cabeza especulativa MTP (multi-token prediction) presente y mantenida en BF16 para decodificacion especulativa.
- Ejecucion via vLLM con `--dtype bfloat16`, compatible con activaciones de 16 bits y pesos NVFP4.
- No se documenta modo thinking ni audio en esta cuantizacion concreta (el codificador visual si esta protegido).

## Casos de uso
- Despliegue en GPU de consumo 8-12 GB: la cuantizacion deja los pesos en 8,73 GiB y mantiene el codificador visual en BF16, lo que permite servir un VLM de 9B en una RTX 4070, RTX 3090 o similar con vLLM.
- Asistente multimodal de escritorio: integrable en un asistente local (por ejemplo IteraBot Desktop) para consultas imagen-texto con bajo consumo de VRAM.
- Atencion al cliente con imagenes: gestionar conversaciones multi-turno donde el usuario adjunta capturas o documentos escaneados, usando el codificador visual y la ventana de contexto configurada en vLLM (16384 en el ejemplo).
- Automatizacion documental: extraccion de informacion de imagenes (facturas, tickets, formularios) en pipelines internos que requieren inferencia local sin salida a la nube.
- Evaluacion comparativa de cuantizacion: utilizar el modelo cuantizado como referencia para medir degradacion SQNR y comportamiento downstream frente al BF16 de inclusionAI en un benchmark propio.
- Servicio de inferencia en produccion con vLLM: usar `vllm serve` con `--gpu-memory-utilization 0.90` para ofrecer un endpoint compatible con la API de OpenAI en un contenedor con una unica GPU.
- Experimentos de razonamiento especulativo: aprovechar la cabeza MTP en BF16 para acelerar la decodificacion especulativa en vLLM (si la version instalada lo soporta).
- Prototipado academico: investigaciones sobre cuantizacion FP4 en VLMs con licencia Apache-2.0, sin restricciones de uso comercial.

## Benchmarks y rendimiento
No se han publicado resultados de benchmarks en la informacion disponible. La model card no declara resultados de tarea (MMLU, HumanEval, GSM8K ni equivalentes) y el model-index devuelve una lista vacia. El unico dato cuantitativo es el SQNR de reconstruccion de pesos (20,469 dB de media, minimo 20,44 dB, RMSE equivalente 9,47 %) y la reduccion de tamano (-51,5 %, de 17,98 GiB a 8,73 GiB).

## Requisitos de hardware
- VRAM estimada de pesos: 8,73 GiB para el checkpoint NVFP4 (2 shards). Con margen para cache KV, activaciones y buffers, la model card apunta a 8-12 GB por GPU.
- GPU recomendadas: orientado a GPU de consumo de 8-12 GB (RTX 4070/4070 Ti, RTX 3080, RTX 3090). En el ambito profesional, funciona en A100, H100, L4 y L40S, aunque no es la intencion de esta version.
- Cabe en GPU de consumo: si, segun la card, en una unica GPU de 8-12 GB (con --max-model-len 16384 y --gpu-memory-utilization 0.90).
- Opciones de despliegue: vLLM >= 0.8.5 con transformers >= 4.53.0 y compressed-tensors; activaciones W4A16 (Marlin/Blackwell). Llama.cpp, Ollama o TGI no se mencionan como compatibles en la informacion disponible.
- Latencia y throughput: no disponibles. La inclusion de la cabeza MTP en BF16 sugiere soporte de decodificacion especulativa, pero no hay cifras publicadas.
- La cuantizacion NVFP4 requiere kernels compatibles (Marlin / Blackwell); el rendimiento y la correccion dependen de la version de vLLM y de la GPU.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Cuantizacion | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| IteraCompute/Uni-Merge-Qwen3.5-9B-General-10in1-NVFP4 | 9B (no verificado) | No disponible (ejemplo 16384) | NVFP4 compressed-tensors (8,73 GiB) | Apache-2.0 | HF, vLLM |
| inclusionAI/Uni-Merge-Qwen3.5-9B-General-10in1 (BF16) | 9B | No disponible | BF16 (17,98 GiB) | Apache-2.0 | HF, transformers/vLLM |
| IteraCompute/Uni-Merge-Qwen3.5-9B-General-10in1-MXFP4 | 9B | No disponible | MXFP4 compressed-tensors | Apache-2.0 | HF |
| Qwen3.5-9B (si existe como version oficial de Alibaba con codigo abierto) | 9B | No disponible | BF16, FP8, FP4 | No disponible en esta informacion | No disponible en esta informacion |

No hay dato de benchmarks que permita comparar calidad entre variantes. La unica diferencia cuantificada es de huella de pesos (8,73 GiB NVFP4 frente a 17,98 GiB BF16) y de perfiles de precision preservada.

## Limitaciones y advertencias
- El recuento de parametros del hub no esta verificado; no se debe inferir tamano de pesos ni VRAM adicionala partir de el.
- La model card no declara resultados de evaluacion de tarea: el SQNR de 20,47 dB solo mide fidelidad de reconstruccion de pesos, no calidad downstream. Es obligatorio evaluar en el workload objetivo antes de produccion.
- Idiomas limitados a ingles y chino; no se garantiza rendimiento en castellano u otros idiomas.
- La cuantizacion NVFP4 depende de kernels especificos (Marlin/Blackwell) y de vLLM >= 0.8.5; versiones anteriores pueden cargar el modelo pero no ejecutarlo correctamente.
- El codificador visual esta protegido en BF16, lo que implica que el consumo real puede superar la estimacion de 8-12 GB segun longitud de contexto y numero de imagenes.
- No se documentan sesgos, riesgos de alucinacion especificos, ni detalles de datos de entrenamiento del modelo base.
- La licencia Apache-2.0 permite uso comercial, pero se hereda del modelo base y de sus dependencias (codigo de vLLM, compressed-tensors), que deben cumplirse.
- El modelo tiene 0 descargas y 0 likes en el momento de la ficha; es una publicacion reciente sin validacion comunitaria.
- El enlace de la model card incluye un aviso de que la compra en la API externa de IteraCompute puede conllevar un cargo de servicio del 8 % no reembolsable; no afecta al uso del checkpoint descargado.

## Enlaces
- Hugging Face: https://huggingface.co/IteraCompute/Uni-Merge-Qwen3.5-9B-General-10in1-NVFP4
- Modelo base: https://huggingface.co/inclusionAI/Uni-Merge-Qwen3.5-9B-General-10in1
- Revision upstream fijada: 4333adf66573d4010a9ef2e5d5f164a947b1a7d5
- Variante MXFP4: https://huggingface.co/IteraCompute/Uni-Merge-Qwen3.5-9B-General-10in1-MXFP4
- Hub de IteraCompute: https://huggingface.co/IteraCompute
- Coleccion de modelos FP4/FP8: https://huggingface.co/IteraCompute/collections
- Plataforma de API: https://iteracompute.com/models/
- Repositorio compressed-tensors: https://github.com/vllm-project/compressed-tensors
- Fichero de integridad: SHA256SUMS (en el repositorio del modelo)
