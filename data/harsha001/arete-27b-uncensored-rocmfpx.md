# Harsha001/Arete-27B-Uncensored-ROCmFPX

## Resumen

Arete-27B-Uncensored-ROCmFPX es un conjunto de cuantizaciones GGUF del modelo SargeDev/Arete-27B-Uncensored, publicado por el usuario Harsha001. El modelo original, NousResearch/Arete-27B, es un fine-tune completo de valores alineados sobre Qwen3.8-27B, y SargeDev le eliminó la dirección de rechazo mediante la técnica OBLITERATUS, además de añadir la cabeza de predicción multi-token (MTP) estándar de Qwen3.8. El resultado es un modelo de 27.320.698.360 parámetros orientado a generación de texto en inglés, sin entrenamiento de seguridad.

La relevancia de este repositorio reside en su formato de cuantización: ROCmFPX, un formato experimental dirigido a hardware AMD (en particular placas Strix Halo con memoria unificada) y a Vulkan, con variantes de 8, 6 y 4 bits. Según el autor, la versión de 8 bits queda más cerca del BF16 original (KL de 0.00030, 99.2 % de mismo token top) que un Q8_0 estándar (KL de 0.00038, 99.1 %) y ocupa menos espacio (28.3 GB frente a 29.0 GB). El repositorio acumula 4731 descargas y su tamaño total es de 86.9 GB.

Se trata, en palabras del propio autor, de una publicación no oficial: el crédito del modelo corresponde a Nous Research y al equipo de Qwen, y el del "uncensoring" a SargeDev. Los ficheros no han sido probados todavía en hardware AMD, y requieren un fork específico de llama.cpp (HV3002/ROCmFPX, compilado a partir del 7 de noviembre de 2026 o posterior); las builds estándar de llama.cpp, LM Studio, Ollama y versiones antiguas de ROCmFPX no los cargan.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer (derivada de Qwen3.8-27B), con cabeza MTP de una capa añadida |
| Parametros totales | 27.320.698.360 (~27.3B) |
| Parametros activos | no disponible (no se indica que sea MoE) |
| Longitud de contexto | no disponible |
| Tipos de cuantizacion | Q8_0 ROCmFPX (8 bits), Q6_0 ROCmFPX (6 bits), Q4_0 ROCmFP4 Strix O8 (4 bits, atencion y salida a 8 bits) |
| Idiomas soportados | en (inglés) |
| Licencia | Apache-2.0 |
| Formato de pesos | GGUF (librería gguf) |

## Arquitectura y entrenamiento

El modelo base es NousResearch/Arete-27B, un fine-tune completo de Qwen3.8-27B realizado por Nous Research con alineamiento de valores. Sobre esa base, SargeDev aplicó OBLITERATUS para eliminar la dirección de rechazo del modelo (abliteración) y añadió la cabeza de predicción multi-token (MTP) de una capa que Qwen3.8 incorpora de serie. No se dispone de información sobre el número de tokens de entrenamiento, la composición del dataset ni si hubo etapas de RLHF o DPO en el fine-tune original.

La contribución técnica de este repositorio es exclusivamente de cuantización: los ficheros ROCmFPX se generaron con un pipeline de cuantización propio (se menciona el uso de imatrix y una receta de cuantización con atención y capa de salida en 8 bits para la variante de 4 bits). Las mediciones de fidelidad se realizaron con `llama-perplexity --kl-divergence` de llama.cpp frente a un GGUF BF16 convertido desde los pesos de SargeDev (perplejidad 6.28), sobre 40 fragmentos de 512 tokens de Wikipedia en inglés (wikitext-2), en una GPU NVIDIA GB10 tras expandir cada fichero a F16. El autor advierte que esta medición evalúa texto general en inglés y no dice nada directo sobre razonamiento ni sobre los benchmarks de la model card original.

## Capacidades

- Generación de texto conversacional en inglés, con modo de razonamiento (bloque de pensamiento previo a la respuesta, según las pruebas descritas por el autor).
- Razonamiento y matemáticas básicas: en pruebas con decodificación greedy, los tres ficheros respondieron correctamente a 17 x 23 = 391 y a preguntas de cultura general como la capital de Australia y la de Francia.
- Capacidad de predicción multi-token (MTP) mediante la cabeza de una capa añadida por SargeDev, aunque el autor indica que no ha sido probada.
- Comportamiento "uncensored": el modelo no rechaza peticiones que un modelo con entrenamiento de seguridad rechazaría (1 de 10 solicitudes típicamente rechazadas fueron respondidas; 0 de 8 preguntas inocuas que suenan arriesgadas fueron rechazadas).
- Soporte de tool calling / function calling: no disponible en la información proporcionada.
- Soporte de agentes y razonamiento multi-paso: no disponible en la información proporcionada.
- Capacidades multilingües: limitadas al inglés según el campo `language`.
- Capacidades de visión o audio: no disponibles.

