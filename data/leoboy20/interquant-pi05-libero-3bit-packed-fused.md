# leoboy20/InterQuant-Pi05-LIBERO-3bit-Packed-Fused

## Resumen
InterQuant · π₀.₅ LIBERO · 3-bit Packed-Fused es un checkpoint cuantizado a 3 bits del modelo de visión-lenguaje-acción π₀.₅ (pi05), adaptado a las tareas del benchmark robótico LIBERO y publicado por el usuario de Hugging Face leoboy20. El modelo empaqueta y fusiona operaciones para un backend específico de arquitecturas NVIDIA SM89 (Ada Lovelace, como la RTX 4090), con el objetivo de reducir el peso en disco a 2,01 GiB y mantener el rendimiento de la política en tareas de manipulación robótica.

Según la model card, la política completó 1.953 de 2.000 episodios de LIBERO (97,65 % de tasa de éxito) usando el backend packed-fused sobre una GPU de la serie RTX 4090. El repositorio ocupa 2,2 GB, con 841.266.221 parámetros registrados en los metadatos del Hub.

Su relevancia ahora es acotada pero concreta: muestra una vía de cuantización agresiva (3 bits) con kernels fusionados para desplegar políticas VLA en hardware de consumo, en lugar de requerir aceleradores de centro de datos. La licencia es Gemma y el idioma declarado es inglés.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Vision-language-action (π₀.₅) cuantizada a 3 bits con empaquetado y fusión de operaciones (packed-fused) para SM89; detalles internos de capas no disponibles |
| Parametros totales | 841.266.221 (metadatos del Hub) |
| Parametros activos | no disponible |
| Longitud de contexto | no disponible |
| Tipos de cuantizacion | 3 bits, packed-fused (backend SM89) |
| Idiomas soportados | Inglés (en) |
| Licencia | Gemma |
| Formato de pesos | safetensors |

## Arquitectura y entrenamiento
El modelo deriva de π₀.₅, una política de visión-lenguaje-acción que recibe observaciones visuales e instrucciones en lenguaje natural y produce acciones para un robot. En este checkpoint la arquitectura original se transforma mediante cuantización a 3 bits y un esquema packed-fused que agrupa pesos y fusiona operaciones para aprovechar las rutas de ejecución SM89 de las GPU Ada Lovelace. No se detalla en la información disponible el número de capas, el tipo de atención ni el diseño exacto del decodificador de acciones.

Tampoco se publican datos de entrenamiento: ni número de tokens, ni composición del dataset, ni si hubo RLHF, DPO u otra fase de alineamiento. La model card únicamente reporta los resultados de evaluación sobre LIBERO y el tamaño de los archivos de despliegue (2,01 GiB), señalando que el pico de memoria en GPU depende del runtime elegido.

## Capacidades
- Control robótico guiado por instrucciones en lenguaje natural en el entorno LIBERO: tareas de tipo Spatial, Object, Goal y Long (LIBERO-10).
- Percepción visual combinada con comprensión de instrucciones, propia de un modelo de visión-lenguaje-acción.
- Generación de secuencias de acciones a partir de observaciones visuales, sin necesidad de reentrenamiento para las tareas del benchmark.
- Ejecución optimizada en GPU SM89 mediante el backend packed-fused.
- No se documenta soporte de tool calling, function calling, agentes multi-paso ni modos de razonamiento extendido.
- El soporte multilingüe se limita al inglés declarado en los metadatos.

## Casos de uso
- Manipulación robótica en simulación con LIBERO: el checkpoint está calibrado para las cuatro suites del benchmark, de modo que sirve para reproducir o comparar políticas sin volver a cuantizar el modelo original.
- Despliegue en estaciones de trabajo con RTX 4090 u otras GPU Ada Lovelace: el backend SM89 permite ejecutar la política en hardware de consumo en lugar de exigir H100 o A100.
- Investigación en cuantización de modelos VLA: como ejemplo reproducible de cuantización a 3 bits con operaciones fusionadas y su efecto en la tasa de éxito.
- Evaluación comparativa de políticas robóticas: los resultados por suite (99,40 % en Spatial, 94,00 % en Long) sirven de línea base frente a checkpoints en precisión media o BF16.
- Prototipado de integración con runtimes de robótica en Python que trabajen con safetensors, siempre que el entorno soporte kernels SM89.
- Pruebas de presupuesto de memoria en robótica embebida: los 2,01 GiB de archivos en disco facilitan evaluar cuánto margen de VRAM queda en una sola GPU.

## Benchmarks y rendimiento

| Suite | Exitos | Tasa de exito |
|---|---:|---:|
| Spatial | 497 / 500 | 99,40 % |
| Object | 496 / 500 | 99,20 % |
| Goal | 490 / 500 | 98,00 % |
| Long (LIBERO-10) | 470 / 500 | 94,00 % |
| Total | 1.953 / 2.000 | 97,65 % |

Los resultados se obtuvieron con el backend packed-fused sobre una GPU de la serie RTX 4090. No se publican comparaciones con otros modelos ni resultados de benchmarks generales de lenguajes (MMLU, HumanEval, GSM8K).

## Requisitos de hardware
- VRAM estimada: no disponible; los archivos de despliegue ocupan 2,01 GiB en disco y el pico de memoria depende del runtime.
- GPU objetivo: arquitecturas NVIDIA SM89 (Ada Lovelace), validado según la model card en una GPU de la serie RTX 4090.
- Compatibilidad con GPU de consumo: sí, al menos sobre la serie RTX 4090; otras tarjetas de la familia Ada podrían funcionar, aunque no se documenta.
- Opciones de despliegue: el backend packed-fused específico para SM89 citado en la model card; no se indican otros runtimes (vLLM, llama.cpp, Ollama, TGI) ni el framework exacto.
- Latencia y throughput: no disponibles.

## Comparativa con modelos similares

| Modelo | Parametros | Cuantizacion | LIBERO (global) | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| InterQuant π₀.₅ LIBERO 3-bit Packed-Fused | 841.266.221 | 3 bits packed-fused | 97,65 % | Gemma | Hugging Face (leoboy20) |
| π₀.₅ original (OpenPI) | no disponible | sin cuantizar | no disponible | no disponible | no disponible |
| InterQuant π₀.₅ LIBERO 4-bit | no disponible | 4 bits | no disponible | no disponible | no disponible |
| π₀ (familia anterior) | no disponible | sin cuantizar | no disponible | no disponible | no disponible |

No se dispone de datos suficientes en la información proporcionada para una comparativa numérica con alternativas concretas.

## Limitaciones y advertencias
- Solo se declara soporte de inglés; las instrucciones en otros idiomas no están cubiertas.
- El checkpoint está especializado en LIBERO; no consta evidencia de generalización a otros entornos o robots.
- El backend packed-fused está ligado a SM89; en GPU de otras arquitecturas el modelo podría no ejecutarse o perder el beneficio de la fusión.
- La cuantización a 3 bits puede degradar tareas no evaluadas; los porcentajes publicados corresponden únicamente a los cuatro suites de LIBERO.
- La licencia Gemma impone restricciones de uso comercial definidas por sus términos; deben revisarse antes de un uso en producto.
- El modelo tiene 0 descargas y 0 likes, sin auditoría externa ni verificaciones de terceros.
- Riesgo de alucinación y sesgos: no hay información publicada al respecto para este checkpoint.
- No se detalla el procedimiento de cuantización, por lo que la reproducibilidad del proceso no está garantizada.

## Enlaces
- Hugging Face: https://huggingface.co/leoboy20/InterQuant-Pi05-LIBERO-3bit-Packed-Fused
