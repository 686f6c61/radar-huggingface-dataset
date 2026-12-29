# happyalex12/OpenSkydive-9B-v0.2-Q4_K-GGUF

## Resumen

OpenSkydive-9B-v0.2-Q4_K-GGUF es una conversión comunitaria a formato GGUF cuantizado en Q4_K del modelo Approximate Labs OpenSkydive-9B-preview, un modelo multimodal de tipo image-text-to-text especializado en "motor policy" para control de escritorio: predice secuencias cortas de acciones de ratón y teclado a partir de una captura de pantalla y un prompt. El repositorio lo publica el usuario happyalex12 y no incluye entrenamiento adicional: solo cambia el formato y la precisión de los pesos respecto al checkpoint BF16 original.

La arquitectura subyacente es un decoder denso de tipo transformer identificado en los tags como qwen3_5, con 32 capas de decoder y 8.953.803.264 parámetros según los metadatos del Hub (por tanto, sin parámetros activos al no ser MoE). Se exporta el decoder BF16 sin la cabeza MTP especulativa y, por separado, un proyector de visión BF16/F32 que permite entrada de imagen en llama.cpp.

Su relevancia es acotada pero concreta: ofrece una vía reproducible para ejecutar un modelo de computer-use de 9B en hardware modesto con llama.cpp, siempre que se respete el protocolo de acciones del proyecto upstream y se valide en un entorno aislado. El uso está pensado para investigación y evaluación supervisada, no para despliegue autónomo en producción.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer decoder denso (tag qwen3_5), 32 capas de decoder, multimodal con proyector de visión |
| Parametros totales | 8.953.803.264 (metadatos del Hub) |
| Parametros activos | No aplica (modelo denso) |
| Longitud de contexto | No disponible |
| Tipos de cuantizacion | Q4_K_S uniforme (202 matrices Q4_K, 177 tensores F32, metadatos de bloque); proyector de visión BF16/F32 |
| Idiomas soportados | No disponible |
| Licencia | research-preview-upstream-lumine2-ccby4-mit (licencia "other" derivada de términos de research preview, texto Apache 2.0 de Lumine2 y atribuciones CC BY 4.0 / MIT) |
| Formato de pesos | GGUF (OpenSkydive-9B-v0.2-Q4_K.gguf + mmproj-OpenSkydive-9B-v0.2-BF16.gguf) |

## Arquitectura y entrenamiento

El modelo base es un transformer decoder denso con 32 capas, exportado desde el checkpoint BF16 en formato llama.cpp b13801. La conversión elimina la cabeza MTP (multi-token prediction) especulativa del checkpoint original y mantiene separado el proyector de visión en BF16/F32, lo que permite procesar imagen junto con texto mediante el projector multimodal de llama.cpp. Las tablas de embedding y de salida se copiaron byte a byte desde el BF16 antes de la cuantización, y se aplicó `llama-quantize` con `--pure`, `--max-buffer-size 192` y nivel Q4_K_S.

No se ha realizado entrenamiento adicional en esta conversión. Los datos de entrenamiento del modelo original (número de tokens, composición del dataset, técnicas de ajuste como RLHF o DPO) no están disponibles en la información proporcionada. La model card sí indica que el upstream se deriva de LumineResearch/Lumine2 e incluye un manifiesto de atribución de datos con fuentes NVIDIA ProCUA-SFT (CC BY 4.0) y fuentes MIT. El modelo está formulado como una "motor policy": predice secuencias cortas de acciones de ratón y teclado (movimiento relativo y seis grupos de teclas según el protocolo del proyecto) en lugar de texto libre.

## Capacidades

- Generación de acciones discretas de escritorio (ratón y teclado) a partir de una captura de pantalla y un prompt de usuario, siguiendo el motor protocol del proyecto OpenSkydive.
- Comprensión de imágenes de escritorio (pipeline image-text-to-text) mediante el proyector de visión BF16 incluido.
- Predicción de acciones de un solo paso con bajo coste de salida, pensada para bucles de control donde cada paso se revisa antes de ejecutarse.
- Soporte de conversación multi-turno, siempre que se aporte la imagen y el prompt del motor upstream y se abra la respuesta con la etiqueta `|action_start|`.
- No se documentan capacidades de tool calling, function calling, agentes autónomos, razonamiento multi-paso, matemáticas, generación de código general ni audio en la información disponible.
- Multilingüe: no disponible.

## Casos de uso

