# mradermacher/ThoxQwen3-0.6B-GGUF

## Resumen

ThoxQwen3-0.6B-GGUF es la colección de cuantizaciones en formato GGUF del modelo ThoxQwen3-0.6B, un ajuste fino (SFT) del Qwen3 de 0,6B de parámetros desarrollado por Thox-ai. La cuantización la ha realizado mradermacher, un autor habitual de versiones GGUF de modelos abiertos, y está pensada para su uso con llama.cpp, Ollama y otros motores de inferencia local y en dispositivo (on-device).

El modelo cuenta con 596.049.920 parámetros en pesos completos, lo que lo sitúa en la categoría de menos de 1B de parámetros, y se distribuye con licencia Apache 2.0. La model card solo declara inglés como idioma soportado. La colección incluye cuantizaciones estáticas desde Q2_K (0,4 GB) hasta f16 (1,3 GB), además de una variante con cuantización ponderada por imatrix en un repositorio separado.

Su relevancia actual reside en la combinación de tamaño reducido, licencia permisiva y amplia disponibilidad de cuantizaciones: permite ejecutar el modelo en CPU, GPU de consumo y dispositivos con recursos limitados, con un repo total de 5,7 GB que cubre todos los formatos. Las etiquetas de la model card (edge, on-device, local-first) apuntan a un uso en entornos locales y de borde.

## Especificaciones técnicas

| Parámetro | Valor |
|---|---|
| Arquitectura | Transformer (no se detalla variante específica; derivado de Qwen3) |
| Parámetros totales | 596.049.920 (aproximadamente 0,6B) |
| Parámetros activos | no disponible (no es MoE según los datos disponibles) |
| Longitud de contexto | no disponible |
| Tipos de cuantizacion | Q2_K, Q3_K_S, Q3_K_M, Q3_K_L, IQ4_XS, Q4_K_S, Q4_K_M, Q5_K_S, Q5_K_M, Q6_K, Q8_0, f16; variantes ponderadas por imatrix disponibles en repositorio separado |
| Idiomas soportados | inglés |
| Licencia | Apache 2.0 |
| Formato de pesos | GGUF (cuantizaciones); original en transformers en Thox-ai/ThoxQwen3-0.6B |

## Arquitectura y entrenamiento

No se dispone de información detallada sobre la arquitectura interna del modelo. Los metadatos lo sitúan como un modelo de tipo transformer conversacional derivado de Qwen3, con 596 millones de parámetros y 596.049.920 parámetros totales. El modelo base es un ajuste fino con supervisión (SFT) de Qwen3-0,6B, entrenado sobre el dataset Thox-ai/thox-factory-sft-v5, según la model card.

No se han publicado en la información disponible datos sobre número de tokens de entrenamiento, composición del dataset, uso de RLHF o DPO, o innovaciones técnicas específicas. Las etiquetas de la model card sugieren un enfoque en entornos locales y de borde (thoxos, meshstack, thoxclip, local-first), pero no se detalla su implementación.

## Capacidades

- Generación de texto y conversación multi-turno (pipeline conversacional).
- Ajuste fino orientado a instrucciones (SFT).
- Inferencia local con llama.cpp y Ollama.
- Compatible con endpoints estándar (tag endpoints_compatible).
- Cuantización en múltiples niveles de precisión para distintas restricciones de memoria.
- No se documentan capacidades de tool calling, agentes, visión, audio ni razonamiento extendido en la información disponible.
- Idiomas: inglés únicamente según los metadatos.

## Casos de uso

- Asistente local en GPU de consumo: el modelo cabe en cuantizaciones de 0,5-0,7 GB (Q4_K_M, Q8_0) y puede ejecutarse con llama.cpp u Ollama en equipos con 4-8 GB de VRAM, sirviendo como asistente conversacional sin conexión.
- Prototipado rápido en CPU: las cuantizaciones Q2_K o Q3_K (0,4 GB) permiten ejecutar el modelo en CPU sin GPU para pruebas y desarrollo de pipelines de generación.
- Aplicaciones de borde (edge): el tamaño reducido y la licencia Apache 2.0 lo hacen adecuado para integrarse en dispositivos con recursos limitados dentro de flujos de procesamiento en el extremo.
- Ajuste adicional y experimentación: al ser un modelo pequeño con licencia permisiva, sirve como punto de partida para fine-tuning orientado a dominios concretos en inglés.
- Investigación sobre cuantización: la disponibilidad de 12 cuantizaciones distintas permite estudiar el compromiso entre calidad y tamaño en modelos de menos de 1B de parámetros.
- Despliegue en entornos sin acceso a la nube: el modelo puede empaquetarse en aplicaciones de escritorio o servidores locales para tareas conversacionales básicas en inglés con mínima dependencia externa.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la información disponible.

