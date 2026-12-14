# ai-doubao/DeepSeek-V4.1-Flash-1214-INT8-W8A8-Dynamic-DIY

## Resumen

DeepSeek-V4.1-Flash-1214-INT8-W8A8-Dynamic-DIY es una cuantizacion W8A8 en INT8 dinamico del modelo DeepSeek-V4.1-Flash-1214, publicada por el usuario ai-doubao en Hugging Face. No es un modelo entrenado desde cero, sino una version comprimida del modelo base de DeepSeek mediante el formato `compressed-tensors`, con el objetivo de reducir la huella de memoria y facilitar el despliegue en configuraciones de 8 GPUs de 80 o 96 GB.

El modelo base, DeepSeek-V4.1-Flash-1214, es una revision de la familia DeepSeek-V4.1-Flash que segun su model card alcanza un rendimiento global comparable a modelos open source varias veces mayores, aunque por debajo de los principales modelos propietarios. La cuantizacion emplea W8A8 simetrico por canal para pesos y activaciones INT8 dinamicas por token en todas las capas lineales, preservando en BF16/FP32 o FP8 las capas sensibles (embeddings, cabeza de salida, atencion indexada, compresor, gates, normas, vision y alineador).

La relevancia de esta ficha radica en que documenta una cuantizacion DIY (do it yourself) con calibracion de 524.288 tokens y un footprint total de aproximadamente 790 GB, de los cuales unos 588 GB residen en GPU y unos 202 GB en tablas Engram en RAM del host. La licencia declarada es MIT, lo que facilita su uso comercial, aunque la evaluacion de precision de la cuantizacion figura como pendiente en el momento de la publicacion.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer con mezcla de expertos (MoE): 40x384 expertos enrutados, 3x128 expertos MTP, expertos compartidos y modulos Engram; detalles completos de la arquitectura base no disponibles |
| Parametros totales | no disponible |
| Parametros activos | no disponible (el modelo base es MoE, pero no se indica el numero de parametros activos) |
| Longitud de contexto | no disponible |
| Tipos de cuantizacion | W8A8 INT8 dinamico (pesos INT8 simetricos por canal y activaciones INT8 dinamicas por token) en formato `compressed-tensors`; capas sensibles preservadas en BF16/FP32 y tablas Engram en FP8 + E8M0 |
| Idiomas soportados | no disponibles |
| Licencia | MIT |
| Formato de pesos | `compressed-tensors` (`int-quantized`), compatible con vLLM |

## Arquitectura y entrenamiento

La arquitectura corresponde al modelo base DeepSeek-V4.1-Flash-1214, un transformer con mezcla de expertos que incluye 40x384 expertos enrutados, 3x128 expertos MTP (multi-token prediction), expertos compartidos y modulos Engram con tablas de embedding almacenadas en FP8 + E8M0. La cuantizacion aplica W8A8 a todas las capas lineales: atencion, expertos compartidos, los 40x384 expertos enrutados, los 3x128 expertos MTP, la proyeccion WKV de Engram y la proyeccion principal de MTP. Se preservan en BF16/FP32 el embedding, la cabeza de salida, `attn.wo_a` (einsum block-diagonal de 8 grupos), `attn.indexer.*`, `attn.compressor.*`, `ffn.gate`, `hc_*`, las normas, `vision.*`, `aligner.*` y las cabezas DSpark.

El proceso de calibracion utiliza 524.288 tokens (512 x 1024) equilibrados en cuatro dominios: WikiText-103 en ingles, Wikipedia en chino, codigo y matematicas de GSM8K. La tecnica de cuantizacion combina SmoothQuant con GPTQ ponderado por Hessian y con recorte MSE. El resultado ocupa aproximadamente 790 GB en total: unos 588 GB de pesos residentes en GPU y unos 202 GB de tablas Engram en DDR5 del host. No se dispone de informacion sobre el numero de tokens de entrenamiento del modelo base, la composicion de su dataset ni si se aplicaron tecnicas de RLHF o DPO.

## Capacidades

- Generacion de texto y razonamiento general, segun las capacidades heredadas del modelo base DeepSeek-V4.1-Flash-1214.
- Procesamiento de codigo y matematicas, evidenciado por los dominios de calibracion empleados (codigo y GSM8K).
- Capacidades multilingues (ingles y chino al menos, segun los dominios de calibracion); lista completa de idiomas no disponible.
- Capacidades de vision, inferidas por la presencia de capas `vision.*` y `aligner.*` preservadas en la cuantizacion.
- Soporte de prediccion multi-token (MTP) mediante los 3x128 expertos MTP.
- Soporte de tool calling y agentes: no disponible en la informacion proporcionada.
- Modo de razonamiento extendido (etiquetas think): no disponible en la informacion proporcionada.

## Casos de uso

- Despliegue en cluster de 8 GPUs de 80 o 96 GB: la cuantizacion esta disenada especificamente para 8x H100, 8x H20 o 8x Kunlunxin P800 con offloading de tablas Engram a DDR5 del host, lo que permite servir el modelo en infraestructura de centro de datos con memoria agregada suficiente.
- Servicio de inferencia con vLLM: el formato `compressed-tensors` es compatible con vLLM, por lo que puede integrarse en pipelines de serving estandar sin conversion adicional de pesos.
- Generacion de codigo asistida: el modelo base muestra capacidades de codigo (dominio de calibracion incluido) y puede emplearse en asistentes de programacion o generacion de fragmentos en entornos de desarrollo.
- Razonamiento matematico: la calibracion incluye GSM8K, lo que sugiere uso en tareas de resolucion de problemas aritmeticos y razonamiento paso a paso.
- Procesamiento multimodal: la preservacion de capas de vision y alineador permite tareas de comprension de imagen y texto, aunque no se detallan los benchmarks asociados.
- Evaluacion comparativa de tecnicas de cuantizacion: este repositorio sirve como referencia practica para investigadores que quieran reproducir o comparar W8A8 dinamico con SmoothQuant y GPTQ frente al modelo original.
- Investigacion sobre eficiencia de memoria: el esquema de offloading de tablas Engram a host RAM es un caso de estudio para arquitecturas MoE con requisitos de memoria superiores a la VRAM disponible.

