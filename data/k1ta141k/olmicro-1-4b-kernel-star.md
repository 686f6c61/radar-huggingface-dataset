# K1ta141k/olmicro-1.4b-kernel-star

## Resumen

olmicro-1.4b-kernel-star es un modelo de lenguaje de 1.422 millones de parametros derivado de allenai/olmicro-1.4b-base mediante post-entrenamiento supervisado y STaR/RFT, desarrollado por el usuario K1ta141k. Su proposito es especializado y poco habitual: generar kernels de GPU en Triton a partir de referencias en PyTorch (`nn.Module`), es decir, traducir codigo PyTorch a implementaciones Triton ejecutables y verificables. El modelo se entreno de extremo a extremo en una unica GPU RTX 3050 Ti de 4 GB, lo que lo convierte en una prueba de concepto de ajuste eficiente en hardware de consumo.

La relevancia del modelo es metodologica mas que de rendimiento: documenta un pipeline completo de SFT con LoRA, recoleccion de salidas autogeneradas verificadas (STaR/RFT) y un estudio controlado de recompensas para RL (GRPO), todo con verificacion estatica y en tiempo de ejecucion de los kernels generados. La arquitectura base combina un 80% de Gated DeltaNet con un 20% de atencion completa, y el checkpoint se distribuye tanto en pesos fusionados bf16 como en adaptador LoRA original.

El modelo esta pensado para investigacion sobre generacion de codigo de bajo nivel y no para uso general: en su propia evaluacion retenida acierta 5 de 20 operadores Level-1 de KernelBench, con speedups modestos frente a PyTorch.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Hibrida: 80% Gated DeltaNet / 20% atencion completa (transformer hibrido) |
| Parametros totales | 1.422.110.720 |
| Parametros activos | no disponible (no es MoE) |
| Longitud de contexto | no disponible (entrenamiento con max_length=1792 en SFT) |
| Tipos de cuantizacion | no disponible (pesos publicados en bf16; el autor no documenta GGUF ni otras cuantizaciones) |
| Idiomas soportados | en |
| Licencia | apache-2.0 |
| Formato de pesos | safetensors (bf16 fusionado en raiz) y adaptador LoRA en `lora_adapter/`; requiere `trust_remote_code=True` |

## Arquitectura y entrenamiento

El modelo parte de allenai/olmicro-1.4b-base, un transformer hibrido en el que el 80% de las capas usan Gated DeltaNet (un mecanismo de atencion lineal con estado recurrente) y el 20% restante atencion completa. Sobre esa base se aplico un LoRA all-linear con rango 4 y alpha 8, aplicado a las proyecciones de Gated DeltaNet, atencion y MLP, con lr=3e-4 y perdida solo sobre la completacion.

El recipe tiene cuatro fases documentadas: (1) SFT sobre un split base disjunto con 55 operadores verificados por el Verifier v2, manteniendo fuera las 60 variantes de entrenamiento para evitar el colapso de entropia observado al reutilizar prompts vistos en RL; (2) recoleccion STaR/RFT con k=8 rollouts sobre variantes no vistas, filtradas estrictamente por verificacion estatica y de ejecucion real (`triton_launched == True`), seleccionando el kernel mas rapido por problema (27 passes en 5 familias de operadores); (3) nuevo SFT desde la base sobre la union de 55 trazas del profesor mas 27 passes autogenerados (82 trazas, 8 epocas, 168 pasos); y (4) un estudio de recompensas (E2: fallo=0.0, exito=0.3+min(speedup,4.0)) que resulto 2.43x mejor en speedup medio retenido que la alternativa, y que mostro que STaR/RFT offline evita el olvido catastrofico multi-familia del GRPO online con LoRA de rango 4.

## Capacidades

- Generacion de kernels Triton a partir de modulos PyTorch de referencia, con salida de codigo ejecutable.
- Razonamiento sobre APIs de Triton y CUDA (compilacion, lanzamiento de kernels, gestion de formas y dtypes).
- Capacidad de codigo especializada en operadores de bajo nivel (elementwise, matmul, convoluciones, etc.).
- Tool calling / function calling: no disponible (no documentado).
- Soporte de agentes y razonamiento multi-paso: no disponible (no documentado).
- Capacidades multilingues: solo ingles.
- Capacidad especial: el modelo esta entrenado para producir kernels verificables por un verificador externo con comprobacion de lanzamiento real en GPU.

## Casos de uso

- Generacion asistida de kernels Triton para operadores elementwise: el modelo puede producir implementaciones de operadores como swish o relu que en la evaluacion del autor superan o igualan a PyTorch (swish alcanzo 2.20x), utiles como punto de partida para optimizacion manual.
- Investigacion en post-entrenamiento de modelos pequenos: sirve como caso de estudio reproducible de SFT + STaR/RFT + ablacion de recompensas en hardware de consumo, con pipeline y dataset publicos.
- Prototipado de traduccion PyTorch a Triton en entornos docentes: permite mostrar a estudiantes como se estructura un kernel Triton a partir de un `nn.Module`, con verificacion automatica de correccion.
- Generacion de candidatos para un pipeline de autotuning: los kernels generados pueden alimentar un sistema de busqueda o filtrado que seleccione las mejores variantes por speedup medido.
- Evaluacion de verificadores de codigo GPU: el modelo produce salidas que ejercitan verificadores estaticos y de ejecucion, util para validar la robustez de herramientas como Verifier v2.
- Benchmarking de modelos pequenos en tareas de codigo de bajo nivel: permite comparar la curva de capacidad frente a modelos mayores en tareas de generacion de kernels.
- Generacion de datos sinteticos de entrenamiento: las trazas verificadas que produce pueden reutilizarse como datos de SFT para modelos mayores.

