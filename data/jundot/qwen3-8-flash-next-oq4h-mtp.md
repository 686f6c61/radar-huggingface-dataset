# Jundot/Qwen3.8-Flash-Next-oQ4h-mtp

## Resumen

Qwen3.8-Flash-Next-oQ4h-mtp es una cuantización mixta en formato oQh del modelo Qwen/Qwen3.8-Flash-Next, publicada por el usuario Jundot a través de su herramienta oQ (oMLX). El modelo base es un preview experimental de la arquitectura que Qwen empleará en Qwen4: un modelo de lenguaje y visión con mezcla de expertos (MoE) de 125B parámetros totales y 6B activados, acompañado de un embedding n-gram de 51B y un módulo de predicción multi-token (MTP) de 4B. La arquitectura combina Gated DeltaNet con Qwen Sparse Attention (QSA) y flujos residuales con compuertas (Gated Residual streams).

El checkpoint empaqueta el backbone lingüístico, el embedding n-gram, el codificador visual y la cabeza MTP en un único artefacto de 107,6 GB (100,18 GiB) con un promedio efectivo de 4,781 bits por peso. La innovación principal de oQh respecto al formato oQe es la rotación de los pesos de los expertos mediante una transformada de Hadamard antes de cuantizar, lo que reduce el número de escalas necesarias y permite dedicar el espacio ahorrado a más bits en las zonas sensibles sin aumentar el tamaño del fichero.

Es relevante ahora porque ofrece una vía para ejecutar un modelo MoE multimodal de escala 125B en hardware Apple Silicon mediante MLX, con pérdida de calidad medida y documentada frente al modelo FP8 original. No obstante, requiere oMLX 0.8.0 o superior con soporte oQh; versiones anteriores no pueden cargarlo.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | MoE vision-language con Gated DeltaNet, Qwen Sparse Attention (QSA) y Gated Residual streams; incluye embedding n-gram y cabeza MTP |
| Parametros totales | 180.000B logicos (125.744B backbone + 51.200B n-gram + 0.449B vision + 2.607B MTP); 77.108.737.939 segun safetensors del repo |
| Parametros activos | 6B (modelo base); no disponible para el checkpoint cuantizado |
| Longitud de contexto | no disponible |
| Tipos de cuantizacion | oQh 4-bit y 5-bit grupo 128; affine 4-bit grupo 64; affine 8-bit grupos 128 y 64; BF16; n-gram affine 4-bit grupo 32; promedio 4,781 bits/peso (4,654 en el backbone) |
| Idiomas soportados | no disponible (la model card menciona prompts en 7 idiomas para la evaluacion KL: FLORES+ y Aya) |
| Licencia | Qwen Community License 1.0 (license: other, license_name: qwen-community-1.0) |
| Formato de pesos | safetensors en formato oQh para MLX; requiere oMLX >= 0.8.0 |

## Arquitectura y entrenamiento

El modelo base es un MoE multimodal con 125B parámetros totales y 6B activados, que integra Gated DeltaNet (una variante de atención lineal con estado recurrente) junto con Qwen Sparse Attention (QSA) y flujos residuales con compuertas. A esto se añade un embedding n-gram de 51B parámetros —destinado probablemente a mejorar la recuperación de patrones léxicos— y una cabeza de predicción multi-token (MTP) de 4B, que permite generar varios tokens por paso de decodificación. El codificador visual es comparativamente pequeño (0,449B), lo que sugiere que la carga principal de la comprensión visual recae en el backbone lingüístico.

No se dispone de información sobre el número de tokens de entrenamiento, la composición del dataset ni si hubo RLHF o DPO; la model card no lo detalla. La innovación técnica destacable de este checkpoint es la cuantización oQh: rotación Hadamard de los pesos de los expertos previa a la cuantización, lo que reduce las escalas necesarias y permite asignar más bits a los tensores más sensibles. La distribución resultante dedica el 50,8% de los pesos lógicos a oQh 4-bit (4,25 bits efectivos), el 16,3% a oQh 5-bit (5,25 bits), el 28,4% al embedding n-gram en 4 bits (5,00 bits efectivos) y deja en affine 8-bit o BF16 los tensores de atención, expertos compartidos, embedding de tokens, cabeza de salida y cabeza MTP.

## Capacidades

- Generación de texto y razonamiento conversacional multi-turno.
- Comprensión de imagen y texto (pipeline image-text-to-text), con codificador visual integrado.
- Generación de código: la model card evalúa la divergencia KL sobre fuentes Python, lo que indica uso previsto en código.
- Capacidades multilingües: la evaluación KL emplea FLORES+ y Aya en 7 idiomas, lo que sugiere cobertura multilingüe, aunque no se detalla la lista.
- Predicción multi-token (MTP): la cabeza MTP permite decodificación especulativa y generación de varios tokens por paso.
- Soporte de tool calling / function calling: no disponible en la información proporcionada.
- Soporte de agentes y razonamiento multi-paso: no disponible en la información proporcionada.
- Modo thinking: no disponible en la información proporcionada.

## Casos de uso

