# Jundot/Qwen3.8-Flash-Next-oQ2.5h-mtp

## Resumen

Qwen3.8-Flash-Next-oQ2.5h-mtp es una cuantizacion mixta de precisión del modelo Qwen/Qwen3.8-Flash-Next, publicada por el usuario Jundot mediante su herramienta oQ (oMLX). El modelo base es una vista previa experimental de la arquitectura que Qwen empleara en su próxima generación Qwen4: un modelo de lenguaje y visión de tipo mixture-of-experts (MoE) con 125B parámetros en el backbone y 6B activados por token, al que se suman un embedding de n-gramas de 51B parámetros y un módulo de predicción multi-token (MTP) de 4B.

La relevancia de esta ficha reside en la técnica de cuantizacion: el formato oQh aplica una rotación de Hadamard sobre los pesos de los expertos antes de cuantizarlos, lo que reduce el número de escalas necesarias y permite invertir ese ahorro en más bits para los tensores más sensibles. El checkpoint resultante ocupa 77,6 GiB (83,3 GB) con una media efectiva de 3,703 bits por peso, frente a los 16 bits del modelo original en BF16.

El resultado es un modelo que puede ejecutarse en hardware Apple Silicon mediante MLX, con una ventana de contexto y capacidades multimodales heredadas del modelo base. Está pensado para entornos de experimentación e inferencia local donde el espacio de almacenamiento y la memoria unificada son el factor limitante.

## Especificaciones técnicas

| Parámetro | Valor |
|---|---|
| Arquitectura | MoE híbrida con Gated DeltaNet + Qwen Sparse Attention (QSA), flujos residuales con compuertas (Gated Residual), encoder de visión y cabeza MTP |
| Parámetros totales | 180B lógicos (125,744B backbone de lenguaje + 51,2B embedding de n-gramas + 0,449B encoder de visión + 2,607B cabeza MTP) |
| Parámetros activos | 6B (backbone de lenguaje) |
| Longitud de contexto | no disponible |
| Tipos de cuantizacion | oQh 3-bit row scale, oQh 2-bit row scale, affine 8-bit (grupo 64 y 128), affine 4-bit (grupo 32 y 64), BF16; media efectiva 3,703 bits/peso |
| Idiomas soportados | no disponible (la model card menciona prompts en 7 idiomas para evaluación, sin listarlos) |
| Licencia | Qwen Community License 1.0 (license: other) |
| Formato de pesos | safetensors en formato MLX (oQh v1, requiere oMLX 0.8.0 o superior) |

## Arquitectura y entrenamiento

El modelo base combina dos mecanismos de atención: Gated DeltaNet, un mecanismo lineal con estado recurrente compuertado, y Qwen Sparse Attention (QSA), que reduce el coste cuadrático en secuencias largas. Sobre esa base se añaden flujos residuales con compuertas (Gated Residual streams). La capa MoE activa 6B de los 125B parámetros del backbone por token. A esto se suma un embedding de n-gramas de 51B parámetros, un encoder de visión de 0,449B y una cabeza de predicción multi-token de 2,607B, que permite generar varios tokens por paso de decodificación.

No se dispone de información sobre el número de tokens de entrenamiento, la composición del dataset ni si se aplicaron fases de RLHF o DPO; la model card del checkpoint cuantizado no los detalla. La innovación técnica de esta publicación es la cuantizacion oQh: los pesos de los expertos se rotan con una transformada de Hadamard antes de cuantizar, lo que reduce las escalas necesarias y libera espacio para asignar más bits a los tensores más sensibles. La distribución resultante mantiene atención, expertos compartidos, embedding de tokens, cabeza de salida y cabeza MTP en grupos affine, mientras que el embedding de n-gramas se mantiene a 4 bits.

## Capacidades

- Generación de texto y razonamiento conversacional multi-turno, heredados del modelo base.
- Procesamiento de imagen y texto (pipeline image-text-to-text): el checkpoint incluye el encoder de visión.
- Predicción multi-token (MTP): la cabeza dedicada permite decodificación especulativa y generación de varios tokens por paso.
- Capacidades multilingües: la evaluación del autor usa FLORES+ y Aya con prompts en 7 idiomas, aunque no se especifica cuáles.
- Generación de código: la model card incluye evaluación de divergencia KL sobre código Python.
- Soporte de tool calling y function calling: no disponible en la información proporcionada.
- Soporte de agentes y razonamiento multi-paso: no disponible en la información proporcionada.
- Modo thinking explícito: no disponible en la información proporcionada.

## Casos de uso

- Inferencia local en Apple Silicon: el checkpoint está en formato MLX y ocupa 77,6 GiB, por lo que puede ejecutarse en equipos con memoria unificada de 96 GB o superior (Mac Studio, MacBook Pro con M4 Max de 128 GB), sin necesidad de GPUs dedicadas.
- Experimentación con arquitecturas Qwen4: al ser una vista previa de la arquitectura de la próxima generación, sirve para validar pipelines de inferencia, herramientas de evaluación y flujos de cuantizacion antes del lanzamiento estable.
- Procesamiento de documentos con imagen y texto: el encoder de visión integrado permite tareas de extracción de información de capturas, formularios o gráficos combinados con texto.
- Evaluación de técnicas de cuantizacion: la model card ofrece métricas de divergencia KL frente al modelo FP8 en FLORES+, Aya y código, lo que permite comparar oQh con oQe a igual tamaño de archivo.
- Generación de código asistida en local: el modelo mantiene una calidad medida en código Python (KL de 0,24 en oQ2 y 0,11 en oQ3) y puede integrarse en editores o scripts de automatización sobre MLX.
- Prototipado de asistentes multimodales: la combinación de visión, contexto conversacional y decodificación MTP permite construir demos de asistencia con imagen en entornos de investigación.
- Desarrollo de la herramienta oMLX: el checkpoint requiere oMLX 0.8.0 o superior, por lo que sirve como banco de pruebas para el soporte del formato oQh v1 y su futura migración a oQh v2.

