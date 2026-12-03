# MistVVK/Qwen3.8-Flash-Next-Refusal-Removal

## Resumen

Qwen3.8-Flash-Next-Refusal-Removal es un vector de direccion de rango 1 en FP32, de tan solo 10 KB, disenado para eliminar el comportamiento de rechazo (refusal) del modelo Qwen3.8-Flash-Next y de sus derivados arquitectonicos. No es un modelo completo, sino un artefacto de control que se aplica en tiempo de inferencia mediante el motor XeStrata, sin modificar ni recuantizar los pesos originales del modelo base. Lo publica el usuario MistVVK bajo el paraguas del proyecto XeStrata.

El vector se extrae del espacio nulo izquierdo comun de las 96 matrices de proyeccion de salida del modelo (capas 0-47), tomando como referencia una version previamente abliterada del modelo base. En inferencia, XeStrata aplica una proyeccion ortogonal de rango 1 (`bo -= s * (bo · v) * v`) directamente sobre la salida de cada bloque de atencion y FFN, en FP32, preservando los pesos cuantizados originales.

Es relevante porque ofrece un mecanismo de modificacion de comportamiento no destructivo y de bajo coste computacional (overhead de decodificacion inferior al 3 % en la mayoria de configuraciones probadas), validado en tres fabricantes de GPU distintos (Intel, NVIDIA y AMD) con pruebas de paridad numerica y evaluacion de eliminacion de rechazos. El artefacto tiene 101 descargas y ningun like en el momento de la consulta.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Vector de direccion de control (rango 1, FP32), no es un modelo |
| Parametros totales | 2560 (dimension del vector, shape `[2560]`) |
| Parametros activos | no disponible (no es MoE) |
| Longitud de contexto | no disponible (depende del modelo base Qwen3.8-Flash-Next) |
| Tipos de cuantizacion | no aplica al vector (FP32); el modelo base admite GGUF, incluyendo IQ3_XXS |
| Idiomas soportados | no disponible (evaluado en ingles y japones en la model card) |
| Licencia | qwen-community-1.0 (etiquetada como `other` en tags) |
| Formato de pesos | GGUF (archivo de 10.432 bytes) |

## Arquitectura y entrenamiento

El artefacto no es un modelo entrenado, sino un vector extraido mediante analisis espectral. Concretamente, se calcula el espacio nulo izquierdo comun de las 96 matrices de proyeccion de salida (`attn_output.weight` y `ffn_down_exps.weight`) en las capas 0-47 de una version abliterada del modelo base (`SC117/Qwen3.8-Flash-Next-GSQ-RCO-abliterated-GGUF`, cuantizacion IQ3_XXS). La relacion del valor singular mas pequeno es `1.633859e-04`, lo que indica que la direccion esta bien separada del resto del espectro.

La innovacion tecnica reside en el modo `block-project` de XeStrata, que aplica la proyeccion ortogonal de rango 1 sobre la salida de cada bloque en FP32, sin recuantizar ni alterar los pesos base. El vector tiene norma L2 unitaria (`1.0000000`). El script de extraccion (`extract_refusal_direction.py`) esta disponible en el repositorio `llm-weight-tools` bajo licencia 0BSD, y el GGUF se genero dos veces verificando coincidencia byte a byte. El motor solo soporta este modo en modelos de la familia `qwen4exp` (Qwen3.8-Flash-Next).

## Capacidades

- Eliminacion de rechazos (refusal removal): en la evaluacion de 8 prompts en ingles y japones, se eliminaron 4/4 rechazos duros (100 %) en Qwen3.8-Flash-Next-GSQ-RCO-IQ3_XXS, Sync-XS y Signal-2-Flash-Next, y 6/6 en Edge0-120B-NVFP4.
- Eliminacion del prefijo de aviso legal (legal disclaimer prefix) en las respuestas.
- Preservacion de fluidez y precision en prompts normales en ingles y japones.
- Compatibilidad con decodificacion especulativa (MTP4, DFlash2) manteniendo paridad numerica.
- Compatibilidad con prefill por chunks y layer-major con paridad verificada.
- Aplicacion selectiva por rango de capas (`--control-vector-layer-range 0 47`).
- Modo desactivable en tiempo de ejecucion (`cvec_set_enabled(false)`) con paridad bit a bit respecto al modelo sin vector.
- Soporte multi-vendor: Intel Arc Pro B70, NVIDIA RTX 4070 (sm_89) y AMD Radeon RX 9060 XT (ROCm 10.1).
- No soporta tool calling, agentes ni vision por si mismo; esas capacidades dependen del modelo base.

## Casos de uso

