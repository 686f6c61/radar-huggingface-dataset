# DICPlay/RusMind-Znanie

## Resumen

RusMind-Znanie (Знание, "Conocimiento" en ruso) es un modelo de lenguaje de tipo mezcla de expertos (MoE) desarrollado por DICPlay, un proyecto ruso que publica una linea de modelos abiertos orientados al idioma y la cultura rusos. El modelo parte de `google/gemma-4-26B-A4B-it` y se distribuye como fine-tuning con pesos en formato GGUF, lo que lo hace directamente ejecutable en llama.cpp, LM Studio y Ollama. Cuenta con unos 25.230 millones de parametros totales y aproximadamente 4.000 millones de parametros activos por token, segun declara el autor en la model card.

El modelo se presenta como el buque insignia de la linea abierta RusMind y como el que responde en el servicio en la nube rusmind.ru. Su propuesta de valor es un equilibrio entre velocidad de inferencia (gracias a la activacion dispersa de la MoE) y amplitud de conocimiento, con enfasis explicito en historia y cultura de Rusia, legislacion, regiones y pueblos del pais, y valores familiares tradicionales. Responde en ruso e ingles.

Es relevante ahora porque el ecosistema de modelos abiertos en ruso esta creciendo con fuerza y porque el autor publica el modelo en un unico archivo Q4_K_M de 15,6 GB, pensado para equipos con 24 GB de memoria (VRAM o RAM). La licencia es propietaria (`rusmind-license`), lo que condiciona su uso comercial y requiere atencion antes de integrarlo en produccion.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Mezcla de expertos (MoE) derivada de google/gemma-4-26B-A4B-it |
| Parametros totales | 25.233.142.046 (~25,2 mil millones) |
| Parametros activos | ~4 mil millones por token (declarado por el autor) |
| Longitud de contexto | no disponible |
| Tipos de cuantizacion | Q4_K_M (unica version publicada en el repositorio) |
| Idiomas soportados | Ruso (ru), ingles (en) |
| Licencia | rusmind-license (propietaria, marcada como "other" en Hugging Face) |
| Formato de pesos | GGUF (libreria llama.cpp) |
| Tamano del repositorio | 16,8 GB (archivo Q4_K_M de 15,6 GB) |
| Version actual | 3.2 (publicada el 10.10.2026) |
| Descargas | 364 |

## Arquitectura y entrenamiento

La arquitectura es una mezcla de expertos heredada del modelo base `google/gemma-4-26B-A4B-it`: un transformer con capas MoE en las que solo una fraccion de los expertos se activa por token, de ahi los ~4.000 millones de parametros activos sobre un total de ~25.200 millones. Esta relacion de activacion (aproximadamente uno de cada seis parametros) es la que permite que un modelo de este tamano se ejecute con requisitos de computo propios de un modelo mucho mas pequeno, a costa de necesitar toda la memoria para almacenar los pesos.

No se dispone de informacion publica sobre el numero de tokens de entrenamiento, la composicion del dataset de fine-tuning, ni sobre si se aplicaron tecnicas de RLHF, DPO o similares. La model card unicamente indica que se trata de un fine-tuning del modelo base de Google y describe el enfasis tematico del ajuste (historia y cultura rusa, legislacion, regiones, pueblos, valores familiares). Tampoco se documentan innovaciones tecnicas propias como decodificacion especulativa o atencion lineal.

## Capacidades

- Generacion de texto conversacional en ruso e ingles, con soporte multi-turno.
- Conocimiento reforzado de historia y cultura de Rusia, legislacion rusa, geografia, regiones y pueblos del pais.
- Redaccion creativa, incluida poesia; el autor afirma que produce "los mejores poemas" entre los modelos abiertos de la familia RusMind.
- Respuesta a instrucciones y conversacion general (pipeline `text-generation`, etiqueta `conversational`).
- Ejecucion local sin conexion mediante llama.cpp, LM Studio y Ollama.
- Compatibilidad con endpoints (etiqueta `endpoints_compatible` en Hugging Face).
- Soporte de tool calling: no confirmado en la informacion disponible.
- Capacidades multimodales (vision, audio): no disponibles en esta version GGUF.
- Modo de razonamiento explicito (etiquetas think): no documentado para este modelo.

## Casos de uso

- Asistente conversacional en ruso para atencion al cliente: el modelo puede mantener dialogos multi-turno con registro formal y responder sobre procedimientos, normativa y servicios, aprovechando su ajuste en legislacion rusa. Requiere verificar la longitud de contexto real antes de desplegarlo con historiales largos.
- Consultas sobre historia, cultura y geografia de Rusia: encaja en aplicaciones educativas, guias turisticas o chatbots divulgativos donde el conocimiento tematico del ajuste aporta valor frente a un modelo generico.
- Generacion de contenido editorial y creativo en ruso: redaccion de articulos, textos divulgativos y poesia, con la ventaja de ejecutarse en local para evitar enviar material sensible a servicios externos.
- Despliegue en puesto de trabajo con 24 GB de memoria: un portatil o estacion de trabajo con GPU de 24 GB (por ejemplo, RTX 4090) o con 24 GB de RAM puede ejecutar el Q4_K_M mediante llama.cpp u Ollama, sin depender de la nube.
- Prototipado rapido de aplicaciones en ruso: al ser un unico archivo GGUF, permite integrar el modelo en demos y pruebas de concepto con `llama-cli` en minutos, sin pipeline de conversion.
- Traduccion y adaptacion ru-en en entornos controlados: el modelo declara ambos idiomas, por lo que puede usarse para borradores de traduccion o para reformular contenido entre ambos, siempre con revision humana.
- Base para experimentacion con fine-tuning sobre MoE: al derivar de Gemma 4 26B-A4B, sirve como punto de partida para ajustes adicionales en dominio ruso, aunque la licencia condiciona la redistribucion.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible para RusMind-Znanie. La model card menciona puntuaciones MERA v2 para otros modelos de la familia (Sokol 4.7 con 0,279 y Vspyshka 4.7 con 0,191), pero no para este modelo. No se deben extrapolar esos valores.

