# ai-doubao/DeepSeek-V4.1-Flash-1214-INT8-W8A8-Dynamic

## Resumen

DeepSeek-V4.1-Flash-1214-INT8-W8A8-Dynamic es una cuantizacion de precision mixta del modelo multimodal deepseek-ai/DeepSeek-V4.1-Flash-1214, publicada por el usuario ai-doubao. Se distribuye en formato compressed-tensors con esquema W8A8 (pesos INT8 simetricos por canal y activaciones INT8 dinamicas por token) para todas las capas lineales, y mantiene en BF16/FP32 o FP8 nativo los componentes sensibles a la cuantizacion: embeddings, cabeza de salida, atencion con estructura de bloques, enrutadores del MoE, modulos de vision y tablas Engram.

El modelo base es un transformer MoE de gran escala con 763.205.315.794 parametros totales segun los metadatos del Hub, con 40 capas y 384 expertos enrutados por capa, mas 128 expertos MTP. El repositorio ocupa 773,6 GB, de los cuales unos 570,8 GB residen en GPU y unos 202,8 GB corresponden a tablas Engram en memoria host DDR5. Esta pensado para despliegues en 8 GPU de 80 o 96 GB (H100, H20, Kunlunxin P800) con offloading a RAM del host.

Su relevancia practica es que permite servir un modelo de este tamano en infraestructura de 8 aceleradores con una perdida de calidad medida muy contenida: +0,65 % de perplejidad global sobre 32 secuencias de 1024 tokens y una divergencia KL de 0,0303 frente al checkpoint original.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer MoE multimodal (pipeline image-text-to-text), tipo deepseek_v41 |
| Parametros totales | 763.205.315.794 |
| Parametros activos | no disponible |
| Longitud de contexto | no disponible |
| Tipos de cuantizacion | W8A8 INT8 dinamico (pesos INT8 simetricos por canal, activaciones INT8 dinamicas por token); componentes preservados en BF16/FP32 y FP8+E8M0 |
| Idiomas soportados | no disponible (calibracion en ingles, chino, codigo y matematicas) |
| Licencia | MIT |
| Formato de pesos | safetensors en formato compressed-tensors (int-quantized), compatible con transformers y vLLM |
| Tamano del repositorio | 773,6 GB (~570,8 GB en GPU + ~202,8 GB en host DDR5) |
| Metodo de cuantizacion | GPTQ con MSE-clipped ponderado por Hessiana + SmoothQuant (alpha=0) |
| Tokens de calibracion | 524.288 (512 x 1024) en 4 dominios |

## Arquitectura y entrenamiento

El modelo base emplea una arquitectura MoE con 40 capas de backbone, cada una con 384 expertos enrutados y expertos compartidos, ademas de 3x128 expertos MTP (multi-token prediction) y tablas de memoria Engram en las capas 1 y 14. La atencion usa una estructura wo_a con einsum en diagonal de bloques de 8 grupos, e incluye modulos indexer y compressor. El pipeline declarado es image-text-to-text, por lo que integra un modulo de vision y un aligner.

La cuantizacion se aplica a todas las capas lineales: atencion, expertos compartidos, los 384 expertos enrutados por capa, los expertos MTP y la proyeccion WKV de Engram. Se preservan sin cuantizar los embeddings, la cabeza LM, wo_a, indexer, compressor, la compuerta del FFN, las conexiones hiper-residuales (hc_*), las normalizaciones, el modulo de vision, el aligner y las cabezas DSpark. Las tablas Engram se mantienen en FP8 nativo con escala E8M0 en memoria host. El proceso de calibracion usa GPTQ con recorte MSE ponderado por la Hessiana sobre 524.288 tokens equilibrados entre WikiText-103 en ingles, Wikipedia en chino, codigo y GSM8K, con una ablacion empirica de SmoothQuant que confirma alpha=0 como optimo sobre activaciones entrenadas en FP8/FP4.

## Capacidades

- Generacion de texto conversacional multi-turno.
- Procesamiento de entrada imagen-texto (pipeline image-text-to-text): el modelo base acepta imagenes junto con texto.
- Razonamiento y matematicas: la calibracion incluye GSM8K y los resultados de perplejidad en el dominio matematico mejoran ligeramente tras la cuantizacion.
- Generacion de codigo: el dominio de codigo es el menos afectado por la cuantizacion (+0,02 % de perplejidad).
- Capacidades multilingues: la calibracion cubre ingles y chino; el conjunto completo de idiomas soportados no esta documentado.
- Prediccion multi-token (MTP) mediante expertos dedicados en el modelo base.
- Memoria Engram con tablas en memoria host para ampliar la capacidad efectiva sin ocupar VRAM.
- Compatibilidad con endpoints y despliegue en vLLM segun las etiquetas del repositorio.

## Casos de uso

