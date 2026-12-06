# cyburn/TripoSplat-flow-ONNX-fp16

## Resumen

TripoSplat-flow-ONNX-fp16 es la exportación a ONNX del modelo de flujo (sampling) de TripoSplat, un sistema de reconstrucción 3D a partir de una sola imagen basado en gaussian splatting, desarrollado originalmente por VAST-AI-Research. Esta versión concreta, publicada por el usuario cyburn, convierte únicamente la etapa de flow del pipeline original a formato ONNX con pesos en fp16, manteniendo entradas y salidas en fp32 y un tamaño de lote fijo de 1.

El modelo resuelve la fase de muestreo generativo del pipeline image-to-3D de TripoSplat: dado un latente condicionado por la imagen de entrada, produce la representación latente que posteriormente decodifican el octree y el decodificador gaussiano. No es un modelo autónomo: requiere el resto de grafos del pipeline (encoder de imagen DINOv3, VAE, octree y decodificador gaussiano), que no están incluidos en este repositorio.

Su relevancia es práctica: permite ejecutar la etapa de sampling de TripoSplat en entornos que dependen de ONNX Runtime (por ejemplo, despliegues en C++, .NET o aplicaciones con runtime propio) sin necesidad de PyTorch, y con pesos en fp16 que reducen el peso del repositorio a 0,8 GB. La licencia es MIT, heredada del código y pesos originales de VAST.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Modelo de flujo (flow matching) para generacion 3D por gaussian splatting, exportado a ONNX |
| Parametros totales | no disponible |
| Parametros activos | no aplica (no es MoE) |
| Longitud de contexto | no disponible (no es un modelo de lenguaje) |
| Tipos de cuantizacion | fp16 en pesos; entradas y salidas en fp32 |
| Idiomas soportados | no disponible (modelo imagen-a-3D, sin capacidades linguisticas) |
| Licencia | MIT (Copyright 2026 VAST) |
| Formato de pesos | ONNX (grafo exportado, pesos fp16) |

## Arquitectura y entrenamiento

El modelo es la etapa de flow (sampling) del pipeline TripoSplat, un sistema de generación de representaciones 3D mediante gaussian splatting condicionado por una imagen. La exportación a ONNX requirió dos reescrituras: sustituir el embedding rotatorio complejo por operaciones cos/sin reales, y representar la atención mediante `com.microsoft.MultiHeadAttention`, lo que obliga a usar ONNX Runtime como motor de inferencia. El modelo opera con batch size 1 y fue validado en CUDA con ONNX Runtime 1.29 y 1.32.

No se dispone de información sobre el número de parámetros, el volumen de datos de entrenamiento, la composición del dataset ni si se aplicaron técnicas de RLHF o DPO (no aplicables en un modelo generativo 3D de este tipo). La validación publicada compara dos imágenes de prueba contra el modelo PyTorch fp32 original, con un error relativo en el latente de 0,011 y 0,023 respectivamente.

## Capacidades

- Generación de latentes 3D a partir de una imagen de entrada, como etapa intermedia del pipeline TripoSplat.
- Producción de representaciones compatibles con gaussian splatting 3D (la decodificación final requiere los grafos de octree y decodificador gaussiano, no incluidos).
- Ejecución en ONNX Runtime con soporte CUDA, lo que permite integración en aplicaciones no basadas en PyTorch.
- Inferencia con batch size 1 (no soporta procesamiento por lotes en esta exportación).
- No incluye capacidades de texto, código, matemáticas, visión general, tool calling ni razonamiento multi-paso.
- No incluye el encoder de imagen DINOv3, que debe obtenerse por separado y tiene su propia licencia.

## Casos de uso

