# Chungulus/Qwen4-35B-A3B-Uncensored-MLX-oQ8

## Resumen

Qwen4-35B-A3B-Uncensored-MLX-oQ8 es una cuantización en 8 bits del modelo OpenUncensored/Qwen4-35B-A3B-Uncensored, publicada por el usuario Chungulus en Hugging Face. El modelo base pertenece a la familia Qwen4 en su variante 35B-A3B, una arquitectura de mezcla de expertos (MoE) con aproximadamente 35.000 millones de parámetros totales y 3.000 millones de activos por token, según indica su nomenclatura. La etiqueta `qwen4_exp` sugiere que se trata de una variante experimental dentro de la familia Qwen4.

Esta conversión está pensada específicamente para su uso con MLX, el framework de Apple para ejecutar modelos en silicio de la compañía (chips M1, M2, M3 y M4). El autor ha utilizado su herramienta oMLX con cuantización en streaming y ha conservado la cabeza MTP (multi-token prediction) nativa, lo que permite decodificación especulativa integrada. El resultado es un repositorio de 62,1 GB con pesos en formato safetensors y precisión de 8 bits.

El modelo se presenta como una variante "uncensored", es decir, sin el alineamiento de seguridad habitual, lo que lo orienta a usos de investigación y experimentación. Su pipeline es `image-text-to-text`, lo que indica capacidades multimodales de entrada de imagen y texto. La licencia declarada es Apache 2.0. No se han publicado resultados de benchmarks ni información detallada sobre el entrenamiento en la información disponible.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Mezcla de expertos (MoE) transformer, variante Qwen4 (etiqueta `qwen4_exp`) |
| Parametros totales | 56.823.261.843 (según safetensors); nominal 35B-A3B |
| Parametros activos | Aproximadamente 3.000 millones (según nomenclatura A3B) |
| Longitud de contexto | no disponible |
| Tipos de cuantizacion | 8 bits (oQ8, cuantización en streaming con precisión por tensor) |
| Idiomas soportados | no disponible |
| Licencia | Apache 2.0 |
| Formato de pesos | safetensors (MLX) |

## Arquitectura y entrenamiento

El modelo base emplea una arquitectura de mezcla de expertos con 35.000 millones de parámetros totales y 3.000 millones activos por token, lo que permite un coste de cómputo por token comparable a un modelo denso de 3B pese a disponer de una capacidad de representación mucho mayor. La etiqueta `qwen4_exp` apunta a una variante experimental de la familia Qwen4. La conversión conserva la cabeza MTP (multi-token prediction) nativa, que habilita decodificación especulativa y puede mejorar el throughput en inferencia.

No se dispone de información sobre el número de tokens de entrenamiento, la composición del dataset ni si se aplicaron técnicas de RLHF o DPO en el modelo base. La variante "Uncensored" implica que el alineamiento de seguridad ha sido eliminado o reducido, pero no se detalla el procedimiento. La cuantización oQ8 se realizó con el cuantizador en streaming oMLX, con precisión por tensor definida en la configuración del modelo; el autor indica que se verificaron la configuración, el inventario de tensores y las sumas de comprobación de la subida.

## Capacidades

- Generación de texto conversacional multi-turno.
- Entrada multimodal de imagen y texto (pipeline `image-text-to-text`).
- Razonamiento y generación de código, asumiendo las capacidades heredadas de la familia Qwen4 (no verificadas en la información disponible).
- Decodificación especulativa mediante la cabeza MTP conservada, que acelera la generación.
- Ejecución en Apple Silicon a través de MLX.
- Variante sin alineamiento de seguridad, orientada a contenido sin restricciones.
- Soporte de tool calling y agentes: no disponible en la información proporcionada.

## Casos de uso

