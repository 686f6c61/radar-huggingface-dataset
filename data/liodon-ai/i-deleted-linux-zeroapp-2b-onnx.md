# liodon-ai/I-Deleted-Linux-ZeroApp-2B-ONNX

## Resumen

I-Deleted-Linux-ZeroApp-2B-ONNX es la exportación al formato ONNX del modelo de generación de texto alesha-pro/I-Deleted-Linux-ZeroApp-2B, publicada por Liodon AI. Se trata de un artefacto de conversión, no de un modelo entrenado desde cero: el trabajo del autor consiste en transformar los pesos originales a un grafo ONNX compatible con `onnxruntime`, con soporte de caché KV (task `text-generation-with-past`) para decodificación autorregresiva eficiente. El resultado está pensado para despliegues en producción donde se prefiera el runtime de ONNX frente a PyTorch nativo, tanto en CPU como en GPU.

El repositorio incluye dos ficheros de pesos: una versión FP32 de 10,07 GB y una versión FP16 de 5,39 GB orientada a execution providers de GPU. El tamaño del repo (15,5 GB) es coherente con la suma de ambos grafos más los ficheros auxiliares. La exportación se realizó con la librería `optimum` de Hugging Face.

La relevancia de esta ficha es limitada por la escasez de información publicada: no hay datos sobre arquitectura interna, composición del dataset de entrenamiento, benchmarks ni idiomas soportados del modelo base. La model card se limita a documentar el proceso de exportación y el uso básico del grafo ONNX.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | no disponible (modelo base de generación de texto; la model card solo indica pipeline `text-generation`) |
| Parametros totales | 2B (según el nombre del modelo) |
| Parametros activos | no aplica (no se indica que sea MoE) |
| Longitud de contexto | no disponible |
| Tipos de cuantizacion | FP32 (`model.onnx`, 10,07 GB) y FP16 (`model_fp16.onnx`, 5,39 GB); la model card menciona `model_quantized.onnx` en el ejemplo de código pero no lo lista en la tabla de ficheros |
| Idiomas soportados | no disponible |
| Licencia | other (heredada del modelo base; sin texto de licencia publicado) |
| Formato de pesos | ONNX (grafo con entradas/salidas de past key-value) |

## Arquitectura y entrenamiento

No hay información publicada sobre la arquitectura interna del modelo base alesha-pro/I-Deleted-Linux-ZeroApp-2B. Por el nombre y el pipeline (`text-generation`) se infiere un transformer decoder-only de aproximadamente 2.000 millones de parámetros, pero no se detalla el número de capas, dimensiones ocultas, mecanismo de atención ni vocabulario. Tampoco se documenta el proceso de entrenamiento: número de tokens, composición del dataset, uso de RLHF o DPO, ni innovaciones técnicas.

Lo único verificable es el proceso de exportación: se empleó `optimum.exporters.onnx.main_export` con la tarea `text-generation-with-past`, de modo que el grafo ONNX expone entradas y salidas de past key-value para permitir decodificación autorregresiva con caché KV. Esta decisión es relevante para el rendimiento en inferencia, ya que evita recalcular el contexto completo en cada token generado.

## Capacidades

- Generación de texto autoregresiva (pipeline `text-generation`).
- Decodificación con caché KV gracias a la exportación `text-generation-with-past`.
- Ejecución en CPU mediante `CPUExecutionProvider` de `onnxruntime`.
- Ejecución en GPU mediante execution providers de ONNX Runtime (la variante FP16 está pensada para ello).
- Integración con `optimum.onnxruntime.ORTModelForCausalLM` para gestión automática del caché KV.
- Tool calling, function calling, agentes, razonamiento multi-paso, visión, audio, thinking mode y capacidades multilingües: no disponibles en la información publicada.

## Casos de uso

- Despliegue en infraestructura ONNX-first: equipos que ya operan `onnxruntime` en producción pueden servir este modelo sin introducir una dependencia de PyTorch, usando la variante FP16 en GPU o FP32 en CPU.
- Inferencia en CPU sin GPU: la variante FP32 de 10,07 GB permite ejecutar el modelo en servidores sin acelerador, útil para entornos con requisitos estrictos de portabilidad de runtime.
- Servicios de generación de texto de baja latencia en GPU: la variante FP16 (5,39 GB) con past key-value reduce el coste por token frente a recalcular el contexto.
- Integración en pipelines con `optimum`: el wrapper `ORTModelForCausalLM` abstrae la gestión del caché KV, lo que facilita sustituir el backend PyTorch por ONNX en aplicaciones existentes de Hugging Face.
- Prototipado y evaluación de modelos de 2B parámetros: el tamaño contenido permite experimentar con generación de texto en hardware moderado antes de escalar a modelos mayores.
- Validación de exportaciones ONNX: el repositorio sirve como referencia de un grafo `text-generation-with-past` correctamente construido para equipos que necesiten replicar el proceso con sus propios modelos.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la información disponible.

## Requisitos de hardware

- VRAM estimada: alrededor de 5,4 GB para la variante FP16 (más overhead de activaciones y caché KV) y alrededor de 10,1 GB para la variante FP32.
- GPU recomendadas: cualquier GPU con al menos 8 GB de VRAM para FP16 (RTX 3070/4060 Ti en adelante); A100 o H100 si se busca throughput alto con lotes grandes.
- Cabe en GPU de consumo: sí, la variante FP16 en tarjetas con 8 GB o más; la FP32 requiere 12 GB o más.
- Opciones de despliegue: ONNX Runtime (`CPUExecutionProvider`, `CUDAExecutionProvider`), `optimum.onnxruntime.ORTModelForCausalLM`; no se documenta soporte para vLLM, llama.cpp, Ollama ni TGI.
- Latencia y throughput: no disponibles.

## Comparativa con modelos similares

No disponible. La información publicada no identifica modelos comparables ni ofrece métricas que permitan establecer una comparación rigurosa con alternativas de 2B parámetros.

## Limitaciones y advertencias

- La licencia es "other" y no se publica el texto de la licencia; antes de cualquier uso comercial es imprescindible consultar los términos del modelo base alesha-pro/I-Deleted-Linux-ZeroApp-2B.
- No hay información sobre sesgos, datos de entrenamiento ni evaluación de seguridad; el riesgo de alucinación es desconocido pero inherente a cualquier modelo generativo de este tamaño.
- La model card menciona `model_quantized.onnx` en el ejemplo de código, pero la tabla de ficheros solo lista `model.onnx` y `model_fp16.onnx`; conviene verificar qué ficheros están realmente disponibles antes de desplegar.
- No se documentan idiomas soportados ni longitud de contexto, lo que impide garantizar un comportamiento correcto en castellano o en contextos largos.
- El repositorio es una exportación, no un modelo original: cualquier corrección o mejora debe hacerse sobre el modelo base y reexportarse.
- El tamaño del repo (15,5 GB) implica costes de descarga y almacenamiento considerables para un modelo de 2B parámetros.
- No se documenta soporte para decodificación especulativa ni optimizaciones adicionales más allá del caché KV.

## Enlaces

- Repositorio Hugging Face: https://huggingface.co/liodon-ai/I-Deleted-Linux-ZeroApp-2B-ONNX
- Modelo base: https://huggingface.co/alesha-pro/I-Deleted-Linux-ZeroApp-2B
- Optimum (herramienta de exportación): https://github.com/huggingface/optimum
- Perfil del autor: https://huggingface.co/liodon-ai
