# bambocher/Qwen3.5-0.8B-oQ5-mtp

## Resumen

Qwen3.5-0.8B-oQ5-mtp es una cuantización mixta del modelo Qwen3.5-0.8B, publicada por el usuario bambocher mediante la herramienta oQ (oMLX v0.7.3). El checkpoint está empaquetado en formato MLX, lo que lo orienta al ecosistema de Apple Silicon (frameworks MLX y mlx-lm), y conserva tres componentes diferenciados: el modelo de lenguaje (0,752B parámetros lógicos), una torre de visión (0,101B) y una cabeza MTP (multi-token prediction, 0,020B) para decodificación especulativa.

El modelo base pertenece a la familia Qwen3.5 de Alibaba, en su variante más pequeña de aproximadamente 0,8 mil millones de parámetros. La cuantización aplicada no es uniforme: combina pesos afines de 5 bits (77,2% de los pesos lógicos), 6 bits (8,0%), 8 bits (2,9%) y BF16 sin cuantizar (11,8%), con un promedio efectivo de 6,909 bits por peso. El resultado ocupa 0,703 GiB de almacenamiento, lo que permite ejecutarlo en Macs con memoria unificada modesta.

La relevancia de esta ficha es doble: por un lado, documenta una técnica de cuantización mixta poco habitual (oQ) que preserva capas sensibles en mayor precisión; por otro, confirma que la familia Qwen3.5 incorpora visión y decodificación especulativa mediante cabeza MTP incluso en su tamaño más pequeño. La información pública disponible sobre el modelo base y sobre esta cuantización concreta es limitada, por lo que varios campos se marcan como no disponibles.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer (familia Qwen3.5), con torre de visión y cabeza MTP; pesos en formato MLX |
| Parametros totales | 873.438.784 (0,873B) |
| Parametros activos | No aplica (no es MoE) |
| Longitud de contexto | No disponible |
| Tipos de cuantizacion | Cuantización mixta oQ: affine 5-bit grupo 64 (77,193%), affine 6-bit grupo 64 (8,047%), affine 8-bit grupo 64 (2,945%), BF16 (11,815%); promedio efectivo 6,909 bits/peso |
| Idiomas soportados | No disponible |
| Licencia | No disponible |
| Formato de pesos | safetensors (MLX), librería mlx |

Desglose de almacenamiento por componente:

| Componente | Pesos logicos | Almacenamiento |
|---|---|---|
| Modelo de lenguaje | 0,752B | 0,536 GB / 0,499 GiB |
| Visión | 0,101B | 0,201 GB / 0,187 GiB |
| Cabeza MTP | 0,020B | 0,017 GB / 0,016 GiB |
| Total | 0,873B | 0,754 GB / 0,703 GiB |

## Arquitectura y entrenamiento

La arquitectura del modelo base es un transformer de la familia Qwen3.5, en su variante de menor tamaño (aproximadamente 0,8B parámetros). El checkpoint cuantizado conserva tres bloques funcionales: el modelo de lenguaje principal, una torre de visión de 0,101B parámetros que habilita entrada multimodal de imágenes, y una cabeza MTP de 0,020B parámetros orientada a la predicción de múltiples tokens por paso, técnica empleada para decodificación especulativa y aceleración de la generación.

La cuantización se realizó con oQ (oMLX v0.7.3), un esquema de precisión mixta que asigna distintos anchos de bit según la sensibilidad de cada tensor: la mayor parte de los pesos (77,2%) se almacenan en affine 5-bit con grupo de 64, mientras que un 11,8% permanece en BF16 y un subconjunto menor usa 6 y 8 bits. El autor actualizó el checkpoint el 2026-11-01 con la versión v0.7.3 de oMLX. No se dispone de información sobre el número de tokens de entrenamiento, la composición del dataset ni si el modelo base recibió RLHF o DPO.

## Capacidades

- Generación de texto y razonamiento general, heredadas del modelo base Qwen3.5-0.8B.
- Procesamiento de imágenes mediante la torre de visión incluida (0,101B parámetros), lo que permite tareas de comprensión visual.
- Decodificación especulativa mediante la cabeza MTP, que puede acelerar la inferencia al predecir varios tokens por paso.
- Capacidades multilingües: no disponibles en la información proporcionada.
- Soporte de tool calling / function calling: no disponible en la información proporcionada.
- Soporte de agentes y razonamiento multi-paso: no disponible en la información proporcionada.
- Modo thinking explícito: no disponible en la información proporcionada.

## Casos de uso

