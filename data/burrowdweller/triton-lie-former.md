# burrowdweller/triton-lie-former

## Resumen

`triton-lie-former` es un backbone de secuencia causal experimental publicado por el usuario burrowdweller en Hugging Face. Propone una arquitectura hibrida que intercala atencion RoPE de ventana deslizante con una recurrencia no abeliana pura de cuaterniones sobre el grupo SO(4), implementada en kernels Triton fusionados que mantienen el estado de 4 dimensiones exclusivamente en registros SRAM de la GPU. Se evita materializar matrices de 4x4: cada rotacion se parametriza de forma cerrada mediante dos cuaterniones unitarios (q_L, q_R) en S^3 x S^3, lo que garantiza ortogonalidad exacta y determinante +1 sin usar `matrix_exp` ni la singularidad de Cayley.

Ademas incorpora una iteracion de Picard bilineal con realimentacion del estado, de modo que el estado vivo h_{t-1} entra en los generadores de cuaternion y de compuerta a traves de una lectura tipo SwiGLU con inicializacion a cero. El modelo no se distribuye con pesos preentrenados: el repositorio contiene codigo (PyTorch + Triton) y una bateria de experimentos controlados de hasta ~28 millones de parametros. La motivacion es doble: superar la limitacion de conmutatividad de las SSM diagonales (Mamba, GLA) para operaciones no abelianas como SWAP o ROTL, y permitir ramificaciones condicionales dependientes del estado (CSWAP) que un scan lineal no puede evaluar. Es relevante como referencia tecnica para quienes investigan alternativas a la atencion con extrapolacion de longitud y decodificacion O(1).

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Hibrida: atencion RoPE de ventana deslizante (W=128) + recurrencia no abeliana pura de cuaterniones sobre SO(4), con iteracion de Picard bilineal opcional (campo `nonlinear`) |
| Parametros totales | No disponible como modelo unico; configuraciones de referencia en los experimentos: 5.06M / 5.58M (~5M, 6 capas, d=256) y ~28M (8 capas, d=512) |
| Parametros activos | No aplica (no es MoE) |
| Longitud de contexto | Entrenado con L=512 en la configuracion de ~28M; evaluacion zero-shot hasta 2x y 4x (1024 y 2048). Ventana de atencion local de 128 tokens y estado recurrente de tamano fijo |
| Tipos de cuantizacion | No disponible (los kernels Triton trabajan en bf16/fp32; no se documentan formatos GGUF ni cuantizacion de pesos) |
| Idiomas soportados | No disponibles (los experimentos usan WikiText-2 byte-level, WikiText-103 con vocab de 4096 y codigo Python ASCII) |
| Licencia | MIT |
| Formato de pesos | Solo codigo PyTorch y kernels Triton; no se publican pesos entrenados |

## Arquitectura y entrenamiento

La arquitectura intercala atencion causal RoPE de ventana deslizante (ring KV de W=128) con capas de recurrencia SO(4). La parte recurrente usa dos cuaterniones unitarios (q_L, q_R) para representar cada R en SO(4) mediante la accion R(q_L, q_R) v = q_L (x) v (x) q_R, con det=+1 y ortogonalidad exactas y sin singularidad de Cayley. El kernel `triton_quat_so4_scan` fusiona el forward y el backward en SRAM, manteniendo el estado de 4 dimensiones y el adjunto en 4 registros fp32. La variante bilineal (`BilinearPicardSO4Layer`) realimenta h_{t-1} en los generadores a traves de una lectura SwiGLU con inicializacion a cero, se entrena con Picard truncado en paralelo total sobre GPU y se evalua con el kernel `triton_quat_so4_step` de coste O(1) por token.

El entrenamiento se realizo con optimizador Muon + AdamW en una unica RTX 4070 de 12 GB. Los experimentos de ~28M se entrenaron 2000 pasos a L=512 sobre WikiText-103 con vocabulario subword de 4096 y evaluaron zero-shot a 2x y 4x. Los experimentos de ~5M se entrenaron en 16 operaciones y se evaluaron zero-shot a 1x/2x/4x/8x (128 operaciones) en tres tareas: WikiText-2 byte PPL, ejecucion de codigo (CSWAP) y mundo de agentes de 7 variables. El model card advierte de que la conservacion convexa de la norma h_t = alpha_t R_t h_{t-1} + (1 - alpha_t) u_t con `alpha_bias <= 8.0` es critica: desacoplar la compuerta de escritura provoca deriva de norma O(L) a 8x, y fijar `alpha_bias = +10.5` inaniciona las compuertas de escritura. Tambien indica que con Python ASCII sin tokenizar (10-22 caracteres por linea) la variante `hybrid_diag` converge mas rapido a 3500 pasos (20.3% frente a 9.0% de `lie_v3_nl`), por lo que recomienda tokenizacion subword antes de esperar que las rotaciones SO(4) destaquen.

