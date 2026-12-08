# mradermacher/rwkv7-0.1B-g1-GGUF

## Resumen

RWKV7-0.1B-g1 es un modelo de lenguaje de 191 millones de parámetros (191.133.696 según los pesos en safetensors) desarrollado originalmente por el equipo de FLA (fla-hub) como parte de la séptima generación de la familia RWKV. La versión aquí descrita es una cuantización estática en formato GGUF publicada por mradermacher, un conocido distribuidor de cuantizaciones para la comunidad de inferencia local. El modelo base emplea la arquitectura RWKV-7, una evolución de los modelos recurrentes lineales que combina paralelización durante el entrenamiento con inferencia de coste constante en memoria respecto a la longitud de la secuencia.

El modelo resuelve el problema de disponer de un modelo conversacional ligero, multilingüe (ocho idiomas declarados) y con licencia Apache 2.0, apto para despliegues con recursos muy limitados. Su tamaño reducido lo hace especialmente interesante para prototipado rápido, experimentación con la arquitectura RWKV y ejecución en CPU o GPUs de gama baja.

La relevancia actual radica en que RWKV-7 introduce mejoras sobre generaciones anteriores en modelado de dependencias de largo alcance manteniendo un coste de inferencia O(1) por token en memoria de estado, lo que contrasta con el crecimiento cuadrático de la atención estándar. Esta cuantización concreta facilita probar dicha arquitectura sin necesidad de infraestructura dedicada.

## Especificaciones técnicas

| Parámetro | Valor |
|---|---|
| Arquitectura | RWKV-7 (recurrente lineal, base fla-hub/rwkv7-0.1B-g1) |
| Parámetros totales | 191.133.696 |
| Parámetros activos | no disponible (no es MoE) |
| Longitud de contexto | no disponible |
| Tipos de cuantización | Q2_K, Q3_K_S, Q3_K_M, Q3_K_L, IQ4_XS, Q4_K_S, Q4_K_M, Q5_K_S, Q5_K_M, Q6_K, Q8_0, f16 |
| Idiomas soportados | en, zh, ja, ko, fr, ar, es, pt |
| Licencia | Apache 2.0 |
| Formato de pesos | GGUF (cuantizaciones estáticas); safetensors en el modelo base |

## Arquitectura y entrenamiento

El modelo base fla-hub/rwkv7-0.1B-g1 pertenece a la séptima iteración de la arquitectura RWKV, un diseño de tipo recurrente lineal que sustituye la atención cuadrática por un mecanismo de estado recurrente con decaimiento. Esto permite entrenamiento paralelizado (como un transformer) e inferencia secuencial con memoria de estado de tamaño fijo, independiente de la longitud de la secuencia. La familia RWKV-7 incorpora mejoras en la formulación del estado y en la estabilidad del entrenamiento respecto a RWKV-5 y RWKV-6, aunque los detalles concretos del dataset, número de tokens y proceso de alineación (RLHF/DPO) no están disponibles en la información proporcionada.

Esta publicación concreta es una cuantización estática realizada por mradermacher sobre los pesos del modelo base, sin reentrenamiento ni modificación de los pesos más allá de la reducción de precisión. El autor indica que las cuantizaciones ponderadas/imatrix están disponibles en un repositorio separado (rwkv7-0.1B-g1-i1-GGUF).

## Capacidades

- Generación de texto conversacional en ocho idiomas declarados (inglés, chino, japonés, coreano, francés, árabe, español y portugués).
- Modelado de dependencias de largo alcance con coste de memoria constante gracias a la arquitectura recurrente.
- Inferencia eficiente en CPU y GPUs de gama baja por su reducido tamaño (menos de 200 M de parámetros).
- Compatible con la librería transformers y con el ecosistema GGUF (llama.cpp y derivados).
- Soporte de tool calling / function calling: no disponible en la información proporcionada.
- Soporte de agentes y razonamiento multi-paso: no disponible en la información proporcionada.
- Capacidades de visión o audio: no disponibles.

## Casos de uso