- Investigación en computer-use con modelos de 9B: el modelo actúa como política de motores de escritorio sobre capturas, permitiendo estudiar el comportamiento de agentes visuales en un entorno aislado y supervisado sin depender de APIs externas.
- Evaluación comparativa de conversiones cuantizadas: al ser una conversión Q4_K reproducible, sirve para medir la degradación de acciones de ratón frente al BF16 (el propio autor reporta una diferencia de un píxel horizontal en una prueba de terminal).
- Prototipado de automatización de escritorio en entornos de laboratorio: con el protocolo de movimiento relativo y seis grupos de teclas se pueden construir tareas acotadas (mover el puntero a un botón, escribir texto corto) y revisar cada predicción antes de aplicarla.
- Integración en pipelines de benchmark offline con llama.cpp: el modelo puede generar acciones de forma codiciosa paso a paso para comparar protocolos de control sin necesidad de GPU dedicada.
- Estudio de seguridad en agentes visuales: las predicciones pueden registrarse y auditarse en un sandbox para analizar fallos de política (por ejemplo, esperas indebidas o desplazamientos espurios) antes de pasar a modelos mayores.
- Base de trabajo para desarrolladores que necesiten un componente de percepción-acción local y sin dependencias de servidor, siempre limitado a tareas personales o de investigación y con validación manual.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la información disponible. La model card solo reporta dos comprobaciones cualitativas de un paso de predicción en CPU: en dos frames de demo del upstream se obtuvieron acciones de motor válidas, con una diferencia de un píxel horizontal en el desplazamiento del puntero respecto al BF16 en la prueba de terminal, y ambos modelos quedaron inmóviles en la prueba de espera. El autor advierte explícitamente que estos dos ejemplos no establecen precisión general ni rendimiento en tiempo real.

## Requisitos de hardware

- VRAM estimada: el LM por sí solo ocupa 5,05 GB y, junto con el codificador de visión y el proyector, 5,97 GB decimales en disco; el requisito de memoria en ejecución depende del backend y de la longitud de contexto y no está cuantificado en la información disponible.
- GPU recomendadas: no disponibles. Se menciona ejecución en CPU válida para predicciones de un solo paso; el paquete incluye pesos GGUF estándar y no garantiza soporte NPU.
- GPU de consumo: no hay datos de compatibilidad con modelos concretos (RTX 4090, etc.); por tamaño de archivo es plausible en GPUs de consumo con suficiente VRAM, pero no está confirmado.
- Opciones de despliegue: llama.cpp (versión b13801 o posterior) con el proyector multimodal `mmproj-OpenSkydive-9B-v0.2-BF16.gguf`; el repositorio está marcado como compatible con endpoints y usa la librería HF.
- Latencia y throughput: no disponibles. El autor no mide rendimiento en tiempo real y recomienda no asumirlo para control de escritorio interactivo.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Formato | Licencia | Notas |
|---|---|---|---|---|---|
| OpenSkydive-9B-v0.2-Q4_K-GGUF | 8,95B | No disponible | GGUF (Q4_K + proyector BF16) | research-preview-upstream-lumine2-ccby4-mit | Conversión comunitaria del preview de Approximate Labs |
| approximatelabs/OpenSkydive-9B-preview | 8,95B | No disponible | BF16 (safetensors, presumible) | research preview | Modelo original con cabeza MTP |
| LumineResearch/Lumine2 | No disponible | No disponible | No disponible | Apache 2.0 (según atribución) | Modelo upstream del que deriva OpenSkydive |

No hay comparativas cuantitativas de rendimiento ni otros modelos de computer-use documentados en la información disponible. La comparación se limita a los tres modelos de la cadena de derivación.

## Limitaciones y advertencias

- El checkpoint original es un "research preview": la licencia es "other", con términos de research preview upstream, texto Apache 2.0 de Lumine2 y atribuciones CC BY 4.0 (NVIDIA ProCUA-SFT) y MIT; es necesario revisar los términos para uso comercial y de producción.
- El modelo no viene acompañado de agente de escritorio, router ni cabeza MTP especulativa; el usuario debe implementar el bucle de control y el manejo de acciones.
- Está orientado a predicciones de un solo paso; no se garantiza precisión general ni rendimiento en tiempo real. Los dos tests en CPU no son representativos.
- Riesgo de alucinación de acciones: el modelo predice movimientos discretos, por lo que puede generar desplazamientos o pulsaciones erróneas; se recomienda entorno aislado, supervisión humana y revisión antes de aplicar acciones.
- No hay datos publicados sobre sesgos, idiomas soportados, longitud de contexto ni robustez ante capturas fuera de distribución.
- El soporte NPU no está garantizado y la memoria en ejecución depende del backend y del contexto.
- La conversión es uniforme Q4_K_S; se recomienda validar contra el BF16 en cualquier caso de uso (se observó una desviación de un píxel horizontal en la prueba de terminal).

## Enlaces

- Repositorio en Hugging Face: https://huggingface.co/happyalex12/OpenSkydive-9B-v0.2-Q4_K-GGUF
- Modelo base: https://huggingface.co/approximatelabs/OpenSkydive-9B-preview
- Modelo original de referencia (Lumine2): https://huggingface.co/LumineResearch/Lumine2
- Repositorio de código OpenSkydive (protocolo y prompt de motor): https://github.com/approximatelabs/OpenSkydive
- Release de llama.cpp recomendada (b13801): https://github.com/ggml-org/llama.cpp/releases/tag/b13801
- Licencia CC BY 4.0 citada para el dataset NVIDIA ProCUA-SFT: https://creativecommons.org/licenses/by/4.0/
