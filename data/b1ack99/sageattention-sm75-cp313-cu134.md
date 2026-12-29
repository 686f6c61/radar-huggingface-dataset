# B1ack99/SageAttention-SM75-cp313-cu134

## Resumen

SageAttention-SM75-cp313-cu134 es un paquete de runtime precompilado de SageAttention, un kernel de atención cuantizada en int8, distribuido por el usuario B1ack99 en Hugging Face. No es un modelo de lenguaje ni un modelo generativo: es una librería que acelera la atención de los transformers en GPUs Turing (compute capability 7.5, como la RTX 2080 Ti o la Tesla T4) bajo Windows x64, Python 3.13 y PyTorch 2.16.0+cu134.

El problema que resuelve es un fallo conocido de la versión oficial: los kernels sm80 de SageAttention 2.2.0 compilados para compute_75 provocan un error CUDA 719 (fallo de lanzamiento) en Turing. Este paquete combina el kernel sm75 ya probado del fork de Ph0rk0z con la capa Python de la versión 2.2.0, un parche de conversión de fp32 a fp16 y un fallback automático a SDPA cuando la máscara de atención o la entrada no son compatibles.

El autor reporta una mejora de 1,98× frente a SDPA en una RTX 2080 Ti de 22 GB (caso B1H24S4096D128 en fp16: 7,20 ms con SDPA frente a 3,64 ms con SageAttention), con una amplitud de error máxima de 0,0046 en fp16 no causal y un coseno de 0,999950. Por tanto, es relevante para quienes ejecutan modelos sobre hardware Turing cuyos repositorios suelen publicar kernels únicamente para Ampere o superiores.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Kernels de atención cuantizada int8 para GPUs Turing (sm75); no es una arquitectura de modelo neuronal |
| Parametros totales | No aplica (librería de inferencia) |
| Parametros activos | No aplica |
| Longitud de contexto | No disponible (depende del modelo que use la librería) |
| Tipos de cuantizacion | int8 por bloques en los kernels de atención (`per_block_int8`); conversiones internas fp16 y downcast/upcast de fp32 |
| Idiomas soportados | No disponible |
| Licencia | MIT |
| Formato de pesos | No aplica a pesos de modelo. Distribución como paquete `sageattention/` con extensiones `.pyd` (`_qattn_sm80.cp313-win_amd64.pyd`, `_fused.cp313-win_amd64.pyd`) y rueda `.whl` |
| Plataforma | Windows x64, Python 3.13 (cp313), PyTorch 2.16.0+cu134 (CUDA 13.4) |
| GPU objetivo | Turing sm75: RTX 2080, RTX 2080 Ti, Tesla T4 y similares |
| Tamano del repositorio | 0,0 GB segun Hugging Face; artefactos documentados de 7,58 MB y 446 KB |

## Arquitectura y entrenamiento

No es un modelo de aprendizaje profundo. SageAttention es una implementación de kernels CUDA optimizados para el cálculo de atención en mecanismos de tipo transformer, que cuantiza los tensores de query y key a int8 por bloques para aprovechar los Tensor Cores int8 disponibles en las GPUs Turing. La capa Python (`core.py`) proviene de la línea del fork 2.1.2 de Ph0rk0z y añade despacho nativo a kernels sm75, un fallback a SDPA cuando se detectan NaN o máscaras de atención, y un parche fp32 que convierte la entrada a fp16, ejecuta el kernel int8 y vuelve a convertir.

El componente principal, `_qattn_sm80.cp313-win_amd64.pyd` (7,58 MB), es el kernel del fork de Ph0rk0z optimizado para Turing. Se incluye, solo como archivo de referencia, el kernel oficial 2.2.0 compilado para compute_75 (`_qattn_sm80.ours220.bak.pyd`), que ha de ser descartado porque dispara el error CUDA 719 al ejecutarse. La model card documenta además la rueda `sageattention-2.2.0-cp313-cp313-win_amd64.whl`, construida a mano desde el código fuente oficial 2.2.0 con `compute_75`, cuyo `setup.py` se parcheó para corregir la contaminación de macros `TORCH_EXTENSION_NAME` entre las cuatro extensiones compiladas.