- Investigación sobre alineamiento y seguridad: el modelo permite estudiar el comportamiento de un modelo sin censura frente a uno alineado, comparando respuestas en dominios sensibles en entornos controlados.
- Experimentación con MoE en Apple Silicon: gracias a sus 3.000 millones de parámetros activos y a la cuantización de 8 bits, permite probar arquitecturas MoE de gran tamaño en equipos Mac con memoria unificada, sin necesidad de GPUs dedicadas.
- Prototipado de asistentes multimodales: el pipeline image-text-to-text posibilita construir demos que reciben imágenes y texto y generan respuestas, útil para validar ideas antes de pasar a producción.
- Generación de texto creativo sin restricciones: para proyectos de escritura, guiones o narrativa donde se requiere un modelo que no rechace temáticas adultas o controvertidas, con la debida revisión humana.
- Evaluación de decodificación especulativa: la cabeza MTP conservada permite medir el impacto de la decodificación multi-token en latencia y throughput dentro del ecosistema MLX.
- Docencia y formación técnica: sirve para ilustrar el funcionamiento de la cuantización en 8 bits y de las arquitecturas MoE en cursos prácticos sobre IA open source.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible.

## Requisitos de hardware

- VRAM/memoria unificada estimada: el repositorio ocupa 62,1 GB en disco; para inferencia se necesita al menos esa cantidad de memoria unificada disponible, más overhead del runtime.
- GPU recomendadas: no aplica GPU dedicada; el modelo está diseñado para Apple Silicon (series M1, M2, M3, M4). Se requiere un Mac con 64 GB de memoria unificada o superior para cargar los pesos completos; con 96 GB o 128 GB se dispone de margen para contexto y caché.
- Cabe en consumer GPU: no en GPUs de consumo convencionales por el tamaño del repositorio; requiere hardware Apple de gama alta.
- Opciones de despliegue: MLX con soporte Qwen4 y oMLX para cargar la cabeza MTP integrada. No se indica compatibilidad con vLLM, llama.cpp, Ollama o TGI.
- Latencia y throughput: no disponibles.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Licencia | Formato | Disponibilidad |
|---|---|---|---|---|---|
| Qwen4-35B-A3B-Uncensored-MLX-oQ8 (este) | 56,8B totales / ~3B activos | no disponible | Apache 2.0 | safetensors MLX 8-bit | Hugging Face |
| OpenUncensored/Qwen4-35B-A3B-Uncensored (base) | 35B-A3B | no disponible | Apache 2.0 | safetensors | Hugging Face |
| Modelos densos de ~7-8B en MLX | ~7-8B | variable | variable | safetensors MLX | Hugging Face |

La comparativa con alternativas de la misma categoría (MoE multimodal en MLX) no está disponible en la información proporcionada.

## Limitaciones y advertencias

- Al tratarse de una variante "uncensored", el modelo puede generar contenido ofensivo, ilegal o dañino; no es apto para producción orientada al público sin filtros adicionales.
- Riesgo de alucinación inherente a los modelos de lenguaje; no se han publicado evaluaciones de fiabilidad.
- No se dispone de información sobre sesgos conocidos ni sobre la composición del dataset de entrenamiento.
- Idiomas soportados no disponibles; el rendimiento multilingüe no está verificado.
- Longitud de contexto no disponible, lo que impide planificar casos de uso con ventanas largas.
- El modelo está atado al ecosistema MLX y a Apple Silicon; no es portable a CUDA sin reconversión.
- Requiere la herramienta oMLX con soporte Qwen4 para aprovechar la cabeza MTP; otros runtimes pueden no cargarla.
- La licencia Apache 2.0 permite uso comercial, pero el autor remite a los términos de redistribución del fichero LICENSE del repositorio.
- Repositorio con 0 descargas y 0 likes en el momento de la consulta: sin validación comunitaria.
- Fecha de creación futura (2026-12-04) en los metadatos, lo que sugiere posibles inconsistencias en la información de la ficha.

## Enlaces

- [Hugging Face: Chungulus/Qwen4-35B-A3B-Uncensored-MLX-oQ8](https://huggingface.co/Chungulus/Qwen4-35B-A3B-Uncensored-MLX-oQ8)
- [Modelo base: OpenUncensored/Qwen4-35B-A3B-Uncensored](https://huggingface.co/OpenUncensored/Qwen4-35B-A3B-Uncensored/tree/5b438b32b6332ddaafd8ce9a61ff52c86c2dfcff)
