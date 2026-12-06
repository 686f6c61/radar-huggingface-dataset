# addiesam/Qwen3.8-27B_qvb8r_2e-3_fp16

## Resumen

Qwen3.8-27B_qvb8r_2e-3_fp16 es un paquete de pesos comprimidos del modelo Qwen/Qwen3.8-27B, publicado por el investigador independiente addiesam (Dr. Addie Sam). No es un modelo nuevo ni un fine-tune: es una versión comprimida del modelo base de Qwen con un formato propietario denominado QVB8R, disenado para ejecutarse exclusivamente en el motor de inferencia QVB8 del mismo autor. El modelo base es un transformer híbrido con capas Gated-DeltaNet y atención, con entrada de visión, de aproximadamente 27.000 millones de parámetros.

La innovación principal del paquete es la compresión con cota L-infinito certificada: para cada peso restaurado, el error absoluto frente al peso original en bf16 es inferior a tau = 0,002, y el error máximo real encontrado es 0,001999. A diferencia de la cuantización tradicional, que se evalúa por medias (perplejidad o benchmarks), este formato controla el peor caso por tensor, lo que reduce artefactos puntuales como palabras erróneas o caracteres de otro idioma en medio de una respuesta.

El paquete ocupa 14,2 GB en disco (frente a los aproximadamente 54 GB del modelo en bf16), con una media de 3,88 bits por peso en los 506 tensores comprimidos. La torre de visión no se comprime y se almacena en bf16 exacto. El paquete no es cargable con transformers ni con otros motores: requiere el motor QVB8 v1.2.0 o superior. La licencia es Apache-2.0, heredada del modelo base.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer híbrido Gated-DeltaNet + atención, con torre de visión (modelo base Qwen3.8-27B) |
| Parametros totales | 463.401.712 (dato de safetensors del repo del paquete); el modelo base Qwen3.8-27B tiene aproximadamente 27.000 millones |
| Parametros activos | no disponible |
| Longitud de contexto | no disponible |
| Tipos de cuantizacion | QVB8R con cota L-infinito, tau = 0,002; media de 3,88 bits por peso en los tensores comprimidos; certificado para fp16 (`restore: fp16`) |
| Idiomas soportados | no disponible |
| Licencia | Apache-2.0 |
| Formato de pesos | QVB8R (safetensors para la torre de visión en bf16); requiere el motor QVB8, no compatible con transformers |

## Arquitectura y entrenamiento

El modelo base Qwen3.8-27B emplea una arquitectura híbrida que combina capas Gated-DeltaNet (un tipo de modelo de espacio de estados con compuertas) con capas de atención, e incluye una torre de visión para entrada de imágenes. No se dispone de información sobre el número de tokens de entrenamiento, la composición del dataset ni si se aplicaron técnicas de RLHF o DPO, ya que la model card del paquete no los detalla.

La innovación técnica del paquete es el esquema de compresión QVB8R. Cada matriz de pesos se empaqueta con un ancho de bits por fila y se verifica después del empaquetado: el error máximo entre el valor restaurado y el peso original en bf16 se registra por tensor en `manifest.json` (campo `max_err`), y ningún tensor supera tau. El empaquetado no usa datos de calibración, solo los pesos. El motor QVB8 decodifica los pesos comprimidos en la GPU dentro de sus propios kernels CUDA. El paquete incluye un modelo draft DFlash2 (Qwen3.8-27B-DFlash2_qvb8r_5e-3_fp16, 1,5 GB) para decodificación especulativa con DRAFT_K=7.

## Capacidades

- Generación de texto y conversación multi-turno, heredadas del modelo base Qwen3.8-27B.
- Entrada de visión: la torre de visión se conserva en bf16 exacto, por lo que las características de imagen no sufren error de compresión.
- Razonamiento y matemáticas: capacidades propias del modelo base, aunque no se documentan resultados específicos en la información disponible.
- Generación de código: no documentada explícitamente en la model card del paquete.
- Tool calling / function calling: no documentado en la información disponible.
- Soporte de agentes y razonamiento multi-paso: no documentado en la información disponible.
- Capacidades multilingües: no documentadas en la información disponible.
- Decodificación especulativa mediante el modelo draft DFlash2 incluido en la familia de paquetes.

## Casos de uso

