# alphaedge-ai/granite-4.0-1b-zho-16384

## Resumen

`alphaedge-ai/granite-4.0-1b-zho-16384` es una variante "trimmed" del modelo `ibm-granite/granite-4.0-1b` de IBM, optimizada específicamente para chino mediante la reducción del vocabulario del tokenizador de 100.352 a 16.384 tokens (una reducción del 83,67 % en vocabulario y del 10,54 % en parámetros totales). El modelo conserva la arquitectura original de Granite 4.0 (etiquetada como `granitemoehybrid` en los metadatos del Hub) y pesa 1.459.783.680 parámetros frente a los 1.631.750.144 del original.

La técnica de trimming consiste en podar del vocabulario los tokens poco frecuentes en el idioma objetivo, lo que reduce el tamaño de la matriz de embeddings y de la capa de salida sin tocar el resto de la red. El resultado es un modelo más ligero en memoria, con un rendimiento esperado similar al original en chino, pero que puede degradarse en otros idiomas al haber eliminado tokens relevantes para ellos.

Es relevante para desarrolladores que despliegan modelos pequeños en entornos con restricciones de memoria y cuyo tráfico es exclusivamente en chino, ya que permite ahorrar aproximadamente 2,9 GB de repositorio y reducir la huella de VRAM con una licencia Apache 2.0 permisiva.

## Especificaciones técnicas

| Parámetro | Valor |
|---|---|
| Arquitectura | Transformer híbrido MoE (etiqueta `granitemoehybrid` en el Hub; detalles internos no disponibles) |
| Parámetros totales | 1.459.783.680 (original: 1.631.750.144; reducción del 10,54 %) |
| Parámetros activos | no disponible |
| Longitud de contexto | no disponible (el sufijo "16384" del nombre alude al tamaño de vocabulario, no al contexto) |
| Tipos de cuantización | no disponible (pesos en safetensors; cuantizaciones GGUF/AWQ no publicadas) |
| Idiomas soportados | chino (`zh`) |
| Licencia | Apache 2.0 |
| Formato de pesos | safetensors |
| Tamaño del vocabulario | 16.384 tokens (original: 100.352; reducción del 83,67 %) |
| Tamaño del repositorio | 2,9 GB |
| Librería | transformers |
| Pipeline | text-generation |
| Modelo base | ibm-granite/granite-4.0-1b |

## Arquitectura y entrenamiento

El modelo hereda la arquitectura de Granite 4.0 1B de IBM Research, etiquetada en el Hub como `granitemoehybrid`, lo que sugiere una combinación de capas de atención y mecanismos híbridos (posiblemente SSM/Mamba) con componentes de mezcla de expertos. No se dispone en la información proporcionada de detalles sobre el número de capas, dimensión de atención, número de expertos ni configuración exacta de la hibridación.

El proceso de trimming se aplicó sobre el vocabulario original de 100.352 tokens usando como corpus de minería 200.000 textos del dataset `lbourdois/fineweb-2-trimming`, filtrando los tokens poco frecuentes en chino. No consta en la información disponible que se haya realizado un reentrenamiento posterior del modelo tras el recorte; el autor indica que el modelo "debería comportarse de forma similar al original" en chino, lo que implica que el ajuste se limita a la poda del vocabulario y a la reindexación de embeddings y capa de salida. No se documentan datos sobre RLHF, DPO, número de tokens de preentrenamiento ni innovaciones adicionales (decodificación especulativa, atención lineal, etc.).

## Capacidades

- Generación de texto conversacional en chino, con plantilla de chat compatible con `apply_chat_template`.
- Razonamiento y generación de código heredados del modelo base Granite 4.0 1B (no verificados específicamente tras el trimming).
- Soporte de conversaciones multi-turno mediante la plantilla de chat estándar de Granite.
- Capacidad multilingüe limitada: el autor advierte explícitamente de que el rendimiento en idiomas distintos del chino puede degradarse porque se eliminaron tokens de su vocabulario.
- No se documenta soporte de tool calling, function calling, agentes, modo "thinking", visión ni audio en la información disponible.
- No se documenta el tamaño de ventana de contexto efectivo tras el recorte (el nombre "16384" corresponde al vocabulario, no al contexto).

## Casos de uso

