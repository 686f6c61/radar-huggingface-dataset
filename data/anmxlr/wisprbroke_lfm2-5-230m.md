# anmxlr/wisprbroke_lfm2.5-230m

## Resumen
`wisprbroke_lfm2.5-230m` es una cuantización en formato GGUF del modelo base LiquidAI/LFM2.5-230M, publicada por el usuario anmxlr y afinada específicamente para la tarea de limpieza y corrección de texto transcrito (dictado por voz) sin necesidad de system prompts. El modelo está pensado para ejecutarse íntegramente en local, dentro de la aplicación WisprBroke, y su autor lo presenta como una alternativa más rápida que usar un LLM de propósito general con instrucciones de sistema.

Con 229.693.184 parámetros (aproximadamente 230 millones), se trata de un modelo pequeño orientado a una tarea acotada: postprocesar transcripciones eliminando muletillas, corrigiendo puntuación y normalizando el texto. La relevancia actual radica en su enfoque de "modelo especializado de bolsillo": al no requerir system prompts, reduce la latencia y el consumo de tokens en comparación con modelos generalistas, a costa de una capacidad muy limitada fuera de su dominio.

La ficha se basa en los metadatos del Hub y en la model card pública; no se dispone de información detallada sobre el proceso de entrenamiento, los datos utilizados ni resultados de benchmarks.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | No disponible (modelo base LiquidAI/LFM2.5-230M; arquitectura LFM2 no detallada en la información proporcionada) |
| Parametros totales | 229.693.184 (~230 M) |
| Parametros activos | No aplica (no se indica que sea MoE) |
| Longitud de contexto | No disponible |
| Tipos de cuantizacion | GGUF (cuantizaciones concretas no especificadas) |
| Idiomas soportados | Inglés (`en`) |
| Licencia | Apache 2.0 |
| Formato de pesos | GGUF |
| Tamano del repo | 0,2 GB |
| Modelo base | LiquidAI/LFM2.5-230M |
| Pipeline | text-generation |

## Arquitectura y entrenamiento
El modelo deriva del base LiquidAI/LFM2.5-230M, un modelo de 230 millones de parámetros de la familia LFM2 de LiquidAI. La información proporcionada no detalla la arquitectura interna (tipo de transformer, atención, etc.) ni el número de tokens de entrenamiento, la composición del dataset o si se aplicaron técnicas de RLHF o DPO.

La model card indica que el modelo fue construido específicamente para la aplicación WisprBroke con el objetivo de limpiar y corregir texto transcrito sin depender de system prompts. No se especifica si el ajuste se realizó mediante fine-tuning supervisado, destilación o instrucciones embebidas, ni se documenta el conjunto de datos de limpieza utilizado. El tag `cleanup` en el Hub confirma la tarea objetivo.

## Capacidades
- Generación de texto orientada a la limpieza y corrección de transcripciones (eliminación de muletillas, corrección de puntuación y normalización).
- Funcionamiento sin system prompts, lo que simplifica la integración en aplicaciones de dictado.
- Ejecución local en dispositivo, gracias al tamaño reducido (~230 M) y al formato GGUF.
- Soporte de conversación básica según el tag `conversational` del Hub.
- Idiomas: únicamente inglés.
- No se documentan capacidades de tool calling, function calling, agentes, razonamiento multi-paso, visión, audio ni modo de pensamiento.

## Casos de uso
- **Limpieza de dictado por voz en local**: integrado en la app WisprBroke, el modelo recibe la transcripción bruta y devuelve el texto corregido sin enviar datos a la nube, lo que es adecuado para aplicaciones de privacidad.
- **Postprocesado de transcripciones en pipelines de ASR**: tras un motor de reconocimiento de voz, el modelo puede eliminar repeticiones y muletillas antes de almacenar o mostrar el texto.
- **Redacción asistida en editores de texto**: al corregir puntuación y normalizar frases cortas, puede usarse como paso previo a la inserción en un documento.
- **Procesamiento por lotes de notas de voz**: con 230 M de parámetros y formato GGUF, puede ejecutarse en CPU o GPU de gama baja para limpiar grandes volúmenes de transcripciones.
- **Integración en aplicaciones de escritorio**: al no requerir system prompts ni modelos grandes, encaja en clientes ligeros (Electron, apps nativas) que necesitan latencia baja.
- **Prototipado de asistentes de voz**: sirve como componente de limpieza en prototipos donde no se quiere depender de APIs externas.
- **Filtrado de texto dictado en entornos sin conexión**: útil en escenarios con conectividad limitada o requisitos de confidencialidad.

## Benchmarks y rendimiento
No se han publicado resultados de benchmarks en la información disponible.

## Requisitos de hardware
- **VRAM estimada**: al tratarse de un modelo de ~230 M en GGUF, la inferencia puede ejecutarse con menos de 1 GB de memoria en cuantizaciones de 4 bits; no se dispone de cifras oficiales.
- **GPU recomendadas**: no se especifican; por tamaño, cabe en GPUs consumer como RTX 3060, RTX 4060 o superiores, y probablemente en iGPUs con suficiente memoria compartida.
- **CPU**: viable en CPU moderna gracias al tamaño reducido y al formato GGUF.
- **Opciones de despliegue**: llama.cpp, Ollama, y cualquier runtime compatible con GGUF; no se documenta soporte específico para vLLM o TGI.
- **Latencia y throughput**: no disponibles; el autor afirma que es "significativamente más rápido" que LLMs generales con system prompts, pero sin cifras.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Licencia | Formato | Notas |
|---|---|---|---|---|---|
| wisprbroke_lfm2.5-230m | ~230 M | No disponible | Apache 2.0 | GGUF | Especializado en limpieza de transcripciones, sin system prompts |
| LiquidAI/LFM2.5-230M (base) | ~230 M | No disponible | Apache 2.0 | No disponible | Modelo base generalista del que deriva |
| Modelos de limpieza de texto tipo GEC (p. ej. T5-small) | ~60-250 M | Variable | Variable | safetensors/GGUF | Enfoque similar de corrección gramatical, pero no específicos de dictado |

La comparación se limita a lo que se puede inferir de la información disponible; no se dispone de datos de rendimiento comparativos.

## Limitaciones y advertencias
- **Idioma**: solo inglés; no se garantiza un comportamiento correcto en castellano u otros idiomas.
- **Dominio acotado**: está especializado en limpieza de transcripciones; su uso como LLM generalista producirá resultados pobres.
- **Riesgo de alucinación**: no se documenta; en tareas de corrección, existe riesgo de reescritura no fiel del texto original.
- **Contexto**: longitud de contexto no disponible; probablemente limitada por el tamaño del modelo base.
- **Licencia**: Apache 2.0 permite uso comercial, pero se recomienda revisar la licencia del modelo base LiquidAI/LFM2.5-230M.
- **Documentación escasa**: no hay detalles de entrenamiento, datos ni evaluaciones; la fiabilidad en producción no está verificada.
- **Mantenimiento**: el repositorio tiene pocas descargas (236) y un solo like; el soporte de la comunidad es limitado.

## Enlaces
- Hugging Face: https://huggingface.co/anmxlr/wisprbroke_lfm2.5-230m
- Modelo base: https://huggingface.co/LiquidAI/LFM2.5-230M
- Aplicación WisprBroke: https://www.anmxlr.dev/wisprbroke
