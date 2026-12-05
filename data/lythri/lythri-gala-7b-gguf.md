# Lythri/Lythri-Gala-7B-GGUF

## Resumen

Lythri-Gala-7B-GGUF es la distribucion en formato GGUF de Lythri-Gala-7B, un modelo de lenguaje orientado a conversacion, soporte emocional y escritura creativa, desarrollado por Lythri. Esta variante cuantizada esta pensada para inferencia local en dispositivos (on-device) mediante llama.cpp y aplicaciones compatibles como Ollama o LM Studio, lo que permite ejecutar el modelo sin depender de infraestructura en la nube.

El modelo base cuenta con 7.463.013.674 parametros totales y, segun la model card, aproximadamente 4.500 millones de parametros activos, lo que sugiere una arquitectura de mezcla de expertos (MoE) con activacion dispersa. Esta construido sobre Gemma 4 y se distribuye bajo licencia Apache 2.0, lo que facilita su uso comercial y su integracion en productos.

La relevancia de esta publicacion radica en su enfoque en inferencia local con cuantizaciones de alta precision (Q8_0, Q6_K, Q5_K_M) y en su orientacion a casos de acompanamiento conversacional y escritura creativa. El autor advierte que los modelos Lythri son especialmente sensibles a la cuantizacion, por lo que recomienda emplear el mayor nivel de precision que permita el hardware disponible.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer con mezcla de expertos (MoE), basada en Gemma 4 |
| Parametros totales | 7.463.013.674 |
| Parametros activos | Aproximadamente 4.500 millones |
| Longitud de contexto | no disponible |
| Tipos de cuantizacion | Q8_0 (7,5 GiB), Q6_K (5,8 GiB), Q5_K_M (5,4 GiB) |
| Idiomas soportados | no disponible |
| Licencia | Apache 2.0 |
| Formato de pesos | GGUF (cuantizaciones convertidas desde pesos BF16 originales) |

## Arquitectura y entrenamiento

La informacion disponible indica que Lythri-Gala-7B se construye sobre Gemma 4 y emplea una arquitectura de mezcla de expertos, con 7,46 mil millones de parametros totales y aproximadamente 4,5 mil millones activos por token. Esta configuracion busca reducir el coste computacional por token manteniendo una capacidad de representacion cercana a la de un modelo denso de mayor tamano, lo que encaja con el objetivo declarado de inferencia on-device.

No se han publicado en la informacion disponible detalles sobre el numero de tokens de entrenamiento, la composicion del dataset, el uso de RLHF o DPO, ni innovaciones tecnicas especificas como decodificacion especulativa o mecanismos de atencion alternativa. La model card remite a la ficha del modelo original para obtener detalles de entrenamiento y evaluacion. Las cuantizaciones incluidas se han convertido directamente desde los pesos BF16 originales.

## Capacidades

- Generacion de texto conversacional multi-turno, orientada a dialogo natural.
- Soporte emocional y acompanamiento conversacional, segun la orientacion declarada del modelo.
- Escritura creativa, incluyendo narrativa y composicion de texto libre.
- Seguimiento de instrucciones, con mejoras declaradas en instruction following respecto a versiones anteriores de la familia.
- Inferencia local en dispositivos mediante llama.cpp, Ollama y LM Studio.
- Compatibilidad con endpoints (etiqueta endpoints_compatible en el repositorio).
- Soporte de tool calling / function calling: no disponible en la informacion proporcionada.
- Capacidades de agente y razonamiento multi-paso: no disponible en la informacion proporcionada.
- Capacidades multilingues: no disponible en la informacion proporcionada.
- Modo thinking, vision o audio: no disponible en la informacion proporcionada.

## Casos de uso

