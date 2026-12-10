# desert-ant-labs/emo

## Resumen

Emo es un modelo de clasificación de texto de dominio específico desarrollado por Desert Ant Labs que resuelve un problema acotado: sugerir el emoji más adecuado para un fragmento corto de texto. No es un modelo generativo ni un LLM, sino un clasificador multilingüe que asigna probabilidades a un vocabulario cerrado de 812 emojis. Su relevancia radica en que está diseñado para ejecutarse en el dispositivo (on-device), con un tamaño de pesos de 4,6 MB en Core ML y 10,2 MB en LiteRT/TFLite (int8), y una latencia inferior a 2 ms por inferencia.

El modelo cubre 22 idiomas, incluidos CJK, árabe, tailandés e hindi, y se distribuye en formatos optimizados para iOS, macOS, tvOS, visionOS, Android, Linux, Windows, navegador y Node. La versión actual de los pesos es v0.7.0. Se integra mediante SDKs propios en Swift, Kotlin y JavaScript/TypeScript, que descargan y cachean los pesos desde Hugging Face en el primer uso.

Su interés para desarrolladores es doble: por un lado, es un ejemplo de modelo de clasificación ultraligero pensado para producción móvil; por otro, su licencia source-available con exigencia de licencia comercial a escala obliga a revisar los términos antes de integrarlo en productos de gran volumen.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | no disponible (clasificador de texto; la model card no detalla la arquitectura interna) |
| Parametros totales | no disponible |
| Parametros activos | no aplica (no es MoE) |
| Longitud de contexto | no disponible (entrada de texto corto; la model card indica que funciona mejor con frases breves que expresan una intención) |
| Tipos de cuantizacion | int8 (fichero `emo.tflite`); Core ML compilado (`emo.mlmodelc`); versiones anteriores incluían `emo.safetensors` |
| Idiomas soportados | 22: ar, cs, da, de, en, es, fr, hi, id, it, ja, ko, nl, pl, pt, ru, sv, th, tr, uk, vi, zh (chino simplificado y tradicional) |
| Licencia | desert-ant-labs-source-available (gratuita para la mayoría de apps; requiere licencia comercial a escala) |
| Formato de pesos | LiteRT/TFLite (int8), Core ML compilado, tokenizador Unigram (`emo_tokenizer.bin`), metadatos JSON (`emo_meta.json`) |

## Arquitectura y entrenamiento

La model card no especifica la arquitectura interna del clasificador ni los detalles del entrenamiento: no se indica el número de parámetros, la composición del dataset, el número de tokens de entrenamiento ni si hubo ajuste fino con RLHF o DPO. Lo que sí se documenta es el pipeline de despliegue: el modelo se distribuye como un grafo TFLite cuantizado a int8 para plataformas no Apple y como un modelo Core ML compilado para el ecosistema Apple, acompañado de un tokenizador Unigram de 0,75 MB.

La innovación técnica destacable no está en la arquitectura sino en la ingeniería de despliegue: pesos de 4,6-10,2 MB, inferencia en menos de 2 ms en dispositivo y SDKs nativos que gestionan la descarga, el cacheo y la carga del modelo de forma transparente. La salida es una distribución de probabilidad sobre 812 emojis, lo que convierte el problema en una clasificación multietiqueta de vocabulario cerrado en lugar de una generación abierta.

## Capacidades

- Clasificación de texto a emoji: asigna una probabilidad a cada uno de los 812 emojis del vocabulario y devuelve las mejores sugerencias con su nivel de confianza.
- Multilingüe: 22 idiomas, incluidos chino simplificado y tradicional, japonés, coreano, árabe, tailandés, hindi y vietnamita.
- Soporte de tonos de piel: la API permite solicitar sugerencias con un tono de piel concreto (por ejemplo, `skinTone: .medium`).
- Límite configurable de sugerencias: se puede pedir la mejor sugerencia o las N mejores.
- Ejecución on-device: funciona sin conexión una vez descargados y cacheados los pesos.
- Multiplataforma: iOS, macOS, tvOS, visionOS, Android, Linux, Windows, navegador y Node.
- No soporta tool calling, function calling, agentes, razonamiento multi-paso, visión, audio ni modo thinking: es un clasificador, no un modelo generativo.

## Casos de uso

