# mlboydaisuke/compose1-LiteRT-LM

## Resumen

Compose1 LiteRT-LM es una conversión a formato LiteRT-LM del modelo opencompose/compose1, un transformer de arquitectura Llama con 123 millones de parámetros entrenado desde cero para generar respuestas breves de una o dos frases. El autor de la conversión es mlboydaisuke, que publica el artefacto como un único fichero `.litertlm` de 127.925.408 bytes con pesos cuantizados a int8, pensado para inferencia en dispositivo (on-device) mediante el runtime LiteRT-LM de Google AI Edge.

El interés de esta ficha no reside en la calidad del modelo base, que el propio autor original describe como pequeño y entrenado con un presupuesto de tokens reducido, sino en el proceso de conversión y validación: se comprobó que la salida del fichero cuantizado coincide token a token con la del modelo original en float32 bajo decodificación greedy. Es, por tanto, un ejemplo reproducible de portado de un modelo pequeño a un runtime de borde con paridad numérica verificada.

La relevancia práctica es limitada pero concreta: sirve como referencia para quien necesite empaquetar modelos pequeños en LiteRT-LM para Android o Apple Silicon, y como caso de estudio de cuantización weight-only frente a cuantización con cómputo entero. El contexto original del modelo es de 512 tokens, aunque el fichero configura 4.096 por defecto en el runtime.

## Especificaciones técnicas

| Parámetro | Valor |
|---|---|
| Arquitectura | Transformer tipo Llama |
| Parámetros totales | 123 millones (127.925.408 bytes en el fichero int8) |
| Parámetros activos | no aplica (no es MoE) |
| Longitud de contexto | 512 tokens en el modelo original; 4.096 configurados por defecto en LiteRT-LM, sin probar más allá de 512 |
| Tipos de cuantización | int8 simétrico por canal en pesos de capas fully connected, con desquantización a float32 y cómputo en float32 (receta `weight_only_wi8_afp32` de ai-edge-quantizer 0.9.0) |
| Idiomas soportados | no disponible (la model card no especifica; el modelo base se entrenó presumiblemente en inglés, a juzgar por los ejemplos) |
| Licencia | Apache 2.0 |
| Formato de pesos | `.litertlm` (LiteRT-LM), fichero único `compose1_weight-only-int8.litertlm` |

## Arquitectura y entrenamiento

El modelo base sigue la arquitectura Llama con 123 millones de parámetros, entrenado desde cero según la model card original. No se dispone de información sobre el número de tokens de entrenamiento, la composición del dataset ni si se aplicaron fases de RLHF o DPO; la model card original solo advierte de que el presupuesto de tokens es pequeño y de que las respuestas, aunque fluidas, son con frecuencia incorrectas.

La conversión a LiteRT-LM aplica cuantización weight-only: los pesos de las capas fully connected se cuantizan a int8 de forma simétrica y por canal, y se desquantizan a float32 en tiempo de ejecución, de modo que el cómputo se realiza íntegramente en float32. El autor documenta que la alternativa de cuantización con cómputo entero (`dynamic_wi8_afp32`) solo reproducía los ids de token del modelo original en 14 de 16 prompts de prueba, mientras que la receta weight-only alcanzó paridad completa en los 285 ids generados a través de tres procesos independientes en Linux x86-64. En Android (Pixel 8a, CPU) se verificaron 4 de los 16 prompts, con coincidencia exacta respecto al float32 original y respecto a la ejecución en CPU de Apple Silicon.

## Capacidades

- Generación de texto breve: respuestas de una o dos frases, orientadas a preguntas directas.
- Formato de chat ChatML: el runtime aplica automáticamente la plantilla de chat al pasar una pregunta simple por `--input_prompt`.
- Inferencia on-device en CPU: validado en Linux x86-64, Android (Pixel 8a) y Apple Silicon.
- Decodificación greedy (top-k 1) como modo de referencia validado.
- No se documenta soporte de tool calling, function calling, agentes, razonamiento multi-paso, visión, audio ni modo thinking.
- Capacidades multilingües: no disponibles; los ejemplos de la model card están en inglés.

## Casos de uso

