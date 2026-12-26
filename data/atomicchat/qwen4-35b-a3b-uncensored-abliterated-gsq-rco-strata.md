# AtomicChat/Qwen4-35B-A3B-Uncensored-Abliterated-GSQ-RCO-Strata

## Resumen

Qwen4-35B-A3B-Uncensored-Abliterated-GSQ-RCO-Strata es una cuantización en formato Strata, publicada por AtomicChat, del modelo base Qwen4-35B-A3B-Uncensored-GSQ-RCO-GGUF, derivado a su vez de la familia Qwen4 de Alibaba en su variante de 35 000 millones de parámetros totales y 3 000 millones activos (MoE). El modelo se distribuye en 24 builds S8_K que integran un adaptador Repair LoRA, de modo que la inferencia requiere únicamente un archivo principal, una tabla PLE compartida y el tokenizador.

La relevancia de esta publicación radica en que empaqueta una versión "uncensored" (sin las capas de rechazo habituales) en un contenedor optimizado para Strata 0.2.29, con resultados medidos sobre un H100 SXM de 80 GB: las variantes Q5_K_M-RCO y Q5_K_M-GSQ responden correctamente 269/300 y 267/300 preguntas en un conjunto compuesto por MMLU-Pro, MATH-500 y BBH. El repositorio ocupa 877,1 GB y acumula 133 984 descargas y 127 likes en Hugging Face.

La licencia declarada es Apache 2.0, lo que permite uso comercial, pero la naturaleza "uncensored/abliterated" implica que el modelo no ha sido alineado con filtros de seguridad estándar y exige controles adicionales en despliegues de producción.

## Especificaciones técnicas

| Parámetro | Valor |
|---|---|
| Arquitectura | Mixture of Experts (MoE); arquitectura interna de transformer no detallada en la información disponible |
| Parámetros totales | 35B (según el nombre del modelo; no verificado) |
| Parámetros activos | 3B (según el nombre del modelo; no verificado) |
| Longitud de contexto | 8 192 tokens usados en la evaluación; no se especifica el máximo soportado |
| Tipos de cuantización | IQ1_S, IQ2_XXS, IQ2_XS, IQ2_S, IQ3_XXS, IQ3_S, IQ4_XS, Q4_K_M, Q5_K_M; variantes GSQ y RCO; builds S8_K |
| Idiomas soportados | no disponible |
| Licencia | Apache 2.0 |
| Formato de pesos | Strata (extensión `.strata`); los GGUF equivalentes se publican en el repo base |

## Arquitectura y entrenamiento

El modelo pertenece a la familia Qwen4 en configuración Mixture of Experts con 35B parámetros totales y 3B activos por token. La model card no detalla el número de expertos, el ratio de activación ni el esquema de atención, por lo que esos datos quedan como no disponibles. El pipeline de cuantización es propio de AtomicChat: los pesos GGUF del repositorio base se convierten a formato Strata con cuantizaciones de la familia IQ (importada de llama.cpp) junto con variantes GSQ y RCO, y se fusiona un adaptador Repair LoRA en cada archivo S8_K para compensar la degradación introducida por la cuantización.

La evaluación publicada mide fidelidad de la conversión: sobre 42 987 tokens de validación, la coincidencia top-1 entre el GGUF y Strata oscila entre el 86,06 % (IQ1_S-RCO) y el 93,00 % (IQ2_XS-GSQ), con divergencia KL media de 0,11501 a 0,03774 en el mismo rango. El modelo base es una versión "uncensored" y "abliterated", lo que indica que se han eliminado o atenuado direcciones de activación asociadas al rechazo; no se documentan ni el dataset de entrenamiento ni si hubo fases de RLHF o DPO.

## Capacidades

