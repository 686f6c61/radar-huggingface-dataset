# desert-ant-labs/emo

## Resumen

Emo es un modelo de clasificación de texto desarrollado por Desert Ant Labs que sugiere emojis a partir de texto corto en 22 idiomas. El modelo está diseñado para ejecutarse en dispositivo (on-device), con un peso total de aproximadamente 11 MB entre pesos y tokenizador, lo que lo hace apto para iOS, macOS, tvOS, visionOS, Android, Linux, Windows, navegador y Node. Su caso de uso principal es la autocompletación de emojis en listas de tareas, entradas de calendario, notas y borradores de mensajes.

Técnicamente, Emo es un clasificador que asigna una probabilidad a cada uno de los 812 emojis de su vocabulario y devuelve las mejores sugerencias con su nivel de confianza. Se distribuye en formato Ant Kernels (int8) de 10,3 MB, que el SDK de Swift compila a Core ML y que las plataformas Android, Linux, Windows y Node ejecutan directamente sobre el runtime de Ant Kernels. La librería declarada es `litert`.

El modelo es relevante por su enfoque de despliegue extremadamente ligero y multilingüe (incluye CJK, árabe, tailandés e hindi), con una licencia source-available que es gratuita para la mayoría de aplicaciones pero exige licencia comercial a escala. La versión de pesos publicada es v0.8.0.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | No disponible (clasificador de texto; runtime Ant Kernels / Core ML) |
| Parametros totales | No disponible (pesos int8 de 10,3 MB) |
| Parametros activos | No aplica (no es MoE) |
| Longitud de contexto | No disponible |
| Tipos de cuantizacion | int8 (formato Ant Kernels) |
| Idiomas soportados | 22: ar, cs, da, de, en, es, fr, hi, id, it, ja, ko, nl, pl, pt, ru, sv, th, tr, uk, vi, zh |
| Licencia | desert-ant-labs-source-available (gratuita para la mayoria de apps; licencia comercial a escala) |
| Formato de pesos | Ant Kernels (`ant/emo.antk`, int8); tokenizador Unigram (`emo_tokenizer.bin`); metadatos JSON (`emo_meta.json`) |

## Arquitectura y entrenamiento

La información disponible no detalla la arquitectura interna del modelo más allá de que se trata de un clasificador de texto que produce una distribución de probabilidad sobre 812 emojis. El runtime declarado es `litert` en Hugging Face, y el SDK compila el archivo `ant/emo.antk` a un modelo Core ML en plataformas Apple, mientras que en Android, Linux, Windows y Node se ejecuta directamente sobre Ant Kernels. El tokenizador es de tipo Unigram con un tamaño de 0,75 MB.

No se han publicado en la información disponible datos sobre el número de tokens de entrenamiento, la composición del dataset, ni si se emplearon técnicas de ajuste como RLHF o DPO. Tampoco se documentan innovaciones técnicas específicas más allá del formato de pesos int8 y el pipeline de compilación a Core ML. El modelo está afinado para texto corto que expresa una intención, como "Pay my bills" o "Dentist appointment".

## Capacidades

- Clasificación de texto y sugerencia de emojis: asigna una probabilidad a cada uno de los 812 emojis del vocabulario y devuelve las mejores sugerencias con su confianza.
- Soporte multilingüe en 22 idiomas, incluidos CJK (chino simplificado y tradicional, japonés, coreano), árabe, tailandés, hindi, vietnamita y ucraniano.
- Ejecución on-device en iOS, macOS, tvOS, visionOS, Android, Linux, Windows, navegador (WebAssembly) y Node (builds nativos para linux-x64, linux-arm64 y darwin-arm64).
- Soporte de tono de piel en las sugerencias mediante el parámetro `skinTone`.
- Control del número de sugerencias devueltas mediante el parámetro `limit`.
- Descarga y caché de pesos desde Hugging Face gestionada por el SDK, con opción de precarga y de uso offline desde un directorio local.
- No se documenta soporte de tool calling, agentes, razonamiento multi-paso, visión, audio ni modo de pensamiento.

## Casos de uso

