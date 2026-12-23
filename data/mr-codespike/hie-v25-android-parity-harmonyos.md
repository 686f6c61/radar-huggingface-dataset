# MR-CODESPIKE/hie-v25-android-parity-harmonyos

## Resumen

El repositorio `MR-CODESPIKE/hie-v25-android-parity-harmonyos` no contiene un modelo de IA en el sentido habitual, sino los artefactos de compilación de una aplicación móvil denominada HIE (bilingual offline crop assistant) en su versión v0.1.0, publicados para Android y HarmonyOS NEXT. El autor, MR-CODESPIKE, distribuye en este repositorio dos binarios: un APK de depuración para Android (`app-debug.apk`) y un HAP sin firmar para HarmonyOS NEXT (`entry-default-unsigned.hap`). Ambos builds comparten el mismo pipeline de activos convertidos de recorte (crop), reconocimiento automático de voz (ASR), síntesis de voz (TTS) y modelo de texto.

La relevancia de este repositorio es limitada desde el punto de vista de evaluación de modelos: la model card no describe arquitectura, tamaño de parámetros, longitud de contexto ni datos de entrenamiento del componente de clasificación de imágenes que sugiere el campo `pipeline_tag: image-classification`. El repositorio ocupa 0,3 GB, no registra descargas ni likes, y la librería declarada es `custom`, lo que indica que no se apoya en un framework estándar de Hugging Face (transformers, diffusers, etc.).

A efectos prácticos, esta ficha documenta lo que el repositorio declara explícitamente y marca como "no disponible" todo aquello que la información proporcionada no cubre. No debe interpretarse como una ficha de un modelo de clasificación de imágenes entrenado, sino como la ficha de un paquete de artefactos de aplicación móvil con etiqueta de pipeline de clasificación de imágenes.

## Especificaciones técnicas

| Parámetro | Valor |
|---|---|
| Arquitectura | no disponible |
| Parámetros totales | no disponible |
| Parámetros activos | no disponible (no se indica que sea MoE) |
| Longitud de contexto | no disponible |
| Tipos de cuantización | no disponible |
| Idiomas soportados | inglés (en) y hausa (ha) |
| Licencia | Apache 2.0 |
| Formato de pesos | no disponible (el repositorio contiene APK y HAP, no pesos de modelo) |

## Arquitectura y entrenamiento

La información proporcionada no describe la arquitectura del componente de clasificación de imágenes ni del modelo de texto que la aplicación empaqueta. La model card únicamente indica que los builds de Android y HarmonyOS emplean "el mismo pipeline de activos convertidos de crop, ASR, TTS y modelo de texto", sin detallar qué arquitectura, tamaño o proceso de conversión se aplica a cada activo. No se especifican tokens de entrenamiento, composición del dataset, ni si hubo ajuste por RLHF o DPO.

Tampoco se documenta ninguna innovación técnica destacable (decodificación especulativa, atención lineal, arquitecturas híbridas, etc.). El campo `library_name: custom` sugiere que el empaquetado de los activos no sigue las convenciones de las librerías estándar de Hugging Face, pero no aporta información sobre la arquitectura subyacente.

## Capacidades

- La model card describe la aplicación HIE como un "asistente de recorte bilingüe offline" (bilingual offline crop assistant), lo que implica procesamiento local en el dispositivo sin dependencia de red.
- El pipeline declarado en los metadatos es `image-classification`, por lo que se asume capacidad de clasificación de imágenes, aunque no se detalla qué clases, resolución de entrada o métricas maneja.
- El pipeline de activos menciona componentes de ASR (reconocimiento automático de voz), TTS (síntesis de voz) y modelo de texto, lo que sugiere capacidades de voz y generación de texto integradas en la aplicación.
- Soporte bilingüe inglés y hausa (ha) según el campo `language`.
- No se documenta soporte de tool calling, function calling, agentes, razonamiento multi-paso ni modos de pensamiento (thinking mode).
- No se documenta soporte de visión más allá de la etiqueta de pipeline de clasificación de imágenes.

