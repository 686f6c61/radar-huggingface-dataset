# aasivas/Parvulus

## Resumen

Parvulus es un modelo de accion para manipulacion robotica (World Action Model, WAM) de escala ultrapequena: 9.970.247 parametros, unos 38 MB en FP32. Lo desarrolla el usuario independiente aasivas y esta entrenado desde cero, sin backbone VLM ni modelo de video preentrenado, sobre el benchmark canonico LIBERO. Resuelve el problema de generar trayectorias de accion continuas para brazos robotizados a partir de observaciones visuales e instrucciones, empleando flow matching y action chunking.

Su relevancia es fundamentalmente economica y de despliegue: alcanza una tasa de exito media del 90,88 % en las 40 tareas de LIBERO con el checkpoint base, y del 98,85 % con el checkpoint post-entrenado Parvulus-Post, compitiendo con VLAs y WAMs de 2B a 7B parametros que son entre 200 y 700 veces mas grandes. Ademas corre a frecuencias de control en tiempo real (mas de 100 Hz en C++/CUDA y por debajo de 40 ms con cache KV en PyTorch), lo que lo hace viable en hardware modesto.

La arquitectura es un transformer de flow matching con decodificacion de acciones por chunking; el modelo esta publicado en formato safetensors bajo licencia Apache 2.0 y su pipeline en Hugging Face es robotics. Todo el entrenamiento y la evaluacion se realizan sobre LIBERO, por lo que su generalizacion fuera de ese dominio no esta demostrada en la informacion disponible.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer de flow matching (World Action Model) con action chunking |
| Parametros totales | 9.970.247 |
| Parametros activos | No aplica (no es MoE) |
| Longitud de contexto | No disponible |
| Tipos de cuantizacion | No disponible (pesos publicados en FP32, ~38 MB) |
| Idiomas soportados | Ingles (etiqueta de la model card) |
| Licencia | Apache 2.0 |
| Formato de pesos | safetensors (PyTorch); exportacion a runtime C++/CUDA y ONNX para el codificador de texto |

## Arquitectura y entrenamiento

Parvulus es un World Action Model basado en flow matching: aprende un campo de velocidades que transporta ruido hacia trayectorias de accion continuas, resueltas mediante integracion ODE (10 pasos en la configuracion de evaluacion). Emplea action chunking con horizonte de reejecucion (H = 8, C = 8 en los experimentos reportados), lo que permite predecir bloques de acciones y ejecutarlos de forma recedente. No utiliza backbone VLM ni modelo de video preentrenado: se entrena desde cero sobre el benchmark LIBERO.

El checkpoint Parvulus-Post es un post-entrenamiento sobre la misma arquitectura de 9,97M parametros, compatible de forma directa con los runtimes de inferencia PyTorch y C++/CUDA existentes. La model card reporta mejoras en generalizacion visual, cinematica y de layout respecto al modelo base. No se especifican en la informacion disponible el numero de tokens de entrenamiento, la composicion exacta del dataset ni si se emplearon tecnicas de RLHF o DPO.

## Capacidades

- Generacion de acciones continuas para manipulacion robotica a partir de observaciones visuales e instrucciones de tarea.
- Flow matching con integracion ODE configurable (10 pasos en la evaluacion reportada).
- Action chunking con horizonte recedente para control a frecuencia de tiempo real.
- Inferencia con cache KV en PyTorch (por debajo de 40 ms) y motor C++/CUDA (mas de 100 Hz).
- Exportacion de pesos, escala de accion, embeddings canonicos y codificador de texto ONNX mediante `prepare_runtime.py`.
- Evaluacion integrada en LIBERO mediante `eval_libero.py` y `eval_benchmark_parallel.py` con backend PyTorch.
- Capacidades multilingues: no disponibles; la model card declara unicamente ingles.
- Soporte de tool calling, agentes o vision general: no disponible; el modelo esta especializado en control robotico.

## Casos de uso

- Manipulacion robotica de laboratorio sobre LIBERO: el modelo ejecuta las 40 tareas del benchmark con un 90,88 % de exito en su version base y un 98,85 % en Parvulus-Post, lo que lo hace adecuado como linea base reproducible para investigacion en imitation learning.
- Control en tiempo real en brazos robotizados: con mas de 100 Hz en el motor C++/CUDA y menos de 40 ms por inferencia en PyTorch con cache KV, puede cerrar el bucle de control en plataformas de investigacion sin GPU de gama alta.
- Despliegue en hardware de borde: con 9,97M parametros y unos 38 MB en FP32, cabe en GPUs consumer e incluso en sistemas embebidos con aceleracion, algo inviable para VLAs de 2B a 7B.
- Evaluacion comparativa de metodos: sirve como referencia de escala minima frente a VLAs y WAMs grandes, permitiendo aislar el efecto del preentrenamiento masivo frente al diseno arquitectonico.
- Prototipado rapido de politicas de imitacion: el flujo de `from_pretrained` con `use_kv_cache` y `num_ode_steps` permite ajustar latencia y calidad sin reentrenar.
- Integracion en pipelines de simulacion: los scripts `eval_libero.py` y `eval_benchmark_parallel.py` permiten lanzar barridos de tareas y semillas de forma paralela para validar cambios en el entorno.
- Investigacion en generalizacion: Parvulus-Post reporta mejoras en generalizacion visual, cinematica y de layout, util para estudiar robustez con presupuestos de computo minimos.

