# Aivis-Project/marine-plus-models

## Resumen

"Aivis-Project/marine-plus-models" es un repositorio de ficheros de modelo derivados de "sbintuitions/modernbert-ja-30m", publicados por Aivis-Project para su uso interno dentro de la aplicación "marine-plus", disponible en el repositorio de GitHub de su autor (tsukumijima/marine-plus). No se trata de un modelo entrenado desde cero por este proyecto, sino de variantes cuantizadas y empaquetadas del modelo base japonés ModernBERT-ja de 30 millones de parámetros, distribuidas en formatos ONNX y safetensors.

El modelo base es un encoder de la familia ModernBERT especializado en japonés, con arquitectura transformer de atención bidireccional y una ventana de contexto amplia propia de la familia ModernBERT. El repositorio ocupa aproximadamente 0,5 GB y su licencia propia ("aivis-project-asset-license-1.0") impone restricciones distintas de las de código abierto convencional, por lo que cualquier uso debe revisarse con cuidado.

Su relevancia práctica es limitada fuera del proyecto "marine-plus": la model card indica explícitamente que los ficheros están pensados para ser consumidos por esa herramienta y recomienda no cargarlos directamente. Aun así, resulta un ejemplo de cómo se empaquetan modelos pequeños de procesamiento de texto en japonés para aplicaciones de escritorio o locales con varios backends (ONNX y safetensors).

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer encoder (familia ModernBERT), derivado de sbintuitions/modernbert-ja-30m |
| Parametros totales | Aproximadamente 30 millones (segun el nombre del modelo base) |
| Parametros activos | No aplica (no es MoE) |
| Longitud de contexto | No disponible en la informacion proporcionada |
| Tipos de cuantizacion | Variantes cuantizadas presentes en el repo (la etiqueta indica "base_model:quantized"); el detalle de cuantizaciones exactas no esta disponible |
| Idiomas soportados | Japones (ja) |
| Licencia | aivis-project-asset-license-1.0 (licencia "other", distinta de open source estandar) |
| Formato de pesos | ONNX y safetensors |

## Arquitectura y entrenamiento

El modelo base, "sbintuitions/modernbert-ja-30m", pertenece a la familia ModernBERT adaptada al japonés por SB Intuitions, con 30 millones de parámetros. Los ficheros publicados en este repositorio no documentan un entrenamiento propio: son artefactos derivados del modelo base, preparados y cuantizados por Aivis-Project para su consumo desde "marine-plus". No se dispone en la información proporcionada de datos sobre tokens de entrenamiento, composición del dataset, técnicas de alineación (RLHF, DPO) ni innovaciones internas de la arquitectura.

## Capacidades

- Procesamiento de texto en japonés (modelo encoder, orientado a tareas de comprensión: clasificación, extracción de características y embeddings).
- Generación de texto: no aplica de forma fiable; ModernBERT es un encoder bidireccional, no un modelo causal de generación.
- Soporte de tool calling / function calling: no documentado.
- Soporte de agentes y razonamiento multi-paso: no documentado.
- Capacidades multilingües: limitadas al japonés según la etiqueta de idioma.
- Detección/derivación: los ficheros están destinados al uso interno de la herramienta "marine-plus".

## Casos de uso

- Integración en la aplicación "marine-plus": el caso de uso previsto por el autor es cargar estos modelos desde esa herramienta; no se recomienda su uso directo fuera de ella según la propia model card.
- Procesamiento de texto japonés en local con ONNX: al distribuirse en formato ONNX, puede usarse en entornos sin GPU o con aceleración por CPU para tareas de clasificación o extracción de características en japonés.
- Análisis de texto japonés en aplicaciones de escritorio o embebidas: su tamaño de 30M de parámetros permite despliegue ligero junto a herramientas como "marine-plus".
- Extracción de embeddings japoneses: un encoder ModernBERT de 30M puede emplearse para similitud semántica o clustering de texto japonés, siempre que la licencia y el proyecto lo permitan.
- Prototipado de pipelines NLP en japonés: útil como modelo pequeño de referencia para validar flujos ONNX/safetensors.
- Evaluación comparativa de cuantizaciones: al incluir variantes cuantizadas, sirve para medir el impacto de la cuantización en ensambladores encoder japoneses.
- Integración experimental en sistemas de búsqueda semántica en japonés de bajo consumo, sujeto a la licencia aivis-project-asset-license-1.0.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible.

## Requisitos de hardware

- VRAM estimada para inferencia: muy reducida; un encoder de 30M de parámetros ocupa del orden de decenas de MB en fp32 y menos en cuantizaciones (cifra exacta no disponible).
- GPU recomendadas: cualquier GPU moderna puede ejecutarlo; no se requiere GPU.
- ¿Cabe en consumer GPU?: sí, en cualquier GPU de consumo y también en CPU.
- Opciones de despliegue: ONNX Runtime (por el formato ONNX incluido), Transformers con safetensors y frameworks compatibles con ModernBERT según disponibilidad.
- Latencia y throughput estimados: no disponibles.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Rendimiento | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| Aivis-Project/marine-plus-models | ~30M | No disponible | No disponible | aivis-project-asset-license-1.0 | Hugging Face (0 descargas) |
| sbintuitions/modernbert-ja-30m | 30M | No disponible | No disponible | No disponible | Hugging Face (modelo base) |
| ModernBERT encoder en inglés (no japonés) | Varios (rango disponible) | No disponible | No disponible | MIT (no aplica al modelo japonés) | Hugging Face |

No se conoce un conjunto de comparativas publicado para este repositorio; los datos de rendimiento no están disponibles.

## Limitaciones y advertencias

- No es un modelo entrenado desde cero: depende por completo de "sbintuitions/modernbert-ja-30m".
- Licencia restrictiva: "aivis-project-asset-license-1.0" no es una licencia open source estándar; el uso comercial o redistribución requiere revisar sus términos.
- La model card desaconseja cargar los ficheros directamente y recomienda usar "marine-plus".
- Repositorio reciente (diciembre de 2026) con 0 descargas y 0 likes: ecosistema y soporte limitados.
- Riesgo de alucinación: al ser un encoder, no está pensado para generación libre; no apto como modelo conversacional.
- Cobertura lingüística restringida al japonés.
- No hay benchmarks públicos ni contexto documentado, lo que dificulta evaluar su calidad objetivamente.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/Aivis-Project/marine-plus-models
- Licencia: https://huggingface.co/Aivis-Project/marine-plus-models/blob/main/LICENSE.md
- Proyecto marine-plus (GitHub): https://github.com/tsukumijima/marine-plus
- Modelo base: sbintuitions/modernbert-ja-30m (referenciado en la model card; enlace exacto no proporcionado)
