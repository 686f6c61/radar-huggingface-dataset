# Feyd89/Muse-Glimmer-1.5-30B-NVFP4-capy-flash

## Resumen
Muse-Glimmer-1.5-30B-NVFP4-capy-flash es un artefacto listo para servir del modelo Muse Glimmer 1.5 (30B) de Meta Superintelligence Labs, empaquetado por el usuario Feyd89 para el motor de inferencia capy-flash v0.19.0 o superior. El modelo base es un transformer de 30.000 millones de parámetros en formato NVFP4 (cuantización de 4 bits entrenada con quantization in the loop), pensado para ejecutarse en dos GPUs de 16 GB en paralelo de tensores, con decodificación especulativa mediante el drafter DFlash2 de Meta.

El artefacto no recuantiza: conserva los pesos NVFP4 originales de Meta y los reempaqueta en un contenedor `.ninfer` propio de capy-flash, junto con el drafter DFlash2 (5 capas) y el tokenizador y plantilla de chat del release. Su relevancia radica en que permite servir un modelo de 30B con contexto de hasta 1.048.576 tokens (786.432 en la configuración por defecto) en hardware consumer de gama alta (dos RTX 5070 Ti), algo inusual para este tamaño.

El modelo está orientado a generación de texto con modo de razonamiento configurable (`low`, `medium`, `high`, `xhigh`) y soporte de tool calling en formato OpenAI y Anthropic. La licencia es Apache 2.0, aunque el autor incluye copias de la política de uso de Meta.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer con atención híbrida: 52 capas, de las cuales 39 atienden sobre ventana local de 2.048 tokens y 13 son capas globales; drafter DFlash2 de 5 capas para decodificación especulativa |
| Parametros totales | 30.000 millones (30B) |
| Parametros activos | no disponible (no es MoE) |
| Longitud de contexto | Hasta 1.048.576 tokens; 786.432 tokens en la configuración por defecto del lanzador |
| Tipos de cuantizacion | NVFP4 (E2M1 con escala E4M3 por cada 16 elementos, divisor por tensor y escala de activación estática; W4A4 en prompt chunks >16 tokens, BF16 en decodificación) para proyecciones feed-forward y atención; BF16 para normas; drafter en NVFP4 W4A16 y BF16 |
| Idiomas soportados | no disponible |
| Licencia | Apache 2.0 (con copia de USAGE_POLICY.md de Meta) |
| Formato de pesos | `.ninfer` (contenedor propietario de capy-flash), 17.569.780.740 bytes; tokenizador y chat template embebidos |

## Arquitectura y entrenamiento
El modelo es un transformer de 52 capas con un esquema de atención híbrido: tres de cada cuatro capas atienden sobre una ventana local fija de 2.048 tokens con caché de tamaño constante, mientras que las 13 capas globales mantienen una caché KV que crece con el contexto (6.656 bytes por token en cada tarjeta). Esta combinación permite escalar a contextos de más de un millón de tokens sin un coste lineal de memoria en todas las capas.

Los pesos provienen del release NVFP4 de Meta (`meta-models/Muse-Glimmer-1.5-30B-NVFP4`), entrenado con quantization in the loop, lo que significa que la cuantización a 4 bits se aplicó durante el entrenamiento y no como post-procesado. El artefacto incluye además el drafter DFlash2 (`meta-models/Muse-Glimmer-1.5-30B-NVFP4-assistant`), un modelo auxiliar de 5 capas con selector de candidatos que comparte el embedding de tokens y la cabeza de salida con el modelo objetivo, y que se usa para decodificación especulativa (7 borradores por ronda en modo `--spec auto`). La conversión al formato `.ninfer` fue verificada parámetro a parámetro: 709 parámetros comparados con los checkpoints originales, 0 diferencias.

## Capacidades
- Generación de texto con modo de razonamiento activado por defecto en esfuerzo `xhigh`, configurable mediante `reasoning_effort` (`low`, `medium`, `high`, `xhigh`; el servidor mapea `none`, `minimal` y `off` a `low`, y `max` a `xhigh`).
- Tool calling y function calling en los formatos de OpenAI y Anthropic.
- Razonamiento multi-paso y capacidad de agente, implícita en el modo de razonamiento y el soporte de herramientas.
- Contexto largo de hasta 1.048.576 tokens, con atención local en 39 de las 52 capas para contener el coste de memoria.
- Decodificación especulativa con el drafter DFlash2 (modos `--spec auto`, `--spec off`, `--spec dflash2`), con texto greedy idéntico con y sin drafter.
- Capacidades multilingües: no disponible (no se especifican idiomas en la información).
- Visión: no incluida; el artefacto sirve únicamente el modelo de texto (la torre de visión queda fuera).
- Concurrencia de hasta 16 peticiones simultáneas (sin caché de contexto) o 3 peticiones con `--max-concurrency 3 --no-prefix-reuse`.

