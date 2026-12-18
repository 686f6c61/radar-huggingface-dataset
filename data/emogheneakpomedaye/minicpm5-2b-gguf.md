# EmogheneAkpomedaye/MiniCPM5-2B-GGUF

## Resumen

MiniCPM5-2B es un modelo de lenguaje denso de 2B parámetros desarrollado por OpenBMB (serie MiniCPM5), publicado en Hugging Face en formato GGUF por el usuario EmogheneAkpomedaye. Se trata de un transformer denso entrenado con la misma receta que MiniCPM5-1B, orientado a despliegue local, en dispositivo y en entornos con recursos limitados, con soporte declarado de contexto largo y tool calling.

El modelo se presenta como SOTA open source en la categoría de 2B parámetros y, según la model card, compite con modelos de 4B en tareas de código, matemáticas, comprensión de contexto largo, uso de herramientas y tareas agénticas. Los pesos completos según metadatos del Hub suman 2.516.756.480 parámetros.

La relevancia actual radica en su combinación de tamaño reducido (apto para GPU de consumo y edge), licencia Apache 2.0 y formato GGUF listo para llama.cpp, lo que facilita su integración en pipelines locales sin depender de infraestructura en la nube.

## Especificaciones técnicas

| Parámetro | Valor |
|---|---|
| Arquitectura | Transformer denso (serie MiniCPM5) |
| Parámetros totales | 2.516.756.480 (~2,5B) |
| Parámetros activos | No aplica (modelo denso) |
| Longitud de contexto | No disponible (la model card menciona "long-context" sin cifra concreta) |
| Tipos de cuantización | GGUF (cuantizaciones concretas no disponibles) |
| Idiomas soportados | Inglés (en), chino (zh) |
| Licencia | Apache 2.0 |
| Formato de pesos | GGUF (librería llama.cpp) |

## Arquitectura y entrenamiento

MiniCPM5-2B es un transformer denso de aproximadamente 2,5B parámetros. La model card lo describe como la ampliación de la receta de entrenamiento de MiniCPM5-1B, manteniendo el mismo enfoque pero escalando el tamaño del modelo. No se detallan en la información disponible el número de capas, dimensiones de atención ni innovaciones arquitectónicas específicas (como atención lineal o decodificación especulativa).

Los datos de entrenamiento declarados en los metadatos incluyen los datasets de OpenBMB: Ultra-FineWeb, UltraX-Preview, Ultra-FineWeb-L3, UltraData-Math, UltraData-Code, UltraData-SFT-2605, UltraData-SFT-Agent-2609 y UltraData-RL-2609. La presencia de datasets de SFT y RL sugiere fases de ajuste supervisado y aprendizaje por refuerzo, aunque no se especifican volúmenes de tokens, composición exacta ni detalles de RLHF/DPO en la información proporcionada.

## Capacidades

- Generación de texto conversacional en inglés y chino.
- Razonamiento en código y matemáticas (destacado en la model card como punto fuerte frente a modelos de tamaño similar).
- Comprensión de contexto largo (etiqueta "long-context" y dimensión específica en el radar de capacidades).
- Tool calling / function calling (etiqueta "tool-calling").
- Tareas agénticas y de uso de herramientas (datasets UltraData-SFT-Agent y UltraData-RL).
- Seguimiento de instrucciones y conocimiento general (dimensiones evaluadas en el radar de la model card).
- Orientado a despliegue on-device y edge-ai.

## Casos de uso

