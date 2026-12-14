# exalandru/Gemma-4-31B-IT-Heretic-ARA-oQ8e

## Resumen

Gemma-4-31B-IT-Heretic-ARA-oQ8e es una cuantización de 8 bits del modelo trohrbaugh/gemma-4-31b-it-heretic-ara, que a su vez deriva de Gemma 4 31B IT de Google con los rechazos (refusals) eliminados mediante la técnica Arbitrary-Rank Ablation de Heretic. El modelo conserva la torre de visión y la plantilla de chat del original, y está empaquetado en formato MLX para su uso con oMLX en hardware Apple Silicon. Se trata de un modelo denso de aproximadamente 31.270 millones de parámetros con una ventana de contexto de 256.000 tokens y capacidad de visión.

La relevancia de esta ficha radica en que combina tres características poco habituales en un mismo artefacto: cuantización mixta calibrada con imatrix, eliminación de rechazos con divergencia KL mínima (0,012) y soporte de decodificación especulativa mediante DFlash que multiplica por hasta 2,85 la velocidad de decodificación. El autor reporta 54 descargas y ningún like en el momento de la consulta, lo que lo sitúa como un artefacto de nicho orientado a experimentación local en Mac.

La licencia declarada es Apache 2.0, heredada de Gemma 4, aunque el enlace de licencia apunta a los términos específicos de Gemma 4 de Google, lo que conviene verificar antes de un uso comercial.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer denso multimodal (lenguaje + torre de visión), base Gemma 4 31B IT |
| Parametros totales | 31,27B (20,81B MLP + 8,48B atención + 1,41B embeddings + 0,58B torre de visión + 0,001B norms) |
| Parametros activos | No aplica (modelo denso) |
| Longitud de contexto | 256K tokens |
| Tipos de cuantizacion | oQ8e (8 bits afín, grupo 64, mixta calibrada con imatrix); versiones oQ6e y oQ4e disponibles por separado |
| Idiomas soportados | No disponible |
| Licencia | Apache 2.0 (con enlace a la licencia de Gemma 4) |
| Formato de pesos | MLX (safetensors), 8 bits afín; torre de visión en BF16 con proyección a 8 bits |

## Arquitectura y entrenamiento

El modelo base es Gemma 4 31B IT, un transformer denso de 31B parámetros con torre de visión y ventana de contexto de 256K tokens. Sobre él, el autor upstream (trohrbaugh) aplicó Heretic v1.2.0 con Arbitrary-Rank Ablation sobre las capas 2 a 60 para eliminar los rechazos, midiendo una divergencia KL de 0,012 respecto al original y una reducción de rechazos de 98/100 a 5/100 en un conjunto de 100 prompts dañinos. Esta cuantización concreta no ha vuelto a medir los rechazos.

La cuantización la realizó oMLX v0.8.6rc1 en modo oQ8e, con precisión mixta calibrada mediante imatrix sobre el dataset `oqe_code_multilingual` (128 muestras de 512 tokens). Todos los pesos del modelo de lenguaje se almacenan a 8 bits afín con grupo 64 (8,50 bits por peso), mientras que la torre de visión se mantiene en BF16 salvo la proyección, que va a 8 bits. El resultado ocupa 31,4 GiB en disco (33,8 GB). No se dispone de información sobre el dataset de entrenamiento original de Gemma 4 ni sobre las etapas de RLHF/DPO en la documentación proporcionada.

## Capacidades

- Generación de texto conversacional multi-turno con contexto de hasta 256K tokens.
- Comprensión de imágenes (pipeline image-text-to-text): la torre de visión se conserva intacta en BF16.
- Modo de razonamiento (thinking) desactivable: se activa anteponiendo la etiqueta think al system prompt; desactivado por defecto.
- Capacidad de código y matemáticas implícita en el modelo base Gemma 4 31B IT.
- Sin rechazos en la práctica: el ablation reduce los rechazos a 5/100 en prompts dañinos según la model card upstream.
- Decodificación especulativa compatible con DFlash (drafter BF16 de 3,1 GB o versiones MLX de 8, 6 y 4 bits).
- Soporte de tool calling y function calling: no disponible en la información proporcionada.
- Capacidades de agente y multi-step reasoning: no disponible en la información proporcionada.
- Capacidades multilingües: no disponible en la información proporcionada.

