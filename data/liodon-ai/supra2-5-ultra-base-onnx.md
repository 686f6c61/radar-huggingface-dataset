# liodon-ai/Supra2.5-Ultra-Base-ONNX

## Resumen

Supra2.5-Ultra-Base-ONNX es la exportación a formato ONNX del modelo de lenguaje SupraLabs/Supra2.5-Ultra-Base, publicada por Liodon AI. No se trata de un modelo entrenado desde cero, sino de una conversión de pesos orientada a la inferencia con ONNX Runtime, con tres variantes de precisión (FP32, FP16 e INT8 dinámico). El repositorio ocupa 1,2 GB en total y está etiquetado con la arquitectura qwen3, lo que sugiere que el modelo base deriva de la familia Qwen 3.

La relevancia de esta publicación es práctica: permite ejecutar el modelo en entornos donde ONNX Runtime es el runtime de referencia (servidores Windows, despliegues embebidos, aceleración con DirectML o OpenVINO) sin depender de PyTorch. El grafo se exportó con `optimum` para la tarea `text-generation-with-past`, de modo que expone entradas y salidas de clave-valor para decodificación autorregresiva con caché.

La información pública es muy escasa: no hay detalles de parámetros, contexto, idiomas ni datos de entrenamiento en la model card, y el repositorio no registra descargas ni interacciones en el momento de redactar esta ficha. Todo lo que no figura en la información proporcionada se marca como no disponible.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | transformer decoder-only, etiquetada como qwen3 (según tags del repo) |
| Parametros totales | no disponible |
| Parametros activos | no disponible |
| Longitud de contexto | no disponible |
| Tipos de cuantizacion | FP32 (0,69 GB), FP16 (0,37 GB), INT8 dinámico weight-only sin calibración (0,17 GB) |
| Idiomas soportados | no disponible |
| Licencia | other (heredada del modelo base; condiciones no detalladas) |
| Formato de pesos | ONNX (`model.onnx`, `model_fp16.onnx`, `model_quantized.onnx`) |

## Arquitectura y entrenamiento

El artefacto es una exportación ONNX de un transformer decoder-only. La model card indica que se generó con `optimum.exporters.onnx.main_export` usando la tarea `text-generation-with-past`, lo que implica que el grafo incluye entradas y salidas de past key-values para reutilizar la caché KV entre pasos de decodificación. Los tags del repositorio incluyen `qwen3`, por lo que la arquitectura subyacente corresponde presumiblemente a la familia Qwen 3, aunque no se confirma el número de capas, dimensión oculta ni cabezas de atención.

No hay información sobre el entrenamiento del modelo base: ni número de tokens, ni composición del dataset, ni si hubo RLHF, DPO o ajuste instructivo. La variante publicada se denomina "Base", lo que sugiere un modelo preentrenado sin alineamiento conversacional, pero esto no se confirma en la documentación. La cuantización INT8 es dinámica y solo afecta a pesos, sin calibración con datos, lo que simplifica el proceso pero puede degradar más la precisión que una cuantización estática.

## Capacidades

- Generación de texto autorregresiva con caché KV, adecuada para completado y continuación de prompts.
- Ejecución sobre ONNX Runtime con distintos execution providers (CPU, CUDA, DirectML, etc.).
- Tres niveles de precisión para equilibrar memoria y calidad (FP32, FP16, INT8).
- Compatibilidad con el wrapper `ORTModelForCausalLM` de `optimum`, que gestiona automáticamente el bookkeeping de la caché KV.
- Capacidades de razonamiento, código, matemáticas o tool calling: no disponibles en la información proporcionada.
- Soporte multilingüe: no disponible.
- Modo thinking, visión o audio: no disponibles.

## Casos de uso

