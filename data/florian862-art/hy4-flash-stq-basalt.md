# florian862-art/Hy4-flash-STQ-Basalt

## Resumen

Hy4-flash-STQ-Basalt es una cuantizacion experimental en formato STQ (`PAIR1` v8) del modelo multimodal tencent/Hy4-flash, publicada por el usuario florian862-art. Se trata de un empaquetado de tipo MoE con arquitectura de 4 streams (mHC) que comprime los 41 x 512 expertos enrutados a 4.000 bits por peso (bpw) mediante codificacion trellis estructurada sobre tiles rotados con Hadamard y compensacion de error sensible a activaciones. El resultado es un archivo `.basalt` de 138,59 GiB (69,55 GiB de expertos STQ mas un tronco denso en Q8_0/BF16 y un stream Engram F8_E4M3_RAW de 59,01 GiB).

El pack esta disenado para ejecutarse sobre el runtime Basalt en estaciones de trabajo con GPU NVIDIA y PC, con kernels de decodificacion CUDA y AVX2 optimizados a mano. Su relevancia radica en que demuestra que la cuantizacion estructurada tipo trellis puede reducir el tamano de un MoE de gran escala manteniendo una calidad cercana a BF16 (KLD-100 de 0,1741 y Top-1 del 87,05% frente a BF16) y sin penalizar la velocidad de decodificacion, que esta limitada por ancho de banda de memoria en inferencia MoE local.

No obstante, el propio autor advierte de que el pack es experimental y no existe todavia un PR publico en el motor upstream de Basalt que soporte `hy4flash` STQ `PAIR1` v8, por lo que no puede probarse ni desplegarse en produccion en el momento de publicacion de esta ficha.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | MoE (Mixture of Experts) con arquitectura de 4 streams mHC; 41 x 512 expertos enrutados |
| Parametros totales | no disponible |
| Parametros activos | no disponible |
| Longitud de contexto | no disponible (se menciona prueba NIAH superada con 26K) |
| Tipos de cuantizacion | STQ `PAIR1` v8 a 4.000 bpw en expertos; tronco denso en Q8_0/BF16; Engram en F8_E4M3_RAW |
| Idiomas soportados | en, zh, de, multilingue |
| Licencia | tencent-hy-license (Tencent Hy License v1.0) |
| Formato de pesos | `.basalt` (pack STQ-Trellis para motor Basalt) |

## Arquitectura y entrenamiento

El modelo base tencent/Hy4-flash emplea una arquitectura MoE con 41 capas y 512 expertos enrutados por capa, organizada en 4 streams mHC (multi-head/stream architecture). Esta cuantizacion STQ `PAIR1` v8 actua exclusivamente sobre los expertos enrutados, comprimiendolos desde pesos BF16 originales mediante un pipeline Hessian-calibrado con compensacion de error de activacion de extremo a extremo. La codificacion trellis estructurada sobre tiles de pesos rotados con Hadamard permite alcanzar 4.000 bpw preservando la sensibilidad de la arquitectura mHC de 4 streams.

El pack mantiene un tronco denso en Q8_0/BF16 al 100% y un stream Engram en F8_E4M3_RAW de 59,01 GiB que se transmite desde NVMe con `--engram-io direct` sin consumo adicional de RAM ni VRAM. El autor no proporciona datos sobre el numero de tokens de entrenamiento, composicion del dataset ni si hubo RLHF/DPO en el modelo base. Como innovacion tecnica destacable, el pack integra decodificacion especulativa DFly2, kernels AVX2 de decodificacion ancha y enrutamiento por niveles de VRAM.

## Capacidades

- Generacion de texto multimodal (pipeline image-text-to-text): acepta imagenes y texto como entrada.
- Razonamiento y generacion de texto en contexto largo (prueba NIAH superada con 26K tokens, sin bucles).
- Capacidades multilingues: ingles, chino, aleman y otros idiomas.
- Soporte de modo vision (`--vision`) en el runtime Basalt.
- Inferencia MoE con decodificacion especulativa DFly2.
- Ejecucion multi-GPU con `--gpu-mode split` y `--gpu-mode peer`.
- Soporte de KV cache en FP8 (`--kv fp8`).
- No se documenta soporte explicito de tool calling, function calling ni agentes multi-paso en la informacion disponible.

## Casos de uso

