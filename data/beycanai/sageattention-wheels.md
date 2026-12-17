# beycanai/sageattention-wheels

## Resumen

`beycanai/sageattention-wheels` no es un modelo de lenguaje, sino un repositorio de distribucion de wheels precompiladas de SageAttention 2.2.0 para Linux x86_64. SageAttention es una biblioteca de kernels CUDA de atencion cuantizada (QK en int8, PV en fp16) desarrollada por el grupo thu-ml, orientada a acelerar la inferencia de modelos de difusion y transformers en GPUs NVIDIA. Este repositorio empaqueta los kernels sin modificar (tag `v2.2.0`) en un wheel por cada combinacion de version de Python, release menor de torch y build de CUDA, con soporte para compute capabilities 8.0, 8.6, 8.9 y 12.0.

El proposito practico es evitar la compilacion manual de SageAttention, que historicamente ha sido fragil por la dependencia exacta entre torch, CUDA y el toolkit de nvcc. El repositorio incluye un `manifest.json` con URL, sha256, version de Python, torch, CUDA y arquitecturas de cada wheel, consumido automaticamente por el nodo Patch Sage Attention del paquete ComfyUI-BCNodes. Es relevante para usuarios de ComfyUI que quieran acelerar la generacion de imagen y video con Qwen-Image, Wan u otros modelos de difusion, donde la version 1.0.6 de SageAttention instalada via pip produce imagenes negras.

El repositorio ocupa 0.2 GB y no contiene pesos de ningun modelo. Los wheels cubren Python 3.12 y 3.14, torch 2.10, 2.14 y 2.15, y builds de CUDA cu128, cu130, cu132, cu134.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | No aplica (repositorio de wheels de kernels CUDA, no un modelo) |
| Parametros totales | No disponible |
| Parametros activos | No disponible |
| Longitud de contexto | No disponible |
| Tipos de cuantizacion | QK int8, PV fp16 (kernel `sageattn_qk_int8_pv_fp16_cuda`) |
| Idiomas soportados | No disponible |
| Licencia | Apache 2.0 |
| Formato de pesos | Wheels `.whl` (Python) con extensiones `.so` compiladas para sm_80, sm_86, sm_89, sm_120 |

## Arquitectura y entrenamiento

No aplica en el sentido habitual: no hay un modelo entrenado. El contenido son kernels CUDA de atencion cuantizada compilados contra versiones concretas de torch y CUDA. Cada wheel se construyo en Ubuntu 22.04 (glibc 2.35, gcc 11) con un entorno virtual limpio por wheel, usando el nvcc de la version exacta de CUDA de torch, `TORCH_CUDA_ARCH_LIST="8.0;8.6;8.9;12.0"`, `NVCC_APPEND_FLAGS="--threads 1"`, `EXT_PARALLEL=1` y `pip wheel . --no-build-isolation --no-deps`.

Los unicos cambios respecto al codigo fuente original son la etiqueta local de version (`2.2.0+cu128torch2.10`) y, en releases de torch cuyos headers exigen C++20, el cambio de `-std=c++17` a `-std=c++20` en `setup.py`. Cada `.so` se verifico con `cuobjdump --list-elf` para confirmar la presencia de sm_80, sm_86, sm_89 y sm_120. Cada wheel se instalo con `--no-deps` en un entorno limpio sobre cada GPU de prueba; se comprobo que el import funciona, que `sageattn_qk_int8_pv_fp16_cuda` devuelve una salida finita con similitud coseno superior a 0.99 frente a torch SDPA y que los ficheros de torch no se modifican.

## Capacidades

