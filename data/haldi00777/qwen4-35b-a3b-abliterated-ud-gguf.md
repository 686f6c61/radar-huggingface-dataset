# Haldi00777/Qwen4-35B-A3B-abliterated-UD-GGUF

## Resumen

Qwen4-35B-A3B-abliterated-UD-GGUF es una cuantización dinámica en formato GGUF de un modelo Qwen4 de 35.000 millones de parámetros totales con 3.000 millones activos (arquitectura MoE, mixture-of-experts), publicado por el usuario Haldi00777 sobre el modelo base cuantizado `unsloth/Qwen4-35B-A3B-GGUF`. La variante "abliterated" indica que se ha aplicado una técnica de ablación direccional para eliminar la capa de rechazo del modelo base, orientada a usos de red-teaming y generación sin restricciones de contenido.

El modelo se distribuye exclusivamente como pesos GGUF para `llama.cpp`, con cuantizaciones dinámicas (etiqueta UD) en nueve niveles, y admite la modalidad image-text-to-text según los metadatos del repositorio. El repositorio ocupa 272,4 GB, lo que refleja la inclusión de múltiples cuantizaciones del modelo completo en un único espacio.

Es relevante ahora porque combina tres tendencias activas en IA open source: arquitecturas MoE eficientes en cómputo activo, cuantizaciones dinámicas optimizadas para inferencia local y variantes abliterated para investigación en seguridad y evaluación de sesgos. La licencia Apache-2.0 permite uso comercial, pero el proceso de abliteración introduce caveats importantes de calidad y seguridad.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer MoE (mixture-of-experts), según tags del repo |
| Parametros totales | 35B (según nombre del modelo; recuento sin verificar) |
| Parametros activos | 3B (según nombre del modelo; recuento sin verificar) |
| Longitud de contexto | No disponible (tag "long-context" sin cifra) |
| Tipos de cuantizacion | GGUF dinámico (UD), 9 niveles según la model card |
| Idiomas soportados | en, zh |
| Licencia | Apache-2.0 |
| Formato de pesos | GGUF (llama.cpp) |

## Arquitectura y entrenamiento

El modelo base es un transformer con arquitectura MoE que activa aproximadamente 3.000 millones de parámetros de un total de 35.000 millones, lo que reduce el coste de inferencia por token frente a un modelo denso del mismo tamaño. Los tags del repositorio mencionan `long-context`, `reasoning`, `lora` y `tensor-transplant`, lo que sugiere que la variante abliterated se obtuvo mediante una combinación de ablación direccional y posiblemente un transplante de tensores o LoRA correctivo. No se dispone de detalles sobre el número de tokens de entrenamiento, la composición del dataset ni si hubo fases de RLHF o DPO.

La cuantización es de tipo dinámico (UD, "Unsloth Dynamic"), una técnica que asigna distinto número de bits por capa según su sensibilidad, preservando mejor la calidad en capas críticas frente a cuantizaciones uniformes. La model card indica que están disponibles los nueve niveles de cuantización y que existe un LoRA P3 activo, aunque no se detalla su función exacta.

## Capacidades

- Generación de texto y razonamiento multi-paso, con tag explícito `reasoning`.
- Procesamiento de imagen y texto (pipeline `image-text-to-text`).
- Soporte de contexto largo (tag `long-context`, sin cifra concreta).
- Capacidades multilingües limitadas a inglés y chino.
- Orientado a red-teaming y generación sin filtros de contenido (tag `red-teaming`, `uncensored`).
- Compatible con `llama.cpp` para inferencia local.
- No se documenta soporte explícito de tool calling o function calling en la información disponible.

## Casos de uso

- Red-teaming y evaluación de seguridad: el modelo, al estar abliterated, permite generar respuestas que el modelo base rechazaría, lo que resulta útil para auditar filtros de seguridad y construir datasets adversarios.
- Investigación sobre alineación y sesgos: comparar las respuestas del modelo abliterated frente al base permite medir el efecto de la ablación sobre la calidad y la seguridad.
- Inferencia local en hardware de consumo: al ser MoE con 3B activos y estar cuantizado en GGUF, puede ejecutarse en GPUs consumer con `llama.cpp` u Ollama, algo inviable para un modelo denso de 35B.
- Procesamiento de documentos con imágenes: el pipeline `image-text-to-text` permite extraer información de capturas, diagramas o documentos escaneados en inglés o chino.
- Generación de contenido creativo sin restricciones editoriales: escritura de ficción o guiones donde el modelo base aplicaría rechazos.
- Experimentación con cuantizaciones dinámicas: el repositorio ofrece nueve niveles UD, útil para estudiar el compromiso entre tamaño, latencia y calidad.
- Prototipado de asistentes bilingües inglés-chino en entornos sin acceso a API.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible.

