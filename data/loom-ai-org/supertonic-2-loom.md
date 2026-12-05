# loom-ai-org/supertonic-2-loom

## Resumen

Supertonic 2 Loom es una exportación del modelo de síntesis de voz (TTS) Supertonic 2 de Supertone, empaquetado en formato GGUF para el motor loom.cpp. El modelo original es un sistema TTS on-device que codifica el texto internamente, sin necesidad de un fonemizador externo, lo que simplifica el pipeline de inferencia a un único paso texto-audio. Esta exportación no modifica los pesos: reproduce los mismos 66,6 millones de parámetros del checkpoint base dentro del contenedor autodescriptivo de loom.cpp, que incluye las topologías de grafo, el tokenizador y el script de control.

El modelo está pensado para despliegue local y en dispositivos, con un tamaño de repositorio de 1,9 GB y soporte para cinco idiomas (inglés, coreano, español, portugués y francés). Su relevancia actual radica en que elimina la dependencia de fonemizadores y de infraestructura de servidor, permitiendo generar voz de forma determinista y reproducible con una única llamada de inferencia. La licencia OpenRAIL-M heredada del modelo base impone restricciones de uso que conviene revisar antes de integrarlo en producción.

La exportación incluye diez voces precalculadas (F1-F5 y M1-M5) en archivos JSON, con una voz (F1) embebida por defecto en el GGUF. La API de loom-py expone tanto una puerta de alto nivel (`text2speech.infer`) como acceso directo al driver embebido para ajustar parámetros no expuestos.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | TTS on-device exportado a loom.cpp (grafos trazados con longitudes fijas); arquitectura interna del modelo base no detallada en la información disponible |
| Parametros totales | 66.626.307 |
| Parametros activos | No aplica (no es MoE) |
| Longitud de contexto | No aplica; límite de 512 ids de texto por llamada de síntesis (aprox. 490 caracteres) |
| Tipos de cuantizacion | No disponible (el repo distribuye GGUF; no se detallan variantes de cuantización) |
| Idiomas soportados | en, ko, es, pt, fr |
| Licencia | OpenRAIL-M (heredada del modelo base) |
| Formato de pesos | GGUF (supertonic-2.gguf) + voces en JSON (voice_styles/*.json) |

## Arquitectura y entrenamiento

La información disponible no detalla la arquitectura interna del modelo base Supertonic 2 (tipo de transformer, capas, atención, etc.). Lo que sí se documenta es el proceso de exportación: loom-exporter traza los grafos del modelo a varios anchos de texto, ya que la longitud de texto es fija en lugar de dinámica por dos motivos independientes: un único símbolo de longitud dinámica por grafo y un paso de ventaneo por posición relativa que no puede trazarse dinámicamente. El driver selecciona el grafo más pequeño que se ajusta al texto de entrada, de modo que los textos cortos no pagan el coste del límite superior.

El modelo codifica el texto directamente, sin fonemizador externo, lo que constituye su innovación técnica principal frente a pipelines TTS clásicos. No se dispone de información sobre el número de tokens de entrenamiento, la composición del dataset ni si se aplicaron técnicas de RLHF o DPO. La exportación conserva los pesos sin modificar y añade diez estilos de voz precalculados copiados del checkpoint original.

## Capacidades

- Síntesis de voz texto-a-audio en cinco idiomas: inglés, coreano, español, portugués y francés.
- Codificación de texto interna sin fonemizador externo.
- Selección entre diez voces precalculadas (F1-F5, M1-M5) mediante pares de embeddings `style_ttl` y `style_dp`.
- Voz por defecto (F1) embebida en el GGUF, usable sin pasar estilos.
- Streaming por frases: el stream emite una frase por llamada a `infer` (con `stream.exact` en False, las uniones difieren de una llamada única sobre todo el texto).
- Control de semilla (`seed`) para reproducibilidad de la generación.
- Inferencia local sin dependencias de runtime en el paquete loom-py.
- No soporta clonación de voz desde audio propio: la exportación no incluye los dos codificadores de estilo, por lo que derivar un estilo nuevo requiere el checkpoint upstream.

## Casos de uso

- Narración de artículos y boletines en local: el modelo sintetiza párrafos cortos (hasta ~490 caracteres por llamada) sin servidor externo, adecuado para generar audio bajo demanda en aplicaciones de lectura.
- Asistentes de voz embebidos en dispositivos: al ser on-device y sin fonemizador, puede integrarse en aplicaciones de escritorio o móvil que necesiten respuestas habladas sin enviar texto a la nube.
- Generación de audiolibros por fragmentos: dividiendo el texto por frases o párrafos y usando el modo streaming, se puede producir audio incremental con una voz consistente seleccionando un estilo fijo.
- Localización de contenido a cinco idiomas: el soporte de en, ko, es, pt y fr permite generar pistas de voz para vídeos o tutoriales en esos mercados con la misma infraestructura.
- Pruebas de accesibilidad en CI: al ser determinista con `seed` fija y sin dependencias de runtime, se puede incluir en pipelines de integración para verificar que las locuciones generadas no cambian entre versiones.
- Prototipado de interfaces conversacionales: la API de alto nivel (`text2speech.infer`) y la posibilidad de pasar argumentos directamente al driver permiten iterar rápido sobre parámetros de voz sin montar un stack TTS completo.
- Generación de avisos y notificaciones habladas: frases cortas por debajo del límite de 512 ids encajan bien en el caso de alertas puntuales con latencia baja y sin coste de servidor.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la información disponible.

## Requisitos de hardware

- VRAM estimada: no disponible en la información proporcionada. Con 66,6 millones de parámetros, el peso en precisión completa ronda los 130-270 MB según el tipo de dato, pero no se confirma el formato de cuantización del GGUF distribuido.
- GPU recomendadas: no disponibles en la información proporcionada; el modelo está diseñado para inferencia on-device, por lo que se espera que funcione en CPU y GPUs de gama consumer, aunque no se detallan modelos concretos.
- Cabe en GPU consumer: probable por el tamaño del modelo, pero no confirmado en la documentación.
- Opciones de despliegue: loom-py (`loom-py-rt` en PyPI) con el motor loom.cpp; no se mencionan vLLM, llama.cpp, Ollama ni TGI para este formato.
- Latencia y throughput: no disponibles.

## Comparativa con modelos similares

No disponible. La información proporcionada no incluye datos de rendimiento ni comparaciones con otros modelos TTS que permitan una tabla rigurosa.

## Limitaciones y advertencias

- Límite de 512 ids de texto por llamada de síntesis (aproximadamente 490 caracteres contando el envoltorio `<lang>...</lang>` y el punto final insertado). Los textos más largos deben dividirse por el llamador; la exportación no lo hace automáticamente.
- Una sola voz embebida (F1). Para usar otra hay que pasar ambos embeddings (`style_ttl` y `style_dp`) juntos; pasar solo uno no es válido.
- No permite clonación de voz desde audio propio: faltan los codificadores de estilo en esta exportación.
- El `sample_rate` debe conocerse por documentación y pasarse explícitamente; una tasa incorrecta no provoca error, sino reproducción a velocidad equivocada.
- El streaming no es exacto (`stream.exact` es False): las uniones entre frases difieren de una síntesis única sobre todo el texto.
- Licencia OpenRAIL-M: impone restricciones de uso (incluidas cláusulas de uso aceptable) que deben revisarse antes de un despliegue comercial.
- No se dispone de información sobre sesgos, riesgo de alucinación en la prosodia o comportamiento en dominios específicos; al ser un modelo TTS, el riesgo principal es de pronunciación incorrecta en textos fuera de dominio o con nombres propios.
- La información sobre cuantizaciones disponibles y requisitos de hardware es insuficiente para garantizar el rendimiento en producción.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/loom-ai-org/supertonic-2-loom
- Modelo base: https://huggingface.co/Supertone/supertonic-2
- Licencia del modelo base: https://huggingface.co/Supertone/supertonic-2/blob/main/LICENSE
- Repositorio loom.cpp: https://github.com/loom-ai-org/loom.cpp
- Repositorio loom-exporter: https://github.com/loom-ai-org/loom-exporter
- Repositorio loom-py: https://github.com/loom-ai-org/loom-py
