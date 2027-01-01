# APLUX-Pandora/Gemma4-E4B-4B

## Resumen

Gemma4-E4B-4B es un paquete de inferencia empaquetada para NPUs de Qualcomm derivado del modelo google/gemma-4-E4B-it. Lo publica APLUX-Pandora bajo un formato propietario cifrado con extensión `.pnpu`, que se carga mediante el SDK del repositorio de demostración `gemma4-e4b-4b-demo`. Su objetivo no es ofrecer pesos abiertos al uso general, sino un artefacto listo para ejecutar el modelo base en dispositivos con acelerador neuronal de Qualcomm.

El punto diferencial es la portabilidad entre SoCs: un único paquete `.pnpu` cifrado es válido para cuatro plataformas (QCS8550, QCS9075, QCS8625 y QCS8275), lo que reduce el trabajo de integración en despliegues de borde. Mantiene las capacidades multimodales del modelo base (texto, imagen, vídeo y audio de hasta 30 segundos), además de modo de razonamiento opcional, caché KV multirronda, llamada a herramientas nativa y salida JSON estructurada.

El repositorio ocupa 26,2 GB y contiene únicamente los artefactos cifrados, no pesos en formatos estándar. La licencia de los pesos base es Apache 2.0, pero el paquete cifrado se distribuye bajo la Pandora Model SDK License, una restricción relevante para uso comercial.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Derivada de google/gemma-4-E4B-it; arquitectura exacta no disponible |
| Parametros totales | No disponible (denominacion E4B-4B en el nombre del modelo) |
| Parametros activos | No disponible |
| Longitud de contexto | No disponible |
| Tipos de cuantizacion | Q4_K_M (modelo principal), Q8_0 (mmproj) en artefactos publicados |
| Idiomas soportados | No disponible |
| Licencia | Apache 2.0 en pesos base; Pandora Model SDK License en paquetes `.pnpu` |
| Formato de pesos | `.pnpu` cifrado (propietario); sin safetensors ni GGUF publicados |

## Arquitectura y entrenamiento

No se aporta detalle sobre la arquitectura interna del modelo base en la información disponible. El paquete publicado es un artefacto de despliegue, no un checkpoint entrenable: dos ficheros `.pnpu` (modelo principal cuantizado a Q4_K_M y proyector multimodal a Q8_0) que el SDK carga en la NPU. La información pública no describe el proceso de entrenamiento, la composición del dataset, ni si hubo etapas de RLHF o DPO.

La innovación técnica destacable es del empaquetado, no del modelo: un solo paquete cifrado compatible con cuatro SoCs de Qualcomm, lo que evita compilaciones por plataforma. El SDK gestiona la carga y expone una API de generación con parámetros de muestreo recomendados (`do_sample=True`, `temperature=1.0`, `top_p=0.95`, `top_k=64`) y devuelve texto junto con `finish_reason`.

## Capacidades

- Comprensión multimodal: texto, imagen, vídeo y audio de hasta 30 segundos.
- Generación de texto y razonamiento con modo de pensamiento opcional (etiquetas think).
- Llamada a herramientas nativa (tool calling) y salida JSON estructurada.
- Conversación multirronda con caché KV gestionada por el SDK.
- Integración en NPU de Qualcomm con requisito de Aidlux LMS activo (`sudo lms check` debe devolver verdadero).
- Idiomas soportados: no disponible.

## Casos de uso

- Asistente de borde en dispositivos industriales: el paquete se ejecuta en NPUs QCS8550/QCS9075 dentro de equipos con recursos limitados y ofrece comprensión de imagen y texto sin salida a la nube.
- Inspección visual en línea de producción: el proyector multimodal Q8_0 permite describir forma y color en una imagen capturada, con salida estructurada para integrarla en sistemas de control.
- Análisis de clips de audio cortos (hasta 30 segundos): útil para clasificación de eventos sonoros o transcripción en dispositivos sin conectividad.
- Asistentes con tool calling en terminales de campo: la llamada a herramientas nativa permite que el modelo invoque funciones del SDK para obtener datos o ejecutar acciones locales.
- Procesamiento de vídeo breve en cámaras inteligentes: con comprensión de vídeo integrada se pueden generar resúmenes o alertas sin enviar el material a servidores externos.
- Pipelines de salida JSON: la generación estructurada encaja en flujos donde el consumidor espera un esquema fijo, por ejemplo registro de incidencias en un sistema de mantenimiento.
- Prototipado rápido en cuatro SoCs distintos: el paquete único cross-SoC reduce el tiempo de integración al pasar de un dispositivo a otro.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la información disponible.

