# Kc654321/Qwen4-35B-A3B-abliterated-UD-GGUF

## Resumen

Este repositorio contiene una familia de cuantizaciones GGUF del modelo Qwen4-35B-A3B en su variante "abliterated" (sin censura), publicada por el usuario Kc654321 bajo el esquema de cuantización dinámica UD-GGUF. Se trata de una redistribución de pesos derivados del repositorio base `unsloth/Qwen4-35B-A3B-GGUF`, orientada a su uso con llama.cpp y otros motores compatibles con GGUF.

El modelo subyacente es un transformer de tipo mixture-of-experts (MoE) con 35 000 millones de parámetros totales y aproximadamente 3 000 millones activos por token, tal como indica el sufijo A3B del nombre. La etiqueta del pipeline (`image-text-to-text`) sugiere capacidades multimodales de entrada imagen y texto, aunque la model card no detalla la arquitectura de visión. El contexto se anuncia como de longitud extendida ("long-context"), sin cifra concreta en la información disponible.

Su relevancia radica en ofrecer una versión sin las restricciones de alineación habituales (abliterated), pensada para investigación en seguridad, red-teaming y evaluación de sesgos, con cuantizaciones dinámicas que reducen el peso del repositorio a 272,4 GB repartidos en varios niveles de calidad. La licencia Apache-2.0 permite uso comercial y modificación.

## Especificaciones técnicas

| Parámetro | Valor |
|---|---|
| Arquitectura | Transformer MoE (mixture-of-experts), multimodal imagen-texto según pipeline |
| Parámetros totales | 35B (según el nombre del modelo; recuento sin verificar) |
| Parámetros activos | 3B (según el sufijo A3B) |
| Longitud de contexto | No disponible (etiquetado como "long-context") |
| Tipos de cuantización | GGUF dinámica (UD), 9 niveles; también variantes GSQ, Strata, Basalt y Swift |
| Idiomas soportados | Inglés (en) y chino (zh) |
| Licencia | Apache-2.0 |
| Formato de pesos | GGUF (librería `gguf`, compatible con llama.cpp) |

## Arquitectura y entrenamiento

La arquitectura es un transformer de mezcla de expertos con 35B parámetros totales y 3B activos por token, lo que permite un rendimiento de inferencia cercano a un modelo denso de 3B con la capacidad de representación de un modelo de 35B. El pipeline declarado es `image-text-to-text`, lo que indica que acepta imágenes y texto como entrada, aunque no se detallan el encoder visual ni la resolución soportada.

El proceso de "abliteration" consiste en modificar los pesos para eliminar la dirección de rechazo aprendida durante el alineamiento, de modo que el modelo deja de negarse a responder sobre temas sensibles. La model card menciona además un "tensor-transplant" y una LoRA denominada P3, sin especificar detalles técnicos del procedimiento. No se proporcionan datos sobre el número de tokens de entrenamiento, la composición del dataset ni si hubo RLHF o DPO en el modelo original.

## Capacidades

- Generación de texto en inglés y chino.
- Razonamiento y modo de pensamiento (etiquetas think), según las etiquetas del repositorio.
- Procesamiento multimodal de entrada imagen y texto.
- Soporte de contexto largo (sin cifra concreta).
- Comportamiento "uncensored": ausencia de rechazos ante peticiones sensibles, útil para red-teaming.
- Compatibilidad con llama.cpp y motores que consumen GGUF.
- No se documenta soporte explícito de tool calling ni de agentes multi-paso.

## Casos de uso

