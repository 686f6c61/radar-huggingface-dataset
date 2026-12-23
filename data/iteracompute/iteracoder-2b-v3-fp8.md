# IteraCompute/IteraCoder-2B-v3-FP8

## Resumen

IteraCoder-2B-v3-FP8 es la version cuantizada en FP8 por bloques de 128x128 del modelo IteraCoder-2B-v3, desarrollado por IteraCompute a partir de Qwen/Qwen3.5-2B. Es un modelo de 2.274.069.824 parametros orientado a generacion de codigo, uso de herramientas (tool calling) y conversacion, con capacidad multimodal de entrada imagen-texto segun el pipeline declarado (image-text-to-text).

La relevancia de esta release concreta es su eficiencia de despliegue: el checkpoint FP8 ocupa 2,96 GiB, un 30,1% menos que su equivalente en BF16, con una calidad de cuantizacion medida de 31,55 dB de SQNR y un 58,33% de Pass@1 segun los datos del autor. Esto permite ejecutar un modelo de 2B con capacidades de codigo y agentes en GPUs de gama media y entornos con VRAM limitada.

Se distribuye bajo licencia Apache 2.0, en formato safetensors y con soporte explicito para vLLM y SGLang, lo que facilita su integracion en infraestructura de inferencia en produccion.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer (derivada de Qwen3.5-2B; detalles internos no disponibles) |
| Parametros totales | 2.274.069.824 (~2,27B) |
| Parametros activos | No aplica (no es MoE) |
| Longitud de contexto | No disponible |
| Tipos de cuantizacion | FP8 con cuantizacion por bloques 128x128 (release oficial); el modelo base dispone de versiones GGUF en la familia IteraCoder |
| Idiomas soportados | No disponible |
| Licencia | Apache 2.0 |
| Formato de pesos | safetensors (tamano del repo: 3,2 GB; checkpoint FP8: 2,96 GiB) |

## Arquitectura y entrenamiento

El modelo es una cuantizacion FP8 del IteraCoder-2B-v3, que a su vez parte de Qwen/Qwen3.5-2B. La cuantizacion emplea un esquema blockwise de 128x128, que reduce el peso del checkpoint un 30,1% respecto a BF16 manteniendo un SQNR de 31,55 dB. No se dispone de detalles sobre la arquitectura interna (numero de capas, dimensiones de atencion, tipo de atencion) ni sobre la longitud de contexto maxima en la informacion proporcionada.

Segun la documentacion del ecosistema del autor, la familia IteraCoder se entrena con un pipeline de tres etapas: rsLoRA + SFT, seguido de ORPO y de Online GRPO-RLVR. Para el modelo base IteraCoder-2B-v2 se reportan mejoras de +8,3 puntos porcentuales en Pass@1 y +25,0 puntos en matematicas respecto a su predecesor, aunque no se especifican el numero de tokens de entrenamiento ni la composicion del dataset para la version v3.

## Capacidades

- Generacion de codigo y resolucion de tareas de programacion (el autor reporta 58,33% de Pass@1 para esta release FP8).
- Razonamiento matematico y algorítmico (la familia IteraCoder reporta mejoras especificas en tareas de matematicas).
- Tool calling / function calling, segun las etiquetas del modelo (tool-use).
- Uso en agentes y razonamiento multi-paso, con soporte de modo de razonamiento (etiquetas think, segun la documentacion de la familia; el autor reporta reducciones del uso de estas etiquetas en versiones previas).
- Entrada multimodal imagen-texto segun el pipeline declarado (image-text-to-text).
- Conversacion multi-turno (etiqueta conversational).
- Capacidades multilingues: no disponible.

## Casos de uso

- Asistente de codigo en IDE o editor: el modelo puede completar funciones, explicar codigo y proponer refactorizaciones con una huella de memoria de ~3 GiB en FP8, adecuado para ejecucion local en estaciones de trabajo con GPU de 8 GB o superiores.
- Generacion de codigo en pipelines de CI/CD: su soporte de tool calling permite integrarlo como paso de generacion o correccion automatica de parches dentro de flujos automatizados.
- Agentes de automatizacion de tareas de desarrollo: el modo de razonamiento multi-paso y el soporte de herramientas lo hacen apto para agentes que consultan APIs, ejecutan comandos y validan resultados.
- Atencion al cliente tecnica: la etiqueta conversational y el pipeline multimodal permiten gestionar conversaciones multi-turno con entrada de imagenes (por ejemplo, capturas de errores).
- Despliegue en entornos edge o portatiles: el checkpoint FP8 de 2,96 GiB cabe en GPUs consumer de gama media y en equipos con VRAM limitada, habilitando inferencia local sin dependencia de la nube.
- Servicio de inferencia de alto rendimiento: con soporte para vLLM y SGLang, puede servirse con batching continuo para cargas concurrentes de generacion de codigo.
- Evaluacion y prototipado de agentes: su tamano reducido permite iterar rapidamente en experimentos de RLVR o evaluacion de habilidades de codigo antes de escalar a modelos mayores de la familia.

