# g-oQ/Muse-Glimmer-1.5-30B-oQ2e

## Resumen

Muse-Glimmer-1.5-30B-oQ2e es una cuantización mixta del modelo multimodal Muse-Glimmer-1.5-30B, publicada por el usuario g-oQ mediante la herramienta oQ (oMLX v0.8.7) del proyecto omlx. El checkpoint original pertenece a meta-models y combina un modelo de lenguaje de 27.855B parámetros lógicos con un codificador de visión de 1.922B, para un total de 29.777B parámetros lógicos. El resultado se distribuye en formato MLX (safetensors) con un promedio efectivo de 3.840 bits por peso y un tamaño de repositorio de 14.3 GB.

La relevancia de esta ficha radica en que permite ejecutar un modelo de casi 30B parámetros con capacidades de visión en hardware de Apple Silicon con memoria unificada moderada, gracias a la cuantización mixta por bloques que asigna distinto número de bits según la sensibilidad de cada tensor. No obstante, la información pública disponible es muy limitada: no se especifican licencia, idiomas, longitud de contexto ni resultados de benchmarks, y el recuento de parámetros aparece marcado como no verificado por la plataforma.

Se trata, por tanto, de un artefacto de cuantización orientado a inferencia local en macOS, no de un modelo entrenado desde cero. Cualquier evaluación de producción debería remitirse al modelo base para conocer arquitectura, datos de entrenamiento y restricciones legales.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | no disponible (modelo base multimodal con componente de lenguaje y componente de visión) |
| Parametros totales | 29.777B lógicos (27.855B lenguaje + 1.922B visión); recuento no verificado por la plataforma |
| Parametros activos | no disponible |
| Longitud de contexto | no disponible |
| Tipos de cuantizacion | Mixta: affine 2-bit grupo 64, affine 3-bit grupo 128, affine 3-bit grupo 64, affine 5-bit grupo 64 y BF16; promedio efectivo 3.840 bits/peso |
| Idiomas soportados | no disponible |
| Licencia | no disponible |
| Formato de pesos | MLX safetensors (librería mlx) |

## Arquitectura y entrenamiento

No se dispone de información sobre la arquitectura interna del modelo base Muse-Glimmer-1.5-30B: no se indica si emplea atención completa, atención lineal, mezcla de expertos o una combinación híbrida, ni se detallan los datos de entrenamiento, el número de tokens procesados o si hubo fases de RLHF o DPO. Lo único documentado es la composición del checkpoint cuantizado: un componente de lenguaje de 27.855B parámetros lógicos que ocupa 10.448 GB (9.730 GiB) y un componente de visión de 1.922B parámetros lógicos que ocupa 3.844 GB (3.580 GiB).

La innovación técnica destacable de esta publicación es el esquema de cuantización mixta de oQ (oMLX v0.8.7), que reparte la precisión de forma no uniforme: el 46.237% de los pesos lógicos (13.768B) se almacena en affine 2-bit con grupo 64 (2.50 bits efectivos), el 38.271% (11.396B) en affine 3-bit con grupo 128 (3.25 bits efectivos), un 4.516% (1.345B) en affine 3-bit con grupo 64 (3.50 bits efectivos), otro 4.516% (1.345B) en affine 5-bit con grupo 64 (5.50 bits efectivos) y un 6.459% (1.923B) se mantiene en BF16 (16.00 bits efectivos). Los tensores en BF16 corresponden en su práctica totalidad al codificador de visión (1.922B), lo que sugiere que la cuantización agresiva se aplicó al modelo de lenguaje y se preservó la precisión del componente visual. El checkpoint fue recuantizado el 2026-12-20 y el autor recomienda volver a descargarlo si se tenía una copia anterior.

## Capacidades

- Generación de texto en el componente de lenguaje del modelo base.
- Procesamiento de imágenes mediante el codificador de visión de 1.922B parámetros, que se mantiene en BF16.
- Capacidades multimodales texto-imagen implícitas en la presencia del componente de visión, aunque no se documentan tareas concretas.
- Soporte de tool calling / function calling: no disponible.
- Soporte de agentes y razonamiento multi-paso: no disponible.
- Capacidades multilingües: no disponible.
- Modo de razonamiento extendido (etiquetas think): no disponible.
- Capacidades de audio: no disponibles.

## Casos de uso

