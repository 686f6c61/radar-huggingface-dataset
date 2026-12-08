# ahrazzle/Silqing

## Resumen

Silqing (publicado también como SilInkling 1.0) es un motor de inferencia bare-metal y una distribución cuantizada del modelo `thinkingmachines/Inkling-2-Mini`, desarrollado por Moissanite Labs / Foundation-0 bajo el identificador `ahrazzle`. No se trata de un modelo nuevo entrenado desde cero, sino de un artefacto de despliegue: un binario `.slqi` de 12,07 GB junto con kernels CUDA compilados para `sm_86` y rutas híbridas AVX-512, empaquetados en un repositorio de 12,1 GB con licencia Apache 2.0 heredada del modelo base.

El modelo subyacente es un transformer MoE de 26,39B parámetros totales (26,07B en la torre de texto) con 5,35B parámetros activos bajo `K=3`, 24 capas físicas con un núcleo recurrente de 12 capas (L6..17) y 128 expertos enrutados por capa con top-8. La propuesta de Silqing es ejecutar ese modelo en hardware de consumo (una RTX 3080 Laptop de 8 GB junto a un Intel Core i9-11900H) dentro de 6,179 GiB de VRAM estática y sin asignación dinámica, aplicando cuantización de retícula (`lattice-quantization`) a 3,125 bpw y 4,5 bpw según el bloque de capas.

Su relevancia actual reside en la ingeniería de sistemas: paridad numérica FP32 verificada, compilación sin spill de registros, deduplicación SECDED y una política de evicción ClassLRU con prefetch que reduce los swaps un 96,22 % frente a una LRU filtrada. Es material de interés para quienes investigan inferencia de MoE en el borde, no para quienes buscan un modelo con benchmarks de calidad publicados.

## Especificaciones técnicas

| Parámetro | Valor |
|---|---|
| Arquitectura | Transformer MoE con núcleo recurrente de 12 capas (L6..17), 24 capas físicas, 128 expertos enrutados por capa con top-8 |
| Parámetros totales | 26,39B (26,07B en la torre de texto) |
| Parámetros activos | 5,35B con `K=3` |
| Longitud de contexto | no disponible (la model card no declara la ventana del modelo base) |
| Tipos de cuantización | Retícula A16 (`a16-lattice`), 3,125 bpw con grupo `g=128` en L0..19, 4,5 bpw con `g=32` en L20..23 y `lm_head`, 168 tensores del núcleo recurrente en BF16 sin cuantizar; formato propietario `.slqi` |
| Idiomas soportados | Inglés (`en`) |
| Licencia | Apache 2.0 (heredada de `thinkingmachines/Inkling-2-Mini`) |
| Formato de pesos | `.slqi` (binario empaquetado propio), más kernels CUDA `.so`; no se publican safetensors ni GGUF |

## Arquitectura y entrenamiento

El modelo base es un MoE disperso con enrutamiento top-8 sobre 128 expertos por capa y una estructura poco habitual: de las 24 capas físicas, las capas L6 a L17 forman un núcleo recurrente que se reejecuta en bucle, de modo que la profundidad efectiva de cómputo excede la profundidad física. Silqing no modifica los pesos en su semántica, pero sí su representación: aplica cuantización de retícula con escalado Hadamard por bloques (`block-hadamard`) y decodificación entera exacta post-MMA con escalado FP32, lo que permite GEMMs cuantizados que preservan la paridad numérica con el modelo en BF16/FP32.

No se dispone de información sobre el dataset de entrenamiento, el número de tokens, la composición de la mezcla ni las etapas de alineación (RLHF/DPO) del modelo base. La contribución técnica documentada es enteramente de inferencia: kernels CUDA `sm_86` compilados con `nvcc -O3 --Werror all-warnings` que caben en 48 registros con 0 bytes de spill y 0 instrucciones `LDL`/`STL` en SASS; MMA `mma.sync.aligned.m16n8k16` con Split-K dual sobre pares BF16 para `wo_ud`; reducción canónica `tree_reduce_128` con 0 ULP; protección SECDED con `VPOPCNTDQ` en AVX-512; y un mecanismo `collapse_kv_1pass` con arnés A/B en vivo. Se documentan también rutas de ejecución en frío escalar para `B=1` con diferencia cross-ISA de 0.0 sobre INT8 con signo completo.

## Capacidades

