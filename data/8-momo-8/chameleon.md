# 8-momo-8/chameleon

## Resumen

Chameleon es una versión cuantizada del modelo Qwen4-35B-A3B, publicada por el usuario 8-momo-8 en Hugging Face bajo licencia Apache 2.0. Según la model card, se trata de un merge entre la base Qwen GSQ y un adaptador LoRA, orientado a velocidad y a tool calling paralelo con razonamiento reducido ("low-thinking"), con inspiración declarada en Swift y DeepSeek. El repositorio incluye dos variantes en formato GGUF: una GSQ con cuantización mixta de familia IQ3_S y una variante UD-Q4_K_XL.

El modelo tiene 56.376.690.560 parámetros totales según los metadatos del Hub y una arquitectura MoE (el nombre indica 35B de parámetros activos sobre una base A3B), aunque la model card no detalla la arquitectura interna ni la longitud de contexto. El repositorio ocupa 153,4 GB e incluye proyectores de visión (mmproj) para ambas variantes, un drafter DFlash2 para decodificación especulativa y herramientas NPU.

Su relevancia es limitada pero específica: está pensado y medido exclusivamente en un sistema AMD Strix Halo (Ryzen AI MAX+ 395, 128 GiB de memoria unificada), con un fork propio del motor Gufo. Es un artefacto de nicho para despliegue local en hardware AMD con memoria unificada, no un modelo de propósito general con benchmarks públicos comparables.

## Especificaciones técnicas

| Parámetro | Valor |
|---|---|
| Arquitectura | MoE (según el nombre, base Qwen4-35B-A3B); detalles internos no disponibles |
| Parámetros totales | 56.376.690.560 |
| Parámetros activos | no disponible (el nombre sugiere 3B activos, sin confirmar en la model card) |
| Longitud de contexto | no disponible |
| Tipos de cuantización | GSQ: mixta IQ3_S/IQ3_XXS/IQ2_S/IQ2_XXS/IQ2_XS/IQ1_M con BF16, Q5_K, Q4_K, Q6_K, IQ4_XS y Q8_0; UD-Q4: mixta Q4_K/Q5_K/Q6_K/Q8_0/IQ4_NL/F16 |
| Idiomas soportados | inglés (en) |
| Licencia | Apache 2.0 |
| Formato de pesos | GGUF (912 tensores por variante), con proyectores mmproj BF16/F16 |

## Arquitectura y entrenamiento

La model card no describe en detalle la arquitectura interna. El nombre del modelo y las referencias a tensores `ssm_out` y `ssm_beta_alpha` en la tabla de cuantización indican la presencia de capas SSM (state space model) junto con atención y expertos enrutados, lo que apunta a una arquitectura híbrida MoE con componentes SSM, coherente con el nombre Qwen4-35B-A3B. No se especifican el número de tokens de entrenamiento, la composición del dataset ni si hubo RLHF o DPO.

El proceso de construcción sí está documentado: se fusiona una base Qwen GSQ con un adaptador LoRA suministrado, y se publican dos variantes cuantizadas (GSQ y UD-Q4_K_XL). La model card menciona un drafter DFlash2 para decodificación especulativa y un conjunto de programas NPU para offload de prefill, pero no se describen innovaciones arquitectónicas propias del modelo más allá de la cuantización y del fork del motor.

## Capacidades

- Generación de texto conversacional en inglés.
- Generación de código: la model card reporta HumanEval 160/164.
- Tool calling paralelo, con optimización explícita para "low-thinking parallel tool calling".
- Capacidades de visión mediante los proyectores mmproj incluidos (BF16 en la variante GSQ, F16 en la variante UD).
- Razonamiento de varios pasos con modo de razonamiento reducido ("low-thinking").
- Decodificación especulativa mediante el drafter DFlash2 incluido en el repositorio.
- Soporte multilingüe: solo inglés declarado.
- No se documentan capacidades de audio ni modo thinking extendido más allá de la referencia a "low-thinking".

## Casos de uso

- Asistente de código en local: el modelo puede integrarse en editores o pipelines de CI/CD para autocompletado y revisión de código, aprovechando el tool calling paralelo y el resultado de HumanEval reportado (160/164).
- Agentes con múltiples herramientas: el soporte de tool calling paralelo y el modo "low-thinking" lo hacen adecuado para orquestación de agentes donde la latencia importa más que el razonamiento profundo.
- Despliegue en hardware AMD Strix Halo: es el escenario para el que fue medido; con 128 GiB de memoria unificada y el fork de Gufo, puede ejecutarse con offload de prefill a NPU.
- Procesamiento de documentos con visión: los proyectores mmproj permiten tareas de imagen a texto (descripción de capturas, extracción de información de documentos escaneados) en inglés.
- Experimentación con cuantizaciones mixtas: el repositorio publica el censo completo de tipos de tensor por variante, útil para investigar el impacto de cuantizaciones IQ3/IQ2 en modelos MoE híbridos.
- Evaluación de decodificación especulativa: el drafter DFlash2 incluido permite reproducir y medir ganancias de velocidad en entornos locales.

