# Jaython/Qwen4-35B-A3B-Uncensored-Strata

## Resumen

Qwen4-35B-A3B-Uncensored-Strata es una distribución GGUF cuantizada y optimizada para hardware de consumo del modelo Qwen4-35B-A3B, publicada por el usuario Jaython. Se trata de una variante "uncensored" (sin las capas de alineación y rechazo del modelo original) sobre la que se ha aplicado un adaptador de profundidad de bucle (looped-transformer) inspirado en los trabajos LoopCD de Apple y Loop Transform de DeepSeek, orientado a mejorar el razonamiento latente mediante múltiples pasadas de cómputo sobre las mismas capas.

El modelo parte de una arquitectura Mixture-of-Experts (MoE) con 35 000 millones de parámetros nominales y aproximadamente 3 000 millones de parámetros activos por token (de ahí el sufijo A3B). El repositorio empaqueta cinco subdirectorios independientes, cada uno adaptado a un perfil de VRAM distinto (8 GB, 16 GB y 24 GB), con cuantizaciones UD-IQ3_XXS y UD-IQ4_XS, y requiere el motor de inferencia Strata (versión 0.2.28 o superior) para funcionar. La licencia declarada es Apache 2.0.

La relevancia de esta ficha radica en que documenta una práctica cada vez más común en el ecosistema open source: la redistribución de un modelo base con adaptadores de razonamiento y cuantizaciones ajustadas a hardware asequible, con métricas de rendimiento declaradas por el autor para cada nivel de VRAM. Conviene tratar todas las cifras de rendimiento como datos aportados por el autor, no verificados de forma independiente.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer MoE con adaptador de profundidad de bucle (looped-transformer) |
| Parametros totales | 20 480 395 008 (según safetensors del repo base); el nombre comercial indica 35B nominales |
| Parametros activos | Aproximadamente 3 000 millones por token (sufijo A3B) |
| Longitud de contexto | Hasta 131 000 tokens en el nivel de 24 GB (según el autor) |
| Tipos de cuantizacion | UD-IQ3_XXS (niveles 8 GB y 16 GB fast) y UD-IQ4_XS (niveles 16 GB hq, 24 GB y 24 GB peak) |
| Idiomas soportados | Chino (zh) e inglés (en) |
| Licencia | Apache 2.0 |
| Formato de pesos | GGUF (un solo fragmento `trunk40.gguf` por nivel, más `pack/`, tabla PLE y adaptador `loop/`) |

## Arquitectura y entrenamiento

El modelo se construye sobre Qwen4-35B-A3B, una arquitectura Mixture-of-Experts con expertos enrutados y una tabla de embeddings léxicos denominada PLE (token embedding table) que el autor mantiene separada del tronco principal. Sobre esa base se aplica un adaptador de profundidad de bucle de cero LoRA que permite reutilizar las mismas capas varias veces (parámetro T: 1, 2 o 3 pasadas), inspirado en las técnicas LoopCD (arXiv:2610.02185) y Loop Transform (arXiv:2611.13378). El autor declara además el uso de entrenamiento por refuerzo con GSPO-RLVR y comparación especulativa de decodificación en el espacio de pensamiento (LoopCD con omega 0.15).

No se dispone de información verificable sobre el número de tokens de entrenamiento, la composición del dataset ni el proceso exacto de desalineación (uncensoring) aplicado al modelo base. El autor cita como fuentes técnicas los informes de GLM-5.4, los métodos Qwen GSPO/DAPO, el proyecto Strata y el modelo Looped-Qwen3.8-Flash-Next, pero no detalla volúmenes de datos ni recetas de entrenamiento reproducibles.

## Capacidades

