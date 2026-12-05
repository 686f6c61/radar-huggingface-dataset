# HardyCamila/hardy_sherpa

## Resumen

HardyCamila/hardy_sherpa es un modelo de lenguaje publicado en Hugging Face por el usuario HardyCamila bajo licencia Apache 2.0. El repositorio contiene 752.161.600 parámetros reales en formato safetensors, lo que lo sitúa en la franja de los modelos de aproximadamente 750 millones de parámetros, un tamaño pensado para inferencia eficiente en hardware modesto. La model card publicada es prácticamente vacía: solo declara la licencia, sin descripción, arquitectura, datos de entrenamiento ni resultados de evaluación.

El modelo se distribuye con pesos en ONNX y GGUF, lo que indica que el autor ha priorizado la portabilidad y el despliegue en entornos de inferencia locales (llama.cpp, ONNX Runtime) por encima de integraciones con frameworks de servido de gran escala. Los tags incluyen "endpoints_compatible" y "conversational", lo que sugiere compatibilidad con la API de inferencia de Hugging Face y un uso orientado a diálogo, aunque no se aporta ninguna especificación que lo respalde.

La relevancia de esta ficha es limitada y debe leerse con cautela: con 589 descargas, cero likes y una model card sin contenido técnico, no es posible verificar capacidades, calidad ni procedencia de los datos. Cualquier evaluación en producción exigiría una validación empírica propia antes de adoptarlo.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | no disponible (no declarada en la model card) |
| Parametros totales | 752.161.600 |
| Parametros activos | no disponible (no se indica que sea MoE) |
| Longitud de contexto | no disponible |
| Tipos de cuantizacion | no disponible (se distribuyen pesos ONNX y GGUF; niveles concretos no especificados) |
| Idiomas soportados | no disponible |
| Licencia | Apache 2.0 |
| Formato de pesos | safetensors, ONNX, GGUF |

## Arquitectura y entrenamiento

No se ha publicado información sobre la arquitectura del modelo. El recuento de parámetros (752.161.600) es consistente con un transformer decoder-only de escala ~750M, pero la model card no confirma esta hipótesis ni detalla número de capas, dimensión oculta, cabezas de atención ni tipo de atención (completa, GQA, sliding window). Tampoco se indica si emplea alguna variante híbrida o de estado recurrente.

Respecto al entrenamiento, no hay datos sobre volumen de tokens, composición del dataset, idiomas de preentrenamiento, ni sobre si se aplicaron fases de ajuste supervisado, RLHF o DPO. La ausencia de esta información impide evaluar la calidad del corpus, el riesgo de contaminación por benchmarks y la cobertura lingüística. La única señal técnica es la presencia de exportaciones ONNX y GGUF, que sugiere un flujo de conversión orientado a inferencia en CPU y GPU de consumo, pero no aporta información sobre el proceso de entrenamiento.

## Capacidades

- Generación de texto conversacional: el tag "conversational" indica que el modelo está orientado a diálogo multi-turno, aunque no se especifica el formato de prompt ni las plantillas de chat.
- Compatibilidad con endpoints de inferencia de Hugging Face: el tag "endpoints_compatible" sugiere que puede desplegarse mediante la API de inferencia alojada, sin garantías adicionales.
- Inferencia en ONNX Runtime y llama.cpp: la disponibilidad de pesos ONNX y GGUF permite ejecución local fuera de frameworks de Python.
- Tool calling / function calling: no disponible.
- Soporte de agentes y razonamiento multi-paso: no disponible.
- Capacidades multilingües: no disponible; no se declaran idiomas.
- Capacidades especiales (modo thinking, visión, audio): no disponible.

## Casos de uso

- Prototipado de chatbots locales: al disponer de pesos GGUF, el modelo puede cargarse en llama.cpp u Ollama para construir un asistente conversacional de prueba en una máquina sin GPU dedicada, aceptando la incertidumbre sobre la calidad de las respuestas.
- Experimentación académica con modelos de ~750M: útil como baseline de pequeño tamaño en estudios de eficiencia de inferencia o de cuantización, comparando variantes ONNX frente a GGUF sobre el mismo checkpoint.
- Despliegue en entornos con requisitos de licencia permisiva: la licencia Apache 2.0 permite uso comercial y modificación sin obligación de compartir derivados, lo que facilita integrarlo en productos propietarios tras una validación propia.
- Pruebas de integración con la API de inferencia de Hugging Face: el tag "endpoints_compatible" permite evaluar el modelo como endpoint gestionado en pipelines de demostración, sin necesidad de aprovisionar infraestructura.
- Generación de texto auxiliar en aplicaciones de bajo consumo: tareas como resumen de frases cortas, reformulación o clasificación ligera podrían abordarse en CPU, siempre que una evaluación empírica confirme la calidad mínima requerida.
- Evaluación comparativa de exportaciones: el repositorio permite medir latencia y throughput de un mismo modelo en formato ONNX frente a GGUF, un caso práctico para equipos que deciden su stack de inferencia.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la información disponible.

