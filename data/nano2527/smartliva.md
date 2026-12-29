# Nano2527/SmartLiva

## Resumen

SmartLiva es un modelo de detección de objetos en formato ONNX publicado por el usuario Nano2527 en Hugging Face, orientado a imagen médica por ultrasonidos del hígado y etiquetado como prototipo de investigación para despliegue en el borde (edge). El modelo está restringido (gated) y su uso está limitado por una licencia propia denominada `smartliva-research-only`, por lo que no está disponible para uso comercial sin autorización.

El repositorio ocupa 0,4 GB y se distribuye exclusivamente en ONNX, lo que facilita su integración en pipelines de inferencia ligeros y en dispositivos con recursos limitados. La ficha no proporciona detalles sobre la arquitectura interna, el número de parámetros ni los datos de entrenamiento, por lo que muchos campos de especificación quedan como no disponibles.

Su relevancia actual reside en el nicho concreto de la detección asistida en ecografía hepática y en el hecho de que el formato ONNX y la orientación a edge lo hacen adecuado para prototipos de investigación clínica, siempre que se respeten las restricciones de acceso y licencia.

## Especificaciones técnicas

| Parámetro | Valor |
|---|---|
| Arquitectura | no disponible (modelo de detección de objetos en formato ONNX) |
| Parámetros totales | no disponible |
| Parámetros activos | no disponible (no consta que sea MoE) |
| Longitud de contexto | no disponible (modelo de visión, no de texto) |
| Tipos de cuantización | no disponible |
| Idiomas soportados | no disponible |
| Licencia | smartliva-research-only (licencia propia restrictiva) |
| Formato de pesos | ONNX |
| Pipeline | object-detection |
| Tamaño del repositorio | 0,4 GB |
| Librería | ONNX |
| Acceso | restringido (gated), requiere aceptar condiciones en Hugging Face |
| Autor | Nano2527 |
| Fecha de creación | 2026-12-23 |
| Fecha de actualización | 2026-12-28 |
| Descargas / likes | 0 / 0 |

## Arquitectura y entrenamiento

No disponible. La información proporcionada no detalla la arquitectura del modelo (tipo de red, backbone, cabeza de detección, resolución de entrada ni número de clases). El único dato estructural es que se distribuye en formato ONNX, lo que indica que ha sido exportado desde algún framework de entrenamiento y que está pensado para ejecutarse con runtimes ONNX (ONNX Runtime, entre otros) sin necesidad del framework original.

Tampoco se especifican el número de tokens o imágenes de entrenamiento, la composición del dataset, la procedencia de los datos de ultrasonidos hepáticos ni si se aplicaron técnicas de aumento de datos, validación clínica o ajuste fino supervisado. No consta el uso de RLHF/DPO ni innovaciones técnicas destacables. Dado que el modelo se presenta como prototipo de investigación, la ausencia de documentación sobre entrenamiento es una limitación crítica para evaluar su fiabilidad.

## Capacidades

- Detección de objetos sobre imágenes de ultrasonidos del hígado, orientada a localización de estructuras en ecografía hepática.
- Inferencia en formato ONNX, compatible con ONNX Runtime y con despliegue en dispositivos de borde.
- Integración con el pipeline `object-detection` de Hugging Face Transformers/ONNX.
- No consta generación de texto, razonamiento, código, matemáticas ni visión generalista fuera del dominio de imagen médica.
- No consta soporte de tool calling, function calling ni agentes multi-paso.
- Capacidades multilingües: no aplica (modelo de visión); no disponibles.
- No consta modo de razonamiento, audio ni otras modalidades.

## Casos de uso

- Prototipado de investigación en ecografía hepática: usar el modelo ONNX para detectar estructuras en capturas de ultrasonidos y validar hipótesis de investigación antes de construir un sistema clínico completo.
- Despliegue en dispositivos edge sanitarios: al estar en ONNX y con un repositorio de 0,4 GB, puede ejecutarse en equipos de imagen portátiles o portátiles con GPU integrada para inferencia local sin conexión.
- Anotación asistida en datasets de investigación: el modelo puede generar propuestas de detección que investigadores revisan y corrigen, acelerando la creación de conjuntos etiquetados de ultrasonido hepático.
- Integración en pipelines de análisis retrospectivo: procesar lotes de imágenes de ultrasonidos almacenadas en estudios de investigación mediante ONNX Runtime y extraer detecciones para análisis estadísticos.
- Evaluación comparativa de modelos de detección médica: servir como línea base ONNX ligera frente a modelos más grandes en experimentos académicos de detección en imagen médica.
- Demostraciones y pruebas de concepto en entornos controlados: validar el flujo completo de aceptación de condiciones (gated), descarga, carga ONNX e inferencia en un cuaderno de investigación.
- No se recomienda su uso en diagnóstico clínico directo ni en producción sanitaria sin validación regulatoria, dado que se trata de un prototipo de investigación.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la información disponible.

## Requisitos de hardware

- VRAM estimada para inferencia: no disponible. El tamaño del repositorio es de 0,4 GB, lo que sugiere que el modelo puede cargarse en memoria en tarjetas de gama media, pero no se especifican requisitos exactos.
- GPU recomendadas: no disponibles. Por su orientación a edge y formato ONNX, es plausible su ejecución en GPU de consumo, aunque no hay datos que lo confirmen.
- Aptitud para GPU de consumo: no confirmada; no consta una lista de tarjetas compatibles.
- Opciones de despliegue: ONNX Runtime (inferencia estándar para este formato); no se documentan integraciones específicas con vLLM, llama.cpp, Ollama o TGI (no aplicables a un modelo de detección de objetos).
- Latencia y throughput estimados: no disponibles.

## Comparativa con modelos similares

No disponible. En la información proporcionada no se citan modelos comparables de detección de objetos en ecografía hepática ni alternativas de la misma categoría con las que contrastar parámetros, contexto, rendimiento o licencia.

## Limitaciones y advertencias

- Licencia `smartliva-research-only`: uso restringido a investigación; no se permite uso comercial sin autorización expresa.
- Acceso restringido (gated): es necesario aceptar condiciones en Hugging Face antes de descargar el modelo.
- Es un prototipo de investigación, no un dispositivo médico validado: no debe emplearse en diagnóstico clínico ni en decisiones sobre pacientes.
- Ausencia de documentación sobre entrenamiento, dataset, sesgos y métricas de rendimiento, lo que impide evaluar su fiabilidad y generalización.
- Riesgo de falsos positivos y falsos negativos inherente a la detección en ultrasonidos, agravado por la falta de benchmarks publicados.
- No se especifican idiomas ni dominios adicionales; el alcance parece limitado a imagen de ultrasonidos hepática.
- El repositorio no registra descargas ni likes, por lo que no hay evidencia de uso o validación por parte de la comunidad.
- Cualquier integración en producción requeriría validación externa, auditoría de datos y cumplimiento normativo sanitario.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/Nano2527/SmartLiva
- Perfil del autor: https://huggingface.co/Nano2527
- No se han encontrado otros enlaces (papers, blogs, repositorios o demos) en la información disponible.
