# Beer-Gut-Boomer/Foreman-0.8B-PF-Pascal-sm61-GGUF

## Resumen

Foreman-0.8B-PF (`PF-FP64Master-DORA-Q8_0`) es una reconstruccion cuantizada en GGUF del modelo Qwen/Qwen3.5-0.8B, publicada por el usuario Beer-Gut-Boomer bajo el paraguas de su proyecto Pascal Factory. No es un modelo entrenado desde cero: el autor parte de los pesos de Qwen3.5-0.8B, aplica un pipeline de ajuste con adaptadores DoRA y cuantizacion calibrada con I-Matrix en FP64, y produce ficheros GGUF optimizados para GPUs NVIDIA Pascal de gama baja (`sm_61`), es decir, GT 1030, GTX 1050 Ti, GTX 1060 y Quadro P2200.

El objetivo declarado es doble: ofrecer un "Shop Foreman" determinista que devuelve JSON estricto en un entorno de 2 a 6 GB de VRAM, y demostrar una cadena de cuantizacion de tres niveles (`Tier-3 · FP64 I-Matrix + LoRA -> Pascal Requant`) que evita formatos problemáticos en Pascal (BF16, F16, IQ*, Q3_K, Q5_K) usando solo Q4_K, Q4_1, Q6_K, Q8_0 y F32 para normas, routers y capas SSM. La arquitectura subyacente es la hibrida DeltaNet de la familia Qwen3.5.

El repositorio es relevante en el nicho de inferencia local sobre hardware antiguo: una cuantizacion Q8_0 de 1,45 GiB cabe en una GT 1030 de 2 GB con precision nativa `__dp4a`, y el autor reporta 27,34 t/s de decodificacion en una die simulada de 3 SMs. La ficha incluye una compilacion parcheada de `ik_llama.cpp` para soportar los tensores fusionados de Qwen3.5.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer hibrido con DeltaNet (familia Qwen3.5), cuantizado en GGUF v3 |
| Parametros totales | No disponible de forma verificada (el recuento del Hub no esta verificado; el nombre del repo indica 0.8B) |
| Parametros activos | no disponible (no se indica que sea MoE) |
| Longitud de contexto | no disponible |
| Tipos de cuantizacion | Q4_K_M y Q8_0, con F32 para normas, routers y capas SSM |
| Idiomas soportados | no disponibles |
| Licencia | Apache 2.0 |
| Formato de pesos | GGUF (Q4_K_M y Q8_0; ficheros de 0,52 GiB a 1,45 GiB) |

## Arquitectura y entrenamiento

El modelo base es Qwen3.5-0.8B, una arquitectura hibrida de tipo DeltaNet que el autor etiqueta como `qwen35`. Sobre esos pesos, Pascal Factory aplica el nivel `Tier-3 · FP64 I-Matrix + LoRA -> Pascal Requant`: calibracion de I-Matrix acumulada en FP64, ajuste con adaptadores LoRA o DoRA en BF16 (rango 32, alfa 64, con normas y capas SSM descongeladas en F32), fusion exacta en FP64 y requantizacion en una sola pasada a formatos compatibles con `sm_61`. El repositorio distingue cuatro ficheros segun el pipeline aplicado: dos de la rama LoRA (base v2 retenida) y dos de la rama DoRA.

No se documentan en la informacion disponible el numero de tokens de entrenamiento, la composicion del dataset ni el uso de RLHF o DPO, porque el ajuste descrito es de adaptadores sobre el modelo base, no un preentrenamiento. La innovacion tecnica principal es de ingenieria de cuantizacion: evitar formatos que degradan o fallan en Pascal y mantener norma, routers, SSM y errores de fusion en precision alta. El autor tambien describe un parche en `ik_llama.cpp` (commit `22b9d27d`) que admite tensores fusionados `blk.%d.ssm_beta_alpha.weight` y `blk.%d.attn_qkv_gate.weight`, necesario para cargar los GGUF de Qwen3.5 convertidos aguas arriba.

## Capacidades

- Generacion de texto conversacional (`conversational`, `text-generation`).
- Salida determinista en JSON estricto orientada a un rol de "Shop Foreman" (supervisor de taller), con modo de razonamiento desactivado por defecto.
- Razonamiento matematico basico segun los benchmarks reportados (GSM8K, 0-shot, T=0.0, modo thinking OFF).
- Respuesta a preguntas de conocimiento y razonamiento tipo ARC-Challenge.
- Soporte de etiquetas think en el modelo base (mencionadas en la documentacion de Qwen3.5); el autor recomienda modo thinking OFF para el presupuesto de razonamiento de este rol.
- Compatibilidad con endpoints del Hub (`endpoints_compatible`) y con la libreria `gguf`.
- Sin evidencia documentada de tool calling, capacidades de agente, vision, audio ni multimodalidad en la informacion disponible.

