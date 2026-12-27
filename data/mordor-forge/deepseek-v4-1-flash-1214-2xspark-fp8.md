# mordor-forge/DeepSeek-V4.1-Flash-1214-2xSpark-FP8

## Resumen

DeepSeek-V4.1-Flash-1214-2xSpark-FP8 es un empaquetado pre-cuantizado del modelo DeepSeek-V4.1-Flash-1214 (desarrollado por DeepSeek) publicado por el usuario mordor-forge en Hugging Face. El modelo base es un Mixture-of-Experts (MoE) de 552.000 millones de parametros totales con arquitectura Causal Encoder-Decoder asimetrica, disenado para generacion de texto con hasta 8.000 millones de parametros activos en prefill y 16.000 millones en decode. Este repositorio no contiene el modelo original, sino una version optimizada para servir en un cluster de dos NVIDIA DGX Spark (GB10, sm_121) con 128 GiB de memoria unificada cada uno.

La principal innovacion del empaquetado es el uso de una cuantizacion denominada Direct-FP8 (formato E4M3) junto con codigos de libro personalizados TFQ3 (TensorFold 3-bit-class codebook) y EXL3 para capas densas y de atencion. El autor aclara explicitamente que "FP8" no implica almacenamiento denso de 8 bits (que requeriria 514,1 GiB solo para los pesos y 703,2 GiB contando las tablas Engram), sino computacion Direct-FP8 desde codebooks cuantizados, con un total activo residente de 169,0 GiB en los dos nodos y una media efectiva de 2,63 bits por peso (bpw). El contexto nativo es de 1.048.576 tokens (1M) y no se poda el enrutamiento MoE (router top_p = 1.0).

El paquete incluye caches de rango TP2 preconstruidas para evitar el paso de compilacion offline, lo que reduce la friccion de despliegue en entornos de memoria unificada limitada. Es relevante ahora porque demuestra que un MoE de mas de 500.000 millones de parametros puede servirse con contexto de 1M en hardware de escritorio-class (DGX Spark), abriendo la puerta a inferencia local/on-premise de modelos de frontera.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | MoE Causal Encoder-Decoder asimetrica; 40 capas base (L00-L39) con profundidades de bucle D=1/2/3 que corresponden a 40L/52L/64L visitas de capa |
| Parametros totales | ~552.000 millones (552B); incluye 189,12 GiB de tablas Engram N-gram almacenadas externamente |
| Parametros activos | ~8B en prefill / ~16B en decode |
| Longitud de contexto | 1.048.576 tokens (1M nativo) |
| Tipos de cuantizacion | Direct-FP8 (E4M3) sobre TFQ3 (2.56 bpw MoE), EXL3 para densas/atencion/cabezas y capas L20-L22, Meta FAIR E-Means 4-bit en W_down de L18-L19 y L35-L38, LDLQ 4-bit en L39; media efectiva ~2.63 bpw |
| Idiomas soportados | no disponible |
| Licencia | other (mit-and-apache-2.0 segun el modelo) |
| Formato de pesos | safetensors + formatos propios .fp8.tffpw y caches binarias EXL3 (libreria tensorfold) |

## Arquitectura y entrenamiento

El modelo base DeepSeek-V4.1-Flash-1214 emplea una arquitectura MoE asimetrica Causal Encoder-Decoder con 40 capas base (L00-L39) y profundidades de recurrencia configurables (D=1, 2 o 3) que corresponden a 40, 52 o 64 visitas de capa efectivas. Integra 37 capas MoE con 384 expertos enrutados y un experto compartido fusionado de 5 bits (etiqueta @384). Ademas incluye un indexador de atencion y tablas Engram N-gram de 189,12 GiB que se transmiten desde NVMe local en lugar de residir en memoria GPU. El repositorio empaqueta los pesos con diferentes precisiones segun la criticidad de la capa: 28 capas base a (2,3) - 2 bits en gate/up y 3 bits en down -, L15 y L30 a (3,3), y L18-L19, L35-L38 y L39 a (3,4) con centroides E-Means o LDLQ de 4 bits en W_down. El paquete incluye un adaptador de recurrencia de 3 profundidades (sushi-dsv41-loop-v1) y un rescorer de arbol LiteTree-DSpark en BF16.

No se dispone de informacion en el repositorio sobre el numero de tokens de entrenamiento, la composicion del dataset ni si se emplearon tecnicas de RLHF o DPO. El repositorio es exclusivamente un empaquetado de cuantizacion y despliegue; no documenta el proceso de entrenamiento del modelo base. El codigo fuente del motor de inferencia (fork TensorFold v1214-spark-rc2.9) y la receta de servicio estan disponibles en GitHub bajo licencia Apache-2.0, mientras que los pesos y el diseno original pertenecen a DeepSeek.

