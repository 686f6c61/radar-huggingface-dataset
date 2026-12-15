# fesfes1/MiniCPM5-1B-SFT

## Resumen

MiniCPM5-1B-SFT es el checkpoint intermedio de la serie MiniCPM5 de OpenBMB, un modelo de lenguaje causal denso de 1B de parámetros (1.080.632.832 en total, 679.552.512 sin embeddings) construido sobre la arquitectura estándar `LlamaForCausalLM`. Esta versión concreta corresponde a la fase de ajuste supervisado (SFT), antes de las etapas de refuerzo (RL) y destilación on-policy (OPD) que dan lugar al checkpoint final MiniCPM5-1B. El repositorio publicado bajo el identificador `fesfes1/MiniCPM5-1B-SFT` es una réplica del checkpoint oficial `openbmb/MiniCPM5-1B-SFT`.

El modelo está diseñado para despliegue local y en dispositivos con recursos limitados (edge AI), con soporte nativo de contexto largo de hasta 131.072 tokens y modo de razonamiento híbrido conmutable mediante la plantilla de chat con etiquetas think y el parámetro `enable_thinking`. Su propuesta de valor es alcanzar el estado del arte en la clase de 1B parámetros en tareas de uso de herramientas (tool calling), generación de código y razonamiento complejo, compitiendo con alternativas como LFM2.5-1.2B-Thinking y Qwen3-0.6B/0.8B.

La relevancia actual radica en que permite ejecutar asistentes conversacionales, agentes de código y flujos de tool use en hardware de consumo, con licencia Apache 2.0 y un corpus de entrenamiento publicado de forma abierta (Ultra-FineWeb, UltraData-Math, UltraData-SFT-2605).

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer causal denso (`LlamaForCausalLM`), 24 capas, GQA con 16 cabezas Q y 2 KV |
| Parametros totales | 1.080.632.832 (679.552.512 sin embeddings) |
| Parametros activos | No aplica (modelo denso) |
| Longitud de contexto | 131.072 tokens |
| Tipos de cuantizacion | No disponible en esta ficha; existe variante GGUF oficial y MLX 4-bit en el repositorio de OpenBMB |
| Idiomas soportados | Ingles (en) y chino (zh) |
| Licencia | Apache 2.0 |
| Formato de pesos | Safetensors (BF16), libreria transformers |

## Arquitectura y entrenamiento

El modelo sigue una arquitectura Transformer causal estándar de tipo Llama, con 24 capas y atención con query grouping (GQA) de 16 cabezas para queries y 2 para keys/values, lo que reduce el coste de memoria KV en contextos largos. El entrenamiento se organiza en tres fases según la receta de gestión de datos por niveles UltraData Tiered Data Management: preentrenamiento base (con fases estable y de decaimiento), mid-training para reforzar capacidades objetivo y adaptación a la distribución de datos, y post-entrenamiento.

La fase de post-entrenamiento consta de tres pasos: primero SFT con 200.000 millones de tokens de datos de razonamiento profundo y otros 200.000 millones de tokens de SFT de razonamiento híbrido, que establecen las capacidades de pensamiento profundo, pensamiento híbrido y chat general; después RL con profesores especializados en matemáticas, código, QA de libro cerrado y escritura; y finalmente destilación on-policy (OPD) para consolidar esos profesores en un único modelo de publicación. Este checkpoint concreto (SFT) es el resultado del primer paso, antes de RL y OPD. El corpus de entrenamiento se publica abiertamente como Ultra-FineWeb, Ultra-FineWeb-L3, UltraData-Math y UltraData-SFT-2605.

## Capacidades

- Generación de texto conversacional en inglés y chino.
- Razonamiento híbrido: la misma plantilla de chat soporta modo con etiquetas think (razonamiento deliberado) y modo sin ellas (respuesta rápida), conmutable mediante `enable_thinking`.
- Tool calling y function calling, con ventaja declarada del modelo en flujos agénticos.
- Razonamiento multi-paso y uso en agentes locales.
- Generación de código y asistencia a tareas de programación.
- Matemáticas y razonamiento cuantitativo, reforzados mediante profesores RL especializados.
- Contexto largo nativo de 131.072 tokens para documentos extensos y conversaciones de muchos turnos.
- Orientado a despliegue on-device y edge AI.

## Casos de uso

- Asistente local de escritorio: el modelo puede ejecutarse en un equipo personal y gestionar conversaciones multi-turno con hasta 131.072 tokens de contexto, manteniendo el historial completo de una sesión larga sin truncar.
- Agente de código en el IDE: gracias al soporte de tool calling y al modo de razonamiento con etiquetas think, puede planificar ediciones de código, invocar herramientas de análisis estático y generar parches en un bucle agéntico local.
- Automatización de atención al cliente en chino e inglés: el checkpoint soporta conversaciones multi-turno y tool calling, lo que permite conectarlo a APIs de consulta de pedidos o bases de conocimiento sin salir del entorno local.
- Razonamiento matemático asistido: con el modo de pensamiento activado, el modelo puede resolver problemas paso a paso; útil en herramientas educativas o de cálculo en dispositivos sin GPU dedicada.
- Procesamiento de documentos largos: con 131.072 tokens de contexto, es adecuado para resumir contratos, informes o artículos extensos en local, evitando el envío de datos sensibles a la nube.
- Punto de partida para fine-tuning: al ser un checkpoint SFT previo a RL/OPD, sirve como base para ajustes específicos de dominio con datasets propios antes de aplicar refuerzo.
- Integración en pipelines de CI/CD como asistente de revisión: el modelo puede invocarse mediante la librería transformers o text-generation-inference para generar resúmenes de cambios y sugerencias de corrección en pull requests.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks numericos en la informacion disponible. La model card incluye dos gráficas comparativas (radar por dominio y leaderboard público) frente a LFM2.5-1.2B-Thinking, Qwen3-0.6B/think y Qwen3.5-0.8B/think, pero los valores concretos no se detallan en el texto proporcionado. El autor declara SOTA en la clase 1B dentro de ese conjunto de comparación, con ventaja en tool use, generación de código y razonamiento difícil.