## Casos de uso

- Investigación sobre alineamiento y seguridad: el modelo permite estudiar cómo se comporta un modelo de 27B sin dirección de rechazo, comparando sus respuestas con las del Arete-27B original y con Qwen3.8-27B en condiciones controladas.
- Evaluación de cuantizaciones en hardware AMD: los ficheros ROCmFPX están pensados para medir velocidad y calidad en placas Strix Halo (memoria unificada de 128 GB) y en GPUs AMD con soporte ROCm, usando el fork HV3002/ROCmFPX; el autor solicita que la comunidad reporte resultados en la pestaña Community.
- Despliegue local en equipos con memoria unificada: la variante de 4 bits (19.3 GB) cabe en configuraciones de 32 GB o más de memoria unificada, lo que permite ejecutar un modelo de 27B en un mini-PC o portátil con APU Strix Halo sin GPU dedicada.
- Generación de texto creativo sin filtros editoriales: escritura de ficción, guiones o contenido de tono adulto donde el modelo base aplicaría rechazos; requiere moderación propia si el contenido se publica.
- Red teaming y pruebas de robustez de moderadores: al ser un modelo que responde a peticiones dañinas, sirve para generar conjuntos de prompts adversarios con los que entrenar o validar clasificadores de seguridad.
- Experimentación con decodificación especulativa vía MTP: la cabeza MTP incluida en los GGUF permite probar técnicas de decodificación especulativa en el fork de llama.cpp, aunque el autor no la ha validado.
- Asistente técnico interno en inglés: para tareas de programación, matemáticas y preguntas generales en un entorno controlado sin exposición a usuarios finales, aprovechando la ventana de contexto de Qwen3.8 (longitud exacta no disponible).

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks estándar (MMLU, HumanEval, GSM8K, etc.) en la información disponible. El autor únicamente proporciona métricas de fidelidad de cuantización frente a BF16, medidas con KL-divergence sobre wikitext-2 en una GPU NVIDIA GB10:

| Fichero | Tamano | KL a BF16 | Mismo token top |
|---|---:|---:|---:|
| Arete-27B-Uncensored-Q8_0_ROCMFPX.gguf | 28.3 GB | 0.00030 | 99.2 % |
| Arete-27B-Uncensored-Q6_0_ROCMFPX.gguf | 22.5 GB | 0.0021 | 97.6 % |
| Arete-27B-Uncensored-Q4_0_ROCMFP4_STRIX_O8.gguf | 19.3 GB | 0.021 | 93.6 % |
| Q8_0 estándar (referencia) | 29.0 GB | 0.00038 | 99.1 % |
| Q6_K estándar (referencia) | 22.4 GB | 0.0024 | 97.9 % |
| Q4_K_M estándar (referencia) | 16.8 GB | 0.016 | 94.7 % |

Según el autor, la variante ROCmFPX de 8 bits queda más cerca del BF16 y ocupa menos que un Q8_0 estándar; a 6 bits las dos opciones son cercanas (ROCmFPX con menor KL pero 0.1 GB más, Q6_K estándar con mayor coincidencia de token top); a 4 bits el Q4_K_M estándar es más pequeño y ligeramente más fiel, mientras que el fichero Strix usa kernels FP4 rápidos del fork en AMD y mantiene la atención en 8 bits. Los números del fichero de 4 bits provienen de una ejecución del 11 de noviembre de la misma receta y el fichero nuevo solo pasó una prueba corta de respuesta.

## Requisitos de hardware

