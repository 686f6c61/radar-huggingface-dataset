# cacaosteve/nexathai-paxa-poopeyasr-50m-onnx

## Resumen

Paxa PoopeyASR ONNX es una conversión experimental del modelo de reconocimiento automático del habla (ASR) Paxa PoopeyASR 50M, desarrollado originalmente por Paxa Labs, publicada por el usuario cacaosteve bajo el paraguas del proyecto NexaThai. El modelo original es un sistema ASR ligero de aproximadamente 50 millones de parámetros orientado a tailandés e inglés, y esta versión concreta transforma el checkpoint int8 oficial en componentes neuronales ONNX en float32, además de reimplementar el frontend log-mel como convolución ONNX.

La relevancia de esta ficha es acotada: se trata de un artefacto de conversión de formato, no de un modelo nuevo. Su interés radica en que permite ejecutar un ASR tailandés-inglés de tamano reducido en runtimes ONNX (ONNX Runtime, navegadores, entornos embebidos) sin depender del stack de inferencia original. El autor advierte explícitamente de que es una implementación experimental de clip completo, no la implementación streaming original, y que no se ofrece ninguna garantía de precisión ni benchmark.

El repositorio ocupa 0,2 GB y no registra descargas ni likes en el momento de la consulta. La licencia de los pesos es CC BY-SA 4.0, mientras que el código de inferencia original es Apache 2.0, lo que introduce consideraciones de licencia que conviene revisar antes de un uso comercial.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | No disponible (modelo ASR original de Paxa Labs; componentes convertidos a ONNX) |
| Parametros totales | Aproximadamente 50M (según el nombre del modelo original) |
| Parametros activos | No aplica (no es MoE) |
| Longitud de contexto | No disponible (procesa clips de audio completos en esta conversión) |
| Tipos de cuantizacion | float32 en los componentes ONNX; el checkpoint original era int8 |
| Idiomas soportados | Tailandés (th), inglés (en) |
| Licencia | CC BY-SA 4.0 (pesos); Apache 2.0 (código de inferencia original) |
| Formato de pesos | ONNX (float32) |

## Arquitectura y entrenamiento

La información disponible no detalla la arquitectura interna del modelo original más allá de su naturaleza ASR y su tamano de 50M de parámetros. Lo que sí se documenta es el proceso de conversión: el checkpoint int8 oficial de Paxa Labs se transformó a componentes neuronales ONNX en float32, y el frontend log-mel del modelo se reimplementó como una convolución ONNX. Los scripts de exportación (tres en total) documentan la conversión, aunque dependen de una estructura de directorios de benchmark local y no constituyen un build autónomo.

No se dispone de información sobre el número de tokens de audio, la composición del dataset de entrenamiento, ni si hubo etapas de ajuste fino con RLHF o DPO. Tampoco se documentan innovaciones técnicas como decodificación especulativa o atención lineal. La conversión es de clip completo, lo que implica que procesa el audio entero de una vez en lugar de en streaming, a diferencia de la implementación original.

## Capacidades

- Reconocimiento automático del habla en tailandés e inglés.
- Transcripción de clips de audio completos (implementación whole-clip, no streaming).
- Ejecución mediante ONNX Runtime, lo que facilita el despliegue en entornos con soporte ONNX.
- Frontend log-mel implementado como convolución ONNX, integrado en el grafo.
- No se documenta soporte de tool calling ni function calling.
- No se documenta soporte de agentes ni razonamiento multi-step.
- No se documentan capacidades de visión, audio generativo ni modo thinking.
- Capacidades multilingües limitadas a los dos idiomas declarados (th, en).

## Casos de uso

- Transcripción de audio en tailandés e inglés en aplicaciones de escritorio o web: al estar en formato ONNX, puede integrarse en entornos JavaScript o Python con ONNX Runtime sin el stack original de Paxa Labs.
- Despliegue en dispositivos con recursos limitados: con aproximadamente 50M de parámetros, el modelo es adecuado para entornos embebidos o edge donde un ASR grande no cabría.
- Prototipado rápido de pipelines ASR: la conversión a ONNX permite experimentar con el modelo en herramientas que consumen ONNX antes de comprometerse con la implementación streaming original.
- Subtitulado de clips cortos previamente segmentados: al ser una implementación whole-clip, encaja en flujos donde el audio ya está dividido en fragmentos.
- Investigación sobre conversión de formatos: los scripts de exportación y la reimplementación del frontend log-mel sirven como referencia para estudiar cómo portar modelos ASR a ONNX.
- Evaluación comparativa de runtimes: permite medir el rendimiento de ONNX Runtime frente al stack original en una tarea ASR concreta, aunque sin garantías de paridad de precisión.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la información disponible. El autor indica explícitamente que no se implica ningún benchmark ni garantía de precisión.

## Requisitos de hardware

- VRAM estimada para inferencia: no disponible de forma oficial; por el tamano de 50M de parámetros en float32, la huella de pesos ronda los 200 MB, a lo que hay que sumar el consumo del runtime y del frontend de audio.
- GPU recomendadas: no disponible; por tamano, cualquier GPU con al menos 1-2 GB de memoria libre debería ser suficiente, aunque no hay datos oficiales.
- Cabe en GPU de consumo: previsiblemente sí, en tarjetas de gama baja y media, aunque no se documenta compatibilidad verificada.
- Opciones de despliegue: ONNX Runtime (principal opción documentada); no se documenta soporte de vLLM, llama.cpp, Ollama ni TGI, que no aplican a un modelo ASR.
- Latencia y throughput estimados: no disponibles.

## Comparativa con modelos similares

| Modelo | Parametros | Idiomas | Formato | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| Paxa PoopeyASR ONNX (esta ficha) | ~50M | th, en | ONNX float32 | CC BY-SA 4.0 | Hugging Face (0 descargas) |
| Paxa PoopeyASR original | ~50M | th, en | Checkpoint int8 | CC BY-SA 4.0 | Hugging Face (paxalabs) |
| Whisper small | ~244M | Multilingüe | Varios | MIT | Amplia |
| Whisper tiny | ~39M | Multilingüe | Varios | MIT | Amplia |

La comparación con Whisper se ofrece solo como referencia de categoria (ASR ligero multilingüe); no se dispone de datos de rendimiento comparativo entre ambos.

## Limitaciones y advertencias

- Conversión experimental: el autor no garantiza precisión ni paridad con el modelo original.
- Implementación whole-clip: no reproduce el comportamiento streaming del modelo original, lo que la hace inadecuada para transcripción en tiempo real.
- Sin benchmarks publicados: no hay evidencia cuantitativa de calidad en la información disponible.
- Licencia CC BY-SA 4.0 en los pesos: impone obligaciones de atribución y compartir bajo la misma licencia, lo que puede condicionar el uso comercial.
- Código de inferencia original bajo Apache 2.0: conviene revisar LICENSE y NOTICE para cumplir ambas licencias.
- Idiomas limitados a tailandés e inglés; no se documenta cobertura de otros idiomas.
- Riesgo de alucinación y errores de transcripción inherente a los modelos ASR, sin datos de tasa de error disponibles.
- Los scripts de exportación dependen de una estructura de directorios local y no son un build autónomo, lo que dificulta la reproducibilidad.
- Sin descargas ni validación comunitaria en el momento de la consulta.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/cacaosteve/nexathai-paxa-poopeyasr-50m-onnx
- Modelo original de Paxa Labs: https://huggingface.co/paxalabs/paxa-poopeyasr-50m