## Requisitos de hardware

- VRAM estimada en BF16: aproximadamente 2,2 GB para los pesos (el repositorio ocupa 2,2 GB) más overhead de activaciones y KV cache; en la práctica, entre 3 y 4 GB para inferencia con contexto moderado.
- En cuantización 4-bit (variante MLX oficial o GGUF Q4): alrededor de 1 GB de pesos, apto para dispositivos de 4-8 GB de memoria unificada.
- GPU recomendadas: cualquier GPU con 4 GB o más de VRAM (RTX 3050, RTX 4060, RTX 4090); en servidor, A100 o H100 resultan sobredimensionadas pero funcionales. Cabe con holgura en GPU de consumo.
- Apple Silicon: existe variante MLX 4-bit oficial, ejecutable en Mac con memoria unificada desde 8 GB.
- Opciones de despliegue: transformers, text-generation-inference (etiqueta `text-generation-inference` presente), llama.cpp/Ollama/LM Studio mediante la variante GGUF oficial, MLX en Apple Silicon.
- Latencia y throughput estimados: no disponibles en la información proporcionada.

## Comparativa con modelos similares

| Modelo | Parámetros | Contexto | Licencia | Notas |
|---|---|---|---|---|
| MiniCPM5-1B-SFT | 1,08B (0,68B sin embeddings) | 131.072 | Apache 2.0 | Checkpoint SFT previo a RL/OPD |
| LFM2.5-1.2B-Thinking | ~1,2B | No disponible | No disponible | Baseline citado por el autor |
| Qwen3-0.6B/think | ~0,6B | No disponible | No disponible | Baseline citado por el autor |
| Qwen3.5-0.8B/think | ~0,8B | No disponible | No disponible | Baseline citado por el autor |

El autor sitúa a MiniCPM5-1B por delante de estos tres modelos en tool use, código y razonamiento dentro de la clase 1B, aunque los valores numéricos de la comparación no se recogen en la información disponible.

## Limitaciones y advertencias

- Es un checkpoint SFT intermedio: no incluye las mejoras de RL ni de destilación on-policy del modelo final MiniCPM5-1B, por lo que su rendimiento en tareas de razonamiento y alineación será inferior al de la versión final.
- Idiomas limitados a inglés y chino; no hay soporte declarado para español ni otras lenguas.
- Riesgo de alucinación inherente a un modelo de 1B parámetros; conviene validar sus salidas en aplicaciones críticas.
- El repositorio publicado (`fesfes1/MiniCPM5-1B-SFT`) tiene 0 descargas y 0 likes, lo que sugiere que es una réplica no oficial del checkpoint de OpenBMB; para producción conviene usar el repositorio oficial `openbmb/MiniCPM5-1B-SFT`.
- El recuento de parámetros del repositorio no está verificado por la plataforma; los datos de arquitectura proceden de la model card.
- Licencia Apache 2.0 permite uso comercial, pero deben respetarse las condiciones de atribución y los términos de los datasets de entrenamiento publicados.
- No se han publicado datos de benchmarks numéricos que permitan verificar de forma independiente las afirmaciones de SOTA.

## Enlaces

- Repositorio en Hugging Face: https://huggingface.co/fesfes1/MiniCPM5-1B-SFT
- Checkpoint oficial SFT: https://huggingface.co/openbmb/MiniCPM5-1B-SFT
- Checkpoint final: https://huggingface.co/openbmb/MiniCPM5-1B
- Checkpoint base: https://huggingface.co/openbmb/MiniCPM5-1B-Base
- Variante GGUF: https://huggingface.co/openbmb/MiniCPM5-1B-GGUF
- Variante MLX: https://huggingface.co/openbmb/MiniCPM5-1B-MLX
- Repositorio GitHub: https://github.com/OpenBMB/MiniCPM
- MiniCPM Tech Report: https://arxiv.org/pdf/2506.07900
- Wiki de MiniCPM (chino): https://openbmb.cn/docs/
- UltraData: https://ultradata.openbmb.cn/
- Demo online: https://huggingface.co/spaces/openbmb/MiniCPM5-1B-Demo
- Dataset Ultra-FineWeb: https://huggingface.co/datasets/openbmb/Ultra-FineWeb
- Dataset Ultra-FineWeb-L3: https://huggingface.co/datasets/openbmb/Ultra-FineWeb-L3
- Dataset UltraData-Math: https://huggingface.co/datasets/openbmb/UltraData-Math
- Dataset UltraData-SFT-2605: https://huggingface.co/datasets/openbmb/UltraData-SFT-2605
- Paper UltraData Tiered Data Management: https://arxiv.org/pdf/2602.09003
