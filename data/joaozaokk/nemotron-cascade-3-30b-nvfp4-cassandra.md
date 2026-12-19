# JoaoZaokk/Nemotron-Cascade-3-30B-NVFP4-Cassandra

## Resumen

Nemotron-Cascade-3-30B-NVFP4-Cassandra es una cuantización de precisión mixta del modelo nvidia/Nemotron-Labs-Cascade-3-30B-A3B, publicada por el usuario JoaoZaokk en Hugging Face. Se trata de un checkpoint de tipo MoE (mixture of experts) con arquitectura híbrida nemotron_h, comprimido a un formato NVFP4 (OCP FP4 E2M1, group_size=16) combinado con rotaciones Walsh-Hadamard (H_128 y H_64) y una técnica denominada Block-Wise Cassandra con SIGReg.

El objetivo del proyecto es reducir el tamaño del checkpoint de 63,156 GB en BF16 a 18,602 GB (compresión de 3,40x), permitiendo su ejecución en una única GPU RTX 3090 de 24 GB con aproximadamente 19,37 GB de VRAM. La cuantización mantiene un suelo estricto de 4 bits, sin pesos de 3 bits ni ternarios, y emplea un diseño de empaquetado exacto sobre 152 capas cuantizadas.

Su relevancia radica en que demuestra que una cuantización agresiva a 4 bits con rotaciones Hadamard y la técnica Cassandra puede acercarse al rendimiento del modelo original en BF16, con una caída de solo 2,0 puntos porcentuales en la evaluación generativa micro (78,0% frente a 80,0%), y con un KLD de 0,072863 frente al 0,237470 de una cuantización NVFP4 ingenua.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | nemotron_h (MoE, híbrida) |
| Parametros totales | 18.582.744.726 (según metadatos del Hub; el modelo base se denomina 30B-A3B) |
| Parametros activos | no disponible (la denominación A3B sugiere ~3B activos, no confirmado en la información) |
| Longitud de contexto | no disponible |
| Tipos de cuantizacion | NVFP4 (E2M1, group_size=16) con H_128/H_64, FP8 E4M3 per-row, INT8 per-row para embeddings y lm_head |
| Idiomas soportados | no disponibles |
| Licencia | OpenMDW-1.1 (heredada de nvidia/Nemotron-Labs-Cascade-3-30B-A3B) |
| Formato de pesos | safetensors (con código personalizado de carga) |

## Arquitectura y entrenamiento

El modelo base es nvidia/Nemotron-Labs-Cascade-3-30B-A3B, un modelo MoE con arquitectura nemotron_h que combina capas de tipo Mamba y de atención, según se deduce de los operadores mencionados en los microbenchmarks (Mamba in_proj, Mamba out_proj, MoE up/down, Shared up). El checkpoint cuantizado distribuye 152 capas cuantizadas: 45 capas NVFP4 con rotación H_128, 23 capas NVFP4 con rotación H_64, 82 capas FP8 E4M3 per-row y 2 capas INT8 per-row para embeddings y lm_head.

La técnica de cuantización combina NVFP4 (formato OCP FP4 E2M1 con group_size=16) con rotaciones Walsh-Hadamard de tamaño 128 y 64, junto con Block-Wise Cassandra y SIGReg. La verificación round-trip es bit-exacta (max_abs_err = 0,0 en 2D y en expertos MoE 3D, sin NaN/Inf). No se dispone de información sobre el proceso de entrenamiento del modelo base (número de tokens, composición del dataset, RLHF/DPO) en la información proporcionada.

## Capacidades

- Generación de texto y razonamiento, con modo de pensamiento activable (enable_thinking=True según la evaluación generativa).
- Resolución de problemas matemáticos (evaluado en MATH y GSM8K).
- Generación de código (evaluado en HumanEval).
- Razonamiento científico (evaluado en GPQA).
- Capacidades multilingües, con evaluación específica en portugués de Brasil (PT-BR).
- Soporte de tool calling y function calling: no disponible en la información proporcionada.
- Soporte de agentes y razonamiento multi-paso: no disponible en la información proporcionada.
- Capacidades de visión o audio: no disponibles en la información proporcionada.

## Casos de uso

