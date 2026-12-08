# Aryan95614/pi05-libero-anvil-w8t

## Resumen

`pi05-libero-anvil-w8t` es un checkpoint cuantizado del modelo de visión-lenguaje-acción (VLA) `lerobot/pi05_libero_finetuned`, a su vez derivado de `π0.5` de Physical Intelligence sobre la pila PaliGemma/Gemma de Google. Lo publica el autor independiente Aryan95614 como artefacto de pesos pre-rotados en formato `W8T` (`brain-w8t-rot`) para su runtime propio `anvil-rt`, escrito en Rust con kernels CUDA, orientado a ejecución en tiempo real sin Python. El modelo conserva los 3.371 millones de parámetros del original y añade cuantización simétrica int8 con rotación Hadamard offline por bloques de 128 y escalas `f32` por grupo.

El problema que aborda es la latencia y el consumo de memoria de los VLA en hardware de borde: el autor reporta 323,4 ms p50 en una Jetson Orin Nano Super de 8 GB frente a los 81.000 ms del `π0.5` en bf16 con 3 cámaras y 10 pasos Euler, que requiere swap. La pieza clave es la fusión de la rotación Hadamard dentro de los epílogos de `RMSNorm` y `GeGLU`, sin pasadas adicionales a memoria HBM, lo que reduce el error de cuantización W8A8 un factor de 5,7 (de 0,0081 a 0,0014 de media) y lo sitúa por debajo del ruido del bf16 original (0,0042).

Es relevante ahora porque demuestra que un VLA de 3,3B puede ejecutarse por debajo de 500 ms en un dispositivo de 8 GB con equivalencia estadística verificada frente al modelo completo (diferencia de −0,05 pp en 1.936 pares, McNemar p = 1,000, TOST ±2 pp p = 0,0023). No es un modelo de propósito general: es un artefacto de despliegue robótico para tareas LIBERO y RoboTwin.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | VLA: VLM SigLIP-So400m/14 + PaliGemma 2B (18 capas) + experto de acciones flow-matching de 300M (`gemma_expert`) |
| Parametros totales | 3.371.149.568 |
| Parametros activos | no disponible (no es MoE) |
| Longitud de contexto | no disponible |
| Tipos de cuantizacion | W8A8 int8 simetrico con rotacion Hadamard offline block-128; experto de acciones en bf16 sin cuantizar |
| Idiomas soportados | no disponible |
| Licencia | gemma (Gemma Terms of Use, incluida la Prohibited Use Policy) |
| Formato de pesos | safetensors con tensores `.rqt` / `.rscale_t`; runtime `anvil-rt` |
| Tamano del repo | 4,4 GB |
| Libreria | anvil-rt |
| Pipeline | robotics |
| Modelo base | lerobot/pi05_libero_finetuned |

## Arquitectura y entrenamiento

El modelo hereda la arquitectura `π0.5`: un VLM compuesto por un codificador visual SigLIP-So400m/14 y un tronco PaliGemma de 2B parámetros con 18 capas, al que se acopla un experto de acciones de 300M parámetros basado en flow-matching. Este experto genera trayectorias de acción mediante integración de Euler; el checkpoint usa 5 pasos por defecto (76,9 ms con CUDA Graph capturado) y soporta 10 pasos (148,4 ms). El autor no documenta el proceso de entrenamiento original, que corresponde a Physical Intelligence y a LeRobot; este repositorio es una conversión de pesos, no un reentrenamiento.

La innovación técnica está en la cuantización. Los pesos lineales del VLM se rotan offline con una transformada de Walsh-Hadamard normalizada de Sylvester (`H_128`) por bloques de 128, se cuantizan simétricamente a int8 y se almacenan con escalas `f32` por grupo, transpuestas previamente. En inferencia, `anvil-rt` fusiona la mariposa Hadamard de 7 etapas (2 en registros del hilo y 5 entre warp vía `__shfl_xor_sync`) dentro de los epílogos de `RMSNorm` y `GeGLU`, sin pasadas extra a HBM. El `down_proj` se cuantiza doblemente para evitar temporales `f32` en placas de 8 GB. El experto de acciones se mantiene en bf16 sin cuantizar y se reproduce mediante CUDA Graph capturado. El despacho de hardware se resuelve con una sonda de arranque de menos de 5 ms: kernel de 3 etapas de 111 KB para Jetson Orin Nano Super (`sm_87`) y A100/H100, kernel de 2 etapas de 74 KB para GeForce RTX 30xx/40xx/50xx y L4, y gemelo CPU en Rust puro para Apple Silicon y hosts sin GPU.

## Capacidades

