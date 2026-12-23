# jm2787/PatrickStar-DeepSeek-V41-Flash-C6-1223

## Resumen

PatrickStar-DeepSeek-V41-Flash-C6-1223 es un modelo de lenguaje experimental de 6.650.149.504 parámetros totales, publicado por el usuario jm2787, entrenado desde cero con las herramientas ModelLight y mini-TwinLM. Utiliza como referencia la arquitectura y el tokenizador de DeepSeek-V4.1-Flash-1214, pero con pesos nuevos procedentes de un entrenamiento propio, no de un ajuste del modelo original. El paquete se distribuye en safetensors con cuantización FP8 por bloques y expertos enrutados MXFP4.

El modelo está pensado para experimentación con arquitecturas, entrenamiento y carga de pesos cuantizados, no para uso en producción. Solo el backbone de texto recibió entrenamiento lingüístico; las ramas de visión y DSpark se inicializaron de forma aleatoria y se congelaron. La mezcla de entrenamiento fue principalmente en inglés y el autor documenta fallos de seguimiento de instrucciones, repeticiones y pérdida de contexto en pruebas de decodificación greedy.

Su relevancia es limitada a investigación: sirve como banco de pruebas para arquitecturas híbridas con atención dispersa, expertos enrutados y cuantización agresiva (MXFP4/E8M0) en un tamaño manejable de 6,6B parámetros, con licencia Apache 2.0 y aviso MIT del proyecto upstream.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer con mHC, Engram, atención dispersa y mezcla de expertos (4 de 5 expertos enrutados más 1 compartido) |
| Parametros totales | 6.650.149.504 (incluye ramas de visión, proyección y DSpark congeladas) |
| Parametros activos | No disponible |
| Longitud de contexto | 4.096 tokens (contexto de entrenamiento) |
| Tipos de cuantizacion | FP8 por bloques, MXFP4 en expertos enrutados, escalas E8M0 (QAT) |
| Idiomas soportados | Principalmente inglés; chino no fiable según el autor |
| Licencia | Apache 2.0 (con aviso MIT de DeepSeek preservado en LICENSE) |
| Formato de pesos | safetensors (9 shards de modelo más 1 shard de estado auxiliar) |

Backbone de texto: 5.000.111.872 parámetros, 9 capas, dimensión oculta 5.120 y 64 cabezas de atención.

## Arquitectura y entrenamiento

El backbone de texto sigue una arquitectura de tipo transformer con atención dispersa, componentes mHC y Engram, y una capa de mezcla de expertos con 4 de 5 expertos enrutados más 1 experto compartido. El entrenamiento se realizó con cuantización consciente (QAT) usando FP8 por bloques para los pesos generales, MXFP4 para los expertos enrutados y escalas E8M0. El modelo se entrenó desde cero con ModelLight y mini-TwinLM, tomando la arquitectura y el tokenizador de DeepSeek-V4.1-Flash-1214 como referencia.

El preentrenamiento cubrió 150.000.000 tokens efectivos en 36.622 pasos. El ajuste supervisado (SFT) añadió 45.000.000 tokens con formato regular más 401.720 tokens de identidad, en 73.707 pasos, con 32.131.719 tokens objetivo supervisados (incluidos los marcadores de fin de asistente). No se documenta RLHF ni DPO. Las ramas de visión y DSpark se inicializaron aleatoriamente y permanecieron congeladas; solo el backbone de texto recibió entrenamiento de lenguaje.

## Capacidades

- Generación de texto en inglés, con calidad limitada según las pruebas del autor.
- Capacidad de razonamiento y matemáticas: no documentada de forma específica.
- Generación de código: no documentada.
- Tool calling / function calling: no disponible.
- Soporte de agentes y razonamiento multi-paso: no disponible.
- Capacidades multilingües: limitadas al inglés; el chino se describe como poco fiable.
- Capacidad de visión: la rama existe pero está congelada y sin entrenamiento, por lo que no es funcional.
- Modo de pensamiento (etiquetas think): no documentado.

## Casos de uso