- Inferencia local en Apple Silicon: el checkpoint está pensado para oMLX 0.8.0+ en Macs con memoria unificada suficiente (el repo ocupa 107,6 GB), lo que permite ejecutar un MoE de 125B en hardware de escritorio de gama alta.
- Asistentes multimodales con imagen: al incluir codificador visual y pipeline image-text-to-text, sirve para describir imágenes, responder preguntas sobre capturas o extraer información de documentos escaneados.
- Generación y revisión de código: la evaluación KL sobre Python y la presencia de MTP lo hacen adecuado para autocompletado y refactorización en entornos MLX, con decodificación especulativa para reducir latencia.
- Traducción y procesamiento multilingüe: la cobertura de 7 idiomas en FLORES+ y Aya respalda tareas de traducción y resumen multilingüe.
- Prototipado de investigación sobre arquitecturas Qwen4: al ser un preview experimental, es útil para estudiar el comportamiento de Gated DeltaNet + QSA + MTP antes de que lleguen los modelos finales.
- Evaluación de técnicas de cuantización: la model card publica divergencias KL frente a FP8, por lo que sirve como referencia para comparar oQh con oQe u otros esquemas en tareas de código, multilingüe y conversación.
- Despliegue de bajo consumo energético en portátiles: el formato MLX y los 4,78 bits/peso permiten ejecutar el modelo sin GPU dedicada, aunque con requisitos de memoria muy elevados.

## Benchmarks y rendimiento

La model card no publica benchmarks estándar (MMLU, HumanEval, GSM8K). Sí incluye divergencia KL frente al modelo FP8 original, comparando oQe y oQh al mismo nivel de tamaño:

| Nivel | Tamano | FLORES+ KL (oQe -> oQh) | Aya KL (oQe -> oQh) | Code KL (oQe -> oQh) |
|---|---|---|---|---|
| oQ2 | 70,8 GiB | 0,27 -> 0,17 (-38%) | 0,36 -> 0,14 (-62%) | 0,32 -> 0,24 (-24%) |
| oQ3 | 84,9 GiB | 0,082 -> 0,060 (-27%) | 0,055 -> 0,042 (-23%) | 0,14 -> 0,11 (-18%) |
| oQ4 | 98,8 GiB | 0,034 -> 0,029 (-15%) | 0,018 -> 0,018 (+3%) | 0,065 -> 0,058 (-12%) |

En oQ4, la diferencia en Aya se concentra en un único documento de 1.768 tokens; sin él, oQh queda un 20% por debajo de oQe en los otros 303 documentos. No se han publicado resultados de benchmarks estándar en la información disponible.

## Requisitos de hardware

- VRAM/memoria unificada: el repo ocupa 107,6 GB y el checkpoint 100,18 GiB; se necesita un Mac con al menos 128 GB de memoria unificada para cargarlo con holgura.
- GPU recomendadas: Apple Silicon de gama alta (M3/M4 Max o Ultra con 128 GB o más). No está pensado para GPUs NVIDIA/AMD convencionales, ya que el formato oQh es específico de oMLX.
- ¿Cabe en GPU de consumo? No en GPUs de consumo con 24 GB o 48 GB; requiere memoria unificada de clase workstation.
- Opciones de despliegue: exclusivamente oMLX 0.8.0 o superior con soporte oQh. No es compatible con vLLM, llama.cpp, Ollama ni TGI en su formato actual.
- Latencia y throughput: no disponibles en la información proporcionada; la cabeza MTP está diseñada para decodificación especulativa y debería mejorar el throughput, pero no se publican cifras.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Licencia | Formato / motor | Notas |
|---|---|---|---|---|---|
| Qwen3.8-Flash-Next-oQ4h-mtp (este) | 180B logicos (125B backbone, 6B activos) | no disponible | Qwen Community 1.0 | oQh / MLX (oMLX >= 0.8.0) | Cuantizacion 4,78 bits/peso, incluye vision, n-gram y MTP |
| Qwen/Qwen3.8-Flash-Next (base) | 125B (6B activos) + 51B n-gram + 4B MTP | no disponible | Qwen Community 1.0 | safetensors FP8 / BF16 | Modelo original sin cuantizar; referencia de calidad |
| oQe equivalente (mismo tamano) | mismos pesos logicos | no disponible | Qwen Community 1.0 | MLX estandar | Compatible con cualquier motor MLX; calidad KL ligeramente peor que oQh |

No se dispone de datos de benchmarks comparativos con otros modelos de la misma categoría en la información proporcionada.

## Limitaciones y advertencias

- Requiere oMLX 0.8.0 o superior con soporte oQh; versiones anteriores no pueden cargar el checkpoint.
- El formato oQh es propietario de oMLX; no es portable a vLLM, llama.cpp, Ollama ni TGI.
- El modelo base es un preview experimental de la arquitectura Qwen4, no un modelo de producción estable; puede cambiar sin aviso.
- La cuantización introduce divergencia KL medible frente al FP8 original (0,029 en FLORES+, 0,018 en Aya, 0,058 en código al nivel oQ4), con un caso documentado de degradación en un documento Aya largo.
- Riesgo de alucinación y sesgos: no evaluados en la información disponible.
- Licencia Qwen Community 1.0: revisar las restricciones de uso comercial antes de desplegar; no es una licencia permisiva tipo Apache 2.0.
- Los requisitos de memoria (100+ GiB) limitan su uso a hardware Apple Silicon de gama muy alta.
- No se detalla la lista de idiomas soportados ni el contexto máximo; conviene validar ambos antes de usar en producción.
- El repo tiene solo 5 likes y 2.168 descargas, por lo que la validación comunitaria es escasa.

## Enlaces

- Hugging Face: https://huggingface.co/Jundot/Qwen3.8-Flash-Next-oQ4h-mtp
- Modelo base: https://huggingface.co/Qwen/Qwen3.8-Flash-Next
- Repositorio oQ / oMLX: https://github.com/jundot/omlx
- Pull request del formato oQh: https://github.com/jundot/omlx/pull/5317
