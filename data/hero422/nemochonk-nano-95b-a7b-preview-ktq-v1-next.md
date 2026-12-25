# Hero422/nemochonk-nano-95B-a7b-preview-ktq-v1-next

## Resumen

NemoChonk-Nano-95B-A7B-Preview KTQ-V1-Next es una versión cuantizada del modelo multimodal mistralai/NemoChonk-Nano-95B-A7B-Preview, publicada por el usuario Hero422. El modelo original es un transformer de arquitectura MoE (mezcla de expertos) con capacidades de visión y pipeline image-text-to-text, con 95B de parámetros totales y 7B activos según la nomenclatura del ID. Esta variante ha sido cuantizada en formato KTQ-V1-Next con cuantización MXFP4, orientada específicamente a GPUs AMD RDNA 4 mediante ROCm y la librería de inferencia radiance 2.13.0.

La relevancia de esta ficha es limitada y experimental: la model card advierte explícitamente de que es un trabajo en progreso y que los archivos requieren un conjunto de plugins ktq-2.13.0-v1next1 que aún no está publicado, por lo que las versiones regulares de KTQ rechazan estos pesos. El formato de cuantización es de vista previa y puede ser reemplazado. El repositorio ocupa 48,7 GB y no cuenta con descargas ni likes en el momento de la consulta.

Al estar basada en un modelo Mistral, el uso está sujeto a la Mistral 5 Ecosystem Open Weight License, no a una licencia abierta permisiva estándar.

## Especificaciones técnicas

| Parámetro | Valor |
|---|---|
| Arquitectura | MoE (mezcla de expertos), base multimodal image-text-to-text; detalles internos del backbone no disponibles |
| Parámetros totales | 95B (según nomenclatura del ID); confirmación en repositorio no disponible |
| Parámetros activos | 7B (según nomenclatura del ID); confirmación en repositorio no disponible |
| Longitud de contexto | No disponible |
| Tipos de cuantización | KTQ-V1-Next con MXFP4 (los sufijos de archivo indican bits reales de expertos ×100) |
| Idiomas soportados | No disponibles |
| Licencia | Mistral 5 Ecosystem Open Weight License (license: other) |
| Formato de pesos | KTQ / MXFP4 para radiance 2.13.0 (no GGUF ni safetensors estándar según la model card) |

## Arquitectura y entrenamiento

El modelo original, mistralai/NemoChonk-Nano-95B-A7B-Preview, emplea una arquitectura MoE con 95B de parámetros totales y 7B activos, complementada con un componente de visión que habilita el pipeline image-text-to-text. No se dispone de información sobre el número de tokens de entrenamiento, la composición del dataset ni si se aplicaron técnicas de RLHF o DPO.

Esta variante concreta no ha sido entrenada desde cero: es una cuantización post-entrenamiento del modelo original realizada con el método KTQ-V1-Next en precisión MXFP4. Según la model card, el número que aparece en el nombre de cada archivo corresponde a los bits reales por peso de los expertos (incluyendo escalas) multiplicado por 100. Para cargar los pesos es necesario el plugin set ktq-2.13.0-v1next1, todavía no publicado, y las versiones regulares de KTQ rechazan estos archivos. El formato es experimental y puede sustituirse.

## Capacidades

- Generación de texto multimodal: el pipeline declarado es image-text-to-text, por lo que admite entradas de imagen y texto.
- Razonamiento y generación de texto: capacidades heredadas del modelo base Mistral; no se detallan en la model card.
- Soporte de tool calling y function calling: no disponible (no documentado).
- Soporte de agentes y razonamiento multi-paso: no disponible (no documentado).
- Capacidades multilingües: no disponibles (el campo de idiomas no está relleno).
- Capacidades especiales: cuantización MXFP4 optimizada para GPUs AMD RDNA 4 con ROCm; no se documentan modos de razonamiento ni audio.

## Casos de uso

