# abdullah/tiny-voca-ar-v2

## Resumen

tiny-voca-ar v0.2.1 es un modelo de síntesis de voz (text-to-speech) para árabe estándar moderno (MSA) desarrollado por el usuario abdullah. Se trata de un port a árabe del proyecto tiny-voca de Muhammed Nazeem (licencia Apache-2.0), del que reutiliza arquitectura y receta de entrenamiento, incorporando un front end específico para árabe que convierte texto completamente diacritizado (con tashkeel) en fonemas mediante reglas. El modelo es extremadamente compacto: 4.537.867 parámetros y un repositorio de 0,1 GB.

El modelo se entrenó desde cero, sin pesos preentrenados, durante 35.000 pasos, usando como profesor al modelo VoxCPM2, que generó 11.066 clips de audio sintético (unas 20,06 horas) tras pasar todos los filtros de cribado. De ellos, el modelo entrenó sobre 10.828; el resto falló la alineación de fonemas o se reservó para validación. Ofrece dos voces sintéticas, identificadas como `7001` y `7003`, y salida mono a 24 kHz.

La relevancia actual del modelo reside en su tamaño reducido (apto para despliegue en entornos con recursos limitados) y en su enfoque específico para árabe con diacritización completa, un nicho poco cubierto por los TTS multilingües genéricos. No obstante, el propio autor advierte que no está autorizado para uso con clientes: la cuestión de los derechos sobre las voces sigue abierta y ningún hablante nativo ha superado la puerta de calidad H4.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | no disponible (port de tiny-voca; detalles de la arquitectura no especificados en la model card) |
| Parametros totales | 4.537.867 |
| Parametros activos | no aplica (no es MoE) |
| Longitud de contexto | no disponible |
| Tipos de cuantizacion | no disponible (se distribuyen pesos float32 y exportaciones ONNX) |
| Idiomas soportados | árabe estándar moderno (ar), con entrada diacritizada |
| Licencia | Apache-2.0 (ver NOTICE.md) |
| Formato de pesos | PyTorch (.pt, float32), ONNX (model.onnx, model-optimized.onnx), ONNX del post-filtro Vocos (vocos.onnx, 16,7 MB) |
| Frecuencia de salida | 24 kHz mono |
| Voces | `7001` y `7003` (diseños de voz sintéticos) |
| Pasos de entrenamiento | 35.000 |
| Datos de entrenamiento | 10.828 clips sintéticos generados por VoxCPM2 (de 11.066 generados) |

## Arquitectura y entrenamiento

La model card no detalla la arquitectura interna del modelo más allá de indicar que es un port de tiny-voca, proyecto de código abierto de Muhammed Nazeem bajo licencia Apache-2.0, y que reutiliza el mismo modelo y la misma receta de entrenamiento. Las partes específicas para árabe son nuevas: un front end basado en reglas que transforma texto completamente diacritizado en fonemas, un profesor árabe y un proceso de cribado (screening) específico para árabe. El modelo se entrenó desde cero, sin pesos preentrenados, durante 35.000 pasos.

El corpus de entrenamiento es íntegramente sintético: el profesor VoxCPM2 generó 11.066 clips (aproximadamente 20,06 horas de voz sintética) que superaron todos los controles de cribado; de ellos, 10.828 se usaron para entrenamiento y el resto se descartó por fallos de alineación de fonemas o se reservó para validación. No se menciona en la información disponible el uso de RLHF, DPO ni otras técnicas de alineación. El front end expande por reglas dígitos, números de teléfono, fechas, identificadores de pedido e IBAN antes de la síntesis.

## Capacidades

- Síntesis de voz en árabe estándar moderno a partir de texto completamente diacritizado (con tashkeel).
- Dos voces sintéticas seleccionables: `7001` y `7003`.
- Salida de audio mono a 24 kHz.
- Normalización por reglas de entidades numéricas y alfanuméricas: dígitos, números de teléfono, fechas, identificadores de pedido e IBAN se deletrean mediante el front end.
- Post-filtro opcional de forma de onda (Vocos, `onnx/vocos.onnx`) que mejora el audio sin cambiar el contenido.
- Exportación ONNX optimizada (`model-optimized.onnx`) con la misma salida de audio que el modelo PyTorch.
- No se documentan capacidades de tool calling, agentes, razonamiento multi-paso, visión ni audio de entrada.

## Casos de uso