- Integración en aplicaciones nativas no-PyTorch: al estar exportado a ONNX, el modelo puede cargarse desde C++, C# o Rust mediante ONNX Runtime, lo que facilita incorporar la etapa de sampling de TripoSplat en herramientas de escritorio o móviles sin dependencia de PyTorch.
- Reconstrucción 3D en pipelines de producción con GPU: el uso de CUDA Execution Provider de ONNX Runtime permite ejecutar la etapa de flow en servidores con GPU, reduciendo el peso del modelo a 0,8 GB gracias a los pesos fp16.
- Prototipado de generación 3D desde una sola imagen: combinado con los demás grafos del pipeline TripoSplat (encoder DINOv3, VAE, octree y decodificador gaussiano), permite generar activos 3D a partir de fotografías para previsualización rápida.
- Despliegue en entornos con restricciones de memoria: los pesos fp16 y el batch size 1 hacen que el modelo sea adecuado para GPUs con VRAM limitada, siempre que se disponga de los grafos restantes del pipeline.
- Investigación en exportación ONNX de modelos generativos 3D: sirve como referencia de cómo reescribir atención y embeddings rotatorios complejos para exportar modelos de flow matching a ONNX.
- Automatización de contenido 3D en herramientas de diseño: la licencia MIT permite integrar la etapa de sampling en productos comerciales, siempre que se respeten las licencias de los componentes adicionales (como DINOv3).

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible. La model card únicamente reporta una validación cualitativa/cuantitativa frente al modelo PyTorch fp32: error relativo en el latente de 0,011 y 0,023 en dos imágenes de prueba.

## Requisitos de hardware

- VRAM estimada para inferencia: no disponible de forma explícita; el repositorio pesa 0,8 GB en pesos fp16, por lo que el modelo cabe holgadamente en GPUs consumer, pero el consumo real depende del grafo y del runtime.
- GPU recomendadas: cualquier GPU con soporte CUDA compatible con ONNX Runtime (probado en CUDA con ONNX Runtime 1.29 y 1.32); no se especifican modelos concretos.
- Cabe en GPU consumer: sí, previsiblemente, dado el tamaño de 0,8 GB, aunque no se detalla el modelo mínimo probado.
- Opciones de despliegue: ONNX Runtime con CUDA Execution Provider (obligatorio por el uso de `com.microsoft.MultiHeadAttention`); no compatible con llama.cpp, Ollama, vLLM ni TGI.
- Latencia y throughput estimados: no disponibles.

## Comparativa con modelos similares

| Modelo | Tipo | Parametros | Contexto | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| cyburn/TripoSplat-flow-ONNX-fp16 | Flow ONNX fp16 (etapa de sampling) | no disponible | no aplica | MIT | Hugging Face, 0 descargas |
| VAST-AI/TripoSplat (original) | Pipeline completo PyTorch | no disponible | no aplica | MIT | Hugging Face / GitHub |
| Otros modelos image-to-3D (p. ej. TripoSR, InstantMesh) | Reconstruccion 3D | no disponible | no aplica | variable | Hugging Face |

La comparación se limita al modelo base original, ya que no se dispone de datos de benchmarks ni de especificaciones detalladas de alternativas en la información proporcionada.

## Limitaciones y advertencias

- El repositorio contiene únicamente el modelo de flow; no incluye el encoder de imagen (DINOv3), el VAE, el octree ni el decodificador gaussiano, por lo que no es funcional de forma autónoma.
- Requiere ONNX Runtime obligatoriamente debido al uso de `com.microsoft.MultiHeadAttention`; no funciona con otros runtimes ONNX genéricos.
- Batch size fijo de 1: no soporta procesamiento por lotes.
- La licencia MIT cubre este export, pero el encoder DINOv3 tiene su propia licencia que debe revisarse por separado para uso comercial.
- No es un modelo avalado por VAST; es una exportación de terceros (cyburn) y puede presentar divergencias respecto al original.
- No dispone de capacidades lingüísticas, de razonamiento ni de tool calling; cualquier expectativa en ese sentido es incorrecta.
- Riesgo de alucinación geométrica: como modelo generativo 3D, puede producir geometrías plausibles pero incorrectas respecto a la imagen de entrada.
- Sin descargas ni validación comunitaria: no hay evidencia de uso en producción más allá de las dos imágenes de prueba reportadas por el autor.

## Enlaces

- Hugging Face: https://huggingface.co/cyburn/TripoSplat-flow-ONNX-fp16
- Modelo base: https://huggingface.co/VAST-AI/TripoSplat
- Repositorio original: https://github.com/VAST-AI-Research/TripoSplat