- Aceleracion de la atencion en inferencia de modelos de difusion y transformers mediante kernels CUDA cuantizados (QK int8, PV fp16).
- Soporte de las siguientes arquitecturas de GPU: sm_80 (A100), sm_86 (RTX 3090, A6000, A4000), sm_89 (RTX 4090, L40S) y sm_120 (RTX 5090, RTX PRO Blackwell).
- Integracion automatica con ComfyUI a traves del nodo Patch Sage Attention de ComfyUI-BCNodes, que lee `manifest.json` en tiempo de instalacion y elige el wheel compatible.
- Instalacion sin recompilacion mediante `pip install --no-deps` del wheel correspondiente.
- Verificacion de fidelidad numerica frente a torch SDPA (similitud coseno 0.99993 en los casos medidos).
- No incluye capacidad de generacion de texto, vision, tool calling, agentes ni multilingue: no es un modelo.

## Casos de uso

- Aceleracion de ComfyUI en produccion: instalar el wheel que coincide con la version de Python, torch y CUDA del entorno para reducir el tiempo de atencion en pipelines de generacion de imagen y video. El nodo Patch Sage Attention de ComfyUI-BCNodes automatiza la seleccion del wheel a partir de `manifest.json`.
- Generacion de imagen con Qwen-Image: sustituir la version 1.0.6 instalada via `pip install sageattention`, que produce imagenes negras, por el wheel 2.2.0 correspondiente a la GPU y al entorno.
- Generacion de video con Wan: mismo escenario que el anterior, donde la version 1.0.6 tambien produce imagenes negras; el wheel 2.2.0 con kernels sm_80/86/89/120 resuelve el problema sin recompilar.
- Despliegue en entornos con torch fijado: usar `--no-deps` para instalar el wheel sin alterar la version de torch existente, algo critico en servidores con dependencias bloqueadas.
- Entornos sin wheel compatible: ejecutar `tools/install_sageattention.sh` de ComfyUI-BCNodes, que localiza el toolkit CUDA adecuado, instala headers si faltan, dimensiona los trabajos de compilacion segun la RAM libre y verifica el kernel en cada GPU.
- Validacion de integridad en CI: descargar el wheel y comprobar el sha256 contra `manifest.json` antes de instalarlo en imagenes de contenedor reproducibles.
- Benchmarking de atencion cuantizada: usar los wheels como base para medir el speedup de SageAttention frente a torch SDPA en distintas GPUs y configuraciones de secuencia.

## Benchmarks y rendimiento

Resultados de `sageattn_qk_int8_pv_fp16_cuda` frente a torch SDPA (bf16, forma (1, 24, N, 128), HND), cada wheel en un entorno limpio con su propio torch. La similitud coseno se calcula frente a SDPA en float32; los tiempos son por llamada.

| Wheel | GPU | Coseno | N=4096: SDPA / Sage | Speedup | N=16384: SDPA / Sage | Speedup |
|---|---|---|---|---|---|---|
| 2.2.0+cu130torch2.14 | RTX 4090 | 0.99993 | 1.382 / 1.027 ms | 1.35x | 24.135 / 19.483 ms | 1.24x |
| 2.2.0+cu132torch2.14 | RTX 4090 | 0.99993 | 1.407 / 1.117 ms | 1.26x | 24.141 / 19.094 ms | 1.26x |
| 2.2.0+cu132torch2.15 | RTX 4090 | 0.99993 | 1.383 / 1.166 ms | 1.19x | 24.133 / 19.258 ms | 1.25x |
| 2.2.0+cu134torch2.15 | RTX 4090 | 0.99993 | 1.42 / 1.129 ms | 1.26x | 24.561 / 19.425 ms | 1.26x |
| 2.2.0+cu128torch2.10 | RTX 4090 | 0.99993 | datos truncados en la model card | no disponible | no disponible | no disponible |

El resto de filas (RTX 5090, RTX A4000, cp314) aparecen truncadas en la informacion proporcionada.

## Requisitos de hardware

