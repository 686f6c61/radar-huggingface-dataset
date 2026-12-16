# CERES-Sorbonne/cropy-photo-nano

## Resumen
`cropy-photo-nano` es un modelo publicado por CERES-Sorbonne (Sorbonne Université) cuyo identificador sugiere un modelo orientado al dominio fotográfico/agrícola (el prefijo "cropy" apunta a cultivos) en una variante "nano" de reducido tamaño. El repositorio está etiquetado con el formato ONNX y licencia GPL-3.0, pero no incluye pipeline declarado, idiomas ni model card descriptiva más allá de la cabecera de licencia.

La información pública disponible es mínima: el repositorio ocupa 0.0 GB, no registra descargas ni "likes" y no se han publicado especificaciones de arquitectura, parámetros, contexto ni benchmarks. Por tanto, esta ficha documenta lo que se puede verificar y marca explícitamente como "no disponible" todo lo demás, evitando inferencias no respaldadas.

A pesar de la escasez de datos, el modelo es relevante como ejemplo de publicación temprana de un modelo de dominio específico en formato ONNX bajo licencia copyleft, lo que condiciona su integración en productos comerciales.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | no disponible |
| Parametros totales | no disponible |
| Parametros activos | no disponible |
| Longitud de contexto | no disponible |
| Tipos de cuantizacion | no disponible |
| Idiomas soportados | no disponible |
| Licencia | GPL-3.0 |
| Formato de pesos | ONNX |

## Arquitectura y entrenamiento
No se ha publicado información sobre la arquitectura del modelo (transformer, CNN, híbrido, etc.), el número de parámetros, el volumen o composición de los datos de entrenamiento, ni si se aplicaron técnicas de ajuste como RLHF o DPO. El único dato técnico verificable es que los artefactos se distribuyen en formato ONNX, lo que indica que el modelo está pensado para inferencia portable mediante ONNX Runtime en lugar de frameworks de pesos como safetensors o GGUF.

Tampoco consta información sobre innovaciones técnicas (decodificación especulativa, atención lineal, cuantización integrada) ni sobre el proceso de entrenamiento. Cualquier afirmación al respecto sería especulativa y no se incluye.

## Capacidades
- No se han documentado capacidades específicas en la información disponible.
- No consta soporte de tool calling ni function calling.
- No consta soporte para agentes o razonamiento multi-paso.
- No consta información sobre capacidades multilingües.
- No consta información sobre modalidades especiales (visión, audio, modo de razonamiento).
- El nombre del repositorio ("cropy-photo-nano") sugiere una posible orientación a tareas de imagen/fotografía en contexto agrícola, pero no hay documentación que lo confirme.

## Casos de uso
- Integración en pipelines de inferencia portable: al distribuirse en ONNX, el modelo podría cargarse con ONNX Runtime en entornos con restricciones de framework, siempre que se conozca su firma de entrada/salida (no documentada).
- Prototipado en aplicaciones de dominio agrícola o fotográfico: el nombre sugiere un uso potencial en análisis de imágenes de cultivos, pero requiere validación previa por falta de documentación.
- Evaluación interna de modelos "nano": útil como candidato a comparar frente a otros modelos pequeños en tareas de visión, una vez se disponga de métricas.
- Despliegue en dispositivos con recursos limitados: el sufijo "nano" apunta a un modelo compacto apto para edge, aunque no se especifican requisitos reales.
- Investigación académica reproducible: la licencia GPL-3.0 y la procedencia universitaria (CERES-Sorbonne) facilitan su uso en estudios comparativos abiertos.
- Base para fine-tuning experimental: al ser un modelo pequeño en ONNX, podría servir como punto de partida para ajustes en tareas específicas, sujeto a las obligaciones de la GPL-3.0.

## Benchmarks y rendimiento
No se han publicado resultados de benchmarks en la información disponible.

## Requisitos de hardware
- VRAM estimada para inferencia: no disponible (no se conoce el número de parámetros ni la precisión de los pesos ONNX).
- GPU recomendadas: no disponible.
- Compatibilidad con GPU de consumo: no se puede confirmar; el sufijo "nano" sugiere que podría caber en GPU de consumo, pero no hay datos que lo respalden.
- Opciones de despliegue: ONNX Runtime es la vía natural dado el formato; no consta compatibilidad con vLLM, llama.cpp, Ollama ni TGI.
- Latencia y throughput estimados: no disponibles.

## Comparativa con modelos similares
No disponible: no se han identificado modelos comparables en la información proporcionada, ni datos de parámetros, contexto o rendimiento de este modelo que permitan una comparación rigurosa.

## Limitaciones y advertencias
- Ausencia total de model card descriptiva: no hay información sobre sesgos, datos de entrenamiento ni evaluación, lo que impide valorar su fiabilidad.
- Riesgo de alucinación y errores desconocido: sin benchmarks ni documentación de comportamiento, no se puede caracterizar su precisión.
- Limitaciones de contexto e idioma: no disponibles.
- Restricción de licencia: GPL-3.0 es una licencia copyleft; su integración en productos propietarios puede obligar a liberar el código derivado, lo que es un caveat importante para uso comercial.
- Repositorio sin actividad ni validación comunitaria (0 descargas, 0 likes, tamaño 0.0 GB), lo que sugiere un estado embrionario o incompleto.
- Formato ONNX sin firma de entrada/salida documentada: la integración real requerirá inspeccionar los artefactos.
- No apto para producción sin validación previa y sin documentación técnica.

## Enlaces
- Hugging Face: https://huggingface.co/CERES-Sorbonne/cropy-photo-nano