## Capacidades

- Generacion de texto autoregresiva con contexto nativo de 1M tokens.
- Razonamiento multi-paso y cadenas de pensamiento (MTP, Multi-Token Prediction, incluido en el paquete con capas dedicadas).
- Codigo y matematicas (esperables en el modelo base DeepSeek; no se detallan benchmarks en la informacion disponible).
- Enrutamiento MoE sin poda (router top_p = 1.0), lo que preserva el comportamiento completo del modelo.
- Capacidades de vision: el paquete incluye el codificador de vision `model-vision.safetensors` (925,6 MiB, 266 tensores) y `vision/gate_bias_vl.safetensors` (43 tensores), con vision activada.
- Soporte de tool calling y function calling: no disponible explícitamente en la model card, aunque el modelo base DeepSeek suele soportarlo.
- Capacidades multilingues: no disponible.
- Adaptadores opcionales de recurrencia (sushi-dsv41-loop-v1) y rescorer de arbol (LiteTree-DSpark) para mejorar calidad en modo de razonamiento por arbol.
- Compatibilidad con TensorFold, fork del motor de inferencia optimizado para sm_121 (Blackwell GB10).

## Casos de uso

- Despliegue local de un modelo de frontera de 552B en dos DGX Spark: el paquete preconstruido elimina la compilacion offline de caches y permite montar el modelo desde `/model:ro` y lanzar el servidor TensorFold directamente. Es adecuado porque el total residente activo (169 GiB) cabe en los 256 GiB UMA del cluster.
- Atencion al cliente de contexto largo: con 1M tokens de ventana, el modelo puede mantener conversaciones multi-turno con historiales extensos o documentos adjuntos, algo inviable con ventanas de 32K-128K.
- Analisis de repositorios de codigo completos: la ventana de 1M permite ingerir un repositorio entero y preguntar sobre el; el soporte de 8B/16B parametros activos mantiene latencia contenida en comparacion con modelos densos de 500B.
- Generacion asistida de codigo integrada en pipelines de CI/CD: puede usarse como servicio de inferencia on-premise con enrutamiento MoE completo (sin poda) y, si el modelo base lo soporta, function calling para invocar herramientas del pipeline.
- Procesamiento multimodal de documentos: el codificador de vision incluido (vision/gate_bias_vl.safetensors) permite analizar imagenes junto a texto, util en lectura de facturas, formularios o capturas de pantalla.
- Investigacion sobre cuantizacion extrema: el paquete documenta tecnicas concretas (TFQ3, E-Means, LDLQ, EXL3) y metricas de bpw medibles, lo que lo convierte en una referencia practica para estudios de compresion de MoE a ~2,6 bpw sin perdida de enrutamiento.
- Servicio de razonamiento multi-paso con MTP: las capas de Multi-Token Prediction y el rescorer LiteTree-DSpark provisionan un mecanismo de decodificacion especulativa que reduce latencia en generacion larga, util en tareas de analisis o resumenes extensos.

## Benchmarks y rendimiento

El autor afirma haber publicado mediciones "verificadas" en la imagen `assets/hero-spec-card.png` sobre dos DGX Spark con TensorFold v1214-spark-rc2.9, pero no se incluyen cifras numericas de benchmarks en el texto disponible (MMLU, HumanEval, GSM8K u otros). Por tanto:

No se han publicado resultados de benchmarks cuantitativos en la informacion disponible. Solo hay referencias a mediciones de despliegue (bpw efectivos, huella de memoria, reloj bloqueado a 2200 MHz) sin valores de calidad por tarea.

## Requisitos de hardware

