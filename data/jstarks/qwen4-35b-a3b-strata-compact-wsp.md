# jstarks/Qwen4-35B-A3B-Strata-Compact-WSP

## Resumen
Qwen4-35B-A3B-Strata-Compact-WSP es un paquete de pesos en formato GGUF publicado por el usuario jstarks, derivado del modelo base `strata-engine/Qwen4-35B-A3B-Strata` (variante "Compact") y distribuido bajo licencia Apache 2.0. No es un modelo entrenado desde cero, sino una adaptación mediante weight-space programming (WSP) que incluye un control vector (`qwen4_compact_wsp_v2_cvec.gguf`) pensado para modular el comportamiento del modelo base en tareas de tool calling, razonamiento y seguimiento de instrucciones. El autor lo presenta acompañado de un informe reproducible de evaluaciones con EvalScope sobre una RTX 4070 Ti de 12 GB.

El interés del paquete radica en que documenta ajustes de runtime y vectores de control residuales que permiten mejorar el rendimiento en conjuntos concretos sin reentrenar. Por ejemplo, el autor reporta que pasar de `effort=high, mtp=on` a `effort=low, thinking=on, mtp=off, loop=off` mantiene HumanEval+ y GSM8K en el 96,00 % y el 98,00 %, respectivamente, mientras sube MMLU-Pro (?) —no disponible en la información— y eleva BFCL v3 de 73,53 % a 76,47 % y MuSR de 56,67 % a 65,00 %. El control vector añadido lleva BFCL v3 hasta el 77,94 %.

El identificador incluye "35B-A3B", lo que sugiere una arquitectura de mezcla de expertos con unos 35 000 millones de parámetros totales y unos 3000 millones activos, pero la información disponible no verifica ese dato ni el tamaño exacto del repositorio (0,0 GB). La model card tampoco detalla la arquitectura interna, los idiomas soportados ni el contexto nativo del modelo base; solo describe el entorno de ejecución empleado en las pruebas, con 16 384 tokens de contexto.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | no disponible (el nombre sugiere MoE; sin confirmar en la información) |
| Parametros totales | no disponible (el nombre del identificador indica 35B; no verificado) |
| Parametros activos | no disponible (el nombre del identificador indica A3B; no verificado) |
| Longitud de contexto | 16 384 tokens en la configuración de evaluación del autor (contexto nativo del modelo base no disponible) |
| Tipos de cuantizacion | cuantizaciones GGUF; el paquete incluye PLE-Q4.gguf y un control vector en formato GGUF F32; el resto de niveles no disponibles |
| Idiomas soportados | no disponibles |
| Licencia | Apache 2.0 |
| Formato de pesos | GGUF (control vector y PLE); pesos principales según el paquete Strata del modelo base |

## Arquitectura y entrenamiento
La información disponible no describe la arquitectura del modelo base más allá de su nombre (`Qwen4-35B-A3B-Strata`), que apunta a una familia Qwen 4 con mezcla de expertos y aproximadamente 35 000 millones de parámetros totales y 3000 millones activos. El paquete publicado no es un reentrenamiento: es una adaptación mediante weight-space programming que añade un vector de control residual (`qwen4_compact_wsp_v2_cvec.gguf`, 329 632 bytes, espacio residual de 2048 dimensiones, capas 16 a 35 con taper coseno). El vector se sintetizó en 1,32 segundos a partir de conjuntos curados de tokens (64 positivos con 33 términos, 49 negativos con 26 términos y 93 anclas con 52 términos) y se proyectó sobre el espacio nulo de los routers MoE de cada capa para evitar fugas.

El informe del autor indica que el motor Strata `q4_lite` (CUDA 0.1.94, CLI 0.2.44) no soporta `--lora`, pero sí vectores de control en formato llama.cpp mediante `--control-vector-scaled`, `--control-vector-layer-range` y `--cvec-mode`, compatibles con CUDA graphs y con conmutación por petición (`cvec=0|1`) en modo servidor. Las pruebas de ortogonalidad reportan una fuga máxima de ancla de 1,86e-16 y de router de 2,46e-16 tras proyección SVD.

## Capacidades
- Generación de texto y razonamiento en modo "thinking" configurable (activado o desactivado por runtime).
- Tool calling y function calling, evaluados con BFCL v3 (subconjuntos MULTI_TURN y LIVE).
- Resolución de problemas matemáticos y de código, evaluados con GSM8K, MATH-500, HumanEval+ y MBPP+.
- Seguimiento de instrucciones, evaluado con IFEval e IFBench.
- Razonamiento multi-paso, evaluado con MuSR (subconjunto objetivo).
- Capacidades multilingües: no disponibles en la información.
- Visión, audio u otras modalidades: no disponibles.
- Ajuste de comportamiento en tiempo de ejecución mediante vectores de control (WSP v2) y parámetros de esfuerzo (`effort=low|high|off`), modo MTP y modo loop.

## Casos de uso
- Atención al cliente con herramientas externas: el modelo puede integrarse en un servidor Strata con conmutación de control vector por petición (`cvec=1`) para sesiones que requieran invocar APIs, aprovechando la mejora reportada en BFCL v3 (77,94 % con el vector a escala 0,10).
- Generación de código en pipelines de CI/CD: con HumanEval+ al 96,00 % y MBPP+ al 82,00 % en las pruebas del autor, es adecuado para sugerencias de código y tests automáticos en entornos con GPU de 12 GB.
- Automatización de tareas matemáticas y educativas: GSM8K al 98,00 % y MATH-500 al 90,12 % permiten usarlo en resolución de problemas con verificación paso a paso.
- Agentes multi-paso con seguimiento estricto de formato: la configuración `effort=off, thinking=off, mtp=off` reporta IFEval al 75,00 % con 132,73 tok/s y 2,7 veces menos tokens de salida, útil para salidas estructuradas en producción.
- Evaluación y benchmarking reproducible: el paquete incluye resultados de EvalScope sobre 728 tareas y barridos de escala, lo que facilita la comparación controlada de configuraciones de runtime en laboratorios con GPU consumer.
- Despliegue en estaciones de trabajo con GPU de 12 GB: el pack Compact ocupa 11,49 GB de VRAM y permite ejecutar un modelo de la clase 35B-A3B en una RTX 4070 Ti, escenario típico de prototipado en local.

