# Honkware/Hy4.1-flash-exl3-2.0bpw

## Resumen

Hy4.1-flash-exl3-2.0bpw es una cuantización EXL3 de 2,0 bits por peso (2,13 bpw efectivos, esquema H5) del modelo tencent/Hy4.1-flash, publicada por Honkware. El modelo base es un MoE multimodal de 155B de parámetros totales con 63,5B adicionales en una tabla Engram, más un codificador visual ViT y un drafter MTP DFly2-LC; la cuantización reduce el peso en disco a 61,4 GB y el requisito de VRAM a unos 38,5 GiB, lo que permite servir un modelo de este tamaño en una única GPU de 48 GB.

La ficha es relevante para desarrolladores que necesitan desplegar un modelo multimodal de gran tamaño con recursos limitados: el paquete incluye un drafter MTP embebido (mtp.safetensors, 506 MB, 4,00 bpw mixto) para decodificación especulativa, con una tasa de aceptación del 98,4 % en modo greedy y del 100,7 % a temperatura 0,6 respecto al drafter BF16 original. La cuantización se construyó con pack-llama aplicando asignación de bits sensible a la sensibilidad y un pulido posterior a la cuantización.

El modelo está pensado para inferencia con ExLlamaV3 (versión 1.7.6 o superior) y pipeline image-text-to-text, por lo que cubre tanto texto como visión. Su licencia es "other", por lo que las condiciones de uso comercial deben consultarse en el modelo base.

## Especificaciones técnicas

| Parámetro | Valor |
|---|---|
| Arquitectura | MoE transformer con tabla Engram, codificador visual ViT y drafter MTP DFly2-LC |
| Parámetros totales | 155B (MoE) + 63,5B (Engram) en el modelo base; tamaño del repo cuantizado: 61,4 GB |
| Parámetros activos | no disponible |
| Longitud de contexto | no disponible |
| Tipos de cuantización | EXL3 a 2,0 bpw (2,13 bpw efectivos, esquema H5); drafter MTP a 4,00 bpw mixto |
| Idiomas soportados | no disponible |
| Licencia | other |
| Formato de pesos | safetensors (EXL3, librería exllamav3) |

## Arquitectura y entrenamiento

El modelo base tencent/Hy4.1-flash es un transformer de mezcla de expertos (MoE) de 155B de parámetros, complementado con una tabla Engram de 63,5B que reside en CPU (K=4) y no se contabiliza en la VRAM de GPU. Incorpora además un codificador visual ViT para entrada de imagen y un drafter MTP (multi-token prediction) DFly2-LC que permite decodificación especulativa. La cuantización EXL3 de Honkware se generó con pack-llama mediante asignación de bits sensible a la sensibilidad y pulido posterior a la cuantización; el drafter embebido se optimizó con activaciones calibradas, asignación sensible a la sensibilidad y pulido ridge `.svh`.

No se dispone de información sobre el número de tokens de entrenamiento, la composición del dataset ni si el modelo base empleó RLHF o DPO. La model card solo documenta el proceso de cuantización y la evaluación del drafter especulativo, no el entrenamiento del modelo original.

## Capacidades

- Generación de texto conversacional multi-turno.
- Comprensión de imagen y texto (pipeline image-text-to-text) mediante el codificador ViT.
- Razonamiento multi-paso y modo de razonamiento (la evaluación del drafter incluye categorías "reasoning" en creativo y traducción).
- Generación de código y tareas agénticas (categorías "Agentic, code", "Agentic, curl" y "Coding" en la evaluación de decodificación especulativa).
- Traducción entre idiomas.
- Decodificación especulativa con drafter MTP embebido y dimensionado dinámico de borradores (`-dds`, `confidence_head_with_lc`).
- Soporte de tool calling / function calling: no disponible en la información proporcionada.
- Capacidades multilingües: no disponible en la información proporcionada.

## Casos de uso

- Asistencia de código en IDE o pipelines de CI/CD: el modelo cubre generación de código y tareas agénticas con curl, y el drafter MTP acelera la generación en estas categorías (5,06 tokens aceptados por borrador en "Agentic, code" en modo greedy).
- Atención al cliente multimodal: al aceptar imagen y texto, puede gestionar consultas con capturas de pantalla o documentos escaneados junto con conversación multi-turno.
- Traducción automática de documentos con imágenes: la categoría de traducción muestra tasas de aceptación del drafter superiores al 100 % respecto a BF16 a temperatura 0,6, lo que indica buen comportamiento en este dominio.
- Análisis de documentos técnicos con razonamiento: el modo de razonamiento evaluado en la model card permite cadenas de razonamiento sobre contenido textual y visual.
- Despliegue en una única GPU de 48 GB: con 38,5 GiB de VRAM (más 0,5 GiB con MTP), es viable en A6000, L40S o RTX 6000 Ada para servir un MoE de 155B.
- Evaluación comparativa de cuantizaciones: el paquete incluye métricas KL y PPL frente a BF16, útil para decidir entre 2,0, 3,0, 3,5 y 4,0 bpw según el presupuesto de VRAM.
- Investigación en decodificación especulativa: el drafter MTP embebido y los scripts `eval/spec_decode.py` permiten reproducir experimentos de aceptación por categoría.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks estándar (MMLU, HumanEval, GSM8K) en la información disponible. La model card solo reporta métricas de cuantización (KL y perplejidad frente a BF16) y de aceptación del drafter especulativo.

