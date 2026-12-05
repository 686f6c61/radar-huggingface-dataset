# muhammedekinci/yazgi-tts-1-safe

## Resumen

yazgi-tts-1-safe es un fork endurecido del modelo de síntesis de voz en turco yazgi-tts-1, desarrollado originalmente por Erkam Kavak. El autor del fork, muhammedekinci, no modifica el modelo ni las ocho voces integradas: con la misma semilla, la salida de audio es bit a bit idéntica a la del modelo original, tanto en CUDA como en CPU. Lo que cambia es el empaquetado y la forma de carga, pensada para entornos donde no se permiten ficheros pickle ni descargas de red.

El modelo resuelve un problema de despliegue en producción: el original distribuía los pesos en formato pickle de PyTorch (`model.pt`, `codec.pt`) y descargaba dependencias del Hub en tiempo de ejecución. Este fork usa exclusivamente safetensors, verifica la integridad con SHA-256 fijado en el paquete antes de cada carga, no realiza ninguna petición de red y elimina la clonación de voz, que requería descargar SpeechBrain en tiempo de ejecución.

Con 56,25 millones de parámetros y un repositorio de 0,4 GB, es un modelo TTS compacto y específico para turco, con licencia Apache 2.0. Su relevancia actual radica en la combinación de seguridad de la cadena de suministro, ausencia de límite de longitud de texto (normalización por fragmentos en cortes de frase y decodificación por ventanas con memoria plana) y un pool de concurrencia (`YazgiPool`) que reduce de 29 s a aproximadamente 1 s la espera del octavo llamante en escenarios de muchos clientes simultáneos.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | no disponible (modelo TTS con codec de audio y normalizador de texto turco) |
| Parametros totales | 56.252.673 |
| Parametros activos | no aplica (no es MoE) |
| Longitud de contexto | no disponible (texto de entrada sin límite práctico tras el fork; upstream fallaba por encima de ~30.000 caracteres) |
| Tipos de cuantizacion | no disponible (pesos en safetensors; el repo no documenta cuantizaciones) |
| Idiomas soportados | turco (tr) |
| Licencia | apache-2.0 |
| Formato de pesos | safetensors (`model`, `codec`, `voices.safetensors`) |

## Arquitectura y entrenamiento

La información disponible no detalla la arquitectura interna del modelo más allá de que se trata de un sistema de text-to-speech con un componente de codec de audio y un normalizador de texto específico para turco (`normalizer-tr`, versión >=0.7.0,<0.8). El fork reduce el fichero de codec de 388 MB a 101 MB al conservar únicamente el decodificador y almacenar el frame de silencio, eliminando el codificador de 72M que solo se empleaba para clonación de voz.

El modelo base se entrenó con datos de varios corpus de habla turca: `cloud0day3/alania-synthetic-speech-tr`, `espnet/yodas2`, `fsicoli/common_voice_21_0` y `google/fleurs`. No se dispone de información sobre el número de tokens, la composición exacta del dataset ni sobre si se aplicaron técnicas de RLHF o DPO. La innovación técnica destacable de este fork no está en el modelo sino en el empaquetado: carga exclusiva mediante safetensors, verificación de integridad SHA-256, ausencia total de pickle y de red, requisito de `torch>=2.10` por las CVE-2025-32434 y CVE-2026-24747, y procesamiento de texto largo por fragmentos con memoria constante.

## Capacidades

- Síntesis de voz en turco con ocho voces integradas: `male-01`, `male-02`, `male-03`, `male-04`, `female-01`, `female-02`, `female-03` y `female-04`.
- Generación de audio determinista: con la misma semilla, la salida es bit a bit idéntica a la del modelo original, en CUDA y en CPU.
- Normalización de texto turco para fechas, precios, direcciones y números (por ejemplo, "14 Ekim'de saat 15:30'da" o "1.299,90 TL").
- Procesamiento de texto largo sin límite: normalización por fragmentos en cortes de frase y decodificación por ventanas con memoria plana, superando el límite de ~30.000 caracteres y los ~25 minutos de audio del original.
- Concurrencia mediante `YazgiPool`: múltiples llamantes simultáneos con turnos de una frase, reduciendo la espera del octavo llamante de 29 s a aproximadamente 1 s.
- Servidor HTTP integrado con límite de tamaño de cuerpo, comprobación de clave en tiempo constante y clave leída de una variable de entorno.
- No soporta clonación de voz (eliminada deliberadamente en el fork).
- No soporta tool calling, function calling, agentes ni razonamiento multi-step: es un modelo TTS, no un LLM.
- No soporta visión ni audio de entrada.

## Casos de uso

- Atención al cliente automatizada en turco: el modelo puede generar respuestas de voz para confirmaciones de pedidos, estados de envío y direcciones de entrega, como muestran los ejemplos de la model card (fechas, precios y direcciones normalizados correctamente).
- Anuncios de comercio electrónico: lectura de totales de cesta, opciones de pago a plazos y disponibilidad de stock con normalización precisa de cifras y moneda turca.
- Sistemas de megafonía y avisos públicos: con `YazgiPool` se pueden atender múltiples llamantes concurrentes con turnos de una frase, adecuado para paneles de información o aeropuertos.
- Audiolibros y contenido largo: la ausencia de límite de longitud y la decodificación por ventanas permiten narrar pasajes de varios minutos sin agotar memoria, con memoria plana incluso en GPU de 12 GB.
- Integración en pipelines con restricciones de seguridad: entornos que prohíben pickle y descargas de red pueden desplegarlo gracias a safetensors, verificación SHA-256 y lectura exclusiva de directorio local.
- Servicios HTTP de síntesis de voz: el servidor integrado con límite de cuerpo y clave por variable de entorno permite exponer el modelo como API interna sin infraestructura adicional.
- Generación de contenido educativo o de accesibilidad: lectura de textos largos en turco para personas con discapacidad visual o para material de aprendizaje de idiomas.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la información disponible.

