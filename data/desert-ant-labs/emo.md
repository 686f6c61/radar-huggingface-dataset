# desert-ant-labs/emo

## Resumen

Emo es un modelo de clasificación de texto multilingüe desarrollado por Desert Ant Labs que sugiere emojis a partir de una palabra o frase corta. A diferencia de los LLM generativos, no produce texto libre: asigna una probabilidad a cada uno de los 812 emojis de su vocabulario y devuelve las mejores candidatas, lo que lo convierte en una herramienta especializada y muy ligera para interfaces de escritura.

El modelo está diseñado para ejecutarse en el dispositivo (on-device) en iOS, macOS, tvOS, visionOS, Android, Linux, Windows, navegador y Node. Los pesos en formato Ant Kernels (int8) ocupan 10,3 MB y, junto con el tokenizador Unigram de 0,75 MB, el paquete completo ronda los 11 MB de descarga. Cubre 22 idiomas, incluidos CJK, árabe, tailandés e hindi.

Su relevancia actual radica en la latencia: en iPhone 17 Pro la inferencia tarda 0,46 ms y en un Arduino VENTUNO Q con Linux 1,53 ms, lo que permite ofrecer sugerencias de emoji en tiempo real mientras el usuario escribe, sin depender de la nube ni de un LLM.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | No disponible (modelo de clasificación de texto; el runtime Ant Kernels genera un modelo Core ML en Apple y ejecuta los kernels en el resto de plataformas) |
| Parametros totales | No disponible |
| Parametros activos | No aplica (no es MoE) |
| Longitud de contexto | No disponible; el autor indica que está ajustado a texto corto que expresa una intención |
| Tipos de cuantizacion | int8 (formato Ant Kernels) |
| Idiomas soportados | 22: ar, cs, da, de, en, es, fr, hi, id, it, ja, ko, nl, pl, pt, ru, sv, th, tr, uk, vi, zh (chino simplificado y tradicional) |
| Licencia | Desert Ant Labs Source-Available License (licencia comercial requerida a escala) |
| Formato de pesos | Ant Kernels (`ant/emo.antk`, int8), tokenizador Unigram (`emo_tokenizer.bin`) y metadatos JSON (`emo_meta.json`) |
| Tamano del repositorio | 0,1 GB |
| Vocabulario de salida | 812 emojis con probabilidad asociada |
| Libreria / runtime | desert-ant (SDK 7.0.3) |

## Arquitectura y entrenamiento

La información pública no detalla la arquitectura interna del modelo (tipo de red, número de capas, dimensión de embeddings ni tamaño de parámetros). Lo que sí se conoce es el formato de despliegue: los pesos se distribuyen como Ant Kernels en int8, un formato propio del runtime de Desert Ant Labs que en Apple se compila a Core ML y en Android, Linux, Windows y Node nativo se ejecuta directamente sobre los Ant Kernels. En navegador, el SDK de JavaScript ejecuta los kernels sobre WebAssembly.

El modelo funciona como un clasificador sobre un vocabulario cerrado de 812 emojis: recibe texto plano y devuelve, para cada emoji, una probabilidad, de la que se muestran las mejores sugerencias. El tokenizador es Unigram y se distribuye por separado en un fichero binario de 0,75 MB. No se han publicado datos sobre el número de tokens de entrenamiento, la composición del dataset, ni si se emplearon técnicas de ajuste como RLHF o DPO.

## Capacidades

- Clasificación de texto a emoji: asigna probabilidad a 812 emojis y devuelve las mejores sugerencias con su nivel de confianza.
- Multilingüe: 22 idiomas, incluidos chino simplificado y tradicional, japonés, coreano, árabe, hindi, tailandés y vietnamita.
- Inferencia on-device: sin conexión a la nube una vez descargados los pesos.
- Soporte de tono de piel: el SDK permite solicitar sugerencias con un tono de piel concreto (por ejemplo, `skinTone: .medium`).
- Límite configurable de sugerencias: la API acepta un parámetro `limit` para devolver solo la mejor candidata o varias.
- Descarga y caché gestionadas por el SDK: permite precargar los pesos durante el onboarding o empaquetarlos con la aplicación para uso offline.
- Plataformas soportadas: iOS, macOS, tvOS, visionOS, Android, Linux, Windows, navegador y Node (con builds nativos para linux-x64, linux-arm64 y darwin-arm64).
- No dispone de generación de texto, razonamiento multi-paso, tool calling ni capacidades de visión o audio.

## Casos de uso