- Lectura de textos diacritizados en árabe estándar moderno: el modelo convierte texto con tashkeel completo en voz, adecuado para contenidos educativos o religiosos donde la vocalización es obligatoria y el front end basado en reglas garantiza una conversión fonémica determinista.
- Anuncios y avisos con números de teléfono o identificadores: gracias a la expansión por reglas de teléfonos, fechas, IDs de pedido e IBAN, puede generar locuciones de confirmación de pedidos o mensajes de contacto sin preprocesar los datos manualmente.
- Síntesis en dispositivos con recursos muy limitados: con 4,5 millones de parámetros y exportación ONNX de 0,1 GB de repositorio, es viable ejecutarlo en entornos embebidos o de borde donde un TTS de gran tamaño no cabría.
- Pruebas de concepto y prototipos de accesibilidad: para validar flujos de lectura en voz alta en aplicaciones dirigidas a usuarios arabófonos antes de invertir en un TTS comercial.
- Generación de audio de relleno en pipelines de datos: al ser un modelo pequeño y rápido, puede producir clips sintéticos para experimentos de aumento de datos o pruebas de integración de sistemas de voz.
- Evaluación comparativa de TTS árabe: sirve como línea base ligera frente a modelos multilingües de mayor tamaño en experimentos de investigación sobre síntesis en árabe.
- No debe usarse en producción orientada a clientes: el propio autor lo desaconseja explícitamente por la cuestión abierta de derechos de voz y la falta de validación por hablantes nativos.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible. La model card incluye un archivo `evaluation.json` con las métricas por voz y desglose por tipo, pero sus valores no se recogen en la información proporcionada.

## Requisitos de hardware

- VRAM estimada para inferencia: no disponible de forma explícita; con 4,5 millones de parámetros en float32 el checkpoint ocupa del orden de decenas de MB, por lo que la inferencia cabe holgadamente en cualquier GPU consumer.
- GPU recomendadas: cualquier GPU consumer moderna es suficiente; no se especifican modelos concretos en la información disponible.
- Cabe en GPU consumer: sí, por el reducido tamaño del modelo (repositorio total de 0,1 GB).
- Opciones de despliegue: PyTorch (checkpoint `.pt`), ONNX Runtime (`model.onnx` y `model-optimized.onnx`), y el paquete Python `tiny_voca` con la CLI `tiny-voca-speak`. No se mencionan vLLM, llama.cpp, Ollama ni TGI (no aplicables a un modelo TTS de este tipo).
- Latencia y throughput: no disponibles en la información proporcionada.

## Comparativa con modelos similares

| Modelo | Parámetros | Idiomas | Salida | Licencia | Notas |
|---|---|---|---|---|---|
| tiny-voca-ar v0.2.1 | 4.537.867 | árabe (MSA) | 24 kHz mono | Apache-2.0 | Port árabe de tiny-voca; dos voces; entrenado desde cero con datos sintéticos |
| tiny-voca (original) | no disponible | no disponible | no disponible | Apache-2.0 | Proyecto upstream de Muhammed Nazeem; misma arquitectura y receta |
| VoxCPM2 | no disponible | no disponible | no disponible | no disponible | Profesor usado para generar los clips de entrenamiento |

No se dispone de datos de benchmarks ni de especificaciones completas de los modelos comparables en la información proporcionada, por lo que no es posible una comparación cuantitativa de rendimiento.

## Limitaciones y advertencias

- No autorizado para uso con clientes: el autor indica explícitamente que la cuestión de los derechos sobre las voces está abierta.
- Sin validación de hablantes nativos: ningún hablante nativo ha superado la puerta de calidad H4, según la model card.
- Entrada restringida: requiere texto completamente diacritizado en árabe estándar moderno; el rendimiento con texto sin tashkeel no está documentado.
- Datos de entrenamiento sintéticos: el corpus procede íntegramente de un modelo profesor (VoxCPM2), lo que puede introducir artefactos o sesgos propios de la voz sintética del profesor.
- Solo dos voces: la variedad de timbres es muy limitada.
- Riesgo de alucinación o errores de pronunciación: no se documentan métricas de inteligibilidad ni de naturalidad en la información disponible.
- Licencia Apache-2.0: permite uso comercial según la licencia, pero la advertencia del autor sobre derechos de voz prevalece como caveat práctico para producción.
- Sin soporte documentado de otras lenguas, tool calling, agentes ni modalidades adicionales.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/abdullah/tiny-voca-ar-v2
- Dataset de entrenamiento: https://huggingface.co/datasets/abdullah/tiny-voca-ar-v2-r3
- Proyecto upstream tiny-voca: https://github.com/n4ze3m/tiny-voca
- Modelo profesor VoxCPM2: https://huggingface.co/openbmb/VoxCPM2
