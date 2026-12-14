# cirus2box/Qwen4-35B-A3B-Uncensored-GGUF

## Resumen

Qwen4-35B-A3B-Uncensored-GGUF es una redistribución en formato GGUF del modelo Qwen/Qwen4-35B-A3B, publicada por el usuario cirus2box con cuantizaciones generadas por AtomicChat. Se trata de una variante "uncensored" obtenida mediante técnicas de abliteration sobre el modelo base, orientada a eliminar los mecanismos de rechazo del modelo original y permitir respuestas sin las restricciones de seguridad habituales. El pipeline declarado es image-text-to-text, lo que indica que el modelo base es multimodal (visión y texto).

El nombre del repositorio sugiere una arquitectura MoE (Mixture of Experts) con 35B de parámetros totales y 3B activos, aunque esta información procede únicamente de la nomenclatura y no está confirmada en la model card. El repositorio ocupa 517,5 GB e incluye múltiples cuantizaciones (AD-IQ2_XS hasta AD-IQ4_XS) en dos versiones: v1.8 (original) y v6 (con una Repair LoRA separada). La licencia declarada es Apache 2.0.

La relevancia de esta ficha radica en que documenta una de las primeras variantes GGUF de un supuesto Qwen4, con cuantizaciones de bajo bit para ejecución local en llama.cpp, y con datos comparativos entre versiones (v6 con Repair usa un 19,1 % menos de tokens de salida y un 17,1 % menos de tiempo que v1.8 en 2.400 ejecuciones emparejadas).

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | MoE (inferida del nombre A3B; no confirmada en la model card) |
| Parametros totales | 35B (según nomenclatura) |
| Parametros activos | 3B (según nomenclatura) |
| Longitud de contexto | no disponible |
| Tipos de cuantizacion | AD-IQ2_XS, AD-IQ2_XXS, AD-IQ3_S, AD-IQ4_XS (GGUF); BF16, FP8 y NVFP4 en Safetensors (v1.8) |
| Idiomas soportados | no disponible |
| Licencia | Apache 2.0 |
| Formato de pesos | GGUF (llama.cpp), Safetensors (BF16, FP8, NVFP4), MLX 4-bit |

## Arquitectura y entrenamiento

La model card no detalla la arquitectura interna del modelo base. Por la nomenclatura "35B-A3B" se infiere una arquitectura MoE con 35.000 millones de parámetros totales y 3.000 millones activos por token, típica de la familia Qwen. El pipeline image-text-to-text indica que el modelo procesa tanto imágenes como texto, por lo que probablemente incorpora un codificador visual junto al transformer de lenguaje.

No se dispone de información sobre el número de tokens de entrenamiento, la composición del dataset, ni si hubo fases de RLHF o DPO. La variante "Uncensored" se ha obtenido mediante abliteration, una técnica que modifica los pesos para suprimir la dirección de rechazo aprendida durante el ajuste de seguridad. La versión v6 incorpora además una Repair LoRA separada que, según los datos del autor, reduce el consumo de tokens de salida en un 19,1 % y el tiempo de ejecución en un 17,1 % frente a v1.8 en 2.400 ejecuciones emparejadas. Las cuantizaciones emplean imatrix (matriz de importancia) para minimizar la pérdida de calidad en bits bajos.

## Capacidades

- Generación de texto y razonamiento multimodal (entrada de imagen y texto, salida de texto).
- Procesamiento de imágenes: el pipeline image-text-to-text implica capacidad de describir, analizar o responder preguntas sobre imágenes.
- Modo "uncensored": respuestas sin los filtros de rechazo del modelo base, orientado a casos de uso donde el modelo original declina responder.
- Ejecución local mediante llama.cpp y Atomic Chat.
- Cuantizaciones de muy bajo bit (IQ2_XS, IQ2_XXS, IQ3_S, IQ4_XS) para despliegue en hardware con VRAM limitada.
- Compatibilidad con MLX 4-bit para Apple Silicon (según enlace a repositorio MLX).
- Soporte de tool calling y agentes: no disponible en la información proporcionada.
- Capacidades multilingües: no disponible en la información proporcionada.

## Casos de uso

- Investigación sobre alineación y seguridad: el modelo permite estudiar el efecto de la abliteration comparando sus respuestas con las del Qwen4-35B-A3B original en tareas sensibles, útil para analizar qué direcciones de activación controlan el rechazo.
- Generación creativa sin restricciones temáticas: escritura de ficción, guiones o narrativa con contenido adulto o controvertido que el modelo base rechazaría, ejecutándose localmente con llama.cpp para mantener la privacidad.
- Análisis de imágenes en entornos con requisitos de privacidad: al ser multimodal y ejecutarse en local, puede procesar capturas, documentos escaneados o fotografías sin enviar datos a servicios en la nube.
- Despliegue en estaciones de trabajo con VRAM limitada: las cuantizaciones IQ2 e IQ3 permiten ejecutar un modelo de 35B (3B activos) en GPUs de consumo, algo inviable en BF16.
- Experimentación con cuantizaciones extremas: el repositorio ofrece cuatro niveles de cuantización en dos versiones, lo que permite medir el compromiso entre tamaño, velocidad y calidad en un mismo modelo.
- Evaluación comparativa de versiones: los datos de v1.8 frente a v6 con Repair LoRA permiten reproducir el benchmark de 2.400 ejecuciones para validar la mejora de eficiencia en tokens y tiempo.
- Integración en pipelines de generación de contenido con imagen: dado el pipeline image-text-to-text, puede usarse para etiquetado automático de imágenes o generación de descripciones en lotes.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks (MMLU, HumanEval, GSM8K, etc.) en la información disponible. El único dato comparativo es el rendimiento entre versiones: en 2.400 ejecuciones emparejadas, v6 con Repair LoRA usó un 19,1 % menos de tokens de salida y tardó un 17,1 % menos que v1.8.

