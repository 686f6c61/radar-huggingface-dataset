# gsgun/Muse-Glimmer-1.5-30B-DERISKED-QAD8-BF16STE3-Basalt

## Resumen

Muse-Glimmer-1.5-30B-DERISKED-QAD8-BF16STE3-Basalt es un pack cuantizado del modelo Muse-Glimmer-1.5-30B-DERISKED, desarrollado por Blackfrost-Research y re-codificado por gsgun en el formato Basalt. El pack combina pesos NVFP4 derivados de un proceso de destilacion consciente de cuantizacion (QAD8) con maestros BF16 retenidos, redondeo mediante straight-through estimator (STE) y una cache KV en FP8. No es un modelo nuevo en sentido estricto, sino un artefacto de despliegue optimizado para servidores con GPU Blackwell de NVIDIA.

El modelo subyacente tiene 30.000 millones de parametros, 52 capas, dimension 6656 y una ventana de contexto de 1.048.576 tokens en el pack (393.216 servidos). Su proposito es ejecutar inferencia de texto y vision en una unica GPU RTX PRO 6000 Blackwell de 96 GB (sm_120), con decodificacion especulativa DFlash y un motor Basalt parcheado que no es compatible con la version stock v0.11.0.

Su relevancia actual radica en la combinacion de cuantizacion NVFP4 de baja perdida (KLD 0.01916 frente a 0.01897 de la referencia STE) con optimizaciones de motor que elevan el prefill a 15.391 tokens/s y la generacion en C1 a 210,9 tokens/s. Es un ejemplo de despliegue de gran modelo en hardware profesional Blackwell con Windows 11/WSL2.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer denso (52 capas, dim 6656, 32 cabezas Q + 2 KV, head dim 128, FFN 19968) |
| Parametros totales | 30B (segun nombre del modelo) |
| Parametros activos | no disponible (no es MoE) |
| Longitud de contexto | 1.048.576 tokens en el pack; 393.216 servidos |
| Tipos de cuantizacion | NVFP4 QAD8-BF16STE3 (pesos), KV en FP8 |
| Idiomas soportados | Ingles (en) |
| Licencia | Apache-2.0 |
| Formato de pesos | `.basalt` (48.032.423.764 bytes), libreria `basalt` |

## Arquitectura y entrenamiento

El modelo base es un transformer denso de 30B con 52 capas, 32 cabezas de atencion de consulta y 2 cabezas KV (GQA), dimension de cabeza 128 y dimension intermedia de FFN de 19968. Sobre esta arquitectura, el pack aplica una re-codificacion QAD8-BF16STE3: los pesos se almacenan como caches NVFP4 obtenidas mediante destilacion consciente de cuantizacion, manteniendo maestros BF16 dentro del pack para preservar fidelidad. El redondeo E2M1 usa STE bit-exacto (desempates con `>` estricto y escalado de exponente por division entre 2), lo que segun el autor reduce el KLD a 1/6,5 respecto al kernel anterior con empate-a-par y reciproco. La cache KV se sirve en FP8 con un pool elastico de 2.621.440 tokens.

La decodificacion especulativa usa borrador DFlash de 5x16 cabezas con ventana `--spec 16` y un taper consciente del batch (P0): 1-2 slots mantienen ventana completa de 16, 3-7 la limitan a 6 y >=8 ejecutan una fila por slot. El motor Basalt fork `basalt-src-qad8` incorpora ademas un kernel fusionado SwiGLU+NVFP4 (P1) para el MLP de prompt, bitwise identico al camino de dos kernels. No se proporciona informacion sobre el dataset de entrenamiento original, numero de tokens, composicion del corpus ni si hubo RLHF o DPO; esos datos corresponden al modelo base Blackfrost-Research/Muse-Glimmer-1.5-30B-DERISKED y no aparecen en la informacion disponible.

## Capacidades

- Generacion de texto en ingles.
- Capacidades de vision (etiqueta `vision` en el pack).
- Decodificacion especulativa con borrador DFlash (`--spec 16`).
- Inferencia con contexto largo de hasta 393.216 tokens servidos.
- Servible en una sola GPU Blackwell de 96 GB con cache KV FP8.
- Soporte de tool calling / function calling: no disponible en la informacion.
- Soporte de agentes y razonamiento multi-paso: no disponible en la informacion.
- Capacidad multilingue: limitada al ingles.
- Modo thinking u otras capacidades especiales: no disponible en la informacion.

## Casos de uso

- Atencion al cliente automatizada: el modelo puede gestionar conversaciones multi-turno con documentos extensos de hasta 393.216 tokens servidos, lo que permite incluir manuales o historiales completos en un unico prompt sin recuperacion externa.
- Analisis de documentos largos: informes tecnicos, contratos o expedientes de decenas de miles de tokens caben en contexto; el prefill a ~15.000 tokens/s reduce el tiempo de procesamiento de prompts grandes.
- Procesamiento de imagenes con descripcion o QA visual: al declarar la etiqueta `vision`, es adecuado para tareas de lectura de capturas, diagramas o imagenes acompanadas de texto en ingles.
- Servicio de generacion en produccion con baja latencia individual: con 210,9 tokens/s en C1 y 197,5-205,8 en regimen base, resulta util para aplicaciones interactivas de un solo usuario por GPU.
- Batch moderado en una sola GPU: en C12 alcanza 580-646 tokens/s agregados, suficiente para colas de trabajos moderadas con un unico servidor Blackwell.
- Evaluacion de cuantizacion en investigacion: el pack y los JSON de bench publicados en el repositorio LLMRecipes permiten reproducir la comparativa KLD/rendimiento frente a la referencia STE y validar NVFP4 en sm_120.
- Prototipado de decodificacion especulativa: la configuracion DFlash con taper de batch (P0) sirve como referencia para probar esquemas de drafting adaptativo en produccion.

