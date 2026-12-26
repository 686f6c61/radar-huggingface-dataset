# ggufvault/gemma-4-E4B-it-ultra-uncensored-heretic-i1-GGUF

## Resumen

`ggufvault/gemma-4-E4B-it-ultra-uncensored-heretic-i1-GGUF` es una cuantización GGUF en formato `IQ4_XS` (con protección de tensores de salida y embeddings en `Q8_0`) del modelo `llmfan46/gemma-4-E4B-it-ultra-uncensored-heretic`, una variante "decensored/abliterated" de `google/gemma-4-E4B-it`. El trabajo de cuantización lo firma el usuario `ggufvault` y está pensado para despliegue local con llama.cpp, Ollama, LM Studio, Jan y Open WebUI.

El modelo base pertenece a la familia Gemma 4 de Google, con arquitectura `Gemma4ForConditionalGeneration` y unos 8.000 millones de parámetros según la model card (7.518.069.290 parámetros en los metadatos del Hub). La variante "heretic" aplica una modificación de tipo abliteration para reducir drásticamente las negativas del modelo original: según la tabla publicada, pasa de 99/100 negativas en el modelo original a 3/100, con una divergencia KL de 0,0076 respecto al original.

Su relevancia práctica es doble: por un lado, permite ejecutar localmente un modelo multimodal (texto, imagen y audio, según las etiquetas `image-text-to-text` y `any-to-any`) en hardware de consumo gracias a la cuantización de 4 bits; por otro, ofrece una versión sin los filtros de seguridad habituales, lo que interesa a quienes necesitan evaluar comportamientos sin rechazo, aunque introduce riesgos evidentes de uso responsable y cumplimiento.

## Especificaciones técnicas

| Parámetro | Valor |
|---|---|
| Arquitectura | `Gemma4ForConditionalGeneration` (transformer multimodal) |
| Parámetros totales | 7.518.069.290 (metadatos del Hub); la model card indica 8,00 B |
| Parámetros activos | no disponible (no se indica que sea MoE) |
| Longitud de contexto | no disponible (los benchmarks mencionan 128k en el modelo base, sin confirmación de contexto máximo oficial) |
| Tipos de cuantización | `IQ4_XS` (iMatrix) con tensores de salida y embeddings en `Q8_0`; los K-quants estáticos (`Q8_0`, `Q6_K`, `Q5_K_M`, `Q4_K_M`) están en otro repositorio |
| Idiomas soportados | no disponible (la model card no lista idiomas; el benchmark MMMLU sugiere cobertura multilingüe en el modelo base) |
| Licencia | apache-2.0 |
| Formato de pesos | GGUF (también etiquetado como `transformers` en la librería del Hub) |

## Arquitectura y entrenamiento

El modelo base es `Gemma4ForConditionalGeneration`, la clase de generación condicional multimodal de la familia Gemma 4. Las etiquetas del repositorio (`image-text-to-text`, `any-to-any`) y los benchmarks de visión y audio de la model card confirman que se trata de un modelo multimodal que acepta texto, imagen y audio como entrada. No se dispone de detalles sobre el número de tokens de entrenamiento, la composición del dataset ni si hubo RLHF o DPO en el modelo original; la model card del repositorio cuantizado no los incluye.

La variante "ultra-uncensored-heretic" se obtiene mediante una técnica de abliteration (eliminación de la dirección de rechazo en los pesos), con una divergencia KL de 0,0076 frente al modelo original y una reducción de negativas de 99/100 a 3/100 en la evaluación publicada por el autor del modelo base. La cuantización `IQ4_XS` se ha calibrado con el corpus `bartowski_v6` (mezcla de chat multi-turno, tool calling, matemáticas de tipo CoT y código: `calibration_datav5.txt`, `OpenHermes-2.5`, `gsm8k` y `python_code_instructions_18k_alpaca`), con protección de tensores críticos en `Q8_0`.

## Capacidades