- Respuestas rápidas en aplicaciones Android: el fichero se ejecuta en la CPU de un Pixel 8a con LiteRT-LM v0.19.0, lo que permite integrar un generador de respuestas cortas sin conexión de red ni servidor.
- Prototipado de pipelines on-device: sirve como modelo de referencia para validar la integración de LiteRT-LM en una app antes de sustituirlo por un modelo mayor con el mismo formato.
- Pruebas de regresión de runtimes de borde: al existir paridad documentada token a token contra float32, el fichero es útil como caso de prueba para verificar que una nueva versión de LiteRT-LM no altera la salida.
- Demostración educativa de cuantización: el contraste documentado entre `weight_only_wi8_afp32` y `dynamic_wi8_afp32` (16 de 16 frente a 14 de 16 prompts con paridad) sirve para ilustrar el impacto de la cuantización en la fidelidad de la salida.
- Asistente de respuestas de una línea en herramientas CLI: con 123 millones de parámetros y un fichero de 128 MB, cabe en entornos con recursos muy limitados para generar respuestas cortas a preguntas simples.
- Evaluación comparativa de modelos pequeños: útil como línea base de baja calidad pero reproducible para calibrar métricas de fluidez frente a corrección en modelos de menos de 200 millones de parámetros.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la información disponible.

La model card únicamente documenta verificaciones de paridad de salida, no métricas de calidad:

| Prueba | Entorno | Prompts | Resultado |
|---|---|---:|---|
| Paridad de ids de token | Linux x86-64, `litert-lm-api` 0.18.0 (Python) | 16 | 285 ids generados idénticos al float32 original en 3 procesos independientes |
| Paridad de respuestas | Pixel 8a, Android CPU, LiteRT-LM v0.19.0 | 4 de 16 | 4 respuestas idénticas al float32 original y a la ejecución en Apple Silicon |

## Requisitos de hardware

- Almacenamiento: 127.925.408 bytes (unos 128 MB) para el fichero `.litertlm`.
- VRAM: no aplica en el modo validado; la ejecución verificada es en CPU. No se documenta consumo de memoria en GPU.
- GPU: el backend `--backend=gpu` provocó un fallo de segmentación en un Pixel 8a con LiteRT-LM v0.19.0 antes de generar texto; el autor recomienda usar CPU.
- Cabe en cualquier dispositivo con al menos unos pocos cientos de MB de memoria libre, incluidos móviles Android y Macs con Apple Silicon.
- Opciones de despliegue: binario `litert_lm_main` de LiteRT-LM v0.19.0 para macOS ARM64, más las bibliotecas `libGemmaModelConstraintProvider.dylib` y `libwebgpu_dawn.dylib`; API Python `litert-lm-api` 0.18.0 en Linux.
- Latencia y throughput: no disponibles en la información proporcionada.
- No probado: NPU, iPhone, GPU de otros dispositivos ni conversación multi-turno.

## Comparativa con modelos similares

No disponible. La información proporcionada no incluye datos de rendimiento ni especificaciones de modelos alternativos que permitan una comparación rigurosa. Como referencia estructural, el propio modelo base opencompose/compose1 (123 millones de parámetros, Apache 2.0) es el punto de comparación natural, del que esta ficha es una conversión cuantizada con paridad de salida verificada.

## Limitaciones y advertencias

- Calidad baja por diseño: el modelo original advierte de que es diminuto y está entrenado con pocos tokens, por lo que sus respuestas son fluidas pero frecuentemente incorrectas. El ejemplo de la model card sobre el uso de un mapa es una muestra clara de alucinación.
- Contexto real de 512 tokens: el fichero configura 4.096 por defecto en LiteRT-LM, pero nada por encima de 512 fue probado. Si LiteRT-LM devuelve `RESOURCE_EXHAUSTED`, hay que iniciar una conversación nueva, ya que en una prueba con LiteRT-LM 0.19.1 la sesión no aceptó más mensajes tras ese error.
- Backend GPU inestable: fallo de segmentación documentado en Pixel 8a; usar CPU.
- Conversación multi-turno no probada.
- Idiomas soportados sin especificar; los ejemplos disponibles están en inglés.
- Licencia Apache 2.0, pero la model card original pide comprobar las licencias de los datasets de entrenamiento antes de un uso comercial.
- Sin soporte documentado de tool calling, agentes, visión ni audio.
- El repositorio registra 0 descargas y 0 likes en el momento de la consulta, lo que indica ausencia de validación por parte de la comunidad.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/mlboydaisuke/compose1-LiteRT-LM
- Modelo base: https://huggingface.co/opencompose/compose1
- Revisión del modelo base usada en la conversión: https://huggingface.co/opencompose/compose1/tree/032fbc447375c6024f6ed4b9060d219dc00986d5
- Repositorio LiteRT-LM: https://github.com/google-ai-edge/LiteRT-LM
- Release v0.19.0 de LiteRT-LM: https://github.com/google-ai-edge/LiteRT-LM/releases/download/v0.19.0/litert_lm_main.macos_arm64
