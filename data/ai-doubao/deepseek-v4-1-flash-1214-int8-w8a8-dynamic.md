# ai-doubao/DeepSeek-V4.1-Flash-1214-INT8-W8A8-Dynamic

## Resumen

DeepSeek-V4.1-Flash-1214-INT8-W8A8-Dynamic es una cuantizacion INT8 W8A8 dinamica del modelo DeepSeek-V4.1-Flash-1214, publicada por el usuario ai-doubao en Hugging Face. Se trata de un derivado del modelo base de DeepSeek, no de un modelo entrenado desde cero: el repositorio aplica cuantizacion de pesos y activaciones a INT8 sobre las capas lineales del transformer mientras preserva en BF16/FP32 las componentes sensibles (embeddings, cabeza de salida, gates, normas, vision, aligner y ciertas proyecciones de atencion).

El modelo base pertenece a la familia DeepSeek-V4.1-Flash, una arquitectura de mezcla de expertos (MoE) con expertos enrutados y compartidos, expertos MTP (multi-token prediction) y tablas Engram de memoria externa. La cuantizacion emplea el formato `compressed-tensors` (`int-quantized`) con calibracion de 524.288 tokens y las tecnicas SmoothQuant y GPTQ con recorte MSE ponderado por Hessiano. El resultado es un checkpoint de aproximadamente 790 GB totales (unos 588 GB de pesos residentes en GPU y unos 202 GB de tablas Engram en RAM del host), disenado para despliegue en 8 GPU de 80-96 GB con offloading a DDR5.

Su relevancia radica en que permite ejecutar un modelo MoE de gran tamano en infraestructura de 8 aceleradores con un supuesto impacto minimo en la precision, si bien la propia model card indica que la evaluacion de calidad de cuantizacion aun esta pendiente de publicacion.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer MoE con expertos compartidos y enrutados, expertos MTP y tablas Engram (según model card) |
| Parametros totales | no disponible |
| Parametros activos | no disponible (MoE; la model card menciona 40x384 expertos enrutados y 3x128 expertos MTP, sin total de parametros) |
| Longitud de contexto | no disponible |
| Tipos de cuantizacion | W8A8 INT8 dinamico (symmetric per-channel INT8 en pesos + dynamic per-token INT8 en activaciones) en formato compressed-tensors; BF16/FP32 en capas preservadas; FP8 + E8M0 en tablas Engram |
| Idiomas soportados | no disponible |
| Licencia | MIT |
| Formato de pesos | compressed-tensors (`int-quantized`) para vLLM; componentes preservados en BF16/FP32 |

## Arquitectura y entrenamiento

La arquitectura subyacente es un transformer de tipo MoE con expertos compartidos y enrutados. La model card del derivado cuantizado menciona explicitamente 40x384 expertos enrutados, 3x128 expertos MTP (multi-token prediction) y tablas Engram (WKV) almacenadas en memoria del host en FP8 + E8M0. Las capas lineales (atencion, expertos compartidos, expertos enrutados, expertos MTP, WKV de Engram y proyeccion principal MTP) se cuantizan a W8A8 INT8; se preservan en BF16/FP32 el embedding, la cabeza de salida, `attn.wo_a` (einsum block-diagonal de 8 grupos), `attn.indexer.*`, `attn.compressor.*`, `ffn.gate`, `hc_*`, las normas, `vision.*`, `aligner.*` y las cabezas DSpark.

El proceso de cuantizacion usa 524.288 tokens de calibracion (512 x 1024) balanceados en cuatro dominios: WikiText-103 en ingles, Wikipedia en chino, codigo y matematicas de GSM8K. Se aplican SmoothQuant y GPTQ con recorte MSE ponderado por Hessiano. La model card del modelo base indica que DeepSeek-V4.1-Flash-1214 es una version mejorada sobre DeepSeek-V4.1-Flash y DeepSeek-V4.1-Flash-1017, con rendimiento global comparable a modelos open source varias veces mayores, aunque por detras de los modelos propietarios lideres. No se detallan en la informacion disponible el numero de tokens de entrenamiento del modelo base, la composicion del dataset ni si se aplico RLHF o DPO.

## Capacidades

- Generacion de texto y razonamiento de proposito general segun la model card del modelo base.
- Capacidades de codigo y matematicas implicitas en los dominios de calibracion (Code y GSM8K Math), aunque no se publican resultados que las cuantifiquen.
- Soporte de vision: la presencia de modulos `vision.*` y `aligner.*` preservados en BF16/FP32 indica componentes multimodales de imagen.
- Multi-token prediction (MTP): la arquitectura incluye expertos MTP, lo que sugiere decodificacion especulativa o prediccion de multiples tokens.
- Memoria externa Engram: tablas WKV almacenadas en host y consultadas durante la inferencia.
- Tool calling / function calling: no disponible en la informacion proporcionada.
- Soporte de agentes y razonamiento multi-paso: no disponible en la informacion proporcionada.
- Capacidades multilingues: no disponible (los dominios de calibracion incluyen ingles y chino, pero no se declaran idiomas soportados).

## Casos de uso