## Benchmarks y rendimiento

Quality gate (harness de 4136 prompts, frente a referencia STE fp16):

| Brazo | KLD | Top-1 match |
|---|---|---|
| Referencia STE (pre-pack) | 0,01897 | 0,935 |
| Este pack | 0,01916 | 0,9265 |

Rendimiento medido en RTX PRO 6000 Blackwell, greedy, `legbench.py`:

| Brazo del motor (commit) | Prefill 4k tok/s | C1 tok/s | C12 med / agg tok/s | Precision del borrador |
|---|---|---|---|---|
| Baseline `e3f5ce4` | 14.468 | 197,5 | 49,7 / 501,4 | 0,147 |
| + P0 spec-taper OFF `e8ad414` | 14.689 | 197,1 | 55,5 / 545,8 | 0,158 |
| + P0 spec-taper ON `e8ad414` | 14.778 | 210,9 | 56,6 / 580,3 | 0,135 |
| + P1 fused SwiGLU+FP4 `ae680fc` | 15.391 / 15.011 (2 legs) | 205,8 / 192,9 | 40,7 / 427,8 y 64,0 / 645,9 | 0,127 / 0,131 |

Notas del autor: P0 aporta +6,8% en C1 frente a baseline; P1 aporta +6,4% en prefill; las variaciones de C12 por debajo de ~15% por slot se consideran ruido del motor. No hay resultados de MMLU, HumanEval, GSM8K ni otros benchmarks estandar en la informacion disponible.

## Requisitos de hardware

- VRAM estimada: no disponible en cifras explicitas; el pack pesa 48,03 GB y se sirve con cache KV FP8 (pool de 2.621.440 tokens) en una GPU de 96 GB.
- GPU recomendada por el autor: NVIDIA RTX PRO 6000 Blackwell, 96 GB, arquitectura sm_120.
- Compatibilidad con GPU consumer: no disponible; el pack requiere sm_120 y la version stock v0.11.0 del motor Basalt no puede cargarlo.
- Entorno de despliegue: Windows 11 / WSL2 con el binario Basalt fork `basalt-src-qad8` (commits `e8ad414` y `ae680fc`); script `./start.sh` en el repositorio LLMRecipes.
- Otras opciones de despliegue (vLLM, llama.cpp, Ollama, TGI): no disponibles; el formato `.basalt` no es compatible con esos runtimes segun la informacion proporcionada.
- Latencia y throughput: prefill 4k de 14.468 a 15.391 tokens/s; C1 de 192,9 a 210,9 tokens/s; C12 agregado de 501,4 a 645,9 tokens/s segun configuracion.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Licencia | Disponibilidad | Notas |
|---|---|---|---|---|---|
| Muse-Glimmer-1.5-30B-DERISKED-QAD8-BF16STE3-Basalt | 30B | 1.048.576 pack / 393.216 servido | Apache-2.0 | Hugging Face, formato `.basalt` | Requiere motor Basalt fork y sm_120 |
| Blackfrost-Research/Muse-Glimmer-1.5-30B-DERISKED (base) | 30B | no disponible | Apache-2.0 | Hugging Face (referenciado como base_model) | Modelo base sin re-codificacion QAD8 |
| Alternativas de la misma categoria | no disponible | no disponible | no disponible | no disponible | No se aportan en la informacion |

## Limitaciones y advertencias

- Sesgos conocidos: no disponibles en la informacion; el modelo base puede arrastrar sesgos de su corpus, pero no se documentan.
- Riesgo de alucinacion: no evaluado; los datos publicados son de calidad numerica (KLD, top-1), no de fidelidad factual.
- Idioma: solo ingles (`en`); no se declara soporte multilingue.
- Licencia: Apache-2.0, permite uso comercial con atribucion y cumplimiento de sus terminos; los pesos incluyen maestros BF16 segun el autor.
- Dependencia fuerte de hardware y motor: requiere GPU Blackwell sm_120 y el fork `basalt-src-qad8`; la version stock v0.11.0 no carga el pack.
- Portabilidad limitada: el formato `.basalt` no es compatible con vLLM, llama.cpp, Ollama ni TGI.
- Entorno probado: Windows 11 / WSL2, no Linux nativo ni otros sistemas segun la informacion disponible.
- Adopcion muy temprana: el repositorio registra 0 descargas y 0 likes a fecha de creacion, sin validacion externa de la comunidad.
- Variabilidad en C12: el propio autor advierte que diferencias por slot inferiores al 15% son ruido del motor, por lo que no deben interpretarse como mejoras reales.
- Contexto servido menor que el contexto del pack (393.216 frente a 1.048.576), lo que limita el uso efectivo de la ventana maxima.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/gsgun/Muse-Glimmer-1.5-30B-DERISKED-QAD8-BF16STE3-Basalt
- Repositorio LLMRecipes (bench JSONs, quality gate, amax profile): https://github.com/gsgun/LLMRecipes/tree/main/muse-glimmer-1.5-qad8-bf16ste3-rtx-pro-6000
- Notas de construccion del fork: https://github.com/gsgun/LLMRecipes/blob/main/muse-glimmer-1.5-qad8-bf16ste3-rtx-pro-6000/AGENT-BUILD-NOTES.md
- Modelo base: Blackfrost-Research/Muse-Glimmer-1.5-30B-DERISKED