- Generación de texto en inglés, heredada de la torre de texto de Inkling-2-Mini.
- Razonamiento multi-paso mediante el núcleo recurrente de 12 capas y el enrutamiento top-8 sobre 128 expertos.
- Ejecución con lote dinámico: `B=1`, `B=2` (con Split-KV hasta `seq_pos=0..259`) y `B=16` (hasta `seq_pos=0..7` verificado).
- Modos de decodificación con distinto número de expertos activos: `K=1`, `K=3` y modo Adaptive (media `K=2,011` en la prueba held-out).
- Ejecución híbrida GPU + CPU con reparto configurable (`cpu_share`) y offload de expertos fríos.
- Prefetch y evicción de expertos con ClassLRU `CRF(128)` e histéresis `HYST_2`, con 95,07 % de tasa de acierto y 89,67 % de recall de prefetch.
- Detección y contención de fallos: traps en runtime para DED de GPU, canario IRIS y DED de lote frío en AVX-512.
- No se documenta soporte de tool calling, function calling, visión, audio ni otras modalidades.

## Casos de uso

- Inferencia de un MoE de 26B en una GPU de portátil: el caso de diseño explícito. Con 6,179 GiB de VRAM estática y offload a CPU vía AVX-512, permite servir Inkling-2-Mini en una RTX 3080 Laptop sin swapping del asignador y con latencias de 46,38 tok/s (`B=1 K=3`).
- Servicio por lotes en un único nodo: con `B=16 K=3` alcanza 144,13 tok/s y 1,947 tok/J, adecuado para generación por lotes de documentación o resúmenes donde la eficiencia energética importa.
- Investigación en cuantización de retícula: el binario `.slqi` con 3,125 bpw y 4,5 bpw y su arnés de paridad FP32 sirven como banco de pruebas reproducible para comparar esquemas de cuantización post-entrenamiento sobre un MoE real.
- Validación de kernels CUDA `sm_86`: los 39 kernels principales y 135 compartidos, con 0 spill y 0 `LDL`/`STL`, son un artefacto de referencia para verificar compiladores y comprobar límites de registros.
- Estudio de políticas de caché de expertos: la comparación documentada entre ClassLRU `CRF(128)`, LRU filtrada y LRU de 1 hit (720 swaps frente a 19.030 y 23.972) permite evaluar estrategias de prefetch en modelos dispersos con memoria limitada.
- Auditoría de tolerancia a fallos en inferencia: los traps SECDED/IRIS y el watchdog de `step()` con propagación de lote frío permiten probar el comportamiento fail-closed de un motor ante errores de bit en GPU y CPU.
- Despliegue en entornos con requisitos de reproducibilidad numérica: la paridad de 9,06e-6 en `B=1` y la divergencia acotada de `collapse_kv_1pass` (1,61e-4 por paso) hacen viable usar el motor en pruebas de regresión numérica de modelos cuantizados.

## Benchmarks y rendimiento

Los datos publicados son de rendimiento de sistema e integridad numérica, no de calidad de modelo. No se han publicado resultados de benchmarks de calidad (MMLU, HumanEval, GSM8K) en la información disponible; la única referencia a GSM8K es una métrica de NLL (`K=4` GSM8K NLL 1,3874 frente a 1,2832 de la línea base Form A), no una puntuación de exactitud.

| Métrica | Resultado | Condiciones |
|---|---|---|
| Throughput | 46,38 tok/s | `B=1`, `K=3`, 1,653 J/tok |
| Throughput | 60,93 tok/s | `B=1`, modo Adaptive (2,024x sobre V1) |
| Throughput | 85,60 tok/s | `B=1`, `K=1` |
| Throughput | 144,13 tok/s | `B=16`, `K=3`, 0,514 J/tok, 1,947 tok/J |
| Aceleración frente a Form A | 12,85x | `B=1 K=3` frente a 3,608 tok/s |
| Paridad FP32 | 9,06e-6 | `B=1` |
| Paridad FP32 | 2,35e-4 | `B=16`, `seq_pos=0` (mejora del 59,1 % frente a V1) |
| Paridad FP32 | 3,81e-5 | `B=16`, `seq_pos=0..7`, 16/16 top-1 |
| Split-KV | 1,06e-3, `cos_min=0,99999994` | `B=2`, `seq_pos=0..259` |
| Divergencia `collapse_kv_1pass` | 1,61e-4 por paso / 4,44 en secuencia de 4 tokens | Umbral declarado 1e-5 |
| Reducción de swaps | 96,22 % | 720 frente a 19.030 de LRU filtrada |
| Tasa de acierto de caché | 95,07 % | ClassLRU `CRF(128)` |
| Recall de prefetch | 89,67 % | — |
| Cold stall | 31,65 % | Objetivo <= 35 % |
| Deriva Adaptive en held-out | +0,7237 con `mean_k=2,011` | WT2 |

Hardware de medida: RTX 3080 Laptop GPU + Intel Core i9-11900H.

## Requisitos de hardware