- Autocompletado de emojis en listas de tareas: al escribir "Pay my bills", el modelo devuelve 💰 como sugerencia principal; encaja en apps de productividad por su tamaño de 11 MB y su ejecución on-device sin llamadas de red.
- Sugerencia de emojis en entradas de calendario: para "Dentist appointment" sugiere 🦷, útil en apps de calendario que quieren enriquecer eventos con iconografía sin salir del dispositivo.
- Borradores de mensajes en apps de mensajería: el modelo propone emojis para frases cortas como "go for a run" (🏃) y admite tono de piel, integrándose en el flujo de composición de mensajes.
- Localización multilingüe de interfaces: al soportar 22 idiomas, una misma app puede ofrecer sugerencias de emojis coherentes en mercados como Japón ("犬の散歩" → 🐕), Tailandia ("จองโรงแรม" → 🏨) o Francia ("réserver un vol pour Tokyo" → ✈️) sin modelos separados por idioma.
- Aplicaciones de notas con modo offline: el SDK permite descargar los pesos durante el onboarding y ejecutar la inferencia sin conexión desde un directorio local, adecuado para apps que deben funcionar sin red.
- Despliegue web y servidor: la build de navegador corre sobre WebAssembly y la build `/native` de Node permite usar el modelo en servicios backend para enriquecer texto con emojis en pipelines de procesamiento.
- Clasificación ligera de intenciones en formularios: al estar afinado para texto corto que expresa una intención, puede usarse para etiquetar rápidamente entradas de usuario con un emoji representativo en encuestas o formularios.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la información disponible.

## Requisitos de hardware

- VRAM estimada: no aplica en el sentido habitual; los pesos ocupan 10,3 MB en int8 y el tokenizador 0,75 MB, con un total de descarga de aproximadamente 11 MB.
- GPU recomendadas: no se requieren GPU dedicadas; el modelo está pensado para ejecución on-device en CPU y, en Apple, compilado a Core ML.
- Cabe en cualquier dispositivo consumer: móviles iOS y Android, ordenadores de sobremesa, navegadores y entornos Node.
- Opciones de despliegue: SDK de Swift (Core ML en Apple), SDK de Kotlin (Android), paquete npm `@desert-ant-labs/emo` para navegador (WebAssembly) y subruta `/native` para Node (linux-x64, linux-arm64, darwin-arm64). No se documentan integraciones con vLLM, llama.cpp, Ollama ni TGI.
- Latencia y throughput: no disponibles en la información proporcionada.

## Comparativa con modelos similares

No se dispone en la información proporcionada de modelos comparables de la misma categoría (sugerencia de emojis on-device y multilingüe) con datos verificables de parámetros, contexto, rendimiento o licencia. Por tanto, la comparativa se considera no disponible.

## Limitaciones y advertencias

- El modelo está afinado para texto corto que expresa una intención; con textos más largos las sugerencias se vuelven más ruidosas.
- Los significados de los emojis son imprecisos y es habitual encontrar casi empates entre las sugerencias principales.
- La calidad varía según el idioma: el propio autor advierte que el modelo es algo más débil en los idiomas de menores recursos del conjunto.
- La licencia es source-available (desert-ant-labs-source-available): es gratuita para la mayoría de aplicaciones, pero se requiere una licencia comercial a escala. Los términos completos están en el enlace de licencia y el contacto es licensing@desertant.com.
- Existen avisos de terceros para los pesos en `THIRD_PARTY_NOTICES.md`, que conviene revisar antes de uso comercial.
- No se documentan sesgos específicos, riesgos de alucinación en el sentido de generación de texto (el modelo clasifica, no genera), ni límites de contexto numéricos.
- El modelo no es un generador de texto ni un asistente conversacional; su salida se limita a etiquetas de emoji con probabilidad.

## Enlaces

- Hugging Face: https://huggingface.co/desert-ant-labs/emo
- Pesos v0.8.0: https://huggingface.co/desert-ant-labs/emo/tree/v0.8.0
- Demo: https://desertant.com/models/emo/
- Repositorio del SDK: https://github.com/Desert-Ant-Labs/desert-ant-core
- Licencia: https://license.desertant.com/
- Avisos de terceros: https://huggingface.co/desert-ant-labs/emo/blob/main/THIRD_PARTY_NOTICES.md
- Sitio del autor: https://desertant.com