## Benchmarks y rendimiento
El autor publica una evaluación de 10 benchmarks con EvalScope (728 tareas, `effort=high, mtp=on, loop=off`, temperatura 0,0, errores 0):

| Benchmark | Split evaluado | Puntuación | tok/s | Tokens de salida |
|---|---|---:|---:|---:|
| gsm8k | 50/1319 | 98,00 % | 93,5 | 220 |
| humaneval_plus | 50/164 | 96,00 % | 79,8 | 619 |
| math_500 | 243/500 | 90,12 % | 71,1 | 1690 |
| mmlu_redux | 57/5700 | 85,96 % | 101,1 | 1267 |
| mbpp_plus | 50/378 | 82,00 % | 84,8 | 1454 |
| bfcl_v3 | 68/4441 | 73,53 % | 86,2 | 319 |
| ifeval | 60/541 | 70,00 % | 115,1 | 2091 |
| ifbench | 60/300 | 63,33 % | 103,4 | 3568 |
| musr | 60/756 | 56,67 % | 95,3 | 1243 |
| aime25 | 30/30 (completo) | 36,67 % | 68,2 | 5693 |
| Media de 10 benchmarks | 728 tareas | 75,23 % | — | — |

Resultados de los barridos de configuración más destacados según el autor:

| Configuración | bfcl_v3 (68) | ifeval (60) | musr (60) | Notas |
|---|---:|---:|---:|---|
| Baseline (`effort=high, mtp=on`) | 73,53 % | 70,00 % | 56,67 % | Referencia |
| `effort=low, thinking=on, mtp=off, loop=off` | 76,47 % | — | 65,00 % | Libera 0,38 GB de VRAM |
| Añadiendo WSP v2 escala 0,10 | 77,94 % | — | — | MULTI_TURN 37,50 % → 56,25 %; LIVE 83,33 % → 91,67 % |
| `effort=off, thinking=off, mtp=off` | — | 75,00 % | — | 132,73 tok/s; 773 tokens de salida frente a 2091 |

El autor indica una densidad de inteligencia de 6,55 puntos/GB sobre el pack de 11,49 GB de VRAM. No hay comparación directa con otros modelos en la información disponible.

## Requisitos de hardware
- VRAM: el pack Compact ocupa 11,49 GB; con el paquete completo en disco son 23,39 GB (PLE-Q4.gguf de 11,52 GB más MTP.strata de 0,38 GB).
- GPU empleada en las pruebas: NVIDIA RTX 4070 Ti de 12 282 MiB de VRAM; cabe en GPU consumer de 12 GB o más.
- GPUs recomendadas: no disponibles en la información; por tamaño y motor CUDA, encajan GPUs con al menos 12 GB.
- Motor de ejecución: Strata `q4_lite` con CLI 0.2.44; el control vector sigue el formato de llama.cpp, pero no se confirma soporte en vLLM, TGI, Ollama o llama.cpp estándar.
- Throughput reportado: entre 68 y 115 tok/s según el benchmark, y 132,73 tok/s en la configuración `effort=off, thinking=off`.
- Latencia no disponible.

## Comparativa con modelos similares

| Modelo | Parámetros | Contexto | Licencia | Disponibilidad | Notas |
|---|---|---|---|---|---|
| jstarks/Qwen4-35B-A3B-Strata-Compact-WSP | no disponible (identificador indica 35B-A3B) | 16 384 en pruebas | Apache 2.0 | 0 descargas, 0 likes | Adaptación WSP sobre modelo base |
| strata-engine/Qwen4-35B-A3B-Strata | no disponible | no disponible | no disponible | Modelo base en Hugging Face | Sin adaptación de control vector |
| Otras variantes Qwen4 de clase 35B-A3B | no disponible | no disponible | no disponible | No confirmado en la información | No se dispone de datos comparables |

No se han encontrado en la información proporcionada datos de otros modelos comparables con puntuaciones de benchmarks equiparables.

## Limitaciones y advertencias
- Los resultados de benchmarks provienen de conjuntos parciales (por ejemplo, 50 muestras en GSM8K o HumanEval+), por lo que las cifras no son directamente extrapolables a los conjuntos completos.
- El modelo base no está documentado en la información disponible: no se conocen arquitectura exacta, idiomas, ni contexto nativo.
- El paquete tiene 0 descargas y 0 likes, y no se han verificado los pesos del repositorio (tamaño 0,0 GB); el autor declara explícitamente que el recuento de parámetros del identificador no está verificado.
- Los vectores de control son específicos del motor Strata `q4_lite`; su portabilidad a otros runners no está confirmada.
- El comportamiento puede degradarse fuera de los conjuntos evaluados: el autor observa que desactivar el razonamiento mejora IFEval pero hunde IFBench (30,00 % frente a 63,33 %).
- Licencia Apache 2.0 permitida para uso comercial, con las obligaciones habituales de atribución y aviso.
- No hay datos sobre sesgos, alucinaciones ni rendimiento multilingüe.

## Enlaces
- Modelo en Hugging Face: https://huggingface.co/jstarks/Qwen4-35B-A3B-Strata-Compact-WSP
- Modelo base: https://huggingface.co/strata-engine/Qwen4-35B-A3B-Strata
