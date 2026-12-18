# CMSManhattan/JiRackDeltaNet_70b

## Resumen

JiRackDeltaNet_70b es un modelo de generación de texto de 69.934.845.440 parámetros (aproximadamente 70B) desarrollado por CMSManhattan y publicado en Hugging Face bajo acceso restringido. Según los metadatos del repositorio, se trata de una variante cuantizada en formato ternario (1,58 bits) del modelo base Qwen/Qwen3.8-27B, orientada a inferencia eficiente en CPU y entornos de baja memoria mediante una arquitectura denominada DeltaNet combinada con pesos ternarios al estilo BitNet.

El modelo se distribuye en formatos safetensors y GGUF, con soporte declarado para despliegue en Ollama y una interfaz web propia, e incluye capacidades de enrutamiento, tool calling y aplicaciones de robótica. El repositorio ocupa 347,0 GB y declara soporte para trece idiomas, entre ellos español, inglés, chino, japonés, coreano, francés, portugués, alemán, italiano, ruso, árabe, vietnamita y tailandés.

Su relevancia actual radica en la combinación de un tamaño nominal de 70B con cuantización ternaria de 1,58 bits y optimizaciones para CPU, una línea de trabajo que busca reducir el coste de memoria y cómputo de modelos grandes sin recurrir exclusivamente a GPU. No obstante, la ficha se basa únicamente en los metadatos disponibles del repositorio, ya que no se ha proporcionado model card detallada ni resultados de benchmarks.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | DeltaNet (transformer con atención lineal de tipo delta), según tags del repositorio |
| Parametros totales | 69.934.845.440 (aproximadamente 70B) |
| Parametros activos | no disponible |
| Longitud de contexto | no disponible |
| Tipos de cuantizacion | Ternaria (1,58 bits), según tags; formatos safetensors y GGUF |
| Idiomas soportados | en, zh, ja, ko, fr, es, pt, de, it, ru, ar, vi, th |
| Licencia | jirack-proprietary (etiqueta license:other en el Hub) |
| Formato de pesos | safetensors, GGUF |
| Modelo base | Qwen/Qwen3.8-27B |
| Libreria | pytorch |
| Tamano del repositorio | 347,0 GB |
| Acceso | Restringido (gated), requiere aceptar condiciones |
| Pipeline | text-generation |

## Arquitectura y entrenamiento

Los metadatos indican que el modelo emplea una arquitectura DeltaNet, una familia de transformers con atención lineal basada en reglas delta, etiquetada en el repositorio como "deltanet" y "ternary-transformer". Los pesos se describen como ternarios (1,58 bits), en la línea de BitNet, lo que implica que las matrices de pesos se representan con valores discretos de baja precisión para reducir el uso de memoria y facilitar la inferencia en CPU. El modelo se presenta como derivado o cuantizado a partir de Qwen/Qwen3.8-27B, aunque no se detalla el procedimiento exacto de destilación, cuantización ni conversión.

No se dispone de información sobre el número de tokens de entrenamiento, la composición del dataset, la existencia de fases de RLHF, DPO u otras técnicas de alineación, ni sobre innovaciones concretas como decodificación especulativa. Tampoco se especifica si el modelo conserva la arquitectura completa del base o si aplica modificaciones estructurales adicionales más allá de la cuantización ternaria y la atención DeltaNet. Toda esta información debe considerarse no disponible a partir de los datos proporcionados.

## Capacidades

- Generación de texto conversacional en trece idiomas declarados (en, zh, ja, ko, fr, es, pt, de, it, ru, ar, vi, th).
- Soporte de tool calling y function calling, según los tags "tool-call" y "routing".
- Capacidades de enrutamiento (routing), orientadas a la selección de herramientas o flujos dentro de pipelines.
- Aplicaciones declaradas en robótica, según el tag "robotics".
- Inferencia eficiente en CPU y en entornos de baja memoria, gracias a la cuantización ternaria de 1,58 bits.
- Compatibilidad con endpoints y despliegue mediante Ollama, según los tags "ollama" y "endpoints_compatible".
- Interfaz web propia (tag "web-ui").
- No se declaran capacidades de visión, audio ni modo de razonamiento explícito (thinking mode) en la información disponible.

## Casos de uso