- Inferencia en GPU de consumo: el checkpoint cabe en una RTX 3090 de 24 GB con ~19,37 GB de VRAM, lo que permite ejecutar un modelo MoE de gran tamaño en hardware asequible sin necesidad de GPUs de centro de datos.
- Evaluación de técnicas de cuantización: sirve como referencia reproducible para estudiar el impacto de NVFP4, rotaciones Hadamard y Block-Wise Cassandra frente a cuantizaciones ingenuas, con métricas de KLD, PPL y acuerdo top-1 publicadas.
- Razonamiento matemático en producción: el modelo mantiene 22/24 en GSM8K y 13/16 en MATH tras la cuantización, adecuado para tareas de cálculo y resolución de problemas con requisitos de memoria reducidos.
- Generación de código asistida: con 17/20 en HumanEval (incluso superior al BF16 en esa prueba), puede integrarse en pipelines de autocompletado o revisión de código donde el presupuesto de VRAM sea limitado.
- Procesamiento multilingüe: la evaluación en PT-BR (19/20) sugiere buen rendimiento en portugués, útil para aplicaciones de atención al cliente o generación de contenido en ese idioma.
- Despliegue en Blackwell SM120: los microbenchmarks muestran aceleraciones de 2,83x a 3,38x con kernels NVFP4 en RTX PRO 6000, lo que lo hace adecuado para entornos con GPUs Blackwell que aprovechen el formato FP4 nativo.
- Exportación a BF16 para fine-tuning: el loader incluye exportación streaming a BF16 safetensors, permitiendo recuperar el modelo en precisión completa para ajuste posterior.

## Benchmarks y rendimiento

### Escalera KLD y PPL en 4 dominios (12.240 tokens)

| Escalón | Método | Tamaño (GB) | KLD ↓ | PPL ↓ | Acuerdo Top-1 ↑ | Kurtosis de pesos |
|---|---|---:|---:|---:|---:|---:|
| 0 | BF16 oficial | 63,156 | 0,000000 | 7,1507 | 100,00% | 0,1356 |
| 1 | PTQ FP8 E4M3 8-bit | 32,100 | 0,033651 | 7,2349 | 91,96% | n/a |
| 2 | PTQ NVFP4 ingenuo g=16 | 17,850 | 0,237470 | 8,0419 | 80,90% | 0,1356 |
| 3 | PTQ Hadamard H_128 + NVFP4 g=16 | 17,850 | 0,178867 | 7,6492 | 82,87% | -0,0035 |
| 4 | NVFP4 g=16 + H_128/H_64 + Cassandra + SIGReg | 18,602 | 0,072863 | 7,2160 | 89,19% | -0,0035 |

### Evaluación generativa (N=100, enable_thinking=True, max_new_tokens=2048)

| Variante | VRAM en ejecución | Micro (N=100) | Macro | GPQA (20) | GSM8K (24) | HumanEval (20) | MATH (16) | PT-BR (20) |
|---|---:|---:|---:|---:|---:|---:|---:|---:|
| BF16 oficial | 63,21 GB | 80/100 (80,0%) | 79,67% | 9/20 (45,0%) | 23/24 (95,83%) | 16/20 (80,0%) | 14/16 (87,5%) | 18/20 (90,0%) |
| NVFP4 + Cassandra | 19,37 GB | 78/100 (78,0%) | 77,58% | 7/20 (35,0%) | 22/24 (91,67%) | 17/20 (85,0%) | 13/16 (81,25%) | 19/20 (95,0%) |

Comparación emparejada frente a BF16 oficial: 72 aciertos en ambos, 8 solo en BF16, 6 solo en NVFP4, 14 fallos en ambos (delta micro = -2,0 pp).

### Microbenchmark de kernels NVFP4 en Blackwell SM120 (RTX PRO 6000)

| Operador (M x K x N) | BF16 (TF) | NVFP4 (TF) | Aceleración |
|---|---:|---:|---:|
| Mamba in_proj (4096x2688x10304) | 391,7 | 1.287,4 | 3,29x |
| Mamba out_proj (4096x4096x2688) | 366,7 | 1.239,3 | 3,38x |
| Shared up (4096x2688x3712) | 362,8 | 1.203,2 | 3,32x |
| MoE down (4096x1856x2688) | 362,5 | 1.024,5 | 2,83x |
| MoE up (4096x2688x1856) | 315,9 | 982,8 | 3,11x |

