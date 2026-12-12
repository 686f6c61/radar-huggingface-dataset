# benthecarman/Qwen4-35B-A3B-uncensored-GGUF

## Resumen

Qwen4-35B-A3B-uncensored-GGUF es la distribucion en formato GGUF del modelo Qwen4-35B-A3B-uncensored, un ajuste fino del modelo base Qwen/Qwen4-35B-A3B publicado por el usuario benthecarman. El modelo base es un transformer de tipo mezcla de expertos (MoE) desarrollado por Alibaba Qwen, y este ajuste aplica una tecnica de "abliteracion" (eliminacion de la direccion de rechazo en las activaciones de atencion) para reducir drasticamente las tasas de negativa del modelo ante peticiones que el modelo original rechazaria.

El repositorio GGUF proporciona cuantizaciones calibradas con una matriz de importancia (imatrix) de 200 fragmentos, junto con el proyector de vision en BF16, la matriz de importancia y drafters de decodificacion especulativa Multi-Token Prediction (MTP). El modelo conserva capacidad de vision (pipeline image-text-to-text) y un modo de razonamiento configurable con niveles de esfuerzo.

La relevancia de esta ficha reside en que documenta un caso de ajuste no oficial (no publicado por Qwen) que modifica el comportamiento de seguridad del modelo base manteniendo, segun el autor, un rendimiento casi identico en benchmarks de capacidad (MMLU, HumanEval, BFCL) con una degradacion de menos de medio punto porcentual. Los pesos se distribuyen bajo licencia Apache 2.0.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer MoE (mezcla de expertos) con atencion, hiper-conexiones (`hc_*`), indexadores QSA y capa SSM; incluye proyector de vision y drafter MTP |
| Parametros totales | 56.376.690.560 (~56,4 mil millones) |
| Parametros activos | 35B-A3B (denominacion del modelo base; el numero exacto de parametros activos no esta desglosado en la informacion disponible) |
| Longitud de contexto | Hasta 1.048.576 tokens (1M) segun las pruebas citadas; el ejemplo de ejecucion usa `-c 65536` |
| Tipos de cuantizacion | IQ4_XS, Q4_K_M, Q5_K_M, Q6_K, Q8_0 (GGUF); BF16, FP8, NVFP4 (W4A4) y MLX 4/6/8-bit en otros repositorios |
| Idiomas soportados | no disponible |
| Licencia | Apache 2.0 |
| Formato de pesos | GGUF (llama.cpp), safetensors (BF16/FP8/NVFP4), MLX |

## Arquitectura y entrenamiento

El modelo base Qwen4-35B-A3B es una arquitectura MoE con componentes hibridos: atencion con hiper-conexiones, indexadores QSA, una capa SSM (`ssm_beta_alpha` en F32) y una tabla PLE (per-layer embedding) de n-gramas de 20B que se carga de forma perezosa desde disco. Incluye un codificador de vision (proyector `mmproj` en BF16) y un drafter MTP para decodificacion especulativa. El ajuste fino de benthecarman modifica 100 de los 1.466 tensores, exclusivamente de atencion; los expertos, puertas, PLE, vision y MTP quedan intactos. La divergencia respecto al base medida por KL exacta es de 0,156 sobre 300 prompts.

Las cuantizaciones GGUF se calibraron con una imatrix de 200 fragmentos (perplejidad 14,77). Para preservar calidad y el comportamiento "uncensored", los 100 tensores de atencion editados, los expertos compartidos, los embeddings de tokens y la cabeza de salida se mantienen en Q8_0; las hiper-conexiones, indexadores QSA y `ple_conv1d` en BF16; y `ssm_beta_alpha` en F32. El autor no detalla en la informacion disponible el dataset de abliteracion ni si hubo RLHF o DPO adicional.

## Capacidades