## Capacidades

- Ejecución de kernels de atención cuantizada int8 sobre GPUs Turing (sm75) bajo Windows x64.
- Integración directa con el ecosistema PyTorch, sustituyendo a la función de atención de SDPA en llamadas a `sageattn()`.
- Compatibilidad con flujos de ComfyUI, conforme a las etiquetas de la model card.
- Modo causal y no causal en fp16.
- Convertio automático fp32 a fp16 y vuelta, para entradas en fp32.
- Fallback automático a SDPA cuando la atención recibe una máscara (`attn_mask`) o cuando detecta NaN.
- Los kernels de cuantización (`_fused`) están compilados como extensiones independientes (446 KB).

## Casos de uso

- **Acelerar la generación de imágenes en ComfyUI sobre RTX 2080 Ti**: sustituir la atención predeterminada por SageAttention reduce el tiempo por paso en difusión de alta resolución, manteniendo una fidelidad numérica medida con coseno 0,999950.
- **Inferencia de modelos de lenguage en GPU Turing**: los kernels int8 aprovechan los Tensor Cores de la T4 o la RTX 2080 Ti, GPUs habituales en servidores y estaciones de trabajo de perfil económico donde las bibliotecas de atención modernas suelen descartar sm75.
- **Evaluación de modelos en centros de investigación con hardware antiguo**: permite ejecutar configuraciones con secuencias largas (por ejemplo, S4096 con 24 cabezas y dimensión 128 en su caso de referencia) sin cambiar la GPU.
- **Despliegue en infraestructura con Tesla T4**: al ser T4 una GPU de computación con sm75 ampliamente usada en servidores, el paquete cubre instalaciones Windows bloqueadas por drivers o cuentas fuera de Linux.
- **Prototipado con Python 3.13**: proyectos que ya han migrado a Python 3.13 y PyTorch con CUDA 13.4 no tienen kernels oficiales sm75 funcionales, y este paquete cubre esa brecha.
- **Pruebas de fidelidad numérica de compilaciones cuantizadas**: los scripts de verificación de la model card (max_err y coseno frente a SDPA) sirven de referencia para validar builds propios de kernels int8.
- **Respaldar la migración de extensiones CUDA en proyectos internos**: la documentación de los nueve problemas resueltos (especialmente la contaminación de `TORCH_EXTENSION_NAME` y la compilación con rutas CJK) sirve de guía práctica para compilar extensiones de PyTorch en Windows con MSVC.

## Benchmarks y rendimiento

La model card incluye una tabla de verificación ejecutada en una RTX 2080 Ti de 22 GB comparando SageAttention frente a SDPA de PyTorch. Los datos corresponden a las pruebas del autor y no a benchmarks de terceros.

| Caso | Prueba | Resultado |
|---|---|---|
| 1 | fp16 no causal | max_err = 0,0046; cos = 0,999950 |
| 2 | fp16 causal | max_err = 0,0334; cos = 0,999961 |
| 3 | attn_mask con fallback automático a SDPA | max_err = 0,0000; cos = 1,0 |
| 4 | Entrada fp32 (downcast a fp16, upcast) | cos = 0,999950 |
| 5 | Tiempo B1H24S4096D128 en fp16 | SDPA 7,20 ms; SageAttention 3,64 ms (1,98×) |

No hay resultados de MMLU, HumanEval, GSM8K ni de ningún benchmark de modelo de lenguaje en la información disponible, ya que el artefacto no contiene un modelo de lenguaje.

## Requisitos de hardware

