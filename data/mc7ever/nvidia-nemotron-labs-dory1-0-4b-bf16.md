# MC7ever/NVIDIA-Nemotron-Labs-Dory1.0-4B-BF16

## Resumen

NVIDIA-Nemotron-Labs-Dory1.0-4B-BF16 es un modelo de lenguaje de 4.000 millones de parámetros desarrollado por NVIDIA Labs dentro de la familia Nemotron. Su rasgo diferencial es la arquitectura *looped* (recurrente en espacio latente): un bloque compartido de capas se aplica repetidamente entre un bloque de entrada y uno de salida, de modo que un único checkpoint puede ajustar su presupuesto de cómputo en inferencia sin reentrenar ni cambiar de pesos. Esto permite gastar más cómputo por token en razonamiento latente en lugar de alargar la salida.

El modelo emplea un backbone normalized-GPT (nGPT) con atención de ventana deslizante (SWA) intercalada con capas de atención completa, y fue preentrenado de forma nativa en NVFP4 (formato de coma flotante de 4 bits de NVIDIA) antes de continuar el entrenamiento en BF16. Soporta hasta 256K tokens de contexto y está pensado para razonamiento de propósito general con huella reducida, listo para uso comercial o no comercial bajo licencia OpenMDW-1.1.

Esta ficha concreta corresponde a la publicación de MC7ever en Hugging Face, que redistribuye el checkpoint BF16 de NVIDIA con modificaciones en la ventana de atención (SWA de 1024 a 4096) y una plantilla de chat propia inspirada en el trabajo de DavidAU, además de etiquetas que declaran modos de razonamiento e instrucción múltiples y variantes «abliterated/uncensored».

## Especificaciones técnicas

| Parámetro | Valor |
|---|---|
| Arquitectura | Looped (latent-recurrent) normalized-GPT con SWA intercalada y capas de atención completa |
| Parámetros totales | 3.975.229.440 (≈4B) |
| Parámetros activos | No aplica (no es MoE) |
| Longitud de contexto | Hasta 256K tokens |
| Tipos de cuantización | BF16 (este repo); el modelo original también en MXFP8, NVFP4 y Q5_K_M |
| Idiomas soportados | Inglés |
| Licencia | OpenMDW License Agreement 1.1 (etiquetada como «other» en el repo) |
| Formato de pesos | safetensors (BF16), librería transformers con `custom_code` |

## Arquitectura y entrenamiento

La arquitectura divide la pila de capas en tres grupos: entrada (I), recurrente (R) y salida (O). En Dory el bloque de entrada y el de salida tienen 8 capas cada uno, mientras que el bloque recurrente compartido tiene 20 capas y se aplica varias veces entre ambos, reinyectando la entrada en cada iteración. El número de bucles es un hiperparámetro de inferencia: con 1, 2 o 4 bucles se obtienen distintos niveles de precisión sin cambiar de checkpoint. La atención combina capas de ventana deslizante con capas de atención completa; esta publicación modifica el tamaño de la SWA de 1024 a 4096. El modelo incorpora además *last-loop KV caching*, que mantiene una única caché por capa de atención recurrente y elimina el sobrecoste de memoria asociado al número de bucles.

El preentrenamiento se realizó de forma nativa en NVFP4 sobre el backbone nGPT y continuó en BF16. Los datasets citados son `nvidia/nemotron-pre-training-datasets` (corte de septiembre de 2025) y `nvidia/nemotron-post-training-v3` (corte de mayo de 2026). La model card no detalla el número de tokens de entrenamiento, la composición exacta del dataset ni si se aplicaron RLHF o DPO; esos datos figuran como no disponibles.

## Capacidades

- Generación de texto y razonamiento de propósito general en inglés.
- Razonamiento en espacio latente mediante bucles adicionales, con menor número de tokens generados por tarea.
- Ajuste elástico de cómputo en inferencia (1, 2 o 4 bucles) sin reentrenar.
- Modo «thinking» declarado en las etiquetas del repo (etiquetas think).
- Generación de código y tareas agénticas, según los benchmarks publicados.
- Escritura creativa, narrativa y roleplay, según las etiquetas del autor de la publicación.
- Ventana de contexto de hasta 256K tokens para documentos largos y conversaciones multi-turno.
- La model card no confirma soporte nativo de tool calling ni de visión o audio; no disponible.

## Casos de uso

- Razonamiento sobre documentos largos: con hasta 256K tokens de contexto puede procesar contratos, informes o bases de código extensas en una sola pasada sin trocear la entrada.
- Asistentes conversacionales multi-turno: la ventana amplia y el KV caching por último bucle permiten mantener historiales largos con coste de memoria acotado.
- Generación de código en pipelines: los resultados en SciCode y tareas agénticas lo hacen apto para autocompletado y revisión de código, aunque conviene validar su soporte real de tool calling antes de integrarlo.
- Razonamiento con presupuesto variable: en entornos con GPU limitada se puede ejecutar con 1 bucle; en tareas críticas se sube a 2 o 4 bucles para ganar precisión sin cambiar de modelo.
- Despliegue en hardware de gama media: sus 4B parámetros en BF16 (unos 8 GB de pesos) caben en GPUs de consumo con suficiente VRAM, lo que facilita prototipado local.
- Escritura creativa y generación de ficción: las etiquetas de la publicación declaran modos creativos y roleplay, útiles para herramientas de autor o generación de guiones.
- Fine-tuning ligero: al ser un modelo pequeño con licencia permisiva para uso comercial, sirve como base para adaptaciones específicas de dominio en inglés.

