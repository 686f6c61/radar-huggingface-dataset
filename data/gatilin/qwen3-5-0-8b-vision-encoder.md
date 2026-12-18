# gatilin/qwen3.5-0.8b-vision-encoder

## Resumen

`gatilin/qwen3.5-0.8b-vision-encoder` es un componente extraído de forma no oficial del modelo multimodal Qwen/Qwen3.5-0.8B. Contiene únicamente el codificador visual y el módulo merger: 153 tensores del prefijo `model.visual.*` (patch embedder, bloques transformer y merger visual), con nombres y valores preservados respecto al checkpoint original. No incluye el modelo de lenguaje ni el pipeline completo de inferencia multimodal.

El paquete está pensado para desarrolladores e investigadores que quieran analizar, reutilizar o comparar el codificador visual de Qwen3.5-0.8B de forma aislada, sin cargar el modelo completo. El repo ocupa 0,2 GB y los metadatos del Hub reportan 100.592.896 parámetros en los pesos. Se publica bajo licencia Apache 2.0, igual que el modelo fuente.

Su relevancia es acotada pero útil: permite estudiar la atención visual y las activaciones del encoder con bajo coste de recursos, y el autor incluye comparativas experimentales frente a variantes VisionPsy2 (850M y 490M) sobre COCO128. No es un modelo listo para producción: no responde preguntas ni ejecuta tareas multimodales por sí solo.

## Especificaciones técnicas

| Parámetro | Valor |
|---|---|
| Arquitectura | Codificador visual transformer (componente `model.visual.*` de Qwen3.5-0.8B: patch embedder, bloques transformer y merger visual) |
| Parámetros totales | 100.592.896 (metadatos del Hub) |
| Parámetros activos | No aplica (no es MoE) |
| Longitud de contexto | No disponible |
| Tipos de cuantización | No disponible (pesos en safetensors; el autor valida en CPU FP32) |
| Idiomas soportados | No disponible (el componente no procesa texto) |
| Licencia | Apache 2.0 |
| Formato de pesos | safetensors |

## Arquitectura y entrenamiento

El componente corresponde al codificador visual de Qwen3.5-0.8B, extraído en la revisión `2fc06364715b967f1860aea9cf38778875588b17`. Incluye 153 tensores: el patch embedder visual, los bloques transformer del encoder y el merger visual que proyecta las características hacia el espacio del modelo de lenguaje. Los buffers RoPE deterministas no persistentes se reconstruyen en el loader, ya que no forman parte del checkpoint.

El autor no documenta datos de entrenamiento propios: los pesos provienen íntegramente del modelo base Qwen/Qwen3.5-0.8B. La validación realizada consiste en una prueba de humo en CPU FP32 con una imagen de COCO128 redimensionada a 64 × 64, usando el patch, la normalización y la configuración de merge del modelo fuente; las salidas fueron finitas. El autor advierte que esta prueba a resolución reducida no cubre el presupuesto de píxeles por defecto del procesador de imágenes, ni vídeo, ni el modelo de lenguaje, ni la calidad de tareas extremo a extremo. La procedencia se verificó comparando metadatos SHA-256 y tamaño de un espejo en ModelScope con el shard oficial de Hugging Face, y mediante lectura de rangos seleccionados; el archivo fuente completo no se descargó ni se hasheó de forma independiente.

## Capacidades

- Extracción de características de imagen mediante el codificador visual (`image-feature-extraction`).
- Generación de activaciones y mapas de atención por capa para análisis e interpretabilidad.
- Integración con la clase oficial `Qwen3_5VisionModel` de Transformers mediante el helper `load_visual`.
- Uso con el procesador de imágenes y la configuración visual del modelo fuente (`source_config.json`, `preprocessor_config.json`).
- No incluye generación de texto, razonamiento, tool calling, agentes ni capacidades multilingües: el modelo de lenguaje no está presente.
- No realiza respuesta visual a preguntas (VQA) ni recuperación multimodal por sí solo.

## Casos de uso

- Análisis de interpretabilidad visual: cargar el encoder aislado y extraer activaciones y matrices de atención por capa para estudiar cómo representa la imagen el modelo Qwen3.5-0.8B, sin coste de cargar el LLM.
- Comparación de variantes de encoder: el autor incluye scripts y resultados para comparar el encoder base con VisionPsy2 850M y 490M mediante divergencia Jensen–Shannon sobre COCO128, reproducible con este componente.
- Investigación de sensibilidad a resolución: evaluar cómo cambian las activaciones entre 128 × 128 y 256 × 256, útil para decidir presupuestos de píxeles en pipelines multimodales.
- Estudio de preprocesado (aspect ratio): comparar redimensionado cuadrado directo frente al smart resize con preservación de aspecto del procesador Qwen2VL, con presupuesto de 65.536 píxeles.
- Extracción de embeddings visuales para recuperación o clustering: usar el merger visual para obtener representaciones de imagen en un espacio compatible con el LLM fuente, en tareas de indexación o búsqueda.
- Prototipado de nuevos encoders o adaptadores: servir como referencia congelada del encoder oficial al entrenar cabezas o adaptadores visuales alternativos.
- Validación de extracciones de componentes: comprobar la fidelidad de exportaciones parciales de checkpoints comparando salidas frente a la implementación oficial de Transformers.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks de tareas (MMLU, HumanEval, GSM8K, etc.) en la información disponible. El autor sí publica métricas de comparación de atención sobre COCO128 (128 imágenes, 12 capas, tres pares de modelos), con divergencia Jensen–Shannon media en nats:

| Comparación | Capa 0 | Capa 5 | Capa 11 |
|---|---|---|---|
| Base vs VisionPsy2 850M (128 × 128) | 0,000214 | 0,002476 | 0,017040 |
| Base vs VisionPsy2 490M (128 × 128) | 0,000543 | 0,004508 | 0,023133 |
| Base vs VisionPsy2 850M (256 × 256) | 0,000264 | 0,005159 | 0,031445 |
| Base vs VisionPsy2 490M (256 × 256) | 0,000674 | 0,007218 | 0,035987 |

En la capa 11 a 128 × 128, el base fue más cercano a 850M en 114 de 128 imágenes; a 256 × 256, en 96 de 128. Con preprocesado que preserva aspecto (presupuesto de 65.536 píxeles), la divergencia en la capa final fue 0,028067 frente a 850M y 0,034968 frente a 490M. Las reconstrucciones de atención se verificaron contra la implementación oficial con error absoluto máximo inferior a 5×10⁻⁶ (128 × 128) y 8×10⁻⁶ (256 × 256). El autor advierte que COCO128 es un conjunto de conveniencia y que estos números no establecen mecanismos causales ni rendimiento en tareas.

## Requisitos de hardware

- VRAM estimada para inferencia: menos de 1 GB en FP32 para los 100,6 M de parámetros del componente (el repo pesa 0,2 GB en safetensors); en BF16/FP16, aproximadamente 0,2 GB de pesos más activaciones.
- GPU recomendadas: cualquier GPU con al menos 2 GB de VRAM es suficiente; no requiere A100 ni H100. Funciona en CPU, como demuestra la prueba de humo del autor en FP32.
- Cabe en cualquier GPU de consumo (RTX 3060, RTX 4090, etc.) e incluso en portátiles integradas.
- Opciones de despliegue: carga mediante Transformers con la clase `Qwen3_5VisionModel` y el helper `load_visual` incluido; no se documentan integraciones con vLLM, llama.cpp, Ollama ni TGI para este componente aislado.
- Latencia y throughput estimados: no disponibles; la única referencia es la prueba de humo en CPU FP32 con una imagen de 64 × 64.

## Comparativa con modelos similares

| Modelo | Parámetros | Contexto | Rendimiento | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| gatilin/qwen3.5-0.8b-vision-encoder | 100,6 M (encoder visual) | No disponible | Sin benchmarks de tarea; métricas de atención frente a VisionPsy2 | Apache 2.0 | Hugging Face (0 descargas) |
| Qwen/Qwen3.5-0.8B (modelo fuente completo) | No disponible en la información | No disponible | No disponible | Apache 2.0 | Hugging Face |
| VisionPsy2 850M (variante visual comparada) | 850 M | No disponible | Divergencias de atención frente al base en COCO128 | No disponible | No disponible |
| VisionPsy2 490M (variante visual comparada) | 490 M | No disponible | Divergencias de atención frente al base en COCO128 | No disponible | No disponible |

No se dispone de datos suficientes para comparar con otros encoders visuales de referencia (CLIP, SigLIP, etc.) en la información proporcionada.

## Limitaciones y advertencias

- Componente incompleto: no incluye el modelo de lenguaje ni el pipeline multimodal; no puede responder preguntas ni ejecutar tareas extremo a extremo.
- Exportación no oficial: no es una publicación de los autores originales de Qwen; el autor lo indica explícitamente.
- Validación limitada: la prueba de humo usa una sola imagen a 64 × 64 en CPU FP32; no cubre el presupuesto de píxeles por defecto, vídeo ni calidad de tareas.
- Procedencia parcial: el archivo fuente completo no se descargó ni se hasheó de forma independiente; la verificación se basa en metadatos de un espejo y lecturas de rangos seleccionados.
- Los resultados de comparación de atención usan COCO128, un conjunto de conveniencia, y correspondencias estructurales de índices de cabeza; no establecen causalidad ni rendimiento downstream.
- Las comparativas de resolución y aspecto cambian el número de tokens visuales (192–256 frente a 256), por lo que no son comparaciones estrictamente controladas.
- Licencia Apache 2.0 heredada del modelo fuente; se recomienda revisar la model card y el LICENSE upstream para los términos completos.
- Riesgo de alucinación: no aplica directamente al encoder, pero cualquier pipeline que lo combine con un LLM debe gestionar los riesgos habituales del LLM.
- Sesgos: no disponibles; dependen de los datos de entrenamiento del modelo fuente, no documentados en esta ficha.

## Enlaces

- Hugging Face: https://huggingface.co/gatilin/qwen3.5-0.8b-vision-encoder
- Modelo base: https://huggingface.co/Qwen/Qwen3.5-0.8B
- Comparativa de atención (resumen): comparisons/qwen35_three_model_attention_128_summary.json (en el repo)
- Comparativa de resolución: comparisons/qwen35_three_model_resolution_comparison.json (en el repo)
- Comparativa de aspecto: comparisons/qwen35_three_model_aspect_comparison.json (en el repo)
- Validación: validation.json (en el repo)
- Mapeo de tensores: tensor_mapping.json y extraction.json (en el repo)