- Despliegue en servidores Windows con ONNX Runtime y DirectML: el formato ONNX permite acelerar la inferencia sin instalar PyTorch ni CUDA, usando el execution provider de DirectML sobre GPUs consumer.
- Inferencia en CPU de bajo coste: la variante INT8 de 0,17 GB cabe en memoria de contenedores pequeños y permite servir generación de texto en entornos sin GPU.
- Integración en pipelines de CI/CD para pruebas de regresión: el modelo exportado se puede cargar con `onnxruntime` en tests automatizados sin dependencias pesadas.
- Prototipado rápido de aplicaciones de completado de texto: la API de `ORTModelForCausalLM` reduce el código necesario para arrancar un servidor de generación.
- Evaluación comparativa de precisión entre FP32, FP16 e INT8: el repositorio incluye las tres variantes, lo que facilita medir la degradación de calidad por cuantización en un mismo modelo.
- Despliegue en dispositivos edge o entornos embebidos: el tamaño reducido de la variante cuantizada y la ausencia de dependencia de PyTorch lo hacen apto para hardware limitado.
- Base para fine-tuning posterior en formato ONNX: aunque el flujo habitual es entrenar en PyTorch y exportar después, el artefacto sirve como referencia de exportación reproducible.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la información disponible.

## Requisitos de hardware

- VRAM estimada: no disponible con precisión porque se desconocen los parámetros totales; como referencia, los ficheros ocupan 0,69 GB (FP32), 0,37 GB (FP16) y 0,17 GB (INT8), a lo que hay que sumar la memoria de la caché KV y activaciones.
- GPU recomendadas: no disponibles; cualquier GPU compatible con los execution providers de ONNX Runtime (CUDA, DirectML, TensorRT) podría ejecutar las variantes FP16 e INT8.
- GPU consumer: la variante INT8 (0,17 GB) y la FP16 (0,37 GB) son compatibles con GPUs consumer de gama media en términos de memoria de pesos; el consumo real depende del contexto y del batch.
- Opciones de despliegue: ONNX Runtime (CPUExecutionProvider, CUDAExecutionProvider, DirectMLExecutionProvider), `optimum.onnxruntime.ORTModelForCausalLM`, y servidores compatibles con ONNX.
- Latencia y throughput: no disponibles.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Formato | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| Supra2.5-Ultra-Base-ONNX | no disponible | no disponible | ONNX (FP32/FP16/INT8) | other | Hugging Face, 0 descargas |
| SupraLabs/Supra2.5-Ultra-Base | no disponible | no disponible | safetensors (presumible) | other | Hugging Face (modelo base) |
| Alternativas de la familia Qwen 3 | no disponible | no disponible | safetensors, GGUF | Apache 2.0 (según variante) | Hugging Face |

No se dispone de datos suficientes para una comparativa cuantitativa con modelos de la misma categoría.

## Limitaciones y advertencias

- La model card no documenta sesgos, datos de entrenamiento ni evaluación de calidad; no hay garantías sobre el comportamiento del modelo en producción.
- Al ser una variante "Base", es probable que no esté alineada para conversación ni instrucciones, pero esto no se confirma.
- La cuantización INT8 dinámica sin calibración puede degradar la perplejidad y la coherencia en comparación con FP32; conviene validar la calidad antes de usarla en producción.
- La licencia es "other" y no se detallan sus condiciones; es necesario revisar la licencia del modelo base antes de cualquier uso comercial.
- No se especifican idiomas soportados ni longitud de contexto, lo que impide planificar despliegues con requisitos concretos.
- El repositorio no registra descargas ni likes, por lo que no hay evidencia de uso en la comunidad.
- Riesgo de alucinación: no evaluado en la información disponible.

## Enlaces

- Repositorio ONNX: https://huggingface.co/liodon-ai/Supra2.5-Ultra-Base-ONNX
- Modelo base: https://huggingface.co/SupraLabs/Supra2.5-Ultra-Base
- Herramienta de exportación (optimum): https://github.com/huggingface/optimum
- Perfil del autor: https://huggingface.co/liodon-ai
