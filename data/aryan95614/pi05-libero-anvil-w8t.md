# Aryan95614/pi05-libero-anvil-w8t

## Resumen

`pi05-libero-anvil-w8t` es un checkpoint cuantizado a int8 (esquema W8A8) del modelo visión-lenguaje-acción (VLA) `lerobot/pi05_libero_finetuned`, un fine-tuning de π0.5 de Physical Intelligence sobre LIBERO. Lo publica el autor Aryan95614 como artefacto listo para ejecutarse con su runtime propio `anvil-rt`, escrito en Rust y CUDA, cuyo objetivo es la inferencia robótica en tiempo real sin dependencias de Python.

El modelo conserva la arquitectura del π0.5 original: un VLM PaliGemma 2B con vision encoder SigLIP-So400m/14 de 18 capas, más un experto de acciones de 300M parámetros basado en flow matching. El total de parámetros asciende a 3.371.149.568 (aproximadamente 3,3B). La innovación del checkpoint es la cuantización con rotación offline de Walsh-Hadamard (bloques de 128) aplicada a las capas lineales del VLM, manteniendo el experto de acciones en bf16 sin cuantizar.

Su relevancia práctica es la ejecución en hardware de borde: el autor reporta 323,4 ms de latencia p50 en una Jetson Orin Nano Super de 8 GB con dos cámaras, frente a los 81.000 ms (swap a SSD) del π0.5 en bf16 con tres cámaras y 10 pasos. El repo ocupa 4,4 GB y la licencia es Gemma, heredada del modelo base.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | VLA: VLM PaliGemma 2B (SigLIP-So400m/14 + 18 capas transformer) + experto de acciones flow matching de 300M |
| Parametros totales | 3.371.149.568 (3,3B) |
| Parametros activos | no disponible (no es MoE) |
| Longitud de contexto | no disponible |
| Tipos de cuantizacion | int8 simetrico W8A8 con rotacion Walsh-Hadamard H_128 por bloques de 128 y escalas f32 por grupo; experto de acciones en bf16 |
| Idiomas soportados | no disponible (modelo orientado a robótica, no a texto general) |
| Licencia | Gemma Terms of Use (derivado de PaliGemma/Gemma) |
| Formato de pesos | safetensors (formato propietario `.rqt` / `.rscale_t` para el runtime anvil-rt) |

## Arquitectura y entrenamiento

El modelo base π0.5 combina un VLM PaliGemma 2B (vision encoder SigLIP-So400m/14 más 18 capas de transformer de lenguaje) con un experto de acciones de 300M parámetros entrenado mediante flow matching. La inferencia de acciones se realiza con integración de Euler: 5 pasos en la variante anvil-rt (76,9 ms) o 10 pasos en el π0.5 original (148,4 ms). El checkpoint no ha sido reentrenado: es una conversión cuantizada del fine-tuning LIBERO de LeRobot.

La contribución técnica del checkpoint es la cuantización W8T (`brain-w8t-rot`): las capas lineales del VLM se rotan offline con una transformada de Walsh-Hadamard normalizada de 128 puntos, se cuantizan a int8 simétrico con escalas f32 por grupo de 128 y se almacenan pretranspuestas. En tiempo de ejecución, `anvil-rt` fusiona la mariposa de Hadamard de 7 etapas (2 en registros por hilo, 5 mediante `__shfl_xor_sync` a través del warp) dentro de los epílogos de RMSNorm y GeGLU, sin pasadas adicionales a memoria HBM. El autor reporta que esto reduce el error de cuantización del VLM 5,7 veces (de 0,0081 a 0,0014 de media en una rejilla de referencia de 6 frames LIBERO en f32), por debajo del ruido de bf16 (0,0042). El experto de acciones se mantiene en bf16 y se reproduce mediante un CUDA Graph capturado. El despacho de hardware se resuelve con una sonda de arranque de menos de 5 ms según la memoria compartida disponible.

## Capacidades

