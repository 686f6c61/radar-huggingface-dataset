# cody-li/gemma4-26b-atc-finetune-32-64-merged-16bit

## Resumen

`cody-li/gemma4-26b-atc-finetune-32-64-merged-16bit` es un ajuste fino (finetune) del modelo multimodal `unsloth/gemma-4-26B-A4B-it`, publicado por el usuario cody-li (la model card atribuye el desarrollo a "xl-24"). Se trata de un modelo de arquitectura Gemma 4 con pipeline `image-text-to-text`, es decir, acepta entradas de imagen y texto y genera texto, y está empaquetado en formato `safetensors` de 16 bits con 25.805.936.206 parámetros de pesos completos según los metadatos del Hub.

El ajuste se realizó con Unsloth y la librería TRL de Hugging Face, según indica la propia model card, y posteriormente se fusionaron los adaptadores ("merged") en un checkpoint de 16 bits. El nombre del repositorio sugiere un finetune orientado a "ATC" (probablemente control de tráfico aéreo, aunque el autor no lo documenta), y el sufijo "32-64" no está explicado en la información disponible.

Su relevancia es limitada y de nicho: se publica bajo licencia Apache 2.0, es compatible con endpoints de Hugging Face y con `text-generation-inference`, pero no cuenta con descargas ni valoraciones, y la model card es mínima (sin detalles de dataset, hiperparámetros ni benchmarks). Resulta útil como ejemplo de finetune multimodal ligero sobre Gemma 4 o como punto de partida para quien quiera reproducir el pipeline con Unsloth.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Gemma 4 (transformer multimodal, variante A4B de mezcla de expertos segun la nomenclatura del modelo base) |
| Parametros totales | 25.805.936.206 (segun metadatos del Hub) |
| Parametros activos | no disponible (la nomenclatura A4B sugiere aproximadamente 4B activos, pero no se confirma en la informacion proporcionada) |
| Longitud de contexto | no disponible |
| Tipos de cuantizacion | no disponible (checkpoint publicado en 16 bits; el modelo base podria admitir cuantizacion adicional no documentada) |
| Idiomas soportados | ingles (en) |
| Licencia | Apache 2.0 |
| Formato de pesos | safetensors (transformers) |

## Arquitectura y entrenamiento

El modelo hereda la arquitectura del modelo base `unsloth/gemma-4-26B-A4B-it`, de la familia Gemma 4 de Google. Por la nomenclatura "26B-A4B" y el etiquetado `image-text-to-text`, se trata de un modelo multimodal con mezcla de expertos (MoE) de aproximadamente 26.000 millones de parámetros totales y unos 4.000 millones activos, aunque esta interpretación no está confirmada explícitamente en la información disponible.

El entrenamiento documentado se limita a un finetune realizado con Unsloth y TRL, con posterior fusión de adaptadores en un checkpoint de 16 bits. No se especifican el número de tokens de entrenamiento, la composición del dataset, el uso de RLHF/DPO ni innovaciones técnicas adicionales como decodificación especulativa o atención lineal. Tampoco se detalla si el finetune congeló capas o afectó a todo el modelo.

## Capacidades

- Generación de texto conversacional en inglés, en formato de chat.
- Procesamiento de entradas de imagen y texto (`image-text-to-text`), heredado del modelo base multimodal.
- Compatibilidad con `text-generation-inference` y con endpoints de Hugging Face (`endpoints_compatible`).
- Soporte de tool calling y function calling: no disponible en la información proporcionada.
- Soporte de agentes y razonamiento multi-paso: no disponible en la información proporcionada.
- Capacidades multilingües: limitadas al inglés según la etiqueta `language: en`.
- Modo de razonamiento o etiquetas think: no disponible en la información proporcionada.
- Capacidades de audio o vídeo: no disponible en la información proporcionada.

## Casos de uso

