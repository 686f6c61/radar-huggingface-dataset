# desert-ant-labs/emo

## Resumen

Emo es un modelo de clasificación de texto especializado en sugerir emojis a partir de texto corto, desarrollado por Desert Ant Labs. Su propósito es convertir una frase breve que expresa una intención —una tarea pendiente, una entrada de calendario, una nota o un borrador de mensaje— en el emoji que mejor la representa, devolviendo una distribución de probabilidad sobre un vocabulario de 812 emojis. La inferencia se ejecuta en el dispositivo (on-device), sin necesidad de conexión a red una vez descargados los pesos.

El modelo está pensado para integrarse en aplicaciones móviles y de escritorio mediante los SDK nativos de Desert Ant Labs (Swift, Kotlin y JavaScript), con soporte para iOS, macOS, tvOS, visionOS, Android, Linux, Windows, navegador y Node. El paquete completo de pesos y tokenizador ocupa en torno a 11 MB, lo que permite distribuirlo dentro de una app o descargarlo durante el onboarding.

Su relevancia actual radica en combinar cobertura multilingüe de 22 idiomas (incluyendo chino, japonés, coreano, árabe, tailandés e hindi) con latencias inferiores al milisegundo en hardware Apple y de un dígito milisegundo en dispositivos Android de gama media. Todos los detalles técnicos de arquitectura interna, número de parámetros y datos de entrenamiento no se detallan en la información proporcionada.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | No disponible |
| Parametros totales | No disponible |
| Parametros activos | No aplica (no es un modelo MoE) |
| Longitud de contexto | No disponible |
| Tipos de cuantizacion | int8 (formato Ant Kernels); el SDK de Swift genera el modelo Core ML a partir de este archivo |
| Idiomas soportados | 22: ar, cs, da, de, en, es, fr, hi, id, it, ja, ko, nl, pl, pt, ru, sv, th, tr, uk, vi, zh |
| Licencia | Desert Ant Labs Source-Available License |
| Formato de pesos | Ant Kernels (int8, `.antk`); tokenizador Unigram (`.bin`); metadatos JSON (`emo_meta.json`) |

## Arquitectura y entrenamiento

La información publicada no especifica la arquitectura interna del modelo: no se indica si se trata de un transformer, un modelo hibrido o una red más ligera, ni el número de parámetros o capas. Tampoco se documentan el número de tokens de entrenamiento, la composición del conjunto de datos ni el uso de técnicas como RLHF o DPO.

Lo que sí se detalla es el pipeline de inferencia y distribución: los pesos se publican en formato Ant Kernels int8 (`ant/emo.antk`, 10,3 MB) y el SDK los convierte en el momento de carga en un modelo Core ML para plataformas Apple; en Android, Linux, Windows y Node nativo se ejecutan directamente sobre Ant Kernels. El tokenizador es de tipo Unigram con un vocabulario empaquetado de 0,75 MB, y `emo_meta.json` contiene las 812 etiquetas de emoji y la configuración del runtime. La salida es una distribución de probabilidad sobre esas 812 clases.

## Capacidades

- Clasificación de texto multilingüe en 22 idiomas, con soporte explícito de escrituras no latinas (CJK, árabe, tailandés, hindi).
- Sugerencia de emojis con puntuación de confianza (`EmoSuggestion(emoji, confidence)`) y selección de un número configurable de candidatos (`limit`).
- Ajuste de tono de piel de emoji mediante el parámetro `skinTone` en Swift y Kotlin.
- Inferencia 100 % on-device, sin conexión a red tras la descarga inicial de los pesos.
- Ejecución en múltiples plataformas: iOS, macOS, tvOS, visionOS, Android, Linux, Windows, navegador (WebAssembly) y Node (builds nativos para linux-x64, linux-arm64 y darwin-arm64).
- Descarga y caché de pesos gestionadas por el SDK, con progreso de descarga y modo completamente offline desde un directorio local.
- Capacidad de búsqueda de emoji por escáner de intención (el modelo sugiere el emoji, no requiere selección manual).

## Casos de uso

- **Gestores de tareas y to-dos**: al escribir «Cita con el dentista», el modelo devuelve un emoji dental con alta confianza; es adecuado porque la entrada típica de una tarea es una frase corta que expresa una intención, que es el dominio de entrenamiento declarado.
- **Entradas de calendario**: al crear un evento como «Vuelo a Tokio», el modelo devuelve ✈️; permite añadir iconografía automática a los eventos sin que el usuario intervenga, con latencia de 0,46 a 0,71 ms en iPhone, lo que hace que la respuesta sea imperceptible en la interfaz.
- **Borradores de mensajes y clientes de correo**: sugerir un emoji en la barra de composición a partir del texto del mensaje; es adecuado porque el modelo está entrenado para borradores de mensaje y su coste de cómputo en CPU Android es de 6,7 a 7,2 ms, compatible con la actualización en tiempo real del texto.
- **Notas rápidas y aplicaciones de productividad**: clasificar notas por su tema principal y añadir un emoji identificador; el modelo devuelve la distribución sobre 812 clases, por lo que se puede usar no solo el top-1 sino el top-k para desambiguar.
- **Apps para dispositivos de bajo consumo o embebidos**: gracias a un paquete de 11 MB y latencia de 1,53 ms en una placa Linux con Qualcomm QCS8275 (Arduino VENTUNO Q), el modelo es adecuado para dispositivos de gama baja sin GPU dedicada.
- **Aplicaciones web y editores en el navegador**: mediante el build WebAssembly del SDK, el modelo puede ejecutarse en el cliente para sugerir emojis en formularios y editores sin enviar el texto a servidores, lo que también evita exponer contenido del usuario.
- **Mensajería en iOS y Android**: el SDK de Swift y el de Kotlin exponen `suggestions(for:)` como función asíncrona, lo que facilita integrarlo en un compositor y recomendar emojis a medida que el usuario escribe, con opción de limitar a un único candidato.
- **Acciones de automatización con emoji con tono de piel**: usar `skinTone` para escoler un emoji coherente con el perfil del usuario en notificaciones o estados, algo que ninguna API genérica de clasificación resuelve de fábrica.

