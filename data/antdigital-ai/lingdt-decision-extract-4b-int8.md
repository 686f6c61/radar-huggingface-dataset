# antdigital-ai/LingDT-Decision-Extract-4B-INT8

## Resumen

LingDT-Decision-Extract-4B-INT8 es un modelo publicado por antdigital-ai en Hugging Face bajo licencia Apache 2.0. Por su nombre, se trata de un modelo de 4.000 millones de parámetros orientado a la extracción de decisiones ("Decision-Extract") y distribuido en formato cuantizado a 8 bits (INT8). El repositorio no incluye model card descriptiva ni documentación técnica más allá de la declaración de licencia.

La información disponible en la ficha de Hugging Face es mínima: no se especifican arquitectura, longitud de contexto, idiomas soportados, tipos de cuantización adicionales ni formato de pesos. El modelo registra 0 descargas y 0 likes en el momento de la consulta, y su fecha de creación y actualización es el 25 de diciembre de 2026. No se ha publicado información sobre benchmarks, datos de entrenamiento ni casos de uso previstos.

Dada la ausencia de documentación, esta ficha recoge únicamente los datos verificables del repositorio y marca explícitamente como "no disponible" todo aquello que el autor no ha hecho público. Cualquier evaluación de idoneidad para producción debería basarse en pruebas propias sobre el checkpoint.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | no disponible |
| Parametros totales | 4B (según el nombre del modelo) |
| Parametros activos | no disponible (no se indica que sea MoE) |
| Longitud de contexto | no disponible |
| Tipos de cuantizacion | INT8 (según el nombre del modelo); no se detallan otros formatos |
| Idiomas soportados | no disponible |
| Licencia | Apache 2.0 |
| Formato de pesos | no disponible (no se especifica si safetensors, GGUF u otro) |

## Arquitectura y entrenamiento

No se ha publicado información sobre la arquitectura del modelo. El nombre sugiere un transformer de 4.000 millones de parámetros, pero no se confirma el tipo de atención, la presencia de capas MoE, ni si emplea técnicas híbridas o de atención lineal. Tampoco se documenta el proceso de cuantización a INT8: no se indica si es post-entrenamiento (PTQ), consciente de cuantización (QAT) o con qué esquema (por canal, por grupo, etc.).

No hay datos sobre el corpus de entrenamiento, el número de tokens procesados, la composición del dataset, ni si se aplicaron etapas de ajuste supervisado, RLHF o DPO. Tampoco se describen innovaciones técnicas como decodificación especulativa o modos de razonamiento extendido. Toda esta sección queda como no disponible.

## Capacidades

- Generación de texto y extracción de decisiones: el nombre del modelo sugiere especialización en tareas de extracción estructurada de decisiones, aunque no se documenta el formato de salida ni el esquema de entrada.
- Razonamiento, código, matemáticas y visión: no disponible.
- Soporte de tool calling / function calling: no disponible.
- Soporte de agentes y razonamiento multi-paso: no disponible.
- Capacidades multilingües: no disponible.
- Capacidades especiales (modo thinking, visión, audio): no disponible.

## Casos de uso

- Extracción de decisiones en documentos: el modelo podría emplearse para identificar y estructurar decisiones registradas en actas, correos o informes, si su especialización coincide con el nombre del checkpoint. Requiere validación previa con muestras propias.
- Procesamiento de flujos de aprobación: integrado en un pipeline que reciba texto de reuniones o tickets y devuelva la decisión tomada, siempre que se confirme el formato de salida esperado.
- Análisis de registros de auditoría: extracción de decisiones y responsables a partir de logs textuales, con verificación humana posterior.
- Clasificación de resoluciones en atención al cliente: si el modelo responde a instrucciones, podría etiquetar la decisión final de una conversación; no hay evidencia publicada de ello.
- Preprocesado para sistemas RAG: usar el modelo como extractor de campos estructurados antes de indexar documentos en una base vectorial.
- Despliegue en entornos con VRAM limitada: al estar cuantizado a INT8, un modelo de 4B ocupa aproximadamente 4 GB de pesos, lo que permite ejecutarlo en GPUs de consumo; la idoneidad real depende de la arquitectura no documentada.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la información disponible.

## Requisitos de hardware

- VRAM estimada para inferencia: aproximadamente 4 GB solo para pesos en INT8, más overhead de activaciones y KV cache (no cuantificado en la documentación). Estimación orientativa de 6-8 GB en total para contextos moderados.
- GPU recomendadas: no disponible. Por tamaño, cabría en RTX 3060 12 GB, RTX 4070, RTX 4090, A10, L4, A100 y H100, siempre que la arquitectura sea compatible con los kernels disponibles.
- Cabe en GPU de consumo: previsiblemente sí, en modelos con 8 GB o más de VRAM, sujeto a verificación.
- Opciones de despliegue: no disponible. No se confirma compatibilidad con vLLM, llama.cpp, Ollama o TGI; el formato de pesos no está especificado.
- Latencia y throughput estimados: no disponible.

## Comparativa con modelos similares

No disponible. No se han identificado en la información proporcionada modelos comparables de la misma categoría (extracción de decisiones, 4B, INT8) ni datos de rendimiento que permitan una comparación rigurosa.

## Limitaciones y advertencias

- Ausencia total de model card: no hay documentación sobre arquitectura, entrenamiento, datos ni evaluación, lo que impide valorar sesgos, alucinación o robustez.
- Riesgo de alucinación: no evaluado; sin benchmarks ni ejemplos, no puede asumirse fiabilidad en extracción estructurada.
- Idiomas soportados desconocidos: no se garantiza cobertura multilingüe ni siquiera del inglés.
- Longitud de contexto desconocida: no se puede planificar el truncado de documentos largos.
- Formato de pesos no especificado: la integración con frameworks de inferencia requiere inspeccionar el repositorio antes de desplegar.
- Licencia Apache 2.0: permite uso comercial y modificación, con obligación de incluir aviso de licencia y cambios; no hay restricciones adicionales conocidas.
- Repositorio sin tracción: 0 descargas y 0 likes; no hay evidencia de uso en producción ni de mantenimiento activo.
- Cuantización INT8: puede degradar la precisión frente al modelo original en tareas sensibles; no se documenta la pérdida de calidad.

## Enlaces

- Hugging Face: https://huggingface.co/antdigital-ai/LingDT-Decision-Extract-4B-INT8
