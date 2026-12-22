# jdziat/Qwen4-35B-A3B-QTIP-FLUTE-GGUF

## Resumen

Qwen4-35B-A3B-QTIP-FLUTE-GGUF es una coleccion de builds GGUF multi-precision del modelo Qwen/Qwen4-35B-A3B, un transformer de tipo Mixture-of-Experts (MoE) con 256 expertos y 3.000 millones de parametros activos sobre un total de 35.000 millones. La publica el usuario jdziat bajo licencia Apache 2.0 y combina un post-entrenamiento completo en BF16 (SFT sin congelar) con RLVR de cadena de pensamiento larga (Clipped DAPO con enmascarado de secuencias sobrantes y ancla KL), conservando los 256 expertos sin podar en todas las variantes.

El valor diferencial de estos builds es la compresion extrema manteniendo fidelidad: desde un Q8_0 casi sin perdida (46,25 GiB en disco, ~34,6 GiB de pesos en GPU) hasta un QTIP 2-bit con SpQR que ocupa ~11,0 GiB de VRAM en GPU, pasando por FLUTE 4-bit con SVDQuant, AllPQ4_1 (PolarQuant 4-bit, 4,125 bpw) y Q4_K/Q6_K con imatrix. Todos incluyen la tabla PLE (Per-Layer Embedding) de ~11,6 GiB dentro del GGUF, que Newt descarga a RAM del sistema para reducir drasticamente la VRAM de pesos. Se acompanan de una cabeza de borrador MTP (Multi-Token Prediction) de 1,18 GiB para decodificacion especulativa.

Es relevante ahora porque permite ejecutar un MoE de 35B/3B activos con contexto de 40K en GPUs de consumo de 16-24 GB, algo impensable en BF16 (que requeriria ~70 GB), y porque los formatos empleados (FLUTE, QTIP, SpQR, Super-Expert, PLE offload, MTP) no estan soportados por llama.cpp upstream: requieren el runtime Newt del mismo autor.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer Mixture-of-Experts (MoE), 256 expertos, con Per-Layer Embedding (PLE) y Multi-Token Prediction (MTP) |
| Parametros totales | 55.518.065.792 (segun metadatos del Hub; el nombre comercial indica 35B-A3B) |
| Parametros activos | ~3.000 millones (3B activos, segun denominacion A3B) |
| Longitud de contexto | 40.960 tokens (configuracion de ejemplo `-c 40960`); contexto nativo no disponible |
| Tipos de cuantizacion | Q8_0, Q6_K (imatrix), Q4_K (imatrix), FLUTE 4-bit + SVDQuant r=16, AllPQ4_1 (PolarQuant 4-bit, 4,125 bpw, QK=128), QTIP 2-bit + SpQR, Q4_K_M (cabeza MTP); Super-Expert Q8_0 top-4 en builds 4-bit y 2-bit |
| Idiomas soportados | Ingles (en), chino (zh) |
| Licencia | Apache 2.0 |
| Formato de pesos | GGUF (arquitectura `qwen4exp`), con tabla PLE embebida y cabeza MTP separada |

## Arquitectura y entrenamiento

El modelo base es un transformer MoE de 256 expertos con enrutado disperso (~3B activos de ~35B nominales), al que Qwen4 anade Per-Layer Embedding (PLE): una tabla de lookup de n-gramas de ~11,6 GiB que en estos GGUF se almacena dentro del fichero y que el runtime Newt puede descargar a RAM del sistema. Sobre esa base, jdziat aplica un post-entrenamiento completo sin congelar en BF16: SFT seguido de RLVR de cadena de pensamiento larga con Clipped DAPO, enmascarado de secuencias sobrantes y ancla KL del modelo upstream. Las variantes se etiquetan como RLVR y se evaluan con distintos niveles de esfuerzo de razonamiento (low, high, xhigh_40k, off).

La innovacion tecnica principal esta en la cuantizacion multi-precision: FLUTE 4-bit con SVDQuant de rango 16, QTIP 2-bit con SpQR, PolarQuant 4-bit (AllPQ4_1) generado en un solo paso desde el maestro BF16, y una capa de Super-Expert Q8_0 que mantiene en alta precision los 4 expertos mas activos. Ademas se incluye una cabeza MTP de prediccion multi-token (Q4_K_M, 1,18 GiB) para decodificacion especulativa con `-md`, y todas las variantes conservan los 256 expertos sin podar, lo que evita la perdida de capacidad tipica del pruning de expertos.

