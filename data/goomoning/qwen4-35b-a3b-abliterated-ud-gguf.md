# Goomoning/Qwen4-35B-A3B-abliterated-UD-GGUF

## Resumen

Goomoning/Qwen4-35B-A3B-abliterated-UD-GGUF es una cuantización GGUF de tipo "UD" (Unsloth Dynamic) de una variante abliterada del modelo Qwen4-35B-A3B, un modelo de arquitectura Mixture of Experts (MoE) con 35.000 millones de parámetros totales y aproximadamente 3.000 millones de parámetros activos por token. El modelo base es la cuantización GGUF publicada por Unsloth (unsloth/Qwen4-35B-A3B-GGUF), sobre la que se ha aplicado un proceso de "abliteration" para eliminar los mecanismos de rechazo del modelo base, dando lugar a una variante sin censura orientada a tareas de red-teaming y generación sin restricciones.

El repositorio está gestionado por el usuario Goomoning y deriva de la familia de publicaciones de SC117, que distribuye múltiples formatos (UD-GGUF, GSQ-RCO, Strata, Basalt, Swift) del mismo modelo abliterado. La ficha técnica se centra en la versión UD-GGUF, que incluye los nueve niveles de cuantización habituales más un LoRA P3. El modelo soporta entrada de imagen y texto (pipeline image-text-to-text) y está etiquetado para inglés y chino, con contexto largo y modo de razonamiento según las etiquetas del repositorio.

Su relevancia actual radica en que ofrece una alternativa sin censura de un MoE de 35B con activación de 3B, lo que permite ejecutar inferencia en hardware de consumo con cuantizaciones agresivas, a costa de una reducción de la seguridad alineada del modelo original.

## Especificaciones técnicas

| Parámetro | Valor |
|---|---|
| Arquitectura | Mixture of Experts (MoE), transformer |
| Parámetros totales | 35B (según el nombre del modelo; recuento sin verificar) |
| Parámetros activos | 3B (A3B, según el nombre del modelo) |
| Longitud de contexto | no disponible (etiquetado como "long-context") |
| Tipos de cuantización | GGUF dinámico (UD, Unsloth Dynamic), 9 niveles + LoRA P3 |
| Idiomas soportados | inglés (en), chino (zh) |
| Licencia | Apache-2.0 |
| Formato de pesos | GGUF (llama.cpp) |

## Arquitectura y entrenamiento

El modelo base Qwen4-35B-A3B emplea una arquitectura Mixture of Experts con 35.000 millones de parámetros totales y aproximadamente 3.000 millones activos por token, lo que reduce el coste computacional de inferencia frente a un modelo denso de tamaño equivalente. La variante aquí publicada es una cuantización GGUF de tipo UD (Unsloth Dynamic), que aplica cuantización selectiva por capas para preservar la precisión en las capas más sensibles. Sobre el modelo base se ha aplicado abliteration, una técnica que identifica y suprime las direcciones de activación asociadas al rechazo de peticiones, eliminando la censura del modelo original.

No se dispone de información sobre el número de tokens de entrenamiento, la composición del dataset, ni si se emplearon técnicas de RLHF o DPO en el modelo base. El repositorio incluye un LoRA P3 y etiquetas que mencionan "tensor-transplant", "dynamic" y "reasoning", pero la model card no detalla el proceso técnico de abliteration ni los datos utilizados. La cuantización UD-GGUF está orientada a ejecución con llama.cpp y ofrece nueve niveles de cuantización para ajustar el equilibrio entre calidad y tamaño en memoria.

## Capacidades

- Generación de texto y razonamiento, con etiquetas que indican soporte de modo de razonamiento (reasoning).
- Capacidades de visión: el pipeline es image-text-to-text, por lo que acepta entradas de imagen y texto.
- Soporte multilingüe limitado a inglés y chino.
- Contexto largo (etiquetado como "long-context", sin longitud exacta disponible).
- Variante abliterada: genera respuestas sin los mecanismos de rechazo del modelo base, orientada a red-teaming y casos de uso sin censura.
- No se confirma soporte de tool calling, function calling ni agentes multi-paso en la información disponible.

## Casos de uso