## Casos de uso
- Atención al cliente automatizada: el modelo puede gestionar conversaciones multi-turno con contexto muy largo gracias a sus hasta 1.048.576 tokens de ventana, manteniendo el historial completo de la conversación sin truncar.
- Generación de código en producción: soporta tool calling en formato OpenAI y Anthropic, por lo que puede integrarse en pipelines de CI/CD como agente que invoca herramientas (ejecución de tests, consulta a repositorios) y razona sobre los resultados.
- Análisis de documentos extensos: con contexto de más de un millón de tokens, es adecuado para resumir, extraer información o responder preguntas sobre libros, contratos o bases de código completas en una sola pasada.
- Asistentes de razonamiento matemático y técnico: el modo de razonamiento configurable (`low` a `xhigh`) permite ajustar el esfuerzo de cómputo según la dificultad de la tarea, útil en aplicaciones donde la latencia y la precisión deben equilibrarse.
- Despliegue en hardware consumer de gama alta: al caber en dos RTX 5070 Ti de 16 GB en tensor parallel, es una opción para laboratorios o desarrolladores que quieren servir un modelo de 30B sin GPUs de datacenter.
- Agentes autónomos multi-paso: la combinación de contexto largo, tool calling y razonamiento por etapas lo hace apto para agentes que planifican, ejecutan herramientas y revisan resultados en bucles largos.
- Evaluación e investigación de cuantización NVFP4: el artefacto sirve como referencia reproducible de un modelo entrenado con quantization in the loop, con verificación de conversión documentada.

## Benchmarks y rendimiento
No se han publicado resultados de benchmarks en la información disponible. La model card menciona una medición de decodificación (8 prompts en prosa con respuestas de 256 tokens a temperatura 0 en capy-flash v0.19.0 sobre Ryzen 9 9900X y 2 × RTX 5070 Ti 16 GB), pero el texto proporcionado está truncado antes de incluir las cifras.

## Requisitos de hardware
- VRAM: dos GPUs `sm_120` con 16 GB de VRAM cada una (probado en dos RTX 5070 Ti); en la configuración de contexto máximo quedan unos 0,25 GiB libres por tarjeta.
- GPU recomendadas: RTX 5070 Ti (16 GB) en par; no se mencionan A100, H100 ni otras GPUs de datacenter para este artefacto.
- Cabe en consumer GPU: sí, en dos GPUs consumer de 16 GB con arquitectura `sm_120` (Blackwell). No se necesita peer-to-peer entre ellas.
- Opciones de despliegue: exclusivamente capy-flash v0.19.0 o superior (motor `ninfer`), con endpoints compatibles con OpenAI y Anthropic en el puerto 8080. No se menciona soporte para vLLM, llama.cpp, Ollama ni TGI.
- Requisitos de sistema: Linux x86_64, driver NVIDIA con soporte CUDA 13.1 (R580 o superior), 21 GB de disco. Nada se ejecuta en CPU (el embedding de tokens reside en RAM del host).
- Latencia y throughput: no disponibles en la información proporcionada (la sección de mediciones está truncada).

## Comparativa con modelos similares
No disponible. La información proporcionada no incluye modelos comparables ni datos de rendimiento de alternativas de la misma categoría.

## Limitaciones y advertencias
- El artefacto está atado a capy-flash v0.19.0 o superior y al formato `.ninfer`; no es directamente utilizable en otros motores de inferencia.
- Requiere dos GPUs `sm_120` de 16 GB y CUDA 13.1 (driver R580 o superior); no funciona en GPUs de arquitecturas anteriores ni en una sola tarjeta.
- No incluye la torre de visión: solo sirve el modelo de texto.
- El contexto máximo de 1.048.576 tokens solo es alcanzable en dos tarjetas que no ejecuten nada más; la configuración por defecto es de 786.432 tokens.
- La concurrencia está limitada: una petición a la vez en la configuración por defecto, hasta 16 sin caché de contexto.
- Sesgos conocidos: no disponible.
- Riesgo de alucinación: no disponible (no se documenta en la información).
- Idiomas soportados: no disponible.
- Licencia Apache 2.0, pero se incluye una copia de `USAGE_POLICY.md` de Meta cuyas restricciones no se detallan en la información; conviene revisarla antes de uso comercial.
- El repositorio tiene 3 descargas y 0 likes, y fue creado en diciembre de 2026; es un artefacto de terceros (Feyd89) sobre un release de Meta, no un release oficial.
- La cabeza de salida está rellenada con 192 filas vacías hasta 202.240; es un detalle de empaquetado que puede afectar a integraciones que inspeccionen la forma del tensor.

## Enlaces
- Repositorio Hugging Face: https://huggingface.co/Feyd89/Muse-Glimmer-1.5-30B-NVFP4-capy-flash
- Modelo base: https://huggingface.co/meta-models/Muse-Glimmer-1.5-30B
- Release NVFP4 de Meta: https://huggingface.co/meta-models/Muse-Glimmer-1.5-30B-NVFP4
- Drafter NVFP4 de Meta: https://huggingface.co/meta-models/Muse-Glimmer-1.5-30B-NVFP4-assistant
- Motor capy-flash: https://github.com/ValerioDolci/capy-flash