## Requisitos de hardware

- VRAM estimada para inferencia: ~19,37 GB en ejecución según la model card; el checkpoint ocupa 18,602 GB en disco.
- GPU recomendadas: RTX 3090 (24 GB) es la GPU de referencia citada; RTX PRO 6000 (Blackwell SM120) para aprovechar kernels NVFP4 con aceleraciones de 2,83x a 3,38x.
- Cabe en GPU de consumo: sí, en una RTX 3090 de 24 GB.
- Opciones de despliegue: carga mediante el loader independiente `cascade3_nvfp4_loader.py` (PyTorch puro, sin compilación C++) con `transformers >= 5.27` y la clase integrada `NemotronHForCausalLM` usando `trust_remote_code=False`. No se mencionan vLLM, llama.cpp, Ollama ni TGI en la información disponible.
- Latencia y throughput estimados: no disponibles para inferencia completa; solo se publican throughputs de kernels individuales (hasta 1.287,4 TF en NVFP4 frente a 391,7 TF en BF16 en Mamba in_proj).

## Comparativa con modelos similares

| Modelo | Parámetros | Tamaño en disco | Contexto | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| Nemotron-Cascade-3-30B-NVFP4-Cassandra | 18.582.744.726 (según metadatos) | 18,602 GB | no disponible | OpenMDW-1.1 | Hugging Face |
| nvidia/Nemotron-Labs-Cascade-3-30B-A3B (BF16) | no disponible | 63,156 GB | no disponible | OpenMDW-1.1 | Hugging Face |
| PTQ FP8 E4M3 8-bit (referencia interna) | no disponible | 32,100 GB | no disponible | no disponible | no disponible |
| PTQ NVFP4 ingenuo g=16 (referencia interna) | no disponible | 17,850 GB | no disponible | no disponible | no disponible |

No se dispone de datos sobre modelos comparables externos de la misma categoría en la información proporcionada.

## Limitaciones y advertencias

- Riesgo de alucinación: no se han publicado evaluaciones específicas de alucinación en la información disponible.
- Sesgos conocidos: no disponibles en la información proporcionada.
- Limitaciones de contexto o idioma: la longitud de contexto no está documentada; los idiomas soportados no están listados, aunque se ha evaluado en portugués de Brasil además de inglés.
- Restricciones de licencia: el modelo se rige por OpenMDW-1.1, heredada del modelo base; es necesario revisar los términos completos en el enlace de licencia antes de uso comercial. Los scripts auxiliares del proyecto original conservan aviso Apache-2.0.
- Caveat de carga importante: debe cargarse siempre con `trust_remote_code=False` usando `transformers >= 5.27` con la clase integrada `NemotronHForCausalLM`; el `modeling_nemotron_h.py` personalizado del proyecto original tiene un bug de reshape (2688 frente a 4096).
- La cuantización reduce el rendimiento en GPQA (35,0% frente a 45,0% en BF16) y en MATH (81,25% frente a 87,5%), por lo que no es recomendable para tareas que requieran máxima precisión en razonamiento científico o matemático avanzado.
- El repositorio tiene 0 descargas y 0 likes en el momento de la consulta, lo que indica que es una publicación reciente sin validación comunitaria extensa.
- El número de parámetros en los metadatos del Hub (18.582.744.726) no coincide con la denominación "30B" del modelo base; no se aclara en la información disponible si se debe a la cuantización o a un recuento parcial.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/JoaoZaokk/Nemotron-Cascade-3-30B-NVFP4-Cassandra
- Modelo base: https://huggingface.co/nvidia/Nemotron-Labs-Cascade-3-30B-A3B
- Licencia OpenMDW-1.1: https://openmdw.ai/license/1-1/
- Loader independiente: `cascade3_nvfp4_loader.py` (incluido en el repositorio del modelo)
- Imagen de resumen de benchmarks: `assets/cascade3_30b_nvfp4_cassandra_swiss.png` (en el repositorio del modelo)
