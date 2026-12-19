# Nakatada/BathysRDT-722M

## Resumen

BathysRDT-722M es un modelo de lenguaje de investigación desarrollado por el usuario Nakatada, publicado en Hugging Face bajo una licencia propia denominada `bathysrdt-research-license-1.0`. Se trata de un transformer de profundidad recurrente (recurrent-depth transformer) con compartición de pesos (weight-sharing), una arquitectura que reutiliza el mismo bloque de capas a lo largo de múltiples iteraciones de cómputo en lugar de apilar capas independientes. Con 722 millones de parámetros, se posiciona en la franja de modelos pequeños, adecuado para experimentación en entornos con recursos limitados.

El modelo está orientado exclusivamente al idioma japonés (`ja`) y su acceso es restringido (gated): requiere aceptar las condiciones de uso en Hugging Face antes de descargarlo. Su relevancia es fundamentalmente de investigación: explora si la profundidad recurrente con pesos compartidos puede ofrecer capacidad de razonamiento comparable a modelos más grandes con un presupuesto de parámetros mucho menor. No hay información pública sobre pipeline, benchmarks ni datos de entrenamiento en la ficha proporcionada.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Recurrent-depth transformer con weight-sharing |
| Parametros totales | 722M |
| Parametros activos | no disponible (no es MoE) |
| Longitud de contexto | no disponible |
| Tipos de cuantizacion | no disponible |
| Idiomas soportados | Japones (`ja`) |
| Licencia | bathysrdt-research-license-1.0 (licencia propia de investigación) |
| Formato de pesos | safetensors |
| Tamano del repositorio | 2.9 GB |
| Acceso | Restringido (gated) |

## Arquitectura y entrenamiento

La arquitectura es un transformer de profundidad recurrente con compartición de pesos. En lugar de disponer de N capas con parámetros independientes, el modelo aplica un mismo bloque (o conjunto reducido de bloques) de forma iterativa, de modo que la "profundidad efectiva" se controla mediante el número de pasos de recurrencia en inferencia. Esta técnica reduce drásticamente el número de parámetros únicos y permite, en teoría, escalar la profundidad de cómputo sin escalar la memoria de pesos. Es la misma familia de ideas que exploran los modelos de razonamiento con "pensamiento iterativo" o las arquitecturas de Universal Transformer.

No se dispone de información sobre el número de tokens de entrenamiento, la composición del dataset, si se aplicó RLHF, DPO u otro ajuste por preferencias, ni sobre innovaciones concretas en decodificación (decodificación especulativa, atención lineal, etc.). Tampoco se detalla el número de pasos de recurrencia usado en entrenamiento o inferencia, ni la dimensión oculta o el número de cabezas de atención. Todos estos datos deben considerarse no disponibles.

## Capacidades

- Generación de texto en japonés.
- Razonamiento iterativo potencialmente mejorado por la profundidad recurrente (no verificado con benchmarks públicos).
- Capacidades multilingües: limitadas al japonés según los metadatos; no hay evidencia de soporte para otros idiomas.
- Soporte de tool calling / function calling: no disponible.
- Soporte de agentes y razonamiento multi-paso: no disponible de forma explícita; la propia arquitectura recurrente sugiere pasos iterativos internos, pero no hay documentación al respecto.
- Capacidades especiales (modo thinking, visión, audio): no disponible.

## Casos de uso

