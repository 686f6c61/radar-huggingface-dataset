# kingjones777/Qwen3.8-Flash-Next-Uncensored-ROCmFP4-STRIX_LEAN-imatrix-GGUF

## Resumen
Qwen3.8-Flash-Next-Uncensored-ROCmFP4-STRIX_LEAN-imatrix-GGUF es una cuantizacion GGUF de tipo mixto desarrollada por el usuario kingjones777 a partir de orcarouter/Qwen3.8-Flash-Next-Uncensored, que a su vez deriva de Qwen/Qwen3.8-Flash-Next. El formato emplea tipos de tensor ROCmFP4 (de 4,25 a 4,5 bits por peso) combinados con un calibrado imatrix y una receta denominada STRIX_LEAN, pensada especificamente para el apilado gfx1151 de AMD, como el Ryzen AI Max+ 395 con 128 GiB de memoria unificada.

La relevancia del artefacto reside en que permite ejecutar un modelo de arquitectura experimental qwen4exp (con capas recurrentes tipo SSM, cabeza de prediccion multi-token y vision) en hardware AMD de consumo mediante un fork de llama.cpp llamado ROCmFPX. Incluye archivos de 105,74 GB y 106,12 GB, mas un proyector multimodal BF16 de 0,91 GB y una variante en tres shards con tensores seleccionados en Q8_0 y F32. El modelo base declara la licencia qwen-community-1.0, y esta variante se publica como material de investigacion y sin censura explicita.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | qwen4exp (transformer con capas recurrentes SSM, cabeza de prediccion multi-token y proyector multimodal); runtime llama.cpp fork ROCmFPX |
| Parametros totales | no disponible |
| Parametros activos | no disponible |
| Longitud de contexto | no disponible |
| Tipos de cuantizacion | ROCmFP4 (4,25 bits con una escala por 32 pesos; 4,5 bits con dos escalas por 32 pesos), Q5_1 (6 bits) en embedding de entrada, Q8_0 y F32 en tensores seleccionados de la variante en shards; routers en FP32; proyector en BF16 |
| Idiomas soportados | no disponible |
| Licencia | qwen-community-1.0 (etiquetada como other en el repositorio) |
| Formato de pesos | GGUF (archivos de 105,74 GB, 106,12 GB y tres shards de hasta 40 GiB, mas mmproj BF16 de 0,91 GB) |

Resumen de los archivos publicados segun la model card:

| Archivo | Bits por peso promedio | Tamano |
|---|---:|---:|
| Qwen3.8-Flash-Next-Uncensored-Q4_0-ROCmFP4-STRIX_LEAN-imatrix.gguf | 4,78 | 105,74 GB |
| Qwen3.8-Flash-Next-Uncensored-Q4_0-ROCmFP4-STRIX_LEAN-imatrix-hcq8-ssmf32.gguf | 4,80 | 106,12 GB |
| Qwen3.8-Flash-Next-Uncensored-...-00001/00002/00003.gguf | no disponible | tres shards de hasta 40 GiB |
| mmproj-Qwen3.8-Flash-Next-Uncensored-BF16.gguf | BF16 | 0,91 GB |

## Arquitectura y entrenamiento
El modelo base corresponde a la arquitectura qwen4exp, que la model card identifica como un esquema que requiere un runtime especifico y que mezcla capas de atencion, capas recurrentes (SSM con parametros `ssm_alpha` y `ssm_beta`), capas `hc_attn` y `hc_ffn` con inyecciones `hc`, expertos compartidos y una cabeza de prediccion multi-token (MTP). No se describe en la informacion disponible el proceso de entrenamiento del modelo base: numero de tokens, composicion del dataset, tecnicas de alineamiento (RLHF, DPO u otras) ni detalles de tokenizacion.

La contribucion de este repositorio es la cuantizacion: se aplica un calibrado imatrix y una receta STRIX_LEAN sobre los pesos del modelo sin censura, almacenando expertos, atencion, capas recurrentes, capas feed-forward y expertos compartidos en ROCmFP4 (4,25-4,5 bits) y el embedding de entrada en Q5_1, con routers en FP32. La variante en tres shards reemplaza 194 tensores `hc_attn`/`hc_ffn` por Q8_0 y 252 tensores `hc`/`ssm_alpha`/`ssm_beta` por F32, copiados del archivo Unsloth UD-Q4_K_XL y verificados byte a byte antes de subirlos. El repositorio incluye parches obligatorios (`qwen4exp-qsa-checkpoint-fix.patch` y, para decodificacion especulativa con MTP, `qwen4exp-mtp-graph-fork.patch`) que deben aplicarse antes de compilar el fork ROCmFPX con soporte HIP y objetivo gfx1151.