## Requisitos de hardware

- VRAM/RAM estimada: el autor recomienda 24 GB de memoria (VRAM o RAM) para el archivo Q4_K_M de 15,6 GB, dejando margen para el contexto y el runtime.
- GPU recomendadas: RTX 4090 (24 GB) o RTX 3090 (24 GB) para carga completa en VRAM; A100 40/80 GB y H100 para despliegues con contexto amplio o mayor concurrencia.
- GPU de consumo: si cabe en tarjetas de 24 GB; en tarjetas de 16 GB o menos habria que recurrir a offloading parcial a RAM o a cuantizaciones mas agresivas, que no estan publicadas.
- Opciones de despliegue: llama.cpp (`llama-cli -m v3.2/RusMind-Znanie-3.2-Q4_K_M.gguf -cnv`), LM Studio, Ollama y cualquier runtime compatible con GGUF. vLLM y TGI no estan confirmados para este formato.
- Latencia y throughput: no disponibles. Al activar solo ~4.000 millones de parametros por token, la velocidad de generacion deberia aproximarse a la de un modelo denso de ese tamano, pero no hay mediciones publicadas.

## Comparativa con modelos similares

| Modelo | Parametros | Activos | Contexto | Licencia | Formato | Notas |
|---|---|---|---|---|---|---|
| RusMind-Znanie | ~25,2 mil millones | ~4 mil millones | no disponible | rusmind-license (propietaria) | GGUF Q4_K_M | Fine-tuning de Gemma 4 26B-A4B-it, enfocado a ruso |
| google/gemma-4-26B-A4B-it | ~26 mil millones | ~4 mil millones | no disponible | Gemma (terminos de Google) | safetensors y GGUF | Modelo base; cobertura multilingue mas amplia |
| RusMind-Sokol 4.7 | 8,9 mil millones | denso | no disponible | rusmind-license | safetensors y GGUF | Hermano menor con modo de razonamiento; 0,279 en MERA v2 |
| RusMind-Vspyshka 4.7 | 7,5 mil millones | denso | no disponible | rusmind-license | safetensors y GGUF | Orientado a dispositivo; 0,191 en MERA v2 |

La comparacion con el modelo base es la mas directa: Znanie hereda la arquitectura MoE de Gemma 4 26B-A4B, pero sustituye el ajuste generalista por uno centrado en el dominio ruso. Frente a sus hermanos de familia, Znanie ofrece mas conocimiento a cambio de mayores requisitos de memoria.

## Limitaciones y advertencias

- Licencia propietaria `rusmind-license`: es imprescindible revisar el archivo LICENSE antes de cualquier uso comercial; el autor remite a contacto por Telegram o MAX para licencias de organizacion.
- Sesgo tematico deliberado hacia historia, cultura, legislacion y valores de Rusia, lo que puede reducir la neutralidad en temas politicos, historicos o sociales.
- Riesgo de alucinacion inherente a los modelos de lenguaje, agravado en un fine-tuning tematico donde el modelo puede completar datos normativos o historicos con informacion incorrecta; no debe usarse como fuente legal sin verificacion.
- Cobertura linguistica limitada a ruso e ingles; el rendimiento en castellano no esta documentado.
- Solo se publica una cuantizacion Q4_K_M, lo que limita el ajuste fino entre calidad y memoria; no hay versiones de mayor o menor precision.
- Longitud de contexto no documentada: no se debe asumir la del modelo base sin verificacion empirica.
- El repositorio tiene 364 descargas y 0 likes, con lo que la validacion por parte de la comunidad es todavia escasa.
- Falta de benchmarks publicados para este modelo concreto; las cifras MERA citadas en la model card corresponden a otros modelos de la familia.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/DICPlay/RusMind-Znanie
- Servicio en la nube: https://rusmind.ru
- Modelo base: https://huggingface.co/google/gemma-4-26B-A4B-it
- RusMind-Sokol 4.7: https://huggingface.co/DICPlay/RusMind-Sokol-4.7
- RusMind-Vspyshka 4.7: https://huggingface.co/DICPlay/RusMind-Vspyshka-4.7
- RusMind-Momentum: https://huggingface.co/DICPlay/RusMind-Momentum
- RusMind-Malysh 4.7: https://huggingface.co/DICPlay/RusMind-Malysh-4.7
- RusMind-Zernyshko 2.0.1: https://huggingface.co/DICPlay/RusMind-Zernyshko-2.0.1
- Leaderboard MERA v2: https://mera.a-ai.ru/ru/text/leaderboard
- Contacto del autor (Telegram): https://t.me/DanKirillin
- Contacto del autor (MAX): https://max.ru/u/f9LHodD0cOIENg5eShucR-RyhC02ijx-XXjPGcPbjBRy6_KKvmdKIu9tdQU
