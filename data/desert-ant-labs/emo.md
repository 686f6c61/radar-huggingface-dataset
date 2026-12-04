# desert-ant-labs/emo

## Resumen

Emo es un modelo de clasificación de texto multilingüe desarrollado por Desert Ant Labs, diseñado específicamente para la sugerencia de emojis a partir de texto corto. A diferencia de los grandes modelos de lenguaje generativos, Emo es un clasificador compacto que asigna una probabilidad a cada uno de los 812 emojis de su vocabulario y devuelve las mejores sugerencias para una frase dada. Su propósito es funcionar íntegramente en el dispositivo ("on-device"), con un tamaño mínimo y una latencia inferior a 2 ms.

El modelo se distribuye en formatos LiteRT/TFLite (int8, 10,2 MB) y Core ML compilado (4,6 MB), junto con un tokenizador Unigram de 0,75 MB. Esto lo hace adecuado para aplicaciones móviles y de escritorio en iOS, macOS, tvOS, visionOS, Android, Linux, Windows, navegador y Node, sin necesidad de conexión a un servidor. Soporta 22 idiomas, incluyendo chino, japonés, coreano, árabe, tailandés e hindi.

La relevancia actual de Emo radica en su enfoque de eficiencia extrema: resuelve una tarea concreta (sugerencia de emojis en entradas de calendario, notas, borradores de mensajes) con un modelo de apenas megabytes y latencia despreciable, evitando el coste computacional y de privacidad de los LLM generativos. Su licencia source-available permite uso gratuito en la mayoría de aplicaciones, con licencia comercial requerida a escala.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | No disponible (clasificador de texto compilado a LiteRT/TFLite y Core ML) |
| Parametros totales | No disponible |
| Parametros activos | No aplica (no es MoE) |
| Longitud de contexto | No disponible |
| Tipos de cuantizacion | int8 (formato TFLite); Core ML compilado |
| Idiomas soportados | 22: ar, cs, da, de, en, es, fr, hi, id, it, ja, ko, nl, pl, pt, ru, sv, th, tr, uk, vi, zh |
| Licencia | Desert Ant Labs Source-Available License |
| Formato de pesos | TFLite (int8), Core ML compilado, tokenizador Unigram binario, JSON de metadatos |

## Arquitectura y entrenamiento

No se dispone de información detallada sobre la arquitectura interna del modelo en la documentación proporcionada. Se trata de un clasificador de texto que produce una distribución de probabilidad sobre un vocabulario de 812 emojis. El modelo se distribuye compilado para dos runtimes: LiteRT/TFLite en cuantización int8 (10,2 MB) y Core ML (4,6 MB), lo que sugiere una red neuronal compacta optimizada para inferencia en dispositivo. El tokenizador es de tipo Unigram y se entrega como archivo binario separado (0,75 MB).

No se han publicado detalles sobre el volumen de datos de entrenamiento, la composición del dataset, ni si se emplearon técnicas de ajuste como RLHF o DPO. La model card indica que el modelo está "tuned for to-dos, calendar entries, notes, and message drafts", lo que sugiere un entrenamiento orientado a texto corto con intención explícita. No se mencionan innovaciones técnicas específicas más allá de la compilación para Core ML y LiteRT y la latencia inferior a 2 ms en dispositivo.

## Capacidades

- Clasificación de texto multilingüe para sugerencia de emojis: asigna probabilidad a 812 emojis y devuelve las mejores sugerencias.
- Soporte de 22 idiomas, incluyendo CJK (chino simplificado y tradicional, japonés, coreano), árabe, tailandés, hindi, vietnamita y ucraniano.
- Funcionamiento on-device en iOS, macOS, tvOS, visionOS, Android, Linux, Windows, navegador y Node.
- Soporte de tono de piel de emoji (skin tone) en las sugerencias, con opción de límite de resultados.
- Integración mediante SDK en Swift, Kotlin y JavaScript/TypeScript, con descarga y caché automática de pesos.
- Inferencia en menos de 2 ms en dispositivo según la model card.
- No soporta tool calling, agentes, razonamiento multi-paso ni generación de texto; es exclusivamente un clasificador.