- Generación de texto en chino e inglés, con soporte declarado de razonamiento multi-paso mediante las pasadas de bucle (T=1, T=2, T=3).
- Razonamiento latente y decodificación especulativa en el espacio de pensamiento (LoopCD), pensada para tareas de matemáticas y lógica.
- Capacidad de operar sin las capas de rechazo del modelo original (variante uncensored), lo que amplía el rango de respuestas pero elimina salvaguardas.
- No se declara soporte explícito de tool calling, function calling, visión, audio ni modo thinking con etiquetas think en la información disponible.
- Capacidades multilingües limitadas a chino e inglés según los metadatos del repositorio.
- Adaptación por niveles de hardware: el mismo modelo se sirve con distintos grados de cuantización y de residentes en VRAM de expertos.

## Casos de uso

- Razonamiento matemático y lógico en local: los niveles de 24 GB permiten ejecutar el adaptador de bucle con T=3 y LoopCD para problemas de competición, aprovechando el contexto de hasta 131 000 tokens declarado por el autor.
- Generación de código en entornos con GPU de consumo: el nivel de 16 GB fast ofrece aproximadamente 37-41 tokens por segundo, suficiente para asistentes de código interactivos en una RTX 4080 o 4060 Ti de 16 GB.
- Investigación sobre arquitecturas de bucle y razonamiento latente: el repositorio incluye adaptadores separados (`loop/`) que permiten comparar T=1 frente a T=2 y T=3, útil para estudiar el efecto del cómputo recurrente.
- Despliegue en estaciones de trabajo con 8 GB de VRAM: el nivel de 8 GB, con lectura directa desde NVMe de la tabla PLE, permite ejecutar el modelo en equipos modestos (RTX 4060, RTX 3070) a costa de menor velocidad (17-21 tokens por segundo).
- Experimentación con modelos sin alineación: útil para estudiar el comportamiento de modelos desalineados en entornos controlados de investigación, siempre con las cautelas éticas y legales correspondientes.
- Procesamiento de documentos largos en chino e inglés: el contexto extendido del nivel de 24 GB permite resumir o analizar textos extensos en local sin depender de servicios en la nube.
- Prototipado de pipelines de inferencia con el motor Strata: sirve como banco de pruebas para validar la integración del motor y las configuraciones de cuantización antes de pasar a producción.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks estandarizados (MMLU, HumanEval, GSM8K) en la información disponible. El autor únicamente aporta métricas de rendimiento de inferencia por nivel de hardware, que se recogen a continuación tal como las declara:

| Nivel | Cuantización | VRAM pico | Prefill (tok/s) | Decodificación T=1 (tok/s) | Decodificación con bucle (tok/s) |
|---|---|---|---|---|---|
| 8 GB + 32 GB RAM | UD-IQ3_XXS | 5,23 GiB | no disponible | 17,18 | 21,00 (T=2) |
| 16 GB fast | UD-IQ3_XXS | 13,15 GiB | 715,6 | 37,13 | 39,14-41,08 (T=3) |
| 16 GB hq | UD-IQ4_XS | 13,11 GiB | 451,6 | no disponible | 37,36 (T=2) |
| 24 GB | UD-IQ4_XS | 20,83 GiB | 1 353,6 | 73,00 | 45,26 (T=3) |
| 24 GB peak | UD-IQ4_XS | 20,83 GiB | 1 545,6 | no disponible | 46,24 (T=3 + LoopCD) |

Estas cifras proceden de la model card del autor y no han sido verificadas de forma independiente; deben interpretarse como orientativas.

## Requisitos de hardware

- VRAM estimada: 5,23 GiB en el nivel de 8 GB; 13,11-13,15 GiB en los niveles de 16 GB; 20,83 GiB en los niveles de 24 GB.
- GPU recomendadas por nivel: RTX 4060, RTX 3070 o RTX 3060 Ti para 8 GB; RTX 4060 Ti 16G, RTX 4070 Ti Super, RTX 4080 o RX 7800 XT para 16 GB; RTX 3090, RTX 4090, RTX 5090 o RX 7900 XTX para 24 GB; también Apple Silicon con 36 GB o más de memoria unificada.
- Cabe en GPU de consumo: sí, en todos los niveles, siempre que se cumplan los requisitos de memoria del sistema (32 GB de RAM recomendados) y se disponga de almacenamiento NVMe para los niveles que leen la tabla PLE desde disco.
- Opciones de despliegue: el modelo requiere el motor Strata (versión 0.2.28 o superior), con instaladores para Windows, macOS y Linux. No se declara compatibilidad con llama.cpp, vLLM, Ollama ni TGI.
- Latencia y throughput: según el autor, entre 17 y 73 tokens por segundo en decodificación directa y entre 21 y 46 tokens por segundo con bucle, con prefill de hasta 1 545,6 tokens por segundo en el nivel de 24 GB peak.