## Requisitos de hardware

- VRAM estimada para inferencia: un modelo de ~752M parámetros ocupa aproximadamente 1,5 GB en FP16 y alrededor de 0,4-0,8 GB en cuantizaciones de 4-8 bits, sin contar caché KV ni overhead del runtime. Estas cifras son estimaciones por tamaño, no datos publicados por el autor.
- GPU recomendadas: cualquier GPU con al menos 4 GB de VRAM debería alojar el modelo en FP16; para cuantizaciones de 4 bits basta con 2 GB. No hay recomendaciones oficiales.
- GPU de consumo: cabe con holgura en RTX 3060, RTX 4060, RTX 4090 y GPUs integradas con memoria unificada suficiente, así como en CPU mediante llama.cpp.
- Opciones de despliegue: llama.cpp y Ollama para los pesos GGUF; ONNX Runtime para los pesos ONNX; la API de inferencia de Hugging Face por el tag "endpoints_compatible". No se confirma soporte de vLLM ni TGI.
- Latencia y throughput: no disponibles; no se han publicado mediciones.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Licencia | Formatos | Notas |
|---|---|---|---|---|---|
| HardyCamila/hardy_sherpa | 752.161.600 | no disponible | Apache 2.0 | safetensors, ONNX, GGUF | Model card vacía, sin benchmarks |
| Qwen2.5-0.5B | ~494M | 32.768 tokens | Apache 2.0 | safetensors, GGUF | Model card completa y benchmarks publicados |
| Qwen2.5-1.5B | ~1.540M | 32.768 tokens | Apache 2.0 | safetensors, GGUF | Rango de tamaño superior, evaluación pública |
| SmolLM2-360M | ~362M | 8.192 tokens | Apache 2.0 | safetensors, GGUF | Alternativa pequeña con documentación detallada |

La comparación se basa en el tamaño y la licencia, no en rendimiento medido, ya que hardy_sherpa no publica evaluaciones. Frente a alternativas como Qwen2.5-0.5B o SmolLM2-360M, la diferencia principal no es técnica sino de trazabilidad: aquellos documentan arquitectura, datos y resultados, mientras que este repositorio no permite verificar ninguna de esas dimensiones.

## Limitaciones y advertencias

- Model card sin contenido técnico: no se declaran arquitectura, datos de entrenamiento, idiomas ni evaluación, lo que impide auditar el modelo.
- Riesgo de alucinación desconocido: sin benchmarks ni descripción del corpus, no hay base para estimar la fiabilidad factual.
- Sesgos no evaluados: la ausencia de información sobre la composición del dataset impide conocer sesgos de género, idioma o dominio.
- Cobertura lingüística incierta: no se declaran idiomas soportados; no debe asumirse un buen rendimiento en castellano.
- Contexto desconocido: sin longitud de ventana declarada, el diseño de aplicaciones multi-turno requiere medición empírica previa.
- Licencia Apache 2.0: permisiva para uso comercial, pero el usuario asume toda la responsabilidad sobre el cumplimiento y la calidad; no hay garantías del autor.
- Popularidad muy baja: 589 descargas y cero likes reducen la probabilidad de que la comunidad haya detectado defectos o documentado comportamientos.
- Formatos sin verificación: la presencia de ONNX y GGUF no garantiza que las exportaciones sean correctas ni equivalentes al checkpoint original; conviene validar la perplejidad tras la conversión.
- Fecha de creación futura en los metadatos (2026): inconsistencia que conviene señalar antes de integrar el modelo en un pipeline de producción.

## Enlaces

- Hugging Face: https://huggingface.co/HardyCamila/hardy_sherpa
- No se han encontrado papers, blogs, repositorios ni demos adicionales en la información disponible.