- Asistente de acompanamiento personal en local: el modelo puede mantener conversaciones multi-turno en el dispositivo del usuario sin enviar datos a la nube, lo que resulta adecuado para aplicaciones de bienestar emocional donde la privacidad es critica.
- Escritura creativa asistida: util para generar borradores de relatos, dialogos o poemas en herramientas de escritura que se ejecutan en portatiles con GPU de consumo, gracias a las cuantizaciones de 5,4 a 7,5 GiB.
- Chatbot de soporte emocional en aplicaciones moviles o de escritorio: su tamano y su orientacion conversacional permiten integrarlo en apps de acompanamiento con inferencia offline mediante llama.cpp u Ollama.
- Prototipado rapido de productos conversacionales: los desarrolladores pueden desplegar el modelo con `ollama run` o `llama-cli` en minutos para validar flujos de dialogo antes de invertir en infraestructura.
- Generacion de contenido en entornos con conectividad limitada: al ejecutarse on-device, es util en escenarios de campo,教育 o asistencia donde no hay acceso estable a APIs en la nube.
- Experimentacion e investigacion en modelos MoE pequenos: con 7,46 mil millones de parametros totales y 4,5 mil millones activos, sirve como banco de pruebas para estudiar el comportamiento de arquitecturas dispersas en hardware de consumo.
- Integracion en asistentes de escritorio tipo LM Studio: usuarios finales pueden seleccionar la cuantizacion Q8_0 para maxima calidad o Q5_K_M para equipos con menos memoria, ajustando temperatura y top-p segun la model card.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible. La model card remite a la ficha del modelo original (Lythri/Lythri-Gala-7B) para consultar los resultados de evaluacion.

## Requisitos de hardware

- VRAM estimada para inferencia: aproximadamente 7,5 GiB para Q8_0, 5,8 GiB para Q6_K y 5,4 GiB para Q5_K_M, a los que hay que sumar el espacio para el contexto KV cache.
- GPU recomendadas: no disponible en la informacion proporcionada. Por el tamano de las cuantizaciones, tarjetas con 8-12 GB de VRAM (por ejemplo, RTX 3060 12 GB, RTX 4060 Ti 16 GB, RTX 4070) son candidatas razonables para Q8_0, aunque el fabricante no especifica modelos concretos.
- Cabe en GPU de consumo: si, al menos en las cuantizaciones publicadas, siempre que la GPU disponga de VRAM suficiente para el archivo mas el contexto.
- Opciones de despliegue: llama.cpp (`llama-cli`), Ollama, LM Studio y cualquier runtime compatible con GGUF.
- Parametros de muestreo recomendados por el autor: temperatura 0,8, top-p 0,95, top-k 64 y repeat penalty 1,05.
- Latencia y throughput estimados: no disponible en la informacion proporcionada.

## Comparativa con modelos similares

No se dispone de datos de rendimiento del modelo ni de especificaciones completas de alternativas en la informacion proporcionada, por lo que la comparativa cuantitativa no esta disponible. A continuacion se indican los aspectos que si pueden contrastarse a nivel de ficha tecnica:

| Modelo | Parametros totales | Parametros activos | Contexto | Licencia | Formato |
|---|---|---|---|---|---|
| Lythri-Gala-7B-GGUF | 7,46 mil millones | ~4,5 mil millones | no disponible | Apache 2.0 | GGUF |
| Alternativas de la misma categoria | no disponible | no disponible | no disponible | no disponible | no disponible |

## Limitaciones y advertencias

- Sensibilidad a la cuantizacion: el propio autor advierte que los modelos Lythri son muy sensibles a la cuantizacion y recomienda usar la mayor precision posible; las cuantizaciones de bits bajos funcionan pero no son recomendables.
- Riesgo de alucinacion: no se han publicado evaluaciones de fidelidad factual en la informacion disponible; como modelo generativo orientado a conversacion y escritura creativa, es esperable que pueda producir contenido inventado.
- Sesgos conocidos: no disponible en la informacion proporcionada.
- Limitaciones de contexto e idioma: la longitud de contexto y los idiomas soportados no se detallan en la informacion disponible.
- Uso comercial: la licencia Apache 2.0 permite uso comercial, pero el modelo se construye sobre Gemma 4, por lo que conviene verificar las condiciones de la licencia del modelo base original.
- Aplicaciones de soporte emocional: un modelo de lenguaje no sustituye atencion psicologica profesional; en productos de salud mental debe acompanarse de salvaguardas y derivacion a profesionales.
- Madurez del repositorio: el repositorio registra 0 descargas y 0 likes en el momento de la consulta, por lo que no hay evidencia de uso en produccion ni validacion externa.

## Enlaces

- Repositorio GGUF: https://huggingface.co/Lythri/Lythri-Gala-7B-GGUF
- Modelo base: https://huggingface.co/Lythri/Lythri-Gala-7B
- DOI asociado: https://doi.org/10.5281/zenodo.23179311
- Banner del proyecto: https://huggingface.co/spaces/Lythri/README/resolve/main/Banner_flat.png
