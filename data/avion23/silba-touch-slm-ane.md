# avion23/silba-touch-slm-ane

## Resumen

Silba Touch & Smart Cleanup SLM (CoreML / ANE) es un paquete CoreML precompilado del modelo LFM2.5-350M, empaquetado por el desarrollador avion23 para su uso en la aplicación iOS Silba (`ane-dictate-ios`). No se trata de un modelo entrenado desde cero, sino de una conversión y cuantización de un modelo existente de Liquid AI (la familia LFM2), optimizada específicamente para ejecutarse en el Apple Neural Engine (ANE) de dispositivos iOS.

El modelo resuelve el problema de desplegar un modelo de lenguaje pequeño en el dispositivo (on-device) para tareas de dictado y "limpieza inteligente" de texto, evitando la compilación en el dispositivo que provoca picos de memoria (Jetsam) en iOS. Para ello se distribuye el `.mlmodelc` ya compilado, de modo que la aplicación nunca invoca `ANECompilerService` en tiempo de ejecución.

La relevancia actual radica en su enfoque de ingeniería de despliegue: cuantización 4-bit LUT del backbone con cabeza LM y caché KV en FP16, ventana de estado estática de 192 tokens y un tamaño total de descarga de unos 284 MB. Es un artefacto de infraestructura más que un modelo de propósito general, y su utilidad está ligada a la aplicación Silba.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | LFM2.5-350M (stateful, empaquetado CoreML) |
| Parametros totales | 350M (según nombre del modelo) |
| Parametros activos | no disponible |
| Longitud de contexto | 192 tokens (ventana de estado estática, `seq_len = 192`) |
| Tipos de cuantizacion | Backbone 4-bit LUT (`q4`); cabeza LM y caché KV en FP16 |
| Idiomas soportados | no disponible |
| Licencia | no disponible |
| Formato de pesos | CoreML (`.mlmodelc` compilado, `weight.bin`); tokenizer en JSON |

## Arquitectura y entrenamiento

El paquete se basa en LFM2.5-350M, un modelo de la familia LFM2 de Liquid AI, del que no se proporcionan detalles de entrenamiento en la información disponible (número de tokens, composición del dataset, uso de RLHF/DPO). Lo que sí se documenta es el proceso de conversión: un backbone cuantizado a 4-bit con tablas de búsqueda (LUT) y una cabeza LM junto con la caché KV en FP16, todo ello empaquetado como un grafo CoreML con estado (stateful) de ventana estática fija de 192 tokens.

La innovación técnica destacable es el envío del `.mlmodelc` ya compilado. En iOS, compilar un modelo CoreML en el dispositivo puede disparar el consumo de memoria y provocar terminaciones por Jetsam; al distribuir el binario compilado, la aplicación se limita a descargarlo bajo demanda en `Documents/slm/` mediante `SLMDownloader.swift`. El bundle consta de seis ficheros, con el peso principal `weight.bin` de 278.653.120 bytes y un `model.mil` de 594.177 bytes.

## Capacidades

- Generación de texto para tareas de dictado y limpieza ("smart cleanup") de transcripciones.
- Ejecución on-device en el Apple Neural Engine, sin dependencia de red una vez descargado el bundle.
- Estado persistente con ventana fija de 192 tokens, adecuada para fragmentos cortos de texto.
- Integración nativa con CoreML en aplicaciones iOS.
- No se documentan capacidades de tool calling, razonamiento multi-paso, visión, audio ni modo thinking en la información disponible.
- Cobertura multilingüe: no disponible.

## Casos de uso

- Limpieza de dictado en iOS: el modelo procesa la transcripción de voz y corrige puntuación, muletillas y formato directamente en el dispositivo, aprovechando la ventana de 192 tokens para frases y párrafos cortos.
- Procesamiento offline de notas: al ejecutarse en el ANE sin llamadas a servidor, permite limpiar texto en modo avión o en entornos sin conectividad.
- Privacidad de datos sensibles: el texto del usuario nunca sale del dispositivo, lo que resulta adecuado para notas personales, diarios o contenido confidencial.
- Reducción de costes de infraestructura: al no requerir backend de inferencia, la aplicación evita costes por token y latencia de red en tareas de post-procesado de texto.
- Integración en pipelines de accesibilidad: puede emplearse para normalizar y estructurar la salida de sistemas de reconocimiento de voz en aplicaciones de accesibilidad.
- Distribución bajo demanda: el bundle de 284 MB se descarga solo cuando el usuario activa la función, lo que permite mantener pequeña la instalación inicial de la app.
- Prototipado de SLM en Apple Silicon: sirve como referencia de empaquetado CoreML stateful con backbone 4-bit para otros desarrolladores que quieran replicar el flujo.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible.

## Requisitos de hardware

- VRAM/RAM: el bundle pesa 283.981.648 bytes (unos 284 MB); el peso principal `weight.bin` ocupa 278.653.120 bytes. La inferencia se realiza en el Apple Neural Engine, no en GPU discreta.
- Hardware objetivo: dispositivos iOS con Apple Neural Engine (iPhone y iPad con chip A-series o M-series compatible con CoreML y ANE).
- GPU de escritorio: no aplica; el artefacto está compilado para ANE/CoreML y no se distribuye en formatos GGUF o safetensors.
- Despliegue: CoreML en iOS mediante `SLMDownloader.swift`; no se documentan opciones vLLM, llama.cpp, Ollama ni TGI para este paquete.
- Latencia y throughput: no disponibles.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Formato | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| Silba Touch SLM (este) | 350M | 192 tokens | CoreML `.mlmodelc` | no disponible | Hugging Face (repo de 0.3 GB) |
| LFM2.5-350M (original) | 350M | no disponible | no disponible | no disponible | no disponible en la informacion |
| Otros SLM on-device | no disponible | no disponible | no disponible | no disponible | no disponible |

No se dispone de datos de rendimiento ni de especificaciones de alternativas comparables en la información proporcionada.

## Limitaciones y advertencias

- Ventana de contexto muy reducida (192 tokens), insuficiente para documentos largos o conversaciones multi-turno extensas.
- Es un artefacto de despliegue para una aplicación concreta (Silba); no está pensado como modelo de propósito general ni como base para fine-tuning.
- Licencia no especificada: no se puede confirmar el uso comercial del paquete ni del modelo subyacente; conviene verificar la licencia de LFM2.5-350M de Liquid AI antes de reutilizarlo.
- Idiomas soportados no documentados; el rendimiento fuera del inglés es incierto.
- Riesgo de alucinación inherente a un modelo de 350M, especialmente en tareas de reescritura que exijan fidelidad al texto original.
- Dependencia de la versión de iOS y del soporte de CoreML/ANE; el `.mlmodelc` compilado puede no ser portable entre versiones mayores del sistema.
- Sin datos de benchmarks, evaluaciones de sesgo ni métricas de calidad publicadas.
- Repositorio con 0 descargas y 0 likes: no hay evidencia de uso en producción ni validación por la comunidad.

## Enlaces

- Hugging Face: https://huggingface.co/avion23/silba-touch-slm-ane
- Repositorio de la aplicación Silba: https://github.com/avion23/ane-dictate-ios