## Benchmarks y rendimiento

La model card incluye una tabla de evaluacion de precision de la cuantizacion, pero todos los valores de la version cuantizada figuran como pendientes ("Pending") en el momento de la publicacion. La verificacion se estaba ejecutando en 4x RTX 5090.

| Metrica | Original (FP4/FP8) | W8A8 dinamico | Comparacion |
|---|---:|---:|---:|
| WikiText-2 PPL (16x1024) | Pendiente | Pendiente | Pendiente |
| Code PPL (8x1024) | Pendiente | Pendiente | Pendiente |
| Chinese PPL (4x1024) | Pendiente | Pendiente | Pendiente |
| Math PPL (4x1024) | Pendiente | Pendiente | Pendiente |
| Overall PPL (32x1024) | Pendiente | Pendiente | Pendiente |
| KL Divergence | 0,00000 | Pendiente | Pendiente |
| Top-1 Token Agreement | 100,00 % | Pendiente | Pendiente |
| Top-5 Token Overlap | 100,00 % | Pendiente | Pendiente |

No se han publicado resultados de benchmarks de tareas (MMLU, HumanEval, GSM8K, etc.) en la informacion disponible.

## Requisitos de hardware

- VRAM estimada para inferencia: aproximadamente 588 GB de pesos residentes en GPU, mas unos 202 GB de tablas Engram en RAM del host (DDR5). Total aproximado de 790 GB.
- GPU recomendadas: 8x 96 GB o 8x 80 GB, por ejemplo 8x Kunlunxin P800, 8x H100 o 8x H20, con offloading de Engram a DDR5 del host.
- Cabe en GPU de consumo: no. El requisito de 588 GB en GPU excede cualquier configuracion de consumo; la verificacion en 4x RTX 5090 se menciona solo para el proceso de evaluacion de precision, no como despliegue de produccion.
- Opciones de despliegue: vLLM (formato `compressed-tensors`), con offloading de tablas Engram. No se mencionan llama.cpp, Ollama ni TGI.
- Latencia y throughput estimados: no disponibles.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Licencia | Disponibilidad |
|---|---|---|---|---|
| DeepSeek-V4.1-Flash-1214-INT8-W8A8-Dynamic-DIY | no disponible | no disponible | MIT | Hugging Face (repo ai-doubao) |
| DeepSeek-V4.1-Flash-1214 (original) | no disponible | no disponible | no disponible | Hugging Face (repo deepseek-ai) |
| DeepSeek-V4.1-Flash-1017 | no disponible | no disponible | no disponible | Hugging Face (repo deepseek-ai) |
| DeepSeek-V4.1-Flash | no disponible | no disponible | no disponible | Hugging Face (repo deepseek-ai) |

No se dispone de datos suficientes para comparar parametros, contexto o rendimiento con modelos de la misma categoria distintos de las versiones de la propia familia DeepSeek-V4.1-Flash.

## Limitaciones y advertencias

- La evaluacion de precision de la cuantizacion (PPL, KL divergence, acuerdo de tokens top-1 y top-5) figura como pendiente; no hay evidencia publicada de que la cuantizacion sea efectivamente "near-lossless".
- Es una cuantizacion DIY de un usuario tercero (ai-doubao), no una publicacion oficial de DeepSeek; la calidad y el soporte no estan garantizados por el desarrollador del modelo base.
- El despliegue requiere 8 GPUs de 80 o 96 GB mas RAM del host para las tablas Engram; no es viable en hardware de consumo.
- La licencia MIT se declara en el repositorio de la cuantizacion, pero no se especifica la licencia del modelo base DeepSeek-V4.1-Flash-1214 en la informacion proporcionada; conviene verificar las condiciones del modelo original antes de uso comercial.
- No se especifican sesgos conocidos, riesgos de alucinacion ni limitaciones de contexto o idioma.
- La lista de idiomas soportados no esta disponible.
- La fecha de creacion del repositorio (2026-12-14) y el estado pendiente de las evaluaciones sugieren que se trata de una publicacion reciente y no validada exhaustivamente.
- El rendimiento real en produccion (latencia, throughput, estabilidad) no esta documentado.

## Enlaces

- Repositorio de la cuantizacion: https://huggingface.co/ai-doubao/DeepSeek-V4.1-Flash-1214-INT8-W8A8-Dynamic-DIY
- Modelo base: https://huggingface.co/deepseek-ai/DeepSeek-V4.1-Flash-1214
- Version anterior DeepSeek-V4.1-Flash-1017: https://huggingface.co/deepseek-ai/DeepSeek-V4.1-Flash-1017
- Version DeepSeek-V4.1-Flash: https://huggingface.co/deepseek-ai/DeepSeek-V4.1-Flash
- Logo de DeepSeek-V4.1 (referenciado en la model card): https://github.com/deepseek-ai/DeepSeek-V2/blob/main/figures/logo.svg
