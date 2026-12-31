# lester-kuhic/mossy-ModernBERT-large

## Resumen

mossy-ModernBERT-large es un fork del modelo encoder answerdotai/ModernBERT-large, publicado por el usuario lester-kuhic en Hugging Face. Se trata de un modelo de tipo encoder (family ModernBERT) orientado a tareas de relleno de máscaras (fill-mask) y, por extensión, a tareas de comprensión de lenguaje natural como clasificación, extracción de entidades o recuperación semántica. El modelo base ModernBERT-large es conocido por combinar un encoder de tipo transformer con mejoras como atención con rotación posicional (RoPE), atención alterna local/global y una ventana de contexto ampliada respecto a BERT clásico.

El repositorio tiene 395.881.664 parámetros de pesos completos según los metadatos del Hub, un tamaño de 7,5 GB y está disponible en formatos PyTorch, ONNX y safetensors. La licencia es Apache 2.0 y el único idioma declarado es inglés. La model card es mínima: únicamente indica que es un fork de answerdotai/ModernBERT-large en una revisión concreta del código fuente, sin detalles sobre datos de entrenamiento, ajuste fino ni benchmarks.

Su relevancia es limitada: al ser un fork sin documentación adicional, no aporta información sobre qué modificación o ajuste se ha aplicado respecto al modelo base. Para evaluar su utilidad conviene remitirse a las especificaciones y resultados publicados del modelo original answerdotai/ModernBERT-large.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Encoder transformer (familia ModernBERT) |
| Parametros totales | 395.881.664 |
| Parametros activos | no disponible (no es MoE) |
| Longitud de contexto | no disponible en la informacion proporcionada |
| Tipos de cuantizacion | no disponible (el repo incluye pesos en safetensors, PyTorch y ONNX) |
| Idiomas soportados | ingles (en) |
| Licencia | Apache 2.0 |
| Formato de pesos | safetensors, PyTorch, ONNX |

## Arquitectura y entrenamiento

El modelo deriva de answerdotai/ModernBERT-large, un encoder de tipo transformer. ModernBERT introduce mejoras sobre BERT clásico como codificación posicional rotatoria (RoPE), atención alterna entre capas locales y globales, y una ventana de contexto ampliada. Al tratarse de un modelo de tipo encoder, su salida natural es una representación contextual por token, adecuada para tareas discriminativas y de fill-mask, no para generación autoregresiva.

La model card no documenta el proceso de entrenamiento del fork: no se indica número de tokens, composición del dataset, ni si hubo ajuste fino, destilación o cuantización. La etiqueta `base_model:quantized:answerdotai/ModernBERT-large` sugiere que el repositorio contiene una versión cuantizada del modelo base, pero no se especifica el esquema de cuantización ni los datos empleados. Tampoco se describe ninguna innovación técnica propia del fork.

## Capacidades

- Relleno de máscaras (fill-mask): tarea declarada en el pipeline del Hub.
- Representaciones contextuales de tokens y frases, útiles para clasificación, NER, similitud semántica y recuperación.
- Procesamiento de texto en inglés únicamente.
- No se documenta soporte de tool calling ni function calling.
- No se documenta soporte de agentes ni razonamiento multi-paso.
- No se documenta capacidad multilingüe más allá del inglés.
- No se documentan capacidades especiales (visión, audio, modo thinking).

## Casos de uso

- Relleno de máscaras en herramientas de edición de texto: el pipeline fill-mask permite sugerir tokens faltantes en fragmentos en inglés, aprovechando la representación bidireccional del encoder.
- Clasificación de textos en inglés: usando la representación del token [CLS] o pooling, el modelo puede alimentar clasificadores de sentimiento, spam o categorización de documentos.
- Extracción de entidades nombradas (NER): las representaciones por token permiten etiquetar entidades en textos en inglés mediante una cabeza de clasificación.
- Búsqueda semántica y recuperación: los embeddings del encoder pueden indexarse para recuperación densa de documentos en inglés.
- Filtrado y moderación de contenido: clasificación de fragmentos de texto para detectar categorías concretas en pipelines de moderación.
- Evaluación de similitud entre frases: comparación de embeddings para deduplicación o agrupamiento de textos en inglés.
- Prototipado de pipelines de NLP: al estar disponible en ONNX y safetensors, puede integrarse en entornos de inferencia ligeros para pruebas de concepto.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible.

## Requisitos de hardware

- VRAM estimada para inferencia en fp32: aproximadamente 1,6 GB solo para pesos (395,9 M de parámetros × 4 bytes), más memoria de activaciones y contexto.
- VRAM estimada en fp16/bf16: aproximadamente 0,8 GB para pesos.
- GPU recomendadas: cualquier GPU con al menos 4 GB de VRAM para inferencia en fp16; GPU de clase A100, H100 o RTX 4090 sobran para este tamaño.
- Cabe en GPU de consumo: sí, en tarjetas como RTX 3060, RTX 4060 o superiores con cuantización o fp16.
- Opciones de despliegue: transformers (librería declarada), ONNX Runtime (el repo incluye ONNX) y, potencialmente, servidores de inferencia compatibles con modelos encoder; no se documenta compatibilidad con llama.cpp, Ollama, vLLM o TGI.
- Latencia y throughput estimados: no disponible.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Tarea | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| mossy-ModernBERT-large | 395,9 M | no disponible | fill-mask (encoder) | Apache 2.0 | Hugging Face (52 descargas) |
| answerdotai/ModernBERT-large | no disponible en la informacion | no disponible | encoder | Apache 2.0 | Hugging Face (modelo base) |
| BERT-large | no disponible en la informacion | no disponible | encoder | Apache 2.0 | Hugging Face |

La comparativa se limita al modelo base y a BERT-large como referencia de categoría; no se dispone de datos de rendimiento para comparar numéricamente.

## Limitaciones y advertencias

- La model card es mínima y no documenta datos de entrenamiento, ajuste fino ni evaluación; no hay garantía de que el fork se comporte igual que el modelo base.
- El modelo solo declara soporte de inglés; su uso en castellano no está respaldado.
- Riesgo de alucinación no aplica en sentido generativo, pero sí de predicciones erróneas en fill-mask y tareas discriminativas.
- Al ser un encoder, no es adecuado para generación de texto libre ni para tareas de razonamiento multi-paso.
- La etiqueta de cuantización sugiere pesos cuantizados, pero no se especifica el esquema; conviene verificar la precisión antes de usar en producción.
- Licencia Apache 2.0 permite uso comercial, pero se recomienda revisar la licencia y condiciones del modelo base answerdotai/ModernBERT-large.
- El repositorio tiene muy pocas descargas y likes, lo que reduce la evidencia comunitaria sobre su calidad y estabilidad.

## Enlaces

- Hugging Face: https://huggingface.co/lester-kuhic/mossy-ModernBERT-large
- Modelo base: https://huggingface.co/answerdotai/ModernBERT-large
