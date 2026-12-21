# Harsha001/DeepSeek-V4.1-Flash-1017-Uncensored-GSQ-RCO-StrixHalo-GGUF

## Resumen

DeepSeek-V4.1-Flash-1017-Uncensored-GSQ-RCO-StrixHalo-GGUF es una cuantización GGUF de muy bajo bit de un modelo MoE de DeepSeek (base `deepseek-ai/DeepSeek-V4.1-Flash-1017`), publicada por el usuario Harsha001 y optimizada específicamente para ejecutarse en equipos con AMD Strix Halo de 128 GB de memoria unificada. El autor aplica poda de expertos (conserva 312 de los 384 expertos por capa), cuantización mixta ROCmIQ de 1 a 2 bits en los expertos y Q5_K en atención y expertos compartidos, además de una tabla Engram de 110,6 GB que permanece en SSD y se consulta bajo demanda.

El modelo derivado elimina los rechazos del modelo original mediante técnicas de *abliteration* (el autor lo etiqueta como "uncensored") y se distribuye como un conjunto de 4 shards GGUF con un borrador opcional (drafter) MTP para decodificación especulativa. Requiere el fork ROCmFPX de llama.cpp, ya que el llama.cpp upstream todavía no soporta DeepSeek-V4.1. La relevancia actual reside en que permite ejecutar un MoE de gran escala en hardware de consumo integrado (APU Strix Halo) a costa de una degradación medible de calidad (KL 0,524 frente al modelo completo, perplejidad 3,43 frente a 2,28 en wikitext-2).

Nota: la página está marcada por el autor como versión antigua; existe una versión posterior (1214) con soporte de visión y mayor velocidad.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | MoE (transformer con mezcla de expertos), GGUF, con tabla Engram y drafter MTP opcional |
| Parametros totales | no disponible (recuento de parámetros sin verificar; el repo ocupa 976,9 GB) |
| Parametros activos | no disponible |
| Longitud de contexto | 65.536 tokens (valor usado en el comando de ejemplo con `-c 65536`) |
| Tipos de cuantizacion | ROCmIQ1_S (gate/up de expertos), ROCmIQ2_XXS (down de expertos), Q5_K (atención y expertos compartidos); drafter en IQ2_XXS_ROCMIQ, Q4_0_STRIX o Q8_0_ROCMFPX |
| Idiomas soportados | no disponible |
| Licencia | MIT |
| Formato de pesos | GGUF (4 shards: 3 de modelo + 1 de tabla Engram de 110,6 GB) |

## Arquitectura y entrenamiento

El modelo base es un MoE de DeepSeek denominado V4.1-Flash-1017. La cuantización conserva 312 de los 384 expertos por capa (poda de expertos) y aplica cuantización de 1 a 2 bits a los expertos restantes, mientras que las capas de atención y los expertos compartidos se mantienen en Q5_K. Incluye una tabla de búsqueda Engram de 110,6 GB que, con `-lzm on`, permanece en SSD y solo se leen las filas necesarias. El autor no documenta el número de tokens de entrenamiento, la composición del dataset ni si hubo RLHF o DPO; esos datos corresponden al modelo base y no están disponibles en la información proporcionada.

La innovación técnica principal es la combinación de cuantización ROCmIQ orientada a GPU (Vulkan) con decodificación especulativa mediante un drafter MTP (`DStrix`), que permite acelerar la generación en APUs Strix Halo. El autor también aplica *abliteration* para eliminar los rechazos del modelo original. Los tipos ROCmIQ están diseñados para GPU y funcionan en CPU, pero lentamente. El repositorio incluye referencias a dos artículos (arXiv:2604.18556 y arXiv:2605.00649) sin detallar su contenido.

## Capacidades

- Generación de texto en modo conversacional y de razonamiento.
- Modo "thinking" (etiquetas think) con planificación previa a la respuesta; el autor advierte que con thinking activado el modelo puede planificar extensamente antes de responder a peticiones que el original rechazaría.
- Decodificación especulativa mediante drafter MTP opcional (`--spec-type draft-dspark`).
- Soporte de plantilla Jinja (`--jinja`) para tool calling y function calling, según el comando de ejemplo.
- Capacidades multilingües: no disponibles (no se especifican idiomas).
- Visión (entrada de imagen): no en esta versión 1017 (sí en la versión 1214).
- Sin censura de rechazos (uncensored) por abliteration.

## Casos de uso

- Inferencia local en APU AMD Strix Halo de 128 GB: el modelo está optimizado para ejecutarse con unos 95 GiB en memoria GPU y la tabla Engram en SSD NVMe, lo que permite usar un MoE de gran escala en hardware integrado sin GPU dedicada.
- Asistentes de código con tool calling: el soporte de plantilla Jinja y la decodificación especulativa permiten integrarlo en flujos de generación de código y llamadas a funciones, siempre que se acepte la degradación de calidad de la cuantización de 1-2 bits.
- Investigación sobre cuantización extrema y poda de expertos: el repositorio publica métricas de KL, perplejidad y coincidencia de top token frente al modelo completo, útil para estudiar el impacto de la cuantización de bajo bit en MoE.
- Evaluación de decodificación especulativa: el drafter MTP y las distintas cuantizaciones del drafter (IQ2_XXS, Q4_0, Q8_0) permiten medir el compromiso entre memoria y velocidad de aceptación de tokens.
- Escenarios sin restricciones de contenido: al estar ablacionado, puede usarse en investigación de seguridad y red-teaming para estudiar comportamientos sin rechazos.
- Despliegue con contexto largo: la ventana de 65.536 tokens permite tareas de resumen y análisis de documentos extensos en local, con la advertencia de que la calidad es inferior a la del modelo completo.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks estándar (MMLU, HumanEval, GSM8K) en la información disponible. El autor publica métricas de fidelidad de la cuantización frente al modelo completo:

| Build | KL divergence | Mismo top token | Perplejidad (wikitext-2) |
|---|---|---|---|
| IQ1_S_ROCMIQ-E312 | 0,524 ± 0,006 | 78,4 % | 3,43 |
| IQ1_M-E320 (eliminado) | 0,550 ± 0,006 | 77,7 % | 3,54 |
| Modelo completo (MXFP4 nativo) | no disponible | no disponible | 2,28 |

En tool calls y código (16 chunks de 2048 tokens, CPU), la perplejidad del archivo antiguo es 1,660 ± 0,018 y la del actual 1,671 ± 0,019. No hay cifras de velocidad para la versión 1017; para la 1214 la comunidad midió unos 21 tokens por segundo en Strix Halo.

## Requisitos de hardware

- VRAM/memoria GPU: unos 94,9 GiB para el build IQ1_S_ROCMIQ-E312; unos 102 GiB con el drafter IQ2_XXS (4,4 GiB adicionales). El autor indica que la GPU debe poder usar unos 100 GiB (102 GiB con drafter).
- Hardware objetivo: APU AMD Strix Halo con 128 GB de memoria unificada; hay que ajustar la memoria gráfica máxima en BIOS o en AMD Software en Windows, o elevar el límite GTT en Linux.
- Almacenamiento: descarga de unos 213 GB; los archivos deben estar en una unidad NVMe rápida porque la tabla Engram (110,6 GB) se lee desde SSD.
- No cabe en GPU de consumo convencionales (RTX 4090, etc.) por el requisito de ~95 GiB.
- Despliegue: fork ROCmFPX de llama.cpp (`llama-server`, `llama-cli`, `llama-bench`) con compilación Vulkan; usar `-lm dio -lzm on` (no `-lm mmap`, que puede provocar fallos del driver en GPU integrada); builds anteriores al commit `1901e9d51` no deben usarse con mmap.
- Latencia/throughput: no disponible para 1017; ~21 tok/s en Strix Halo para la versión 1214 según la comunidad.

## Comparativa con modelos similares

| Modelo | Parámetros | Contexto | Calidad | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| DeepSeek-V4.1-Flash-1017 Uncensored (este) | no disponible (MoE, 312/384 expertos) | 65.536 | KL 0,524; perplejidad 3,43 | MIT | GGUF, requiere ROCmFPX |
| DeepSeek-V4.1-Flash-1214 Uncensored (versión nueva del mismo autor) | no disponible | no disponible | KL 0,478; ~21 tok/s en Strix Halo; con visión | MIT | GGUF, requiere ROCmFPX |
| Modelo base DeepSeek-V4.1-Flash-1017 (completo) | no disponible | no disponible | perplejidad 2,28 (MXFP4) | no disponible | pesos completos |

No se dispone de datos de otros modelos comparables de la misma categoría en la información proporcionada.

## Limitaciones y advertencias

- La cuantización de 1-2 bits con poda de expertos degrada la calidad de forma medible: perplejidad 3,43 frente a 2,28 del modelo completo y KL 0,524.
- La *abliteration* elimina los rechazos, lo que implica riesgo de generar contenido dañino o inapropiado; no es adecuada para despliegues comerciales sin filtros externos.
- Con thinking activado, el modelo puede planificar extensamente antes de responder a peticiones que el original rechazaría; el autor recomienda mayor presupuesto de tokens o menor esfuerzo.
- Requiere hardware muy específico (Strix Halo, ~95-102 GiB de memoria GPU) y el fork ROCmFPX; no funciona con llama.cpp upstream.
- Los tipos ROCmIQ funcionan en CPU pero lentamente.
- No soporta visión en esta versión 1017.
- El autor marca esta página como modelo antiguo y recomienda la versión 1214.
- Idiomas soportados no disponibles; sesgos conocidos no documentados.
- El recuento de parámetros está sin verificar; no se debe inferir tamaño de pesos ni VRAM a partir de él.

## Enlaces

- [Hugging Face: Harsha001/DeepSeek-V4.1-Flash-1017-Uncensored-GSQ-RCO-StrixHalo-GGUF](https://huggingface.co/Harsha001/DeepSeek-V4.1-Flash-1017-Uncensored-GSQ-RCO-StrixHalo-GGUF)
- [Versión nueva 1214](https://huggingface.co/Harsha001/DeepSeek-V4.1-Flash-1214-Uncensored-1-DGX-StrixHalo-GGUF)
- [Fork ROCmFPX de llama.cpp](https://github.com/HV3002/ROCmFPX)
- Modelo base: deepseek-ai/DeepSeek-V4.1-Flash-1017 (referenciado en la model card)
- arXiv:2604.18556 y arXiv:2605.00649 (referenciados en los tags del repositorio)