- Red-teaming y evaluación de seguridad: el modelo abliterado permite generar respuestas que el modelo base rechazaría, útil para probar la robustez de filtros y sistemas de moderación en pipelines de evaluación de seguridad.
- Investigación en alineación y abliteration: sirve como referencia para estudiar cómo la supresión de direcciones de rechazo afecta al comportamiento del modelo y a su calidad general en tareas estándar.
- Generación de contenido creativo sin restricciones: escritura de ficción, guiones o diálogos con temáticas que el modelo base filtraría, ejecutado localmente con llama.cpp.
- Procesamiento de imagen y texto en local: al soportar image-text-to-text, puede usarse para descripción de imágenes o análisis visual en entornos sin conexión, con cuantizaciones GGUF en GPU de consumo.
- Asistencia multilingüe inglés-chino: traducción y generación en ambos idiomas en aplicaciones donde no se requiere un modelo denso de mayor tamaño.
- Despliegue en hardware limitado: gracias a la activación de 3B parámetros y a las cuantizaciones UD-GGUF, puede ejecutarse en estaciones de trabajo con GPU de consumo para prototipado y pruebas de concepto.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la información disponible.

## Requisitos de hardware

- VRAM estimada para inferencia: no disponible de forma exacta; el tamaño del repositorio es de 272,4 GB, lo que corresponde al conjunto completo de nueve niveles de cuantización más el LoRA, no a un único archivo. Cada nivel individual ocuparía una fracción de ese total.
- GPU recomendadas: no disponible en la información proporcionada.
- Compatibilidad con GPU de consumo: no confirmada explícitamente; el formato GGUF y la activación de 3B parámetros sugieren que las cuantizaciones más agresivas podrían caber en GPU de consumo, pero no hay datos verificados.
- Opciones de despliegue: llama.cpp (etiqueta "llama-cpp"), y por extensión cualquier runtime compatible con GGUF como Ollama o LM Studio, aunque no se mencionan explícitamente.
- Latencia y throughput: no disponible.

## Comparativa con modelos similares

| Modelo | Parámetros | Contexto | Licencia | Disponibilidad |
|---|---|---|---|---|
| Goomoning/Qwen4-35B-A3B-abliterated-UD-GGUF | 35B totales / 3B activos | no disponible | Apache-2.0 | GGUF en Hugging Face |
| unsloth/Qwen4-35B-A3B-GGUF (base) | 35B totales / 3B activos | no disponible | Apache-2.0 | GGUF en Hugging Face |
| SC117/Qwen4-35B-A3B-abliterated-UD-GGUF | 35B totales / 3B activos | no disponible | Apache-2.0 | GGUF en Hugging Face |
| SC117/Qwen4-35B-A3B-abliterated-GSQ-RCO-GGUF | 35B totales / 3B activos | no disponible | Apache-2.0 | GGUF en Hugging Face |

La diferencia principal frente al modelo base de Unsloth es la abliteration, que elimina los rechazos a costa de posible degradación en tareas de seguridad y alineación. Frente a las otras variantes de SC117, cambia el esquema de cuantización (UD frente a GSQ-RCO, Strata, Basalt o Swift).

## Limitaciones y advertencias

- La abliteration elimina los mecanismos de rechazo, por lo que el modelo puede generar contenido dañino, ilegal o inseguro sin filtros; no es adecuado para producción orientada al público sin moderación externa.
- Riesgo de alucinación no cuantificado; no hay benchmarks publicados que permitan evaluar la degradación respecto al modelo base.
- La cuantización GGUF introduce pérdida de precisión adicional, especialmente en los niveles más agresivos.
- Soporte de idiomas limitado a inglés y chino; el rendimiento en castellano no está documentado.
- La longitud de contexto exacta no está disponible, aunque se etiqueta como "long-context".
- El recuento de parámetros no está verificado y procede del nombre del modelo.
- La licencia Apache-2.0 permite uso comercial, pero la naturaleza abliterada del modelo traslada al usuario la responsabilidad sobre el contenido generado.
- El repositorio tiene 0 descargas y 0 likes, sin evidencia de validación comunitaria.

## Enlaces

- Hugging Face: https://huggingface.co/Goomoning/Qwen4-35B-A3B-abliterated-UD-GGUF
- Modelo base: https://huggingface.co/unsloth/Qwen4-35B-A3B-GGUF
- Repositorio relacionado (SC117, UD-GGUF): https://huggingface.co/SC117/Qwen4-35B-A3B-abliterated-UD-GGUF
- Repositorio relacionado (SC117, GSQ-RCO): https://huggingface.co/SC117/Qwen4-35B-A3B-abliterated-GSQ-RCO-GGUF
- Repositorio relacionado (SC117, Strata): https://huggingface.co/SC117/Qwen4-35B-A3B-abliterated-Strata
- Repositorio relacionado (SC117, Basalt): https://huggingface.co/SC117/Qwen4-35B-A3B-abliterated-Basalt
- Repositorio relacionado (SC117, Swift): https://huggingface.co/SC117/Swift-Qwen4-35B-A3B-abliterated-GSQ-RCO-GGUF