- VRAM/memoria UMA estimada: 169,0 GiB de pesos activos residentes en el cluster (84,5 GiB por DGX Spark en TP2); con tablas Engram externas (189,12 GiB) transmitidas desde NVMe local.
- Disco: 178,28 GiB de paquete en disco (338 archivos); el repo ocupa 191,4 GB segun la metadata de Hugging Face.
- GPU recomendadas: dos NVIDIA DGX Spark (GB10, sm_121, 128,00 GiB UMA cada una) conectadas por Dual-Rail 200 GbE RoCEv2. El autor no reporta compatibilidad con A100, H100 o RTX 4090; el paquete esta optimizado para sm_121 y los cubins incluidos son AOT & CUDA sm_121.
- Cabe en GPU consumer: no, ni en RTX 4090 (24 GB) ni en configuraciones con menos de 256 GiB UMA; se necesita el cluster de dos Sparks o hardware equivalente.
- Opciones de despliegue: TensorFold v1214-spark-rc2.9 (fork de Gdetrane/TensorFold, Apache-2.0), con CLI turnkey (`doctor`, `plan`, `wizard`, `fetch`, `build-engine`) y la receta de servicio `mordor-forge/DeepSeek-v4.1-Flash-1214-2x-DGX-Sparks`. No se documenta soporte para vLLM, llama.cpp, Ollama ni TGI.
- Latencia y throughput: no se proporcionan valores numericos concretos en la informacion disponible; solo se cita reloj GPU bloqueado a 2200 MHz y paralelismo tensor TP2.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Cuantizacion/Formato | Licencia | Hardware objetivo | Disponibilidad |
|---|---|---|---|---|---|---|
| DeepSeek-V4.1-Flash-1214-2xSpark-FP8 (este) | 552B totales, 8B/16B activos | 1M | Direct-FP8 + EXL3 + TFQ3 (~2,63 bpw) | other (mit-and-apache-2.0) | 2x DGX Spark GB10 (256 GiB UMA) | HF (mordor-forge) + GitHub |
| DeepSeek-V4.1-Flash-1214 (base) | 552B totales, 8B/16B activos | 1M | BF16/FP8 original (no cuantizacion empaquetada) | segun DeepSeek | Requiere ~514 GiB+ en FP8 segun el autor | HF (deepseek-ai) |
| Otras alternativas MoE de frontera (no especificadas en la informacion) | no disponible | no disponible | no disponible | no disponible | no disponible | no disponible |

No se dispone en la informacion proporcionada de comparaciones con modelos de la misma categoria distintos del modelo base. La unica comparacion documentada es con el modelo original DeepSeek-V4.1-Flash-1214, respecto al cual este paquete reduce la huella de pesos de ~514,1 GiB (FP8 denso) a ~169 GiB activos residentes.

## Limitaciones y advertencias

- Nomenclatura potencialmente confusa: el sufijo `-FP8` NO indica almacenamiento denso de 8 bits, sino computo Direct-FP8 desde codebooks cuantizados; los pesos ocupan ~2,63 bpw efectivos, por lo que la calidad puede diferir de una version FP8 densa.
- Dependencia fuerte de hardware: requiere NVIDIA DGX Spark (GB10, sm_121) y Cubins sm_121; no es portable directamente a A100, H100 ni GPUs consumer.
- Las tablas Engram (189,12 GiB) no residen en memoria GPU y deben transmitirse desde NVMe local, lo que introduce requisitos de almacenamiento y potencial latencia de E/S.
- El repositorio tiene libreria propia (tensorfold), no compatible con transformers/vLLM/llama.cpp/Ollama por defecto; el codigo del motor y la receta estan bajo Apache-2.0, pero la licencia de los pesos ("other", mit-and-apache-2.0) debe revisarse en el archivo NOTICE para uso comercial.
- No hay datos de idiomas soportados ni de calidad por benchmark en la ficha; no se puede garantizar rendimiento multilingue ni en tareas especificas.
- Riesgo de alucinacion: no cuantificado en la informacion disponible; cualquier uso en produccion deberia validar con evals propios.
- Uso de cuantizacion extrema (2-3 bits en varias capas MoE) puede degradar tareas sensibles (matematicas de precision, codigo complejo); el paquete aplica E-Means y LDLQ de 4 bits solo en 6 capas W_down, lo que sugiere que el autor identifico capas criticas.
- Los adaptadores opcionales (recurrencia 3-prof y LiteTree-DSpark) estan en FP32/BF16 y deben cargarse aparte; sin ellos el modelo opera en su configuracion base.
- No se reportan tasas de fallo, estabilidad ni pruebas de seguridad en la model card.

## Enlaces

- Hugging Face (este modelo): https://huggingface.co/mordor-forge/DeepSeek-V4.1-Flash-1214-2xSpark-FP8
- Modelo base: https://huggingface.co/deepseek-ai/DeepSeek-V4.1-Flash-1214
- Receta de servicio y CLI: https://github.com/mordor-forge/DeepSeek-v4.1-Flash-1214-2x-DGX-Sparks
- Motor de inferencia TensorFold (fork): https://github.com/Gdetrane/TensorFold/releases/tag/v1214-spark-rc2.9
- Aviso de licencia: https://huggingface.co/mordor-forge/DeepSeek-V4.1-Flash-1214-2xSpark-FP8/blob/main/NOTICE
