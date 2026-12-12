# dealignai/Qwen3.8-Flash-Next-ABLITERATED-FP8

## Resumen

El repositorio `dealignai/Qwen3.8-Flash-Next-ABLITERATED-FP8` es un contenedor de redirección publicado por el usuario dealignai. No aloja pesos utilizables: la model card indica explícitamente que el contenido se ha movido a `dealignai/Qwen3.8-Flash-Next-UNCENSORED-FP8` y que los ficheros de este repositorio han sido eliminados. Se conserva únicamente para no romper enlaces antiguos.

El modelo del que deriva es un derivado del checkpoint base `Qwen/Qwen3.8-Flash-Next-FP8`, según el campo `base_model` del repositorio. La metadata de safetensors registra 179.999.981.459 parámetros totales y un tamaño de repositorio de 227,2 GB, coherente con un modelo de aproximadamente 180 mil millones de parámetros en formato FP8. La librería declarada es MLX, lo que apunta a inferencia sobre hardware Apple Silicon.

La relevancia práctica de esta ficha es limitada: al no haber pesos descargados en el repositorio y al tratarse de una variante modificada por un tercero (con las etiquetas «abliterated» y «uncensored» en la denominación), cualquier evaluación de calidad, seguridad o licencia debe hacerse sobre el repositorio de destino o sobre el modelo original de Qwen. No se dispone de información sobre arquitectura interna, dataset de entrenamiento ni resultados de benchmarks en la información proporcionada.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | no disponible (derivado de Qwen/Qwen3.8-Flash-Next-FP8; familia Qwen, detalles no confirmados en la informacion disponible) |
| Parametros totales | 179.999.981.459 (~180 B) |
| Parametros activos | no disponible |
| Longitud de contexto | no disponible |
| Tipos de cuantizacion | FP8 (según el sufijo del nombre y el modelo base); no se detallan otras variantes |
| Idiomas soportados | no disponible |
| Licencia | apache-2.0 |
| Formato de pesos | safetensors (metadata del repo); librería declarada mlx; ficheros eliminados del repositorio actual |

## Arquitectura y entrenamiento

No hay información en la documentación proporcionada sobre la arquitectura interna del modelo (tipo de transformer, uso de mezcla de expertos, mecanismos de atención o estrategias de decodificación). El nombre del checkpoint base, `Qwen3.8-Flash-Next-FP8`, sugiere una variante de la familia Qwen3.8 en precisión FP8, pero no se confirma en la información disponible ni el número de capas, ni la dimensión oculta, ni la composición del dataset de preentrenamiento.

Tampoco se documenta el proceso de alineación (RLHF, DPO u otras técnicas), el volumen de tokens de entrenamiento ni las modificaciones aplicadas por el autor del derivado. La etiqueta «ABLITERATED» en el nombre alude a una técnica de modificación de pesos orientada a eliminar comportamientos de rechazo, pero no se aporta metodología, datos ni validación alguna en la model card, que se limita a un aviso de redirección.

## Capacidades

- No se documentan capacidades específicas en la información disponible.
- Por herencia del pipeline declarado (`text-generation`), se asume generación de texto, sin confirmación de otras modalidades.
- Soporte de tool calling o function calling: no disponible.
- Soporte de agentes o razonamiento multi-paso: no disponible.
- Capacidades multilingües: no disponible (el campo de idiomas está vacío).
- Capacidades especiales (modo thinking, visión, audio): no disponible.
- El repositorio actual no contiene pesos, por lo que ninguna capacidad es verificable a partir de estos ficheros.

## Casos de uso