## Benchmarks y rendimiento

La model card incluye una tabla comparativa con resultados por número de bucles. Solo se dispone de forma completa de la fila de SciCode; el resto de filas quedaron truncadas en la información proporcionada.

| Tarea | Dory1.0-4B (1 bucle) | Dory1.0-4B (2 bucles) | Dory1.0-4B (4 bucles) | Qwen3.5-4B | Qwen3.5-9B | Gemma 4 26B A4B | Qwen3.6-35B-A3B |
|---|---|---|---|---|---|---|---|
| SciCode | 27,3 | 34,94 | no disponible | no disponible | no disponible | no disponible | no disponible |

El resto de resultados de benchmarks no está disponible en la información proporcionada.

## Requisitos de hardware

- VRAM estimada en BF16: unos 8 GB solo para pesos, más caché KV; con contexto muy largo la memoria adicional crece de forma notable.
- Cuantizaciones alternativas del modelo original: MXFP8 y NVFP4 reducen la huella aproximadamente a la mitad y a un cuarto respectivamente; Q5_K_M ronda los 3 GB.
- GPU recomendadas: A100 o H100 para contexto de 256K y despliegue concurrente; RTX 4090 (24 GB) para BF16 con contexto moderado.
- GPU de consumo: cabe en RTX 4090, RTX 3090 y, en cuantización Q5_K_M o NVFP4, en tarjetas de 8-12 GB.
- Opciones de despliegue: transformers (librería declarada, con `custom_code`), y previsiblemente vLLM o TGI para servir en producción; llama.cpp u Ollama solo si existe conversión GGUF, que no se confirma en la información disponible.
- Latencia y throughput: no disponibles.

## Comparativa con modelos similares

| Modelo | Parámetros | Contexto | Licencia | Notas |
|---|---|---|---|---|
| Dory1.0-4B | ≈4B | 256K | OpenMDW-1.1 | Arquitectura looped con cómputo elástico |
| Qwen3.5-4B | ≈4B | no disponible | no disponible | Comparable en tamaño; sin datos de contexto en la información |
| Qwen3.5-9B | ≈9B | no disponible | no disponible | Mayor tamaño, más cómputo por token |
| Gemma 4 26B A4B | 26B totales (MoE) | no disponible | no disponible | Mezcla de expertos con ~4B activos |
| Qwen3.6-35B-A3B | 35B totales (MoE) | no disponible | no disponible | Mezcla de expertos con ~3B activos |

No se dispone de resultados comparativos completos más allá de SciCode, por lo que la comparación de rendimiento queda limitada a ese dato.

## Limitaciones y advertencias

- Idiomas: solo inglés declarado; el rendimiento en castellano no está garantizado ni evaluado.
- Riesgo de alucinación inherente a los modelos de 4B, especialmente en tareas de conocimiento factual y contextos muy largos.
- Esta publicación incorpora modificaciones no oficiales (SWA y plantilla de chat) respecto al checkpoint de NVIDIA; los resultados pueden diferir de los publicados por el fabricante.
- Las etiquetas «uncensored» y «abliterated» sugieren que se han relajado los mecanismos de rechazo, lo que incrementa el riesgo de contenido inapropiado y exige filtrado en producción.
- La licencia OpenMDW-1.1 permite uso comercial, pero conviene revisar sus términos completos antes de desplegar.
- El uso de `custom_code` en transformers implica ejecutar código remoto del repositorio; auditar antes de cargar en entornos sensibles.
- El contexto de 256K no implica calidad uniforme en toda la ventana; el rendimiento en el extremo superior no está documentado.
- No se confirma soporte de tool calling, visión ni audio; verificar antes de diseñar agentes que dependan de ello.

## Enlaces

- Repositorio Hugging Face: https://huggingface.co/MC7ever/NVIDIA-Nemotron-Labs-Dory1.0-4B-BF16
- Modelo base: https://huggingface.co/nvidia/NVIDIA-Nemotron-Labs-Dory1.0-4B-BF16
- Página de desarrolladores Nemotron: https://developer.nvidia.com/nemotron
- Licencia OpenMDW-1.1: https://openmdw.ai/license/1-1/
- Texto de la licencia: https://raw.githubusercontent.com/OpenMDW/OpenMDW/refs/heads/main/1.1/LICENSE.OpenMDW-1.1
- Discord de NVIDIA AI Developer: https://discord.gg/9xpKQtVvrk
- Plantilla de chat de referencia (DavidAU): https://huggingface.co/DavidAU/Inkling-2-Mini-26B-Heretic-Uncensored-Turbo-Brilliance-50X-V2-AGI/blob/main/README.md?code=true
