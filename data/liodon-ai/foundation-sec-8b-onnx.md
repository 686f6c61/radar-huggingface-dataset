# liodon-ai/Foundation-Sec-8B-ONNX

## Resumen

Foundation-Sec-8B-ONNX es la exportacion a formato ONNX del modelo Foundation-Sec-8B, publicado originalmente por fdtn-ai y convertido por Liodon AI mediante la libreria `optimum` de Hugging Face. Se trata de un modelo de generacion de texto de 8.000 millones de parametros orientado al ambito de la ciberseguridad, segun se deduce de su denominacion y del repositorio base, y esta empaquetado en grafos ONNX con soporte de cache KV (`text-generation-with-past`) para decodificacion autorregresiva eficiente.

La relevancia de esta variante reside en el formato: al estar en ONNX, puede ejecutarse con ONNX Runtime en entornos donde no se desea depender de PyTorch, incluyendo despliegues en CPU, GPU con distintos execution providers o integraciones en aplicaciones .NET, C++ o Java. El repositorio ocupa 49,3 GB e incluye pesos en FP32 (32,13 GB) y FP16 (17,14 GB). No se dispone de informacion sobre arquitectura interna, datos de entrenamiento ni benchmarks en la documentacion proporcionada.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer (familia Llama, segun los tags del repositorio); detalles internos no disponibles |
| Parametros totales | 8.000 millones (aproximadamente, segun la denominacion 8B) |
| Parametros activos | No aplica (no es MoE) |
| Longitud de contexto | No disponible |
| Tipos de cuantizacion | FP32 (`model.onnx`, 32,13 GB) y FP16 (`model_fp16.onnx`, 17,14 GB); el README menciona `model_quantized.onnx` en el ejemplo de codigo, pero no figura en la tabla de ficheros |
| Idiomas soportados | No disponible |
| Licencia | Other (heredada del modelo base `fdtn-ai/Foundation-Sec-8B`) |
| Formato de pesos | ONNX (`model.onnx`, `model_fp16.onnx`) |

## Arquitectura y entrenamiento

El modelo base es `fdtn-ai/Foundation-Sec-8B`, un modelo de la familia Llama segun los tags del repositorio. La exportacion se realizo con `optimum.exporters.onnx.main_export` bajo la tarea `text-generation-with-past`, lo que produce un grafo que expone entradas y salidas de cache KV (`past_key_values.*.key` y `.value`) y permite decodificacion autorregresiva con cache sin recalcular el prefijo en cada paso.

No se dispone de informacion sobre el numero de tokens de entrenamiento, la composicion del dataset, el uso de RLHF o DPO, ni sobre innovaciones tecnicas especificas del modelo base. Tampoco se detalla si el modelo emplea tecnicas como decodificacion especulativa o atencion lineal. La unica informacion tecnica disponible es la derivada del proceso de exportacion a ONNX.

## Capacidades

- Generacion de texto autoregresiva con soporte de cache KV mediante ONNX Runtime.
- Ejecucion con distintos execution providers de ONNX Runtime (CPU, GPU, etc.).
- Integracion con `optimum.onnxruntime.ORTModelForCausalLM` para gestion automatica de la cache KV.
- Orientacion al dominio de ciberseguridad, segun la denominacion del modelo base (no se detallan capacidades concretas en la documentacion).
- Soporte de tool calling: no disponible en la informacion proporcionada.
- Soporte de agentes y razonamiento multi-paso: no disponible en la informacion proporcionada.
- Capacidades multilingues: no disponible en la informacion proporcionada.
- Capacidades especiales (vision, audio, modo de razonamiento): no disponible en la informacion proporcionada.

## Casos de uso