## Capacidades

- Modelado de lenguaje causal con PPL competitiva frente a transformador e hibridos diagonales en WikiText-103 (4096 vocab, ~28M).
- Extrapolacion de longitud sin reentrenar: PPL @ 2048 de 9.11 frente a 11.78 del transformador, con mejora monotona al alargar el contexto.
- Evaluacion secuencial exacta con coste O(1) por token mediante `set_exact_seq_eval(True)` y el kernel `triton_quat_so4_step`, sin error de truncacion de Picard.
- Composicion de operaciones no abelianas (SWAP, ROTL, intercambios multi-agente) a traves del estado de cuaterniones.
- Ramificacion condicional dependiente del estado (CSWAP) mediante la lectura bilineal de Picard, con precision exacta del 99.0% a 1x en la tarea de ejecucion de codigo.
- Seguimiento de estado en un mundo de agentes de 7 variables: 100.0% / 98.6% / 90.6% / 88.1% de precision exacta a 1x / 2x / 4x / 8x.
- Soporte de kernels Triton fusionados de forward + backward con paridad de gradiente <= 1.05e-5 respecto al scan chunked de PyTorch.
- No dispone de: tool calling, function calling, capacidades multimodales, audio, vision, modo thinking ni agentes multi-paso de proposito general. No hay informacion sobre capacidades multilingues.

## Casos de uso

- Investigacion en arquitecturas alternativas a la atencion: sirve como referencia reproducible con `verify_all.py` para evaluar como se comporta una recurrencia no abeliana SO(4) frente a SSM diagonales en extrapolacion de longitud. El codigo y los kernels Triton estan incluidos y bajo licencia MIT.
- Modelado de lenguaje de contexto largo en entornos con VRAM limitada: con cache O(1) (16.31 MB en la configuracion de ~28M) frente a 2048 MB de KV del transformador a L=8192, permite desplegar decodificacion autoregresiva hasta 8K tokens en GPUs consumer de 12 GB.
- Interpretacion de programas y verificacion de operaciones de permutacion: la precision del 99.0% en CSWAP a 1x hace viable usar el backbone como modulo para simulacion de circuitos o interpretes de lenguajes con registros conmutables, integrandolo en un pipeline de ejecucion simbolica.
- Simulacion de sistemas multi-agente: el estado de 4 dimensiones con realimentacion bilineal mantiene el 98.6% de precision exacta a 2x en el mundo de agentes de 7 variables, adecuado para entornos de investigacion que requieren seguir el estado de varios agentes con memoria de tamano fijo.
- Benchmarking de kernels personalizados en Triton: `triton_quat_so4_scan` consigue 161.5x de speedup sobre PyTorch eager chunked (0.415 ms frente a 67.014 ms) y 18.8x sobre `torch.compile`, con 151.5 MB de pico de VRAM frente a 591.7 MB; sirve como plantilla para escribir backward fusionados con paridad de gradiente verificada.
- Prototipado de modelos de ~5M a ~28M en una sola RTX 4070 12 GB: los experimentos documentados caben en 12 GB y se entrenan en minutos (145 s a 173 s para los modelos de ~5M, 2000 pasos para los de ~28M), lo que lo convierte en un banco de pruebas asequible para tesis y articulos.
- Evaluacion de extrapolacion zero-shot en pipelines de evaluacion existentes: al exponer una interfaz `LieFormerLM` compatible con PyTorch (`__call__` con tensor de ids y logits de salida), se puede integrar en un harness como lm-evaluation-harness escribiendo un adaptador ligero.

## Benchmarks y rendimiento

Microbenchmark de kernel (`B=64, L=256, Nb=64`, bf16 forward + backward):

| Implementacion | Latencia (fwd + bwd) | Speedup | Pico de VRAM | Paridad de gradiente |
|---|---:|---:|---:|---:|
| PyTorch eager chunked scan | 67.014 ms | 1.0x | 591.7 MB | referencia |
| `torch.compile` chunked scan | 7.809 ms | 8.6x | 558.4 MB | < 1e-5 |
| `triton_quat_so4_scan` (SRAM fusionado) | 0.415 ms | 161.5x (18.8x vs compile) | 151.5 MB (3.7x menos) | <= 1.05e-5 |

Decodificacion autoregresiva O(1) por token (`B=16`, ~28M, d=512, 8 capas, bf16):