- Evaluacion de tecnicas de cuantizacion trellis en MoE: el pack sirve como referencia experimental para investigadores que quieran medir la degradacion de calidad (KLD-100, Top-1, PPL) de STQ `PAIR1` frente a BF16 en un MoE de 41 x 512 expertos.
- Investigacion en inferencia local de MoE de gran escala: permite estudiar el equilibrio entre ancho de banda de memoria, colocacion en VRAM y decodificacion especulativa en configuraciones de 2 x 16 GB.
- Desarrollo de kernels CUDA y AVX2: los PR asociados al motor Basalt (#1793, #1887, #2215, #2422) documentan optimizaciones de decodificacion que pueden reutilizarse en otros modelos MoE.
- Pruebas de streaming de pesos desde NVMe: el stream Engram F8_E4M3_RAW con `--engram-io direct` es un caso de estudio para cargar componentes de modelo sin consumir RAM ni VRAM adicional.
- Benchmarking de decodificacion especulativa DFly2: el pack reporta throughput medido (102,5 tok/s en struct, 58,4/61,9 tok/s en conv/prose) que puede compararse con otras estrategias de aceleracion.
- Validacion de calidad multimodal: la prueba `--vision` con NIAH a 26K permite verificar que la cuantizacion no degrada la atencion sobre contexto largo en tareas imagen-texto.

## Benchmarks y rendimiento

Datos medidos por el autor en 2 x RTX 5070 Ti 16 GB, Linux, `--gpu-mode split --kv fp8`, DFly2 activado:

| Metrica | Valor |
|---|---|
| BF16 KLD-100 (mediana) | 0,1741 (0,0241) |
| BF16 Top-1 | 87,05% |
| WikiText-2 PPL | 19,66 (BF16: 18,42) |
| Prefill pp8192 | 1.265,5 tok/s |
| Decode struct | 102,5 tok/s |
| Decode conv / prose | 58,4 / 61,9 tok/s |
| NIAH 26K | PASS (0 loops) |
| Tamano de archivo | 138,59 GiB (expertos: 69,55 GiB) |
| bpw medio | 4,000 |

No se han publicado resultados de benchmarks estandar (MMLU, HumanEval, GSM8K) en la informacion disponible.

## Requisitos de hardware

- VRAM estimada: el pack ocupa 138,59 GiB en disco; los expertos STQ (69,55 GiB) se colocan parcialmente en VRAM (5.945 slots de experto caben en 2 x 16 GB) y la arena de expertos activos (71,2 GiB) permanece residente en RAM de 128 GB con 0% de spill a disco.
- GPU recomendadas: el autor reporta funcionamiento en 2 x RTX 5070 Ti 16 GB; no se documentan pruebas en A100, H100 ni otras GPU.
- Cabe en consumer GPU: si, en configuracion multi-GPU de 2 x 16 GB con 128 GB de RAM.
- Opciones de despliegue: motor Basalt (runtime STQ-Trellis) con soporte CUDA y AVX2; no se menciona vLLM, llama.cpp, Ollama ni TGI.
- Latencia y throughput: 1.265,5 tok/s de prefill (pp8192); 102,5 tok/s en struct, 58,4 tok/s en conversacion y 61,9 tok/s en prosa con DFly2.
- Estado: experimental, sin PR publico en el motor upstream; no descargar para produccion.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Cuantizacion | Licencia | Estado |
|---|---|---|---|---|---|
| Hy4-flash-STQ-Basalt (este) | no disponible (MoE 41x512) | no disponible (NIAH 26K) | STQ PAIR1 4.000 bpw | Tencent Hy v1.0 | Experimental, sin PR publico |
| Hy4-flash-Hybrid-Q4_K-Q3_K-Basalt | no disponible | no disponible | Q4_K/Q3_K | Tencent Hy v1.0 | Disponible para ejecutar hoy |
| Hy4-flash-Hybrid-Q6_K-NVFP4-Basalt | no disponible | no disponible | Q6_K/NVFP4 | Tencent Hy v1.0 | Disponible para ejecutar hoy |
| tencent/Hy4-flash (base) | no disponible | no disponible | BF16 | Tencent Hy v1.0 | Modelo base oficial |

## Limitaciones y advertencias

- Estado experimental: no existe PR publico en el motor upstream de Basalt que soporte `hy4flash` STQ `PAIR1` v8; el pack no puede probarse ni desplegarse en produccion actualmente.
- El autor recomienda explicitamente no descargarlo para produccion ni pruebas generales hasta que se publique el PR upstream.
- Licencia Tencent Hy v1.0: es necesario revisar las restricciones de uso comercial del modelo base antes de cualquier despliegue.
- Riesgo de alucinacion inherente a modelos de lenguaje; no se documentan evaluaciones especificas de factualidad.
- No se dispone de datos sobre sesgos conocidos, numero de tokens de entrenamiento ni composicion del dataset.
- La longitud de contexto oficial no esta documentada; solo se reporta una prueba NIAH superada con 26K tokens.
- El rendimiento medido corresponde a una configuracion concreta (2 x RTX 5070 Ti 16 GB, `--gpu-mode split --kv fp8`, DFly2); en otros hardware los resultados pueden variar.
- El despliegue requiere 128 GB de RAM y 2 x 16 GB de VRAM como minimo documentado, ademas de un NVMe para el stream Engram.

## Enlaces

- Hugging Face: https://huggingface.co/florian862-art/Hy4-flash-STQ-Basalt
- Modelo base: https://huggingface.co/tencent/Hy4-flash
- Licencia: https://huggingface.co/tencent/Hy4-flash/blob/main/LICENSE
- Repositorio Basalt: https://github.com/jesdga95/basalt
- PR #1793: https://github.com/jesdga95/basalt/pull/1793
- PR #1887: https://github.com/jesdga95/basalt/pull/1887
- PR #2215: https://github.com/jesdga95/basalt/pull/2215
- PR #2422: https://github.com/jesdga95/basalt/pull/2422
- PRs del autor: https://github.com/jesdga95/basalt/pulls?q=is%3Apr+is%3Amerged+author%3Aflorian862-art
- Alternativa ejecutable: https://huggingface.co/florian862-art/Hy4-flash-Hybrid-Q4_K-Q3_K-Basalt
- Alternativa ejecutable: https://huggingface.co/florian862-art/Hy4-flash-Hybrid-Q6_K-NVFP4-Basalt
- Perfil del autor: https://huggingface.co/florian862-art
- Ko-fi: https://ko-fi.com/florian862art
