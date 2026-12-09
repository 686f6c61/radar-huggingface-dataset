# Lucasgitguy-co/Unlimited-Vector-GGUF

## Resumen

Unlimited-Vector es un modelo de conversión de imagen a texto orientado a la vectorización de gráficos: recibe una imagen rasterizada (por ejemplo, un gráfico o un diagrama) y produce una representación vectorial en formato SVG. Lo desarrolla el autor independiente Lucasgitguy-co y se distribuye bajo licencia MIT. El repositorio que nos ocupa, Unlimited-Vector-GGUF, es una réplica en contenedores GGUF de los tensores del checkpoint original, con verificación criptográfica tensor a tensor.

La arquitectura es personalizada, no un transformer estándar de lenguaje, y el pipeline declarado es image-to-text. El recuento de parámetros reportado en safetensors es de 60.587, un valor muy reducido que sugiere una red compacta especializada en la tarea de vectorización más que un modelo generativo de propósito general. El repositorio pesa 6,7 GB y contiene 2.735 tensores distribuidos en 8 ficheros.

La relevancia de esta ficha es doble: por un lado, documenta una herramienta de nicho para pipelines de vectorización automática; por otro, advierte de una limitación práctica importante, ya que al tratarse de una arquitectura custom los contenedores GGUF no son ejecutables directamente con llama.cpp, Ollama ni mlx-lm, sino que requieren el código del proyecto y su script de exportación de tensores.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Personalizada (custom code), no compatible con runtimes de LLM estándar |
| Parametros totales | 60.587 (según safetensors) |
| Parametros activos | No aplica (no es un modelo MoE) |
| Longitud de contexto | No disponible |
| Tipos de cuantizacion | No disponible (el autor describe los GGUF como contenedores sin pérdida de los tensores originales) |
| Idiomas soportados | No disponible |
| Licencia | MIT |
| Formato de pesos | GGUF (también existen variantes original, MLX y ONNX) |

## Arquitectura y entrenamiento

La model card no describe la arquitectura interna más allá de calificarla como personalizada. El pipeline declarado es image-to-text y las etiquetas del repositorio apuntan a vectorización SVG, lo que sitúa al modelo en la familia de sistemas de conversión de imagen rasterizada a gráfico vectorial. El repositorio GGUF contiene 2.735 tensores en 8 ficheros, con nombres, formas y dtypes originales preservados, y cada tensor incluye su hash SHA-256 en `parameters.json`, verificado tras la escritura.

El autor indica que los scripts de entrenamiento, el código y la evaluación están en el repositorio de GitHub del proyecto, y que el directorio `training/` del repositorio explica cómo se entrenó el modelo y cómo ajustarlo finamente. No se especifican en la información disponible el número de tokens de entrenamiento, la composición del dataset ni si se aplicaron técnicas de RLHF o DPO. Tampoco se detalla ninguna innovación técnica concreta más allá del propio enfoque de vectorización y del empaquetado verificable de los pesos.

## Capacidades

- Conversión de imagen a texto en formato SVG: el modelo transforma una entrada visual en una representación vectorial.
- Vectorización de gráficos y diagramas, según las etiquetas del repositorio (svg, vectorization).
- Empaquetado de pesos verificable: cada tensor incluye hash SHA-256 comprobado tras la escritura.
- Exportación a múltiples runtimes: los tensores pueden cargarse como arrays de MLX o como state dict de PyTorch mediante `tensor_export.py`.
- Disponibilidad en cuatro formatos: original, GGUF, MLX y ONNX (este último para navegador con WebGPU).
- No se documentan capacidades de tool calling, razonamiento multi-paso, agentes, multilingüismo ni modos de pensamiento.

## Casos de uso