## Capacidades
- Generacion de texto en modelos de lenguaje de proposito general (pipeline text-generation declarado).
- Capacidad multimodal: el repositorio incluye un proyector `mmproj` BF16, aunque la model card no detalla tareas de vision concretas.
- Decodificacion especulativa mediante la cabeza de prediccion multi-token, activable con el flag `--spec-type draft-mtp` una vez aplicado el parche correspondiente.
- Ejecucion especifica en AMD gfx1151 (Ryzen AI Max+ 395 / Radeon 8060S) con build previa de AMD (RDNA 3, RDNA 3.5 y RDNA 4) en fase de vista previa.
- Variante sin censura, orientada a investigacion, aunque no se detalla el metodo de ablacion aplicado.
- Soporte de tool calling, uso de agentes, razonamiento multi-paso o funcionalidades de thinking: no disponible en la informacion proporcionada.

## Casos de uso
- Inferencia local en Ryzen AI Max+ 395: ejecutar un LLM de gran tamano en una sola maquina de escritorio con 128 GiB de memoria unificada usando el runtime ROCmFPX y el archivo hcq8-ssmf32, con prompt processing de 1.587 a 2.171 tok/s y generacion de 64 a 86,5 tok/s segun la configuracion.
- Investigacion sobre cuantizacion de bajo bit en AMD: comparar ROCmFP4 (4,25 y 4,5 bits) frente a formatos GGUF habituales (Q4_K, Q5_K) midiendo impacto en perplejidad y velocidad sobre el mismo modelo.
- Evaluacion de decodificacion especulativa: activar `--spec-type draft-mtp` con el parche correspondiente para medir la ganancia de throughput de la cabeza MTP frente a decodificacion autoregresiva estandar.
- Desarrollo y validacion de runtimes: probar el fork ROCmFPX en gfx1151, gfx1100, gfx1150 o gfx1200 para reportar errores en el issue #4 del proyecto superroc.
- Experimentos con prompts largos: gracias a los 1.734,8 tok/s medidos en 13.412 tokens y los 1.909 tok/s en prompts de 14.400 a 22.200 tokens via Lemonade, es viable trabajar con contexto extendido en tareas de analisis documental local.
- Evaluacion de modelos sin censura con fines de seguridad: disponer de una variante sin censura permite estudiar tasas de rechazo y comportamiento ante prompts sensibles en entornos controlados de investigacion.
- Pruebas multimodales basicas: con el proyector BF16 cargado, explorar inferencia conjunta de imagen y texto aunque la model card no detalla la calidad esperada.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible para MMLU, HumanEval, GSM8K ni similares. Si se publican metricas de rendimiento (velocidad), todas medidas en AMD Ryzen AI Max+ 395 (Radeon 8060S, gfx1151) con 128 GB:

| Medicion | Configuracion | Resultado |
|---|---|---:|
| Prompt processing, 8.192 tokens | Super Roc 0.22.8, ROCm 7.13 | 2.171 tok/s |
| Generacion | Lemonade, Super Roc 0.26.6, mediana de tres peticiones en frio | 86,5 tok/s |
| Prompt processing, 2.048 tokens | Super Roc 0.22.8 | 2.063 tok/s |
| Prompt processing, 14.400-22.200 tokens | Lemonade | 1.909 tok/s |
| Prompt processing, 1.594 tokens | Super ROC 0.22.8, 2026-12-13, temperatura 0 | 1.587,4 tok/s |
| Generacion tras 1.594 tokens (hasta 256) | misma configuracion | 64,1 tok/s |
| Prompt processing, 13.412 tokens | misma configuracion | 1.734,8 tok/s |
| Generacion (medicion previa) | release 0.22.8 | 64,1 tok/s (codigo: 65,8 tok/s) |

Nota: con ROCm 10.2 el prompt processing cae aproximadamente un 8 % (1.909 frente a 2.062 tok/s en Lemonade, 2026-12-20), manteniendose la generacion.