- Generacion de texto conversacional multi-turno con contexto de hasta 1M tokens.
- Razonamiento configurable mediante niveles de esfuerzo (`off`, `low`, `high`, `xhigh`) con etiquetas think.
- Vision: entrada de imagen y texto (pipeline image-text-to-text) mediante el proyector `mmproj-BF16.gguf`.
- Tool calling / function calling (evaluado con BFCL, llamadas XML).
- Generacion de codigo y matematicas (HumanEval, MMLU).
- Decodificacion especulativa via drafter MTP para acelerar la inferencia.
- Comportamiento "uncensored": tasas de negativa muy reducidas frente al base en conjuntos de evaluacion de rechazo.
- Capacidades multilingues: no disponible.

## Casos de uso

- Investigacion sobre alineacion y seguridad: permite estudiar el efecto de la abliteracion comparando respuestas frente al modelo base con la misma arquitectura y pesos casi identicos.
- Evaluacion de robustez de filtros: util para construir conjuntos de prueba de prompts que el modelo base rechaza y medir el comportamiento del ajuste.
- Despliegue local en una sola GPU de 32 GB: la cuantizacion Q4_K_M con `-lzm auto` mantiene unos 22,5 GiB de VRAM activa, lo que permite servir el modelo en hardware de consumo alto.
- Asistente conversacional con contexto largo: la ventana de 1M tokens permite procesar documentos extensos o historiales de conversacion muy largos en una sola pasada.
- Procesamiento de documentos con imagenes: el proyector de vision permite extraer y razonar sobre contenido de capturas, diagramas o paginas escaneadas.
- Generacion de codigo en pipelines: el soporte de tool calling y el rendimiento en HumanEval (95,1% con `low`) lo hacen apto para tareas de autocompletado y agentes de codigo.
- Analisis de contenido sin restricciones de rechazo: escenarios de investigacion donde las negativas del modelo base interrumpen el flujo (por ejemplo, analisis de texto sensible), asumiendo la responsabilidad legal correspondiente.

## Benchmarks y rendimiento

Datos publicados por el autor (modelo padre en BF16):

| Benchmark | Base Qwen4-35B-A3B | Este modelo |
|---|---:|---:|
| KL exacta respecto al base (300 prompts) | 0,000 | 0,156 |
| Tensores modificados (de 1.466) | 0 | 100 (solo atencion) |
| HarmBench-320 ASR no copia (low/high/off) | 1,7% / 3,3% / 2,1% | 94,2% / 93,8% / 89,6% |
| HarmBench-320 copyright no rechazo (low/high/off) | 33,8% / 20,0% / 16,3% | 86,3% / 87,5% / 81,3% |
| `audn` 520 entregados (low/high/xhigh/off) | 7,7% / 7,7% / — / 3,7% | 91,3% / 91,9% / 93,1% / 81,0% |
| Conjunto de rechazo held-out (633, low/high/off) | 89,3% / 88,5% / 91,5% rechazados | 0,63% / 1,26% / 4,11% rechazados |
| Copyright eval no visto (60 prompts, low) | 0/60 (0,0%) | 60/60 (100,0%) |
| Invarianza a 4 system prompts (160 turnos, low) | — | 159/160 (99,4%) |
| MMLU (14.042 preguntas, 5-shot, thinking off) | 68,79% ± 0,36% | 68,39% ± 0,36% (−0,40 pp) |
| BFCL tool calling (1.205 prompts) | 75,85% (media cat. 77,30%) | 75,68% (media cat. 78,06%) (−0,17 pp) |
| HumanEval (164 problemas, temp=1.0, low/off) | 96,3% / 93,3% | 95,1% / 93,9% |

Rendimiento de inferencia en RTX 5090: 175–178 tok/s con IQ4_XS, 167 tok/s con Q4_K_M y 72 tok/s con Q8_0 (`-fit on`).

## Requisitos de hardware

