# liodon-ai/Llama-3.1-8B-twinpath-14b8b-merge-tp_main-ONNX

## Resumen

Llama-3.1-8B-twinpath-14b8b-merge-tp_main-ONNX es la exportacion a formato ONNX del modelo vukien2301/Llama-3.1-8B-twinpath-14b8b-merge-tp_main, publicada por Liodon AI. Se trata de un checkpoint derivado de la familia Llama 3.1 de 8B parametros, obtenido mediante tecnicas de merge de modelos (segun se deduce del sufijo "merge" en el identificador), y convertido a ONNX para su ejecucion con ONNX Runtime y el ecosistema optimum.

La relevancia de esta publicacion es acotada pero practica: ofrece pesos en un formato de inferencia portable (ONNX) con soporte de cache KV (task text-generation-with-past), lo que facilita el despliegue en entornos que no usan PyTorch directamente o que requieren exportaciones estaticas para CPU, GPU o aceleradores heterogeneos.

El repositorio ocupa 49.3 GB e incluye dos ficheros principales: model.onnx (32.12 GB, FP32) y model_fp16.onnx (17.14 GB, FP16). No se han publicado idiomas, benchmarks ni datos detallados de entrenamiento en la model card.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer autoregresivo tipo Llama (derivada de Llama 3.1 8B; detalles del merge no disponibles) |
| Parametros totales | 8B (segun la denominacion del modelo base) |
| Parametros activos | no disponible (no es MoE) |
| Longitud de contexto | no disponible en la model card; el modelo base Llama 3.1 soporta 128K tokens |
| Tipos de cuantizacion | FP32 y FP16 (los tags mencionan "quantized", pero la model card solo lista FP32 y FP16) |
| Idiomas soportados | no disponible |
| Licencia | other |
| Formato de pesos | ONNX (model.onnx, model_fp16.onnx) |

## Arquitectura y entrenamiento

El modelo reside sobre una arquitectura Llama (transformer decoder-only con attention causal, RoPE, GQA y SwiGLU en la familia 3.1). El checkpoint original procede de un merge identificado como "twinpath-14b8b-merge-tp_main", lo que sugiere una fusion de checkpoints derivados de Llama 3.1 8B, pero la informacion disponible no detalla el metodo de merge (p. ej. SLERP, DARE, TIES) ni los datasets empleados.

La exportacion ONNX se realizo con optimum (optimum.exporters.onnx.main_export) con la tarea text-generation-with-past, de modo que el grafo expone entradas y salidas de past key values para decodificacion autoregresiva con cache KV. No se documenta informacion sobre RLHF, DPO, datos de entrenamiento, numero de tokens ni innovaciones tecnicas adicionales.

## Capacidades

- Generacion de texto autoregresiva con cache KV (past_key_values) soportada por el grafo ONNX.
- Conversacional (pipeline_tag: text-generation, tag "conversational").
- Capacidad multilingue esperada por herencia de Llama 3.1, aunque no esta declarada explicitamente en la model card.
- Razonamiento, codigo y matematicas heredados del modelo base, sin datos especificos publicados para este merge.
- Tool calling y modo thinking: no disponible en la informacion proporcionada.
- Ejecucion con ONNX Runtime en distintos execution providers (CPUExecutionProvider, CUDAExecutionProvider, etc.).

## Casos de uso