## Requisitos de hardware
- VRAM/memoria: los archivos pesan 105,74 GB y 106,12 GB, con un proyector adicional de 0,91 GB. En gfx1151 se usan desde memoria unificada (128 GiB en Ryzen AI Max+ 395).
- GPU objetivo: AMD Ryzen AI Max+ 395 / Radeon 8060S (gfx1151). Build previa para RDNA 3 (gfx1100, gfx1101, gfx1102, gfx1103), RDNA 3.5 (gfx1150, gfx1152) y RDNA 4 (gfx1200, gfx1201), sin velocidades publicadas.
- En GPUs con menos memoria que el modelo, el fork permite mantener capas en memoria del sistema a menor velocidad (offload parcial).
- No cabe en GPUs de consumo con 16, 24 o 48 GB de VRAM de forma completa; requeriria offload masivo a RAM y perdida de rendimiento.
- Despliegue: exclusivamente con el fork ROCmFPX (inspirado en charlie12345/ROCmFPX) compilado con `-DGGML_HIP=ON -DGPU_TARGETS=gfx1151 -DGGML_NATIVE=ON`, y aplicando los parches `qwen4exp-qsa-checkpoint-fix.patch` y `qwen4exp-mtp-graph-fork.patch`. Tambien referenciado el stack Lemonade (Super Roc 0.26.6) y Super ROC (0.22.8).
- llama.cpp estandar no puede cargar estos archivos.
- Latencia y throughput: prompt processing entre 1.587 y 2.171 tok/s; generacion entre 64,1 y 86,5 tok/s segun configuracion y runtime.

## Comparativa con modelos similares

| Modelo | Tamano | Contexto | Rendimiento publicado | Licencia | Notas |
|---|---|---|---|---|---|
| Qwen3.8-Flash-Next-Uncensored-ROCmFP4-STRIX_LEAN-imatrix (este) | 105,74 GB / 106,12 GB (sin cuantizar, no disponible) | no disponible | 2.171 tok/s PP, 86,5 tok/s generacion en gfx1151 | qwen-community-1.0 | Requiere fork ROCmFPX |
| Qwen/Qwen3.8-Flash-Next | no disponible | no disponible | no disponible | qwen-community-1.0 | Modelo base oficial, pesos completos |
| orcarouter/Qwen3.8-Flash-Next-Uncensored | no disponible | no disponible | no disponible | no disponible | Base sin censura utilizada como origen |
| Unsloth UD-Q4_K_XL (referenciado para el splice) | no disponible | no disponible | no disponible | no disponible | Usado en la variante de tres shards |

No se dispone en la informacion proporcionada de comparativas directas con otras cuantizaciones Q4 o Q5 del mismo modelo en hardware NVIDIA o AMD alternativo.

## Limitaciones y advertencias
- Requiere un runtime personalizado (fork ROCmFPX) con parches; la build estandar de llama.cpp no carga qwen4exp ni ROCmFP4.
- Hugging Face no reconoce aun los tipos de tensor ROCmFP4, por lo que la "etiqueta" de cuantizacion del repositorio puede mostrar un valor erroneo.
- Pesos de aproximadamente 106 GB: no cabe en tarjetas de consumo tipicas; el rendimiento decae si se usa memoria del sistema.
- La medicion principal con ROCm 10.2 pierde un 8 % en prompt processing frente a ROCm 7.13.
- No hay datos de idiomas soportados, contexto maximo ni benchmarks de calidad, lo que dificulta evaluar el impacto real de la cuantizacion.
- La variante "Uncensored" elimina filtros de seguridad del modelo base: riesgo elevado de generar contenido inapropiado, legalmente sensible o peligroso; debe usarse solo en investigacion.
- Riesgo de alucinacion propio de los LLM no cuantificado en esta cuantizacion; la cuantizacion de bajo bit puede amplificar errores.
- Licencia qwen-community-1.0 con condiciones especificas de uso comunitario; deben revisarse antes de cualquier despliegue comercial.
- Tabla de parametros totales y activos sin verificar en el repositorio: no se debe inferir el tamano del modelo a partir del contador de parametros.
- La build para RDNA 3, RDNA 3.5 y RDNA 4 esta en fase de vista previa sin velocidades ni resultados de validacion publicados.

## Enlaces
- Repositorio Hugging Face: https://huggingface.co/kingjones777/Qwen3.8-Flash-Next-Uncensored-ROCmFP4-STRIX_LEAN-imatrix-GGUF
- Modelo base oficial: https://huggingface.co/Qwen/Qwen3.8-Flash-Next
- Modelo base sin censura: https://huggingface.co/orcarouter/Qwen3.8-Flash-Next-Uncensored
- Fork del runtime: https://github.com/kingjones30/ROCmFPX
- Upstream del fork: https://github.com/charlie12345/ROCmFPX
- Build previa AMD (Super Roc): https://github.com/kingjones30/superroc/releases/tag/amd-preview-1
- Issue de reportes AMD: https://github.com/kingjones30/superroc/issues/4
- Video de demostracion: https://huggingface.co/kingjones777/Qwen3.8-Flash-Next-Uncensored-ROCmFP4-STRIX_LEAN-imatrix-GGUF/resolve/main/media/qwen3.8-flash-next.mp4
