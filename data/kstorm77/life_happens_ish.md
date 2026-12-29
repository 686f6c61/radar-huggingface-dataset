# kstorm77/life_happens_ish

## Resumen

Catch es una familia de cuatro modelos de generación de texto afinados a partir de la serie Qwen3 (0.6B, 1.7B, 4B y 8B) por el autor kstorm77. Su función concreta es la detección y extracción de eventos de calendario a partir de una línea o una página de texto, tanto en inglés como en danés, con inferencia completamente local (on-device). Es el componente que impulsa la función de "quick-add" de la aplicación *Life happens*.

El modelo se publica bajo licencia Apache 2.0, igual que los Qwen3 base, y está disponible en formatos ONNX, safetensors y GGUF, lo que facilita su despliegue en dispositivos de consumo y en entornos sin GPU. El repositorio agrupa las cuatro variantes (catch_0.6B, catch_1.7B, catch_4B y catch_8B) y ocupa 109.5 GB en total.

Su relevancia actual radica en cubrir un caso de uso muy específico —extracción estructurada de eventos con soporte bilingüe inglés/danés— sobre modelos pequeños que pueden ejecutarse en local sin depender de APIs externas, algo útil para aplicaciones de productividad centradas en privacidad.

## Especificaciones técnicas

| Parámetro | Valor |
|---|---|
| Arquitectura | Transformer decoder-only (basada en Qwen3); detalles específicos no disponibles |
| Parámetros totales | No disponible (cuatro variantes basadas en Qwen3-0.6B, 1.7B, 4B y 8B) |
| Parámetros activos | No disponible |
| Longitud de contexto | No disponible |
| Tipos de cuantización | No disponible (se ofrecen pesos GGUF; niveles concretos no especificados) |
| Idiomas soportados | Inglés (en) y danés (da) |
| Licencia | Apache 2.0 |
| Formato de pesos | safetensors, GGUF, ONNX |

## Arquitectura y entrenamiento

Los modelos Catch son afinamientos (finetune) de la familia Qwen3 en sus cuatro tamaños: 0.6B, 1.7B, 4B y 8B. La arquitectura subyacente es la de Qwen3, un transformer decoder-only con mecanismos de atención estándar; la model card no detalla modificaciones arquitectónicas específicas para las variantes afinadas.

No se proporciona información sobre el volumen de datos de entrenamiento, la composición del dataset, la longitud de contexto empleada ni si se aplicaron técnicas de RLHF o DPO. La única información disponible sobre el entrenamiento es que se trata de un ajuste fino orientado a la extracción de eventos de calendario en inglés y danés. Tampoco se documentan innovaciones técnicas adicionales como decodificación especulativa o atención lineal.

## Capacidades

- Generación de texto orientada a la extracción de eventos de calendario a partir de texto libre (una línea o una página).
- Detección de entidades temporales y eventos en inglés y danés.
- Ejecución completamente local (on-device), sin necesidad de servicios externos.
- Disponibilidad en múltiples formatos (safetensors, GGUF, ONNX) para distintos motores de inferencia.
- Compatibilidad con endpoints (tag `endpoints_compatible`).
- No se documentan capacidades de tool calling, razonamiento multi-paso, visión, audio ni modo de razonamiento explícito (etiquetas think).

## Casos de uso

- Extracción de eventos desde correos o mensajes: el modelo identifica fecha, hora y título de un evento a partir del cuerpo de un correo o un chat, permitiendo añadirlo directamente al calendario del usuario.
- Aplicaciones de productividad con quick-add: integración en la app *Life happens* para convertir una frase dictada o escrita ("reunión con Ana el jueves a las 10") en una entrada de calendario estructurada.
- Procesamiento local en dispositivos sin conexión: al ejecutarse on-device en formatos GGUF/ONNX, permite funcionar en portátiles o dispositivos móviles sin enviar datos a la nube.
- Escenarios con requisitos de privacidad: al no requerir APIs externas, es adecuado para despachos, clínicas o entornos donde el texto del usuario no puede salir del dispositivo.
- Soporte multilingüe inglés/danés: útil para aplicaciones dirigidas a usuarios daneses que también reciben contenido en inglés.
- Extracción por lotes de eventos desde documentos: procesar páginas de texto (por ejemplo, agendas o notas) para poblar un calendario de forma masiva.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la información disponible.

## Requisitos de hardware

- VRAM estimada: no disponible en la model card. Como referencia, las variantes se basan en modelos de 0.6B, 1.7B, 4B y 8B parámetros, por lo que los requisitos escalan con el tamaño elegido.
- GPU recomendadas: no especificadas por el autor. Las variantes pequeñas (0.6B, 1.7B) son aptas para GPUs de consumo; las de 4B y 8B requieren GPUs con más memoria o cuantización.
- Compatibilidad con GPU de consumo: previsible para las variantes pequeñas en cuantización GGUF; no confirmado explícitamente en la documentación.
- Opciones de despliegue: al ofrecerse en GGUF, ONNX y safetensors, es compatible con motores como llama.cpp, Ollama, ONNX Runtime y frameworks estándar de transformers; no se detallan configuraciones específicas.
- Latencia y throughput: no disponibles.

## Comparativa con modelos similares

| Modelo | Parámetros | Contexto | Licencia | Disponibilidad |
|---|---|---|---|---|
| Catch (kstorm77) | Basado en Qwen3 0.6B/1.7B/4B/8B | No disponible | Apache 2.0 | Hugging Face (ONNX, GGUF, safetensors) |
| Qwen3-0.6B / 1.7B / 4B / 8B | 0.6B–8B | No disponible en la información | Apache 2.0 | Hugging Face |
| Otros afinamientos para extracción de eventos | No disponible | No disponible | No disponible | No disponible |

La comparación más directa es con los modelos Qwen3 originales, de los que Catch hereda arquitectura y licencia, pero especializados en extracción de eventos bilingüe inglés/danés. No se dispone de datos de rendimiento comparativo.

## Limitaciones y advertencias

- El modelo está especializado en extracción de eventos de calendario; su rendimiento en tareas generales de generación de texto no está documentado.
- Solo se declaran inglés y danés como idiomas soportados; otros idiomas no están cubiertos.
- Riesgo de alucinación en la extracción de fechas u horas no presentes en el texto; no hay benchmarks publicados que cuantifiquen este riesgo.
- La carpeta `text_reader` incluida en el repositorio no forma parte de los modelos Catch y tiene licencias propias de terceros; debe revisarse antes de su uso.
- No se documentan sesgos conocidos ni restricciones adicionales más allá de la licencia Apache 2.0.
- Los tamaños de contexto y los requisitos de hardware no están especificados, lo que dificulta planificar despliegues en producción sin pruebas previas.

## Enlaces

- Hugging Face: https://huggingface.co/kstorm77/life_happens_ish
- Licencia Apache 2.0: https://www.apache.org/licenses/LICENSE-2.0
- Modelos base Qwen3: https://huggingface.co/Qwen/Qwen3-0.6B (y variantes 1.7B, 4B, 8B)
