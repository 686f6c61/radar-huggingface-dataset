# hletrd/gemma-4-12B-it-Uncensored-NVFP4

## Resumen
Gemma 4 12B it Uncensored NVFP4 es una variante cuantizada y "abliterada" del modelo multimodal google/gemma-4-12B-it, publicada por el usuario hletrd en Hugging Face. Consiste en los pesos del modelo base convertidos a formato NVFP4 (FP4 de NVIDIA) mediante ModelOpt y sometidos a un proceso de abliteration que elimina o atenua los mecanismos de rechazo del modelo de instrucciones original.

El modelo mantiene la arquitectura `gemma4_unified` y la tubería `any-to-any` (entrada/salida multimodal, con soporte image-text-to-text), con 12.000 millones de parámetros nominales y un repositorio de 8,3 GB, coherente con la cuantización a 4 bits de precisión. Su interés radica en ofrecer una variante sin rechazos fuertes del modelo base apto para cargas de trabajo de investigación o generación sin filtros adicionales, manteniendo el formato NVFP4 para despliegue eficiente en hardware NVIDIA Blackwell.

La ficha se basa exclusivamente en la información pública disponible del repositorio; muchos detalles técnicos (contexto, idiomas, datos de entrenamiento) no están documentados en la model card.

## Especificaciones tecnicas
| Parametro | Valor |
|---|---|
| Arquitectura | gemma4_unified (transformer multimodal, cadena de tubería any-to-any) |
| Parametros totales | 12B (según el nombre del modelo; recuento no verificado) |
| Parametros activos | no disponible |
| Longitud de contexto | no disponible |
| Tipos de cuantizacion | NVFP4 (4 bits, formato FP4 de NVIDIA, generado con ModelOpt); repo etiquetado también con "8-bit" |
| Idiomas soportados | no disponible |
| Licencia | apache-2.0 |
| Formato de pesos | safetensors (transformers); repositorio de 8,3 GB |

## Arquitectura y entrenamiento
El modelo deriva de google/gemma-4-12B-it, con arquitectura `gemma4_unified` y soporte multimodal de tipo "any-to-any" (procesado conjunto de imagen y texto como entrada). Los pesos originales se han cuantizado a NVFP4, un formato de coma flotante de 4 bits orientado a las unidades tensor de las GPU NVIDIA Blackwell, mediante la cadena ModelOpt. Adicionalmente, se ha aplicado un procedimiento de abliteration para reducir los rechazos del modelo instruct.

No se dispone de información sobre los datos de entrenamiento del modelo base, la composición del dataset, el número de tokens vistos, ni sobre si hubo etapas de RLHF, DPO o algún otro proceso de preferencias. Tampoco se documenta la metodología exacta de abliteration aplicada. La model card incluye una referencia arXiv (2607.02770) como etiqueta, pero no se especifica su relación con el modelo.

## Capacidades
- Generación de texto y razonamiento conversacional (heredado del modelo instruct google/gemma-4-12B-it).
- Capacidades multimodales de entrada imagen+texto (pipeline image-text-to-text, any-to-any).
- Comportamiento "uncensored": reducción de negativas o rechazos mediante abliteration.
- Soporte de tool calling / function calling: no disponible como dato explícito en la model card.
- Capacidades de agentes y multi-step reasoning: no disponible.
- Capacidades multilingües específicas: no disponible.
- Modo "thinking" y etiquetas think: no disponible en la documentación.

## Casos de uso
- Investigación en seguridad y alineamiento: evaluar el impacto de la abliteration sobre la tasa de rechazos, la toxicidad y la calidad general frente al modelo base google/gemma-4-12B-it en tareas controladas.
- Generación creativa sin filtros: construcción de guiones, relatos o diálogos de ficción donde el modelo base tiende a negarse o autocensurarse.
- Experimentación multimodal en laboratorio: flujos de imagen-a-texto con cuantización 4 bits para prototipos de extracción de información visual (OCR, descripción de escenas) en entornos de investigación.
- Evaluación comparativa de cuantización NVFP4: benchmark de degradación de calidad frente a los pesos FP16/BF16 originales en tasks de razonamiento y visión, útil para validar pipelines ModelOpt.
- Red teaming de productos: generar casos adversarios y respuestas sin filtro para probar filtros de moderación downstream en una plataforma.
- Despliegue interno en GPU Blackwell: inferencia on-premise de un modelo 12B multimodal 4 bits para pruebas de concepto con ahorro de memoria, siempre que el caso de uso no requiera la política de seguridad oficial de Google.