- Control robótico visión-lenguaje-acción: genera secuencias de acciones (chunks) a partir de observaciones visuales de hasta tres cámaras y una instrucción en lenguaje natural.
- Manipulación de precisión en entornos LIBERO: tareas de pick-and-place, apertura de cajones, uso de utensilios y manipulación de objetos articulados.
- Manipulación bimanual: evaluado en RoboTwin 2.0 con dos brazos.
- Ejecución en tiempo real en hardware de borde: latencias inferiores a 500 ms por chunk en Jetson Orin Nano Super.
- Despacho automático de kernels por hardware: variantes de 3 etapas (111 KB de shared memory) para Jetson sm_87, A100 y H100; variantes de 2 etapas (74 KB) para RTX 30xx/40xx/50xx y L4; gemelo CPU en Rust puro para Apple Silicon y hosts sin GPU.
- Soporte de tool calling / function calling: no disponible (modelo de robótica, no de texto conversacional).
- Soporte de agentes y razonamiento multi-paso: no disponible en el sentido de agentes de texto; el bucle de control es percepción-acción por chunk.
- Capacidades multilingües: no disponible.
- Capacidades especiales: integración con LeRobot mediante `AnvilPi05Policy` (drop-in), SDK de Python `anvil_rt`, y ejecución sin Python en el runtime nativo.

## Casos de uso

- Manipulación robótica en laboratorio con LIBERO: el modelo está fine-tuneado específicamente sobre este benchmark, por lo que sirve para reproducir y comparar experimentos de manipulación con una latencia de 323 ms por chunk en Jetson, sin necesidad de una estación de trabajo con GPU de datacenter.
- Despliegue en robots de bajo coste con Jetson Orin Nano Super: el pico de RAM unificada reportado es de 4.828 MiB, dejando unos 2,7 GiB libres en placas de 8 GB, lo que permite ejecutar el modelo junto con el resto de la pila robótica en la misma placa.
- Investigación en cuantización de VLA: el checkpoint permite medir el impacto de W8A8 con rotación Hadamard sobre la precisión de políticas robóticas, con paridad estadística reportada frente a bf16 (−0,05 pp en 1.936 pares).
- Manipulación bimanual en RoboTwin 2.0: el autor reporta 78,0% en dev frente a 72,0% del π0.5 original, lo que lo hace adecuado para prototipos de tareas con dos brazos.
- Evaluación comparativa de runtimes: sirve como banco de pruebas para comparar `anvil-rt` con cuBLAS int8 (13,59 ms frente a 14,50 ms por capa GEMM del VLM) y cuBLAS bf16 (19,00 ms) en el mismo hardware.
- Integración en pipelines LeRobot existentes: mediante `AnvilPi05Policy` se puede sustituir la política π0.5 original por esta versión cuantizada sin reescribir el código de entrenamiento o evaluación.
- Prototipado rápido en Colab o NVIDIA Brev: el autor proporciona un notebook de Colab y un launchable de Brev con GPU L4 para probar el modelo sin hardware propio.

## Benchmarks y rendimiento

| Benchmark / metrica | Anvil-1 (W8A8, 5 pasos) | π0.5 stock (bf16, 10 pasos) | Notas |
|---|---:|---:|---|
| Latencia Jetson Orin Nano 8 GB (2 cam) | 323,4 ms p50 / 327,8 ms p99 | 81.000 ms (3 cam, swap SSD) | n = 100 chunks; 5,87 J solo inferencia |
| Pico de RAM unificada en Jetson 8 GB | 4.828 MiB | 7.463 MiB + 3.917 MiB swap | 0 fallos NvMap |
| GEMM VLM por capa (sm_87, M = 832) | 13,59 ms | 19,00 ms (cuBLAS bf16) | cuBLAS int8: 14,50 ms (−6,3%) |
| Pooled 7 suites (n = 1.936 pares) | 58,47% | 58,52% | −0,05 pp; McNemar p = 1.000; TOST ±2 pp p = 0.0023 |
| Pooled no-B1K (n = 1.740 pares) | 65,06% | 65,11% | −0,06 pp; TOST ±2 pp p = 0.0055 |
| LIBERO plain held-out (n = 200) | 95,5% | 95,5% | Empate exacto |
| RoboTwin 2.0 bimanual (dev, n = 100) | 78,0% | 72,0% | +17,0 pp frente a SmolVLA 0,45B (61,0%) |

Caveats divulgados por el autor: en VLABench (IK de 6 DoF) el modelo queda 5,7 pp por debajo del stock (19,2% frente a 28,3% en dev; 14,9% frente a 17,0% en held-out), sin sub-slices significativos tras corrección Holm-Bonferroni. En BEHAVIOR-1K con max_steps = 1200, tanto el stock como Anvil-1 obtienen 0/196 sin fine-tuning específico de tarea. Datos procedentes de la model card del autor.

## Requisitos de hardware