- Control robótico visuomotor: genera acciones de 7 grados de libertad a partir de observaciones visuales e instrucciones en lenguaje natural, en el formato de tareas LIBERO y RoboTwin 2.0.
- Razonamiento multimodal limitado al pipeline VLA: el VLM procesa imágenes de cámara y texto de instrucción, pero no está pensado como chatbot.
- Manipulación bimanual: validado en RoboTwin 2.0 con 78,0% de éxito en desarrollo.
- Ejecución en tiempo real: 323,4 ms p50 y 327,8 ms p99 por chunk en Jetson Orin Nano Super con 2 cámaras y 5 pasos Euler.
- Tool calling / function calling: no disponible; no se documenta soporte de herramientas externas.
- Soporte de agentes multi-paso: no disponible como agente general; el bucle de control es el propio del VLA.
- Capacidades multilingües: no disponibles; el modelo no declara idiomas y las instrucciones de entrenamiento no se especifican.
- Modo thinking: no disponible; no se mencionan etiquetas think en la model card.
- Despliegue sin Python: runtime `anvil-rt` en Rust con SDK Python separado bajo licencia MIT.

## Casos de uso

- Manipulación robótica de mesa en laboratorio: el modelo ejecuta tareas LIBERO (por ejemplo, apilar cubos o abrir cajones) con 95,5% de éxito en el conjunto held-out de 200 episodios, idéntico al `π0.5` en bf16, por lo que sirve como sustituto directo en bancos de evaluación estándar.
- Despliegue en robots de bajo coste con Jetson Orin Nano Super: con 4.828 MiB de RAM unificada pico y 5,87 J por inferencia, cabe en placas de 8 GB sin swap, lo que habilita prototipos de robótica de escritorio que no pueden permitirse una A100.
- Investigación en cuantización de VLA: el checkpoint permite reproducir la comparación de error W8A8 (0,0014 de media frente a 0,0042 de ruido bf16) y validar la fusión Hadamard en epílogos sobre hardware propio.
- Control bimanual en simulación RoboTwin 2.0: con 78,0% de éxito en desarrollo frente al 72,0% del original y 61,0% de SmolVLA, es adecuado para experimentos de coordinación de dos brazos antes de transferir a hardware real.
- Benchmarking de kernels int8: el repositorio incluye comparativas por capa (13,59 ms frente a 14,50 ms de cuBLAS int8 y 19,00 ms de cuBLAS bf16 en `sm_87` con M = 832), útil para evaluar alternativas a las librerías de NVIDIA en GEMM de VLM.
- Prototipado en portátil Apple Silicon: el gemelo CPU en Rust puro con ~4,73 GB de RSS permite iterar sobre el pipeline de inferencia sin GPU dedicada, aunque con latencias muy superiores.
- Validación de equivalencia estadística en producción: el par McNemar/TOST sobre 1.936 pares sirve de plantilla metodológica para aceptar sustituciones cuantizadas en pipelines críticos.

## Benchmarks y rendimiento

| Benchmark / metrica | Anvil-1 (W8A8, 5 pasos) | π0.5 stock (bf16, 10 pasos) | Notas |
|---|---:|---:|---|
| Latencia Jetson Orin Nano 8 GB (2 cam) | 323,4 ms p50 / 327,8 ms p99 | 81.000 ms (3 cam, 10 pasos, swap) | n = 100 chunks; 5,87 J; 394,9 ms a 10 pasos 2 cam; 505,4 ms a 3 cam 10 pasos; 2,99× mas rapido que SmolVLA 0,45B (967,6 ms) |
| RAM unificada pico en Jetson 8 GB | 4.828 MiB (4,71 GiB) | 7.463 MiB + 3.917 MiB swap | Deja ~2,7 GiB libres bajo 7.607 MiB de MemTotal; 0 fallos NvMap error 12 |
| GEMM VLM por capa (`sm_87`, M = 832) | 13,59 ms/capa | 19,00 ms (cuBLAS bf16) | Supera a cuBLAS int8 (14,50 ms/capa, −6,3%) con escalas por grupo fusionadas |
| Pooled all-7 suites (n = 1.936 pares) | 58,47% (1.132/1.936) | 58,52% (1.133/1.936) | −0,05 pp; 88 vs 89 flips; McNemar p = 1,000; TOST ±2 pp p = 0,0023 |
| Pooled non-B1K (n = 1.740 pares) | 65,06% (1.132/1.740) | 65,11% (1.133/1.740) | −0,06 pp; McNemar p = 1,000; TOST ±2 pp p = 0,0055 |
| LIBERO plain held-out (n = 200) | 95,5% (191/200) | 95,5% (191/200) | Empate exacto; 96,0% vs 97,5% en dev |
| RoboTwin 2.0 bimanual dev (n = 100) | 78,0% | 72,0% | +17,0 pp sobre SmolVLA 0,45B (61,0%, p = 0,0015) |
| VLABench (6-DoF IK) | 19,2% dev / 14,9% held-out | 28,3% dev / 17,0% held-out | −5,7 pp combinado; 0/25 sub-slices significativos tras Holm-Bonferroni |
| BEHAVIOR-1K (max_steps = 1200) | 0/196 | 0/196 | Sin éxito en ambos; el texto de la model card se corta en este punto |

## Requisitos de hardware