- Atencion al cliente multimodal: el modelo puede recibir capturas, documentos escaneados o imagenes junto con texto y mantener conversaciones multi-turno; el modulo de vision se preserva en BF16/FP32, de modo que la cuantizacion no degrada la percepcion visual.
- Asistentes de codigo en produccion: con una perdida de perplejidad en codigo de solo +0,02 %, es adecuado para autocompletado, revision de parches y generacion de tests en pipelines de CI/CD desplegados con vLLM.
- Analisis de documentacion tecnica en chino e ingles: la calibracion cubre ambos idiomas y la perplejidad en chino aumenta solo un +0,62 %, lo que lo hace viable para extraccion y resumen bilingue.
- Razonamiento matematico asistido: la perplejidad en el dominio de matematicas mejora un 0,55 % tras la cuantizacion, por lo que es apto para tutoria y resolucion paso a paso de problemas tipo GSM8K.
- Despliegue en infraestructura de 8 GPU de 80 GB: el reparto de ~570,8 GB en GPU y ~202,8 GB en DDR5 permite servir el modelo en nodos H100/H20/P800 sin necesidad de hardware de mayor capacidad.
- Investigacion sobre cuantizacion W8A8: el repositorio incluye metricas detalladas (SQNR por capa, KL, acuerdo top-1/top-5) que lo convierten en una referencia reproducible para estudiar el impacto de INT8 dinamico en MoE de gran escala.
- Evaluacion comparativa de checkpoints: al mantener el mismo pipeline y formato compressed-tensors, permite alternar entre el original FP4/FP8 y la version INT8 en el mismo servidor vLLM para medir latencia y calidad.

## Benchmarks y rendimiento

Evaluacion end-to-end de doble via sobre 32 secuencias de 1024 tokens (32.768 tokens) comparando el checkpoint original FP4/FP8 con esta version W8A8 dinamica:

| Metrica | Original | W8A8 Dynamic | Diferencia |
|---|---:|---:|---:|
| WikiText-2 PPL (16x1024) | 2,6621 | 2,6963 | +0,0342 (+1,28 %) |
| Code PPL (8x1024) | 1,8512 | 1,8515 | +0,0003 (+0,02 %) |
| Chinese PPL (4x1024) | 15,4366 | 15,5318 | +0,0952 (+0,62 %) |
| Math PPL (4x1024) | 2,6592 | 2,6446 | -0,0146 (-0,55 %) |
| Overall PPL (32x1024) | 3,0279 | 3,0476 | +0,0198 (+0,65 %) |
| KL(P_orig || P_quant) | 0,00000 | 0,03031 | +0,03031 |
| Top-1 token agreement | 100,00 % | 94,87 % | -5,13 % |
| Top-5 token overlap | 100,00 % | 89,82 % | -10,18 % |
| SQNR medio de atencion | infinito | 57,72 dB | — |
| SQNR medio de MoE | infinito | 30,56 dB | — |
| Similitud coseno capa 39 | 1,00000 | 0,98168 | -1,832 % |

No se han publicado resultados de benchmarks estandar (MMLU, HumanEval, GSM8K accuracy) en la informacion disponible.

## Requisitos de hardware

- VRAM estimada: ~570,8 GB de pesos residentes en GPU, mas ~202,8 GB de tablas Engram en memoria host DDR5 (total 773,57 GB).
- GPU recomendadas: 8x H100 (80 GB), 8x H20 (96 GB) o 8x Kunlunxin P800 (96 GB); el autor indica explicitamente 8x 96 GB / 8x 80 GB.
- No cabe en GPU de consumo: el modelo requiere un nodo multi-GPU de centro de datos con al menos 8 aceleradores de 80 GB.
- Opciones de despliegue: vLLM (etiqueta explicita en el repositorio) y transformers con compressed-tensors; no se documenta soporte de llama.cpp, Ollama ni TGI.
- Latencia y throughput: no disponibles en la informacion proporcionada.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Formato | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| DeepSeek-V4.1-Flash-1214 (original) | 763,2 B | no disponible | FP4/FP8 | MIT | Hugging Face, checkpoint de referencia |
| DeepSeek-V4.1-Flash-1214-INT8-W8A8-Dynamic | 763,2 B | no disponible | INT8 W8A8 compressed-tensors | MIT | Hugging Face, 159 descargas |

No se dispone de informacion sobre otros modelos comparables de la misma categoria en la informacion proporcionada.

## Limitaciones y advertencias

- La cuantizacion introduce una divergencia KL de 0,0303 y reduce el acuerdo top-1 al 94,87 %, lo que puede afectar a tareas de generacion muy sensible a tokens exactos.
- El SQNR medio de las capas MoE es de 30,56 dB, notablemente inferior al de atencion (57,72 dB); los expertos enrutados son el componente mas degradado.
- La evaluacion se limita a 32 secuencias de 1024 tokens en cuatro dominios; no hay validacion en tareas generativas abiertas ni en contextos largos.
- Los idiomas soportados no estan documentados; la calibracion solo cubre ingles y chino, por lo que el comportamiento en otros idiomas es incierto.
- Riesgo de alucinacion inherente a los modelos de lenguaje de gran escala; no se documentan mitigaciones especificas.
- La licencia MIT permite uso comercial, pero el modelo base y los componentes preservados deben cumplir tambien su licencia original.
- El despliegue exige offloading de tablas Engram a DDR5 del host, lo que anade dependencia de la memoria del sistema y de su ancho de banda.
- El repositorio tiene 159 descargas y 2 likes, por lo que es una publicacion reciente con validacion comunitaria limitada.

## Enlaces

- Repositorio Hugging Face: https://huggingface.co/ai-doubao/DeepSeek-V4.1-Flash-1214-INT8-W8A8-Dynamic
- Modelo base: https://huggingface.co/deepseek-ai/DeepSeek-V4.1-Flash-1214
- Repositorio DeepSeek-V2 (logo y referencia de la organizacion): https://github.com/deepseek-ai/DeepSeek-V2
