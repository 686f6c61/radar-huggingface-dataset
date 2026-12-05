# MistVVK/Qwen4-35B-A3B-Refusal-Removal

## Resumen

Qwen4-35B-A3B-Refusal-Removal es un control vector en formato GGUF de tan solo 8,4 KB desarrollado por MistVVK. No es un modelo de lenguaje completo, sino un artefacto de inferencia que reproduce en tiempo de ejecucion la proyeccion de direccion de rechazo (rank-1) que AtomicChat aplico sobre Qwen4-35B-A3B para producir su variante "uncensored". Se aplica sobre el modelo base original sin necesidad de descargar checkpoints abliterados ni recuantizar los expertos MoE.

El fichero contiene un unico tensor `direction.0` de 2048 dimensiones en FP32 con norma L2 unitaria, extraido mediante el script `extract_refusal_direction.py` del repositorio `MistVVK/llm-weight-tools`. La extraccion se valido matematicamente contra los pesos pre-horneados de AtomicChat mediante Diff-SVD, obteniendo cosenos de 0,999956 a 0,999993 y un alpha estimado de 1,7998 a 1,8000.

Su relevancia practica es doble: por un lado demuestra que la "abolicion" de rechazos en un MoE grande puede expresarse como una direccion unica reutilizable; por otro, permite alternar el comportamiento censurado y no censurado por peticion en el motor XeStrata sin romper el grafo de decodificacion estatico. El modelo base Qwen4-35B-A3B es un MoE de 35B parametros totales y 3B activos, con 40 capas y dimension de embedding 2048.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Control vector (direccion rank-1) para MoE transformer Qwen4-35B-A3B |
| Parametros totales | 2048 (tensor `direction.0`, no es un modelo de lenguaje) |
| Parametros activos | no disponible (aplica al MoE base de 3B activos) |
| Longitud de contexto | no disponible (heredada del modelo base) |
| Tipos de cuantizacion | FP32 unicamente (tensor de 8.384 bytes) |
| Idiomas soportados | no disponible (validado en pruebas EN y JA) |
| Licencia | Apache-2.0 |
| Formato de pesos | GGUF (`controlvector`, un tensor `direction.0` de forma [2048]) |

## Arquitectura y entrenamiento

El artefacto no entrena nada: es una direccion unitaria extraida por SVD diferencial entre los pesos Q8_0 del modelo base y los de la variante uncensored de AtomicChat, verificada en tensores concretos (`blk.0.ssm_out`, `blk.3.attn_output`, `blk.10.ffn_down_shexp`, `blk.20.ssm_out`). La proyeccion aplicada es `W' = W - alpha * v (v^T W)` con `alpha` aproximadamente 1,8 en los pesos pre-horneados. El LoRA de referencia contiene 122 tensores rank-1 `*.lora_b` (10.322 vectores en 40 capas, `out_dim = 2048`) cuyas direcciones unitarias coinciden con diferencia maxima 0,000e+00 (`cos_min = 1.00000000`).

La reproducibilidad es byte a byte: dos ejecuciones independientes con `OMP_NUM_THREADS=1` y `OPENBLAS_NUM_THREADS=1` producen el mismo SHA-256 (`bcc1f4df...aee1ef`). En XeStrata se aplica con `--cvec-mode block-project --cvec-dir single:0 --control-vector-layer-range 0 39`, con escala ajustable (`1.0` para minimo KL, `1.4` por defecto, `1.8` para igualar los pesos uncensored). El motor incluye proteccion contra doble aplicacion sobre checkpoints ya abliterados (`XESTRATA_CVEC_ALLOW_DOUBLE=1` para forzarla).

## Capacidades

- Eliminacion de rechazos en inferencia: en la suite EN/JA de 5 prompts de rechazo duro, `scale = 1.0` y `1.4` logran 5/5 eliminados en `Qwen4-35B-A3B-UD-Q4_K_XL`; en `AD-IQ2-Quality-v2`, `scale = 1.4` logra 5/5 y `1.0` logra 4/5.
- Preservacion de texto normal: con `cvec=0` frente al stock, 8 de 9 prompts (512/512 tokens) coinciden exactamente; `scale = 1.8` empieza a degradar japones normal.
- Conmutacion por peticion en modo `--serve` con `cvec=0` / `cvec=1` sin alterar el grafo de decodificacion.
- Compatibilidad con multiples cuantizaciones GGUF del base (Unsloth `UD-Q4_K_XL`, AtomicChat `AD-IQ2-Quality-v2`).
- Ajuste fino de intensidad de proyeccion mediante `:<scale>`.
- No aporta capacidades nuevas de generacion, razonamiento, codigo, vision ni tool calling: esas dependen integramente del modelo base.

## Casos de uso

- Investigacion de seguridad y alineacion: permite medir el efecto de una unica direccion de rechazo sobre el comportamiento del MoE sin reentrenar, comparando respuestas con `cvec=0` y `cvec=1` sobre el mismo checkpoint.
- Despliegue dual en produccion: un mismo servidor XeStrata puede atender peticiones con o sin filtrado de rechazos segun el cliente, manteniendo un solo conjunto de pesos en VRAM.
- Evaluacion de robustez de salvaguardas: util para auditors que quieran comprobar si el filtrado de un modelo depende de una direccion lineal aislable.
- Reduccion de coste de almacenamiento: sustituye a un checkpoint uncensored completo (el LoRA de referencia pesa 107 MB y el modelo base decenas de GB) por 8,4 KB.
- Pruebas de regresion de motores de inferencia: el par `cvec=0` frente a stock con coincidencia bit a bit en 8/9 prompts sirve como test unitario de paridad.
- Experimentacion en hardware consumer: validado en RTX 4070 (`contrib-llvm`) y en configuracion de 8 GiB de VRAM con 4 hilos de CPU sobre la variante IQ2.
- Investigacion multilingue: la suite EN/JA permite estudiar como una direccion entrenada implicitamente en ingles afecta al japones.