- Atención al cliente multilingüe: el modelo cubre trece idiomas, incluido el español, lo que permite gestionar conversaciones multi-turno en mercados internacionales sin cambiar de modelo. La longitud de contexto no está documentada, por lo que habría que validarla antes de producción.
- Despliegue en servidores sin GPU: la cuantización ternaria de 1,58 bits y el soporte explícito de CPU permiten ejecutar un modelo de 70B en infraestructura convencional, reduciendo costes frente a despliegues basados en GPU.
- Integración en pipelines con tool calling: los tags de tool-call y routing sugieren su uso como orquestador de llamadas a funciones o APIs dentro de flujos automatizados, por ejemplo en asistentes internos que consultan bases de datos o servicios REST.
- Prototipado de agentes en robótica: el tag "robotics" indica que el modelo está pensado para escenarios de control o planificación de alto nivel, donde el enrutamiento y el tool calling permiten traducir instrucciones en lenguaje natural a acciones concretas.
- Asistente conversacional autoalojado con interfaz web: el tag "web-ui" y la compatibilidad con Ollama facilitan montar una demo o herramienta interna accesible desde navegador sin desarrollar front-end propio.
- Evaluación de arquitecturas de atención lineal: investigadores interesados en DeltaNet y en modelos ternarios pueden usar este checkpoint para estudiar el equilibrio entre precisión y eficiencia de memoria en comparación con transformers densos.
- Generación de texto en entornos con restricciones de memoria: el formato GGUF y la cuantización ternaria permiten ejecutar el modelo en equipos con RAM limitada, útil para pruebas locales o entornos embebidos.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la información disponible.

## Requisitos de hardware

- VRAM/RAM estimada para inferencia: no disponible de forma oficial. Como referencia teórica, un modelo de 70B en pesos ternarios de 1,58 bits ocuparía del orden de 14 GB solo en pesos, pero los metadatos no confirman el tamaño real de los artefactos ni el overhead de activaciones.
- GPU recomendadas: no disponible. El modelo está etiquetado para CPU, por lo que no se especifican GPU objetivo.
- Cabe en GPU de consumo: no confirmado. La cuantización ternaria sugiere que podría caber en GPU de 24 GB o superiores, pero no hay datos oficiales que lo verifiquen.
- Opciones de despliegue: Ollama (tag explícito), GGUF para llama.cpp y compatibilidad con endpoints. No se mencionan vLLM ni TGI.
- Latencia y throughput: no disponible.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Cuantizacion | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| JiRackDeltaNet_70b | 69,9B | no disponible | Ternaria (1,58 bits) | jirack-proprietary | Gated en Hugging Face |
| Qwen/Qwen3.8-27B (base) | 27B (según nombre) | no disponible | no disponible | no disponible | Hugging Face |
| BitNet b1.58 (referencia de la familia ternaria) | no disponible | no disponible | Ternaria (1,58 bits) | no disponible | no disponible |

La comparación con alternativas concretas no está disponible en la información proporcionada. El modelo base Qwen/Qwen3.8-27B es la referencia más directa, pero no se detallan sus especificaciones ni su licencia en los datos disponibles.

## Limitaciones y advertencias

- Licencia propietaria (jirack-proprietary): el uso comercial está sujeto a las condiciones del autor y no se detallan en la información disponible. Es imprescindible revisar los términos antes de cualquier despliegue en producción.
- Acceso restringido (gated): requiere aceptar condiciones en Hugging Face, lo que puede limitar la distribución y la reproducibilidad.
- Ausencia de benchmarks: no hay datos publicados de rendimiento que permitan validar la calidad del modelo frente a alternativas.
- Longitud de contexto no documentada: no se puede garantizar el comportamiento en conversaciones o documentos largos.
- Riesgo de alucinación: no se han publicado evaluaciones de fidelidad ni de tasas de alucinación; debe asumirse el riesgo habitual en modelos generativos.
- Sesgos: no se dispone de información sobre sesgos conocidos ni sobre la composición del dataset de entrenamiento.
- Cuantización ternaria: aunque reduce el uso de memoria, puede degradar la precisión respecto al modelo base; no hay datos que cuantifiquen esa pérdida.
- Documentación escasa: los metadatos no incluyen model card detallada, por lo que muchos aspectos técnicos quedan sin verificar.
- Compatibilidad de ecosistema: no se confirma soporte en vLLM o TGI, lo que puede complicar el despliegue en infraestructuras estándar.

## Enlaces

- Hugging Face: https://huggingface.co/CMSManhattan/JiRackDeltaNet_70b
- Modelo base: https://huggingface.co/Qwen/Qwen3.8-27B