## Benchmarks y rendimiento

La información proporcionada no incluye resultados de benchmarks estandarizados (MMLU, HumanEval, GSM8K u otros). El autor publica únicamente medidas de latencia de inferencia por plataforma:

| Dispositivo | Entrada | Tiempo |
|---|---|---:|
| iPhone 18 Pro | Frase de tres palabras | 0,71 ms |
| iPhone 17 Pro | Frase de tres palabras | 0,46 ms |
| Nothing Phone (4a) Pro, Snapdragon 7 Gen 4 | Texto de muestra | 6,71 ms |
| Nothing Phone (3a), Snapdragon 7s Gen 3 | Texto de muestra | 7,17 ms |
| Arduino VENTUNO Q, Qualcomm QCS8275, Linux | Frase de tres palabras | 1,53 ms |

Mediciones realizadas con Desert Ant SDK 7.0.3 con el modelo ya cargado: mediana de 5 llamadas tras una vuelta de calentamiento en Core ML (heredada sin cambios del SDK 7.0.1), mediana de 3 rondas en Android y mediana de 15 llamadas en la placa Linux.

## Requisitos de hardware

- VRAM estimada para inferencia: no se especifica; los pesos en formato int8 ocupan 10,3 MB, por lo que el modelo cabe en memoria principal de dispositivos móviles sin depender de GPU dedicada.
- GPU recomendadas: no aplica un modelo de GPU; el runtime usa Core ML en plataformas Apple y Ant Kernels sobre CPU en Android, Linux y Windows.
- Inclusión en GPU de consumo: no procede; el modelo está diseñado para inferencia en el propio dispositivo, no para despliegue en GPU de centros de datos.
- Opciones de despliegue: SDK de Desert Ant Labs para Swift (plataformas Apple), Kotlin (Android), JavaScript en navegador (WebAssembly) y Node (`@desert-ant-labs/emo/native`, builds nativos para linux-x64, linux-arm64 y darwin-arm64).
- Latencia: 0,46 a 0,71 ms en iPhone; 6,71 a 7,17 ms en Android con Snapdragon 7 Gen 4 y 7s Gen 3; 1,53 ms en placa Linux con Qualcomm QCS8275.
- Throughput: no disponible.

## Comparativa con modelos similares

No se dispone de datos de modelos comparables en la información proporcionada: no se publican resultados de benchmarks frente a alternativas de clasificación de texto o de sugerencia de emojis, ni parámetros o contextos de otros modelos de la misma categoría.

## Limitaciones y advertencias

- El modelo está ajustado para texto corto que enuncia una intención; con textos largos las sugerencias se vuelven más ruidosas, según la propia model card.
- Los significados de los emojis son imprecisos: es esperable que las dos o tres primeras sugerencias estén cerca en probabilidad, por lo que no se debe usar solo el top-1 en aplicaciones sensibles al contexto.
- La calidad varía por idioma; el autor reconoce un rendimiento algo peor en los idiomas de menos recursos del conjunto.
- La licencia es Source-Available de Desert Ant Labs: es gratuita para la mayoría de aplicaciones, pero requiere una licencia comercial a escala. Las condiciones completas están en https://license.desertant.com/ y las consultas de licencia en licensing@desertant.com.
- No hay información sobre sesgos conocidos ni sobre riesgo de alucinación más allá de las limitaciones declaradas.
- La arquitectura y los datos de entrenamiento no son públicos, lo que dificulta auditar el comportamiento del modelo o reproducir su entrenamiento.
- El SDK de Kotlin requiere cerrar la instancia (`use { }` o `close()`) porque mantiene recursos nativos; la gestión incorrecta puede provocar fugas de memoria.
- Aviso de terceros para los pesos: el archivo `THIRD_PARTY_NOTICES.md` está enlazado en la model card y debe revisarse antes de redistribuir los pesos.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/desert-ant-labs/emo
- Página del producto y demo: https://desertant.com/models/emo/
- Repositorio del SDK (desert-ant-core): https://github.com/Desert-Ant-Labs/desert-ant-core
- Requisitos Swift: https://github.com/Desert-Ant-Labs/desert-ant-core/blob/main/README.md#swift
- Requisitos Android: https://github.com/Desert-Ant-Labs/desert-ant-core/blob/main/README.md#android
- Requisitos JavaScript/TypeScript: https://github.com/Desert-Ant-Labs/desert-ant-core/blob/main/README.md#javascript-and-typescript
- Descargas y caché del modelo: https://github.com/Desert-Ant-Labs/desert-ant-core/blob/main/README.md#model-downloads-and-caching
- Licencia: https://license.desertant.com/
- Documentación fuente de la model card: https://github.com/Desert-Ant-Labs/desert-ant-core/blob/main/docs/models/emo.md
- Aviso de terceros: https://huggingface.co/desert-ant-labs/emo/blob/main/THIRD_PARTY_NOTICES.md
- Pesos de la versión v0.8.0: https://huggingface.co/desert-ant-labs/emo/tree/v0.8.0
- Contacto de licencias: licensing@desertant.com