- Inferencia local en Apple Silicon: el checkpoint en formato MLX está pensado para ejecutarse con el framework MLX en equipos Mac con memoria unificada, aprovechando que el peso total en disco es de 14.3 GB y que el esquema mixto reduce el consumo frente a un BF16 completo.
- Asistentes multimodales de escritorio: el componente de visión en BF16 permite alimentar imágenes al modelo desde aplicaciones nativas de macOS sin depender de servicios en la nube, siempre que se valide la calidad tras la cuantización.
- Prototipado de pipelines visión-lenguaje: investigadores que necesiten iterar rápidamente sobre tareas de descripción de imágenes o preguntas visuales pueden usar este checkpoint como sustituto ligero del modelo base de 30B.
- Evaluación de técnicas de cuantización: el reparto explícito de bits por tensor lo convierte en un caso de estudio útil para medir la degradación de calidad entre 2, 3, 5 bits y BF16 en un mismo modelo.
- Despliegue en entornos con memoria limitada: con 13.310 GiB de almacenamiento de tensores, cabe en equipos con 16 GB de memoria unificada si se deja margen para el contexto y el runtime de MLX.
- Banchmarking comparativo de cuantizaciones: permite contrastar el rendimiento de oQ frente a otras herramientas de cuantización (GGUF, AWQ, GPTQ) sobre el mismo modelo base, aunque no se publican métricas al respecto.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible.

## Requisitos de hardware

- VRAM/memoria estimada para inferencia: aproximadamente 13.310 GiB de pesos en disco; en memoria unificada de Apple Silicon se recomienda al menos 16 GB para dejar espacio a la caché KV y al runtime de MLX.
- GPU recomendadas: no disponible. El formato MLX está orientado a Apple Silicon (series M1, M2, M3 y M4); no se documenta compatibilidad con GPU NVIDIA.
- Cabe en GPU de consumo: no disponible para NVIDIA. En Apple Silicon, encaja en equipos con 16 GB o más de memoria unificada.
- Opciones de despliegue: MLX (librería declarada en el repositorio) y el ecosistema oMLX v0.8.7 empleado para la cuantización. No se indica soporte para vLLM, llama.cpp, Ollama ni TGI.
- Latencia y throughput estimados: no disponibles.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Licencia | Formato | Disponibilidad |
|---|---|---|---|---|---|
| Muse-Glimmer-1.5-30B-oQ2e (este) | 29.777B lógicos, 3.840 bits/peso efectivos | no disponible | no disponible | MLX safetensors | Hugging Face, 0 descargas, 0 likes |
| Muse-Glimmer-1.5-30B (base) | 30B (según nombre) | no disponible | no disponible | no disponible | Hugging Face (meta-models) |
| Alternativas de la misma categoría | no disponible | no disponible | no disponible | no disponible | no disponible |

No se dispone de información suficiente para comparar este checkpoint con alternativas concretas de la misma categoría; la única referencia documentada es su propio modelo base.

## Limitaciones y advertencias

- La cuantización a 2 y 3 bits en más del 84% de los pesos lógicos puede degradar la calidad de generación respecto al modelo base; no se publican evaluaciones que cuantifiquen esa pérdida.
- La licencia no está especificada en el repositorio, por lo que no puede confirmarse la legalidad de un uso comercial sin consultar la licencia del modelo base meta-models/Muse-Glimmer-1.5-30B.
- No se documentan los idiomas soportados ni la longitud de contexto, dos parámetros críticos para planificar despliegues en producción.
- El recuento de parámetros aparece marcado como no verificado por la plataforma; el tamaño real de los pesos debe confirmarse inspeccionando los safetensors.
- El repositorio registra 0 descargas y 0 likes, sin evidencia de validación por parte de la comunidad.
- El autor recomienda volver a descargar el checkpoint si se obtuvo una copia anterior al 2026-12-20, lo que implica que existen versiones previas con posibles defectos.
- Al ser un artefacto de cuantización y no un modelo entrenado, hereda todos los sesgos, riesgos de alucinación y limitaciones del modelo base, que no se detallan en la información disponible.
- El formato MLX restringe el despliegue a entornos Apple; no hay indicios de conversión a GGUF u otros formatos para GPU NVIDIA.

## Enlaces

- Repositorio en Hugging Face: https://huggingface.co/g-oQ/Muse-Glimmer-1.5-30B-oQ2e
- Modelo base: https://huggingface.co/meta-models/Muse-Glimmer-1.5-30B
- Herramienta de cuantización oQ (omlx): https://github.com/jundot/omlx