| Contexto L | Transformer puro (8 KV globales) | Lie-Former v3 (O(1) + KV ring W=128) | Speedup | Ahorro de cache |
|---:|---|---|---:|---:|
| 256 | 1.43 ms (11,170 tok/s, 64.0 MB) | 3.10 ms (5,163 tok/s, 16.31 MB) | 0.46x | 3.9x |
| 1,024 | 1.47 ms (10,857 tok/s, 256.0 MB) | 2.97 ms (5,390 tok/s, 16.31 MB) | 0.50x | 15.7x |
| 4,096 | 2.99 ms (5,345 tok/s, 1,024.0 MB) | 2.91 ms (5,492 tok/s, 16.31 MB) | 1.03x | 62.8x |
| 8,192 | 5.53 ms (2,892 tok/s, 2,048.0 MB) | 3.04 ms (5,270 tok/s, 16.31 MB) | 1.82x | 125.5x |

Evaluacion de 3 pilares (~5M de parametros, 6 capas, d=256, entrenado en 16 operaciones y evaluado zero-shot en 1x / 2x / 4x / 8x = 128 operaciones):

| Modelo (~5M, 6L, d=256) | PPL byte WikiText-2 (tiempo) | Codigo ejecutable (CSWAP) exacto 1x/2x/4x/8x (var @ 8x) | Mundo de agentes (7 var) exacto 1x/2x/4x/8x (var @ 8x) |
|---|---:|---|---|
| `transformer` (4.81M, RoPE global) | 3.374 | 24.8 / 3.5 / 1.0 / 0.0% (20.9%) | 88.7 / 17.2 / 0.0 / 0.0% (35.3%) |
| `hybrid_diag_v2` (5.61M, WinAttn + DiagSSM MS) | 3.370 (159 s) | 40.8 / 7.0 / 2.5 / 3.3% (44.7%) | 97.1 / 47.1 / 28.7 / 21.5% (80.1%) |
| `lie_v3_quat` (5.06M, SO(4) puro en Triton) | 3.394 (145 s) | 63.1 / 12.3 / 7.0 / 7.6% (52.7%) | 99.6 / 70.1 / 58.2 / 51.0% (91.7%) |
| `lie_v3_nonlinear` (5.58M, Picard bilineal en Triton) | 3.373 (173 s) | 99.0 / 73.6 / 38.5 / 31.1% (69.4%) | 100.0 / 98.6 / 90.6 / 88.1% (98.2%) |

Subword WikiText-103 (~28M, vocab 4096, d=512, 8 capas, entrenado a L=512 y evaluado zero-shot a 2x y 4x):

| Modelo (~28M, 2000 pasos) | Throughput | PPL @ 512 (1x) | PPL @ 1024 (2x) | PPL @ 2048 (4x) |
|---|---:|---:|---:|---:|
| `transformer` (29.37M, 8 RoPE FlashAttn globales) | 97.8k tok/s | 8.83 | 8.93 | 11.78 (+2.95 de colapso) |
| `hybrid_diag` (27.02M, 4 WinAttn + 4 DiagSSM Triton) | 92.4k tok/s | 9.49 | 9.24 | 9.18 |
| `lie_v3_nl` (28.04M, 4 WinAttn + 4 Picard SO(4) Triton) | 73.7k tok/s | 9.46 | 9.27 | 9.11 (mejor, -2.67 frente al transformer) |

No se han publicado resultados de MMLU, HumanEval, GSM8K ni benchmarks estandar de evaluacion de LLM en la informacion disponible.

## Requisitos de hardware

- VRAM estimada para inferencia: no se documenta memoria de pesos; en decodificacion con la configuracion de ~28M la cache de estado es de 16.31 MB constante para B=16, frente a 2,048 MB del transformador a L=8192.
- Pico de VRAM en el microbenchmark de kernel (B=64, L=256, Nb=64, bf16): 151.5 MB con `triton_quat_so4_scan`, 558.4 MB con `torch.compile` y 591.7 MB con PyTorch eager.
- GPU de referencia: una unica RTX 4070 de 12 GB, con la que se entrenaron y evaluaron todas las configuraciones documentadas.
- GPU recomendadas: no disponibles para modelos mayores; los experimentos publicados caben en RTX 4070 12 GB. No hay informacion sobre A100, H100 ni otras GPU de datacenter.
- Cabe en GPU consumer: si, al menos hasta ~28M de parametros en RTX 4070 12 GB.
- Opciones de despliegue: PyTorch con kernels Triton (`triton_lie_former.LieFormerLM`), con modo de evaluacion secuencial exacta (`set_exact_seq_eval(True)`). No se documenta soporte de vLLM, llama.cpp, Ollama, TGI ni cuantizacion GGUF.
- Latencia y throughput estimados: en decodificacion bf16 con B=16 y ~28M, 5,163 tok/s a L=256, 5,390 tok/s a L=1024, 5,492 tok/s a L=4096 y 5,270 tok/s a L=8192; el throughput es practicamente constante con la longitud, mientras que el transformer cae de 11,170 a 2,892 tok/s. En entrenamiento a ~28M, `lie_v3_nl` logra 73.7k tok/s frente a 97.8k tok/s del transformer y 92.4k tok/s del hibrido diagonal.
- Requisito de software: kernels Triton, por lo que se necesita GPU NVIDIA con soporte de Triton; no hay informacion sobre ejecucion en CPU.