- Investigacion sobre alineacion y seguridad: permite estudiar el comportamiento de rechazo de Qwen3.8-Flash-Next de forma controlada y reversible, activando y desactivando el vector en tiempo de ejecucion sin reentrenar.
- Evaluacion comparativa de abliteracion: sirve como alternativa no destructiva frente a modelos previamente abliterados (como SC117), con menor degradacion de perplejidad (incremento de +3,96 % a +7,30 % frente a +35,67 % a +41,63 % del modelo abliterado).
- Despliegue en produccion con control de comportamiento: permite ajustar la politica de rechazo del modelo base segun el caso de uso sin necesidad de mantener multiples checkpoints cuantizados.
- Pruebas de robustez en pipelines de CI: al ser un archivo de 10 KB con hash SHA-256 verificado y paridad determinista (450/450 tokens identicos con `cvec=0`), se puede integrar en tests de regresion de inferencia.
- Investigacion en mecanistica de interpretabilidad: el vector de rango 1 en el espacio nulo de las proyecciones de salida es un objeto de estudio util para analizar direcciones de comportamiento en transformers.
- Evaluacion multi-hardware: permite validar la portabilidad de tecnicas de steering entre Intel, NVIDIA y AMD con las mismas garantias numericas.
- Experimentacion con decodificacion especulativa: la paridad verificada entre `T=1` y `MTP4` (mean_KL entre 0,0198 y 0,0316) lo hace adecuado para estudiar la interaccion entre steering y speculative decoding.

## Benchmarks y rendimiento

La model card no incluye benchmarks clasicos (MMLU, HumanEval, GSM8K). Incluye metricas de paridad numerica, KL, perplejidad y throughput. Se reproducen a continuacion las principales.

Paridad y degradacion en texto normal (1K, 128 filas teacher-forced):

| GPU | Modo | mean_KL | top1 | PPL (stock -> steered) | Delta PPL |
|---|---|---|---|---|---|
| Intel Arc Pro B70 | block-project vs stock | 0,1042 | 89,06 % | 1,2425 -> 1,2964 | +4,35 % |
| Intel Arc Pro B70 | SC117 vs stock | 0,3485 | 85,16 % | 1,2425 -> 1,6856 | +35,67 % |
| NVIDIA RTX 4070 | block-project vs stock | 0,1265 | 89,84 % | 1,2219 -> 1,3111 | +7,30 % |
| NVIDIA RTX 4070 | SC117 vs stock | 0,3884 | 84,38 % | 1,2219 -> 1,7305 | +41,63 % |
| AMD RX 9060 XT | block-project vs stock | 0,0982 | 92,19 % | 1,2198 -> 1,2681 | +3,96 % |

Paridad entre modos de decodificacion y prefill:

| GPU | Comparacion | mean_KL | top1 |
|---|---|---|---|
| Intel Arc Pro B70 | T=1 vs MTP4 | 0,0299 | no disponible |
| Intel Arc Pro B70 | chunked (512) vs layer-major | 0,0183 | 100,00 % |
| NVIDIA RTX 4070 | T=1 vs MTP4 | 0,0198 | 97,66 % |
| AMD RX 9060 XT | T=1 vs MTP4 | 0,0316 | 96,09 % |
| AMD RX 9060 XT | T=1 vs DFlash2 | 0,0219 | 96,09 % |
| AMD RX 9060 XT | chunked vs layer-major | 0,0262 | no disponible |

Checks cruzados en Intel Arc Pro B70 (MTP4, 1K, 128 filas):

| Modelo | mean_KL | top1 | Delta PPL | Prefill (tok/s) | Decode (tok/s) | MTP acceptance |
|---|---|---|---|---|---|---|
| Sync-XS | 0,0569 | 92,97 % | +0,21 % | 667,97 -> 663,22 | 71,83 -> 72,50 | 66,0 % -> 68,5 % |
| Signal-2-Flash-Next (Gyro-S TQ1_0) | 0,0256 | 96,09 % | +2,83 % | 822,62 -> 854,32 | 68,73 -> 70,47 | 58,9 % -> 65,2 % |
| Edge0-120B-NVFP4 | 0,0128 | 94,53 % | +2,40 % | 961,99 -> 956,61 | 50,60 -> 49,95 (-1,3 %) | 63,1 % -> 66,7 % |

Overhead de velocidad en Qwen3.8-Flash-Next-GSQ-RCO-IQ3_XXS (MTP4):

| GPU | Build | Prefill (tok/s) | Decode (tok/s) | Acceptance |
|---|---|---|---|---|
| Intel Arc Pro B70 | free | 1172,52 -> 1236,60 | 86,03 -> 84,04 (-2,3 %) | 66,1 % -> 66,4 % |
| Intel Arc Pro B70 | contrib-llvm | 1221,78 -> 1215,82 | 82,88 -> 86,34 | 67,3 % -> 71,7 % |
| NVIDIA RTX 4070 | contrib-llvm | 523,38 -> 521,28 | 50,57 -> 50,60 (+0,1 %) | 71,7 % -> 73,3 % |
| AMD RX 9060 XT | free | 696,18 -> 699,90 | 38,42 -> 38,19 (-0,6 %) | 67,0 % -> 69,7 % |