- Chatbots de atención al cliente en chino: el modelo puede gestionar conversaciones multi-turno en chino con una huella de memoria reducida, adecuado para despliegues en servidores modestos donde el tráfico es exclusivamente en chino.
- Generación de texto en aplicaciones móviles o de borde: con 1,46 mil millones de parámetros y pesos en safetensors de ~2,9 GB, puede cuantizarse a int8/int4 para ejecutarse en dispositivos con VRAM limitada o incluso en CPU.
- Prototipado rápido de asistentes conversacionales en chino: la licencia Apache 2.0 y el tamaño reducido permiten iterar sin costes de licencia y con tiempos de carga bajos.
- Clasificación y etiquetado de texto en chino: el modelo puede usarse como base para tareas de generación condicionada (resúmenes, extracción de entidades) en pipelines de NLP en chino.
- Educación y demostraciones: útil para enseñar técnicas de trimming de vocabulario y comparar el impacto en memoria y rendimiento frente al modelo original.
- Investigación sobre eficiencia de tokenizadores: sirve como caso de estudio reproducible (dataset de minería y blog de trimming citados) para evaluar el compromiso entre tamaño de vocabulario y calidad multilingüe.
- Despliegue en entornos con restricciones de almacenamiento: el ahorro de ~10,5 % en parámetros y de ~2,9 GB de repositorio facilita su inclusión en imágenes de contenedor o artefactos de despliegue.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la información disponible.

## Requisitos de hardware

- VRAM estimada para inferencia en fp16/bf16: aproximadamente 3 GB solo para pesos (1,46 B parámetros × 2 bytes), más overhead de activaciones y KV cache; en la práctica, unos 4-5 GB en GPU.
- VRAM estimada en cuantización int8: ~1,5-2 GB; en int4: ~1-1,5 GB (cuantizaciones no publicadas por el autor, pero aplicables con herramientas estándar).
- GPU recomendadas: cualquier GPU con ≥4 GB de VRAM para fp16 (RTX 3060, RTX 4060, T4, L4); A100/H100 sobredimensionadas para este tamaño, útiles solo en despliegues de alto throughput.
- Cabe en GPU de consumo: sí, en RTX 3060/4060/4090 y similares; también en CPU con cuantización.
- Opciones de despliegue: `transformers` (soporte nativo documentado), `vLLM` y `TGI` si la arquitectura `granitemoehybrid` está soportada por esas herramientas (no confirmado en la información); `llama.cpp`/`Ollama` requerirían conversión a GGUF no publicada.
- Latencia y throughput estimados: no disponible.

## Comparativa con modelos similares

| Modelo | Parámetros | Vocabulario | Idiomas | Licencia | Contexto |
|---|---|---|---|---|---|
| alphaedge-ai/granite-4.0-1b-zho-16384 | 1,46 B | 16.384 | zh | Apache 2.0 | no disponible |
| ibm-granite/granite-4.0-1b | 1,63 B | 100.352 | multilingüe | Apache 2.0 | no disponible |
| Qwen2.5-1.5B | ~1,5 B | ~151.000 | multilingüe (incl. zh) | Apache 2.0 | 32.768 (según documentación pública de Qwen) |
| Llama 3.2 1B | ~1,2 B | ~128.000 | multilingüe | Llama 3.2 Community License | 128.000 (según documentación pública de Meta) |

La comparativa con Qwen2.5-1.5B y Llama 3.2 1B se basa en especificaciones públicas conocidas de esos modelos; los datos de rendimiento comparativo no están disponibles en la información proporcionada. La ventaja diferencial de esta variante es el vocabulario reducido a 16.384 tokens, que abarata embeddings y capa de salida, a costa de perder cobertura multilingüe.

## Limitaciones y advertencias

- El trimming elimina tokens poco frecuentes en chino; el rendimiento en otros idiomas puede degradarse notablemente, según advierte el propio autor.
- Riesgo de alucinación inherente a un modelo de 1,46 B parámetros; no se han publicado evaluaciones de fiabilidad.
- No se documenta el tamaño de contexto efectivo ni si el recorte de vocabulario afecta a la tokenización de dominios técnicos (código, matemáticas, nombres propios).
- La arquitectura `granitemoehybrid` puede no estar soportada por todas las herramientas de inferencia (vLLM, TGI, llama.cpp); verificar compatibilidad antes de producción.
- Licencia Apache 2.0 permite uso comercial, pero el modelo base es de IBM y se recomienda revisar los términos de Granite 4.0 por si hubiera condiciones adicionales no reflejadas en el Hub.
- Modelo con muy pocas descargas (74) y sin likes; no hay evidencia comunitaria de calidad en producción.
- No se han publicado cuantizaciones oficiales; cualquier GGUF/AWQ sería de terceros.
- El sufijo "16384" del nombre puede confundirse con la longitud de contexto; en realidad indica el tamaño del vocabulario.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/alphaedge-ai/granite-4.0-1b-zho-16384
- Modelo base: https://huggingface.co/ibm-granite/granite-4.0-1b
- Blog de trimming: https://huggingface.co/blog/lbourdois/introduction-to-trimming
- Dataset de minería: https://huggingface.co/datasets/lbourdois/fineweb-2-trimming
- Repositorio Granite 4.0: https://github.com/ibm-granite/granite-4.0-language-models
- Imagen de estadísticas del trimming: https://raw.githubusercontent.com/lbourdois/blog/refs/heads/master/assets/images/Trimming/granite-4.0-1b-16384.png