- Sugerencia de emoji en apps de notas y listas de tareas: al escribir "Pagar la factura de la luz", el modelo devuelve 💡 o 💰 con su confianza, y la app muestra la sugerencia junto al ítem. Es adecuado por su latencia inferior a 2 ms y su tamaño reducido.
- Entradas de calendario: al crear un evento como "Dentista a las 10:00", el modelo sugiere 🦷. La integración se hace llamando a `suggestions(for:)` en Swift o `suggestions("...")` en Kotlin justo después de que el usuario escriba el título.
- Borradores de mensajes: en apps de mensajería, el modelo puede proponer un emoji coherente con el texto antes de enviarlo, con la opción de aplicar un tono de piel concreto.
- Automatización de etiquetado en gestores de correo o CRM: clasificar asuntos cortos con un emoji para facilitar el triaje visual, aprovechando el soporte multilingüe para carteras internacionales.
- Aplicaciones de accesibilidad: sugerir emojis a usuarios con dificultades para navegar por el selector completo de 812 emojis, reduciendo la elección a las mejores opciones según el texto escrito.
- Procesamiento por lotes en servidor Node: la build `/native` permite clasificar grandes volúmenes de textos cortos (asuntos, títulos, etiquetas) en linux-x64, linux-arm64 y darwin-arm64 sin depender de GPUs.
- Funcionalidad offline en dispositivos de gama baja: al ejecutarse en int8 con TFLite y menos de 11 MB, encaja en apps Android o de escritorio con recursos limitados y sin conexión.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible. La model card únicamente declara una latencia inferior a 2 ms por inferencia en dispositivo y los tamaños de los ficheros de pesos (4,6 MB en Core ML, 10,2 MB en LiteRT int8), pero no ofrece métricas de precisión, recall ni comparaciones cuantitativas con otros modelos.

## Requisitos de hardware

- VRAM estimada para inferencia: no aplica en el sentido habitual; el modelo está pensado para CPU y aceleradores integrados. Los pesos ocupan 4,6 MB (Core ML) o 10,2 MB (TFLite int8), más 0,75 MB del tokenizador.
- GPU recomendadas: no requiere GPU. Se ejecuta en CPU en dispositivos móviles, de escritorio y en Node.
- ¿Cabe en GPU de consumo? Sí, con un consumo de memoria despreciable, pero no es su escenario de despliegue previsto.
- Opciones de despliegue: SDKs oficiales en Swift (Core ML), Kotlin (LiteRT) y JavaScript/TypeScript (LiteRT en navegador y build nativa para Node en linux-x64, linux-arm64 y darwin-arm64). No se documenta soporte para vLLM, llama.cpp, Ollama ni TGI, que no aplican a este tipo de modelo.
- Latencia y throughput: menos de 2 ms por inferencia en dispositivo según el autor; no se publica throughput agregado.

## Comparativa con modelos similares

No se dispone de información sobre modelos comparables en la documentación proporcionada. Emo ocupa un nicho muy específico (clasificación de texto a emoji on-device, multilingüe, con licencia source-available) y la model card no incluye comparaciones con alternativas. Los clasificadores de texto multilingües habituales (por ejemplo, variantes pequeñas de XLM-R o DistilBERT) no están orientados a este vocabulario cerrado de 812 emojis ni se distribuyen en Core ML y TFLite con estos tamaños, pero no se aportan datos que permitan una comparación rigurosa.

## Limitaciones y advertencias

- El modelo está ajustado para texto corto que expresa una intención; con textos largos las sugerencias son más ruidosas.
- Los significados de los emojis son imprecisos por naturaleza: es habitual encontrar casi empates entre las primeras sugerencias, por lo que conviene mostrar varias opciones en lugar de una sola.
- La calidad varía según el idioma; el autor reconoce un rendimiento algo inferior en los idiomas de menores recursos del conjunto.
- La licencia es source-available, no open source: es gratuita para la mayoría de apps, pero exige licencia comercial a escala. Hay que revisar los términos completos antes de usarla en producción.
- No es un modelo generativo: no puede redactar texto, razonar, ejecutar herramientas ni procesar imágenes o audio.
- Al ser un clasificador de vocabulario cerrado, no puede sugerir emojis fuera de los 812 incluidos.
- No se han publicado métricas de sesgo ni de precisión por idioma, lo que dificulta evaluar su comportamiento en dominios sensibles.
- La descarga de pesos desde Hugging Face en el primer uso implica una dependencia de red; el SDK permite precargar los pesos o empaquetarlos con la app para evitarla.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/desert-ant-labs/emo
- Pesos v0.7.0: https://huggingface.co/desert-ant-labs/emo/tree/v0.7.0
- Demo: https://desertant.com/models/emo/
- Repositorio del SDK: https://github.com/Desert-Ant-Labs/desert-ant-core
- Requisitos Swift: https://github.com/Desert-Ant-Labs/desert-ant-core/blob/main/README.md#swift
- Requisitos Android: https://github.com/Desert-Ant-Labs/desert-ant-core/blob/main/README.md#android
- Requisitos JavaScript/TypeScript: https://github.com/Desert-Ant-Labs/desert-ant-core/blob/main/README.md#javascript-and-typescript
- Descargas y cacheo del modelo: https://github.com/Desert-Ant-Labs/desert-ant-core/blob/main/README.md#model-downloads-and-caching
- Licencia: https://license.desertant.com/
- Avisos de terceros: https://huggingface.co/desert-ant-labs/emo/blob/main/THIRD_PARTY_NOTICES.md
- Contacto de licencias: licensing@desertant.com
