# insertmike/BotPsy-0.8B-q4f32_1-MLC

## Resumen

BotPsy-0.8B-q4f32_1-MLC es una conversión comunitaria (no oficial) del modelo BotPsy-0.8B de Tether AI Research al formato MLC, con cuantización `q4f32_1`, pensada para ejecutarse directamente en el navegador mediante WebLLM sobre WebGPU. El modelo base, [qvac/BotPsy-0.8B](https://huggingface.co/qvac/BotPsy-0.8B), es un fine-tune de Qwen3.5-0.8B, por lo que comparte su arquitectura y puede reutilizar la biblioteca de modelos WebGPU que WebLLM ya incluye para ese modelo.

Su relevancia principal es la inferencia 100% local en el navegador: al pesar unos 0,4 GB cuantizado, permite desplegar un pequeño modelo de generación de texto con soporte de tool calling sin backend ni GPU de servidor, ideal para demos, prototipos y aplicaciones web con privacidad por diseño. Hay que tener en cuenta que la conversión es solo texto: no incluye la torre de visión del checkpoint original, y los pesos no han sido modificados respecto al original salvo por la cuantización.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Heredada de Qwen3.5-0.8B (transformer decoder; detalles no disponibles) |
| Parametros totales | 0,8B aprox. (no disponible el dato exacto) |
| Parametros activos | no disponible (no se indica si es MoE) |
| Longitud de contexto | no disponible |
| Tipos de cuantizacion | q4f32_1 (pesos de 4 bits, activaciones FP32) |
| Idiomas soportados | no disponibles |
| Licencia | Apache 2.0 |
| Formato de pesos | MLC (tensor cache shards para WebLLM/WebGPU), derivado del checkpoint original |

## Arquitectura y entrenamiento

BotPsy-0.8B es un fine-tune de Qwen3.5-0.8B desarrollado por Tether AI Research, y esta versión MLC reutiliza directamente la arquitectura del modelo base. La conversión a MLC se ha hecho con cuantización `q4f32_1`, que comprime los pesos a 4 bits manteniendo activaciones en FP32, reduciendo el repositorio a unos 0,4 GB para su descarga y ejecución en navegador.

No se dispone de información sobre los datos de entrenamiento del fine-tune (número de tokens, composición del dataset, RLHF/DPO) ni sobre innovaciones técnicas del modelo base; para esos detalles habría que consultar la model card original de qvac/BotPsy-0.8B. Lo que sí documenta esta conversión es que los tool calls siguen la plantilla de chat de Qwen3.5, con bloques `<tool_call><function=...>` (sin etiquetas think en el formato indicado).

## Capacidades

- Generación de texto en el navegador vía WebLLM y WebGPU, sin servidor de inferencia.
- Tool calling siguiendo la plantilla de chat de Qwen3.5 (bloques `<tool_call><function=...>`), lo que permite integrarlo en flujos de agentes ligeros en cliente.
- Reutilización de la biblioteca precompilada de WebLLM para `Qwen3.5-0.8B-q4f32_1-MLC`, lo que simplifica el despliegue: basta redefinir el `model_id` y la URL en `appConfig`.
- No incluye capacidades de visión: la torre de visión del checkpoint original no está presente en esta conversión.
- Idiomas soportados y modos especiales (thinking mode, etc.): no disponibles en la información proporcionada.

## Casos de uso

- Chatbots que corren íntegramente en el navegador: al ejecutarse con WebLLM sobre WebGPU, el texto del usuario nunca sale del dispositivo, útil para asistentes con requisitos de privacidad.
- Prototipado rápido de interfaces conversacionales: la integración con `CreateMLCEngine` requiere pocas líneas de JavaScript y no necesita backend de inferencia.
- Agentes ligeros con tool calling en cliente: el modelo emite llamadas a funciones en el formato de Qwen3.5, por lo que puede disparar APIs locales (calculadora, búsqueda, formularios) desde una web.
- Demos y educación: su reducido tamaño (0,4 GB) lo hace adecuado para mostrar LLMs en navegador en talleres o documentación interactiva.
- Aplicaciones offline/PWA: una vez cacheados los pesos en el navegador, la inferencia funciona sin conexión, útil para herramientas de campo o entornos con conectividad limitada.
- Generación de texto asistida en productos web (redacción de respuestas, relleno de plantillas, resúmenes cortos) donde el coste de servidor debe ser cero.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible.

## Requisitos de hardware

- Al ejecutarse en navegador vía WebGPU, no se requiere VRAM de servidor: se usa la memoria de la GPU del cliente. Un modelo de 0,8B con cuantización q4f32_1 (~0,4 GB de pesos) debería funcionar en la mayoría de GPUs modernas con soporte WebGPU.
- Compatible con GPUs de consumo con soporte WebGPU (por ejemplo, GPUs integradas recientes y dedicadas de gama media); no se requieren A100 ni H100.
- Navegador con soporte WebGPU (Chrome/Edge recientes) y la librería `@mlc-ai/web-llm` en versión >= 0.2.89.
- Despliegue: WebLLM es la vía documentada. No se menciona soporte para vLLM, llama.cpp, Ollama o TGI en esta conversión (el checkpoint original qvac/BotPsy-0.8B podría tener otros formatos, no disponibles aquí).
- Latencia y throughput: no disponibles; al ser un modelo muy pequeño en navegador, se espera interactividad en tiempo real en GPUs con WebGPU, pero no hay mediciones publicadas.

## Comparativa con modelos similares

| Modelo | Parametros | Cuantizacion | Ejecucion | Licencia |
|---|---|---|---|---|
| BotPsy-0.8B-q4f32_1-MLC | 0,8B | q4f32_1 | Navegador (WebLLM/WebGPU) | Apache 2.0 |
| Qwen3.5-0.8B-q4f32_1-MLC (base en WebLLM) | 0,8B | q4f32_1 | Navegador (WebLLM/WebGPU) | no disponible |
| qvac/BotPsy-0.8B (original) | 0,8B | sin cuantizar (checkpoint original) | depende del formato original | Apache 2.0 |

BotPsy-0.8B-MLC se distingue de la versión base de Qwen3.5 en WebLLM por ser un fine-tune especializado, con la ventaja operativa de reutilizar su misma biblioteca precompilada. Rendimiento comparativo: no disponible.

## Limitaciones y advertencias

- Es una conversión comunitaria no oficial: los pesos están cuantizados pero sin modificar, y el mantenimiento depende del autor (insertmike), con 0 descargas registradas en el momento de la ficha.
- No incluye visión: la torre de visión del checkpoint original queda fuera; el modelo es solo texto.
- La información sobre idiomas, longitud de contexto, datos de entrenamiento y benchmarks no está disponible en esta model card; hay que remitirse a la model card original para el formato de prompt, uso previsto y limitaciones.
- Al ser un modelo de 0,8B, las capacidades de razonamiento, código y matemáticas serán limitadas frente a modelos mayores; el riesgo de alucinación es inherente a modelos de este tamaño.
- El tool calling depende de la plantilla de chat de Qwen3.5; un prompt mal formateado puede degradar el comportamiento.
- La licencia Apache 2.0 permite uso comercial sin restricciones relevantes, pero conviene revisar `ATTRIBUTIONS.md` del repositorio.
- La ejecución en navegador requiere soporte WebGPU, no disponible en todos los navegadores o dispositivos.

## Enlaces

- Ficha del modelo: https://huggingface.co/insertmike/BotPsy-0.8B-q4f32_1-MLC
- Modelo base: https://huggingface.co/qvac/BotPsy-0.8B
- WebLLM (GitHub): https://github.com/mlc-ai/web-llm
- MLC LLM: https://llm.mlc.ai