## Requisitos de hardware

- Hardware objetivo: NPUs de Qualcomm QCS8550, QCS9075, QCS8625 y QCS8275.
- VRAM: no aplica en el sentido convencional; el despliegue es sobre NPU, no sobre GPU de consumo. El tamaño del repositorio es 26,2 GB, pero no se detalla la huella en memoria del paquete en ejecución.
- GPU recomendadas: no disponible; el artefacto está orientado a NPU, no a GPU dedicada.
- Compatibilidad con GPU de consumo: no disponible (el formato `.pnpu` no está pensado para ellas).
- Despliegue: SDK `gemma4-e4b-4b-demo` con `LanguageModel.from_pretrained`; requiere Aidlux LMS. No hay soporte declarado para vLLM, llama.cpp, Ollama ni TGI.
- Latencia y throughput: no disponible.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Licencia | Disponibilidad |
|---|---|---|---|---|
| Gemma4-E4B-4B (este) | No disponible | No disponible | Apache 2.0 (base) + Pandora SDK License (artefacto) | `.pnpu` cifrado, NPU Qualcomm |
| google/gemma-4-E4B-it | No disponible | No disponible | Apache 2.0 | Pesos abiertos en Hugging Face |
| Alternativas locales de borde | No disponible | No disponible | Variable | No disponible |

La comparativa directa con otras alternativas de borde no está disponible en la información proporcionada. La referencia más cercana es el propio modelo base google/gemma-4-E4B-it, que ofrece pesos estándar y se puede ejecutar en otros entornos; este paquete solo añade el empaquetado cifrado para NPU.

## Limitaciones y advertencias

- El formato `.pnpu` es propietario y cifrado: no se puede cuantizar ni convertir libremente con herramientas estándar como llama.cpp.
- Requisito de entorno: los dispositivos deben tener Aidlux LMS activo y `sudo lms check` en verdadero; sin ello, el SDK no carga el modelo.
- Licencia del artefacto: la Pandora Model SDK License se aplica al paquete cifrado. Aunque los pesos base son Apache 2.0, las condiciones comerciales de redistribución del artefacto no están detalladas en la información disponible y conviene revisar NOTICE y LICENSES/.
- Cuantización Q4_K_M en el modelo principal: implica pérdida de precisión frente a los pesos originales, con riesgo de degradación en razonamiento y generación de código.
- Riesgo de alucinación: no hay benchmarks publicados que cuantifiquen el rendimiento ni la tasa de error, por lo que no se puede acotar.
- Idiomas soportados no disponibles: no se puede confirmar el soporte multilingüe, incluyendo castellano.
- Duración de audio limitada a 30 segundos por entrada.
- Cero descargas y cero likes en el repositorio: no existe evidencia pública de uso o validación por terceros.
- Creado en diciembre de 2026 y actualizado el 31 de diciembre de 2026; el ecosistema del modelo base puede cambiar.

## Enlaces

- Hugging Face: https://huggingface.co/APLUX-Pandora/Gemma4-E4B-4B
- Modelo base: https://huggingface.co/google/gemma-4-E4B-it
- Repositorio del SDK y demo: https://github.com/APLUX-Pandora/gemma4-e4b-4b-demo
- Ficheros de licencia referidos: NOTICE y LICENSES/ dentro del repositorio de Hugging Face
- No se han encontrado otros enlaces (papers, blogs o demos adicionales) en la información disponible.