- GPU Turing con compute capability 7.5: RTX 2080, RTX 2080 Ti o Tesla T4. El autor verificó el paquete en una RTX 2080 Ti con 22 GB de VRAM.
- Requiere Windows x64, Python 3.13 (cp313) y PyTorch 2.16.0+cu134 (CUDA 13.4). Las extensiones `.pyd` están ligadas a la ABI de cp313, por lo que no funcionan con otras versiones de Python.
- Si se compila desde código fuente, se necesita el toolkit CUDA 13.4 completo (`CUDA_HOME` configurado de forma explícita), el compilador `cl` de MSVC en el PATH y una ruta de compilación íntegramente ASCII para evitar efectos del truncado de rutas CJK por parte de MSVC.
- La VRAM necesaria depende del modelo que use la librería, no del paquete en sí.
- Instalación: opción A, copiar la carpeta `sageattention/` sobre `<venv>\Lib\site-packages\sageattention\`; opción B, instalar la rueda `.whl` y después sobrescribir `_qattn_sm80.cp313-win_amd64.pyd` por el del fork, porque el kernel oficial 2.2.0 compilado para compute_75 dispara el error 719.
- Latencias medidas por el autor: SDPA 7,20 ms frente a SageAttention 3,64 ms en el caso B1H24S4096D128 (fp16). El throughput no está disponible como cifra independiente.
- No hay información de compatibilidad con vLLM, llama.cpp, Ollama o TGI. La model card menciona ComfyUI como entorno de uso.

## Comparativa con modelos similares

| Componente | SageAttention-SM75-cp313-cu134 | Kernels oficiales SageAttention 2.2.0 (sm80) | SDPA de PyTorch |
|---|---|---|---|
| Compute capability objetivo | sm75 (Turing) | sm80 (Ampere y superiores) | sm70 en adelante |
| Uso en RTX 2080 Ti | Sí, verificado (1,98×) | Crashea con CUDA error 719 | Sí, referencia (7,20 ms) |
| Cuantización int8 | Sí, por bloques | Sí, por bloques | No |
| Python / PyTorch | 3.13 / 2.16.0+cu134 | Según build oficial | Según versión instalada |
| Licencia | MIT | Apache-2.0 (según repositorio oficial; no confirmado en la búsqueda) | BSD-3-Clause (PyTorch) |
| Disponibilidad | Repositorio de B1ack99 en Hugging Face (0 descargas, 0 likes) | Repositorio de SageAttention | Integrado en PyTorch |

No hay más modelos comparables en la información proporcionada. La referencia al paper de SageAttention (mejora prometida de 1,7 a 2,0×) aparece en la model card sin enlace directo.

## Limitaciones y advertencias

- El paquete está ligado a Python 3.13, PyTorch 2.16.0+cu134 y Windows x64. No funcionará con otras combinaciones de versión.
- El kernel principal es del fork de Ph0rk0z, es decir, tiene una línea de código distinta de la oficial 2.2.0; el autor indica que los metadatos de pip pueden seguir indicando 2.2.0.
- El kernel oficial 2.2.0 compilado para compute_75 se incluye solo como archivo de referencia y produce un fallo de lanzamiento CUDA 719 (error pegajoso) si se usa como kernel principal.
- La corrección `pip install --no-deps kornia==0.10.0` es necesaria en un flujo de ComfyUI 0.50.0 porque kornia 0.8.3 usa `torch.jit.script`, eliminado en PyTorch 2.16. Sin ella, fallan tres módulos básicos y tres paquetes de nodos personalizados.
- La verificación numérica del caso causal (max_err = 0,0334) es menos estricta que la del no causal.
- La model card no informa sobre sesgos, alucinación ni limitaciones lingüísticas, porque el artefacto no es un modelo de lenguaje.
- La licencia MIT permite uso comercial, pero el autor no ha documentado la compatibilidad con términos de licencias de modelos que dependan de SageAttention.
- El repositorio tiene 0 descargas y 0 likes y 0,0 GB de tamaño registrado, por lo que la difusión y elaboración del paquete es de un único autor y una única fecha.
- La model card no documenta enlaces al código fuente, a la rueda ni a los kernels oficiales.

## Enlaces

- Hugging Face: https://huggingface.co/B1ack99/SageAttention-SM75-cp313-cu134
- SageAttention (repositorio del proyecto, citado en la model card; enlace no confirmado en la búsqueda): no disponible
- Fork de Ph0rk0z (citado en la model card): no disponible
- Paper de SageAttention (referenciado en la model card): enlace no disponible
- Rueda `sageattention-2.2.0-cp313-cp313-win_amd64.whl` dentro del repositorio de Hugging Face (ruta `wheel_2.2.0_sm75_源码编译\`): https://huggingface.co/B1ack99/SageAttention-SM75-cp313-cu134/tree/main
