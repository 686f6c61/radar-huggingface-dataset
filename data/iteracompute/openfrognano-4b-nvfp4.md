# IteraCompute/OpenFrogNano-4B-NVFP4

## Resumen

OpenFrogNano-4B-NVFP4 es una cuantizacion en NVFP4 del modelo multimodal Tiiny/OpenFrogNano-4B, publicada por IteraCompute. Se trata de una version de pesos comprimidos con el formato `compressed-tensors` de vLLM, pensada para reducir el peso del modelo de 8,46 GiB (BF16) a 3,68 GiB, una reduccion del 56,5%. El modelo subyacente es un modelo compacto de 4.000 millones de parametros con arquitectura hibrida de atencion, disenado para tareas de generacion de texto y entrada imagen-texto (pipeline `text-generation`, tarea `image-text-to-text`).

El valor principal de esta version es la eficiencia en memoria: permite ejecutar un modelo multimodal de 4B en GPU de gama consumer o portatiles con 4-6 GB de VRAM, manteniendo los modulos sensibles (codificador de vision, compuertas DeltaNet y embeddings) en BF16/FP32 nativo. La cuantizacion solo afecta a 200 matrices lineales y conserva una reconstruccion de pesos con un SQNR medido de 20,456 dB.

Su relevancia actual radica en que es la primera cuantizacion NVFP4 publicada en Hugging Face para este modelo base, y en que utiliza el formato estandar `compressed-tensors`, compatible con vLLM a partir de la version 0.8.5. Esta orientada a despliegues en el borde (edge) y a entornos con restricciones de memoria.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer hibrido de atencion (`Qwen3_5ForConditionalGeneration`) con codificador de vision |
| Parametros totales | 4B (nominal, no verificado; recuento de parametros sin verificar) |
| Parametros activos | No disponible (no es un modelo MoE) |
| Longitud de contexto | 16.384 tokens (configuracion recomendada en vLLM con `--max-model-len 16384`) |
| Tipos de cuantizacion | NVFP4 (E2M1, grupo 16, escala de bloque FP8 E4M3 y escala global FP32, W4A16); modulos sensibles en BF16/FP32 |
| Idiomas soportados | Ingles (en) y chino (zh) |
| Licencia | Apache-2.0 |
| Formato de pesos | safetensors (1 shard, 3,68 GiB), formato `compressed-tensors` |

## Arquitectura y entrenamiento

El modelo base `Tiiny/OpenFrogNano-4B` es un `Qwen3_5ForConditionalGeneration` de 4B con arquitectura hibrida de atencion: combina mecanismos de atencion estandar con compuertas DeltaNet (`in_proj_a/b`, `conv1d`, `A_log`). Incluye un codificador de vision completo (`model.visual.*`) que le permite procesar entradas imagen-texto. El modelo base se publica bajo licencia Apache-2.0.

Esta version concreta no es un modelo entrenado desde cero, sino una cuantizacion realizada por IteraCompute sobre la revision `6d2660ad59487fbbef8dcf4d04ddcfb427e0f2af` del modelo base. La cuantizacion aplica NVFP4 a 200 matrices lineales (1,87 GiB empaquetados) mientras protege en BF16/FP32 1,81 GiB de modulos sensibles: el codificador de vision, las compuertas DeltaNet y los embeddings y normas. La reconstruccion de pesos se verifico con un SQNR medio de 20,456 dB (minimo 20,43 dB, RMSE equivalente del 9,49%) sobre 1.123 tensores de salida. No se dispone de informacion sobre datos de entrenamiento, numero de tokens, composicion del dataset ni uso de RLHF/DPO en la informacion disponible.

## Capacidades

- Generacion de texto conversacional y de proposito general (pipeline `text-generation`).
- Procesamiento multimodal de entrada imagen-texto (tarea `image-text-to-text`), con codificador de vision integrado.
- Razonamiento multi-turno en contexto conversacional, con ventana de hasta 16.384 tokens.
- Capacidad multilingue limitada a ingles y chino.
- Soporte de tool calling / function calling: no disponible en la informacion proporcionada.
- Soporte de agentes y razonamiento multi-paso: no disponible en la informacion proporcionada.
- Modo de razonamiento explicito (etiquetas think): no disponible en la informacion proporcionada.
- Capacidades de audio: no disponible; aunque la model card menciona "vision/audio/state-gate/embedding modules", no se explicita soporte de audio en la API ni en los tags.

## Casos de uso

- Despliegue en portatiles y GPU de borde: el modelo cuantizado ocupa 3,68 GiB en disco y esta pensado para GPU de 4-6 GB, por lo que permite inferencia local en portatiles con GPU integrada o dedicada de gama media.
- Asistente multimodal local: al incluir codificador de vision, puede responder preguntas sobre imagenes en un entorno sin conexion a la nube, con contexto conversacional de hasta 16.384 tokens.
- Atencion al cliente multilingue ingles-chino: el soporte de ambos idiomas permite gestionar conversaciones multi-turno en entornos con usuarios de habla inglesa y china.
- Prototipado rapido con vLLM: el formato `compressed-tensors` se sirve directamente con `vllm serve`, lo que facilita levantar un endpoint compatible con la API de OpenAI para pruebas y validacion.
- Integracion en pipelines de generacion de codigo y texto: al ser un modelo de `text-generation`, puede integrarse como componente de generacion en aplicaciones de procesamiento de lenguaje natural en memoria reducida.
- Validacion de cuantizacion NVFP4 en Blackwell/Hopper: sirve como caso de prueba para evaluar el rendimiento de kernels W4A16 Marlin y NVFP4 en hardware NVIDIA moderno antes de desplegar modelos mayores.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible. El campo `model-index` del autor esta vacio (`results: []`) y la model card indica explicitamente que no se afirma un nivel de precision a nivel de tarea mas alla del modelo base original. La unica metrica publicada es la fidelidad de reconstruccion de pesos:

| Metrica | Valor |
|---|---|
| SQNR medio de reconstruccion de pesos | 20,456 dB |
| SQNR minimo | 20,43 dB |
| RMSE equivalente | 9,49% |
| Tensores de salida evaluados | 1.123 |
| Huella en disco (BF16 original) | 8,46 GiB (9,08 GB) |
| Huella en disco (NVFP4) | 3,68 GiB (3,95 GB) |
| Reduccion | 56,5% |

## Requisitos de hardware

- VRAM estimada para inferencia: aproximadamente 3,95 GB de pesos mas la cache KV; la model card indica que encaja comodamente en GPU de 4-6 GB con margen para cache KV.
- GPU recomendadas: 1x GPU de borde de 4-6 GB o portatil con GPU dedicada; los kernels NVFP4 W4A16 Marlin estan orientados a arquitecturas NVIDIA Blackwell/Hopper.
- Cabe en GPU consumer: si, en el rango de 4-6 GB de VRAM; no se especifican modelos concretos (RTX 4090, etc.) en la informacion disponible.
- Opciones de despliegue: vLLM >= 0.8.5 con `transformers>=4.53.0` y `compressed-tensors`; ejemplo de comando `vllm serve IteraCompute/OpenFrogNano-4B-NVFP4 --dtype bfloat16 --max-model-len 16384 --gpu-memory-utilization 0.90`. Compatibilidad con llama.cpp, Ollama o TGI: no disponible.
- Latencia y throughput: no disponible en la informacion proporcionada.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Cuantizacion | Licencia | Rendimiento |
|---|---|---|---|---|---|
| OpenFrogNano-4B-NVFP4 (este) | 4B (nominal) | 16.384 | NVFP4 (compressed-tensors, W4A16) | Apache-2.0 | SQNR 20,456 dB; sin benchmarks de tarea |
| OpenFrogNano-4B-MXFP4 (IteraCompute) | 4B (nominal) | 16.384 | MXFP4 (compressed-tensors) | Apache-2.0 | No disponible en la informacion proporcionada |
| Tiiny/OpenFrogNano-4B (base, BF16) | 4B (nominal) | 16.384 | Sin cuantizar (BF16) | Apache-2.0 | No disponible |

Al no existir benchmarks de tarea publicados para esta variante, la comparativa se limita a parametros, contexto, licencia y formato de cuantizacion.

## Limitaciones y advertencias

- No hay benchmarks de tarea publicados: la model card indica que no se afirma ningun resultado de precision a nivel de tarea mas alla del modelo base. Es necesario evaluar en el hardware y carga de trabajo de destino antes de produccion.
- Riesgo de alucinacion: no cuantificado en la informacion disponible; aplican las limitaciones generales de un modelo de 4B.
- La cuantizacion introduce distorsion en los pesos (RMSE equivalente del 9,49%), que puede afectar tareas sensibles a precision numerica.
- Idiomas limitados a ingles y chino; no se declara soporte de castellano u otros idiomas.
- Licencia Apache-2.0 heredada del modelo base: permite uso comercial, pero sin garantia explicita.
- El campo de parametros figura como no verificado por el propio autor; no se debe inferir VRAM o tamano a partir de el.
- Dependencia de vLLM >= 0.8.5 y de kernels NVFP4/Marlin: la inferencia en hardware no soportado requerira otro runtime o de-cuantizacion.
- El repositorio tiene 0 descargas y 0 likes en el momento de la consulta, sin historial de validacion por terceros.
- Nota sobre la model card: contiene menciones a servicios externos de pago (API de IteraCompute) y a una fente de cobro con recargo del 8%; esto no afecta a la licencia pero conviene considerarlo si se consulta la documentacion original.

## Enlaces

- Hugging Face: https://huggingface.co/IteraCompute/OpenFrogNano-4B-NVFP4
- Modelo base: https://huggingface.co/Tiiny/OpenFrogNano-4B
- Edicion MXFP4: https://huggingface.co/IteraCompute/OpenFrogNano-4B-MXFP4
- Coleccion de modelos de IteraCompute: https://huggingface.co/IteraCompute/collections
- Hub de IteraCompute: https://huggingface.co/IteraCompute
- Plataforma de modelos de IteraCompute: https://iteracompute.com/models/
- IteraBot Desktop: https://iteracompute.com/harness/
- IteraBot en Microsoft Store: https://apps.microsoft.com/detail/9MT45W3LQC6N
- Repositorio compressed-tensors: https://github.com/vllm-project/compressed-tensors