## Casos de uso

- Generacion de JSON estricto en aplicaciones de taller o gestion de partes de trabajo: el autor lo configura explicitamente como "Deterministic strict-JSON Shop Foreman", de modo que puede servir como extractor de campos estructurados con baja desviacion de formato.
- Extraccion de campos en formularios tecnicos sobre equipos con pocos recursos: una GT 1030 de 2 GB puede alojar Q8_0 (1,45 GiB) y ejecutar la tarea sin servidor dedicado.
- Cuantizacion y despliegue en entornos de homelab con GPU Pascal antiguas: el repositorio ofrece cuatro ficheros con distinta huella (0,52 a 1,45 GiB), aptos para 1050 Ti, 1060 y P2200.
- Asistente de paced knowledge en redes locales aisladas: el modelo cabe en disco y en memoria de GPUs de 2-4 GB, sin dependencia de API externa.
- Pruebas de razonamiento aritmetico basico en pipelines de evaluacion: sirve como referencia para comparar cuantizaciones (Q4_K_M frente a Q8_0) a igualdad de prompt y temperatura.
- Benchmarking de cuantizacion Pascal: el autor publica la comparativa de `llama.cpp` frente a `ik_llama.cpp` con `pp512`/`tg128`, util para validar entornos antes de desplegar modelos similares.
- Formacion y desarrollo: usar el repo como ejemplo reproducible de un pipeline Tier-3 con I-Matrix FP64 y fusion de DoRA, aplicable a otros modelos de la misma familia.

## Benchmarks y rendimiento

Datos declarados por el autor (tarea `text-generation`, modelo evaluado: Foreman-0.8B-PF en Q8_0, split test, N=200, 0-shot, T=0.0,Thinking OFF). Las metricas figuran como no verificadas.

| Conjunto / metrica | Resultado | Intervalo de confianza 95% |
|---|---|---|
| GSM8K (exact match) | 54,5 % (109/200) | [47,6 %, 61,2 %] |
| ARC-Challenge (accuracy) | 61,0 % (122/200) | [54,1 %, 67,5 %] |
| Total N=400 (GSM8K + ARC-C) | 57,8 % (231/400) | no disponible |

Rendimiento del motor en GPU Pascal, reportado por el autor:

| Motor | pp512 (t/s) | tg128 (t/s) | GSM8K | ARC-C | Total N=400 |
|---|---:|---|---|---|---:|
| `llama.cpp-upstream` (`-fa on`) | 7.999,84 | 135,90 | 109/200 (54,5 %) | 122/200 (61,0 %) | 231/400 (57,8 %) |
| `ik_llama.cpp` (`22b9d27d`, `qwen35` fusionado) | 5.600,48 | 160,96 | 104/200 (52,0 %) | 121/200 (60,5 %) | 225/400 (56,2 %) |

El parche de `ik_llama.cpp` mejora la decodificacion un 18,4 % (135,90 a 160,96 t/s), con un descenso de 5,8 puntos en `pp512`.

Escalado con menos SMs en Pascal (simulado, `PF_EMU_SMS`):

| Die simulada | SMs | pp512 (t/s) | tg128 (t/s) |
|---|---:|---:|---:|
| Quadro P6000, 24 GB | 30 | 7.994,46 | 125,76 |
| GTX 1050 Ti, 4 GB | 6 | 2.210,24 | 51,55 |
| GT 1030, 2 GB | 3 | 1.143,89 | 27,34 |

## Requisitos de hardware