## Benchmarks y rendimiento

Los unicos datos publicados en la informacion disponible corresponden a la release FP8 y a comparaciones internas de la familia IteraCoder:

| Metrica | Valor |
|---|---|
| Pass@1 (IteraCoder-2B-v3-FP8) | 58,33% |
| SQNR de cuantizacion | 31,55 dB |
| Reduccion de tamano vs BF16 | -30,1% (2,96 GiB) |

No se han publicado resultados detallados de benchmarks estandar (MMLU, HumanEval, GSM8K) en la informacion disponible para esta release concreta. Los valores de Pass@1 de otros modelos de la familia (por ejemplo, 47,2% para IteraCoder-2B-v2) corresponden a versiones distintas y no son directamente comparables.

## Requisitos de hardware

- VRAM estimada para inferencia: aproximadamente 3 GiB para los pesos en FP8, mas overhead de activaciones y cache KV; se recomienda un minimo de 6-8 GB de VRAM para contexto moderado.
- GPU recomendadas: RTX 3060/4060 (8 GB), RTX 4070/4080, A10, L4; en entornos de servidor, A100/H100 no son necesarias para este tamano pero son compatibles.
- Cabe en GPU consumer: si, en tarjetas de 8 GB o superiores con margen para el contexto.
- Opciones de despliegue: vLLM (comando documentado: `vllm serve IteraCompute/IteraCoder-2B-v3-FP8 --dtype bfloat16 --gpu-memory-utilization 0.90`), SGLang (segun etiquetas); para versiones GGUF de la familia, llama.cpp, Ollama y LM Studio.
- Latencia y throughput estimados: no disponible (el autor reporta mejoras de velocidad en otras releases de la familia, pero no para esta version FP8).

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Rendimiento reportado | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| IteraCoder-2B-v3-FP8 | 2,27B | No disponible | 58,33% Pass@1 (autor) | Apache 2.0 | Hugging Face (FP8) |
| IteraCoder-2B-v2 | ~2B | No disponible | 47,2% Pass@1 (autor) | Apache 2.0 | Hugging Face (GGUF 1,23 GiB) |
| Qwen/Qwen3.5-2B | ~2B | No disponible | No disponible | No disponible | Hugging Face (modelo base) |

La comparativa con modelos de terceros de la misma categoria no esta disponible en la informacion proporcionada. Respecto a su modelo base Qwen3.5-2B, esta release anade el ajuste especifico para codigo y agentes de IteraCompute y la cuantizacion FP8 blockwise.

## Limitaciones y advertencias

- Sesgos conocidos: no disponible; al derivar de Qwen3.5-2B hereda los sesgos del modelo base, no documentados en la informacion proporcionada.
- Riesgo de alucinacion: presente como en cualquier modelo de 2B; el autor no publica tasas de alucinacion.
- Limitaciones de contexto o idioma: la longitud de contexto y los idiomas soportados no estan documentados; no se recomienda asumir soporte multilingue amplio sin verificacion.
- Restricciones de licencia: Apache 2.0 permite uso comercial, modificacion y redistribucion con atribucion; revisar las condiciones del modelo base Qwen3.5-2B si se redistribuye.
- Caveats para produccion: el modelo esta cuantizado en FP8 con bloques 128x128; requiere hardware con soporte FP8 o kernels compatibles (vLLM/SGLang con `--dtype bfloat16` segun la documentacion). El rendimiento de 58,33% Pass@1 proviene del autor y no de una evaluacion independiente. El modelo tiene 0 descargas y 0 likes en el momento de la consulta, por lo que carece de validacion de la comunidad.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/IteraCompute/IteraCoder-2B-v3-FP8
- Modelo base IteraCoder-2B-v3: https://huggingface.co/IteraCompute/IteraCoder-2B-v3
- Modelo base Qwen3.5-2B: https://huggingface.co/Qwen/Qwen3.5-2B
- Plataforma IteraCompute: https://iteracompute.com/
- Catalogo de modelos: https://iteracompute.com/models/
- Documentacion de API: https://iteracompute.com/docs.html
- IteraBot (asistente de escritorio): https://iteracompute.com/harness/
- Repositorio IteraBot: https://github.com/IteraCompute/IteraBot-Releases
- Toolkit de cuantizacion: https://github.com/IteraCompute/qwen4-35b-a3b-quant
- Pipeline de entrenamiento IteraCoder: https://github.com/IteraCompute/iteracoder-4b-adaptive
- Habilidades de agente: https://github.com/IteraCompute/agent-skills-mcp
- Coleccion IteraCoder Adaptive Family: https://huggingface.co/collections/IteraCompute/iteracoder-adaptive-family-08b-2b-4b-9b-27b-6b18fca94c0b2c3f98c28deb
- Coleccion de cuantizaciones NVFP4 y MXFP4: https://huggingface.co/collections/IteraCompute/nvfp4-and-mxfp4-open-weight-quantizations-6b17b7402d966c3919ccd775
- Organizacion IteraCompute: https://huggingface.co/IteraCompute
