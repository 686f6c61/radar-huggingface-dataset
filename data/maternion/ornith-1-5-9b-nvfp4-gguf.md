# maternion/Ornith-1.5-9B-NVFP4-GGUF

## Resumen

Ornith-1.5-9B-NVFP4-GGUF es una conversión no oficial a formato GGUF del checkpoint mixto de precisión Ornith-1.5-9B-NVFP4, publicado por el usuario maternion. El modelo subyacente, Ornith-1.5-9B, lo desarrolla ornith-ai y se presenta como una evolución de Ornith-1.0 (construido sobre Qwen3.5 y Gemma4 con preentrenamiento continuado y post-entrenamiento adicional), ampliando un bucle de auto-mejora que optimiza conjuntamente la generación de tareas, la construcción de scaffolds y los rollouts de soluciones mediante aprendizaje por refuerzo.

La particularidad de esta conversión es que preserva los pesos cuantizados originales sin desquantizar: las capas FFN permanecen en NVFP4 (4,5 bits por peso en super-bloques de 64 pesos) y las proyecciones de atención en F8_E4M3 (8 bits por peso) con sus escalas por tensor y escalas de activación estáticas. El archivo completo ronda los 6,6 bits por peso efectivos, ya que el embedding en BF16, las puertas SSM y la capa MTP ocupan una fracción importante en un modelo de 9B.

El modelo cuenta con 9.197.094.193 parámetros, licencia MIT, pipeline de generación de texto y capacidades multimodales (incluye proyector de visión). Requiere una compilación de llama.cpp igual o superior a b12818, que incorpora soporte para escalas de cuantización FP8 y NVFP4.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer híbrido con capas SSM y atención (basado en Qwen3.5/Gemma4), capa MTP y proyector de visión |
| Parametros totales | 9.197.094.193 |
| Parametros activos | No aplica (no es MoE) |
| Longitud de contexto | No disponible |
| Tipos de cuantizacion | NVFP4 (FFN, 4,5 bpw), F8_E4M3 (atención, 8 bpw), BF16 (embedding, puertas SSM, capa MTP), F32 (escalas y normas) |
| Idiomas soportados | No disponible |
| Licencia | MIT |
| Formato de pesos | GGUF (llama.cpp), con tensores NVFP4/FP8/BF16 y escalas externas |

## Arquitectura y entrenamiento

Ornith-1.5-9B emplea una arquitectura híbrida que combina capas de atención con capas SSM (state space models), según se deduce de la presencia de puertas SSM alpha/beta en BF16 dentro del checkpoint. Incluye además una capa MTP (multi-token prediction) y un proyector de visión independiente, lo que confirma capacidades multimodales. El modelo deriva de Ornith-1.0, que a su vez se construyó sobre Qwen3.5 y Gemma4 con preentrenamiento continuado, mid-training y post-entrenamiento.

El entrenamiento de Ornith-1.5 se basa en un bucle de auto-mejora end-to-end: en lugar de depender de tareas curadas manualmente y harnesses diseñados a mano, el sistema genera continuamente nuevas tareas de entrenamiento, descubre estrategias efectivas para resolverlas y mejora la política mediante aprendizaje por refuerzo. La model card original menciona el diseño de recompensas para tareas, harness y rollouts, aunque los detalles completos no están disponibles en la información proporcionada. El checkpoint NVFP4 se generó con ModelOpt en precisión mixta: 104 capas FP8 (atención) y 97 capas W4A16_NVFP4 (FFN, group size 16).

## Capacidades

- Generación de texto conversacional multi-turno.
- Razonamiento y resolución de tareas complejas mediante el bucle de auto-mejora entrenado con RL.
- Procesamiento de imágenes: incluye proyector de visión (mmproj) en BF16, lo que habilita entrada multimodal.
- Decodificación especulativa: dispone de un draft oficial (Ornith-1.5-9B-DFlash) convertible a GGUF para acelerar la generación.
- Predicción multi-token (capa MTP) integrada en la arquitectura.
- Capacidades multilingües: no disponible en detalle.
- Soporte de tool calling y function calling: no disponible en la información proporcionada.
- Soporte de agentes y razonamiento multi-paso: no disponible en detalle, aunque el entrenamiento con rollouts sugiere orientación a tareas agénticas.

## Casos de uso