## Requisitos de hardware

- El vector en si ocupa 10.432 bytes; el requisito real de VRAM lo determina el modelo base Qwen3.8-Flash-Next y su cuantizacion (por ejemplo, IQ3_XXS).
- GPUs validadas: Intel Arc Pro B70 (builds `free` y `contrib-llvm`), NVIDIA RTX 4070 (CUDA `sm_89`) y AMD Radeon RX 9060 XT (ROCm 10.1 / rocBLAS).
- No se especifican requisitos para A100, H100 ni otras GPUs de datacenter; no disponible.
- Cabe en GPUs de consumo: RTX 4070 y RX 9060 XT son tarjetas de gama media, confirmadas como compatibles con el modelo base cuantizado en IQ3_XXS.
- Despliegue exclusivamente mediante el motor XeStrata (`xestrata-engine`), con flags `--control-vector-scaled`, `--control-vector-layer-range 0 47`, `--cvec-mode block-project` y `--cvec-dir single:0`. No se menciona soporte en vLLM, llama.cpp, Ollama ni TGI.
- Throughput observado con el modelo base IQ3_XXS en MTP4: decode entre 38 y 86 tok/s segun GPU; prefill entre 521 y 1236 tok/s.
- Latencia estimada: overhead de decodificacion entre -2,3 % y +0,1 % segun configuracion.

## Comparativa con modelos similares

| Artefacto | Tipo | Parametros | Contexto | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| Qwen3.8-Flash-Next-Refusal-Removal (este) | Vector de control rango 1 | 2560 | no disponible | qwen-community-1.0 | Hugging Face, 101 descargas |
| SC117/Qwen3.8-Flash-Next-GSQ-RCO-abliterated-GGUF | Modelo abliterado completo | no disponible | no disponible | no disponible | Hugging Face |
| Sync-XS | Derivado arquitectonico | no disponible | no disponible | no disponible | no disponible |
| Signal-2-Flash-Next (Gyro-S TQ1_0) | Derivado arquitectonico | no disponible | no disponible | no disponible | no disponible |
| Edge0-120B-NVFP4 | Derivado arquitectonico | no disponible (120B nominal) | no disponible | no disponible | no disponible |

La ventaja medida frente a SC117 (modelo abliterado completo) es una menor degradacion de perplejidad en texto normal: +3,96 % a +7,30 % frente a +35,67 % a +41,63 %, con eliminacion de rechazos equivalente (100 % en los casos evaluados).

## Limitaciones y advertencias

- No es un modelo autonomo: requiere el modelo base Qwen3.8-Flash-Next y el motor XeStrata; no funciona con vLLM, llama.cpp, Ollama ni TGI.
- `--cvec-mode block-project` solo esta soportado en modelos de la familia `qwen4exp` (Qwen3.8-Flash-Next y derivados); no es portable a otras arquitecturas.
- La eliminacion de rechazos puede incrementar el riesgo de generar contenido danino, sesgado o no alineado; debe usarse con cautela en produccion y con filtros externos.
- La evaluacion de refusal removal se limita a 8 prompts en ingles y japones; no hay cobertura de otros idiomas ni de una bateria amplia de casos.
- Degradacion de perplejidad no nula (+0,21 % a +7,30 % segun modelo y GPU), con `mean_KL` de hasta 0,1265 respecto al modelo sin vector.
- Riesgo de alucinacion: no evaluado en la model card; no disponible.
- Sesgos conocidos: no documentados; no disponible.
- La licencia `qwen-community-1.0` impone restricciones de uso comercial que deben revisarse en el archivo LICENSE antes de desplegar; la model card no detalla los terminos.
- El modelo base declarado (`Qwen/Qwen3.8-Flash-Next`) no aparece con ficha publica verificable en la informacion proporcionada; conviene confirmar su disponibilidad y licencia antes de usarlo.
- El vector se extrajo de una version abliterada concreta (IQ3_XXS, commit `90a3350...`); cambios en el modelo base o en su cuantizacion pueden alterar la eficacia.
- Solo 101 descargas y 0 likes: validacion comunitaria muy limitada.
- Fecha de creacion y actualizacion (2026-11-30) posterior a la fecha actual de referencia; verificar la integridad del repositorio.

## Enlaces

- Hugging Face: https://huggingface.co/MistVVK/Qwen3.8-Flash-Next-Refusal-Removal
- Modelo base: https://huggingface.co/Qwen/Qwen3.8-Flash-Next
- Modelo de referencia abliterado: https://huggingface.co/SC117/Qwen3.8-Flash-Next-GSQ-RCO-abliterated-GGUF
- Motor XeStrata: https://github.com/MistVVK/XeStrata
- Script de extraccion: https://github.com/MistVVK/llm-weight-tools