| Metrica | v1.8 | v6 + Repair LoRA | Diferencia |
|---|---|---|---|
| Tokens de salida (2.400 ejecuciones) | referencia | -19,1 % | mejora |
| Tiempo de ejecución (2.400 ejecuciones) | referencia | -17,1 % | mejora |

## Requisitos de hardware

- VRAM estimada: no disponible de forma oficial. El repositorio ocupa 517,5 GB en total, pero ese tamaño corresponde a la suma de todas las cuantizaciones y versiones, no a un único archivo utilizable. No se deben inferir requisitos de VRAM a partir del tamaño del repositorio ni del recuento de parámetros sin verificar.
- GPU recomendadas: no disponible en la información proporcionada.
- Compatibilidad con GPU de consumo: no confirmada; las cuantizaciones IQ2/IQ3 están diseñadas para reducir el tamaño, pero no hay datos oficiales de VRAM mínima.
- Opciones de despliegue: llama.cpp (formato GGUF, indicado en la model card), Atomic Chat (aplicación del autor de las cuantizaciones), MLX 4-bit para Apple Silicon (repositorio separado).
- Latencia y throughput: no disponible, salvo la mejora relativa de v6 frente a v1.8 (17,1 % menos tiempo en el conjunto de 2.400 ejecuciones).

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Licencia | Formato | Notas |
|---|---|---|---|---|---|
| Qwen4-35B-A3B-Uncensored-GGUF (este) | 35B totales / 3B activos (según nombre) | no disponible | Apache 2.0 | GGUF, Safetensors, MLX | Variante uncensored vía abliteration, cuantizaciones IQ2-IQ4 |
| Qwen/Qwen4-35B-A3B (base) | 35B totales / 3B activos (según nombre) | no disponible | Apache 2.0 | Safetensors | Modelo original con filtros de seguridad; base de esta variante |
| Qwen4-35B-A3B-Uncensored-MLX-AD-4bit | 35B totales / 3B activos (según nombre) | no disponible | Apache 2.0 | MLX 4-bit | Misma variante uncensored en formato MLX para Apple Silicon |

No se dispone de datos de benchmarks que permitan comparar el rendimiento de estas variantes entre sí ni frente a otros modelos de la misma categoría.

## Limitaciones y advertencias

- La abliteration elimina los mecanismos de rechazo, lo que aumenta el riesgo de generar contenido dañino, ilegal o sesgado sin advertencia; no es apta para aplicaciones orientadas al público sin filtros adicionales.
- Riesgo de alucinación: no hay datos publicados sobre la tasa de alucinación de esta variante ni del modelo base.
- La información sobre arquitectura, parámetros activos, contexto e idiomas es inferida de la nomenclatura o no está disponible; debe verificarse contra la model card del modelo base Qwen/Qwen4-35B-A3B antes de usarla en producción.
- El repositorio tiene 0 descargas y 0 likes en el momento de la consulta, y fue creado y actualizado el mismo día (2026-12-14), lo que indica una publicación reciente sin validación comunitaria.
- El tamaño del repositorio (517,5 GB) incluye todas las cuantizaciones y versiones; descargar el repositorio completo no es necesario ni práctico.
- Las cuantizaciones IQ2 e IQ3 implican pérdida de calidad frente a BF16; no se han publicado evaluaciones de degradación.
- Aunque la licencia declarada es Apache 2.0, el uso comercial de una variante uncensored puede conllevar riesgos legales y de reputación según la jurisdicción y el caso de uso.
- No hay información sobre sesgos conocidos ni sobre el comportamiento del modelo en idiomas distintos del inglés.

## Enlaces

- Repositorio Hugging Face: https://huggingface.co/cirus2box/Qwen4-35B-A3B-Uncensored-GGUF
- Guía de ejecución local (Atomic Chat): https://atomic.chat/blog/guides/how-to-run-qwen-4-35b-uncensored-locally
- Repositorio original de cuantizaciones (AtomicChat): https://huggingface.co/AtomicChat/Qwen4-35B-A3B-Uncensored-GGUF
- Colección Uncensored de AtomicChat: https://huggingface.co/collections/AtomicChat/qwen4-35b-a3b-uncensored-6b12666ecac890776f865b5d
- Variante MLX 4-bit: https://huggingface.co/AtomicChat/Qwen4-35B-A3B-Uncensored-MLX-AD-4bit
- Repair LoRA (v6): https://huggingface.co/AtomicChat/Qwen4-35B-A3B-Uncensored-GGUF/resolve/v6/Qwen4-35B-A3B-Uncensored-Repair-LoRA.gguf
- Repositorio GitHub de Atomic Chat: https://github.com/AtomicBot-ai/Atomic-Chat
- Discord de Atomic Chat: https://discord.gg/8wGSsvmg4V
- API de Qwen4 Uncensored (AIMLAPI): https://aimlapi.com/lp/qwen4-35b-a3b-uncensored
- Modelo base: https://huggingface.co/Qwen/Qwen4-35B-A3B