- Asistente conversacional local: el modelo puede mantener conversaciones multi-turno en hardware de consumo gracias a su cuantización NVFP4/FP8 de ~7,38 GiB, desplegable con llama.cpp en CPU, CUDA, ROCm o Metal.
- Análisis de documentos con imágenes: el proyector de visión permite procesar capturas, diagramas o documentos escaneados junto con texto, útil en herramientas de extracción de información.
- Generación de código asistida en local: un modelo de 9B con licencia MIT puede integrarse en editores o pipelines sin restricciones comerciales, ejecutándose en una GPU de consumo.
- Prototipado de agentes autónomos: el entrenamiento con rollouts y recompensas sugiere buen desempeño en tareas de planificación y ejecución por pasos, adecuado para experimentación en investigación.
- Inferencia de bajo coste en producción: la cuantización mixta de 6,6 bits por peso reduce los requisitos de VRAM frente al checkpoint original, permitiendo servir el modelo en GPUs de gama media.
- Aceleración con decodificación especulativa: cargando el draft DFlash con `-md` se puede aumentar el throughput en entornos con latencia crítica.
- Investigación en auto-mejora de modelos: útil para estudiar los efectos del bucle de generación de tareas y RL sobre el rendimiento final.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la información disponible.

El único dato de rendimiento medido es de la conversión: en ROCm (AMD Radeon RX 9060 XT) con `-dev ROCm0 -ngl 99 -c 2048`, se obtuvieron 10,4 t/s en procesamiento de prompt y 30,9 t/s en generación.

## Requisitos de hardware

- VRAM estimada: el archivo GGUF principal ocupa 7,38 GiB; con el proyector de visión (0,86 GiB) y el draft especulativo (2,42 GiB) se aproxima a 10,7 GiB en total si se cargan todos.
- GPU recomendadas: AMD Radeon RX 9060 XT (medido), GPUs con soporte CUDA/HIP o Metal; cualquier GPU con al menos 8-10 GiB de VRAM para el modelo principal.
- Cabe en GPU de consumo: sí, en tarjetas con 8 GiB o más (RTX 3060 12 GB, RTX 4060 Ti 16 GB, RX 7600 XT, etc.).
- Opciones de despliegue: llama.cpp (build b12818 o superior, commit a38695013), con backends CPU, CUDA, HIP/ROCm y Metal. No es compatible con versiones anteriores de llama.cpp ni con llama-quantize para recuantizar.
- Latencia y throughput: 10,4 t/s de prompt y 30,9 t/s de generación en RX 9060 XT con ROCm; el resto de configuraciones no disponible.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Licencia | Formato | Notas |
|---|---|---|---|---|---|
| Ornith-1.5-9B-NVFP4-GGUF | 9,2B | No disponible | MIT | GGUF mixto NVFP4/FP8/BF16 | Conversión no oficial, requiere llama.cpp b12818+ |
| Ornith-1.5-9B (original) | 9,2B | No disponible | MIT | Safetensors NVFP4 | Checkpoint oficial de ornith-ai |
| Ornith-1.5-9B-GGUF (oficial) | 9,2B | No disponible | MIT | GGUF | Incluye mmproj BF16 oficial |
| Ornith-1.0 | No disponible | No disponible | No disponible | No disponible | Predecesor, base Qwen3.5/Gemma4 |

No se dispone de datos de benchmarks para establecer comparaciones de rendimiento con alternativas de la misma categoría.

## Limitaciones y advertencias

- Conversión no oficial: no está afiliada ni respaldada por ornith-ai; el soporte y la validación corren a cargo del conversor.
- Requiere llama.cpp b12818 o superior (commit a38695013); las versiones anteriores rechazan los tipos o cargan sin escalas, produciendo resultados incorrectos.
- No se puede recuantizar con llama-quantize: los tensores NVFP4 y FP8 son tipos de almacenamiento con escalas externas.
- Riesgo de alucinación inherente a los modelos de lenguaje; no se han publicado evaluaciones de fiabilidad en la información disponible.
- Sesgos conocidos: no disponible.
- Idiomas soportados: no disponible; no se puede garantizar calidad multilingüe.
- Longitud de contexto: no disponible; el ejemplo de uso emplea `-c 4096`, pero no confirma el máximo del modelo.
- Licencia MIT: permite uso comercial, pero el modelo base y los pesos originales deben verificarse contra la licencia de ornith-ai.
- El rendimiento medido corresponde a una única GPU AMD; no hay datos de throughput en otras plataformas.

## Enlaces

- Hugging Face (conversión): https://huggingface.co/maternion/Ornith-1.5-9B-NVFP4-GGUF
- Modelo base NVFP4: https://huggingface.co/ornith-ai/Ornith-1.5-9B-NVFP4
- Modelo original: https://huggingface.co/ornith-ai/Ornith-1.5-9B
- GGUF oficial: https://huggingface.co/ornith-ai/Ornith-1.5-9B-GGUF
- Draft especulativo: https://huggingface.co/ornith-ai/Ornith-1.5-9B-DFlash
- Licencia: https://huggingface.co/ornith-ai/Ornith-1.5-9B/blob/main/LICENSE
- llama.cpp: https://github.com/ggml-org/llama.cpp
- Commit de soporte NVFP4/FP8: https://github.com/ggml-org/llama.cpp/commit/a38695013
- Pull request: https://github.com/ggml-org/llama.cpp/pull/28898