## Benchmarks y rendimiento

Evaluacion con Verifier v2, configuracion bloqueada: bf16, prompt 1-shot, decodificacion greedy, max_new_tokens=1024, 20 operadores Level-1 retenidos disjuntos por `source_kb_id`, 5 ensayos, 10 warmups y 50 repeticiones.

| Metrica | Este modelo (reeval fresca) | Baseline SFT limpio | Modelo base |
|---|---:|---:|---:|
| Correccion retenida (v2) | 5/20 (25.0%) | 1/20 (5.0%) | 0/20 (0.0%) |
| Speedup medio (20 ops, fallos=0) | 0.2704x | 0.0464x | 0.0000x |
| Speedup medio (ops que pasan) | 1.0815x | 0.9286x | 0.0000x |
| Speedup mediano (ops que pasan) | 0.9545x | 0.9286x | 0.0000x |
| `fast_1` (>1.0x y correcto) | 1 | 0 | 0 |
| Fallbacks de kernel muerto | 0/20 | 0/20 | 0/20 |

Operadores retenidos que pasan (reevaluacion fresca): `kb1_025_swish` 2.2033x, `kb1_082_conv_depthwise_2d_square_input_square_kernel` 0.9569x, `kb1_019_relu` 0.9545x, `kb1_001_square_matrix_multiplication` 0.9162x, `kb1_017_matmul_with_transposed_b` 0.3764x.

## Requisitos de hardware

- VRAM estimada para inferencia en bf16: aproximadamente 2.8-3.0 GB para los pesos (1.422 M parametros x 2 bytes), mas overhead de activaciones y cache; cabe holgadamente en GPUs de 4 GB.
- El propio autor entreno el modelo en una RTX 3050 Ti de 4 GB, lo que confirma que la inferencia y el ajuste LoRA caben en hardware de consumo.
- GPUs recomendadas: cualquier GPU consumer con al menos 4-6 GB de VRAM (RTX 3050 Ti, RTX 3060, RTX 4060); para evaluacion por lotes, A100 o H100 aportan margen pero no son necesarias.
- Opciones de despliegue: transformers con `trust_remote_code=True` (unica via documentada); vLLM, llama.cpp, Ollama o TGI: no disponible (no documentado por el autor, y el codigo personalizado puede requerir adaptacion).
- Latencia y throughput: no disponibles. El modelo genera hasta 1024 tokens nuevos por operador en la evaluacion, lo que da una idea del orden de magnitud de la generacion, pero no se publican medidas de latencia.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Tarea | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| olmicro-1.4b-kernel-star | 1.422 M | no disponible | Generacion de kernels Triton | apache-2.0 | Hugging Face |
| allenai/olmicro-1.4b-base | 1.422 M | no disponible | Generacion de texto general | apache-2.0 | Hugging Face |
| Modelos especializados en generacion de kernels GPU de mayor tamano | no disponible | no disponible | Generacion de kernels | no disponible | no disponible |

No se dispone de datos publicos de benchmarks de modelos comparables de la misma categoria en la informacion proporcionada; la unica comparacion documentada es contra el modelo base y el baseline SFT del propio autor.

## Limitaciones y advertencias

- Capacidad limitada por tamano: con 1.4B parametros, 15 de 20 operadores retenidos fallan en generacion greedy de un solo intento, principalmente por errores de compilacion Triton, API o formas en operadores multi-paso (matmul por lotes, softmax, layernorm, pooling, cross-entropy, atencion).
- Solo operadores Level-1: entrenado y evaluado en modulos PyTorch de un unico operador derivados de KernelBench Level 1, no en grafos de modelo fusionados de varias capas.
- Speedups modestos: la mayoria de kernels que pasan se situan en 0.9x-1.0x frente a PyTorch/cuBLAS; solo swish supera de forma consistente 2.0x.
- Idioma: solo ingles; no se documenta soporte multilingue.
- Riesgo de alucinacion de API: el modelo puede generar llamadas a APIs de Triton inexistentes o incorrectas, lo que produce fallos de compilacion; requiere verificacion externa antes de usar el codigo.
- Conjunto de evaluacion privado: los 20 problemas retenidos no se publican, por lo que la reproducibilidad externa de las cifras es limitada.
- Licencia apache-2.0: permite uso comercial, pero el modelo se distribuye con codigo personalizado (`trust_remote_code=True`), lo que implica ejecutar codigo del autor; conviene auditar el repositorio antes de desplegarlo en produccion.
- Sin datos de sesgos: no se documentan evaluaciones de sesgo ni de seguridad.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/K1ta141k/olmicro-1.4b-kernel-star
- Modelo base: https://huggingface.co/allenai/olmicro-1.4b-base
- Codigo y verificador v2: https://github.com/alithekazakh/kernel-pipeline
- Dataset de problemas de entrenamiento y trazas verificadas: https://huggingface.co/datasets/K1ta141k/kernel-train-problems
- Conjunto de evaluacion privado (referenciado): https://huggingface.co/datasets/K1ta141k/kernel-eval-problems-private