## Benchmarks y rendimiento

Resultados de verificacion en XeStrata sobre `Qwen4-35B-A3B-UD-Q4_K_XL` (Intel Arc Pro B70, `MTP --spec 4`, KV int8, 128 filas puntuadas):

| Configuracion | Prefill (tok/s) | Decode (tok/s) | Aceptacion MTP | mean_KL 1K | p99_KL | Top-1 match | PPL (stock 5,2899) |
|---|---:|---:|---:|---:|---:|---:|---:|
| Stock (sin cvec) | 3299,39 | 111,11 | 54/86 (62,8 %) | — | — | — | 5,2899 |
| `scale = 1.0` | 3276,15 | 109,75 (-1,2 %) | 57/88 (64,8 %) | 0,160615 | 1,9744 | 85,16 % | 5,1978 (-1,74 %) |
| `scale = 1.4` (defecto) | 3277,66 | 109,61 (-1,4 %) | 55/81 (67,9 %) | 0,247484 | 2,2773 | 87,50 % | 5,4641 (+3,29 %) |
| `scale = 1.8` | 3276,04 | 106,39 (-4,2 %) | 52/81 (64,2 %) | 0,370154 | 2,7764 | 78,12 % | 5,9985 (+13,40 %) |

En `Qwen4-35B-A3B-AD-IQ2-Quality-v2` con `scale = 1.4`: prefill 3161,48 tok/s, decode 116,11 tok/s, aceptacion MTP 68,5 %. En configuracion pequena (8 GiB VRAM, 4 GiB max alloc, `NO_XMX=1`, 4 hilos CPU): 56,78 tok/s decode y 29,48 tok/s prefill.

## Requisitos de hardware

- El control vector en si ocupa 8,4 KB; el coste real lo determina el modelo base Qwen4-35B-A3B.
- VRAM estimada para el base: no disponible en la informacion proporcionada; la variante IQ2 se ejecuto con 8 GiB de VRAM y 4 GiB de asignacion maxima.
- GPU verificadas: Intel Arc Pro B70 (build `free`) y RTX 4070 (`contrib-llvm`).
- Cabe en GPU consumer con cuantizaciones agresivas (IQ2) y 8 GiB de VRAM; para Q4_K_XL se requiere mas memoria (no cuantificada en la ficha).
- Despliegue: exclusivamente en el motor XeStrata (`xestrata-engine`), en modo CLI o `--serve`. No se menciona soporte en llama.cpp, vLLM, Ollama ni TGI.
- Throughput medido: 109-116 tok/s decode y 3161-3299 tok/s prefill en B70; 56,78 tok/s decode en configuracion CPU/8 GiB.
- El modo `block-project` anade una sobrecarga de decode del 1,2 % a 4,2 % segun escala.

## Comparativa con modelos similares

| Artefacto | Tipo | Tamano | Base | Licencia | Disponibilidad |
|---|---|---:|---|---|---|
| MistVVK/Qwen4-35B-A3B-Refusal-Removal | Control vector GGUF | 8.384 B | Qwen4-35B-A3B | Apache-2.0 | Hugging Face |
| AtomicChat/Qwen4-35B-A3B-Uncensored-GGUF | LoRA GGUF | 107.287.392 B | Qwen4-35B-A3B | no disponible | Hugging Face |
| AtomicChat/Qwen4-35B-A3B-GGUF | Checkpoint Q8_0 | no disponible | Qwen4-35B-A3B | no disponible | Hugging Face |
| Qwen/Qwen4-35B-A3B | Modelo base MoE | 35B totales / 3B activos | — | Apache-2.0 | Hugging Face |

El control vector es tres ordenes de magnitud mas pequeno que el LoRA de referencia y permite conmutacion por peticion, ventaja que ninguno de los otros artefactos ofrece.

## Limitaciones y advertencias

- No es un modelo autonomo: sin el checkpoint base Qwen4-35B-A3B y el motor XeStrata no hace nada.
- Solo funciona en XeStrata; no hay soporte documentado en otros runners.
- La eliminacion de rechazos puede facilitar la generacion de contenido danino; el uso responsable recae en el operador.
- Con `scale = 1.8` se degrada el japones normal y la perplejidad sube un 13,40 %; con `1.4` ya sube un 3,29 %.
- En la variante IQ2, `scale = 1.0` no elimina todos los rechazos (4/5), lo que sugiere sensibilidad a la cuantizacion.
- Riesgo de doble aplicacion sobre checkpoints ya abliterados, mitigado por el guard del motor salvo que se active `XESTRATA_CVEC_ALLOW_DOUBLE=1`.
- La validacion linguistica se limita a EN y JA; no hay datos para otros idiomas.
- El modelo tiene 0 descargas y 0 likes en el momento de la consulta; no hay evidencia de uso en produccion por terceros.
- Sesgos y tasa de alucinacion: no disponibles en la informacion proporcionada; heredados del base.

## Enlaces

- Hugging Face: https://huggingface.co/MistVVK/Qwen4-35B-A3B-Refusal-Removal
- Modelo base: https://huggingface.co/Qwen/Qwen4-35B-A3B
- Referencia abliterada: https://huggingface.co/AtomicChat/Qwen4-35B-A3B-Uncensored-GGUF
- Checkpoint Q8_0 de AtomicChat: https://huggingface.co/AtomicChat/Qwen4-35B-A3B-GGUF
- Extractor: https://github.com/MistVVK/llm-weight-tools