## Benchmarks y rendimiento

Resultados reportados en la model card sobre LIBERO-40 (tasa de exito media):

| Modelo | Parametros | Tipo | Pretraining | Spatial | Object | Goal | Long (L10) | Media |
|---|---|---|---|---|---|---|---|---|
| LaST-R1 | ~4B+ | VLA + Latent WAM | Qwen3-VL-4B + robot | 99,8 % | 100,0 % | 100,0 % | 99,8 % | 99,9 % |
| Online SRPO | 7,0B | VLA | OpenVLA-OFT (Llama-2-7B) | 98,8 % | 100,0 % | 99,4 % | 98,6 % | 99,2 % |
| SimpleVLA-RL | 7,0B | VLA | OpenVLA-OFT (Llama-2-7B) | 99,4 % | 99,1 % | 99,2 % | 98,5 % | 99,1 % |
| π0.5 + MoH | 3,0B | VLA (Flow) | π0.5 (PaliGemma-3B) | 98,8 % | 100,0 % | 98,8 % | 98,4 % | 99,0 % |
| LaST 1.0 | >1,7B (MoE) | WAM (Latent) | Qwen3-1,7B + robot | 98,5 % | 99,8 % | 99,1 % | 98,5 % | 99,0 % |
| SaiVLA-0 | ~3,0B | VLA | GR00T-N1.5 / Eagle2.5 | 99,8 % | 100,0 % | 98,2 % | 97,8 % | 99,0 % |
| DreamWAM | ~5B+ | WAM (Video Diff.) | Wan2.2-5B | 99,60 % | 99,80 % | 98,60 % | 97,60 % | 98,90 % |
| Parvulus-Post | 9,97M | WAM (Flow) | Desde cero | 99,20 % | 100,00 % | 99,00 % | 97,20 % | 98,85 % |
| OpenWAM-VTA | ~5B+ | WAM (Video Diff.) | Wan2.2-5B | 98,6 % | 99,4 % | 98,4 % | 97,8 % | 98,6 % |
| Cosmos-Policy | 2,0B | WAM (Video Diff.) | Cosmos-Predict2-2B | 98,1 % | 100,0 % | 98,2 % | 97,6 % | 98,5 % |
| LingBot-VA | 5,3B | WAM (Video Diff.) | Wan2.2-5B (MoT) | 98,5 % | 99,6 % | 97,2 % | 98,5 % | 98,5 % |
| π_RL | 3,3B | VLA (Flow) | π0.5 (PaliGemma-3B) | 99,6 % | 100,0 % | 99,6 % | 94,0 % | 98,3 % |
| X-VLA | 0,9B | VLA (Flow) | Florence-2 + robot | 98,2 % | 98,6 % | 97,8 % | 97,6 % | 98,1 % |
| Fast-WAM | ~5B+ | WAM (Video + Flow) | Wan2.2-5B | 98,2 % | 100,0 % | 97,0 % | 95,2 % | 97,6 % |
| VLA-Adapter | 0,5B | VLA | Qwen2.5-0.5B + DINOv2/SigLIP | 97,8 % | 99,2 % | 97,2 % | 95,0 % | 97,3 % |
| OpenVLA-OFT | 7,0B | VLA | OpenVLA-7B (Llama-2-7B) | 97,6 % | 98,4 % | 97,9 % | 94,5 % | 97,1 % |
| π0.5 | 3,3B | VLA (Flow) | PaliGemma-3B | 98,8 % | 98,2 % | 98,0 % | 92,4 % | 96,9 % |
| π0 | 3,3B | VLA (Flow) | PaliGemma-3B | 96,8 % | 98,8 % | 95,8 % | 85,2 % | 94,2 % |
| Parvulus (base) | 9,97M | WAM (Flow) | Desde cero | 92,67 % | 91,13 % | 89,47 % | 90,27 % | 90,88 % |

Resultados completos de Parvulus-Post en LIBERO-130 (3 semillas, N = 19.500 rollouts, H = 8, C = 8, 10 pasos ODE):

| Suite | Tareas | Rollouts | Exito (once) | Exito (at-end) |
|---|---|---|---|---|
| LIBERO-Spatial | 10 | 1.500 | 99,20 % | 97,60 % |
| LIBERO-Object | 10 | 1.500 | 100,00 % | 98,80 % |
| LIBERO-Goal | 10 | 1.500 | 99,00 % | 97,27 % |
| LIBERO-10 (Long) | 10 | 1.500 | 97,20 % | 93,87 % |
| LIBERO-40 (media) | 40 | 6.000 | 98,85 % | 96,89 % |