## Casos de uso

- Sugerencia de emojis en aplicaciones de notas y listas de tareas: al escribir "Pagar facturas", el modelo devuelve 💰 como sugerencia principal, integrándose en el flujo de edición sin latencia perceptible gracias a su inferencia inferior a 2 ms.
- Entradas de calendario: para "Cita con el dentista" sugiere 🦷, lo que permite etiquetar eventos visualmente de forma automática en apps de calendario móviles.
- Borradores de mensajes: en aplicaciones de mensajería, el modelo sugiere el emoji adecuado mientras el usuario escribe, mejorando la expresividad sin enviar datos a un servidor (privacidad on-device).
- Aplicaciones multilingües: al soportar 22 idiomas, una misma app puede ofrecer sugerencias de emojis coherentes para usuarios de habla árabe, tailandesa o hindi sin modelos separados por idioma.
- Procesamiento por lotes en Node o Linux: mediante el SDK de JavaScript con el submódulo `/native`, se pueden clasificar grandes volúmenes de textos cortos en servidor para etiquetado automático de contenido.
- Aplicaciones de accesibilidad: sugerir emojis a partir de texto dictado o escrito por usuarios con dificultades motoras, con bajo consumo de recursos y sin dependencia de red.
- Integración en navegador: el SDK de JavaScript para navegador permite sugerencias de emojis en aplicaciones web sin backend, descargando el modelo bajo demanda y cacheándolo.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la información disponible.

## Requisitos de hardware

- VRAM estimada: no aplica; el modelo está diseñado para inferencia en CPU/dispositivo, no en GPU. El tamaño de los pesos es de 10,2 MB (TFLite int8) o 4,6 MB (Core ML), por lo que cabe en cualquier dispositivo con unos pocos megabytes de memoria libre.
- GPU recomendadas: no aplica; el modelo no requiere GPU. Se ejecuta en CPU en dispositivos móviles, de escritorio y navegador.
- Cabe en cualquier dispositivo consumer: móviles, tablets, ordenadores de escritorio, navegadores y Node, dado su tamaño mínimo.
- Opciones de despliegue: SDK de Desert Ant Labs para Swift (Core ML), Kotlin (LiteRT) y JavaScript/TypeScript (LiteRT para navegador y binario nativo para Node en linux-x64, linux-arm64 y darwin-arm64).
- Latencia: inferior a 2 ms en dispositivo según la model card. Throughput no disponible.

## Comparativa con modelos similares

No disponible. No se han identificado en la información proporcionada modelos comparables de sugerencia de emojis on-device con las mismas características de tamaño, multilingüismo y latencia.

## Limitaciones y advertencias

- Está ajustado para texto corto que expresa una intención; con textos más largos las sugerencias son más ruidosas.
- Los significados de los emojis son imprecisos, por lo que es habitual encontrar casi-empates entre las primeras sugerencias.
- La calidad varía según el idioma; el modelo es algo más débil en los idiomas de bajos recursos del conjunto.
- La licencia es source-available (Desert Ant Labs Source-Available License): gratuita para la mayoría de aplicaciones, pero requiere licencia comercial a escala. Es necesario revisar los términos completos antes de uso en producción.
- No es un modelo generativo: no produce texto, no razona y no soporta tool calling ni agentes.
- Riesgo de alucinación no aplica en el sentido generativo, pero sí existe imprecisión en la clasificación (sugerencias incorrectas o poco intuitivas).
- Dependencia de los SDK propietarios de Desert Ant Labs para el despliegue en las plataformas soportadas.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/desert-ant-labs/emo
- Demo en Hugging Face Spaces: https://huggingface.co/spaces/desert-ant-labs/emo-demo
- Demo oficial: https://desertant.com/models/emo/
- Repositorio del SDK: https://github.com/Desert-Ant-Labs/desert-ant-core
- Licencia: https://license.desertant.com/
- Avisos de terceros: https://huggingface.co/desert-ant-labs/emo/blob/main/THIRD_PARTY_NOTICES.md
- Pesos v0.7.0: https://huggingface.co/desert-ant-labs/emo/tree/v0.7.0