- Prototipado de aplicaciones conversacionales: el modelo puede generar respuestas multi-turno en español y otros siete idiomas, sirviendo como base para validar pipelines de chat antes de escalar a modelos mayores.
- Experimentación con arquitecturas recurrentes lineales: investigadores pueden comparar el comportamiento de RWKV-7 frente a transformers de tamaño similar en tareas de modelado de secuencias largas.
- Inferencia en dispositivos de borde: con cuantizaciones Q4_K_M de aproximadamente 0,2 GB, cabe en Raspberry Pi, móviles de gama alta o sistemas embebidos con pocos recursos.
- Generación de texto asistida en local: útil para autocompletado, resumen o redacción en entornos sin conexión o con requisitos de privacidad estrictos.
- Educación y divulgación: su tamaño permite ejecutarlo en portátiles modestos para demostraciones de IA generativa en cursos o talleres.
- Pruebas de integración con llama.cpp y herramientas GGUF: sirve como modelo de referencia ligero para validar pipelines de despliegue antes de usar modelos de mayor tamaño.
- Filtrado o clasificación de texto ligera: aunque no está específicamente ajustado para ello, su reducido coste permite usarlo en tareas de preprocesado o etiquetado a gran escala.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la información disponible.

## Requisitos de hardware

- VRAM estimada para inferencia: entre 0,2 GB (Q2_K) y 0,5 GB (f16), incluyendo overhead del runtime.
- GPU recomendadas: cualquier GPU con al menos 1 GB de VRAM; funcionan RTX 3050, GTX 1650, integradas modernas e incluso CPU pura.
- Cabe en GPU de consumo: sí, en prácticamente cualquier GPU consumer de los últimos diez años, y en CPU sin aceleración.
- Opciones de despliegue: llama.cpp, Ollama (mediante importación de GGUF), y transformers con los pesos originales en safetensors.
- Latencia y throughput estimados: no disponibles en la información proporcionada; por el tamaño, se espera throughput alto en CPU y muy alto en GPU, pero no hay cifras publicadas.

## Comparativa con modelos similares

| Modelo | Parámetros | Contexto | Licencia | Formato | Notas |
|---|---|---|---|---|---|
| RWKV7-0.1B-g1 (este) | 191 M | no disponible | Apache 2.0 | GGUF / safetensors | Recurrente lineal, 8 idiomas |
| Qwen2.5-0.5B | 494 M | 32 768 | Apache 2.0 | safetensors, GGUF | Transformer, multilingüe, ampliamente soportado |
| SmolLM2-135M | 135 M | 8 192 | Apache 2.0 | safetensors, GGUF | Transformer compacto para edge |
| RWKV-6-0.1B | ~100 M | no disponible | Apache 2.0 | safetensors, GGUF | Generación anterior de RWKV |

La comparación con transformers de tamaño similar es aproximada: RWKV-7 ofrece ventajas de memoria en secuencias largas, mientras que los transformers cuentan con ecosistema y herramientas más maduras.

## Limitaciones y advertencias

- Con 191 M de parámetros, la calidad de generación y el conocimiento factual son limitados; es probable que falle en tareas de razonamiento complejo o matemáticas.
- Riesgo elevado de alucinación en preguntas factuales por su reducida capacidad.
- La longitud de contexto no está documentada; conviene verificarla empíricamente antes de usarlo en producción.
- Aunque declara ocho idiomas, el soporte real puede ser desigual; el español probablemente tenga menor calidad que el inglés o el chino.
- La licencia Apache 2.0 permite uso comercial, pero el modelo base y esta cuantización no incluyen garantías de ningún tipo.
- Al ser una cuantización, las versiones de baja precisión (Q2_K, Q3_K_S) degradan la calidad de forma notable; se recomienda Q4_K_M o superior.
- No hay información sobre sesgos específicos ni sobre el proceso de alineación del modelo base.
- No se recomienda para tareas críticas de producción sin una evaluación exhaustiva previa.

## Enlaces

- Repositorio Hugging Face de esta cuantización: https://huggingface.co/mradermacher/rwkv7-0.1B-g1-GGUF
- Modelo base: https://huggingface.co/fla-hub/rwkv7-0.1B-g1
- Cuantizaciones imatrix: https://huggingface.co/mradermacher/rwkv7-0.1B-g1-i1-GGUF
- Página de descargas del autor: https://hf.tst.eu/model#rwkv7-0.1B-g1-GGUF
- Guía de uso de GGUF (TheBloke): https://huggingface.co/TheBloke/KafkaLM-70B-German-V0.1-GGUF
- Solicitudes de cuantización del autor: https://huggingface.co/mradermacher/model_requests
- Análisis de tipos de cuantización (Artefact2): https://gist.github.com/Artefact2/b5f810600771265fc1e39442288e8ec9
