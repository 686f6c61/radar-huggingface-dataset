# MacEpic/formulas-17-coreml

## Resumen

`MacEpic/formulas-17-coreml` es un modelo de reconocimiento de fórmulas matemáticas impresas convertido al formato Core ML para su ejecución nativa en el ecosistema Apple. Recibe como entrada una imagen que contiene una única expresión matemática impresa y devuelve su representación en LaTeX. El repositorio, publicado por el usuario MacEpic, distribuye el modelo dividido en dos componentes: un encoder con una función estática por cada tamaño de lienzo de entrada y un decoder de un solo paso con una función por cada longitud de memoria, lo que permite compilar y ejecutar la inferencia con Core ML sin dependencias de Python en tiempo de ejecución.

El paquete ocupa 41.198.330 bytes repartidos en 10 archivos, e incluye un `bundle.json` con el tamaño y el hash SHA-256 de cada fichero, así como metadatos embebidos (lienzos soportados, vocabulario, límite de tokens y versión de preprocesado) que el lector necesita para interpretar correctamente las salidas. No se publican parámetros, arquitectura interna, datos de entrenamiento ni benchmarks en la información disponible.

Su relevancia es acotada pero específica: cubre la tarea de conversión imagen-a-LaTeX en aplicaciones de escritorio y móviles de Apple con inferencia local, aunque su licencia restringe el uso exclusivamente a las aplicaciones de MacEpic, lo que lo descarta para la mayoría de proyectos de terceros.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Encoder-decoder (detalles internos no disponibles); empaquetado como Core ML con funciones estáticas por lienzo y por longitud de memoria |
| Parametros totales | no disponible |
| Parametros activos | no disponible (no se indica que sea MoE) |
| Longitud de contexto | no disponible (la model card menciona un límite de tokens en los metadatos, sin cifra) |
| Tipos de cuantizacion | no disponible (formato Core ML; no se detallan precisiones) |
| Idiomas soportados | no disponible (la tarea es reconocimiento de notación matemática, no de lenguaje natural) |
| Licencia | other (uso exclusivo para aplicaciones de MacEpic) |
| Formato de pesos | Core ML (`.mlmodelc`), con `bundle.json` de integridad |

## Arquitectura y entrenamiento

El modelo se distribuye como dos artefactos Core ML compilados: `formulas-17-encoder.mlmodelc`, que expone una función estática por cada tamaño de lienzo de entrada, y `formulas-17-decoder.mlmodelc`, que expone una función por cada longitud de memoria, es decir, un decoder de un solo paso que se invoca iterativamente durante la generación. Esta organización es típica de la conversión de un modelo secuencia-a-secuencia (encoder de imagen más decoder autorregresivo) a Core ML, donde las dimensiones dinámicas se resuelven enumerando variantes estáticas.

No se proporciona información sobre el número de parámetros, la composición del dataset de entrenamiento, el número de tokens vistos, ni sobre si se aplicó ajuste supervisado, RLHF o DPO. Tampoco se documentan innovaciones técnicas como decodificación especulativa o atención lineal. Los metadatos del paquete incluyen vocabulario, límite de tokens, lienzos soportados y versión de preprocesado, pero sus valores concretos no aparecen en la información disponible.

## Capacidades

- Reconocimiento de una única expresión matemática impresa contenida en una imagen.
- Generación de la transcripción en LaTeX como salida.
- Soporte de múltiples tamaños de lienzo de entrada mediante funciones estáticas del encoder.
- Decodificación autorregresiva de un paso con funciones específicas por longitud de memoria.
- Inferencia local en el ecosistema Apple a través de Core ML.
- No se documenta soporte de tool calling, agentes, razonamiento multi-paso, visión general, audio ni modo de pensamiento.
- No se documentan capacidades multilingües; la salida es notación LaTeX.

## Casos de uso

- Digitalización de apuntes y libros de texto en aplicaciones macOS/iOS: el modelo convierte recortes de fórmulas impresas en LaTeX editable, aprovechando la ejecución nativa de Core ML y la ausencia de dependencias de red.
- Indexación de documentos científicos: un pipeline puede segmentar páginas en regiones de fórmula y llamar al encoder con el lienzo adecuado para poblar un índice de búsqueda en LaTeX.
- Accesibilidad: conversión de fórmulas impresas a LaTeX para su posterior renderizado con VoiceOver o para alimentar lectores de pantalla que verbalizan expresiones matemáticas.
- Corrección y verificación de material docente: extracción automática de fórmulas de exámenes o fichas para compararlas contra una fuente LaTeX de referencia.
- Integración en editores de ecuaciones: el usuario fotografía una fórmula impresa y la aplicación inserta el LaTeX resultante en el documento, con el decoder invocado paso a paso hasta el límite de tokens.
- Procesado por lotes en servidores macOS: el paquete Core ML puede ejecutarse en equipos Apple para transcribir grandes volúmenes de recortes de fórmulas sin enviar datos a servicios externos.
- Prototipado de pipelines de OCR matemático: como componente de un sistema mayor que detecte regiones de fórmula y delegue el reconocimiento en este modelo.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la información disponible.

## Requisitos de hardware

- VRAM estimada: no disponible. El paquete completo ocupa 41.198.330 bytes (aproximadamente 41 MB) en disco, lo que sugiere un modelo pequeño, pero no se detalla el consumo en memoria durante la inferencia.
- GPU recomendadas: no disponible. Al ser Core ML, la ejecución está pensada para el hardware Apple (Apple Silicon o GPUs Intel/AMD compatibles con Core ML en macOS).
- Cabe en GPU de consumo: previsiblemente sí, dado el tamaño del paquete, aunque no se confirma en la documentación.
- Opciones de despliegue: Core ML en macOS/iOS; no se mencionan vLLM, llama.cpp, Ollama ni TGI, que no aplican a este formato.
- Latencia y throughput: no disponibles.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Rendimiento | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| MacEpic/formulas-17-coreml | no disponible | no disponible | no disponible | other (solo apps MacEpic) | Hugging Face, formato Core ML |
| Alternativas de reconocimiento de fórmulas | no disponible | no disponible | no disponible | no disponible | no disponible |

No se dispone de información suficiente para establecer una comparativa con alternativas concretas de la misma categoría.

## Limitaciones y advertencias

- La licencia restringe el uso exclusivamente a las aplicaciones de MacEpic, por lo que no es apta para uso comercial ni para integración en productos de terceros sin autorización expresa.
- El modelo reconoce una única expresión matemática impresa por imagen; no está diseñado para páginas completas ni para fórmulas manuscritas, según la descripción de la model card.
- No se documentan sesgos, tasas de alucinación ni precisión en la transcripción a LaTeX.
- No se especifica el límite de tokens ni el vocabulario, aunque los metadatos del paquete los contienen.
- El formato Core ML limita el despliegue a plataformas Apple; no hay pesos en safetensors ni GGUF para otros entornos.
- El repositorio no registra descargas ni likes y no incluye pipeline declarado, lo que dificulta evaluar su madurez.
- No se proporcionan datos de entrenamiento ni de evaluación, por lo que la fiabilidad en producción no puede verificarse a partir de la información disponible.

## Enlaces

- Hugging Face: https://huggingface.co/MacEpic/formulas-17-coreml