- Inferencia multimodal en equipos AMD RDNA 4: el formato MXFP4 y las etiquetas amd/rocm/rdna4 apuntan a despliegues locales en GPUs Radeon de última generación mediante radiance, aunque requiere el plugin set ktq-2.13.0-v1next1 aún no publicado.
- Evaluación experimental de cuantización KTQ-V1-Next: el repositorio sirve para probar el impacto de MXFP4 en un MoE de 95B con 7B activos frente a versiones sin cuantizar del modelo base.
- Prototipos de imagen-texto en laboratorio: al heredar el pipeline image-text-to-text, puede emplearse en pruebas de descripción de imágenes y preguntas visuales (VQA) una vez esté disponible el plugin necesario.
- Investigación sobre eficiencia de memoria: útil para medir el ahorro de VRAM de un MoE de 95B cuantizado a MXFP4 (repositorio de 48,7 GB) frente al modelo en precisión original.
- Pipeline de CI para validación de formatos de cuantización: integrable en pruebas automatizadas que verifiquen compatibilidad de pesos KTQ con versiones de radiance.
- Despliegue controlado con licencia Mistral: adecuado para entornos que ya operan bajo la Mistral 5 Ecosystem Open Weight License y necesitan una variante cuantizada para hardware AMD.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la información disponible. La model card indica que las mediciones e instrucciones se añadirán más adelante.

## Requisitos de hardware

- VRAM estimada: el repositorio ocupa 48,7 GB en disco; la VRAM necesaria para inferencia será del mismo orden, aunque no se detalla oficialmente. Con MXFP4 (4 bits por peso más escalas) es plausible inferir un MoE de 95B/7B activos en GPUs con capacidad por encima de los ~50 GB, dato no confirmado.
- GPUs objetivo: AMD RDNA 4 (etiquetas amd, rocm, rdna4) con radiance 2.13.0. No se mencionan modelos concretos (Radeon RX 9000, Radeon AI PRO) ni GPUs NVIDIA.
- GPU de consumo: depende de la capacidad de memoria de las RDNA 4 (32 GB en gamas altas); no confirmado si cabe en modelos de 16–32 GB.
- Opciones de despliegue: exclusivamente radiance 2.13.0 con el plugin set ktq-2.13.0-v1next1 (no publicado). vLLM, llama.cpp, Ollama y TGI no son compatibles con este formato según la documentación disponible.
- Latencia y throughput: no disponibles.

## Comparativa con modelos similares

| Modelo | Parámetros | Contexto | Formato | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| Hero422/nemochonk-nano-95B-a7b-preview-ktq-v1-next | 95B totales / 7B activos (MoE, multimodal) | No disponible | KTQ/MXFP4 (radiance) | Mistral 5 Ecosystem Open Weight License | Experimental; requiere plugin no publicado |
| mistralai/NemoChonk-Nano-95B-A7B-Preview (modelo base) | 95B totales / 7B activos (MoE, multimodal) | No disponible | Pesos originales (no detallado) | Mistral 5 Ecosystem Open Weight License | Disponible en Hugging Face |
| Otros MoE cuantizados a 4 bits de la misma familia | No disponible | No disponible | GGUF / MXFP4 | Variable | No disponible |

No se dispone de datos de rendimiento comparado entre la versión cuantizada y el modelo base.

## Limitaciones y advertencias

- Estado experimental: la model card indica explícitamente "work in progress, experimental" y que el formato es de vista previa y puede reemplazarse.
- Dependencia no resuelta: los archivos no se pueden cargar con las versiones regulares de KTQ; requieren el plugin set ktq-2.13.0-v1next1, aún no publicado, y las versiones regulares rechazan estos pesos.
- Hardware restringido: solo prevista para GPUs AMD RDNA 4 con ROCm y radiance 2.13.0; no hay soporte documentado para NVIDIA ni para backends estándar.
- Licencia restrictiva: Mistral 5 Ecosystem Open Weight License; es necesario revisar sus términos antes de cualquier uso comercial.
- Ausencia de datos: no hay resultados de benchmarks, ni de idiomas, ni de longitud de contexto, ni de sesgos o tasas de alucinación documentadas.
- Riesgo de alucinación: inherente a los modelos generativos; no existe evaluación publicada para esta variante cuantizada.
- Repositorio con 0 descargas y 0 likes: sin evidencia de uso en comunidad ni validación externa.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/Hero422/nemochonk-nano-95B-a7b-preview-ktq-v1-next
- Modelo base: https://huggingface.co/mistralai/NemoChonk-Nano-95B-A7B-Preview
- Librería radiance: https://codeberg.org/StillDeadcode/radiance