- Investigación en arquitecturas híbridas: el modelo permite estudiar el comportamiento de atención dispersa combinada con mezcla de expertos (4 de 5 enrutados más 1 compartido) en un tamaño de 6,6B parámetros, comparando con implementaciones de referencia.
- Experimentos de cuantización: al usar QAT con FP8 por bloques, MXFP4 y escalas E8M0, sirve para validar pipelines de carga de pesos cuantizados y medir el impacto de cada esquema en la perplejidad.
- Pruebas de entrenamiento con ModelLight y mini-TwinLM: el paquete incluye `model_spec.json`, `export_manifest.json` y `verification.json`, lo que facilita reproducir y auditar el proceso de entrenamiento y exportación.
- Validación de runtimes de inferencia: el autor indica que la carga directa con runtimes genéricos de Transformers no está validada, por lo que el modelo es útil para probar implementaciones específicas de `deepseek_v41` y el códec de chat 1214.
- Estudio de congelación de ramas: las ramas de visión y DSpark congeladas permiten analizar el efecto de mantener submódulos sin entrenar dentro de un modelo multimodal.
- Docencia y demostraciones de fallos: los comportamientos documentados (ignorar instrucciones, repetir frases, perder turnos previos) sirven como casos prácticos de evaluación de alucinación y seguimiento de instrucciones en modelos pequeños.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible.

## Requisitos de hardware

- VRAM estimada para inferencia: no disponible. El tamaño del repo es de 11,4 GB en safetensors, pero el autor advierte que el recuento de parámetros no está verificado y no debe inferirse VRAM a partir de él.
- GPU recomendadas: no disponible.
- Compatibilidad con GPU de consumo: no disponible; el formato MXFP4 y FP8 por bloques requiere soporte específico de runtime.
- Opciones de despliegue: requiere un runtime compatible con la implementación `deepseek_v41` de mini-TwinLM, el códec de chat 1214 y los layouts de cuantización de `export_manifest.json`. La carga directa con Transformers genéricos no está validada. No se documenta compatibilidad con vLLM, llama.cpp, Ollama ni TGI.
- Latencia y throughput: no disponibles.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Licencia | Disponibilidad |
|---|---|---|---|---|
| PatrickStar-DeepSeek-V41-Flash-C6-1223 | 6,65B totales (backbone de texto 5,0B) | 4.096 tokens | Apache 2.0 | Hugging Face, 0 descargas, 0 likes |
| DeepSeek-V4.1-Flash-1214 (referencia upstream) | No disponible en la informacion proporcionada | No disponible | No disponible | Hugging Face (referenciado en la model card) |
| Alternativas de 6-7B de propósito general | No disponible | No disponible | No disponible | No disponible |

No se dispone de datos suficientes para una comparativa cuantitativa con alternativas de la misma categoría.

## Limitaciones y advertencias

- El autor documenta que, en pruebas de decodificación greedy, el modelo a veces ignora instrucciones, repite frases, pierde el hilo de turnos anteriores e introduce presentaciones en respuestas no relacionadas.
- Las respuestas en chino se describen como poco fiables; la mezcla de entrenamiento fue principalmente en inglés.
- Las ramas de visión y DSpark están inicializadas aleatoriamente y congeladas: no aportan capacidades multimodales reales.
- La carga directa con runtimes genéricos de Transformers no está validada; se necesita un runtime compatible con `deepseek_v41` y los layouts de cuantización del manifiesto.
- El recuento de parámetros no está verificado y no debe usarse para inferir tamaño de pesos ni VRAM.
- El modelo tiene 0 descargas y 0 likes, y fue creado en diciembre de 2026: no hay evidencia de uso en producción ni de validación comunitaria.
- La licencia Apache 2.0 permite uso comercial, pero el aviso MIT de DeepSeek debe preservarse según el autor.
- El contexto de entrenamiento es de solo 4.096 tokens, lo que limita tareas que requieran ventanas largas.
- Riesgo de alucinación elevado por el tamaño reducido y el entrenamiento limitado (150M tokens efectivos de preentrenamiento).

## Enlaces

- Hugging Face: https://huggingface.co/jm2787/PatrickStar-DeepSeek-V41-Flash-C6-1223
- Modelo de referencia upstream: https://huggingface.co/deepseek-ai/DeepSeek-V4.1-Flash-1214/tree/1589ebaad349c28fa53ee02584ff0b48c1728522