- Inferencia local en Apple Silicon: el checkpoint en formato MLX (0,703 GiB) se ejecuta con mlx-lm en Macs con memoria unificada de 8 GB o superior, lo que permite prototipar asistentes conversacionales sin conexión a la nube.
- Procesamiento de documentos con imágenes: la torre de visión permite extraer texto y describir contenido de capturas o escaneos en un pipeline local, útil para clasificación de facturas o tickets.
- Aceleración de generación con MTP: la cabeza de predicción multi-token puede aprovecharse en tareas de generación larga (resúmenes, redacción) para reducir la latencia por token en hardware Apple.
- Prototipado de aplicaciones multimodales: al caber en un portátil, sirve para validar interfaces de chat con imagen antes de migrar a modelos mayores en servidor.
- Filtrado y clasificación de texto a pequeña escala: su tamaño reducido permite procesar lotes de textos en local para etiquetado, moderación o enrutamiento.
- Educación e investigación: útil para estudiar el efecto de la cuantización mixta (5/6/8 bits y BF16) en la calidad de salida frente al modelo original, gracias a la documentación detallada de la distribución de bits.
- Asistente embebido en herramientas de escritorio: integrable en apps macOS mediante MLX, con consumo de memoria bajo y sin dependencia de API externa.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la información disponible.

## Requisitos de hardware

- VRAM/memoria estimada: aproximadamente 0,75 GB de pesos más overhead de activaciones y caché KV; en la práctica, entre 1,5 y 3 GB de memoria unificada para contextos moderados (estimación, no dato publicado).
- GPU recomendadas: Apple Silicon (series M1, M2, M3, M4) por el formato MLX. No está pensado para CUDA sin conversión previa.
- Cabe en GPU de consumo: sí, en cualquier Mac con 8 GB o más de memoria unificada; también cabría en GPUs NVIDIA de 8 GB tras convertir los pesos a GGUF o safetensors estándar.
- Opciones de despliegue: mlx-lm y ecosistema MLX (formato nativo). Para otras plataformas sería necesaria una conversión a GGUF (llama.cpp, Ollama) o a safetensors estándar (vLLM, TGI), no documentada por el autor.
- Latencia y throughput: no disponibles.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Vision | Licencia | Formato |
|---|---|---|---|---|---|
| Qwen3.5-0.8B-oQ5-mtp (esta ficha) | 0,873B | No disponible | Sí (torre de 0,101B) | No disponible | MLX safetensors |
| Qwen3.5-0.8B (base) | ~0,8B | No disponible | Sí | No disponible | safetensors |
| Qwen2.5-0.5B-Instruct | 0,494B | 32.768 tokens | No | Apache 2.0 | safetensors, GGUF |
| Llama 3.2 1B Instruct | 1,24B | 131.072 tokens | No | Llama 3.2 Community | safetensors, GGUF |

La comparación con Qwen2.5-0.5B y Llama 3.2 1B es orientativa por tamaño, no por generación: ambos son modelos de la generación anterior sin visión ni cabeza MTP. No se dispone de datos de rendimiento del modelo base Qwen3.5-0.8B para establecer comparaciones cuantitativas.

## Limitaciones y advertencias

- La licencia no está declarada en la información disponible; antes de un uso comercial debe verificarse la licencia del modelo base Qwen3.5-0.8B en su repositorio original.
- El autor advierte que el checkpoint se re-cuantizó el 2026-11-01 con oMLX v0.7.3; las copias anteriores pueden diferir y conviene volver a descargarlo.
- Al ser una cuantización de 5 bits mayoritaria, es esperable cierta degradación de calidad frente al modelo en BF16, especialmente en tareas de razonamiento matemático o código; no se han publicado evaluaciones que la cuantifiquen.
- Riesgo de alucinación inherente a un modelo de 0,8B parámetros: su capacidad de razonamiento y su conocimiento factual son limitados en comparación con modelos de mayor tamaño.
- El formato MLX limita el despliegue directo a Apple Silicon; en otras plataformas requiere conversión no documentada por el autor.
- No hay información sobre sesgos, idiomas soportados ni comportamiento en contextos largos.
- El repositorio tiene un número muy bajo de descargas (26) y ningún like, por lo que carece de validación comunitaria.
- No se dispone de pipeline declarado ni de datos de evaluación, lo que dificulta verificar su calidad en producción.

## Enlaces

- Hugging Face: https://huggingface.co/bambocher/Qwen3.5-0.8B-oQ5-mtp
- Herramienta de cuantización oQ (oMLX): https://github.com/jundot/omlx
