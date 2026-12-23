# latentport/LPTune-Qwen4-35b-Efficient

## Resumen

LPTune-Qwen4-35b-Efficient es un adaptador de inferencia desarrollado por latentport que modifica el estado interno en vivo de Qwen4-35B-A3B, un modelo base de la familia Qwen con arquitectura híbrida que combina capas de atención con Gated DeltaNet. El adaptador no altera los pesos del modelo subyacente: actúa una sola vez por respuesta del asistente, justo después de que el modelo procese el prompt y seleccione el primer token, actualizando la memoria recurrente en 30 capas Gated DeltaNet.

La propuesta es relevante porque reduce el coste de inferencia en tareas de código sin sacrificar precisión: según la evaluación del autor sobre 100 evaluaciones emparejadas en 28 issues de GitHub, LPTune pasa 64 casos frente a los 63 del modelo nativo, usando un 37,0 % menos de tokens de salida y un 42,1 % menos de tiempo. En el nivel de razonamiento Low, el ahorro de tokens de salida alcanza el 63,8 %.

El adaptador se distribuye como un artefacto de 0,1 GB bajo licencia Apache 2.0 y se integra mediante plugins para llama.cpp y vLLM, con una función de edición que el autor midió en 0,255 ms de mediana en una NVIDIA L40S.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Adaptador de estado sobre Qwen4-35B-A3B (modelo base híbrido con 30 capas Gated DeltaNet) |
| Parametros totales | No disponible para el adaptador; el modelo base es Qwen4-35B-A3B (35B totales según el nombre) |
| Parametros activos | No disponible (el nombre del modelo base sugiere A3B, es decir, 3B activos, pero no se detalla en la información) |
| Longitud de contexto | No disponible |
| Tipos de cuantizacion | El adaptador se usa con Q4_K_M del modelo base en llama.cpp; no se especifican cuantizaciones propias |
| Idiomas soportados | No disponible |
| Licencia | Apache 2.0 |
| Formato de pesos | Adaptador propio de la librería `latentport`; el modelo base se usa en GGUF (Q4_K_M, 3 shards) o safetensors vía vLLM |

## Arquitectura y entrenamiento

LPTune no es un modelo independiente sino un adaptador aprendido que edita el estado interno de Qwen4-35B-A3B durante la inferencia. El flujo es el siguiente: Qwen4 procesa el prompt y muestrea el primer token de salida con normalidad; justo antes de procesar ese token, LPTune actualiza la memoria recurrente en 30 capas Gated DeltaNet. A partir de ahí, Qwen4 genera el resto de la respuesta con sus pesos originales y sin más llamadas al adaptador. La edición no toca la caché KV de atención ni el historial de convolución.

El adaptador añade cero tokens al prompt y funciona igual con los niveles de razonamiento Off, Low, High y XHigh. Incluye un multiplicador opcional `--lptune-strength` (por defecto 1.0) que permite aplicar media edición (0.5) o desactivarla (0). Los ahorros de tokens comunicados se midieron únicamente con strength 1.0. No se detallan en la información disponible el dataset de entrenamiento, el número de tokens ni si hubo RLHF o DPO.

## Capacidades

- Generación de texto y razonamiento en tareas de código, orientado a resolución de issues de GitHub.
- Soporte de tool calling: las evaluaciones registran llamadas a herramientas (422 con LPTune frente a 486 con el modelo nativo).
- Soporte de agentes y razonamiento multi-paso, con niveles de esfuerzo de razonamiento configurables (Off, Low, High, XHigh).
- Reducción del consumo de tokens de salida y del tiempo de ejecución sin modificar los pesos del modelo base.
- Compatibilidad con llama.cpp y vLLM mediante plugins o builds específicos.
- Capacidades multilingües: no disponibles en la información proporcionada.

## Casos de uso

- Resolución automática de issues de código: el adaptador está evaluado precisamente sobre 28 issues distintos de GitHub con tests automatizados, donde mantiene o mejora la tasa de éxito (64 % frente a 63 %) reduciendo un 37 % los tokens de salida. Es adecuado para pipelines de agentes que abren y corrigen issues.
- Agentes de programación en producción con presupuesto de tokens ajustado: al recortar un 63,8 % los tokens en nivel Low, permite ejecutar más tareas por unidad de coste en entornos con límites de cuota.
- Integración en CI/CD para revisión y parcheo de código: con llama.cpp o vLLM como servidor y el adaptador activado, se puede desplegar un endpoint de generación de parches que consume menos tiempo (42,1 % menos en la evaluación agregada).
- Asistentes de código interactivos con razonamiento configurable: el mismo adaptador funciona en los cuatro niveles de esfuerzo, de modo que un IDE puede ofrecer modos rápidos (Off/Low) y modos profundos (High/XHigh) sin cambiar de modelo.
- Evaluación comparativa de técnicas de edición de estado: el adaptador y su dataset `evaluation.csv` sirven como referencia reproducible para investigar edición de estado en modelos híbridos con Gated DeltaNet.
- Despliegue en una sola GPU NVIDIA para un flujo de una secuencia activa: las integraciones documentadas soportan una secuencia activa en una GPU, adecuado para prototipos y servicios de baja concurrencia.

## Benchmarks y rendimiento

Evaluaciones emparejadas sobre 100 casos en 28 issues distintos de GitHub, con Qwen4-35B-A3B Q4_K_M en llama.cpp sobre NVIDIA L40S y strength 1.0:

| Thinking | Modelo | Aprobados | Éxito | Tokens totales | Tokens/éxito | Llamadas a herramientas | Tiempo total | Ahorro de tokens |
|---|---|---:|---:|---:|---:|---:|---:|---:|
| Off | Native | 8/16 | 50,0 % | 57.857 | 7.232 | 132 | 37m 40s | — |
| Off | LPTune | 9/16 | 56,3 % | 38.139 | 4.238 | 119 | 11m 10s | 34,1 % |
| Low | Native | 18/28 | 64,3 % | 152.239 | 8.458 | 106 | 28m 17s | — |
| Low | LPTune | 18/28 | 64,3 % | 55.144 | 3.064 | 76 | 11m 07s | 63,8 % |
| High | Native | 19/28 | 67,9 % | 315.187 | 16.589 | 99 | 53m 46s | — |
| High | LPTune | 18/28 | 64,3 % | 192.248 | 10.680 | 97 | 33m 56s | 39,0 % |
| XHigh | Native | 18/28 | 64,3 % | 712.185 | 39.566 | 149 | 2h 03m 11s | — |
| XHigh | LPTune | 19/28 | 67,9 % | 493.489 | 25.973 | 130 | 1h 24m 32s | 30,7 % |
| All | Native | 63/100 | 63,0 % | 1.237.468 | 19.642 | 486 | 4h 02m 53s | — |
| All | LPTune | 64/100 | 64,0 % | 779.020 | 12.172 | 422 | 2h 20m 45s | 37,0 % |

Latencia de la función de edición: mediana de 0,255 ms en 423 llamadas registradas en los dos paneles de código más grandes sobre NVIDIA L40S, excluyendo el procesamiento del prompt y la generación.

## Requisitos de hardware

- El modelo base Qwen4-35B-A3B en Q4_K_M ocupa 32,9 GB en tres shards GGUF; hay que añadir memoria GPU para la caché y el espacio de trabajo.
- GPU de referencia en las evaluaciones: NVIDIA L40S.
- Las integraciones documentadas (llama.cpp y vLLM) soportan una secuencia activa en una sola GPU NVIDIA.
- Requisitos de plataforma: Linux x86-64 con SM89 y CUDA 13 con cuBLAS, o Windows x64 con SM120, CUDA 13 y cuBLAS en el PATH más el runtime de Visual C++ x64.
- Despliegue: llama.cpp (build LPTune con `--lptune`) y vLLM (plugin `lptune_vllm`, probado con vLLM `0.1.dev26393+gf247de72b` en Linux; receta Docker fijada para instalaciones nuevas).
- Latencia y throughput: no se publican cifras de throughput; el tiempo total de las 100 evaluaciones fue de 2h 20m 45s con LPTune frente a 4h 02m 53s sin él.

## Comparativa con modelos similares

| Modelo | Parámetros | Contexto | Rendimiento en la evaluación | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| Qwen4-35B-A3B (nativo) | 35B totales (activos no detallados) | No disponible | 63/100 (63,0 %), 1.237.468 tokens | No indicada en la información | Hugging Face (Qwen/Qwen4-35B-A3B) |
| LPTune-Qwen4-35b-Efficient | Adaptador sobre el base | No disponible | 64/100 (64,0 %), 779.020 tokens | Apache 2.0 | Hugging Face (latentport) |

No se dispone de comparativas con otros modelos de la misma categoría en la información proporcionada.

## Limitaciones y advertencias

- El adaptador está diseñado para Qwen4-35B-A3B; no se indica compatibilidad con otros modelos base.
- Las integraciones documentadas soportan una única secuencia activa en una GPU NVIDIA, lo que limita el despliegue con alta concurrencia.
- Los ahorros de tokens se midieron solo con strength 1.0 y en tareas de código; no hay datos para otros dominios ni para otros valores del multiplicador.
- Los binarios distribuidos no están firmados; el instalador verifica el archivo descargado mediante checksums SHA256 publicados.
- En el nivel High, LPTune obtuvo 18/28 frente a 19/28 del nativo, por lo que el ahorro de tokens no garantiza igualdad de precisión en todos los niveles de razonamiento.
- No se dispone de información sobre sesgos, riesgo de alucinación, idiomas soportados ni longitud de contexto.
- Licencia Apache 2.0: permite uso comercial, pero conviene revisar las obligaciones de atribución y las condiciones del modelo base Qwen4-35B-A3B.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/latentport/LPTune-Qwen4-35b-Efficient
- Modelo base: https://huggingface.co/Qwen/Qwen4-35B-A3B
- Runtime LPTune v1.0.0: https://github.com/LatentPort/latentport/releases/tag/lptune-v1.0.0
- Guía de instalación: https://github.com/LatentPort/latentport/blob/lptune-v1.0.0/docs/lptune/README.md
- Datos de evaluación: https://huggingface.co/latentport/LPTune-Qwen4-35b-Efficient/blob/main/evaluation.csv
- GGUF Q4_K_M del modelo base: https://huggingface.co/ggml-org/Qwen4-35B-A3B-GGUF/tree/06c1bf24df22f0045948928730f4ac8169a81f30
- Checksums de la release: https://github.com/LatentPort/latentport/releases/download/lptune-v1.0.0/SHA256SUMS
- Código del tokenizer de Qwen4: https://huggingface.co/Qwen/Qwen4-35B-A3B/tree/c93e56b88723044caa5fb44d752795e41f7a0cc8