- VRAM minima: en torno a 2 GB para Q8_0 (1,45 GiB de pesos) y en torno a 1,5-2 GB para Q4_K_M (1,25 GiB); los ficheros LoRA base de 0,52 GiB y 0,76 GiB reducen aun mas el requisito.
- GPU objetivo declarada por el autor: GT 1030, GTX 1050 Ti, GTX 1060 y Quadro P2200, todas `sm_61`.
- Cabe en GPU consumer antiguas (Pascal, 2-6 GB) y, dado el tamano de los ficheros, tambien en equipos con GPU recientes de gama baja, aunque el autor no lo documenta.
- Opciones de despliegue: `llama.cpp` con `-fa on` y `ik_llama.cpp` parcheado (commit `22b9d27d` en adelante) para tensores fusionados `qwen35`. El autor indica que Q8_0 es la cuantizacion primaria recomendada para modelos < 2B.
- Requisitos de software: driver NVIDIA 580 LTS y stack CUDA 12.6-12.9 (no 13.0).
- Latencia y throughput: 135,90 t/s de generacion (tg128) y 7.999,84 t/s de prefill (pp512) con `llama.cpp` en Pascal de 30 SMs; 27,34 t/s de generacion en una die simulada de 3 SMs.
- No se indica requerimiento de RAM de sistema, ni de CPU, ni de VRAM para contextos largos.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Licencia | Notas |
|---|---:|---|---|---|
| Foreman-0.8B-PF (este) | 0.8B (nombre del repo; recuento no verificado) | no disponible | Apache 2.0 | Q4_K_M/Q8_0 en GGUF con pipeline FP64 I-Matrix + DoRA, orientado a `sm_61` |
| Qwen/Qwen3.5-0.8B | 0.8B | no disponible | no disponible | Modelo base del que derivan estos pesos; arquitectura hibrida DeltaNet |
| Llama-3.2-1B | 1.2B (tamano comercial) | 128k | Llama 3.2 Community License | Original de Meta, sin pipeline especifico para Pascal |
| Gemma 3 1B | ~1B | 32k | Gemma Terms of Use | modelo pequeño multilingue de Google |

La comparativa con Qwen3.5-0.8B no permite confrontar rendimiento porque no se aportan resultados del modelo base en la informacion disponible. Las referencias a Llama-3.2-1B y Gemma 3 1B son de caracter general, sin metricas de este repositorio para comparar.

## Limitaciones y advertencias

- Los benchmarks declarados en la model-index figuran como `verified: false`: son resultados del autor, con N=200 por conjunto y modos 0-shot a T=0.0, no validaciones independientes.
- No se documentan idiomas soportados; no consta comportamiento multilingue verificado.
- No se documenta la longitud de contexto del modelo ni su calidad en contextos largos.
- El fichero Q8_0 pesa 1,45 GiB y cabe en 2 GB de VRAM solo con margen reducido; el autor no cuantiza el impacto de la memoria KV cache con contexto largo.
- El parche de `ik_llama.cpp` (commit `22b9d27d`) es necesario para cargar los tensores fusionados `blk.%d.ssm_beta_alpha.weight` y `blk.%d.attn_qkv_gate.weight`; versiones anteriores fallan al cargar estos GGUF.
- Requiere CUDA < 13.0 y driver NVIDIA 580 LTS; no se garantiza funcionamiento en CUDA 13.x.
- El rendimiento en calidad puede variar entre ficheros: el autor publica distinto pipeline (LoRA base vs DoRA) para los cuatro ficheros y no detalla benchmarks por fichero.
- La cuantizacion afecta a razonamiento aritmetico y a tareas de conocimiento; el GSM8K de Q8_0 (54,5 %) no implica rendimiento equivalente en el modelo base sin cuantizar.
- La licencia Apache 2.0 del repo no invalida los terminos del modelo base Qwen3.5-0.8B; conviene revisar la licencia de Qwen al desplegar comercialmente.
- No se documenta soporte de tool calling, agentes, vision ni audio; no debe asumirse.
- Riesgo de alucinacion propio de modelos < 2B; el autor propone uso como "strict-JSON Shop Foreman", un dominio acotado, y no como asistente general.

## Enlaces

- Hugging Face: https://huggingface.co/Beer-Gut-Boomer/Foreman-0.8B-PF-Pascal-sm61-GGUF
- Modelo base: https://huggingface.co/Qwen/Qwen3.5-0.8B
- Guia de arquitectura Pascal `sm_61`: https://beer-gut-boomer-pascal-sm61-architecture-guide.static.hf.space/index.html
- Pipeline FP64: https://beer-gut-boomer-pascal-sm61-architecture-guide.static.hf.space/training.html
- Coleccion Tier Starter HomeLab (2-6 GB): https://huggingface.co/collections/Beer-Gut-Boomer/pascal-factory-starter-homelab-tier-26-gb-6b28a1ba8bb41edf8ce0929f
- Coleccion completa `sm_61` Suite: https://huggingface.co/collections/Beer-Gut-Boomer/pascal-factory-by-beer-gut-boomer-complete-sm-61-suite-6b201cb3437f5c528d392120
- Repositorio Pascal Factory: https://github.com/Hypo30285
