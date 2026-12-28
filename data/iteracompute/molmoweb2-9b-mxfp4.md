# IteraCompute/MolmoWeb2-9B-MXFP4

## Resumen
MolmoWeb2-9B-MXFP4 es una version cuantizada en OCP MXFP4 del modelo multimodal allenai/molmoweb2_9B de Ai2, orientado a agentes web y computer-use. Lo publica IteraCompute, que aplica cuantizacion de 4 bits con escala E8M0 compartida por grupos de 32 elementos, manteniendo en BF16 las capas sensibles (encoder visual, proyecciones recurrentes DeltaNet, embeddings y normalizacion). El problema que resuelve es el despliegue de un VLM de 9B para automatizacion de navegador y lectura de pantalla en una unica GPU de 12-16 GB, con soporte en Blackwell, Ampere/Ada/Hopper (Marlin W4A16) y AMD ROCm.

El modelo base es un VLM conversacional con arquitectura hibrida DeltaNet y atencion completa sobre Qwen3.5-9B, entrenado con RL para tareas de agente web. El repositorio ocupa 8.7 GB y comprime los pesos BF16 de 17.53 GiB a 8.07 GiB (-53.9%), con una SQNR media medida de 18.934 dB. La relevancia actual reside en que facilita inferencia local de un agente visual especializado en entornos de navegador sin perder las capas criticas para la percepcion de interfaces.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer hibrido DeltaNet (Gated DeltaNet) + atencion completa; VLM con encoder visual ViT de 27 bloques y merger |
| Parametros totales | 9B (denominacion del modelo base; recuento exacto no disponible) |
| Parametros activos | No disponible (no es MoE segun la informacion disponible) |
| Longitud de contexto | No disponible (el ejemplo de vLLM usa --max-model-len 16384) |
| Tipos de cuantizacion | OCP MXFP4 (E2M1, group_size=32, escala E8M0 seleccionada por busqueda MSE de 3 candidatos) con compressed-tensors; pesos no cuantizados en BF16 |
| Idiomas soportados | en, zh |
| Licencia | Apache-2.0 |
| Formato de pesos | safetensors (compressed-tensors), conversacional, pipeline image-text-to-text |

## Arquitectura y entrenamiento
El modelo es una cuantizacion del upstream allenai/molmoweb2_9B, fijado al commit 3ac133fbd2e9c3393f4ab51f6cf4d99368609883. La arquitectura combina capas de Gated DeltaNet, con estado recurrente, y capas de atencion completa, lo que reduce el coste de atencion en secuencias largas propias de trayectorias de agente. La parte visual comprende un ViT de 27 bloques seguido de un merger que proyecta a la dimension del modelo de lenguaje. El modelo base fue desarrollado por Ai2 con entrenamiento por refuerzo (RL) para tareas de agente web multimodal y fuentes abiertas, segun la informacion disponible.

La cuantizacion de IteraCompute afecta a 200 matrices lineales del decoder (32 capas hibridas, 3.42 GiB empaquetados) usando OCP MXFP4 con grupo de 32 elementos y exponente compartido E8M0. Se mantienen en BF16 4.65 GiB de pesos sensibles: el ViT y el merger, las puertas recurrentes de DeltaNet (in_proj_a/b, conv1d, A_log, dt_bias), embed_tokens, lm_head y todas las normalizaciones. La reconstruccion de pesos presenta una SQNR media de 18.934 dB (minima 18.23 dB, RMSE equivalente 11.30%), medida sobre 960 tensores de salida. No se detalla el dataset de entrenamiento original ni el proceso de RLHF/DPO en la informacion proporcionada.

## Capacidades
- Generacion de texto y conversacion multimodal (entrada imagen-texto, salida texto).
- Percepcion de capturas de pantalla e interfaces web para computer-use y browser automation.
- Razonamiento multi-paso orientado a agentes: planificacion y ejecucion de acciones de navegador a partir de instrucciones en lenguaje natural.
- Comprension de instrucciones y paginas en ingles y chino.
- Soporte de tool calling y function calling: no confirmado explicitamente en la informacion disponible.
- Modo thinking o etiquetas think: no confirmado en la informacion disponible.
- Capacidades de audio o vision dinamica: no disponible.