- GPU compatibles: A100 (sm_80), RTX 3090 / A6000 / A4000 (sm_86), RTX 4090 / L40S (sm_89), RTX 5090 y RTX PRO Blackwell (sm_120).
- GPUs no cubiertas por los wheels: Hopper H100 / H200 (sm_90), B200 (sm_100), Turing y anteriores. En esos casos hay que compilar con `tools/install_sageattention.sh`.
- VRAM: no aplica como requisito propio del wheel; depende del modelo de difusion o transformer que se acelere.
- Entorno de software: Linux x86_64, glibc 2.35 (Ubuntu 22.04), Python 3.12 o 3.14, torch 2.10 / 2.14 / 2.15, CUDA cu128 / cu130 / cu132 / cu134. El wheel exige el mismo release menor de torch con el que se compilo (cualquier patch de ese release) y el mismo build de CUDA; no carga en otro torch.
- Opciones de despliegue: instalacion directa con `pip install --no-deps` del wheel; integracion en ComfyUI via ComfyUI-BCNodes; compilacion desde fuente con `tools/install_sageattention.sh` para entornos sin wheel compatible.
- Latencia y throughput: segun la tabla de benchmarks, en RTX 4090 con N=4096 los tiempos por llamada van de 1.027 a 1.166 ms (speedups de 1.19x a 1.35x) y con N=16384 de 19.094 a 19.483 ms (speedups de 1.24x a 1.26x).

## Comparativa con modelos similares

No disponible: el repositorio no es un modelo, por lo que no hay comparativa de parametros, contexto ni rendimiento de modelo. Como referencia de la biblioteca subyacente, SageAttention 2.2.0 compite con torch SDPA (incluido en los propios benchmarks) y con la version 1.0.6 de SageAttention, que la model card senala como causante de imagenes negras en Qwen-Image y Wan.

## Limitaciones y advertencias

- No es un modelo: no genera texto, no tiene pesos, no soporta tool calling ni agentes. Cualquier evaluacion como modelo de IA es incorrecta.
- Cobertura de GPU limitada: no hay kernels para Hopper (H100 / H200, sm_90), B200 (sm_100), Turing ni anteriores. En esas GPUs hay que compilar desde fuente.
- Dependencia estricta de version: el wheel solo carga en el mismo release menor de torch y el mismo build de CUDA con el que se compilo. Un cambio de patch de torch dentro del mismo release menor es aceptable, pero cambiar de release menor o de CUDA no.
- Riesgo de conflicto con instalaciones previas: es necesario desinstalar SageAttention 1.x (`pip uninstall sageattention`) antes de instalar el wheel; la 1.0.6 produce imagenes negras en Qwen-Image y Wan.
- Instalacion con `--no-deps` obligatoria para no alterar la version de torch del entorno.
- Solo Linux x86_64; no hay wheels para Windows ni macOS.
- Python limitado a 3.12 y 3.14 en los wheels publicados; otras versiones requieren compilacion.
- Licencia Apache 2.0: permite uso comercial, pero el usuario debe cumplir las obligaciones de atribucion y aviso de cambios de dicha licencia.
- Los kernels se verificaron con similitud coseno superior a 0.99 frente a SDPA, pero la cuantizacion int8 en QK introduce una degradacion numerica no nula que puede afectar a tareas sensibles a precision.
- El repositorio tiene 0 descargas y 0 likes en el momento de la consulta; no hay evidencia publica de adopcion ni de incidencias reportadas por terceros.

## Enlaces

- Repositorio en Hugging Face: https://huggingface.co/beycanai/sageattention-wheels
- SageAttention (codigo fuente original): https://github.com/thu-ml/SageAttention
- ComfyUI-BCNodes (consumidor de `manifest.json`): https://github.com/0xBeycan/ComfyUI-BCNodes
- Wheel de ejemplo (cp312, cu128, torch 2.10): https://huggingface.co/beycanai/sageattention-wheels/resolve/main/cp312/sageattention-2.2.0%2Bcu128torch2.10-cp312-cp312-linux_x86_64.whl