- Despliegue en entornos sin PyTorch: integrar el modelo en servicios backend que solo admiten ONNX Runtime, aprovechando la exportacion con past_key_values para decodificacion eficiente con cache KV.
- Inferencia en CPU a escala moderada: usar model.onnx en CPUExecutionProvider para tareas de generacion de texto por lotes en escenarios donde no se dispone de GPU.
- Servicios de generacion de texto conversational: gracias al tag conversational y al origen Llama 3.1, puede emplearse en asistentes ligeros de chat para tareas de dominio acotado.
- Evaluacion de merges en pipelines ML: al ser un checkpoint de merge, sirve para comparar cualitativamente el efecto del merge "twinpath-14b8b" frente al Llama 3.1 8B original.
- Prototipado con optimum: usar ORTModelForCausalLM de optimum para validar rapidamente el modelo en entornos de investigacion sin configurar el stack PyTorch completo.
- Exportacion secundaria: partir del ONNX FP16 (17.14 GB) para aplicar posteriores cuantizaciones int8 y reempaquetar en formatos especificos de ONNX Runtime para produccion.
- Integracion en pipelines de generacion offline: procesar documentos o resumenes de forma por lotes en entornos con hardware heterogeneo gracias al formato portable.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible.

## Requisitos de hardware

- VRAM estimada para inferencia en FP16: ~17 GB (model_fp16.onnx); en FP32: ~32 GB (model.onnx).
- GPU recomendadas: A100 40GB, H100, L40S o RTX 6000 Ada para FP16/FP32; para FP16 cabe tambien en RTX 4090 (24 GB) con margen limitado para cache KV y longitudes moderadas.
- Consumer GPU: si cabe en GPUs de 24 GB (RTX 3090, RTX 4090) usando model_fp16.onnx; en GPUs de 16 GB no cabe en FP16 ni FP32, seria necesario cuantizar a int8.
- Opciones de despliegue: ONNX Runtime (CPUExecutionProvider, CUDAExecutionProvider, ROCM/TensorRT EP), optimum (ORTModelForCausalLM); no se documentan scripts para vLLM, llama.cpp, Ollama ni TGI.
- Latencia y throughput estimados: no disponible.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Formato | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| Llama-3.1-8B-twinpath-14b8b-merge-tp_main-ONNX | 8B | no disponible (base 128K) | ONNX | other | Hugging Face (liodon-ai) |
| vukien2301/Llama-3.1-8B-twinpath-14b8b-merge-tp_main | 8B | no disponible | safetensors | no disponible | Hugging Face |
| Llama 3.1 8B (original Meta) | 8B | 128K tokens | safetensors, GGUF | Llama 3.1 Community License | Hugging Face, amplio ecosistema |
| ONNX export generico de Llama 3.1 8B (p. ej. onnx-community) | 8B | 128K tokens | ONNX | Llama 3.1 Community License | Hugging Face |

## Limitaciones y advertencias

- Licencia "other" sin detalle: no se especifica en la model card que condiciones aplican; es imprescindible verificar la licencia del modelo base antes de cualquier uso comercial.
- La model card cita un fichero model_quantized.onnx en el ejemplo de Quick Start, pero la tabla de ficheros solo lista model.onnx y model_fp16.onnx: existe una inconsistencia documentada que puede dificultar el uso directo del snippet.
- El modelo es un merge de checkpoints cuyo origen y metodo no estan documentados; el comportamiento puede desviarse del Llama 3.1 8B original sin garantias.
- Riesgo de alucinacion inherente a los modelos generativos de 8B; no se han publicado evaluaciones de seguridad ni de calidad.
- Idiomas soportados no declarados; la cobertura multilingue no esta validada para este checkpoint.
- El repositorio ocupa 49.3 GB, lo que implica requisitos de almacenamiento y anchos de banda de descarga considerables.
- El tag "quantized" no se corresponde con ficheros cuantizados en la tabla; solo se ofrecen FP32 y FP16.

## Enlaces

- [Modelo en Hugging Face](https://huggingface.co/liodon-ai/Llama-3.1-8B-twinpath-14b8b-merge-tp_main-ONNX)
- [Modelo base: vukien2301/Llama-3.1-8B-twinpath-14b8b-merge-tp_main](https://huggingface.co/vukien2301/Llama-3.1-8B-twinpath-14b8b-merge-tp_main)
- [Perfil de Liodon AI en Hugging Face](https://huggingface.co/liodon-ai)
- [Repositorio de optimum](https://github.com/huggingface/optimum)