## Casos de uso
- Automatizacion de tareas en navegador: el modelo interpreta capturas de pantalla y decide clics, escritura y navegacion; su arquitectura hibrida DeltaNet permite manejar historiales largos de observaciones de pantalla.
- Generacion de codigo de scraping asistido por interfaz visual: el agente localiza selectores y campos observando la pagina renderizada, util cuando la estructura DOM es dinamica.
- Rellenado de formularios en procesos administrativos: el modelo lee pantallas y transcribe datos verificados, adecuado por la precision en percepcion de texto de UI del VLM base.
- Testing de interfaces y QA visual: deteccion de regresiones de layout mediante inspeccion de capturas comparativas, usando el modelo como criterio de validacion.
- Asistente de accesibilidad: descripcion y localizacion de elementos de interfaz mal etiquetados, aplicando la capacidad multimodal en tiempo real.
- Agentes de soporte en extranet o ERP legacy: interaccion con aplicaciones sin API, donde el modelo traduce instrucciones a secuencias de acciones.
- Operacion en GPU consumer: al ocupar 8.07 GiB en MXFP4, puede ejecutarse en un portatil con RTX de 12-16 GB para desarrollo local de agentes de navegador.

## Benchmarks y rendimiento
No se han publicado resultados de benchmarks en la informacion disponible. El model-index del autor aparece con lista de resultados vacia. La unica metrica publicada es la fidelidad de la cuantizacion: SQNR media de 18.934 dB (minima 18.23 dB) en la reconstruccion de los 960 tensores cuantizados frente al modelo BF16 original.

## Requisitos de hardware
- VRAM de inferencia: peso cuantizado de 8.07 GiB (2 shards); operativa en GPU de 12-16 GB segun el autor, con FP16/BF16 para capas protegidas (4.65 GiB en BF16).
- GPU compatibles: Blackwell (SM100+) con MXFP4 nativo; Ampere, Ada y Hopper mediante Marlin W4A16; AMD ROCm.
- GPU consumer: si, en tarjetas NVIDIA con 12-16 GB o superior y en AMD equivalentes compatibles con ROCm.
- Despliegue: vLLM >= 0.8.5 con transformers >= 4.53.0 y compressed-tensors; el autor publica el comando de servicio con --max-model-len 16384 y --gpu-memory-utilization 0.90.
- Latencia y throughput: no disponibles.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Cuantizacion | Licencia | Estado |
|---|---|---|---|---|---|
| IteraCompute/MolmoWeb2-9B-MXFP4 | 9B | No disponible | OCP MXFP4 (compressed-tensors) | Apache-2.0 | Publicado 2026-12-28 |
| allenai/molmoweb2_9B (upstream) | 9B | No disponible | BF16 | Apache-2.0 | Referencia original |
| IteraCompute/MolmoWeb2-9B-NVFP4 | 9B | No disponible | NVFP4 (edicion del mismo autor) | Apache-2.0 | Alternativa en FP4 |

Los datos de contexto y rendimiento del upstream no se detallan en la informacion disponible. No se han identificado otros modelos comparables en la informacion proporcionada.

## Limitaciones y advertencias
- La cuantizacion introduce una perdida de fidelidad de pesos de 11.30% RMSE equivalente; puede afectar a tareas visuales delicadas.
- El modelo solo cubre ingles y chino; no hay soporte declarado para castellano.
- Riesgo de alucinacion en la interpretacion de pantallas densas o texto pequeno; no hay evidencia de mitigacion especifica en la informacion disponible.
- ViT, puertas DeltaNet, embeddings y lm_head se mantienen en BF16, por lo que el ahorro memoriatico no es lineal y el requisito minimo real ronda los 12 GB.
- No hay benchmarks oficiales publicados que confirmen la calidad del modelo cuantizado frente al original.
- Requiere constraints de version de vLLM y transformers; el uso fuera de vLLM con compressed-tensors no esta documentado aqui.
- La licencia Apache-2.0 permite uso comercial, pero debe respetarse la atribucion del upstream allenai/molmoweb2_9B.
- Repositorio con 0 descargas y 0 likes en el momento de la consulta: sin validacion de la comunidad.

## Enlaces
- Modelo en Hugging Face: https://huggingface.co/IteraCompute/MolmoWeb2-9B-MXFP4
- Modelo base: https://huggingface.co/allenai/molmoweb2_9B
- Edicion NVFP4: https://huggingface.co/IteraCompute/MolmoWeb2-9B-NVFP4
- Coleccion de cuantizaciones FP4/FP8: https://huggingface.co/collections/IteraCompute/nvfp4-and-mxfp4-open-weight-quantizations-6b17b7402d966c3919ccd775
- Nota de reproduccion en Colab: https://colab.research.google.com/github/IteraCompute/qwen4-35b-a3b-quant/blob/main/notebooks/47_colab_molmoweb2_9b_nvfp4_mxfp4.ipynb
- Repositorio compressed-tensors: https://github.com/vllm-project/compressed-tensors
- Plataforma IteraCompute: https://iteracompute.com/
- IteraBot Desktop: https://iteracompute.com/harness/
- Microsoft Store (IteraBot): https://apps.microsoft.com/detail/9MT45W3LQC6N
