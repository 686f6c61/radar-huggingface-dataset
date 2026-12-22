# la-dev/selflink-mac

## Resumen
SelfLink for Mac es un instalador de escritorio (DMG de 3,3 GB) de SelfLink, una aplicación de diario personal con IA privada desarrollada por Reality Play. El repositorio `la-dev/selflink-mac` en Hugging Face no contiene pesos de un modelo entrenado por el autor, sino el paquete de distribución de la aplicación para macOS, que embebe un modelo de terceros: Gemma 4 E2B de Google bajo licencia Apache 2.0, ejecutado en local mediante llama.cpp (licencia MIT).

La relevancia del artefacto es de tipo práctico: muestra un caso de despliegue de inferencia 100 % local en Apple silicon (M1 o posterior, macOS 26 o posterior), sin envío de datos a servidores externos. La versión 1.5.0 añade una app nativa para Mac que unifica diario, calendario y «Reflections» en una sola ventana, entrada de voz transcrita en el idioma del usuario y soporte para ocho idiomas: inglés, hindi, español, francés, portugués, indonesio, japonés y vietnamita.

No hay información pública en la model card sobre arquitectura, número de parámetros del modelo embebido, longitud de contexto ni cuantización empleada, más allá de la referencia a Gemma 4 E2B. La licencia del repositorio es `selflink-terms` (etiquetada como `other`), con enlace a los términos de Reality Play.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | no disponible (la app embebe Gemma 4 E2B de Google, ejecutado con llama.cpp) |
| Parametros totales | no disponible |
| Parametros activos | no disponible |
| Longitud de contexto | no disponible |
| Tipos de cuantizacion | no disponible |
| Idiomas soportados | inglés, hindi, español, francés, portugués, indonesio, japonés y vietnamita |
| Licencia | selflink-terms (etiqueta `other`); el modelo embebido Gemma 4 E2B es Apache 2.0 y llama.cpp es MIT |
| Formato de pesos | no disponible (distribución como DMG de macOS; el modelo va incluido en el paquete) |

## Arquitectura y entrenamiento
La model card no describe arquitectura ni proceso de entrenamiento propios: el repositorio es un instalador de aplicación, no una release de pesos. El único dato técnico relevante es que la app integra Gemma 4 E2B de Google bajo Apache 2.0 y usa llama.cpp (MIT) como motor de inferencia local; las licencias completas aparecen en la app, en Ajustes, Open-Source Licenses.

El paquete ocupa aproximadamente 3,3 GB precisamente porque incluye el modelo, de modo que la aplicación funciona sin conexión. El instalador y la app están firmados con Developer ID y notarizados por Apple. No se especifican datos de entrenamiento, número de tokens, composición del dataset ni técnicas de alineación (RLHF/DPO) para el modelo embebido.

## Capacidades
- Diario personal con IA privada: procesamiento local de entradas de diario, sin salida de datos a la nube.
- «Self-Links», «Companion» y «Reflections»: funciones de la app que invocan el modelo Gemma 4 E2B embebido.
- Entrada de voz: dictado que la app transcribe y escribe en el idioma del usuario.
- Multilingüe en ocho idiomas: inglés, hindi, español, francés, portugués, indonesio, japonés y vietnamita.
- Vista unificada de diario, calendario y Reflections en una sola ventana en la app de Mac.
- Funcionamiento offline: el modelo va incluido en el DMG, por lo que no se requiere conexión.
- No se documentan en la información disponible capacidades de tool calling, razonamiento multi-paso, visión o audio más allá de la transcripción de voz.

## Casos de uso
- Diario personal con privacidad local: un usuario registra entradas escritas o dictadas y el modelo, ejecutado en su propio Mac con llama.cpp, genera resúmenes o «Reflections» sin que el contenido salga del dispositivo.
- Planificación personal con calendario: al integrar diario y calendario en una misma ventana, el modelo puede relacionar notas y eventos para producir reflexiones contextualizadas.
- Dictado multilingüe: usuarios que escriben en español, hindi, japonés u otro de los ocho idiomas soportados pueden dictar entradas y obtener transcripción en su idioma.
- Uso en entornos sin conectividad: al incluir el modelo en el instalador de 3,3 GB, la app funciona en aviones, zonas rurales o redes restringidas.
- Escritura reflexiva asistida: el componente «Companion» puede ofrecer respuestas o sugerencias sobre las entradas del diario manteniendo todo el cómputo en Apple silicon.
- Evaluación de despliegues locales en Apple silicon: desarrolladores interesados en empaquetar un modelo (Gemma 4 E2B) con llama.cpp dentro de una app de escritorio notarizada pueden usar este paquete como referencia de distribución.

## Benchmarks y rendimiento
No se han publicado resultados de benchmarks en la información disponible.

## Requisitos de hardware
- Plataforma: Mac con Apple silicon (M1 o posterior) y macOS 26 o posterior.
- VRAM: no disponible; la inferencia se ejecuta en memoria unificada del chip Apple, sin cifra publicada.
- GPU recomendadas: no disponible; el requisito explícito es Apple silicon M1 o superior.
- Cabe en hardware de consumo: sí, en Mac con chip M1 o posterior, según el requisito de la model card.
- Opciones de despliegue: aplicación de escritorio nativa para macOS distribuida como DMG; internamente usa llama.cpp. No se documentan opciones alternativas como vLLM, Ollama o TGI.
- Latencia y throughput: no disponibles.
- Almacenamiento: el instalador ocupa aproximadamente 3,3 GB porque incluye el modelo.

## Comparativa con modelos similares
No disponible. La información proporcionada no incluye datos de parámetros, contexto ni rendimiento del modelo embebido (Gemma 4 E2B) ni de alternativas comparables, por lo que no es posible construir una comparativa con cifras verificables.

## Limitaciones y advertencias
- El repositorio no publica pesos ni documentación técnica del modelo: es un instalador de aplicación, por lo que no sirve para integrar el modelo en otros pipelines.
- Restricción de plataforma: solo macOS 26 o posterior y Apple silicon M1 o posterior; no hay versión para Intel, Windows o Linux en la información disponible.
- Licencia `selflink-terms` (etiqueta `other`): el uso comercial o la redistribución están sujetos a los términos de Reality Play en https://realityplay.io/selflink/terms; deben revisarse antes de cualquier uso que no sea personal.
- El modelo embebido (Gemma 4 E2B) tiene su propia licencia Apache 2.0 y llama.cpp la suya (MIT); las condiciones aplicables a la app y al modelo deben distinguirse.
- No se documentan sesgos, tasas de alucinación ni límites de contexto del modelo embebido.
- La lista de idiomas soportados por la app (ocho) no implica necesariamente que el modelo tenga el mismo nivel de calidad en todos ellos.
- Al ser una app de diario personal, el tratamiento de datos sensibles depende de las políticas de privacidad de Reality Play, aunque el cómputo sea local.

## Enlaces
- Repositorio en Hugging Face: https://huggingface.co/la-dev/selflink-mac
- Página del producto: https://realityplay.io/selflink
- Términos de licencia: https://realityplay.io/selflink/terms
- Política de privacidad: https://realityplay.io/selflink/privacy