| Build | Huella | wiki2 KL | wiki2 PPL (Δ) | self-gen KL | self-gen PPL (Δ) |
|---|---|---|---|---|---|
| 2,0 bpw H5 (este) | 61,4 GB / 38,5 GiB VRAM | 0,2872 | 8,99 (+14,53 %) | 0,1545 | 1,99 (+15,62 %) |
| 3,0 bpw H6 | 88,6 GB / 56,4 GiB VRAM | 0,1066 | 8,35 (+6,38 %) | 0,0440 | 1,79 (+4,05 %) |
| 3,5 bpw H6 | 106,3 GB / 65,6 GiB VRAM | 0,0587 | 8,04 (+2,38 %) | 0,0231 | 1,75 (+2,05 %) |
| 4,0 bpw H6 | 116,0 GB / 74,6 GiB VRAM | 0,0399 | 7,84 (−0,19 %) | 0,0140 | 1,70 (−1,19 %) |

Referencia BF16: wiki2 PPL 7,85; self-gen PPL 1,72.

Aceptación del drafter MTP (tokens aceptados por borrador, % respecto a BF16):

| Categoría | Greedy | t=0,6 |
|---|---|---|
| Agentic, code | 5,06 (101,3 %) | 4,27 (91,8 %) |
| Agentic, curl | 3,52 (94,7 %) | 3,40 (88,1 %) |
| Coding | 1,87 (95,5 %) | 1,73 (92,9 %) |
| Creative | 1,27 (101,6 %) | 1,22 (93,1 %) |
| Creative (reasoning) | 1,23 (97,4 %) | 1,32 (110,0 %) |
| Translation | 1,68 (108,6 %) | 2,05 (103,6 %) |
| Translation (reasoning) | 1,49 (92,1 %) | 2,12 (129,5 %) |
| Trivial repetition | 1,88 (94,9 %) | 1,59 (80,2 %) |
| Overall | 1,96 (98,4 %) | 2,02 (100,7 %) |

## Requisitos de hardware

- VRAM estimada: 38,5 GiB para el modelo en GPU, más aproximadamente 0,5 GiB si se activa el drafter MTP. La tabla Engram (K=4) reside en CPU y no se incluye en esa cifra.
- GPU recomendadas: una única GPU con al menos 48 GB de VRAM (A6000, L40S, RTX 6000 Ada) o cualquier acelerador con 40 GB o más libres.
- GPU de consumo: no cabe en RTX 4090 (24 GB) ni en tarjetas de 32 GB; se requiere al menos 40 GB disponibles.
- Despliegue: ExLlamaV3 (versión 1.7.6 o superior) mediante TabbyAPI u otro loader compatible con EXL3. No es compatible con llama.cpp, Ollama ni vLLM en este formato.
- Latencia y throughput: no disponibles de forma absoluta; la decodificación especulativa con MTP alcanza 1,96 tokens aceptados por borrador en greedy y 2,02 a temperatura 0,6, lo que reduce el número de pasos de verificación.
- Nota de compatibilidad: en exllamav3 1.7.5 hay que fijar `"dfly_num_hidden_layers": 0` en `config.json` para cargar texto y visión sin MTP.

## Comparativa con modelos similares

| Modelo | Parámetros | Contexto | Rendimiento | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| Hy4.1-flash-exl3-2.0bpw | 155B MoE + 63,5B Engram (base) | no disponible | PPL wiki2 8,99 (+14,53 % vs BF16); aceptación MTP 98,4 % greedy | other | Hugging Face (EXL3) |
| Hy4.1-flash-exl3-3.0bpw | 155B MoE + 63,5B Engram (base) | no disponible | PPL wiki2 8,35 (+6,38 % vs BF16) | other | Hugging Face (EXL3) |
| Hy4.1-flash-exl3-4.0bpw | 155B MoE + 63,5B Engram (base) | no disponible | PPL wiki2 7,84 (−0,19 % vs BF16) | other | Hugging Face (EXL3) |
| tencent/Hy4.1-flash (BF16) | 155B MoE + 63,5B Engram | no disponible | PPL wiki2 7,85 (referencia) | other | Hugging Face |

No se dispone de datos de modelos de otros autores para comparar en la información proporcionada.

## Limitaciones y advertencias

- La cuantización a 2,0 bpw introduce una degradación medible: +14,53 % de perplejidad en wiki2 y +15,62 % en self-gen respecto a BF16. Para tareas sensibles a la precisión conviene valorar 3,0 bpw o superior.
- La licencia es "other": las condiciones de uso comercial dependen de los términos del modelo base tencent/Hy4.1-flash y deben verificarse antes de producción.
- Requiere exllamav3 1.7.6 o superior; en 1.7.5 el drafter MTP debe desactivarse manualmente.
- La tabla Engram reside en CPU, por lo que el rendimiento depende también de la memoria del sistema y del ancho de banda CPU-GPU.
- No hay información sobre sesgos, idiomas soportados ni riesgo de alucinación específica del modelo base en la documentación disponible.
- El modelo no es compatible con ecosistemas de inferencia distintos de ExLlamaV3 (llama.cpp, vLLM, TGI, Ollama), lo que limita las opciones de despliegue.
- El pipeline declarado es image-text-to-text; no se documentan capacidades de audio ni de tool calling.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/Honkware/Hy4.1-flash-exl3-2.0bpw
- Modelo base: https://huggingface.co/tencent/Hy4.1-flash
- Colección de variantes EXL3: https://huggingface.co/collections/Honkware/hy41-flash-exl3-6b2d1b14c9173d0a8bf9cc8d
- Variante 3,0 bpw: https://huggingface.co/Honkware/Hy4.1-flash-exl3-3.0bpw
- Variante 3,5 bpw: https://huggingface.co/Honkware/Hy4.1-flash-exl3-3.5bpw
- Variante 4,0 bpw: https://huggingface.co/Honkware/Hy4.1-flash-exl3-4.0bpw
- ExLlamaV3: https://github.com/turboderp-org/exllamav3
- pack-llama: https://github.com/Honkware/pack-llama
- TabbyAPI: https://github.com/the
