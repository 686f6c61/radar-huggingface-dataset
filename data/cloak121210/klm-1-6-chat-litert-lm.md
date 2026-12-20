# Cloak121210/KLM-1.6-Chat-LiteRT-LM

## Resumen

KLM-1.6-Chat-LiteRT-LM es una conversión cuantizada en INT8 del modelo MinimaLabs/KLM-1.6-Chat, empaquetada en el formato `.litertlm` para su ejecución en dispositivos mediante el runtime LiteRT-LM de Google. El modelo base es un transformer híbrido de aproximadamente 99 millones de parámetros que combina capas Gated DeltaNet-2 con atención clásica, y ofrece una ventana de contexto de 32K tokens. Está orientado a conversación, razonamiento y uso de herramientas en entornos con recursos limitados.

La relevancia de esta ficha radica en que demuestra el patrón habitual de despliegue on-device: un modelo pequeño (sub-100M) cuantizado a 8 bits y empaquetado en un formato propietario de runtime (LiteRT-LM) para Android, escritorio o CLI. El artefacto pesa unos 106 MB, lo que lo hace viable en móviles y sistemas embebidos sin GPU dedicada. La licencia Apache-2.0 facilita su integración comercial, aunque el soporte multilingüe se limita al inglés.

Conviene señalar que se trata de un repositorio de terceros (autor Cloak121210) que redistribuye una cuantización del modelo original de MinimaLabs; no es un modelo entrenado desde cero ni una versión oficial del autor del modelo base.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer híbrido: Gated DeltaNet-2 + atención |
| Parametros totales | ~99M |
| Parametros activos | No aplica (no es MoE) |
| Longitud de contexto | 32K tokens |
| Tipos de cuantizacion | INT8 |
| Idiomas soportados | Inglés (en) |
| Licencia | Apache-2.0 |
| Formato de pesos | LiteRT-LM (`.litertlm`) |

## Arquitectura y entrenamiento

El modelo base emplea una arquitectura híbrida que combina capas Gated DeltaNet-2 (un mecanismo de atención lineal con estado recurrente) con capas de atención estándar. Este diseño busca reducir el coste computacional y de memoria frente a un transformer puramente atencional, algo crítico en un modelo de ~99M de parámetros destinado a inferencia on-device. La ventana de contexto de 32K tokens es notable para un modelo de este tamaño, y probablemente se apoya en la eficiencia de las capas DeltaNet para gestionar secuencias largas sin un crecimiento cuadrático del coste.

No se dispone de información sobre el número de tokens de entrenamiento, la composición del dataset, ni si se aplicaron técnicas de alineación como RLHF o DPO. Tampoco se detallan innovaciones adicionales como decodificación especulativa. La información disponible se limita a la arquitectura híbrida y al tamaño del modelo.

## Capacidades

- Generación de texto conversacional en inglés.
- Razonamiento (etiquetado como "reasoning" en los tags del repositorio).
- Uso de herramientas (tool use / function calling), según los tags del modelo.
- Conversación multi-turno dentro de la ventana de 32K tokens.
- Ejecución on-device mediante el runtime LiteRT-LM (CPU, GPU o NPU según el backend soportado).
- No se documentan capacidades de visión, audio ni modo de pensamiento explícito.

## Casos de uso

- Asistente conversacional embebido en aplicaciones Android: el modelo puede gestionar diálogos multi-turno en local gracias a sus 32K tokens de contexto y a su tamaño de ~106 MB en INT8, sin depender de la nube.
- Automatización de tareas con tool calling en dispositivos: los tags indican soporte de uso de herramientas, lo que permite integrar el modelo en flujos donde deba invocar funciones locales (calendario, notas, APIs del sistema) mediante LiteRT-LM.
- Razonamiento ligero en el borde: para tareas de clasificación, resumen o respuesta a preguntas en inglés donde no sea viable enviar datos a un servidor por privacidad o latencia.
- Prototipado de agentes pequeños: útil para validar pipelines de agentes multi-paso en entornos de desarrollo antes de escalar a modelos mayores.
- Aplicaciones de escritorio o CLI offline: el formato `.litertlm` se integra en runtimes de LiteRT-LM para escritorio, permitiendo asistentes locales sin conexión.
- Educación y demos de inferencia on-device: su reducido tamaño y licencia Apache-2.0 lo hacen adecuado para talleres y pruebas de concepto sobre despliegue de LLM en móviles.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible.

## Requisitos de hardware

- VRAM/RAM estimada para inferencia: ~106 MB de pesos en INT8, más overhead del runtime; cabe holgadamente en menos de 1 GB de memoria total.
- GPU recomendadas: no requiere GPU dedicada; el runtime LiteRT-LM soporta backends de CPU, GPU y NPU según el dispositivo.
- Compatibilidad con GPU de consumo: sí, aunque el objetivo principal es la ejecución en CPU/NPU de móviles y sistemas embebidos.
- Opciones de despliegue: LiteRT-LM (runtime oficial de Google AI Edge) en Android, escritorio o CLI. No se indica compatibilidad con vLLM, llama.cpp, Ollama ni TGI, dado el formato propietario `.litertlm`.
- Latencia y throughput: no disponibles en la información proporcionada.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Licencia | Formato / despliegue |
|---|---|---|---|---|
| KLM-1.6-Chat-LiteRT-LM (esta ficha) | ~99M | 32K | Apache-2.0 | LiteRT-LM, INT8 |
| MinimaLabs/KLM-1.6-Chat (base) | ~99M | 32K | Apache-2.0 | Pesos originales (no especificado) |
| Alternativas on-device sub-100M | no disponible | no disponible | no disponible | no disponible |

No se dispone de datos de benchmarks ni de modelos comparables concretos en la información proporcionada; la única comparación fiable es con el modelo base del que deriva esta cuantización.

## Limitaciones y advertencias

- Solo soporta inglés; no hay evidencia de capacidades multilingües.
- Al ser un modelo de ~99M de parámetros, su capacidad de razonamiento y conocimiento factual es limitada frente a modelos de mayor tamaño; riesgo elevado de alucinación en preguntas abiertas o de conocimiento general.
- Es una cuantización INT8 de terceros (Cloak121210), no una versión oficial de MinimaLabs; la fidelidad respecto al modelo base no está verificada con benchmarks.
- El formato `.litertlm` está atado al runtime LiteRT-LM; no es portable a otros motores de inferencia sin conversión.
- La licencia Apache-2.0 permite uso comercial, pero conviene verificar los términos del modelo base y la atribución requerida.
- No hay información sobre sesgos, datos de entrenamiento ni evaluación de seguridad; en producción conviene aplicar filtros y validación adicional.
- El repositorio tiene 0 descargas y 1 like en el momento de la consulta, lo que sugiere poca validación comunitaria.

## Enlaces

- Repositorio en Hugging Face: https://huggingface.co/Cloak121210/KLM-1.6-Chat-LiteRT-LM
- Archivos del repositorio: https://huggingface.co/Cloak121210/KLM-1.6-Chat-LiteRT-LM/tree/main
- Modelo base: https://huggingface.co/MinimaLabs/KLM-1.6-Chat
- Runtime LiteRT-LM (Google AI Edge): https://github.com/google-ai-edge/LiteRT-LM