- Asistentes locales en dispositivo: el modelo puede ejecutarse con llama.cpp en equipos de consumo gracias a su tamaño de ~2,5B parámetros en GGUF, gestionando conversaciones multi-turno sin conexión a la nube.
- Generación de código en entornos con recursos limitados: su rendimiento destacado en razonamiento de código permite autocompletado y generación de fragmentos en IDE locales o pipelines de CI/CD con hardware modesto.
- Agentes con tool calling: la combinación de soporte de function calling y entrenamiento con datasets agénticos lo hace adecuado para orquestar llamadas a APIs en flujos multi-paso.
- Procesamiento de documentos largos: la capacidad de contexto largo permite resumir o extraer información de documentos extensos en inglés o chino.
- Atención al cliente bilingüe (en/zh): puede gestionar conversaciones multi-turno en ambos idiomas en despliegues embebidos.
- Razonamiento matemático en aplicaciones educativas: su rendimiento en matemáticas lo hace viable para tutores o asistentes de resolución de problemas en local.
- Prototipado rápido en investigación: al ser Apache 2.0 y GGUF, facilita experimentación sin restricciones de licencia ni infraestructura dedicada.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks numéricos en la información disponible. La model card incluye únicamente un gráfico radar cualitativo de capacidades (código, matemáticas, seguimiento de instrucciones, conocimiento general, contexto largo, uso de herramientas) comparando con modelos de 4B, sin valores numéricos explícitos en el texto extraído.

## Requisitos de hardware

- VRAM estimada: no disponible de forma explícita; para un modelo de ~2,5B parámetros en GGUF, las cuantizaciones de 4 bits suelen requerir del orden de 1,5-2 GB y las de 8 bits alrededor de 2,5-3 GB (estimación orientativa, no confirmada en la información).
- GPU recomendadas: no especificadas en la model card; por tamaño, cabe en GPU de consumo como RTX 3060/4060/4090.
- Cabe en consumer GPU: sí, previsiblemente en cualquier GPU con 4 GB o más de VRAM en cuantizaciones bajas.
- Opciones de despliegue: llama.cpp (formato nativo GGUF); compatibilidad con Ollama, vLLM o TGI no está confirmada en la información.
- Latencia y throughput: no disponibles.

## Comparativa con modelos similares

| Modelo | Parámetros | Contexto | Licencia | Formato | Notas |
|---|---|---|---|---|---|
| MiniCPM5-2B (este) | ~2,5B | No disponible | Apache 2.0 | GGUF | Denso, en/zh, tool calling |
| MiniCPM5-1B | ~1B | No disponible | Apache 2.0 | No disponible | Versión previa de la serie |
| Modelos de 4B comparados en la model card | ~4B | No disponible | No disponible | No disponible | Referencia cualitativa del radar |

No se dispone de datos numéricos de comparación en la información proporcionada.

## Limitaciones y advertencias

- Idiomas limitados a inglés y chino; no hay soporte declarado de castellano.
- La longitud de contexto concreta no está especificada, lo que dificulta planificar despliegues con documentos muy largos.
- Riesgo de alucinación inherente a modelos de 2B parámetros; no se documentan mitigaciones específicas.
- Sesgos conocidos no documentados en la información disponible.
- Licencia Apache 2.0 permite uso comercial sin restricciones significativas, pero conviene verificar la procedencia de los datasets de entrenamiento.
- El repositorio es una conversión GGUF de un tercero (EmogheneAkpomedaye) con 0 descargas y 0 likes en el momento de la consulta; no es el repositorio oficial de OpenBMB, por lo que conviene validar la fidelidad de la cuantización frente al modelo original.
- No se especifican cuantizaciones concretas disponibles ni tamaños de archivo por variante.

## Enlaces

- Repositorio Hugging Face: https://huggingface.co/EmogheneAkpomedaye/MiniCPM5-2B-GGUF
- Modelo original (referencia): https://huggingface.co/openbmb/MiniCPM5-2B
- MiniCPM5-1B: https://huggingface.co/openbmb/MiniCPM5-1B
- MiniCPM Tech Report: https://arxiv.org/pdf/2506.07900
- MiniCPM Wiki (chino): https://openbmb.cn/docs/
- GitHub Repo: https://github.com/OpenBMB/MiniCPM
- UltraData: https://ultradata.openbmb.cn/
- Demo online: https://huggingface.co/spaces/openbmb/MiniCPM5-2B-Demo