- Vectorización automática de logotipos e iconos: a partir de un PNG o JPEG rasterizado, el modelo genera un SVG editable que puede integrarse en flujos de diseño y mantener calidad a cualquier escala.
- Digitalización de diagramas técnicos: conversión de capturas de planos, esquemas o diagramas de flujo a SVG para su posterior edición en herramientas vectoriales.
- Preparación de activos web: generación de gráficos vectoriales ligeros para sustituir imágenes rasterizadas en sitios web, reduciendo peso y mejorando la escalabilidad.
- Reconstrucción de gráficos en documentos escaneados: extracción de figuras de PDF o escaneos y conversión a vectores para su reutilización en publicaciones.
- Integración en pipelines de diseño asistido: el formato ONNX con WebGPU permite ejecutar la vectorización en el navegador, sin enviar imágenes a un servidor.
- Prototipado e investigación: al ser un modelo pequeño (60.587 parámetros) y con licencia MIT, resulta adecuado para experimentar con técnicas de vectorización y ajuste fino sobre dominios propios.
- Despliegue en entornos con recursos limitados: el tamaño reducido del modelo y la disponibilidad de variantes MLX y ONNX facilitan su ejecución en hardware modesto o en el cliente.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible. La model card únicamente documenta una comprobación de integridad: los 2.735 tensores del repositorio GGUF son idénticos, valor a valor, al checkpoint original en el commit `1867ee8`, por lo que los resultados publicados en la model card del modelo base son aplicables a esta copia sin cambios. No se proporcionan métricas de calidad de vectorización, MMLU, HumanEval ni similares.

## Requisitos de hardware

- VRAM estimada para inferencia: no disponible de forma explícita; con 60.587 parámetros y un repositorio de 6,7 GB, el espacio en disco es el factor dominante más que la VRAM.
- GPU recomendadas: no disponibles; el tamaño del modelo sugiere que cualquier GPU moderna es suficiente, pero no se documentan requisitos oficiales.
- Compatibilidad con GPU de consumo: probable por el reducido número de parámetros, aunque no confirmado en la información disponible.
- Opciones de despliegue: llama.cpp, Ollama y mlx-lm no pueden ejecutar estos GGUF directamente debido a la arquitectura personalizada. Es necesario usar `tensor_export.py` junto con el código del proyecto. Existe una variante ONNX para navegador con WebGPU y una variante MLX.
- Latencia y throughput: no disponibles.

## Comparativa con modelos similares

No disponible. La información proporcionada no incluye modelos comparables de la misma categoría (vectorización imagen a SVG) ni datos de rendimiento que permitan una comparación rigurosa.

## Limitaciones y advertencias

- Los ficheros GGUF no son ejecutables con llama.cpp, Ollama ni mlx-lm: la arquitectura es personalizada y requiere el código del proyecto y el script `tensor_export.py`.
- El recuento de parámetros (60.587) es extraordinariamente bajo para un modelo de imagen a texto, lo que limita la complejidad de las tareas que puede abordar.
- No se documentan los idiomas soportados ni el comportamiento multilingüe.
- No se detallan sesgos conocidos, riesgo de alucinación ni limitaciones de contexto; al generar SVG, existe riesgo de producir geometrías inválidas o mal formadas que requieran validación posterior.
- La licencia MIT permite uso comercial, pero conviene revisar las dependencias del código del proyecto y de los scripts de exportación.
- El modelo base pertenece a un autor independiente con pocas descargas (608) y likes (2), por lo que la comunidad y el soporte son limitados.
- El repositorio se actualizó por última vez el 8 de diciembre de 2026; verificar la vigencia del código asociado antes de usarlo en producción.

## Enlaces

- Repositorio GGUF: https://huggingface.co/Lucasgitguy-co/Unlimited-Vector-GGUF
- Modelo base: https://huggingface.co/Lucasgitguy-co/Unlimited-Vector
- Variante MLX: https://huggingface.co/Lucasgitguy-co/Unlimited-Vector-MLX
- Variante ONNX: https://huggingface.co/Lucasgitguy-co/Unlimited-Vector-ONNX
- Código, entrenamiento y evaluación: https://github.com/Gitguy268/unlimited-vector
- Scripts de verificación: https://github.com/Gitguy268/lvw-clone/tree/main/bench-sweep
- Herramienta de calibración: https://github.com/Gitguy268/lvw-calibrate