## Benchmarks y rendimiento

La model card no publica resultados en benchmarks estándar (MMLU, HumanEval, GSM8K). Sí incluye métricas de divergencia KL frente al modelo original en FP8, comparando los formatos oQe y oQh a igual tamaño de archivo.

| Nivel | Tamaño | FLORES+ KL (oQe -> oQh) | Aya KL (oQe -> oQh) | Código KL (oQe -> oQh) |
|---|---|---|---|---|
| oQ2 | 70,8 GiB | 0,27 -> 0,17 (-38%) | 0,36 -> 0,14 (-62%) | 0,32 -> 0,24 (-24%) |
| oQ2.5 | 76,2 GiB | no medido | no medido | no medido |
| oQ3 | 84,9 GiB | 0,082 -> 0,060 (-27%) | 0,055 -> 0,042 (-23%) | 0,14 -> 0,11 (-18%) |
| oQ4 | 98,8 GiB | 0,034 -> 0,029 (-15%) | 0,018 -> 0,018 (+3%) | 0,065 -> 0,058 (-12%) |

El autor señala que en oQ4 la diferencia en Aya se concentra en un único documento de 1.768 tokens; sin él, oQh queda un 20% por debajo de oQe en los otros 303 documentos. Los tamaños indicados excluyen la cabeza MTP.

## Requisitos de hardware

- VRAM o memoria unificada: el checkpoint completo ocupa 77,6 GiB (83,3 GB en disco); se necesita al menos esa cantidad de memoria disponible, más el espacio de trabajo del motor de inferencia.
- GPU dedicadas: no aplica de forma directa, ya que el formato oQh está diseñado para oMLX sobre Apple Silicon. El uso en GPUs NVIDIA o AMD requeriría reconvertir los pesos.
- Equipos consumer: encaja en Apple Silicon con memoria unificada de 96 GB o superior; no cabe en configuraciones de 16, 24, 32 o 64 GB.
- Despliegue: exclusivamente mediante oMLX 0.8.0 o superior con soporte de oQh. Otros motores MLX no pueden cargar el formato oQh v1.
- Latencia y throughput: no disponibles en la información proporcionada.
- Desglose de almacenamiento por componente: backbone de lenguaje 45,552 GiB, embedding de n-gramas 29,802 GiB, encoder de visión 0,836 GiB, cabeza MTP 1,409 GiB.

## Comparativa con modelos similares

| Modelo | Parámetros | Contexto | Cuantizacion | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| Qwen3.8-Flash-Next-oQ2.5h-mtp (este) | 180B lógicos, 6B activos | no disponible | oQh v1, 3,703 bits/peso medio, 77,6 GiB | Qwen Community 1.0 | MLX / oMLX 0.8.0+ |
| Qwen/Qwen3.8-Flash-Next (base) | 180B lógicos, 6B activos | no disponible | BF16/FP8 | Qwen Community 1.0 | MLX y otros motores compatibles |
| Cuantizaciones oQe del mismo modelo | 180B lógicos, 6B activos | no disponible | MLX estándar, mismo tamaño que oQh | Qwen Community 1.0 | Cualquier motor MLX compatible |

No se dispone de datos de benchmarks comparativos con otros modelos de la misma categoría en la información proporcionada.

## Limitaciones y advertencias

- Formato legacy: la model card indica que este checkpoint usa oQh v1 y será actualizado al formato oQh trellis (oQh v2), por lo que no debe considerarse una versión definitiva.
- Dependencia estricta de oMLX 0.8.0 o superior; versiones anteriores no pueden cargarlo y otros motores MLX no lo soportan.
- Cuantizacion agresiva: 3,703 bits por peso de media implica pérdida de calidad frente al modelo original, medida como divergencia KL no nula en todos los dominios evaluados.
- No hay datos publicados sobre sesgos, tasas de alucinación ni comportamiento en contextos largos.
- Idiomas soportados no especificados; la evaluación cubre 7 idiomas sin detallarlos.
- Licencia Qwen Community 1.0: conviene revisar las restricciones de uso comercial y las condiciones de atribución antes de desplegar en producción.
- El modelo base es una vista previa experimental de la arquitectura Qwen4, no un modelo estable de producción.
- El recuento de parámetros no está verificado y no debe usarse para inferir el tamaño de los pesos ni los requisitos de VRAM.
- El tamaño del repositorio (83,3 GB) exige planificación de almacenamiento y tiempo de descarga considerables.

## Enlaces

- Hugging Face del checkpoint: https://huggingface.co/Jundot/Qwen3.8-Flash-Next-oQ2.5h-mtp
- Modelo base: https://huggingface.co/Qwen/Qwen3.8-Flash-Next
- Repositorio de la herramienta oQ / oMLX: https://github.com/jundot/omlx
- Pull request del formato oQh: https://github.com/jundot/omlx/pull/5317
- Licencia: archivo LICENSE incluido en el repositorio del checkpoint