## Benchmarks y rendimiento
No se han publicado resultados de benchmarks en la información disponible.

## Requisitos de hardware
- VRAM estimada para inferencia: en torno a 7-8 GB solo para pesos NVFP4 (12B × 4 bits ≈ 6,0 GB + overhead de cuantización y buffers), sin contar la caché KV; contexto largo puede incrementar el consumo notablemente.
- GPU recomendadas: NVIDIA Blackwell (B100, B200, RTX 50xx) para aprovechar nativamente las instrucciones FP4; los formatos NVFP4 pueden no ejecutarse de forma óptima en arquitecturas anteriores (Hopper/Ada típicamente no tienen soporte nativo FP4).
- ¿Cabe en consumer GPU? Previsiblemente sí en RTX 50xx con 16 GB o más (p. ej. RTX 5080/5090); en RTX 4090 (Ada) el soporte NVFP4 no es nativo y podría degradar a emulación o fallar según kernels disponibles.
- Opciones de despliegue: transformers (etiqueta oficial), vLLM con kernels NVFP4 si están disponibles; llama.cpp/Ollama no soportan NVFP4 de forma nativa (requerirían reconversión a GGUF); TGI no disponible de forma confirmada.
- Latencia y throughput estimados: no disponibles en la documentación.

## Comparativa con modelos similares
| Modelo | Parámetros | Contexto | Cuantización | Licencia | Notas |
|---|---|---|---|---|---|
| hletrd/gemma-4-12B-it-Uncensored-NVFP4 | 12B | no disponible | NVFP4 | Apache-2.0 | Variante abliterada, acceso restringido (gated) |
| google/gemma-4-12B-it | 12B | no disponible | FP16/BF16 original | Gemma / términos de Google | Modelo base oficial; acceso sujeto a condiciones de Google |
| Variantes uncensored GGUF de Gemma 4 12B | 12B | no disponible | GGUF (Q4/Q5/Q8) | según autor | Compatibles con llama.cpp/Ollama en lugar de NVFP4 |
| Gemma 3 12B it (generación anterior) | 12B | 128k (según ficha oficial de Gemma 3) | FP16/BF16, GGUF | Gemma | Alternativa comparable pero de generación previa |

Advertencia: la información sobre modelos alternativos (Google Gemma 3, variantes GGUF) proviene del conocimiento general, no del repositorio evaluado.

## Limitaciones y advertencias
- La abliteration elimina los mecanismos de rechazo, lo que aumenta el riesgo de generar contenido dañino, sesgado o inapropiado; no debe exponerse sin filtros adicionales a usuarios finales.
- Riesgo de alucinación: probablemente igual o superior al del modelo base, agravado por la cuantización a 4 bits (pérdida de precisión esperada frente a FP16/BF16).
- Acceso restringido (gated): requiere aceptar condiciones en Hugging Face antes de descargar.
- Licencia Apache-2.0 en el repo, pero al derivar del modelo base de Google se debe verificar el cumplimiento de los términos de uso de Gemma (en particular restricciones de uso comercial y políticas de uso prohibido).
- Los idiomas soportados, longitud de contexto, datos de entrenamiento y benchmarks no están documentados; no es posible verificar calidad con garantías.
- Repositorio con 0 "likes" y solo 258 descargas en el momento de la consulta: soporte comunitario limitado y sin validación independiente conocida.
- Sin concreción sobre si el formato "8-bit" de la etiqueta se refiere a otro quant del mismo repo (p. ej. FP8 mezclado) o a una etiqueta heredada; se desaconseja inferir prestaciones exactas sin inspeccionar los archivos de configuración.

## Enlaces
- Página del modelo: https://huggingface.co/hletrd/gemma-4-12B-it-Uncensored-NVFP4
- Modelo base: https://huggingface.co/google/gemma-4-12B-it
- Paper referenciado en tags: https://arxiv.org/abs/2607.02770
- NVIDIA TensorRT Model Optimizer (herramienta referenciada en tags "modelopt"): https://github.com/NVIDIA/TensorRT-Model-Optimizer