- Despliegue de un modelo de 27.000 millones de parámetros en hardware de gama consumer: el paquete de 14,2 GB permite ejecutar el modelo con el motor QVB8 en GPUs con menos VRAM que la necesaria para el modelo en bf16 (unos 54 GB), manteniendo una cota de error controlada por peso.
- Investigación en compresión de modelos: el paquete sirve como referencia reproducible para estudiar el efecto de una cota L-infinito frente a la cuantización por medias, con el error máximo por tensor registrado en `manifest.json`.
- Evaluación de robustez ante artefactos de cuantización: al controlar el peor caso por peso, es adecuado para experimentos que miden la aparición de tokens erróneos o cambios de idioma en la salida.
- Aplicaciones multimodales con imagen: la torre de visión en bf16 exacto permite tareas de descripción de imágenes o respuesta a preguntas visuales sin degradación en la extracción de características.
- Servicio de chat local: el motor QVB8 expone un servidor en el puerto 8080 y un cliente de chat, lo que permite montar un servicio conversacional en una máquina única.
- Prototipado con decodificación especulativa: el modelo draft DFlash2 de 1,5 GB permite probar configuraciones de decodificación especulativa (DRAFT_K=7) sobre el modelo objetivo comprimido.
- Reproducción de investigación: los dos papers asociados (Zenodo) describen el contrato de compresión y su aplicación a pesos, caché KV y activaciones, lo que facilita replicar los experimentos.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible.

## Requisitos de hardware

- VRAM estimada para inferencia: no disponible de forma explícita; el paquete ocupa 14,2 GB en disco y el motor decodifica los pesos en la GPU, por lo que se requiere VRAM suficiente para los pesos decodificados y la caché KV. El modelo base en bf16 requeriría aproximadamente 54 GB solo para pesos.
- GPU recomendadas: no disponibles en la información proporcionada; el autor menciona que necesita máquinas para probar otras generaciones de GPU.
- Cabe en GPU consumer: no confirmado; el tamaño del paquete (14,2 GB) sugiere que podría caber en GPUs con 24 GB o más, pero no se documenta.
- Opciones de despliegue: exclusivamente el motor QVB8 (v1.2.0 o superior), disponible en github.com/addiesam/qvb8; no es compatible con vLLM, llama.cpp, Ollama ni TGI.
- Latencia y throughput: no disponibles.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Formato | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| Qwen3.8-27B_qvb8r_2e-3_fp16 | ~27.000 M (base); 463 M en safetensors del repo | no disponible | QVB8R, solo motor QVB8 | Apache-2.0 | Hugging Face, 103 descargas |
| Qwen3.8-27B_qvb8_1e-3_fp16 | ~27.000 M (base) | no disponible | QVB8, 22,2 GB, tau 1e-3 | Apache-2.0 | Hugging Face |
| Qwen/Qwen3.8-27B (bf16) | ~27.000 M | no disponible | safetensors bf16 | Apache-2.0 | Hugging Face |
| Qwen3.5-9B_qvb8_1e-3_fp16 | ~9.000 M (base) | no disponible | QVB8, 7,6 GB, tau 1e-3 | Apache-2.0 | Hugging Face |

## Limitaciones y advertencias

- El paquete no se carga con transformers ni con otros motores de inferencia: requiere el motor QVB8 v1.2.0 o superior, lo que limita su integración en pipelines estándar.
- La cota L-infinito cubre solo los pesos almacenados; no garantiza que las respuestas del modelo sean idénticas a las del original ni correctas. Diferencias en el motor, el tamaño de batch o el orden de las operaciones en coma flotante producen salidas ligeramente distintas.
- El dato de parámetros totales de safetensors (463.401.712) no coincide con los aproximadamente 27.000 millones del modelo base; probablemente refleja solo los tensores almacenados en ese fichero (la torre de visión), pero no se documenta con claridad.
- No se documentan sesgos conocidos, riesgo de alucinación específico, limitaciones de contexto o de idioma del paquete.
- El autor es un investigador independiente y advierte que no ofrece garantía alguna; el motor incluye un descargo de responsabilidad completo en su README.
- La licencia Apache-2.0 permite uso comercial, pero se hereda del modelo base Qwen; conviene verificar las condiciones del modelo original.
- El número de descargas (103) y de likes (0) es bajo, lo que sugiere poca validación por parte de la comunidad.

## Enlaces

- Paquete en Hugging Face: https://huggingface.co/addiesam/Qwen3.8-27B_qvb8r_2e-3_fp16
- Modelo base: https://huggingface.co/Qwen/Qwen3.8-27B
- Motor de inferencia QVB8: https://github.com/addiesam/qvb8
- Paquete alternativo QVB8 tau 1e-3: https://huggingface.co/addiesam/Qwen3.8-27B_qvb8_1e-3_fp16
- Modelo draft DFlash2: https://huggingface.co/addiesam/Qwen3.8-27B-DFlash2_qvb8r_5e-3_fp16
- Paquete Qwen3.5-9B: https://huggingface.co/addiesam/Qwen3.5-9B_qvb8_1e-3_fp16
- Modelo draft Qwen3.5-9B: https://huggingface.co/addiesam/Qwen3.5-9B-DFlash_qvb8_1e-3
- Paper I (contrato de compresión): https://doi.org/10.5281/zenodo.23815007
- Paper II (pesos, caché KV y activaciones): https://doi.org/10.5281/zenodo.23816044
- Patrocinio del autor: https://github.com/sponsors/addiesam