La model card indica ademas un 97,78 % ± 0,22 % de media en las 130 tareas de LIBERO. No se han publicado otros benchmarks (MMLU, HumanEval, GSM8K) por tratarse de un modelo de robotica.

## Requisitos de hardware

- VRAM estimada: no disponible de forma explicita; con 9,97M parametros en FP32 (~38 MB) el modelo cabe holgadamente en cualquier GPU con al menos 1-2 GB libres, incluyendo el codificador de texto ONNX y los buffers de inferencia.
- GPU recomendadas: cualquier GPU NVIDIA moderna; el motor C++/CUDA esta pensado para maximizar frecuencia de control, y en PyTorch con cache KV se reportan menos de 40 ms por inferencia.
- GPU consumer: si, cabe en RTX 3060, RTX 4060, RTX 4090 y practicamente cualquier GPU consumer con CUDA.
- Opciones de despliegue: runtime PyTorch propio (`ParvulusInference`), motor C++/CUDA (`libparvulus.so` generado con `prepare_runtime.py`) y exportacion ONNX del codificador de texto. No se mencionan integraciones con vLLM, llama.cpp, Ollama ni TGI, que no aplican a este tipo de modelo.
- Latencia y throughput: mas de 100 Hz en C++/CUDA y por debajo de 40 ms con PyTorch y cache KV, segun la model card.

## Comparativa con modelos similares

| Modelo | Parametros | Tipo | Contexto | LIBERO-40 (media) | Licencia | Disponibilidad |
|---|---|---|---|---|---|---|
| Parvulus-Post | 9,97M | WAM (Flow) | No disponible | 98,85 % | Apache 2.0 | Hugging Face |
| π0.5 | 3,3B | VLA (Flow) | No disponible | 96,9 % | No disponible | No disponible |
| OpenVLA-OFT | 7,0B | VLA | No disponible | 97,1 % | No disponible | No disponible |
| X-VLA | 0,9B | VLA (Flow) | No disponible | 98,1 % | No disponible | No disponible |
| VLA-Adapter | 0,5B | VLA | No disponible | 97,3 % | No disponible | No disponible |

La comparativa relevante es de escala: Parvulus-Post iguala o supera a modelos 50 a 700 veces mas grandes en LIBERO-40 sin usar backbone VLM ni video preentrenado. Los datos de contexto y licencia de los modelos comparados no estan disponibles en la informacion proporcionada.

## Limitaciones y advertencias

- Entrenado y evaluado exclusivamente sobre LIBERO; no hay evidencia de generalizacion a robots, camaras o entornos reales fuera de ese benchmark.
- El checkpoint base (90,88 %) queda por debajo de los VLAs y WAMs grandes; solo Parvulus-Post alcanza competitividad, y lo hace dentro del mismo dominio de evaluacion.
- No dispone de backbone VLM ni de conocimiento visual general, por lo que no puede interpretar instrucciones abiertas ni tareas fuera de la distribucion de LIBERO.
- Idiomas: solo ingles declarado; no hay soporte multilingue documentado.
- Riesgo de sobreajuste al benchmark: los resultados se miden con el mismo simulador y conjunto de tareas del entrenamiento, lo que puede inflar las tasas de exito.
- No se documentan sesgos especificos, pero al ser un modelo de control fisico cualquier sesgo en la distribucion de demostraciones se traduce directamente en comportamiento del robot.
- Licencia Apache 2.0 permite uso comercial, pero la ausencia de validacion fuera de simulacion desaconseja su despliegue en produccion sin evaluacion adicional.
- No se especifican requisitos de seguridad fisica, parada de emergencia ni limites de par; en un robot real deben implementarse externamente.
- Los datos de cuantizacion no estan disponibles; el unico formato publicado es FP32 safetensors.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/aasivas/Parvulus
- Benchmark LIBERO: https://github.com/Lifelong-Robot-Learning/LIBERO
- Paper LaST-R1: https://arxiv.org/abs/2604.28192
- Paper Online SRPO: https://arxiv.org/abs/2511.15605
- Paper SimpleVLA-RL: https://arxiv.org/abs/2509.09674
- Paper π0.5 + MoH: https://arxiv.org/abs/2511.19433
- Paper LaST 1.0: https://arxiv.org/abs/2611.23974
- Paper SaiVLA-0: https://arxiv.org/abs/2603.08124
- Paper DreamWAM: https://arxiv.org/abs/2608.04996
- Paper OpenWAM-VTA: https://arxiv.org/abs/2610.07922
- Paper Cosmos-Policy: https://arxiv.org/abs/2601.16163
- Paper LingBot-VA: https://arxiv.org/abs/2601.21998
- Paper π_RL: https://arxiv.org/abs/2510.25889
- Paper X-VLA: https://arxiv.org/abs/2510.10274
- Paper Fast-WAM: https://arxiv.org/abs/2603.16666
- Paper VLA-Adapter: https://arxiv.org/abs/2509.09372
- Paper OpenVLA-OFT: https://arxiv.org/abs/2502.19645
- Paper de referencia de Parvulus: https://arxiv.org/abs/2611.37870