## Comparativa con modelos similares

| Modelo | Parámetros | Contexto | Licencia | Formato / motor | Notas |
|---|---|---|---|---|---|
| Qwen4-35B-A3B-Uncensored-Strata | ~35B nominales, ~3B activos | hasta 131K (nivel 24 GB) | Apache 2.0 | GGUF + Strata | Variante uncensored con bucle; métricas solo del autor |
| Qwen4-35B-A3B (base) | ~35B nominales, ~3B activos | no disponible | no disponible | safetensors / GGUF | Modelo original alineado; referencia de partida |
| Looped-Qwen3.8-Flash-Next | no disponible | no disponible | no disponible | no disponible | Proyecto citado por el autor como inspiración; sin datos comparables |
| Qwen3.8-Flash (familia) | no disponible | no disponible | no disponible | no disponible | Alternativa de la misma familia; sin datos verificables en la información disponible |

No se dispone de datos de benchmarks comparativos verificables entre estos modelos en la información proporcionada.

## Limitaciones y advertencias

- El modelo es una variante uncensored: se han eliminado o reducido las capas de rechazo, por lo que puede generar contenido inapropiado, ilegal o dañino sin filtros. Su uso en producción requiere moderación externa.
- Los sesgos del modelo base (chino e inglés) persisten y no han sido documentados por el autor.
- Riesgo de alucinación no cuantificado; no hay benchmarks que permitan estimar su fiabilidad factual.
- Idiomas soportados limitados a chino e inglés; el rendimiento en castellano no está garantizado.
- Dependencia de un motor propietario de terceros (Strata) que no es estándar en el ecosistema: no funciona con llama.cpp, vLLM, Ollama ni TGI según la información disponible.
- Las cifras de rendimiento y VRAM proceden únicamente del autor y no han sido replicadas de forma independiente.
- El repositorio ocupa 50 GB y requiere descargar subdirectorios concretos; una clonación completa puede agotar el almacenamiento.
- Aunque la licencia declarada es Apache 2.0, la condición de modelo derivado de Qwen4 y de adaptadores de terceros puede introducir obligaciones adicionales no detalladas; conviene revisar las licencias de los modelos base antes de un uso comercial.
- El número de parámetros del safetensors (20 480 395 008) no coincide con el nombre comercial (35B), lo que sugiere posibles discrepancias en el etiquetado o en el recuento de expertos.

## Enlaces

- Repositorio Hugging Face: https://huggingface.co/Jaython/Qwen4-35B-A3B-Uncensored-Strata
- Modelo base sin cuantizar: https://huggingface.co/Jaython/Qwen4-35B-A3B-FP8-Uncensored
- Adaptador de bucle: https://huggingface.co/Jaython/Looped-Qwen4-35B-A3B-FP8-Uncensored-Adapter
- GGUF de referencia de Unsloth: https://huggingface.co/unsloth/Qwen4-35B-A3B-GGUF
- Motor de inferencia Strata: https://github.com/Niko1221/Strata
- Releases de Strata: https://github.com/Niko1221/Strata/releases/latest
- Proyecto Looped-Qwen3.8-Flash-Next: https://huggingface.co/alesha-pro/Looped-Qwen3.8-Flash-Next
- Informe técnico GLM-5.4: https://z.ai/blog/glm-5.4
- Paper LoopCD (Apple): arXiv:2610.02185
- Paper Loop Transform (DeepSeek): arXiv:2611.13378