## Capacidades

- Generacion de texto conversacional en ingles y chino.
- Razonamiento con cadena de pensamiento configurable en esfuerzo (low, high, xhigh_40k, off).
- Generacion de codigo de alto rendimiento: LiveCodeBench v6 hasta 63,0%, HumanEval hasta 98,2%, MBPP 94,4%.
- Razonamiento matematico: MATH-500 hasta 93,0%.
- Decodificacion especulativa mediante cabeza MTP emparejada (aceleracion de decode).
- Inferencia con descarga de PLE a CPU para reducir huella de VRAM.
- Compatible con endpoints (tag `endpoints_compatible`) y pipeline `text-generation`.
- No se documenta soporte explicito de tool calling, function calling, agentes o vision en la informacion disponible.

## Casos de uso

- Asistente de codigo en estacion de trabajo con GPU de 24 GB: usar 256E-Q4_K-RLVR (~19,6 GiB de pesos en GPU con PLE en CPU) o 256E-FLUTE4-RLVR (~21,0 GiB) para autocompletado, generacion de funciones y revision de codigo con contexto de 40K tokens.
- Generacion de codigo en produccion con presupuesto de VRAM de 16 GB: 256E-QTIP2-SE4-RLVR (~11,0 GiB en GPU) permite servir el modelo en una RTX 4090 o similar manteniendo 46,0% en LiveCodeBench y 91,0% en MATH-500.
- Razonamiento matematico y resolucion de problemas de varios pasos: activar esfuerzo `high` o `xhigh_40k` en FLUTE4 o Q6_K para tareas de competicion o demostraciones formales, aprovechando el RLVR de CoT larga.
- Servidor de inferencia de alta fidelidad en 48 GB+ o memoria unificada: 256E-Q8_0-RLVR (~34,6 GiB en GPU) como referencia casi sin perdida respecto al maestro BF16 RLVR.
- Despliegue en hardware de memoria unificada (Strix Halo GFX11): AllPQ4_1 alcanza ~101,65 t/s en `tg128`, un 10% por encima de AllQ4_K-V2, adecuado para prototipado y demos interactivas.
- Aceleracion de decode en produccion: emparejar cualquiera de los builds con la cabeza MTP-Q4_K_M (`-md`) para reducir latencia de generacion token a token en servicios conversacionales.
- Evaluacion comparativa de tecnicas de cuantizacion: el repositorio ofrece seis precisiones del mismo maestro RLVR con PPL held-out publicada (3,0237 en QTIP2, 3,1004 en Q4_K, 3,2186 en FLUTE4), util para estudiar el compromiso precision-rendimiento.

## Benchmarks y rendimiento

| Build | LiveCodeBench v6 | HumanEval / HE+ | MBPP / MBPP+ | MATH-500 | PPL held-out |
|---|---|---|---|---|---|
| 256E-Q6_K-RLVR | 63,0% (xhigh_40k), 39,1% Hard, 36,0% off | 95,7% / 90,2% | 94,4% / 78,8% | 93,0% | no disponible |
| 256E-FLUTE4-RLVR | 54,0% (low), 60,0% (xhigh_40k, 100% Easy) | 98,2% (high) / 89,6% | no disponible | 93,0% | 3,2186 |
| 256E-Q4_K-RLVR | no disponible | no disponible | no disponible | no disponible | 3,1004 |
| 256E-QTIP2-SE4-RLVR | 46,0% (low, 95,7% Easy) | 90,2% / 85,4% | no disponible | 91,0% | 3,0237 |
| 256E-AllPQ4_1-RLVR | no disponible | no disponible | no disponible | no disponible | no disponible |
| 256E-Q8_0-RLVR | no disponible | no disponible | no disponible | no disponible | no disponible |

Comparaciones declaradas por el autor: 256E-Q6_K-RLVR empata con el stock UD-Q4_K_XL en LiveCodeBench overall y lo supera en Hard (39,1% vs 34,8%) y en `off` (36,0% vs 34,0%); 256E-FLUTE4-RLVR supera al stock UD-Q4_K_XL en `effort=low` en HumanEval/HE+ (96,3%/89,6% vs 95,7%/88,4%) y en LiveCodeBench (54,0% vs 52,0%).

## Requisitos de hardware