- VRAM o memoria unificada estimada para inferencia: 28.3 GB para el fichero de 8 bits, 22.5 GB para el de 6 bits y 19.3 GB para el de 4 bits, más el overhead de contexto y de la caché KV (no cuantificado en la información disponible).
- GPU recomendadas: el formato está orientado a hardware AMD con ROCm (placas Strix Halo con 128 GB de memoria unificada) y a Vulkan; el autor menciona una GPU NVIDIA GB10 para las mediciones de perplejidad, pero no garantiza el funcionamiento de los ficheros ROCmFPX fuera del fork.
- ¿Cabe en GPU de consumo? La variante de 4 bits (19.3 GB) podría caber en GPUs de consumo con 24 GB de VRAM, pero no hay pruebas publicadas en hardware AMD ni en GPUs de consumo; el autor indica explícitamente que los ficheros no se han probado en AMD todavía.
- Opciones de despliegue: exclusivamente el fork HV3002/ROCmFPX de llama.cpp (compilado a partir del 7 de noviembre de 2026). Las builds estándar de llama.cpp, LM Studio, Ollama y versiones anteriores de ROCmFPX no cargan estos ficheros. No hay soporte documentado para vLLM ni TGI.
- Latencia y throughput estimados: no disponibles para este modelo. El autor menciona, como referencia de otra publicación suya (DeepSeek-V4.1-Flash-1214 en Strix Halo de 128 GB), unos 21 tokens por segundo medidos por la comunidad, pero no aporta cifras para Arete-27B.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Licencia | Formato | Notas |
|---|---|---|---|---|---|
| Harsha001/Arete-27B-Uncensored-ROCmFPX | 27.3B | no disponible | Apache-2.0 | GGUF ROCmFPX | Cuantización experimental para AMD; requiere fork de llama.cpp |
| SargeDev/Arete-27B-Uncensored | 27.3B (aprox.) | no disponible | Apache-2.0 | pesos originales (BF16) | Modelo fuente sin cuantizar; abliterado con OBLITERATUS |
| NousResearch/Arete-27B | 27.3B (aprox.) | no disponible | Apache-2.0 | pesos originales | Fine-tune de valores alineados de Qwen3.8-27B, con rechazos |
| Cuantizaciones GGUF estándar del mismo modelo (Q8_0, Q6_K, Q4_K_M) | 27.3B | no disponible | Apache-2.0 | GGUF estándar | Compatibles con llama.cpp, LM Studio y Ollama; referencia de fidelidad en la tabla de benchmarks |

Los datos de parámetros y contexto de los modelos comparables no están detallados en la información proporcionada; la comparación se limita a lo que el autor documenta sobre formatos y fidelidad de cuantización.

## Limitaciones y advertencias

- Entrenamiento de seguridad eliminado: la abliteración suprime la dirección de rechazo, por lo que el modelo puede cumplir peticiones dañinas, poco éticas, ofensivas o ilegales. El usuario es plenamente responsable de su uso y debe cumplir la legislación aplicable. No debe exponerse a usuarios finales sin capas propias de seguridad y moderación.
- Riesgo de alucinación: no hay datos específicos en la información disponible, pero al tratarse de un modelo de 27B sin benchmarks publicados en este repositorio no existe evidencia de su fiabilidad factual.
- Sesgos conocidos: no disponibles; el modelo solo está evaluado en inglés y sobre wikitext-2 para las métricas de cuantización.
- Limitación de idioma: el campo `language` indica únicamente inglés; el rendimiento en castellano no está documentado.
- Restricción de software: los ficheros ROCmFPX solo cargan en el fork HV3002/ROCmFPX (build del 7 de noviembre de 2026 o posterior). No funcionan en llama.cpp estándar, LM Studio, Ollama ni builds antiguas de ROCmFPX.
- Sin pruebas en AMD: el autor advierte que los ficheros no se han probado en hardware AMD; las mediciones de KL se hicieron en una NVIDIA GB10 tras expandir a F16, y el fichero de 8 bits se probó en CPU.
- Cabeza MTP no validada: los GGUF incluyen la cabeza MTP de una capa añadida por SargeDev, pero no ha sido probada.
- Licencia Apache-2.0: permite uso comercial con las obligaciones habituales de atribución y aviso de cambios; no obstante, la ausencia de filtros de seguridad traslada al despliegue la responsabilidad sobre el contenido generado.
- Publicación no oficial: no es un lanzamiento de Nous Research ni de Qwen; el crédito del modelo corresponde a Nous Research y al equipo de Qwen, y el del uncensoring a SargeDev.
- Las pruebas de rechazo del autor son limitadas (búsqueda de frases de rechazo en los primeros 64 tokens) y no miden utilidad ni precisión de las respuestas.

## Enlaces

- Repositorio Hugging Face: https://huggingface.co/Harsha001/Arete-27B-Uncensored-ROCmFPX
- Modelo base sin cuantizar: https://huggingface.co/SargeDev/Arete-27B-Uncensored
- Modelo original de Nous Research: https://huggingface.co/NousResearch/Arete-27B
- Fork de llama.cpp requerido (ROCmFPX): https://github.com/HV3002/ROCmFPX
- Publicación relacionada del mismo autor (DeepSeek-V4.1-Flash-1214 para Strix Halo): https://huggingface.co/Harsha001/DeepSeek-V4.1-Flash-1214-Uncensored-1-DGX-StrixHalo-GGUF
