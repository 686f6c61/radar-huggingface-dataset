# botnick/Srida-v2-Qwen4-35B-TH-Uncensored-GGUF

## Resumen

Srida v2 · Qwen4-35B-A3B · TH · Uncensored · GGUF es una cuantización en formato GGUF de un ajuste fino del modelo Qwen4-35B-A3B, orientada al idioma tailandés y publicada por el usuario botnick. El modelo parte de OpenUncensored/Qwen4-35B-A3B-Uncensored (una variante sin censura del Qwen4-35B-A3B) y de la cuantización tailandesa centillex/Qwen4-35B-A3B-TH-GGUF, combinando ambos linajes para producir una versión conversacional en tailandés sin los filtros de rechazo habituales. La arquitectura es de tipo MoE (mezcla de expertos), con 35B parámetros totales y 3B activos por token, según se deduce del sufijo A3B del nombre.

La relevancia de esta ficha es limitada en el momento de su publicación: el repositorio se creó el 9 de diciembre de 2026 y, según la propia model card, los archivos aún se estaban subiendo y no debían descargarse. No hay pipeline declarado, cero descargas y cero likes, y la model card no incluye tablas de benchmarks, instrucciones de uso ni detalles de entrenamiento. Todo lo que se puede afirmar con rigor procede de los metadatos del repositorio y del nombre del modelo base.

Por tanto, esta ficha debe leerse como una evaluación preliminar de un artefacto en construcción. Los datos técnicos que no aparecen en la información disponible se marcan explícitamente como "no disponible", y las estimaciones de hardware se basan en el tamaño declarado (35B totales, 3B activos) y en el formato GGUF, no en mediciones publicadas por el autor.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | MoE (mezcla de expertos), derivada de Qwen4-35B-A3B; detalles de capas y atención no disponibles |
| Parametros totales | 35B (según nombre del modelo) |
| Parametros activos | 3B (según sufijo A3B del nombre) |
| Longitud de contexto | no disponible |
| Tipos de cuantizacion | GGUF (niveles concretos no disponibles); el autor publica además variantes FP8 y NVFP4 en repositorios separados |
| Idiomas soportados | tailandés (th), inglés (en) |
| Licencia | Apache 2.0 |
| Formato de pesos | GGUF |

## Arquitectura y entrenamiento

El modelo es una mezcla de expertos (MoE) con 35B parámetros totales y 3B activos por token, heredada del Qwen4-35B-A3B. La model card no documenta el número de expertos, la dimensión oculta, el número de capas ni el mecanismo de atención; tampoco detalla si el ajuste fino incluyó RLHF, DPO u otra fase de alineación. El linaje declarado combina OpenUncensored/Qwen4-35B-A3B-Uncensored (ajuste sin censura) con centillex/Qwen4-35B-A3B-TH-GGUF (adaptación al tailandés), lo que sugiere un proceso de fusión o ajuste sucesivo orientado a preservar el tailandés y eliminar los rechazos de seguridad.

No se dispone de información sobre el volumen de tokens de entrenamiento, la composición del dataset, el uso de datos sintéticos ni las técnicas de destilación o decodificación especulativa. El autor anuncia que la model card completa, con tablas de benchmarks y guía de uso, se publicará "pronto", pero en el momento de redactar esta ficha no está disponible.

## Capacidades

- Generación de texto conversacional en tailandés e inglés, según los idiomas declarados.
- Razonamiento y respuesta multi-turno: capacidad esperable por herencia del modelo base Qwen4, aunque no verificada en la información disponible.
- Generación de código: no confirmada explícitamente para este ajuste; el modelo base Qwen4 es de propósito general.
- Tool calling / function calling: no disponible en la información proporcionada.
- Soporte de agentes y razonamiento multi-paso: no disponible.
- Modo "uncensored": el ajuste elimina total o parcialmente los filtros de rechazo del modelo original, lo que permite respuestas a peticiones que el modelo base rechazaría.
- Capacidades multimodales (visión, audio): no disponibles; el nombre no indica modalidad adicional.

## Casos de uso