## Casos de uso

- Experimentación local en Apple Silicon: cargar el repo en la carpeta de modelos de oMLX y ejecutarlo en un Mac con M3 Ultra o similar; el formato MLX y la cuantización oQ8e están pensados para este entorno.
- Análisis de documentos largos con imágenes: gracias a los 256K tokens de contexto y a la torre de visión, se pueden procesar informes escaneados, capturas o diagramas junto con texto extenso en una sola pasada.
- Investigación sobre alineación y seguridad: el modelo sirve como caso de estudio para medir el efecto de Arbitrary-Rank Ablation sobre la tasa de rechazos y la divergencia KL, comparando con el Gemma 4 original.
- Generación de código asistida: el dataset de calibración `oqe_code_multilingual` sugiere un sesgo hacia código multilingüe; útil para autocompletado y explicación de fragmentos en entornos de desarrollo locales.
- Prototipado de asistentes conversacionales sin filtros: para pruebas internas donde se necesita que el modelo responda a prompts que el original rechazaría, con la advertencia de que los rechazos no se han re-medido en esta cuantización.
- Evaluación de decodificación especulativa: emparejarlo con el drafter DFlash permite medir aceleraciones de hasta 2,85x en decodificación (50 tok/s frente a 18 tok/s sin especulación en M3 Ultra), útil para estudiar técnicas de aceleración en inferencia local.
- Despliegue en pipelines de visión-lenguaje: al conservar la plantilla de chat y la torre de visión, puede integrarse en flujos de image-text-to-text que requieran contexto largo.

## Benchmarks y rendimiento

La model card no publica resultados de benchmarks estándar (MMLU, HumanEval, GSM8K, etc.). Los únicos datos numéricos disponibles son métricas de velocidad y de rechazos:

| Metrica | Valor |
|---|---|
| Decodificación sin especulación (M3 Ultra, oMLX 0.8.6rc1) | 18 tok/s (1,0x) |
| Decodificación sin especulación, KV cache sin comprimir | 19 tok/s |
| Decodificación con drafter asistente de Google (VLM MTP) | 45 tok/s (2,35x) |
| Decodificación con DFlash, drafter BF16 | 50 tok/s (2,85x) |
| Decodificación con DFlash, drafter 8 bits | 48 tok/s (2,75x) |
| Decodificación con DFlash, drafter 6 bits | 49 tok/s (2,75x) |
| Decodificación con DFlash, drafter 4 bits | 48 tok/s (2,7x) |
| Rechazos en 100 prompts dañinos (Gemma 4 31B IT original) | 98/100 |
| Rechazos en 100 prompts dañinos (Heretic ARA, pesos BF16) | 5/100 |
| Divergencia KL respecto al original | 0,012 |

Las cifras de velocidad se midieron con petición única, decodificación greedy, 3 prompts (código, explicación, matemáticas), media sobre 448 tokens y una ejecución por configuración. La KV cache está cuantizada a 8 bits afín salvo en las filas marcadas, y el drafter asistente de Google no puede combinarse con compresión de KV cache en oMLX.

## Requisitos de hardware