- Generación de texto en modo conversacional y de razonamiento, con "high reasoning effort" configurable en Strata.
- Razonamiento matemático y de sentido común medido en MATH-500 y BBH.
- Conocimiento general y profesional medido en MMLU-Pro.
- Modo de razonamiento extendido (etiquetas think) según la configuración de effort del motor Strata.
- Capacidad de seguir instrucciones sin filtros de rechazo heurísticos (comportamiento "uncensored").
- Predecición especulativa con MTP (multi-token prediction) disponible en el motor, desactivada en la evaluación publicada.
- Soporte de tool calling, agentes y multilingüismo: no documentado en la información disponible.

## Casos de uso

- Investigación en seguridad de modelos: evaluación de comportamiento sin alineación de rechazo para estudiar sesgos, jailbreaks y robustez frente a prompts adversarios en un entorno controlado.
- Análisis de contenido sensible en dominios legítimos (forense digital, moderación, periodismo de investigación), donde los filtros estándar bloquean consultas válidas sobre violencia, malware o temas médicos.
- Generación de código y documentación técnica en pipelines internos sin restricciones de contenido, aprovechando los 35B totales con solo 3B activos por token.
- Razonamiento matemático y resolución de problemas de varios pasos en entornos de investigación, con matemáticas evaluadas en MATH-500 (95-96/100 en las variantes Q5_K_M).
- Prototipado rápido en un único H100 SXM 80 GB: los archivos Q5_K_M caben en memoria y permiten medir rendimiento real antes de pasar a una versión GGUF con llama.cpp.
- Evaluación comparativa de cuantizaciones: los pares GSQ/RCO y los distintos niveles IQ permiten medir el impacto de la compresión en tareas concretas usando los datos de coincidencia top-1 y KL publicados.
- Despliegue en escritorio local mediante Atomic Chat Desktop o Strata, para usuarios que necesitan un asistente sin telemetría ni filtros externos.

## Benchmarks y rendimiento

| Build v6 con Repair | MMLU-Pro | MATH-500 | BBH | Total | Límite alcanzado |
|---|---:|---:|---:|---:|---:|
| Q5_K_M-RCO | 115/140 | 96/100 | 58/60 | 269/300 (89,7 %) | 3 |
| Q5_K_M-GSQ | 114/140 | 95/100 | 58/60 | 267/300 (89,0 %) | 4 |

Configuración: Strata 0.2.29 (Control 0.1.78, motor CUDA 0.1.79), NVIDIA H100 SXM 80 GB, driver 580.105.08, contexto 8 192 tokens, una petición a la vez, MTP desactivado, high reasoning effort, temperatura 0,7, top-k 20, top-p 0,9, semilla 42. Las respuestas ausentes o no parseables cuentan como incorrectas.

| Cuantización origen | Top-1 agreement | Mean KL |
|---|---:|---:|
| IQ1_S-GSQ | 86,07 % | 0,11498 |
| IQ1_S-RCO | 86,06 % | 0,11501 |
| IQ2_XXS-GSQ | 92,03 % | 0,04470 |
| IQ2_XXS-RCO | 92,02 % | 0,04470 |
| IQ2_XS-GSQ | 93,00 % | 0,03774 |
| IQ2_XS-RCO | 92,94 % | 0,03774 |
| IQ2_S-GSQ | 92,19 % | 0,03774 |

Medido sobre 42 987 tokens de validación comparando el GGUF fusionado con Strata. No se han publicado resultados de benchmarks adicionales en la información disponible.

## Requisitos de hardware

- VRAM estimada: con 35B totales y cuantizaciones IQ1_S/IQ2 las variantes rondan los 36 GB por archivo (verificado en IQ1_S, IQ2_XXS y IQ2_XS); los tamaños de IQ3, IQ4 y Q5 no están detallados en la información disponible.
- GPU recomendadas: NVIDIA H100 SXM 80 GB (validada en la evaluación); H100 PCIe validada para IQ2_S, IQ3_XXS, IQ3_S, IQ4_XS y Q4_K_M con MTP desactivado.
- GPU de consumo: no cabe en RTX 4090 (24 GB) en las cuantizaciones publicadas, ya que el archivo mínimo indicado es de 36 GB; se necesitaría memoria de sistema o partitioning.
- Despliegue: motor Strata 0.2.29 (Control 0.1.78, CUDA engine 0.1.79) y Atomic Chat Desktop 2.6.11 (esta última rechazó el layout con IQ3_S-GSQ en Linux). Para llama.cpp se recomienda usar los GGUF del repo base con un Repair LoRA separado. Para GPUs Blackwell, los builds Basalt.
- Latencia/throughput: no disponible; la evaluación se ejecutó con una petición concurrente y MTP desactivado, sin publicar tokens por segundo.

