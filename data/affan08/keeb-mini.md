# affan08/keeb-mini

## Resumen

keeb-mini es un ajuste fino (fine-tuning) de SmolLM2-360M-Instruct realizado por el autor affan08, orientado a tareas de escritura integradas en un teclado Android. El modelo está especializado en funciones propias de un teclado inteligente: limpieza de dictado, corrección de textos, ajuste de tono, acortar o expandir texto y respuestas inteligentes (smart replies). Está entrenado únicamente en inglés.

Su relevancia radica en el despliegue: se distribuye como un paquete int8 de MediaPipe LLM Inference (`keeb-mini.task`, aproximadamente 385 MB) que la aplicación keeb descarga y ejecuta completamente offline en el dispositivo. Se apoya en SmolLM2-360M-Instruct, un modelo pequeño de 360 millones de parámetros, lo que lo hace viable para inferencia local en móviles sin conexión a servidores.

La información pública disponible es muy limitada: la model card no detalla arquitectura, datos de entrenamiento, benchmarks ni requisitos de hardware más allá del paquete MediaPipe y la referencia al modelo base.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | no disponible (heredada de SmolLM2-360M-Instruct; transformer) |
| Parametros totales | 360M (según el modelo base SmolLM2-360M-Instruct) |
| Parametros activos | no aplica (no es MoE) |
| Longitud de contexto | no disponible |
| Tipos de cuantizacion | int8 (paquete MediaPipe LLM Inference) |
| Idiomas soportados | inglés (en) |
| Licencia | Apache 2.0 |
| Formato de pesos | paquete `.task` de MediaPipe / LiteRT (int8); safetensors no disponible |

## Arquitectura y entrenamiento

El modelo parte de HuggingFaceTB/SmolLM2-360M-Instruct, un transformer decoder-only de 360 millones de parámetros, y ha sido ajustado por affan08 para tareas específicas de teclado. La model card no proporciona detalles sobre el conjunto de datos de ajuste fino, el número de tokens de entrenamiento, la composición del dataset ni si se emplearon técnicas de RLHF o DPO.

La innovación destacable no está en la arquitectura sino en el formato de despliegue: el modelo se empaqueta como bundle int8 de MediaPipe LLM Inference (`.task`) pensado para ejecutarse en Android de forma offline. No se documentan técnicas como decodificación especulativa, atención lineal ni otras optimizaciones.

## Capacidades

- Limpieza de dictado: corrección de transcripciones de voz a texto.
- Corrección y proofreading de textos escritos.
- Ajuste de tono (tones) de mensajes.
- Acortar o expandir texto (shorten/expand).
- Respuestas inteligentes (smart replies) para conversaciones.
- Generación de texto en inglés.
- Ejecución completamente offline en dispositivo mediante MediaPipe.
- No se documenta soporte de tool calling, function calling, agentes, visión, audio ni modo de razonamiento extendido.

## Casos de uso

- Teclado inteligente en Android: el modelo se integra en la aplicación keeb para ofrecer corrección y sugerencias mientras el usuario escribe, ejecutándose offline gracias al bundle MediaPipe int8 de ~385 MB.
- Limpieza de dictado por voz: tras la transcripción, el modelo elimina muletillas y corrige errores para producir texto limpio sin enviar datos a la nube.
- Respuestas rápidas en mensajería: genera smart replies contextuales en conversaciones de chat, aprovechando su ajuste específico para esta tarea.
- Reescritura de mensajes con tono ajustado: permite al usuario reformular un texto en un tono más formal o informal antes de enviarlo.
- Resumen y expansión de textos cortos: acorta mensajes largos o expande notas breves en el propio teclado.
- Corrección ortográfica y gramatical offline: proofreading local en inglés para usuarios que priorizan privacidad y funcionamiento sin conexión.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la información disponible.

## Requisitos de hardware

- El paquete int8 de MediaPipe ocupa aproximadamente 385 MB, lo que sugiere un requisito de memoria en el rango de 0,4-1 GB según el runtime.
- Diseñado para ejecución on-device en Android mediante MediaPipe LLM Inference / LiteRT.
- No se especifican GPU recomendadas ni VRAM para escritorio.
- No se documentan opciones de despliegue en servidor (vLLM, llama.cpp, Ollama, TGI) en la información disponible.
- Latencia y throughput: no disponible.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Idiomas | Licencia | Formato |
|---|---|---|---|---|---|
| keeb-mini | 360M | no disponible | inglés | Apache 2.0 | MediaPipe `.task` int8 |
| SmolLM2-360M-Instruct (base) | 360M | no disponible | inglés | Apache 2.0 | safetensors / GGUF |
| Modelos de escritura on-device de propósito general | no disponible | no disponible | no disponible | no disponible | no disponible |

La comparativa más directa es con su modelo base, SmolLM2-360M-Instruct, del que hereda tamaño y licencia pero al que añade especialización en tareas de teclado y empaquetado para MediaPipe. No se dispone de datos de rendimiento comparativo.

## Limitaciones y advertencias

- Solo soporta inglés; no hay capacidades multilingües documentadas.
- El tamaño de 360M parámetros limita el razonamiento complejo y aumenta el riesgo de alucinación en tareas abiertas.
- La model card no documenta sesgos conocidos ni evaluación de seguridad.
- La longitud de contexto no está especificada, lo que dificulta planificar usos con textos largos.
- El formato de despliegue está orientado a MediaPipe en Android; no se documentan alternativas de inferencia en servidor.
- El repositorio tiene 0 descargas y 0 likes en el momento de la consulta, lo que indica ausencia de validación comunitaria.
- Aunque la licencia es Apache 2.0 (permisiva para uso comercial), conviene verificar las condiciones del modelo base SmolLM2-360M-Instruct.

## Enlaces

- Hugging Face: https://huggingface.co/affan08/keeb-mini
- Modelo base: https://huggingface.co/HuggingFaceTB/SmolLM2-360M-Instruct