- Asistencia conversacional en tailandés: el modelo está adaptado específicamente a este idioma, por lo que puede emplearse en chatbots de atención al cliente para usuarios tailandeses, con la salvedad de que la ausencia de censura exige filtros propios en producción.
- Investigación sobre alineación y seguridad: al ser una variante "uncensored", resulta útil para estudiar el comportamiento de modelos sin filtros de rechazo y para evaluar mecanismos de mitigación externos.
- Generación de contenido creativo sin restricciones temáticas: escritura de ficción, guiones o material editorial que el modelo base rechazaría por políticas de contenido.
- Despliegue local en hardware de consumo: al estar en GGUF y tener solo 3B parámetros activos, puede ejecutarse con llama.cpp u Ollama en equipos con GPU de gama alta para consumidor, aunque el peso total de 35B condiciona la VRAM necesaria.
- Traducción y adaptación tailandés-inglés: el linaje bilingüe permite tareas de traducción, aunque no hay benchmarks publicados que cuantifiquen su calidad.
- Prototipado rápido de aplicaciones en tailandés: la licencia Apache 2.0 facilita su integración en productos comerciales sin las restricciones de licencias copyleft.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la información disponible. La model card indica explícitamente que las tablas de medición se publicarán más adelante.

## Requisitos de hardware

- VRAM estimada para inferencia: con 35B parámetros totales, una cuantización Q4_K_M ocuparía aproximadamente 20-22 GB de VRAM; Q5_K_M en torno a 24-26 GB; Q8_0 cerca de 37 GB. Estas cifras son estimaciones basadas en el tamaño, no mediciones del autor.
- GPU recomendadas: para cuantizaciones Q4/Q5, una RTX 4090 (24 GB) o RTX 5090 (32 GB) pueden ser suficientes; para Q8 o FP16 se requiere A100 40/80 GB, H100 o varias GPU.
- Cabe en GPU de consumo: sí, en cuantizaciones Q4 o inferiores y con GPU de 24 GB o más, siempre que el contexto utilizado no sea muy largo.
- Opciones de despliegue: llama.cpp, Ollama, LM Studio y servidores compatibles con GGUF; las variantes FP8 y NVFP4 del autor están pensadas para vLLM y TensorRT-LLM respectivamente.
- Latencia y throughput: no disponibles. Con 3B parámetros activos se espera un throughput notablemente superior al de un modelo denso de 35B, pero no hay cifras publicadas.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Licencia | Disponibilidad |
|---|---|---|---|---|
| Srida v2 Qwen4-35B-A3B TH Uncensored GGUF | 35B totales / 3B activos | no disponible | Apache 2.0 | Repositorio en construcción |
| OpenUncensored/Qwen4-35B-A3B-Uncensored | 35B totales / 3B activos | no disponible | no disponible | Hugging Face |
| centillex/Qwen4-35B-A3B-TH-GGUF | 35B totales / 3B activos | no disponible | no disponible | Hugging Face |
| Qwen4-35B-A3B (base) | 35B totales / 3B activos | no disponible | Apache 2.0 | Hugging Face |

No se dispone de datos de rendimiento comparativo entre estos modelos en la información proporcionada.

## Limitaciones y advertencias

- Repositorio incompleto: la model card advierte de que los archivos aún se están subiendo y que no deben descargarse todavía; el artefacto puede estar corrupto o incompleto.
- Ausencia de censura: el ajuste elimina los filtros de rechazo, lo que implica riesgo de generar contenido dañino, ilegal o sesgado; en producción es imprescindible añadir capas de moderación propias.
- Riesgo de alucinación: no cuantificado por el autor; al ser un ajuste fino sobre un modelo de 35B, el riesgo es comparable al del modelo base, pero no hay evaluaciones publicadas.
- Idiomas limitados: solo tailandés e inglés declarados; el rendimiento en castellano no está garantizado.
- Contexto desconocido: se desconoce la ventana de contexto real, lo que impide planificar aplicaciones con documentos largos.
- Licencia: Apache 2.0 permite uso comercial, pero el modelo base y los linajes intermedios podrían tener condiciones adicionales no reflejadas en los metadatos.
- Sin benchmarks ni instrucciones de uso: no hay evidencia publicada de calidad, por lo que no se recomienda su adopción en producción sin una evaluación propia.

## Enlaces

- Repositorio GGUF: https://huggingface.co/botnick/Srida-v2-Qwen4-35B-TH-Uncensored-GGUF
- Variante FP8: https://huggingface.co/botnick/Srida-v2-Qwen4-35B-TH-Uncensored-FP8
- Variante NVFP4: https://huggingface.co/botnick/Srida-v2-Qwen4-35B-TH-Uncensored-NVFP4
- Versión v1: https://huggingface.co/botnick/Srida-v1-Qwen4-35B-TH-Uncensored
- Modelo base sin censura: https://huggingface.co/OpenUncensored/Qwen4-35B-A3B-Uncensored
- Cuantización tailandesa de referencia: https://huggingface.co/centillex/Qwen4-35B-A3B-TH-GGUF
- Licencia del modelo base: https://huggingface.co/Qwen/Qwen4-35B-A3B/blob/main/LICENSE