## Benchmarks y rendimiento

| Benchmark | Resultado | Notas |
|---|---|---|
| HumanEval | 160/164 | Reportado en la model card como resultado final |
| LiveCodeBench-25 | Empate en xhigh y low | Sin cifra numérica publicada |
| SWE-bench (subconjunto) | Sin puntuación | La evaluación con Docker se detuvo a petición del autor, sin reclamar resultado |

No se han publicado resultados de MMLU, GSM8K ni otros benchmarks estándar en la información disponible. Las mediciones de velocidad se realizaron en un sistema AMD Strix Halo (Ryzen AI MAX+ 395, gfx1151, ROCm/HIP, 128 GiB de memoria unificada) con el fork de Gufo y el drafter DFlash2; la propia model card advierte de que esas cifras no son transferibles a otras GPU ni a ejecución solo en CPU.

## Requisitos de hardware

- VRAM/memoria estimada: la variante GSQ ocupa 57,57 GB en un solo archivo GGUF; la variante UD-Q4 ocupa 36,24 GB. Los proyectores de visión añaden unos 0,9 GB.
- GPU recomendadas: el autor solo documenta ejecución en AMD Ryzen AI MAX+ 395 (gfx1151, RDNA 3.5 integrada) con 128 GiB de memoria unificada y backend ROCm/HIP.
- GPU de consumo: la variante UD-Q4 (36,24 GB) no cabe en GPU de consumo de 24 GB; la GSQ (57,57 GB) tampoco. No hay datos de ejecución en RTX 4090 u otras GPU de consumo.
- Opciones de despliegue: el motor de referencia es el fork de Gufo (rama `gsq-rco-iq3`). La model card indica que los archivos son GGUF estándar y pueden ejecutarse con otros motores compatibles con GGUF en otras GPU, aunque no se han publicado mediciones en ellos. No se documenta compatibilidad con vLLM, TGI, Ollama o llama.cpp.
- Latencia y throughput: no se publican cifras concretas en la información disponible; la model card remite al documento de resultados de velocidad en la rama del fork de Gufo.

## Comparativa con modelos similares

| Modelo | Parámetros | Contexto | Licencia | Disponibilidad | Notas |
|---|---|---|---|---|---|
| Chameleon (este modelo) | 56,4B totales (MoE) | no disponible | Apache 2.0 | GGUF en Hugging Face | Medido solo en Strix Halo con fork de Gufo |
| Qwen4-35B-A3B (base declarada) | ~35B (A3B) | no disponible | no disponible | no disponible en esta búsqueda | Base sobre la que se construye el merge |
| Alternativas de la misma categoría | no disponible | no disponible | no disponible | no disponible | No se dispone de datos comparables en la información proporcionada |

No se dispone de información suficiente para comparar con alternativas concretas de la misma categoría; los datos de la base Qwen4-35B-A3B no aparecen en la información proporcionada.

## Limitaciones y advertencias

- Sesgos conocidos: no documentados en la model card; al estar entrenado solo en inglés, el rendimiento en otros idiomas no está garantizado.
- Riesgo de alucinación: no evaluado ni documentado.
- Limitaciones de contexto e idioma: solo se declara inglés; la longitud de contexto no está especificada.
- Licencia: Apache 2.0 según la model card y los metadatos GGUF, lo que permite uso comercial, pero la procedencia exacta de la base y del adaptador LoRA debe verificarse en `results/PUBLICATION_RECORD.md`.
- Caveat de producción: las mediciones de velocidad solo aplican a Strix Halo con el fork de Gufo; el rendimiento en otras GPU o en CPU no está caracterizado.
- La evaluación de SWE-bench se detuvo sin puntuación, por lo que no hay evidencia publicada de rendimiento en tareas de ingeniería de software reales.
- El repositorio es de un autor individual (8-momo-8) con 307 descargas y 0 likes en el momento de la consulta; la madurez y el soporte del proyecto son limitados.
- El tamaño del repo (153,4 GB) incluye múltiples variantes, shards y herramientas; hay que seleccionar cuidadosamente los archivos necesarios.

## Enlaces

- Hugging Face: https://huggingface.co/8-momo-8/chameleon
- Fork del motor Gufo (rama `gsq-rco-iq3`): https://github.com/8-momo-8/GSQ-RCO-fork/tree/gsq-rco-iq3
- Documento de resultados de velocidad: https://github.com/8-momo-8/GSQ-RCO-fork/blob/gsq-rco-iq3/docs/chameleon-speed-results.md