Los únicos datos de rendimiento medidos son de producción de audio: 7,6 minutos de audio generados en 40 s en una RTX 5070 Ti Laptop (aproximadamente 11× tiempo real). En texto largo, `female-01` presenta pausas entre frases de hasta unos 2 s y lee a 7,3–7,9 s por cada 100 caracteres, frente a 5,9–7,0 s por 100 caracteres de las demás voces, de forma consistente con las semillas 0, 1 y 2.

## Requisitos de hardware

- VRAM estimada para inferencia: no disponible de forma explícita; el modelo original agotaba 12 GB de GPU con más de ~25 minutos de audio, mientras que este fork mantiene la memoria plana.
- GPU recomendadas: RTX 5070 Ti Laptop validada por el autor (40 s para 7,6 minutos de audio); cualquier GPU con suficiente VRAM para un modelo de 56M de parámetros.
- Cabe en GPU de consumo: sí, con 56M de parámetros y pesos de 0,4 GB; también funciona en CPU con salida bit a bit idéntica.
- Opciones de despliegue: paquete `yazgi-tts-safe` con carga desde directorio local, `YazgiPool` para concurrencia y servidor HTTP integrado. No se documenta soporte para vLLM, llama.cpp, Ollama ni TGI.
- Latencia y throughput: aproximadamente 11× tiempo real en RTX 5070 Ti Laptop; espera del octavo llamante de ~1 s con `YazgiPool` frente a 29 s en el original.
- Requisito de software: `torch>=2.10`, `numpy`, `safetensors` y `normalizer-tr>=0.7.0,<0.8`.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Idiomas | Licencia | Formato | Concurrencia | Clonacion de voz |
|---|---|---|---|---|---|---|---|
| yazgi-tts-1-safe (este) | 56,25M | sin límite práctico | tr | apache-2.0 | safetensors | YazgiPool | no |
| yazgi-tts-1 (upstream) | 56,25M | ~30.000 caracteres | tr | apache-2.0 | pickle (.pt, .npz) | un llamante a la vez | sí (descarga en runtime) |
| Alternativas TTS multilingües | no disponible | no disponible | no disponible | no disponible | no disponible | no disponible | no disponible |

No se dispone de datos de benchmarks ni de otras alternativas comparables en la información proporcionada. La comparación principal es con el modelo upstream, del que este fork hereda pesos y voces idénticos pero mejora el empaquetado, la seguridad y la concurrencia.

## Limitaciones y advertencias

- Solo soporta turco; no es multilingüe.
- No dispone de clonación de voz: fue eliminada deliberadamente porque el original descargaba SpeechBrain en tiempo de ejecución.
- Riesgo de alucinación no aplica en el sentido de texto generado, pero la normalización de texto turco puede fallar en formatos numéricos o abreviaturas no contemplados por `normalizer-tr`.
- `female-01` presenta pausas más largas y una velocidad de lectura más lenta en textos largos, lo que puede requerir ajuste o selección de otra voz según el caso de uso.
- Requiere `torch>=2.10` por motivos de seguridad (CVE-2025-32434, CVE-2026-24747), lo que puede limitar entornos con versiones antiguas de PyTorch.
- La licencia Apache 2.0 permite uso comercial, pero se debe conservar el aviso de licencia y la atribución correspondiente.
- El modelo tiene 140 descargas y 0 likes en el momento de la consulta, por lo que la validación comunitaria es escasa.
- No se documentan sesgos específicos del modelo; al estar entrenado con corpus de habla turca, puede reflejar sesgos de acento o registro presentes en esos datasets.
- El servidor HTTP integrado está pensado para uso interno; no se documentan medidas de seguridad adicionales más allá del límite de cuerpo y la comprobación de clave en tiempo constante.

## Enlaces

- Hugging Face: https://huggingface.co/muhammedekinci/yazgi-tts-1-safe
- Modelo base: https://huggingface.co/erkamk/yazgi-tts-1
- Guía de instalación: https://huggingface.co/muhammedekinci/yazgi-tts-1-safe/blob/main/docs/kurulum.md
- Textos de muestras largas: https://huggingface.co/muhammedekinci/yazgi-tts-1-safe/blob/main/samples/long-form/texts.json
- Dataset cloud0day3/alania-synthetic-speech-tr: https://huggingface.co/datasets/cloud0day3/alania-synthetic-speech-tr
- Dataset espnet/yodas2: https://huggingface.co/datasets/espnet/yodas2
- Dataset fsicoli/common_voice_21_0: https://huggingface.co/datasets/fsicoli/common_voice_21_0
- Dataset google/fleurs: https://huggingface.co/datasets/google/fleurs