## Comparativa con modelos similares

La comparativa se realiza con las lineas base internas del propio model card y con las arquitecturas hibridas de la misma categoria (SSM/diagonal e hibridos atencion+SSM), porque no hay modelos externos con exactamente esta arquitectura cuaternionica.

| Criterio | `triton-lie-former` (lie_v3_nl) | Transformer RoPE global (~28M) | `hybrid_diag` (~27M) |
|---|---|---|---|
| Parametros | 28.04M (config. subword) / 5.58M (config. 5M) | 29.37M | 27.02M |
| Contexto evaluado | Zero-shot hasta 4x (2048) en subword; hasta 8x en tareas de 5M | 2048 (colapso de PPL a 4x) | 2048 |
| PPL subword WikiText-103 @ 2048 | 9.11 (mejor) | 11.78 | 9.18 |
| CSWAP exacto @ 8x (~5M) | 31.1% | 0.0% | 3.3% |
| Mundo de agentes exacto @ 8x (~5M) | 88.1% | 0.0% | 21.5% |
| Cache a L=8192 (B=16) | 16.31 MB | 2,048 MB | no disponible |
| Throughput de decodificacion a L=8192 | 5,270 tok/s | 2,892 tok/s | no disponible |
| Licencia | MIT | no disponible en el repositorio | no disponible en el repositorio |
| Disponibilidad | Codigo y kernels en HF; sin pesos preentrenados | Solo resultados comparativos en el model card | Solo resultados comparativos en el model card |

## Limitaciones y advertencias

- No se publican pesos entrenados: el repositorio contiene codigo y resultados de experimentos con modelos de ~5M y ~28M de parametros, no un modelo listo para produccion. Cualquier uso real exige entrenar desde cero.
- Sesgos: no hay informacion sobre composicion del dataset ni evaluacion de sesgos; los experimentos se limitan a WikiText-2 byte-level, WikiText-103 (vocab 4096) y codigo Python ASCII, por lo que el modelo heredaria los sesgos de esas fuentes.
- Riesgo de alucinacion: no evaluado; no hay benchmarks de tareas generativas abiertas ni de QA factual.
- Idiomas: no soportados de forma documentada; los datos de entrenamiento son en ingles y en codigo, por lo que el rendimiento en castellano no esta caracterizado.
- Sensibilidad del entrenamiento: el model card advierte de que la conservacion convexa de la norma de h_t con `alpha_bias <= 8.0` es critica; desacoplar la compuerta de escritura produce deriva de norma O(L) a 8x y fijar `alpha_bias = +10.5` inaniciona las compuertas de escritura. Los plazos y la calidad dependen de la tokenizacion: con Python ASCII sin tokenizar la variante SO(4) converge mas lento que el hibrido diagonal.
- Sin soporte de tool calling, agentes multi-paso, vision, audio ni modo thinking; la ausencia de procesador y de pipeline en Hugging Face confirma que no es un modelo desplegable directamente con pipelines estandar.
- Dependencia de Triton: la inferencia eficiente requiere GPU NVIDIA con Triton; no se documentan rutas de ejecucion en CPU ni en aceleradores no NVIDIA.
- Licencia MIT: permite uso comercial sin restricciones adicionales documentadas, pero al no haber pesos ni declaracion de procedencia de datos, no se puede verificar el cumplimiento de los terminos de los datasets subyacentes (WikiText-2/WikiText-103 tienen licencias propias).
- Rentabilidad de la ventana: por debajo de L=4096 la decodificacion O(1) es mas lenta que un transformer puro con KV global (0.46x-0.50x de speedup); solo a partir de ~4096-8192 el ahorro de cache (62.8x-125.5x) y la latencia compensan.
- Repositorio sin descargas ni likes (0/0) y creado el mismo dia de la consulta: no hay validacion independiente de los resultados más alla del script `verify_all.py` incluido por el autor.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/burrowdweller/triton-lie-former
- Repositorio de codigo fuente: no disponible como URL independiente en la informacion proporcionada (se menciona el script `verify_all.py` y el paquete `triton_lie_former`)
- Paper: no disponible
- Blog o demo: no disponible
- Otros enlaces relevantes: ninguno adicional proporcionado
