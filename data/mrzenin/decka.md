# mrzenin/Decka

## Resumen

Decka es un ajuste fino mediante LoRA de LiquidAI/LFM3-1.7B, un modelo de lenguaje de 1.728.801.536 parámetros desarrollado por el usuario mrzenin y publicado en Hugging Face. El modelo está especializado en generación de texto conversacional con razonamiento explícito: antes de cada respuesta emite un bloque de razonamiento delimitado por etiquetas think, lo que lo orienta a tareas de roleplay, razonamiento encadenado y generación de código dentro de flujos agénticos.

El ajuste se ha realizado sobre el conjunto de datos propietario mrzenin/Decka-Only con una configuración LoRA de rango 32, alpha 64 y dropout 0.05 aplicada a todas las capas lineales, durante una única época con tasa de aprendizaje 0.0001, longitud máxima de 4096 tokens y pérdida calculada solo sobre los turnos del asistente. El entrenamiento se ejecutó en fp16 sobre una GPU Tesla T4.

Su relevancia es limitada pero concreta: ofrece un modelo pequeño (1,7 mil millones de parámetros) que cabe en GPUs de consumo y que incorpora un modo de razonamiento previo a la respuesta, algo poco habitual en modelos de este tamaño. Hereda la licencia LFM Open License v1.0 del modelo base, lo que condiciona su uso comercial.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer (derivada de LiquidAI/LFM3-1.7B), ajuste fino LoRA |
| Parametros totales | 1.728.801.536 |
| Parametros activos | no disponible (no es un modelo MoE) |
| Longitud de contexto | 4096 tokens (longitud máxima usada en entrenamiento; contexto nativo del modelo base no disponible) |
| Tipos de cuantizacion | no disponible (el repo publica safetensors en fp16; no se documentan GGUF ni otras cuantizaciones) |
| Idiomas soportados | no disponible |
| Licencia | lfm-open-license-v1.0 |
| Formato de pesos | safetensors |
| Tamano del repo | 3.5 GB |
| Modelo base | LiquidAI/LFM3-1.7B |
| Dataset de entrenamiento | mrzenin/Decka-Only |
| Configuracion LoRA | r=32, alpha=64, dropout=0.05, target all-linear |
| Descargas | 54 |
| Likes | 0 |

## Arquitectura y entrenamiento

Decka no introduce una arquitectura nueva: es un adaptador LoRA sobre LiquidAI/LFM3-1.7B, un transformer de 1,7 mil millones de parámetros. El ajuste aplica LoRA con rango 32 y alpha 64 sobre todas las capas lineales (target all-linear), con dropout 0.05. El entrenamiento consistió en una sola época con tasa de aprendizaje 1e-4, longitud máxima de secuencia de 4096 tokens, precisión fp16 sobre una Tesla T4 y cálculo de pérdida únicamente sobre los tokens del asistente, lo que concentra el aprendizaje en las respuestas generadas y no en los turnos del usuario.

El conjunto de datos utilizado es mrzenin/Decka-Only, de autoría propia y sin documentación pública sobre su composición, número de tokens ni proporción de tareas. Según la model card, el modelo se entrenó para uso agéntico, razonamiento y código, y emite razonamiento delimitado por etiquetas think antes de cada respuesta. No se documentan fases de RLHF, DPO ni otras técnicas de alineación adicionales, ni innovaciones arquitectónicas propias más allá del modo de razonamiento inducido por el ajuste.

## Capacidades

- Generación de texto conversacional multi-turno, orientada a roleplay y diálogo.
- Razonamiento explícito previo a la respuesta mediante etiquetas think.
- Generación de código, según declara el autor en la model card.
- Razonamiento agéntico y encadenamiento de pasos (multi-step reasoning), según declara el autor.
- Soporte de tool calling / function calling: no disponible (no documentado).
- Capacidades multilingües: no disponible (idiomas no especificados).
- Capacidades de visión o audio: no disponibles.
- Modo thinking: sí, integrado en la salida mediante etiquetas think.

## Casos de uso