- VRAM/almacenamiento: el repo ocupa 33,8 GB (31,4 GiB) en disco; la inferencia necesita cargar esos pesos en memoria unificada, por lo que se recomienda un Mac con al menos 48 GB de memoria unificada (no confirmado en la información disponible).
- GPU recomendadas: el formato MLX está orientado a Apple Silicon (M-series); el autor midió en un M3 Ultra. No hay datos para GPU NVIDIA o AMD.
- GPU de consumo: el formato MLX no es compatible con CUDA; en Apple Silicon cabe en configuraciones de gama alta (M3 Ultra, M2 Ultra, M4 Max con memoria suficiente), pero no en equipos con 16-24 GB.
- Opciones de despliegue: oMLX (aplicación de escritorio), con soporte de decodificación especulativa DFlash y cuantización de KV cache a 8 bits afín. No se mencionan vLLM, llama.cpp, Ollama ni TGI para este artefacto.
- Latencia y throughput: 18 tok/s sin especulación y hasta 50 tok/s con DFlash BF16 en M3 Ultra; las ganancias dependen del prompt.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Vision | Licencia | Formato | Notas |
|---|---|---|---|---|---|---|
| Gemma-4-31B-IT-Heretic-ARA-oQ8e (este) | 31,27B | 256K | Sí | Apache 2.0 | MLX 8 bits | Sin rechazos, calibrado imatrix, DFlash |
| trohrbaugh/gemma-4-31b-it-heretic-ara (base) | 31B | 256K | Sí | Apache 2.0 | BF16 | Sin cuantizar; rechazos 5/100 |
| exa-quants/Gemma-4-31B-IT-Heretic-ARA-oQ6e | 31B | 256K | Sí | Apache 2.0 | MLX 6 bits | Menor precisión, menor tamaño |
| exa-quants/Gemma-4-31B-IT-Heretic-ARA-oQ4e | 31B | 256K | Sí | Apache 2.0 | MLX 4 bits | Menor precisión, menor tamaño |
| google/gemma-4-31B-it | 31B | 256K | Sí | Gemma 4 | safetensors | Original con rechazos (98/100) |

No se dispone de datos de benchmarks que permitan comparar rendimiento de tarea entre estos modelos; la comparación se limita a parámetros, contexto, licencia y formato.

## Limitaciones y advertencias

- La eliminación de rechazos implica que el modelo puede generar contenido dañino, sesgado o inapropiado; no es apto para producción orientada al público sin capas de moderación externas.
- Los rechazos no se han vuelto a medir en esta cuantización de 8 bits; solo se midieron en los pesos BF16 del modelo upstream.
- La divergencia KL de 0,012 respecto al original indica cambios en la distribución de salida que pueden afectar a la fidelidad en tareas sensibles.
- Riesgo de alucinación inherente a los modelos de lenguaje de 31B; no se han publicado evaluaciones específicas de factualidad.
- Idiomas soportados no disponibles en la información proporcionada; el dataset de calibración es multilingüe en código, pero no se detallan los idiomas naturales cubiertos.
- Licencia Apache 2.0 declarada, pero con enlace a los términos de Gemma 4 de Google; conviene revisar las restricciones de uso comercial de Gemma 4 antes de desplegar.
- Formato MLX exclusivo para Apple Silicon; no hay pesos GGUF, safetensors estándar ni compatibilidad con CUDA en este repo.
- El modo thinking está desactivado por defecto y requiere anteponer la etiqueta think al system prompt; sin ella, el razonamiento explícito no se activa.
- No se han publicado resultados de benchmarks estándar (MMLU, HumanEval, GSM8K) en la información disponible.
- El recuento de descargas (54) y likes (0) es bajo, lo que limita la validación comunitaria del artefacto.

## Enlaces

- Hugging Face: https://huggingface.co/exalandru/Gemma-4-31B-IT-Heretic-ARA-oQ8e
- Modelo base: https://huggingface.co/trohrbaugh/gemma-4-31b-it-heretic-ara
- Gemma 4 31B IT original: https://huggingface.co/google/gemma-4-31B-it
- Versión oQ6e: https://huggingface.co/exa-quants/Gemma-4-31B-IT-Heretic-ARA-oQ6e
- Versión oQ4e: https://huggingface.co/exa-quants/Gemma-4-31B-IT-Heretic-ARA-oQ4e
- Drafter DFlash BF16: https://huggingface.co/z-lab/gemma-4-31B-it-DFlash
- Drafter DFlash MLX 8 bits: https://huggingface.co/exa-quants/Gemma-4-31B-IT-DFlash-MLX-8bit
- oMLX: https://github.com/jundot/omlx
- Heretic: https://github.com/p-e-w/heretic
- PR de Arbitrary-Rank Ablation: https://github.com/p-e-w/heretic/pull/211
- Licencia Gemma 4: https://ai.google.dev/gemma/docs/gemma_4_license