## Requisitos de hardware

- VRAM estimada: no disponible de forma oficial. Como referencia orientativa, un MoE de 35B en GGUF Q4 ocupa aproximadamente 20-22 GB de pesos, pero el repositorio no publica cifras por nivel de cuantización.
- GPU recomendadas: no disponibles. Por tamaño de pesos, un modelo de 35B en Q4 requiere GPUs con 24 GB o más (RTX 3090/4090, A6000) o el uso de offload a RAM del sistema.
- Cabe en GPU consumer: probablemente sí en RTX 4090 (24 GB) con cuantizaciones bajas (Q3/Q4), aunque no hay confirmación del autor.
- Opciones de despliegue: `llama.cpp`, Ollama, LM Studio y cualquier runtime compatible con GGUF. No se menciona soporte de vLLM o TGI para esta variante.
- Latencia y throughput: no disponibles.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Licencia | Formato | Notas |
|---|---|---|---|---|---|
| Qwen4-35B-A3B-abliterated-UD-GGUF | 35B totales / 3B activos | No disponible | Apache-2.0 | GGUF | Variante abliterated, 9 niveles UD |
| unsloth/Qwen4-35B-A3B-GGUF | 35B totales / 3B activos | No disponible | Apache-2.0 | GGUF | Modelo base cuantizado, sin abliterar |
| SC117/Qwen4-35B-A3B-abliterated-UD-GGUF | 35B totales / 3B activos | No disponible | Apache-2.0 | GGUF | Variante abliterated de referencia enlazada en la model card |
| SC117/Qwen4-35B-A3B-abliterated-GSQ-RCO-GGUF | 35B totales / 3B activos | No disponible | Apache-2.0 | GGUF | Cuantización GSQ-RCO alternativa |

No se dispone de datos de rendimiento comparativo entre estas variantes.

## Limitaciones y advertencias

- La abliteración elimina la capa de rechazo del modelo, lo que aumenta el riesgo de generar contenido dañino, sesgado o ilegal; no es apto para producción sin filtros externos.
- Riesgo de alucinación no cuantificado; no hay benchmarks publicados.
- Solo se declaran inglés y chino; el rendimiento en castellano no está garantizado.
- La cuantización GGUF introduce pérdida de calidad respecto al modelo en precisión completa, especialmente en niveles bajos.
- El recuento de parámetros no está verificado y el tamaño del repositorio (272,4 GB) no debe usarse para inferir el tamaño de una cuantización concreta.
- Aunque la licencia Apache-2.0 permite uso comercial, el uso de una variante abliterated puede incumplir políticas de proveedores o marcos regulatorios de contenido.
- No se documenta soporte de tool calling, agentes o modo thinking explícito.
- El autor tiene 0 descargas y 0 likes, por lo que no hay evidencia comunitaria de calidad o estabilidad.

## Enlaces

- Hugging Face: https://huggingface.co/Haldi00777/Qwen4-35B-A3B-abliterated-UD-GGUF
- Modelo base: https://huggingface.co/unsloth/Qwen4-35B-A3B-GGUF
- Variante de referencia enlazada en la model card: https://huggingface.co/SC117/Qwen4-35B-A3B-abliterated-UD-GGUF
- Variante GSQ-RCO: https://huggingface.co/SC117/Qwen4-35B-A3B-abliterated-GSQ-RCO-GGUF
- Variante Strata: https://huggingface.co/SC117/Qwen4-35B-A3B-abliterated-Strata
- Variante Basalt: https://huggingface.co/SC117/Qwen4-35B-A3B-abliterated-Basalt
- Variante Swift: https://huggingface.co/SC117/Swift-Qwen4-35B-A3B-abliterated-GSQ-RCO-GGUF