## Requisitos de hardware

- VRAM estimada según cuantización: Q2_K y Q3_K a partir de 0,4 GB; Q4_K_M e IQ4_XS en torno a 0,5 GB; Q6_K en torno a 0,6 GB; Q8_0 en torno a 0,7 GB; f16 en torno a 1,3 GB. A esto hay que sumar la memoria para el contexto KV.
- GPU recomendadas: no se especifican en la información disponible; por tamaño, cabe en cualquier GPU con más de 2 GB de VRAM.
- Cabe en GPU de consumo: sí, en prácticamente cualquier GPU moderna (GTX 1650, RTX 3060, RTX 4090, etc.) y también en CPU.
- Opciones de despliegue: llama.cpp, Ollama, y otros motores compatibles con GGUF; el modelo original es utilizable con transformers.
- Latencia y throughput: no disponible.

## Comparativa con modelos similares

| Modelo | Parámetros | Contexto | Licencia | Notas |
|---|---|---|---|---|
| ThoxQwen3-0.6B (GGUF) | 596 M | no disponible | Apache 2.0 | Ajuste SFT de Qwen3-0,6B en inglés, amplias cuantizaciones |
| Qwen3-0.6B | 0,6B | no disponible en esta ficha | Apache 2.0 (según el modelo base) | Modelo base sobre el que se construye el ajuste |
| Alternativas de menos de 1B (por ejemplo, familia Qwen3-0,6B cuantizada) | ~0,6B | no disponible | depende del modelo | No se dispone de datos comparativos concretos en la información proporcionada |

No hay datos de rendimiento comparado en la información disponible.

## Limitaciones y advertencias

- Solo admite inglés según los metadatos; no se garantiza un uso multilingüe.
- Al ser un modelo de 0,6B ajustado por SFT, la capacidad de razonamiento, conocimiento factual y seguimiento de instrucciones complejas es previsiblemente limitada en comparación con modelos mayores, aunque no se aportan mediciones.
- Riesgo de alucinación no evaluado en la información disponible.
- No se documentan soporte de tool calling, agentes ni razonamiento extendido; no deben asumirse estas capacidades.
- No se especifica la longitud de contexto máxima.
- Las cuantizaciones de menor calidad (Q2_K, Q3_K_S) pueden degradar notablemente la calidad de generación; la model card recomienda Q4_K_S, Q4_K_M y Q8_0 para un buen equilibrio.
- La licencia Apache 2.0 permite uso comercial, pero el modelo base y el dataset de ajuste deberían verificarse por separado si se requiere cumplimiento estricto.
- Es una cuantización de terceros (mradermacher); el comportamiento puede diferir ligeramente del modelo original en transformers.

## Enlaces

- Repositorio GGUF: https://huggingface.co/mradermacher/ThoxQwen3-0.6B-GGUF
- Modelo base: https://huggingface.co/Thox-ai/ThoxQwen3-0.6B
- Dataset de SFT: Thox-ai/thox-factory-sft-v5 (referenciado en la model card, sin URL directa en la información disponible)
- Cuantizaciones ponderadas por imatrix: https://huggingface.co/mradermacher/ThoxQwen3-0.6B-i1-GGUF
- Página de descarga del cuantizador: https://hf.tst.eu/model#ThoxQwen3-0.6B-GGUF
- Peticiones de cuantización: https://huggingface.co/mradermacher/model_requests
- Referencia sobre uso de GGUF: https://huggingface.co/TheBloke/KafkaLM-70B-German-V0.1-GGUF
- Gráfico de perplejidad de cuantizaciones: https://www.nethype.de/huggingface_embed/quantpplgraph.png
- Notas sobre cuantización de Artefact2: https://gist.github.com/Artefact2/b5f810600771265fc1e39442288e8ec9
- Empresa del autor del cuantizado: https://www.nethype.de/