- Roleplay y personajes conversacionales: el ajuste sobre un dataset específico de diálogo y la emisión de razonamiento previo permiten mantener coherencia de personaje en conversaciones multi-turno dentro de la ventana de 4096 tokens.
- Asistentes conversacionales ligeros en local: con 1,7 mil millones de parámetros, puede desplegarse en GPUs de consumo para prototipos de atención al cliente o bots internos sin depender de la nube.
- Generación de código asistida en entornos con recursos limitados: el autor declara entrenamiento específico para código, lo que permite integrarlo en editores o scripts de generación de fragmentos.
- Prototipado de agentes con razonamiento visible: el bloque de etiquetas think permite auditar el razonamiento intermedio del modelo antes de la acción final, útil en pipelines agénticos experimentales.
- Investigación sobre razonamiento en modelos pequeños: sirve como caso de estudio de cómo un ajuste LoRA de una época induce un patrón de razonamiento explícito en un modelo de 1,7B.
- Generación de datos sintéticos conversacionales: puede producir diálogos con trazas de razonamiento para aumentar datasets de roleplay o instrucciones.
- Fine-tuning posterior: al ser un adaptador LoRA sobre LFM3-1.7B, puede servir de punto de partida para ajustes adicionales sobre dominios concretos.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible.

## Requisitos de hardware

- VRAM estimada para inferencia en fp16: aproximadamente 3,5 GB solo para pesos, más overhead de activaciones y caché KV; en la práctica, en torno a 4-5 GB para secuencias de 4096 tokens.
- En cuantización de 8 bits: aproximadamente 1,8-2 GB de pesos; en 4 bits, alrededor de 1 GB, aunque no se publican versiones GGUF ni cuantizadas oficiales.
- GPU recomendadas: Tesla T4 (la usada en el entrenamiento), RTX 3060 12 GB, RTX 4060 Ti, RTX 4090, A100 y H100 para mayor throughput.
- Cabe en GPU de consumo: sí, en tarjetas con 6-8 GB o más de VRAM en fp16, y en tarjetas de 4 GB con cuantización.
- Opciones de despliegue: transformers (librería declarada), con posibilidad de usar vLLM o TGI si el modelo base es compatible; llama.cpp y Ollama requerirían conversión a GGUF, no publicada.
- Latencia y throughput estimados: no disponibles.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Licencia | Notas |
|---|---|---|---|---|
| Decka (mrzenin) | 1,73B | 4096 (entrenamiento) | lfm-open-license-v1.0 | LoRA sobre LFM3-1.7B, razonamiento con etiquetas think, roleplay |
| LiquidAI/LFM3-1.7B | 1,7B (aprox.) | no disponible | lfm-open-license-v1.0 | Modelo base sin ajuste; capacidades generales |
| Qwen2.5-1.5B | 1,54B | 32.768 tokens | Apache 2.0 | Modelo generalista con contexto largo y licencia permisiva |
| Llama 3.2-1B | 1,24B | 128.000 tokens | Llama 3.2 Community License | Modelo generalista con contexto muy largo |

La comparación con Qwen2.5-1.5B y Llama 3.2-1B es orientativa por tamaño; no hay datos de benchmarks de Decka que permitan comparar rendimiento real. La ventaja diferencial de Decka es su especialización en roleplay y razonamiento explícito; su desventaja es la licencia restrictiva y la ausencia de datos públicos de evaluación.

## Limitaciones y advertencias

- Sesgos conocidos: no documentados; al entrenarse sobre un dataset propietario sin descripción, los sesgos del corpus son desconocidos.
- Riesgo de alucinación: elevado en un modelo de 1,7B sin benchmarks publicados; el razonamiento con etiquetas think no garantiza corrección factual.
- Limitaciones de contexto: la longitud máxima usada en entrenamiento es de 4096 tokens; secuencias más largas pueden degradar la calidad.
- Idiomas: no se especifican; probablemente el ajuste esté dominado por el idioma del dataset, sin garantías multilingües.
- Licencia: LFM Open License v1.0, con condiciones específicas para uso comercial; el autor recomienda revisar los términos del dataset mrzenin/Decka-Only antes de un uso comercial.
- Datos de entrenamiento opacos: no se publica composición, tamaño ni procedencia del dataset Decka-Only, lo que dificulta evaluar calidad y riesgos.
- Sin benchmarks: no hay métricas publicadas que permitan validar las capacidades declaradas (código, agentes, razonamiento).
- Advertencia sobre etiquetas think: el modelo emite razonamiento delimitado por etiquetas think que debe filtrarse en producción si no se quiere exponer al usuario final.
- Madurez: 54 descargas y 0 likes en el momento de la consulta; proyecto muy reciente y sin validación comunitaria.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/mrzenin/Decka
- Modelo base: https://huggingface.co/LiquidAI/LFM3-1.7B
- Dataset de entrenamiento: https://huggingface.co/datasets/mrzenin/Decka-Only
- Licencia LFM Open License v1.0: no disponible como enlace directo en la información proporcionada