- VRAM/RAM estimada: pico de 4.828 MiB de RAM unificada en Jetson Orin Nano Super de 8 GB con dos cámaras; el gemelo CPU en Rust puro ocupa unos 4,73 GB de RSS.
- GPU soportadas de forma verificada: Jetson Orin Nano Super (sm_87), A100 y H100 (con más de 164 KB de shared memory opt-in), RTX 30xx/40xx/50xx y L4 (hasta 99 KB de shared memory o flag `--rtx-99k`).
- Cabe en GPU de consumo: sí, en RTX 30xx/40xx/50xx con la variante de 2 etapas de 74 KB; también en Apple Silicon mediante el backend Accelerate AMX.
- Opciones de despliegue: runtime nativo `anvil-rt` (Rust + CUDA), SDK de Python `anvil_rt` con `AnvilEngine` y `AnvilPi05Policy` para LeRobot, notebook de Colab y launchable de NVIDIA Brev con L4. No se mencionan vLLM, llama.cpp, Ollama ni TGI (no aplicables a un VLA).
- Latencia y throughput: 323,4 ms p50 por chunk de 5 pasos Euler en Jetson (394,9 ms con 10 pasos y 2 cámaras; 505,4 ms con 3 cámaras y 10 pasos); 76,9 ms para el experto de acciones con 5 pasos Euler y 148,4 ms con 10 pasos; sonda de despacho de hardware inferior a 5 ms al arrancar.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Rendimiento | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| pi05-libero-anvil-w8t | 3,3B (VLM 2B + experto 300M) | no disponible | 95,5% LIBERO held-out; 323 ms en Jetson | Gemma | Hugging Face, 28 descargas |
| lerobot/pi05_libero_finetuned (stock) | 3,3B | no disponible | 95,5% LIBERO held-out; 81.000 ms en Jetson con swap | Gemma | Hugging Face (LeRobot) |
| SmolVLA 0,45B | 0,45B | no disponible | 61,0% RoboTwin 2.0; 967,6 ms en Jetson | no disponible | Hugging Face (LeRobot) |

La comparación con SmolVLA procede de los datos del autor (latencia de 967,6 ms y 61,0% en RoboTwin 2.0). No se dispone de datos de otros VLA comparables en la información proporcionada.

## Limitaciones y advertencias

- Licencia Gemma: el uso y la redistribución de estos pesos derivados están sujetos a los Gemma Terms of Use, incluida la política de usos prohibidos; el código de `anvil-rt` es MIT, pero los pesos no.
- Degradación en VLABench: 5,7 pp por debajo del π0.5 stock en tareas de IK de 6 DoF, con sub-slices no significativos tras corrección múltiple.
- BEHAVIOR-1K: 0/196 sin fine-tuning específico de tarea, tanto en stock como en esta versión; no es un modelo listo para tareas largas de horizonte extendido.
- Riesgo de alucinación de acciones: como todo VLA, puede generar trayectorias plausibles pero incorrectas; la validación en el robot real es imprescindible antes de producción.
- Dependencia del runtime: los pesos están en formato propietario `.rqt`/`.rscale_t` y requieren `anvil-rt`; no son directamente utilizables con transformers, vLLM ni llama.cpp.
- Sesgos: no documentados en la información disponible; al derivar de PaliGemma/Gemma, puede heredar sesgos del corpus de preentrenamiento del VLM.
- Idiomas: no se declaran idiomas soportados; el modelo está orientado a instrucciones de tareas robóticas, no a conversación multilingüe.
- Madurez: 28 descargas y 0 likes en el momento de la consulta; proyecto de un único autor, sin revisión por pares de los resultados reportados.
- Precisión estadística: la paridad con el stock se establece con TOST de ±2 pp, no con equivalencia exacta; la diferencia de −0,05 pp es pequeña pero el intervalo de equivalencia es amplio.

## Enlaces

- Hugging Face: https://huggingface.co/Aryan95614/pi05-libero-anvil-w8t
- Modelo base: https://huggingface.co/lerobot/pi05_libero_finetuned
- Repositorio del runtime: https://github.com/Aryan95614/anvil-rt
- Launchable NVIDIA Brev (L4): https://brev.nvidia.com/launchable/deploy?launchableID=env-3MqytKnPezgQ7l5qwHV8c8I1Il1
- Notebook de Colab: https://colab.research.google.com/github/Aryan95614/anvil-rt/blob/main/notebooks/anvil_rt_quickstart.ipynb
- Gemma Terms of Use: https://ai.google.dev/gemma/terms