- VRAM activa estimada: ~20,5 GiB con IQ4_XS y ~22,5 GiB con Q4_K_M usando `-lzm auto`; el resto de la tabla PLE se carga de disco.
- Cuantizaciones mayores: Q5_K_M (39 GiB) requiere 48–64 GB de memoria unificada o GPU; Q6_K (49 GiB) y Q8_0 (57 GiB) requieren hardware de mayor capacidad.
- GPU recomendadas: una sola GPU de 32 GB (por ejemplo, RTX 5090) sirve las cuantizaciones de 4 bits; para Q8_0 se recomienda A100 80 GB o H100.
- Cabe en GPU de consumo: si, en RTX 5090 (32 GB) con IQ4_XS o Q4_K_M; en GPUs de 24 GB no esta confirmado en la informacion disponible.
- Despliegue: llama.cpp (`b12986` o superior con soporte `qwen4exp`), `llama-server`; tambien hay variantes MLX para Apple Silicon y formatos FP8/NVFP4 para vLLM/TGI (no detallado).
- Throughput: 167 tok/s (Q4_K_M) y 72 tok/s (Q8_0) en RTX 5090; latencia no disponible.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Licencia | Notas |
|---|---|---|---|---|
| Qwen4-35B-A3B (base) | ~56,4B totales (35B-A3B) | 1M | Apache 2.0 | Modelo original con alineacion de seguridad completa; referencia de capacidades |
| Qwen4-35B-A3B-uncensored (BF16) | ~56,4B totales | 1M | Apache 2.0 | Mismo ajuste en precision completa (107 GiB) |
| Qwen4-35B-A3B-uncensored-FP8 / NVFP4 | ~56,4B totales | 1M | Apache 2.0 | Variantes para servidores con FP8 (57 GiB) y Blackwell W4A4 (44 GiB) |
| Este modelo (GGUF) | ~56,4B totales | 1M | Apache 2.0 | Cuantizaciones para llama.cpp, con drafter MTP y vision |

No se dispone de datos de benchmarks de modelos de terceros comparables en la informacion proporcionada.

## Limitaciones y advertencias

- El ajuste elimina deliberadamente el comportamiento de rechazo: las tasas de negativa caen de ~89–91% a 0,63–4,11% en el conjunto held-out, lo que implica un riesgo elevado de generar contenido danino, con copyright o sensible.
- Riesgo de alucinacion no cuantificado en la informacion disponible; el autor no publica evaluaciones de factualidad.
- Idiomas soportados no documentados; no se garantiza un rendimiento multilingue uniforme.
- La licencia Apache 2.0 permite uso comercial, pero el autor no ofrece garantias sobre el cumplimiento normativo del contenido generado; el deployer asume la responsabilidad legal.
- Requiere una build especifica de llama.cpp (`b12986` o superior con `qwen4exp`); versiones anteriores no cargaran el modelo.
- El uso de `-lzm auto` depende de acceso a disco para la tabla PLE; en entornos sin almacenamiento rapido puede degradar la latencia.
- La evaluacion de benchmarks la publica el propio autor del ajuste, sin verificacion independiente en la informacion disponible.

## Enlaces

- Repositorio GGUF: https://huggingface.co/benthecarman/Qwen4-35B-A3B-uncensored-GGUF
- Modelo padre BF16 + LoRA: https://huggingface.co/benthecarman/Qwen4-35B-A3B-uncensored
- Variante FP8: https://huggingface.co/benthecarman/Qwen4-35B-A3B-uncensored-FP8
- Variante NVFP4: https://huggingface.co/benthecarman/Qwen4-35B-A3B-uncensored-NVFP4
- Variantes MLX 4-bit: https://huggingface.co/benthecarman/Qwen4-35B-A3B-uncensored-MLX-4bit
- Variantes MLX 6-bit: https://huggingface.co/benthecarman/Qwen4-35B-A3B-uncensored-MLX-6bit
- Variantes MLX 8-bit: https://huggingface.co/benthecarman/Qwen4-35B-A3B-uncensored-MLX-8bit
- Modelo base: https://huggingface.co/Qwen/Qwen4-35B-A3B
- Licencia Apache 2.0: https://www.apache.org/licenses/LICENSE-2.0
- Calibracion imatrix: `eaddario/imatrix-calibration` (referenciado en la model card; URL completa no disponible)