- VRAM: 6,179 GiB estáticos, con 0 bytes de asignación dinámica. El repositorio completo ocupa 12,1 GB en disco.
- GPU recomendadas: el motor está compilado exclusivamente para `sm_86`, es decir, Ampere de consumo (RTX 3060, 3070, 3080, 3090) y A10/A40. No se documentan binarios para `sm_80` (A100), `sm_90` (H100) ni arquitecturas anteriores.
- CPU: se requiere soporte AVX-512 para la ruta híbrida, lo que limita la elección a Intel de 11ª generación en adelante (el i9-11900H es la referencia) y servidores Xeon escalables; no se contempla ruta ARM ni AVX2.
- Cabe en GPU de consumo: sí, con la salvedad de que necesita el offload a CPU AVX-512 para los expertos fríos; no se documenta una ruta solo-GPU.
- Despliegue: exclusivamente mediante el motor propio del repositorio (librería `custom-cuda`). No hay soporte de vLLM, llama.cpp, Ollama ni TGI, dado que el formato `.slqi` es propietario.
- Latencias y límites: los topes declarados de la plataforma son 220 tok/s para `B=16 K=3` (alcanzados 144,13) y 100 tok/s para `B=1 K=1` (alcanzados 85,60), lo que indica que el motor opera al 65-86 % del techo físico de banda y TDP del portátil de referencia.

## Comparativa con modelos similares

No se dispone de datos de benchmarks de calidad que permitan comparar a Silqing con alternativas de la misma categoría. La comparación viable es de formato y despliegue:

| Aspecto | Silqing (SilInkling 1.0) | Inkling-2-Mini (base) | Cuantizaciones GGUF/AWQ típicas |
|---|---|---|---|
| Naturaleza | Motor + pesos cuantizados | Modelo original | Pesos cuantizados |
| Parámetros | 26,39B totales / 5,35B activos | 26,39B totales / 5,35B activos | Depende del modelo |
| Formato | `.slqi` propietario + kernels `.so` | safetensors (presumible) | GGUF, safetensors |
| Hardware objetivo | `sm_86` + AVX-512 | Amplio | Amplio |
| VRAM en el caso documentado | 6,179 GiB | no disponible | Variable |
| Licencia | Apache 2.0 | Apache 2.0 | Variable |
| Rendimiento de calidad | no disponible | no disponible | no disponible |

## Limitaciones y advertencias

- No hay benchmarks de calidad publicados: no es posible afirmar nada sobre la precisión del modelo en tareas downstream, y la única métrica de NLL disponible (GSM8K `K=4`) empeora frente a la línea base Form A (1,3874 frente a 1,2832).
- La licencia Apache 2.0 se hereda del modelo base; conviene verificar el fichero LICENSE original antes de uso comercial, ya que la model card enlaza al repositorio de Thinking Machines.
- Idioma: solo inglés declarado. No hay evidencia de capacidades multilingües y el castellano no está soportado de forma verificada.
- Formato cerrado: `.slqi` no es compatible con el ecosistema estándar (safetensors, GGUF). Migrar los pesos a otro runtime requiere trabajo de conversión no documentado.
- Dependencia dura de hardware: `sm_86` y AVX-512. En A100, H100, GPUs AMD o CPUs sin AVX-512 el motor no es ejecutable según la documentación.
- Riesgo de alucinación: no evaluado ni documentado; al ser un modelo de 26B sin datos de alineación publicados, debe asumirse el riesgo habitual y aplicar verificación externa en producción.
- Sesgos: no documentados. No hay evaluación de sesgos demográficos, toxicidad ni robustez adversarial.
- Deriva en modo Adaptive: la prueba held-out WT2 reporta +0,7237 con `mean_k=2,011`, lo que indica que el modo adaptativo se desvía del comportamiento de referencia; el autor lo declara explícitamente como no conforme al umbral.
- Divergencia de `collapse_kv_1pass`: 1,61e-4 por paso supera el umbral declarado de 1e-5, y en secuencias de 4 tokens la divergencia acumulada es de 4,44. No es apto para escenarios que exijan determinismo estricto paso a paso.
- Madurez: 374 descargas y 1 like en el momento de la consulta; el proyecto se apoya en un stack propio (`custom-cuda`) con superficie de mantenimiento reducida y sin comunidad amplia.
- Las cifras de rendimiento proceden de un único portátil (RTX 3080 Laptop + i9-11900H) y no deben extrapolarse sin medición propia.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/ahrazzle/Silqing
- Versión previa SilInkling 1.0: https://huggingface.co/ahrazzle/SilInkling-1.0
- Colección "Best in Class (Custom Stack)": https://huggingface.co/collections/ahrazzle/best-in-class-custom-stack-6b09fd348ec8b911eb469008
- Repositorio GitHub: https://github.com/Moissanite-Labs/silqing
- Modelo base Inkling-2-Mini: https://huggingface.co/thinkingmachines/Inkling-2-Mini
- Licencia del modelo base: https://huggingface.co/thinkingmachines/Inkling-2-Mini/blob/main/LICENSE