- Investigación en arquitecturas eficientes: el modelo sirve como banco de pruebas para estudiar cómo la profundidad recurrente con pesos compartidos afecta a la calidad de generación frente a transformers estándar de tamaño similar. Adecuado porque su reducido número de parámetros únicos (722M) permite entrenar y evaluar variantes en hardware modesto.
- Experimentación académica en procesamiento del lenguaje japonés: útil para comparar la calidad de modelos recurrentes frente a transformers densos en tareas de generación en japonés, siempre que se respete la licencia de investigación.
- Prototipado de decodificación iterativa: al controlar el número de pasos de recurrencia en inferencia, se puede estudiar el compromiso entre latencia y calidad, un caso de uso típico en investigación de sistemas de razonamiento.
- Evaluación de cuantización en modelos pequeños: con 722M de parámetros y pesos en safetensors, es candidato para probar técnicas de cuantización (GGUF, int8, int4) y medir su impacto en la calidad en japonés.
- Docencia y formación: por su tamaño y su licencia restringida a investigación, encaja en entornos académicos para ilustrar arquitecturas recurrentes sin necesidad de grandes clústeres.
- Análisis de compartición de pesos: útil para estudiar cómo se distribuye la información entre iteraciones y si el bloque compartido aprende representaciones reutilizables, un tema relevante en interpretabilidad.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la información disponible.

## Requisitos de hardware

- VRAM estimada para inferencia: aproximadamente 1,5 GB en fp16 para 722M de parámetros (2 bytes por parámetro), más overhead de activaciones y contexto; en cuantización de 8 bits rondaría 0,8 GB y en 4 bits unos 0,4 GB, aunque los tipos de cuantización no están documentados.
- GPU recomendadas: cualquier GPU consumer con al menos 4 GB de VRAM (por ejemplo, RTX 3050, RTX 4060, RTX 3060) debería poder ejecutar el modelo en fp16; para cuantizaciones más agresivas bastaría con GPUs de 2-4 GB.
- Cabe en GPU consumer: sí, con amplio margen, dado el tamaño reducido del modelo.
- Opciones de despliegue: no hay documentación específica; al usar safetensors, sería necesario convertirlo a GGUF para llama.cpp u Ollama, o cargarlo con transformers/vLLM si la arquitectura recurrente está soportada por esas herramientas (no confirmado).
- Latencia y throughput estimados: no disponibles.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Arquitectura | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| BathysRDT-722M | 722M | no disponible | Recurrent-depth transformer | bathysrdt-research-license-1.0 | Gated, solo investigación |
| Modelos de ~700M estándar (p. ej. familia GPT-2 medium, 355M; GPT-2 large, 774M) | 355M-774M | 1024 tokens (GPT-2) | Transformer denso | MIT (GPT-2) | Abierta |
| Modelos japoneses pequeños (p. ej. variantes de ~1B en japonés) | ~1B | variable | Transformer denso | variable | variable |

La comparativa es aproximada porque no hay benchmarks públicos del modelo. La diferencia clave frente a transformers densos de tamaño similar es la compartición de pesos, que reduce el número de parámetros únicos y permite mayor profundidad efectiva a coste de memoria constante. No se dispone de datos de rendimiento comparativo.

## Limitaciones y advertencias

- Licencia restrictiva: `bathysrdt-research-license-1.0` limita el uso a investigación; no se garantiza uso comercial y debe revisarse el texto completo de la licencia antes de cualquier despliegue.
- Acceso restringido (gated): requiere aceptar condiciones en Hugging Face, lo que añade fricción para su uso en pipelines automatizados.
- Idioma: solo japonés según los metadatos; no hay evidencia de capacidades multilingües.
- Riesgo de alucinación: no evaluado; al ser un modelo de investigación sin benchmarks publicados, no hay garantías de fiabilidad en producción.
- Sin documentación de contexto: se desconoce la longitud máxima de contexto, lo que impide planificar casos de uso con ventanas largas.
- Sin datos de entrenamiento: no se conoce la composición del dataset ni si hubo filtrado de sesgos, por lo que pueden existir sesgos no documentados.
- Modelo de investigación con 0 descargas y 0 likes en el momento de la consulta: ecosistema mínimo, sin comunidad ni soporte.
- No hay información sobre tool calling, agentes ni capacidades multimodales.

## Enlaces

- Hugging Face: https://huggingface.co/Nakatada/BathysRDT-722M
- No se han encontrado otros enlaces (papers, blogs, repos, demos) en la información proporcionada.
