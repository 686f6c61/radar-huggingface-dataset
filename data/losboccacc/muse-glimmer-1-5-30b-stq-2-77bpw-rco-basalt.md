# LoSboccacc/Muse-Glimmer-1.5-30B-STQ-2.77bpw-RCO-Basalt

## Resumen

Muse-Glimmer-1.5-30B-STQ-2.77bpw-RCO-Basalt es una cuantización agresiva a baja precisión (2,77 bits por peso) del modelo denso meta-models/Muse-Glimmer-1.5-30B, publicada por el usuario LoSboccacc. No se trata de un modelo original, sino de una distribución empaquetada para el motor de inferencia Basalt, que emplea cuantización trellis del tipo STQ_PAIR1 junto con una asignación de bits por proyección guiada por RCO (una media ponderada de 2,7765 bpw repartida entre las 260 proyecciones de texto densas).

El objetivo del paquete es reducir el peso de los pesos STQ a 8,144 GiB dentro de un contenedor de 12,95 GiB (13,9 GB en el repositorio), manteniendo sin cambios todos los componentes que no son STQ: embeddings de tokens, cabeza de salida, normas centradas, torre de visión y el borrador especulativo DFlash 2, que se heredan del release NVFP4 del modelo base. Esto hace posible desplegar un modelo de 30.000 millones de parámetros en hardware más restringido conservando las capacidades de multimodalidad y decodificación especulativa del original.

Es relevante ahora porque permite probar el modelo base en configuraciones donde la versión en BF16 o incluso NVFP4 sería inviable, a costa de una pérdida de precisión aún no documentada. El repositorio es muy reciente (creado el 27 de diciembre de 2026) y no registra descargas ni valoraciones, con información pública muy limitada.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Densa (la model card indica "dense" y 260 proyecciones de texto); tipo concreto (transformer, MoE, híbrida) no disponible |
| Parametros totales | 30B según el nombre del modelo base; número exacto no disponible |
| Parametros activos | No aplica (el paquete se describe como denso); dato no disponible |
| Longitud de contexto | 393.216 tokens según el ejemplo de uso de la model card (límite máximo configurado en Basalt); contexto nativo del base no disponible |
| Tipos de cuantizacion | Pesos STQ_PAIR1 (trellis) a 2,77 bpw de media (2,7765 bpw ponderado); embeddings, cabeza, normas, visión y borrador DFlash 2 heredados de NVFP4; caché KV en NVFP4 según el ejemplo de uso |
| Idiomas soportados | No disponible |
| Licencia | Apache-2.0 (heredada del modelo base) |
| Formato de pesos | Contenedor `.basalt` propietario del motor Basalt; no en safetensors, GGUF ni ONNX |

## Arquitectura y entrenamiento

El paquete se construye sobre meta-models/Muse-Glimmer-1.5-30B, un modelo denso de aproximadamente 30.000 millones de parámetros del que no se detallan en la información disponible la arquitectura interna, el número de tokens de entrenamiento, la composición del dataset ni si hubo etapas de RLHF, DPO u otras. La cuantización aplica STQ_PAIR1, un esquema trellis de cuantización de vectores, sobre las 260 proyecciones de texto lineal densas, con una asignación de bits no uniforme por proyección guiada por RCO que da lugar a una media ponderada de 2,7765 bpw.

Los componentes excluidos de la cuantización trellis —embedding de tokens, cabeza de salida, normas centradas, torre de visión y borrador DFlash 2— se mantienen exactamente como en los packs NVFP4 (Muse-Glimmer-1.5-30B-NVFP4 y Muse-Glimmer-1.5-30B-NVFP4-assistant), de modo que conservan mayor precisión y soporte multimodal. El paquete incluye además soporte de decodificación especulativa mediante el borrador DFlash 2 (el ejemplo de uso configura `--spec 16`). No se han publicado detalles sobre el procedimiento de calibración, el tiempo de cuantización ni métricas de degradación.

## Capacidades

- Generación de texto autoregresiva sobre el modelo base de 30B (calidad concreta tras la cuantización a 2,77 bpw no documentada).
- Capacidades multimodales de visión, dado que la torre de visión se conserva del pack NVFP4 y el ejemplo de uso activa `--vision dynamic`.
- Decodificación especulativa con el borrador DFlash 2, que reduce la latencia de generación al predecir varios tokens por paso.
- Ventana de contexto configurable hasta 393.216 tokens en Basalt, con caché KV en formato NVFP4.
- Razonamiento, código, matemáticas, tool calling y uso como agente: capacidades del modelo base no detalladas en la información disponible; no se puede confirmar su presencia ni su degradación tras cuantizar.
- Idiomas soportados no disponibles.

## Casos de uso

- Despliegue de un modelo de 30B en hardware con menos de 16 GB de VRAM asignables a pesos: el pack reduce los pesos STQ a 8,14 GiB, por lo que combinado con una caché KV NVFP4 permite servir el modelo en GPUs de 16-24 GB.
- Aplicaciones multimodales en entornos con memoria limitada: la torre de visión se conserva sin cuantización trellis, por lo que tareas de descripción de imágenes o extracción de información de documentos pueden ejecutarse con el menor consumo de los pesos de texto.
- Generación de texto con contexto largo: la configuración de ejemplo admite hasta 393.216 tokens, útil para análisis de documentos extensos, revisión de código de gran volumen o memoria de conversaciones muy largas.
- Servicio con decodificación especulativa: el borrador DFlash 2 incluido permite servir respuestas de baja latencia en producción con Basalt, apropiado para asistentes interactivos.
- Evaluación comparativa de cuantizaciones: el pack está pensado para medir el impacto de STQ a 2,77 bpw frente a NVFP4 o GGUF GSQ-RCO, por lo que es apto para estudios de compresión y calidad.
- Inferencia local en estaciones de trabajo: el contenedor de 12,95 GiB cabe en un único disco NVMe convencional, lo que facilita reproducir experimentos en máquinas sin clúster.
- No es apto para pipelines estándar (vLLM, llama.cpp, TGI u Ollama), al requerir el motor Basalt.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible. La model card no incluye datos de MMLU, HumanEval, GSM8K ni de perplejidad tras la cuantización, ni comparación con el modelo base en BF16 o NVFP4.