- Despliegue de inferencia en cluster de 8 GPU: el checkpoint esta pensado para servirse en configuraciones de 8x80 GB o 8x96 GB (H100, H20, Kunlunxin P800) con offloading de tablas Engram a DDR5, lo que permite ejecutar un MoE de gran tamano en nodos de 8 aceleradores en lugar de requerir un cluster mayor.
- Servicio de generacion de texto a gran escala con vLLM: el formato `compressed-tensors` es nativo de vLLM, por lo que la integracion en pipelines de serving existentes es directa y no requiere conversion adicional.
- Razonamiento y asistencia tecnica en produccion: el modelo base se presenta como comparable a modelos open source de mayor tamano, adecuado para tareas de razonamiento general y asistencia en dominios tecnicos.
- Procesamiento de codigo y matematicas: los dominios de calibracion cubren codigo y GSM8K, lo que sugiere uso en generacion y analisis de codigo y resolucion de problemas matematicos, aunque sin metricas publicadas que lo respalden.
- Tareas multimodales de imagen: la preservacion de `vision.*` y `aligner.*` permite tareas de comprension de imagen en el modelo cuantizado.
- Evaluacion comparativa de cuantizacion: el repositorio sirve como referencia para estudiar el impacto de W8A8 dinamico con SmoothQuant + GPTQ en un MoE grande, con tablas de PPL y divergencia KL previstas.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible. La model card incluye una tabla de evaluacion de calidad de cuantizacion (WikiText-2 PPL, Code PPL, Chinese PPL, Math PPL, Overall PPL, KL Divergence, Top-1 Token Agreement, Top-5 Token Overlap) con todos los valores marcados como "Pending", indicando que la verificacion se esta ejecutando en 4x RTX 5090.

## Requisitos de hardware

- VRAM estimada: aproximadamente 588 GB de pesos residentes en GPU, mas unos 202 GB de tablas Engram en RAM del host, para un total de unos 790 GB.
- GPU recomendadas: 8x96 GB o 8x80 GB, con ejemplos explicitos de 8x Kunlunxin P800 y 8x H100/H20.
- Consumer GPU: no cabe en GPU de consumo; la model card menciona 4x RTX 5090 solo para el proceso de verificacion de cuantizacion, no para inferencia completa.
- Opciones de despliegue: vLLM (formato `compressed-tensors` nativo); no se mencionan llama.cpp, Ollama ni TGI.
- Latencia y throughput: no disponible.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Licencia | Disponibilidad |
|---|---|---|---|---|
| DeepSeek-V4.1-Flash-1214-INT8-W8A8-Dynamic (este) | no disponible | no disponible | MIT | Hugging Face (ai-doubao) |
| DeepSeek-V4.1-Flash-1214 (original) | no disponible | no disponible | no disponible | Hugging Face (deepseek-ai) |
| DeepSeek-V4.1-Flash | no disponible | no disponible | no disponible | Hugging Face (deepseek-ai) |
| DeepSeek-V4.1-Flash-1017 | no disponible | no disponible | no disponible | Hugging Face (deepseek-ai) |

No se dispone de datos de parametros, contexto ni rendimiento de los modelos comparables en la informacion proporcionada. La model card indica que el modelo base rinde a la par de modelos open source varias veces mayores, sin nombrar alternativas concretas.

## Limitaciones y advertencias

- La evaluacion de calidad de cuantizacion esta pendiente: todos los valores de PPL, KL Divergence y agreement de tokens figuran como "Pending", por lo que no hay evidencia publicada de que la cuantizacion sea realmente "near-lossless".
- El repositorio tiene 0 descargas y 0 likes, y fue creado por un usuario tercero (ai-doubao) sobre el modelo base de DeepSeek; no es una publicacion oficial de DeepSeek.
- El despliegue requiere 8 GPU de 80-96 GB y unos 202 GB de RAM del host para las tablas Engram, lo que limita su uso a infraestructura de datacenter.
- Los idiomas soportados no estan declarados.
- No se detallan sesgos conocidos, riesgo de alucinacion ni restricciones de contexto del modelo base en la informacion disponible.
- Licencia MIT declarada en el repositorio derivado; conviene verificar la licencia del modelo base antes de uso comercial.
- La model card menciona un despliegue con offloading a DDR5 y tablas Engram en host, lo que implica dependencia de la memoria del sistema y posible impacto en latencia no cuantificado.

## Enlaces

- Repositorio del modelo cuantizado: https://huggingface.co/ai-doubao/DeepSeek-V4.1-Flash-1214-INT8-W8A8-Dynamic
- Modelo base: https://huggingface.co/deepseek-ai/DeepSeek-V4.1-Flash-1214
- DeepSeek-V4.1-Flash: https://huggingface.co/deepseek-ai/DeepSeek-V4.1-Flash
- DeepSeek-V4.1-Flash-1017: https://huggingface.co/deepseek-ai/DeepSeek-V4.1-Flash-1017
- Logo de la familia DeepSeek-V4.1: https://github.com/deepseek-ai/DeepSeek-V2/blob/main/figures/logo.svg?raw=true