- Migración de enlaces: el único uso directo de este repositorio es servir de redirección desde integraciones antiguas hacia `dealignai/Qwen3.8-Flash-Next-UNCENSORED-FP8`, actualizando las referencias en scripts de descarga o pipelines de CI.
- Auditoría de procedencia: un equipo de cumplimiento puede usar la metadata (base_model, licencia, tamaño) para rastrear el origen de un artefacto ya desplegado y decidir si sustituye el checkpoint por el modelo original de Qwen.
- Evaluación de inferencia en Apple Silicon: dado que la librería declarada es MLX y el tamaño es de unos 180 B en FP8, un equipo con hardware Apple de gama alta puede usar el repositorio de destino para medir viabilidad de despliegue local, sabiendo que 227 GB de pesos requieren almacenamiento y memoria unificada muy superiores a los de un equipo de consumo estándar.
- Reproducción de experimentos previos: si un artículo o informe cita este identificador concreto, la redirección permite recuperar el artefacto equivalente y mantener la trazabilidad de la cita.
- Gestión de artefactos internos: un mirror corporativo puede marcar este repositorio como obsoleto y apuntar al nuevo, evitando descargas fallidas en entornos con caché de modelos.
- Formación y revisión de riesgos: sirve como caso práctico para explicar en un equipo por qué conviene fijar revisiones (commits) concretas y verificar que un repositorio contiene realmente los pesos antes de integrarlo en producción.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la información disponible.

## Requisitos de hardware

- VRAM estimada: con ~180 B de parámetros en FP8, el peso de los tensores ronda los 180 GB; el tamaño de repositorio de 227,2 GB incluye overhead de ficheros. Se requiere memoria suficiente para pesos más caché KV, cuyo tamaño depende de la longitud de contexto (no disponible).
- GPU recomendadas: no disponible en la información proporcionada. Por volumen de memoria, un despliegue en GPU exigiría múltiples aceleradores de clase数据中心 (A100/H100 de 80 GB en número suficiente) o alternativas equivalentes; no se confirma compatibilidad.
- GPU de consumo: no cabe en tarjetas de consumo convencionales (24 GB o menos) sin cuantización adicional agresiva, que no se documenta.
- Opciones de despliegue: la librería declarada es MLX, orientada a Apple Silicon; no se documenta soporte para vLLM, llama.cpp, Ollama o TGI en este repositorio. Al no haber pesos, ninguna de estas opciones es aplicable directamente aquí.
- Latencia y throughput: no disponible.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Licencia | Estado del repositorio |
|---|---|---|---|---|
| dealignai/Qwen3.8-Flash-Next-ABLITERATED-FP8 (este) | ~180 B | no disponible | apache-2.0 | Solo redirección, sin pesos |
| dealignai/Qwen3.8-Flash-Next-UNCENSORED-FP8 | no confirmado (destino de la redirección) | no disponible | no confirmado | Activo según la model card |
| Qwen/Qwen3.8-Flash-Next-FP8 | no confirmado (modelo base declarado) | no disponible | no confirmado | Repositorio original de referencia |

No se dispone de datos de rendimiento ni de especificaciones detalladas de los modelos comparados en la información proporcionada, por lo que no es posible establecer una comparación cuantitativa.

## Limitaciones y advertencias

- El repositorio no contiene pesos: cualquier intento de descarga o carga fallará. Hay que usar el repositorio de destino.
- Se trata de un derivado de terceros, no del modelo oficial de Qwen; la licencia apache-2.0 declarada debe verificarse también en el repositorio de destino y en el modelo base.
- La denominación «abliterated» y «uncensored» implica modificaciones orientadas a reducir los rechazos del modelo; esto puede aumentar el riesgo de contenido dañino, sesgado o inexacto y complica el cumplimiento en entornos regulados.
- No hay información sobre sesgos, tasas de alucinación ni evaluación de seguridad del derivado.
- El campo de idiomas está vacío, por lo que no se garantiza un comportamiento multilingüe concreto.
- La metadata de fecha de creación (2026-08-27) y actualización (2026-11-03) debe contrastarse con el repositorio de destino antes de fijar una revisión en producción.
- No se documentan requisitos de hardware, contexto ni cuantizaciones alternativas, lo que impide planificar capacidad con rigor a partir de esta ficha.

## Enlaces

- Repositorio de Hugging Face (redirección): https://huggingface.co/dealignai/Qwen3.8-Flash-Next-ABLITERATED-FP8
- Repositorio de destino: https://huggingface.co/dealignai/Qwen3.8-Flash-Next-UNCENSORED-FP8
- Modelo base declarado: https://huggingface.co/Qwen/Qwen3.8-Flash-Next-FP8
