# mahwizzzz/Zabar-Mini

## Resumen

Zabar-Mini es un modelo publicado en Hugging Face por el usuario mahwizzzz, orientado a la diacritización del urdu (tarea conocida como *zabar* en la tradición ortográfica urdu, de ahí el nombre). El modelo se distribuye en formato ONNX bajo una licencia propia denominada `zabar-mini-model-license` y está etiquetado con el idioma `ur`, lo que lo sitúa como una herramienta especializada y monolingüe.

La información pública disponible es muy limitada: el repositorio aparece con 0 descargas y 0 likes, sin pipeline declarado ni model card accesible, y con acceso restringido (gated) que exige aceptar condiciones en Hugging Face. El tamaño del repositorio figura como 0.0 GB, lo que sugiere que los pesos no están subidos o que la información de tamaño no se ha actualizado.

Por tanto, esta ficha recoge únicamente los metadatos verificables del repositorio. Cualquier dato sobre arquitectura, número de parámetros, contexto o entrenamiento debe considerarse no disponible hasta que el autor publique una model card o los pesos sean accesibles.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | no disponible |
| Parametros totales | no disponible |
| Parametros activos | no disponible (no consta que sea MoE) |
| Longitud de contexto | no disponible |
| Tipos de cuantizacion | no disponible (formato ONNX; cuantizaciones concretas no especificadas) |
| Idiomas soportados | urdu (ur) |
| Licencia | zabar-mini-model-license (licencia propia, acceso gated) |
| Formato de pesos | ONNX |

## Arquitectura y entrenamiento

No se ha publicado información sobre la arquitectura del modelo (transformer, MoE, híbrido u otra), el número de parámetros, la composición del dataset de entrenamiento ni si se aplicaron técnicas de alineación como RLHF o DPO. La única pista técnica es el formato de distribución: ONNX, lo que indica que el modelo está pensado para inferencia portable mediante ONNX Runtime, potencialmente en entornos sin GPU o en despliegues ligeros.

La tarea declarada (diacritización del urdu) implica un modelo de etiquetado a nivel de carácter o token que añade marcas diacríticas al texto urdu, que habitualmente se escribe sin ellas. No obstante, se desconoce si el modelo se entrena desde cero o es un ajuste fino de un modelo base, y no hay datos sobre el volumen de tokens de entrenamiento ni sobre el corpus utilizado.

## Capacidades

- Diacritización de texto en urdu: la única capacidad declarada mediante las etiquetas del repositorio.
- Procesamiento monolingüe: el modelo está etiquetado únicamente para el idioma `ur`.
- Inferencia en formato ONNX: compatible con ONNX Runtime y herramientas de despliegue que acepten este formato.
- Generación de texto general, razonamiento, código, matemáticas, visión, tool calling, agentes o capacidades multilingües: no disponibles según la información pública.

## Casos de uso

- Preprocesado lingüístico para PLN en urdu: añadir diacríticos a corpus sin vocalizar antes de tareas posteriores como análisis morfológico o síntesis de voz, donde la vocalización mejora la pronunciación.
- Síntesis de voz (TTS) en urdu: la diacritización reduce ambigüedad en la pronunciación, por lo que el modelo puede actuar como etapa previa a un motor TTS.
- Normalización de texto para publicación editorial: restaurar diacríticos en textos urdu para ediciones didácticas o materiales de aprendizaje del idioma.
- Enseñanza del urdu: generar versiones vocalizadas de textos para estudiantes que aún no dominan la lectura sin diacríticos.
- Búsqueda y recuperación de información: mejorar la coincidencia entre consultas vocalizadas y documentos sin vocalizar mediante una capa de normalización.
- Pipelines de OCR post-procesado: enriquecer texto urdu extraído de imágenes con diacríticos para mejorar su legibilidad y su procesamiento posterior.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la información disponible.

## Requisitos de hardware

- VRAM estimada: no disponible, al desconocerse el número de parámetros.
- GPU recomendadas: no disponible.
- Compatibilidad con GPU de consumo: no determinable sin datos de tamaño; el formato ONNX permite ejecución en CPU.
- Opciones de despliegue: ONNX Runtime es la vía natural dada la distribución en ONNX; otras opciones (vLLM, llama.cpp, Ollama, TGI) no están confirmadas.
- Latencia y throughput: no disponibles.

## Comparativa con modelos similares

No disponible. No se han identificado en la información proporcionada modelos comparables de diacritización del urdu con los que establecer una comparación fiable de parámetros, contexto, rendimiento o licencia.

## Limitaciones y advertencias

- Acceso restringido (gated): es necesario aceptar las condiciones en Hugging Face antes de descargar el modelo.
- Licencia propia (`zabar-mini-model-license`): deben revisarse los términos antes de cualquier uso comercial, ya que no es una licencia estándar tipo Apache o MIT.
- Ausencia de model card: no hay documentación sobre entrenamiento, sesgos o evaluación, lo que dificulta validar su calidad.
- Monolingüe: solo cubre urdu; no es utilizable para otras lenguas.
- Riesgo de alucinación y de diacritización incorrecta: sin datos de evaluación no puede medirse la tasa de error en la asignación de diacríticos.
- Repositorio sin tracción: 0 descargas y 0 likes, sin evidencia de uso en producción ni validación por la comunidad.
- Tamaño del repositorio reportado como 0.0 GB: conviene verificar que los pesos estén realmente disponibles tras aceptar el acceso.

## Enlaces

- Hugging Face: https://huggingface.co/mahwizzzz/Zabar-Mini