## Requisitos de hardware

- Pesos en disco y en memoria: 12,95 GiB de contenedor `.basalt`, de los cuales 8,144 GiB corresponden a los pesos STQ_PAIR1.
- VRAM estimada para pesos: al menos ~9 GiB para pesos STQ más los componentes no cuantizados (embeddings, cabeza, normas, torre de visión y borrador); el total exacto en VRAM no está disponible.
- VRAM total estimada: no disponible; depende de la implementación de la caché KV NVFP4 y de la longitud de contexto configurada.
- GPUs recomendadas: no especificadas. Por tamaño de pesos, cabría previsiblemente en RTX 4090, RTX 3090, A6000, L40S, RTX 6000 Ada, RTX 5090 y similares con 24 GB o más; no hay confirmación oficial.
- Caben en GPUs de consumo: sí en modelos de 24 GB y presumiblemente en algunos de 16 GB, aunque la cifra exacta no está publicada.
- Opciones de despliegue: únicamente el motor Basalt (`basalt serve`), con las opciones `--kv nvfp4`, `--max-context`, `--max-running`, `--spec` y `--vision`. No hay soporte documentado para vLLM, llama.cpp, Ollama ni TGI.
- Latencia y throughput: no disponibles; no se han publicado mediciones.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Formato / cuantizacion | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| LoSboccacc/Muse-Glimmer-1.5-30B-STQ-2.77bpw-RCO-Basalt | 30B (base) | Hasta 393.216 tokens configurados en Basalt | `.basalt`, STQ_PAIR1 2,77 bpw | Apache-2.0 | Repositorio Hugging Face, 0 descargas |
| meta-models/Muse-Glimmer-1.5-30B | 30B (base) | No disponible | No disponible (modelo original) | Apache-2.0 | Modelo base |
| meta-models/Muse-Glimmer-1.5-30B-NVFP4 | 30B (base) | No disponible | NVFP4 | Apache-2.0 | Referencia de componentes no STQ |
| ISTA-DASLab/Muse-Glimmer-1.5-30B-GSQ-RCO-GGUF | 30B (base) | No disponible | GGUF, GSQ con asignación RCO | No disponible | Referencia de asignación RCO |
| florian862-art/Muse-Glimmer-1.5-30B-STQ-Basalt | 30B (base) | No disponible | `.basalt`, STQ | No disponible | Referencia del pack STQ |

Todos los comparables pertenecen a la misma familia del base Muse-Glimmer-1.5-30B; las diferencias están en el formato y la densidad de cuantización, no en parámetros ni arquitectura. Los valores concretos de rendimiento de cada variante no están disponibles.

## Limitaciones y advertencias

- La cuantización a 2,77 bits por peso es muy agresiva; es esperable cierta degradación en tareas sensibles a la precisión (matemáticas, código y razonamiento multi-paso), aunque no se han documentado métricas de pérdida.
- El modelo base tiene autoría "meta-models" y no existe documentación pública en la información proporcionada sobre sesgos, alucinación o rendimiento por idioma.
- La licencia Apache-2.0 se hereda del modelo base y de los packs NVFP4; es permisiva para uso comercial, pero conviene verificar las condiciones de las herramientas de cuantización (Basalt) y de los componentes referenciados.
- La longitud de contexto de 393.216 tokens es una configuración máxima del motor Basalt, no necesariamente el contexto nativo entrenado del modelo; un contexto superior al entrenado degrada la calidad.
- El formato `.basalt` es propietario del motor Basalt (jesdga95/basalt); sin ese motor no se pueden cargar los pesos, lo que limita la portabilidad frente a GGUF o safetensors.
- El repositorio es muy reciente (creado el 27-12-2026), sin descargas ni validaciones de la comunidad, y la documentación no incluye información sobre calibración, idiomas soportados ni benchmarks.
- No se dispone de resultados de perplejidad ni de evaluación de la asignación RCO por proyección, por lo que la fidelidad del pack respecto al base no puede confirmarse.
- El ejemplo de uso emplea `--max-running 3`, indicando que la concurrencia prevista es baja; no se han publicado cifras de throughput.

## Enlaces

- Repositorio del paquete: https://huggingface.co/LoSboccacc/Muse-Glimmer-1.5-30B-STQ-2.77bpw-RCO-Basalt
- Modelo base: https://huggingface.co/meta-models/Muse-Glimmer-1.5-30B
- Componentes NVFP4: https://huggingface.co/meta-models/Muse-Glimmer-1.5-30B-NVFP4
- Asistente NVFP4 (borrador DFlash 2): https://huggingface.co/meta-models/Muse-Glimmer-1.5-30B-NVFP4-assistant
- Referencia de asignación RCO (GSQ-GGUF): https://huggingface.co/ISTA-DASLab/Muse-Glimmer-1.5-30B-GSQ-RCO-GGUF
- Referencia del pack STQ-Basalt: https://huggingface.co/florian862-art/Muse-Glimmer-1.5-30B-STQ-Basalt
- Motor de inferencia Basalt: https://github.com/jesdga95/basalt