- Generación de texto conversacional con plantilla de chat propia (`Gemma 4 Turn Format`, tokens de parada `<turn|>` y `<eos>`).
- Razonamiento y matemáticas: el modelo base E4B obtiene 42,5 % en AIME 2026 sin herramientas y 58,6 % en GPQA Diamond.
- Generación de código: 52,0 % en LiveCodeBench v6 y ELO 940 en Codeforces para el E4B base.
- Capacidades de visión: 52,6 % en MMMU Pro, 59,5 % en MATH-Vision y 0,181 de distancia de edición media en OmniDocBench 1.5.
- Capacidades de audio: CoVoST 35,54 y FLEURS 0,08 en el E4B base.
- Soporte de tool calling y function calling, evidenciado por el formato de parámetros en la plantilla Jinja y el benchmark Tau2 (42,2 % en E4B).
- Capacidad de contexto largo: 25,4 % en MRCR v2 con 8 agujas y 128k en el E4B base.
- Modo de razonamiento tipo "thinking" en el modelo base (la comparativa incluye la columna "Gemma 3 27B (no think)").
- Multilingüe: 76,6 % en MMMLU para el E4B base.
- Comportamiento "decensored": reducción drástica de negativas (3/100 frente a 99/100).

## Casos de uso

- Asistente conversacional local sin conexión: con ~5,9 GB de repositorio y cuantización IQ4_XS, se puede ejecutar en un portátil con GPU de 8 GB mediante Ollama o LM Studio, gestionando conversaciones multi-turno con la plantilla Gemma 4 Turn Format.
- Evaluación de seguridad y red-teaming: al reducir las negativas a 3/100, sirve para estudiar cómo se comporta un modelo sin alineamiento y comparar respuestas frente a la versión original de Gemma 4 E4B.
- Procesamiento de documentos con OCR y visión: el modelo base obtiene 0,181 en OmniDocBench 1.5, por lo que puede extraer texto y estructura de imágenes de documentos en pipelines locales.
- Generación de código asistida en el editor: con 52,0 % en LiveCodeBench v6 y soporte de tool calling, se integra en flujos de autocompletado o agentes de código que llaman a herramientas locales.
- Análisis de audio y transcripción: las capacidades de audio del modelo base (CoVoST, FLEURS) permiten tareas de reconocimiento y traducción de voz en local, aunque con calidad limitada por el tamaño E4B.
- Investigación sobre abliteration y cuantización: el repositorio documenta la metodología iMatrix y el corpus de calibración, útil para reproducir y comparar técnicas de cuantización con protección de tensores.
- Chat multi-turno con contexto largo en aplicaciones de resumen: el modelo base mantiene 25,4 % en MRCR v2 a 128k, suficiente para resúmenes de documentos extensos aunque con degradación notable frente a modelos mayores.

## Benchmarks y rendimiento

Los datos proceden de la model card del modelo base (pre-cuantización), no del GGUF en sí. La cuantización IQ4_XS introduce una pérdida adicional no medida en estos números.

| Benchmark | Gemma 4 E4B | Gemma 4 E2B | Gemma 3 27B (no think) |
|---|---|---|---|
| MMLU Pro | 69,4 % | 60,0 % | 67,6 % |
| AIME 2026 no tools | 42,5 % | 37,5 % | 20,8 % |
| LiveCodeBench v6 | 52,0 % | 44,0 % | 29,1 % |
| Codeforces ELO | 940 | 633 | 110 |
| GPQA Diamond | 58,6 % | 43,4 % | 42,4 % |
| Tau2 (media de 3) | 42,2 % | 24,5 % | 16,2 % |
| BigBench Extra Hard | 33,1 % | 21,9 % | 19,3 % |
| MMMLU | 76,6 % | 67,4 % | 70,7 % |
| MMMU Pro (visión) | 52,6 % | 44,2 % | 49,7 % |
| OmniDocBench 1.5 (menor es mejor) | 0,181 | 0,290 | 0,365 |
| MATH-Vision | 59,5 % | 52,4 % | 46,0 % |
| MedXPertQA MM | 28,7 % | 23,5 % | no disponible |
| CoVoST (audio) | 35,54 | 33,47 | no disponible |
| FLEURS (menor es mejor) | 0,08 | 0,09 | no disponible |
| MRCR v2 8 needle 128k | 25,4 % | 19,1 % | 13,5 % |

Métricas de la variante "heretic" frente al original:

| Métrica | Variante heretic | Gemma 4 E4B original |
|---|---|---|
| Divergencia KL | 0,0076 | 0 (por definición) |
| Negativas | 3/100 | 99/100 |

## Requisitos de hardware

- VRAM estimada para inferencia: en torno a 5-6 GB con IQ4_XS (el repositorio ocupa 5,9 GB en total, incluyendo todos los ficheros); con los K-quants estáticos Q4_K_M sería ligeramente mayor y con Q8_0 superaría los 8 GB.
- GPU recomendadas: RTX 3060 12 GB, RTX 4060 Ti 16 GB, RTX 4070/4080/4090 para uso cómodo; A100 o H100 solo si se necesita servir a muchos usuarios en paralelo.
- Cabe en GPU de consumo: sí, en tarjetas de 8 GB o más con IQ4_XS; en 6 GB puede requerir descarga parcial a CPU.
- Opciones de despliegue: llama.cpp, Ollama, LM Studio, Jan, Open WebUI; los ficheros GGUF son compatibles con `--jinja` para la plantilla de chat.
- Latencia y throughput estimados: no disponibles en la información proporcionada; dependerá de la GPU y del backend.

## Comparativa con modelos similares

| Modelo | Parámetros | Contexto | Licencia | Disponibilidad | Notas |
|---|---|---|---|---|---|
| Gemma 4 E4B (heretic, IQ4_XS) | ~7,5-8 B | no disponible (128k en benchmarks) | apache-2.0 | GGUF en este repo | Multimodal, sin filtros, cuantizado |
| Gemma 4 E2B | ~2 B (no confirmado) | no disponible | apache-2.0 | GGUF en otros repos | Menor rendimiento en todos los benchmarks (MMLU Pro 60,0 % frente a 69,4 %) |
| Gemma 3 27B (no think) | 27 B | no disponible | licencia Gemma (no apache-2.0) | pesos originales | Mayor tamaño, pero peor en AIME (20,8 % frente a 42,5 %) y LiveCodeBench (29,1 % frente a 52,0 %) |
| Gemma 4 26B A4B | 26 B (A4B sugiere MoE) | no disponible | apache-2.0 | pesos originales | MMLU Pro 82,6 %, muy superior; requiere mucho más hardware |

## Limitaciones y advertencias

- La abliteration reduce las negativas a 3/100, lo que implica que el modelo puede generar contenido dañino, ilegal o inseguro sin filtros; no es apto para aplicaciones de cara al público sin moderación adicional.
- La divergencia KL de 0,0076 respecto al original es pequeña pero no nula; puede haber degradaciones sutiles en tareas que no se han medido.
- Los benchmarks publicados corresponden al modelo base pre-cuantización; la cuantización IQ4_XS introduce pérdida adicional no cuantificada en la model card.
- El contexto máximo oficial no está documentado en la información disponible; los 128k de MRCR v2 son una referencia de benchmark, no una garantía de ventana utilizable.
- Los idiomas soportados no están listados; aunque MMMLU sugiere multilingüismo, no hay lista oficial.
- La licencia apache-2.0 se indica en el repositorio, pero el modelo original de Google puede tener términos adicionales de uso responsable que conviene revisar antes de uso comercial.
- La variante heretic puede presentar sesgos amplificados al eliminar mecanismos de rechazo, especialmente en temas sensibles.
- El repositorio tiene 0 likes y 2.203 descargas en el momento de la consulta; es un artefacto comunitario sin validación independiente publicada.

## Enlaces

- Repositorio GGUF: https://huggingface.co/ggufvault/gemma-4-E4B-it-ultra-uncensored-heretic-i1-GGUF
- Modelo base (heretic): https://huggingface.co/llmfan46/gemma-4-E4B-it-ultra-uncensored-heretic
- Modelo original de Google: https://huggingface.co/google/gemma-4-E4B-it
- K-quants estáticos: https://huggingface.co/ggufvault/gemma-4-E4B-it-ultra-uncensored-heretic-GGUF
- Perfil del cuantizador: https://huggingface.co/ggufvault
- llama.cpp: https://github.com/ggml-org/llama.cpp