- Sugerencia de emoji en teclados y campos de texto: el modelo se integra en el SDK de la app y, mientras el usuario escribe una frase corta como "Pagar la factura", devuelve el emoji más probable en menos de un milisegundo en iPhone, sin salir del dispositivo.
- Títulos de recordatorios y listas de tareas: en apps de productividad, al crear un ítem como "Dentist appointment" el modelo propone el emoji adecuado (diente) para la lista, aprovechando que está ajustado precisamente a to-dos y entradas de calendario.
- Entradas de calendario y notas: al añadir un evento como "réserver un vol pour Tokyo" se sugiere el avión; el modelo cubre 22 idiomas, por lo que funciona igual en usuarios que escriben en francés, japonés o tailandés.
- Borradores de mensajes en apps de mensajería: el SDK puede mostrar sugerencias contextuales junto al campo de redacción, con la opción de aplicar un tono de piel concreto para coherencia visual.
- Aplicaciones offline o con requisitos de privacidad: al ejecutarse íntegramente en el dispositivo y pesar unos 11 MB, encaja en apps que no pueden enviar el texto del usuario a servidores externos, como apps de salud o finanzas.
- Dispositivos embebidos y de bajo consumo: con 1,53 ms de inferencia en un Arduino VENTUNO Q con Linux, el modelo es viable en paneles de control, terminales de punto de venta o dispositivos IoT con pantalla.
- Extensiones de navegador y herramientas de escritorio: el build de JavaScript sobre WebAssembly permite ofrecer sugerencias de emoji en editores web o extensiones sin backend.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks estándar (MMLU, HumanEval, GSM8K, etc.) en la información disponible. El autor sí publica mediciones de latencia del SDK 7.0.3 con el modelo ya abierto:

| Dispositivo | Entrada | Tiempo |
|---|---|---|
| iPhone 18 Pro (Core ML) | Frase de tres palabras | 0,71 ms |
| iPhone 17 Pro (Core ML) | Frase de tres palabras | 0,46 ms |
| Nothing Phone (4a) Pro, Snapdragon 7 Gen 4 (Ant Kernels CPU) | Texto de muestra | 6,71 ms |
| Nothing Phone (3a), Snapdragon 7s Gen 3 (Ant Kernels CPU) | Texto de muestra | 7,17 ms |
| Arduino VENTUNO Q, Qualcomm QCS8275, Linux | Frase de tres palabras | 1,53 ms |

Las cifras de iPhone corresponden a la mediana de 5 llamadas tras un calentamiento y se arrastran sin cambios desde el SDK 7.0.1; las de Android, a la mediana de 3 rondas de benchmark; las del Arduino, a la mediana de 15 llamadas.

## Requisitos de hardware

- VRAM estimada: no aplica en el sentido habitual; el paquete completo de pesos y tokenizador ocupa unos 11 MB y el modelo está pensado para ejecutarse en CPU o en el acelerador neuronal del dispositivo.
- GPU recomendadas: no requiere GPU. En Apple se ejecuta vía Core ML (que puede usar Neural Engine o GPU según el sistema); en Android, Linux, Windows y Node nativo corre sobre los Ant Kernels en CPU.
- Cabe en cualquier dispositivo consumer: desde un iPhone o un Android de gama media (Snapdragon 7s Gen 3) hasta un Arduino VENTUNO Q con Linux.
- Opciones de despliegue: SDK de Desert Ant Labs 7.0.3 con paquetes para Swift (iOS, macOS, tvOS, visionOS), Kotlin (Android), JavaScript/TypeScript (navegador vía WebAssembly y Node nativo con builds para linux-x64, linux-arm64 y darwin-arm64). No se mencionan integraciones con vLLM, llama.cpp, Ollama ni TGI.
- Latencia y throughput: entre 0,46 ms y 0,71 ms en iPhone, 6,71-7,17 ms en Android de gama media y 1,53 ms en el Arduino VENTUNO Q, según la tabla del autor. No se publica throughput en peticiones por segundo.

## Comparativa con modelos similares

No se dispone de datos de modelos comparables en la información proporcionada. Emo es un clasificador cerrado de texto a emoji con runtime propio y despliegue on-device, una categoría para la que el autor no ofrece alternativas ni comparaciones públicas.

## Limitaciones y advertencias

- El modelo está ajustado a texto corto que expresa una intención; con textos largos las sugerencias se vuelven más ruidosas.
- Los significados de los emojis son imprecisos: es habitual que las mejores sugerencias queden casi empatadas en probabilidad.
- La calidad varía según el idioma; el autor reconoce que el modelo es algo más débil en los idiomas de menores recursos del conjunto.
- Licencia source-available: es gratuita para la mayoría de aplicaciones, pero se requiere una licencia comercial a escala. Los términos completos están en https://license.desertant.com/ y el contacto de licencias es licensing@desertant.com.
- El modelo no genera texto ni razona: solo clasifica entre 812 emojis, por lo que no sirve para tareas generativas.
- El SDK descarga los pesos de Hugging Face en el primer uso salvo que se empaqueten con la aplicación; conviene planificar la descarga o el empaquetado para entornos sin conectividad.
- No se han publicado detalles de arquitectura, datos de entrenamiento ni evaluaciones de sesgo, lo que limita la auditoría técnica del modelo.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/desert-ant-labs/emo
- Pesos v0.8.0: https://huggingface.co/desert-ant-labs/emo/tree/v0.8.0
- Demo: https://desertant.com/models/emo/
- Licencia: https://license.desertant.com/
- Repositorio del SDK: https://github.com/Desert-Ant-Labs/desert-ant-core
- Documentación de requisitos del SDK: https://github.com/Desert-Ant-Labs/desert-ant-core/blob/main/README.md
- Avisos de terceros de los pesos: `THIRD_PARTY_NOTICES.md` en el repositorio de Hugging Face
