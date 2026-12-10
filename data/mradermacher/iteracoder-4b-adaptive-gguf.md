# mradermacher/IteraCoder-4B-Adaptive-GGUF

## Resumen

IteraCoder-4B-Adaptive-GGUF es la versión cuantizada en formato GGUF del modelo IteraCoder-4B-Adaptive, publicado por el usuario mradermacher a partir de los pesos originales de IteraCompute. Se trata de una conversión estática orientada a inferencia local mediante llama.cpp y herramientas compatibles, que ofrece múltiples niveles de cuantización (desde Q2_K hasta Q8_0, además de F16 e IQ4_XS) para adaptarse a distintos presupuestos de memoria.

El repositorio tiene un tamaño de 1,0 GB y los pesos en safetensors del modelo base suman 333.514.240 parámetros, lo que sitúa al modelo en la categoría de modelos pequeños (aproximadamente 0,33 mil millones de parámetros, pese al "4B" del nombre comercial). Esta discrepancia entre el nombre y el recuento real de parámetros es un dato relevante para cualquier evaluación técnica.

La relevancia de esta ficha radica en que permite desplegar el modelo en hardware muy modesto, incluidas CPU y GPUs de gama de entrada, pero la información pública disponible es extremadamente limitada: no se especifican licencia, idiomas, arquitectura ni datos de entrenamiento en la model card del repositorio GGUF, que únicamente referencia el modelo original.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | no disponible (modelo base: IteraCoder-4B-Adaptive de IteraCompute) |
| Parametros totales | 333.514.240 (pesos safetensors del modelo base) |
| Parametros activos | no disponible (no se indica que sea MoE) |
| Longitud de contexto | no disponible |
| Tipos de cuantizacion | F16, Q8_0, Q6_K, Q5_K_M, Q5_K_S, Q4_K_M, Q4_K_S, Q3_K_L, Q3_K_M, Q3_K_S, Q2_K, IQ4_XS |
| Idiomas soportados | no disponible |
| Licencia | no disponible |
| Formato de pesos | GGUF (cuantizaciones estáticas); el modelo base en safetensors |

## Arquitectura y entrenamiento

No se dispone de información sobre la arquitectura interna del modelo base en la documentación proporcionada. El nombre "IteraCoder" sugiere una orientación a generación de código, y el sufijo "Adaptive" podría indicar algún mecanismo de adaptación, pero no hay confirmación técnica en la model card. Tampoco se documentan el número de tokens de entrenamiento, la composición del dataset ni si se aplicaron técnicas de RLHF, DPO o ajuste supervisado.

La model card del repositorio GGUF solo incluye metadatos de la conversión (versión de cuantización 2, tipo de conversión "hf", salida cuantizada) y la lista de cuantizaciones generadas. No hay información sobre innovaciones técnicas como decodificación especulativa, atención lineal o mecanismos híbridos.

## Capacidades

- Generación de texto: capacidad genérica esperable en un modelo de lenguaje, sin detalles publicados.
- Generación de código: inferida del nombre "IteraCoder", sin benchmarks ni ejemplos que lo confirmen.
- Tool calling / function calling: no disponible.
- Soporte de agentes y razonamiento multi-paso: no disponible.
- Capacidades multilingües: no disponible.
- Capacidades especiales (modo thinking, visión, audio): no disponible.

## Casos de uso

- Inferencia local en CPU: al tratarse de un modelo de ~0,33 mil millones de parámetros en GGUF, puede ejecutarse en portátiles sin GPU dedicada mediante llama.cpp, con cuantizaciones Q4_K_M o Q5_K_M para equilibrar tamaño y calidad.
- Prototipado rápido de asistentes de código: útil para experimentar con pipelines de generación de código en entornos de desarrollo sin infraestructura de GPU, aunque sin garantías de calidad por falta de benchmarks.
- Despliegue en dispositivos de borde: el reducido tamaño permite integración en aplicaciones de escritorio o embebidas con requisitos de memoria mínimos.
- Pruebas de integración con llama.cpp y Ollama: sirve como modelo de prueba para validar cadenas de cuantización y despliegue antes de migrar a modelos mayores.
- Filtrado y clasificación de texto ligera: tareas de etiquetado o resumen corto donde el coste computacional es prioritario sobre la calidad máxima.
- Educación y experimentación: adecuado para estudiar el impacto de distintas cuantizaciones (Q2_K frente a Q8_0) en la calidad de salida con hardware limitado.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible.

## Requisitos de hardware

- VRAM estimada: inferior a 1 GB en cuantizaciones Q4_K_M o Q5_K_M; en torno a 0,7 GB en F16 para los pesos del modelo base de 333 millones de parámetros.
- GPU recomendadas: cualquier GPU con al menos 2 GB de VRAM; también funciona en CPU.
- Cabe en GPU de consumo: sí, en prácticamente cualquier GPU moderna (GTX 1050, RTX 3050, RTX 4090) e incluso en iGPU con memoria compartida.
- Opciones de despliegue: llama.cpp, Ollama, LM Studio y cualquier runtime compatible con GGUF. vLLM y TGI no son la vía habitual para GGUF de este tamaño, aunque existen soportes parciales.
- Latencia y throughput: no disponibles; por el tamaño, se espera inferencia en tiempo real en CPU moderna, pero no hay cifras publicadas.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Licencia | Formato | Disponibilidad |
|---|---|---|---|---|---|
| IteraCoder-4B-Adaptive-GGUF | 333.514.240 | no disponible | no disponible | GGUF | Hugging Face (mradermacher) |
| Qwen2.5-Coder-0.5B | ~0,5 mil millones | 32K | Apache 2.0 | safetensors, GGUF | Hugging Face |
| SmolLM2-360M | ~0,36 mil millones | 8K | Apache 2.0 | safetensors, GGUF | Hugging Face |

La comparación con Qwen2.5-Coder-0.5B y SmolLM2-360M es orientativa por rango de tamaño; no hay datos de rendimiento del modelo IteraCoder que permitan una comparación cuantitativa.

## Limitaciones y advertencias

- Información pública muy escasa: no se documentan licencia, idiomas, contexto ni datos de entrenamiento, lo que impide evaluar su idoneidad para producción.
- Discrepancia de nomenclatura: el nombre indica "4B" pero el recuento real de parámetros es de ~0,33 mil millones; conviene verificar el modelo base antes de asumir capacidades.
- Riesgo de alucinación: inherente a modelos de lenguaje pequeños, probablemente acentuado por el reducido número de parámetros.
- Calidad limitada en tareas complejas: razonamiento multi-paso, matemáticas avanzadas y código de producción quedan fuera del alcance esperable de un modelo de este tamaño.
- Cuantizaciones agresivas (Q2_K, Q3_K_S) pueden degradar notablemente la calidad; se recomienda Q4_K_M o superior para uso real.
- Restricciones de licencia para uso comercial: no disponibles; debe consultarse la licencia del modelo base en IteraCompute/IteraCoder-4B-Adaptive antes de cualquier despliegue comercial.
- Sin garantías de mantenimiento: el repositorio muestra 0 descargas y 0 likes, lo que sugiere escasa validación por la comunidad.

## Enlaces

- Repositorio GGUF: https://huggingface.co/mradermacher/IteraCoder-4B-Adaptive-GGUF
- Modelo base: https://huggingface.co/IteraCompute/IteraCoder-4B-Adaptive