## Comparativa con modelos similares

| Modelo | Parámetros | Contexto | Licencia | Disponibilidad |
|---|---|---|---|---|
| Qwen4-35B-A3B-Uncensored-Abliterated-GSQ-RCO-Strata | 35B / 3B activos (no verificado) | 8 192 evaluado; máximo no disponible | Apache 2.0 | Strata (.strata) |
| Qwen4-35B-A3B-Uncensored-GSQ-RCO-GGUF | 35B / 3B activos (no verificado) | no disponible | Apache 2.0 | GGUF + LoRA separado |
| Qwen4-35B-A3B-Uncensored-Basalt | 35B / 3B activos (no verificado) | no disponible | Apache 2.0 | Basalt, orientado a Blackwell |

No se dispone de resultados de benchmarks comparativos entre estos tres repositorios ni con modelos alternativos de la misma categoría en la información proporcionada; los únicos datos de la familia son los 269/300 (RCO) frente a 267/300 (GSQ) publicados para este repositorio.

## Limitaciones y advertencias

- Los pesos totales y activos indicados (35B/3B) provienen del nombre del modelo y no han sido verificados por el recuento de parámetros.
- El modelo es "uncensored" y "abliterated": no incorpora los mecanismos de rechazo del modelo original, por lo que puede producir contenido sensible, ilegal o dañino sin filtrar. Requiere guardarraíles externos en cualquier uso de producción.
- El comportamiento sin alineación aumenta el riesgo de alucinación y de afirmaciones inventadas sin señales de incertidumbre; no se han publicado evaluaciones de factualidad.
- La cuantización introduce degradación medible: en IQ1_S la coincidencia top-1 con el GGUF cae al 86 % y KL sube a ~0,115, frente al 93 % y 0,038 de IQ2_XS. Las variantes más agresivas pueden degradar tareas de razonamiento.
- La longitud máxima de contexto no está documentada; la evaluación se hizo con 8 192 tokens.
- Los idiomas soportados no están especificados; no se garantiza calidad en castellano ni en idiomas distintos del inglés.
- El layout de archivos (un `.strata` + tabla PLE compartida + directorio tokenizador) no es compatible con todas las versiones de Atomic Chat Desktop; se documentó un rechazo en Linux con IQ3_S-GSQ.
- Se recomienda usar los GGUF con Repair LoRA separado si el motor es llama.cpp, ya que el formato Strata no es directamente portable.
- Licencia Apache 2.0 permite uso comercial, pero el usuario asume íntegramente la responsabilidad legal sobre el contenido generado.

## Enlaces

- Repositorio Hugging Face: https://huggingface.co/AtomicChat/Qwen4-35B-A3B-Uncensored-Abliterated-GSQ-RCO-Strata
- Modelo base GGUF: https://huggingface.co/AtomicChat/Qwen4-35B-A3B-Uncensored-GSQ-RCO-GGUF
- Builds Basalt para Blackwell: https://huggingface.co/AtomicChat/Qwen4-35B-A3B-Uncensored-Basalt
- Guía oficial de ejecución local: https://atomic.chat/blog/guides/how-to-run-qwen-4-35b-uncensored-locally
- Sitio de Atomic Chat: https://atomic.chat/
- GitHub Atomic Chat: https://github.com/AtomicBot-ai/Atomic-Chat
- Discord: https://discord.gg/8wGSsvmg4V
- X/Twitter: https://x.com/atomic_chat_hq
- API gestionada (AIMLAPI): https://aimlapi.com/lp/qwen4-35b-a3b-uncensored