- Ajuste fino especializado en un dominio concreto (posiblemente control de tráfico aéreo, por el sufijo "ATC"): el modelo puede servir como prototipo para tareas de clasificación o generación de informes en ese dominio, partiendo de la base multimodal de Gemma 4.
- Asistencia multimodal en inglés: al aceptar imágenes y texto, puede emplearse en escenarios de descripción de imágenes o respuesta a preguntas visuales en inglés, aunque el finetune podría haber degradado estas capacidades.
- Integración en pipelines con `text-generation-inference`: el etiquetado `text-generation-inference` y `endpoints_compatible` permite desplegarlo en infraestructura de inferencia estándar de Hugging Face.
- Reproducción de pipelines de finetune con Unsloth: el repositorio documenta el uso de Unsloth y TRL, por lo que puede servir como referencia técnica para quien quiera replicar el flujo de entrenamiento y fusión de adaptadores.
- Prototipado de aplicaciones conversacionales en inglés: el formato conversacional y la licencia Apache 2.0 facilitan su uso en pruebas internas sin restricciones de licencia.
- Evaluación comparativa de finetunes sobre Gemma 4: útil como caso de estudio para medir el impacto de un finetune ligero en un modelo MoE multimodal de 26B.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible.

## Requisitos de hardware

- VRAM estimada para inferencia: el checkpoint en 16 bits pesa aproximadamente 51,6 GB (tamaño del repositorio), por lo que requiere al menos ~52 GB de VRAM en precisión completa de 16 bits, más overhead de activaciones y caché KV.
- GPU recomendadas: A100 80 GB, H100 80 GB o configuraciones multi-GPU (por ejemplo, 2x RTX 4090 24 GB) para el checkpoint de 16 bits.
- Cabe en GPU de consumo: no en una sola GPU de consumo con el checkpoint de 16 bits; sería necesario cuantizar a 8 o 4 bits (no documentado en la información disponible) para intentar caber en una RTX 4090 o similar.
- Opciones de despliegue: `text-generation-inference` (etiquetado en el repositorio), `transformers` con `safetensors`, y potencialmente `vLLM` o `llama.cpp` si se generan cuantizaciones (no documentado).
- Latencia y throughput estimados: no disponible.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Licencia | Disponibilidad | Notas |
|---|---|---|---|---|---|
| cody-li/gemma4-26b-atc-finetune-32-64-merged-16bit | 25,8B (MoE, ~4B activos segun nomenclatura) | no disponible | Apache 2.0 | Hugging Face, 0 descargas | Finetune multimodal en ingles |
| unsloth/gemma-4-26B-A4B-it (modelo base) | 26B (A4B) | no disponible | Apache 2.0 (segun el modelo derivado) | Hugging Face | Modelo base multimodal de referencia |
| Gemma 3 27B (familia anterior, referencia) | 27B | no disponible en esta ficha | Gemma Terms | Hugging Face | Alternativa de tamano similar de la familia Gemma |

La comparativa se limita al modelo base y a la familia Gemma, ya que no se dispone de datos de benchmarks ni de especificaciones detalladas de alternativas en la información proporcionada.

## Limitaciones y advertencias

- La model card es mínima: no documenta dataset, hiperparámetros, evaluación ni propósito del finetune ("ATC" y "32-64" no están explicados).
- El modelo solo declara soporte para inglés; el rendimiento en otros idiomas no está garantizado.
- Riesgo de alucinación: no evaluado en la información disponible; al ser un finetune de dominio específico, puede degradar capacidades generales del modelo base.
- Sesgos conocidos: no documentados; hereda los posibles sesgos del modelo base Gemma 4.
- Restricciones de licencia: Apache 2.0 permite uso comercial, pero conviene verificar que el modelo base `unsloth/gemma-4-26B-A4B-it` y la familia Gemma 4 no impongan condiciones adicionales.
- El repositorio tiene 0 descargas y 0 valoraciones, sin señales de validación por la comunidad; no se recomienda su uso en producción sin evaluación propia.
- El tamaño del checkpoint (51,6 GB en 16 bits) exige hardware de gama alta o cuantización previa.
- El pipeline declarado es `image-text-to-text`, pero no se documenta si el finetune preserva las capacidades de visión del modelo base.

## Enlaces

- Hugging Face: https://huggingface.co/cody-li/gemma4-26b-atc-finetune-32-64-merged-16bit
- Modelo base: https://huggingface.co/unsloth/gemma-4-26B-A4B-it
- Unsloth (repositorio): https://github.com/unslothai/unsloth