- VRAM de pesos en GPU (con PLE en CPU): ~11,0 GiB (QTIP2-SE4), ~16,0 GiB (AllPQ4_1), ~19,6 GiB (Q4_K), ~21,0 GiB (FLUTE4), ~27,3 GiB (Q6_K), ~34,6 GiB (Q8_0).
- Cabeza MTP anade ~1,4 GiB adicionales.
- GPU recomendadas: 16 GB (RTX 4060 Ti 16GB, RTX 4080, RTX 5070 Ti) para QTIP2-SE4; 24 GB (RTX 4090, RTX 3090, RTX 5090) para Q4_K, FLUTE4 y AllPQ4_1; 32-48 GB (A6000, L40S, A100 40GB) para Q6_K y Q8_0.
- Cabe en GPU de consumo: si, desde 16 GB con QTIP2-SE4; con AllPQ4_1 en 24 GB.
- Despliegue: requiere la ultima release de Newt (github.com/jdziat/newt/releases), que expone `llama-server` con soporte para `-ngl`, `-ngld`, `-fa on`, `-c 40960` y `-md` para MTP. llama.cpp upstream no soporta estos formatos.
- Throughput publicado: ~101,65 t/s en `tg128` para AllPQ4_1 en Strix Halo GFX11 (+10% sobre AllQ4_K-V2). Latencia para el resto de builds no disponible.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Licencia | Disponibilidad | Notas |
|---|---|---|---|---|---|
| Qwen4-35B-A3B (BF16 upstream) | 35B nominales / 3B activos | no disponible | Apache 2.0 | HF Qwen/Qwen4-35B-A3B | Requiere ~70 GB en BF16; sin builds GGUF optimizados |
| Qwen4-35B-A3B-256E-Q6_K-RLVR | 55,5B totales / 3B activos | 40K | Apache 2.0 | HF jdziat | 27,3 GiB GPU; 63,0% LCB v6 |
| Qwen4-35B-A3B-256E-FLUTE4-RLVR | 55,5B totales / 3B activos | 40K | Apache 2.0 | HF jdziat | 21,0 GiB GPU; 98,2% HE |
| Qwen4-35B-A3B-256E-QTIP2-SE4-RLVR | 55,5B totales / 3B activos | 40K | Apache 2.0 | HF jdziat | 11,0 GiB GPU; 46,0% LCB |
| Stock UD-Q4_K_XL (referencia citada) | no disponible | no disponible | no disponible | no disponible | Superado por Q6_K en Hard y por FLUTE4 en low |

No se dispone de datos de benchmarks de modelos alternativos de terceros (por ejemplo otros MoE de 30-40B) en la informacion proporcionada para una comparativa cruzada rigurosa.

## Limitaciones y advertencias

- Requiere un runtime no estandar (Newt); no funciona con llama.cpp, Ollama ni vLLM en sus versiones actuales.
- Solo soporta ingles y chino; el rendimiento en castellano no esta documentado.
- El nombre comercial (35B-A3B) no coincide con los parametros totales de los metadatos del Hub (55,5B), lo que puede confundir en planificacion de recursos.
- Riesgo de alucinacion inherente a modelos generativos; los benchmarks de codigo y matematicas no garantizan fidelidad factual en dominios abiertos.
- Los formatos de 2 y 4 bits (QTIP2, FLUTE4, AllPQ4_1) degradan capacidad respecto a Q8_0; la PPL held-out es peor en FLUTE4 (3,2186) que en Q4_K (3,1004) pese a su mayor tamano, lo que indica sensibilidad al esquema de cuantizacion.
- Los resultados de benchmarks son autoinformados por el autor en la model card; no hay evaluacion independiente disponible.
- El repositorio ocupa 328,9 GB en total; la descarga selectiva de ficheros es imprescindible.
- La decodificacion especulativa con MTP depende de emparejar correctamente la cabeza Q4_K_M y de usar `-md`; sin ella se pierde la aceleracion.
- No se documentan politicas de seguridad, mitigaciones de sesgo ni evaluaciones de robustez.

## Enlaces

- Repositorio Hugging Face: https://huggingface.co/jdziat/Qwen4-35B-A3B-QTIP-FLUTE-GGUF
- Modelo base: https://huggingface.co/Qwen/Qwen4-35B-A3B
- Runtime Newt (repositorio): https://github.com/jdziat/newt
- Releases de Newt: https://github.com/jdziat/newt/releases
