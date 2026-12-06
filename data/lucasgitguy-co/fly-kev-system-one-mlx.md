# Lucasgitguy-co/Fly-Kev-System-One-MLX

## Resumen

Fly-Kev-System-One-MLX es la conversión al formato MLX de Fly-Kev-System-One, un modelo de decisión con arquitectura personalizada inspirada en el conectoma de la mosca de la fruta (Drosophila melanogaster). Lo desarrolla el usuario Lucasgitguy-co y se distribuye bajo licencia MIT. No es un modelo de lenguaje generativo al uso: el autor lo etiqueta como "decision-model" y "connectome", y la model card indica explícitamente que su arquitectura es custom, por lo que llama.cpp, Ollama y mlx-lm no pueden ejecutarlo directamente.

El repositorio contiene contenedores sin pérdida de los tensores entrenados (nombres, formas y dtypes originales, con SHA-256 de cada tensor verificado tras la escritura en `parameters.json`). No se trata, por tanto, de pesos listos para inferencia con herramientas estándar, sino de un volcado de parámetros que requiere el código del proyecto y el script `tensor_export.py` para cargarse en MLX o convertirse a un state dict de PyTorch.

La relevancia de esta ficha es acotada: el modelo tiene 0 descargas, 0 likes, un repositorio de 0.0 GB y no publica parámetros, contexto, idiomas ni benchmarks en la información disponible. Se documenta aquí como referencia técnica de un experimento de arquitectura bioinspirada, no como candidato para despliegue en producción.

## Especificaciones técnicas

| Parámetro | Valor |
|---|---|
| Arquitectura | Personalizada (custom), inspirada en conectoma; no es un transformer estándar |
| Parámetros totales | no disponible |
| Parámetros activos | no disponible (no se indica que sea MoE) |
| Longitud de contexto | no disponible |
| Tipos de cuantización | no disponible (los contenedores MLX son lossless, sin cuantización) |
| Idiomas soportados | no disponible |
| Licencia | MIT |
| Formato de pesos | Contenedores MLX de tensores (carga vía `tensor_export.py`); existe también versión GGUF y versión original |

## Arquitectura y entrenamiento

La model card describe la arquitectura como "custom" y vincula el modelo al concepto de conectome (connectome), con la etiqueta "decision-model". No se especifica si se trata de una red recurrente, un grafo neuronal inspirado en el conectoma de la mosca, un transformer modificado ni ningún otro paradigma concreto. Tampoco se detalla el número de parámetros, la composición del dataset de entrenamiento, el número de tokens ni si hubo fases de RLHF, DPO o ajuste por preferencias.

El repositorio MLX es una conversión sin pérdida del modelo original Fly-Kev-System-One: se preservan nombres, formas y dtypes de los tensores, y cada tensor incluye su SHA-256 en `parameters.json` con verificación posterior a la escritura. El autor remite a la carpeta `calibration/README.md` para entender qué calibración aplica a este repositorio y a `training/` para el proceso de entrenamiento y fine-tuning, además de la herramienta externa `lvw-calibrate`. El código, los scripts de entrenamiento y la evaluación están en el repositorio de GitHub `Gitguy268/fly-system-one`.

## Capacidades

- Modelo de decisión: la etiqueta principal es "decision-model", orientado a tomar decisiones más que a generar texto libre.
- Inspiración en conectoma: la etiqueta "connectome" sugiere una topología de red basada en conexiones neuronales biológicas.
- Carga programática: los tensores pueden cargarse como arrays de MLX (`load_weights`) o como state dict de PyTorch (`torch_state`) para la red original.
- Sin soporte de tool calling ni function calling documentado.
- Sin soporte de agentes ni razonamiento multi-paso documentado.
- Capacidades multilingües: no disponibles.
- Sin modo thinking, visión ni audio documentados.

## Casos de uso

- Investigación en arquitecturas bioinspiradas: el modelo sirve como banco de pruebas para estudiar si una topología derivada de un conectoma puede resolver tareas de decisión; se cargaría con `tensor_export.py` y el código del proyecto para reproducir experimentos.
- Estudio de conversión de formatos: el repositorio permite analizar cómo se preservan tensores entre el formato original, GGUF y MLX, útil para quien investigue pipelines de exportación con verificación SHA-256.
- Experimentos de calibración: la carpeta `calibration/` y la herramienta `lvw-calibrate` permiten reproducir y comparar métodos de calibración sobre los mismos tensores.
- Docencia sobre conectomas: como material didáctico para explicar la relación entre topología neuronal biológica y redes artificiales, cargando los pesos en PyTorch con `torch_state`.
- Fine-tuning experimental: la carpeta `training/` documenta cómo reentrenar o ajustar el modelo, lo que permite usarlo como base para variantes propias.
- Reproducibilidad de investigación: al incluir hashes por tensor, es adecuado para verificar la integridad de artefactos en estudios que requieran trazabilidad de pesos.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la información disponible.

## Requisitos de hardware

- VRAM estimada: no disponible (no se publica el número de parámetros ni el tamaño de los tensores).
- GPU recomendadas: no disponible; al usar MLX, el entorno natural es Apple Silicon (chips M-series), aunque la carga vía `torch_state` permitiría GPUs NVIDIA si el código original lo soporta.
- Compatibilidad con GPU de consumo: no disponible.
- Opciones de despliegue: no es compatible con vLLM, llama.cpp, Ollama ni mlx-lm de forma directa; requiere el código del proyecto y `tensor_export.py`. Existe una versión GGUF, pero el autor advierte que la arquitectura custom impide ejecutarla con las herramientas estándar de GGUF.
- Latencia y throughput: no disponibles.

## Comparativa con modelos similares

No disponible. No se han identificado en la información proporcionada modelos comparables de la misma categoría (modelos de decisión basados en conectoma) con parámetros, contexto o benchmarks publicados.

## Limitaciones y advertencias

- Arquitectura no estándar: no se puede ejecutar con llama.cpp, Ollama ni mlx-lm, lo que limita su uso a quien integre el código del proyecto.
- Repositorio de 0.0 GB: el tamaño declarado sugiere que los pesos pueden no estar efectivamente alojados o que el conteo es incompleto; conviene verificar antes de descargar.
- Sin métricas publicadas: no hay benchmarks, evaluación ni datos de rendimiento que permitan valorar su calidad.
- Sin información sobre sesgos ni alucinación: al no documentarse el dataset de entrenamiento, no es posible evaluar sesgos conocidos.
- Idiomas y contexto no documentados: no se puede garantizar soporte multilingüe ni ventanas de contexto concretas.
- Licencia MIT: permite uso comercial y modificación, pero al no haber evaluación publicada, cualquier uso en producción asume un riesgo no cuantificado.
- Cero tracción comunitaria (0 descargas, 0 likes): no hay evidencia de validación externa ni de casos de uso reportados.
- Fechas del repositorio: creado y actualizado en diciembre de 2026 según los metadatos, lo que conviene contrastar con la fecha real de consulta.

## Enlaces

- Repositorio Hugging Face (MLX): https://huggingface.co/Lucasgitguy-co/Fly-Kev-System-One-MLX
- Repositorio original: https://huggingface.co/Lucasgitguy-co/Fly-Kev-System-One
- Versión GGUF: https://huggingface.co/Lucasgitguy-co/Fly-Kev-System-One-GGUF
- Código, entrenamiento y evaluación: https://github.com/Gitguy268/fly-system-one
- Herramienta de calibración: https://github.com/Gitguy268/lvw-calibrate