- VRAM/RAM: 4,71 GiB de RAM unificada pico en Jetson Orin Nano Super de 8 GB; el repo pesa 4,4 GB. El gemelo CPU en Rust puro requiere ~4,73 GB de RSS.
- GPUs validadas: Jetson Orin Nano Super (`sm_87`), A100 y H100 (smem opt-in de al menos 164 KB), NVIDIA L4, GeForce RTX 30xx/40xx/50xx (smem opt-in de hasta 99 KB o flag `--rtx-99k`).
- Consumer GPU: sí, en RTX 30xx/40xx/50xx con el kernel de 2 etapas de 74 KB (diferencia bit-idéntica 0,0) y atención fusionada BN=32 de 97 KB (hasta 1 ULP bf16).
- Despliegue: runtime `anvil-rt` (Rust + CUDA), SDK Python separado, launchable de NVIDIA Brev en L4 y notebook de Google Colab. No se documenta soporte para vLLM, llama.cpp, Ollama ni TGI.
- Latencia: 323,4 ms p50 / 327,8 ms p99 por chunk en Jetson con 2 cámaras y 5 pasos; 394,9 ms a 10 pasos; 505,4 ms a 3 cámaras y 10 pasos. Experto de acciones: 76,9 ms (5 pasos) y 148,4 ms (10 pasos).
- Consumo: 5,87 J por inferencia en Jetson (solo inferencia).
- Arranque: sonda de auto-despacho de hardware en menos de 5 ms.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Rendimiento destacado | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| `pi05-libero-anvil-w8t` | 3,37B | no disponible | 95,5% LIBERO held-out; 323,4 ms p50 en Jetson 8 GB | gemma | Hugging Face, runtime anvil-rt |
| `lerobot/pi05_libero_finetuned` (π0.5 bf16) | 3,3B | no disponible | 95,5% LIBERO held-out; 81.000 ms en Jetson con swap | gemma | Hugging Face, LeRobot |
| SmolVLA 0,45B | 0,45B | no disponible | 61,0% RoboTwin; 967,6 ms en Jetson | no disponible en la informacion | Hugging Face / LeRobot |
| cuBLAS int8 (referencia de kernel, no modelo) | n/a | n/a | 14,50 ms/capa frente a 13,59 ms de anvil-rt | propietaria NVIDIA | CUDA Toolkit |

## Limitaciones y advertencias

- No es un modelo de lenguaje general: está especializado en control visuomotor LIBERO/RoboTwin y no debe usarse como chatbot ni para generación de texto libre.
- Sesgos conocidos: no documentados en la model card; al derivar de PaliGemma/Gemma, hereda los sesgos del corpus original, no evaluados aquí.
- Riesgo de alucinación: no cuantificado para este checkpoint; en VLA se traduce en acciones erróneas o inseguras, no en texto inventado.
- Idiomas: no declarados; se desconoce el soporte multilingüe de las instrucciones.
- Contexto: no disponible; no se especifica la ventana máxima de observaciones.
- Licencia Gemma: el uso comercial y la redistribución están sujetos a los Gemma Terms of Use y a la Prohibited Use Policy; el código `anvil-rt` es MIT, pero los pesos no.
- Caveat de rendimiento: en VLABench pierde 5,7 pp combinado frente al stock (19,2% vs 28,3% dev; 14,9% vs 17,0% held-out), aunque ningún sub-slice es significativo tras Holm-Bonferroni.
- BEHAVIOR-1K: ambos modelos puntúan 0/196 con max_steps = 1200; el modelo no es viable en ese banco tal como está configurado.
- Dependencia de hardware: los kernels están afinados para sm_87, A100/H100 y RTX 30xx/40xx/50xx; otras GPU requieren el gemelo CPU con latencias muy superiores.
- Madurez: 49 descargas y 1 like en el momento de la consulta; proyecto de autor individual, sin validación independiente de los resultados reportados.

## Enlaces

- Hugging Face: https://huggingface.co/Aryan95614/pi05-libero-anvil-w8t
- Modelo base: https://huggingface.co/lerobot/pi05_libero_finetuned
- Repositorio anvil-rt: https://github.com/Aryan95614/anvil-rt
- Ensayo técnico Anvil-1: https://aryanlikestocode.com/writings/anvil-1
- Ensayo de benchmarks AnvilBench: https://aryanlikestocode.com/anvilbench
- Launchable NVIDIA Brev (L4): https://brev.nvidia.com/launchable/deploy?launchableID=env-3MqytKnPezgQ7l5qwHV8c8I1Il1
- Notebook de inicio rápido en Colab: https://colab.research.google.com/github/Aryan95614/anvil-rt/blob/main/notebooks/anvil_rt_quickstart.ipynb
- Gemma Terms of Use: https://ai.google.dev/gemma/terms
- Papers referenciados en las etiquetas: arxiv:2504.16054, arxiv:2506.07339, arxiv:2405.16406, arxiv:2506.01844, arxiv:2502.02175