- Analisis de texto relacionado con ciberseguridad: el modelo puede procesar informes, alertas o descripciones tecnicas y generar resumenes o clasificaciones, aprovechando su orientacion al dominio segun la denominacion del modelo base.
- Despliegue en entornos sin PyTorch: al estar en formato ONNX, puede integrarse en aplicaciones .NET, C++ o Java mediante ONNX Runtime, lo que facilita su inclusion en pipelines corporativos donde no se permite el stack de PyTorch.
- Inferencia en CPU: la disponibilidad de pesos FP16 y la compatibilidad con `CPUExecutionProvider` permiten ejecutar el modelo en servidores sin GPU, aunque con latencia mayor.
- Generacion de texto en aplicaciones de linea de comandos o herramientas internas: el ejemplo del README muestra una integracion directa con `onnxruntime.InferenceSession` y `AutoTokenizer`, adecuada para prototipos rapidos.
- Servicio de generacion de texto en produccion con ONNX Runtime: el grafo con cache KV (`text-generation-with-past`) permite decodificacion eficiente en servidores con GPU mediante execution providers como CUDA o TensorRT.
- Evaluacion comparativa de formatos: este repositorio sirve como referencia para comparar el rendimiento de ONNX frente a safetensors o GGUF en el mismo modelo base, midiendo latencia y throughput en distintos hardware.
- Integracion en pipelines de CI/CD para pruebas de modelos: al ser un artefacto ONNX autocontenido, puede versionarse y desplegarse en entornos de test sin depender de conversiones en tiempo de ejecucion.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible.

## Requisitos de hardware

- VRAM estimada para inferencia: aproximadamente 32 GB en FP32 y 17 GB en FP16, solo para los pesos; a esto hay que sumar la memoria de la cache KV, que depende de la longitud de contexto (no disponible).
- GPU recomendadas: para FP16, GPUs con al menos 24 GB de VRAM (por ejemplo, RTX 4090, A10G) podrian ser insuficientes si la cache KV es grande; se recomienda A100 40 GB, H100 o GPUs con 40 GB o mas para FP16 con contexto largo. Para FP32 se requiere al menos 40 GB de VRAM.
- Cabe en consumer GPU: en FP16, tecnicamente cabe en una RTX 4090 (24 GB) si el contexto es corto y la cache KV es pequena, pero el margen es ajustado; en FP32 no cabe en ninguna GPU consumer actual.
- Opciones de despliegue: ONNX Runtime (con `CPUExecutionProvider`, `CUDAExecutionProvider`, `TensorrtExecutionProvider`, etc.), `optimum.onnxruntime.ORTModelForCausalLM`, y potencialmente servidores compatibles con ONNX como Triton Inference Server.
- Latencia y throughput estimados: no disponible en la informacion proporcionada.

## Comparativa con modelos similares

No se dispone de informacion suficiente sobre el modelo base ni sobre alternativas comparables en la documentacion proporcionada. Se indica "no disponible".

## Limitaciones y advertencias

- Sesgos conocidos: no disponible en la informacion proporcionada.
- Riesgo de alucinacion: no disponible en la informacion proporcionada; como todo modelo generativo de 8B, existe riesgo inherente de generar contenido incorrecto, especialmente en dominios tecnicos.
- Limitaciones de contexto o idioma: no disponible en la informacion proporcionada.
- Restricciones de licencia: la licencia es "other", heredada del modelo base `fdtn-ai/Foundation-Sec-8B`. Es imprescindible revisar los terminos de la licencia del modelo base antes de cualquier uso comercial, ya que "other" no especifica permisos concretos.
- Caveat importante: el README menciona `model_quantized.onnx` en el ejemplo de codigo, pero la tabla de ficheros solo lista `model.onnx` (FP32) y `model_fp16.onnx` (FP16). Verificar la existencia real del fichero cuantizado antes de usarlo.
- El repositorio tiene 0 descargas y 0 likes en el momento de la consulta, lo que indica que es una publicacion reciente y sin validacion comunitaria.
- La exportacion ONNX puede introducir diferencias numericas respecto al modelo original en PyTorch; se recomienda validar la calidad de las salidas frente al modelo base.
- El tamano del repositorio (49,3 GB) implica requisitos de almacenamiento y ancho de banda considerables para su descarga y despliegue.

## Enlaces

- Repositorio Hugging Face: https://huggingface.co/liodon-ai/Foundation-Sec-8B-ONNX
- Modelo base: https://huggingface.co/fdtn-ai/Foundation-Sec-8B
- Perfil del autor: https://huggingface.co/liodon-ai
- Libreria optimum: https://github.com/huggingface/optimum