- Red-teaming y evaluación de seguridad: el modelo, al no rechazar peticiones sensibles, permite generar casos de prueba adversariales para auditar sistemas de moderación y estudiar vectores de ataque.
- Investigación sobre alineación y sesgos: comparar las respuestas del modelo abliterated frente a la versión alineada ayuda a medir qué comportamientos dependen del alineamiento y cuáles del preentrenamiento.
- Despliegue local en equipos con VRAM limitada: al ser MoE con 3B activos, las cuantizaciones GGUF de menor tamaño permiten ejecutar el modelo en GPUs de consumo con llama.cpp, manteniendo la capacidad de representación de 35B.
- Generación de contenido en chino e inglés: útil para tareas bilingües de redacción y traducción en entornos donde no se requiere moderación estricta.
- Análisis de imágenes y texto: el pipeline image-text-to-text permite describir imágenes o responder preguntas sobre ellas, aunque la arquitectura visual no está documentada.
- Experimentación con cuantización dinámica: los 9 niveles UD y las variantes GSQ, Strata y Swift permiten estudiar el compromiso entre tamaño, velocidad y calidad en un mismo modelo.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la información disponible.

## Requisitos de hardware

- VRAM estimada: no disponible con precisión; el repositorio ocupa 272,4 GB en total, repartidos en 9 niveles de cuantización. Las cuantizaciones de menor bit permitirían inferencia en GPUs de consumo, pero no se especifican tamaños por archivo.
- GPU recomendadas: no disponible.
- Compatibilidad con GPU de consumo: probable en cuantizaciones bajas gracias a los 3B parámetros activos, pero sin datos confirmados.
- Opciones de despliegue: llama.cpp (formato GGUF); otros motores compatibles con GGUF no se mencionan explícitamente.
- Latencia y throughput: no disponible.

## Comparativa con modelos similares

| Modelo | Parámetros | Contexto | Licencia | Disponibilidad |
|---|---|---|---|---|
| Qwen4-35B-A3B-abliterated-UD-GGUF | 35B totales / 3B activos | No disponible | Apache-2.0 | Hugging Face (GGUF) |
| unsloth/Qwen4-35B-A3B-GGUF (base) | 35B totales / 3B activos | No disponible | Apache-2.0 | Hugging Face (GGUF) |
| Qwen4-35B-A3B-abliterated-GSQ-RCO-GGUF | 35B totales / 3B activos | No disponible | Apache-2.0 | Hugging Face (GGUF) |

La diferencia principal frente al modelo base es la eliminación del alineamiento (abliterated) y el esquema de cuantización dinámica UD; frente a las variantes GSQ y Strata, cambia el método de cuantización. No hay datos de rendimiento para comparar.

## Limitaciones y advertencias

- Al ser un modelo abliterated, no aplica filtros de seguridad: puede generar contenido dañino, ofensivo o ilegal, por lo que no es apto para producción orientada al público sin moderación externa.
- Riesgo de alucinación inherente a los modelos de lenguaje; no hay evaluaciones publicadas que lo cuantifiquen.
- Solo se declaran inglés y chino; el rendimiento en castellano no está garantizado.
- La longitud de contexto no está especificada, lo que dificulta planificar despliegues con ventanas largas.
- El recuento de parámetros no está verificado y el tamaño de pesos por cuantización no se detalla.
- Aunque la licencia Apache-2.0 permite uso comercial, el comportamiento sin censura puede incumplir políticas de plataformas o normativas locales.
- El repositorio tiene 0 descargas y 0 likes, sin validación comunitaria de calidad.

## Enlaces

- https://huggingface.co/Kc654321/Qwen4-35B-A3B-abliterated-UD-GGUF
- https://huggingface.co/unsloth/Qwen4-35B-A3B-GGUF
- https://huggingface.co/SC117/Qwen4-35B-A3B-abliterated-UD-GGUF
- https://huggingface.co/SC117/Qwen4-35B-A3B-abliterated-GSQ-RCO-GGUF
- https://huggingface.co/SC117/Qwen4-35B-A3B-abliterated-Strata
- https://huggingface.co/SC117/Qwen4-35B-A3B-abliterated-Basalt
- https://huggingface.co/SC117/Swift-Qwen4-35B-A3B-abliterated-GSQ-RCO-GGUF