## Casos de uso

- Asistencia agrícola offline en campo: la aplicación HIE podría emplearse para recortar y clasificar imágenes de cultivos en dispositivos Android o HarmonyOS sin conectividad, aprovechando que el pipeline de activos es local y bilingüe (inglés y hausa), un idioma relevante en regiones agrícolas de África occidental.
- Clasificación de imágenes en dispositivos de gama media: al distribuirse como APK y HAP, el modelo subyacente puede ejecutarse en teléfonos sin GPU dedicada, siempre que el empaquetado `custom` incluya los activos convertidos para inferencia en el dispositivo.
- Aplicaciones de asistencia por voz en hausa: los componentes de ASR y TTS permiten construir interfaces habladas para usuarios hausaparlantes, con el modelo de texto como capa de respuesta.
- Distribución de builds de depuración para pruebas internas: el APK de depuración y el HAP sin firmar permiten a equipos de QA instalar la aplicación en dispositivos Android y HarmonyOS NEXT (con firma previa) para validar el pipeline completo.
- Integración en flujos de recorte de imágenes en producción: si el componente de clasificación se expone como API interna, podría usarse para preetiquetar recortes en pipelines de catalogación de imágenes.
- Referencia para portabilidad Android/HarmonyOS: el repositorio documenta la paridad de activos entre ambas plataformas, útil para equipos que necesiten replicar el mismo pipeline en dos sistemas operativos móviles.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la información disponible.

## Requisitos de hardware

- VRAM estimada para inferencia: no disponible (no se especifica tamaño de parámetros ni cuantización).
- GPU recomendadas: no disponible.
- Compatibilidad con GPU de consumo: no disponible; el despliegue previsto es en dispositivos móviles Android y HarmonyOS NEXT, no en GPU de escritorio.
- Opciones de despliegue: instalación del APK en Android y del HAP (previa firma) en HarmonyOS NEXT. No se mencionan vLLM, llama.cpp, Ollama ni TGI.
- Latencia y throughput estimados: no disponible.
- Tamaño del repositorio: 0,3 GB, que incluye los binarios APK y HAP y los activos convertidos.

## Comparativa con modelos similares

No disponible. La información proporcionada no incluye modelos comparables de la misma categoría (asistentes de recorte offline bilingües empaquetados como aplicaciones móviles) ni datos de rendimiento que permitan establecer una comparación cuantitativa.

## Limitaciones y advertencias

- El repositorio no contiene pesos de modelo en formato estándar (safetensors, GGUF, etc.), sino binarios de aplicación (APK y HAP); no es directamente reutilizable como modelo de Hugging Face.
- El HAP de HarmonyOS NEXT está sin firmar: requiere firma e instalación manual para su despliegue en dispositivo.
- El APK es de depuración (`app-debug.apk`), no una build de producción; puede incluir instrumentación y no ser apto para distribución pública.
- La model card no documenta sesgos, riesgo de alucinación, limitaciones de contexto ni restricciones de uso más allá de la licencia Apache 2.0.
- La licencia Apache 2.0 permite uso comercial, pero al tratarse de artefactos de aplicación sin documentación del modelo subyacente, no es posible verificar el cumplimiento de licencias de los activos convertidos (ASR, TTS, modelo de texto, clasificador de imágenes).
- El repositorio no registra descargas ni likes, y la fecha de creación y actualización es 2026-12-23, lo que sugiere un proyecto reciente y sin validación comunitaria.
- El idioma hausa (ha) está declarado, pero no se documenta cobertura, calidad ni evaluación del soporte.

## Enlaces

- Hugging Face: https://huggingface.co/MR-CODESPIKE/hie-v25-android-parity-harmonyos
- Repositorio GitHub: https://github.com/MR-CODESPIKE/hie-v25-android-parity-harmonyos
- Release v0.1.0: https://github.com/MR-CODESPIKE/hie-v25-android-parity-harmonyos/releases/tag/v0.1.0
