# beycanai/sageattention-wheels

## Resumen

`beycanai/sageattention-wheels` no es un modelo de IA, sino un repositorio de distribucion de wheels precompilados de SageAttention 2.2.0, una libreria de kernels CUDA de atencion cuantizada desarrollada por el grupo thu-ml (Universidad de Tsinghua). El autor del repo, beycanai, empaqueta los kernels sin modificar del tag `v2.2.0` de SageAttention para Linux x86_64 y Python 3.12, generando un wheel por cada combinacion de version menor de PyTorch y build de CUDA.

El problema que resuelve es practico: compilar SageAttention desde fuente es propenso a errores porque exige que el toolkit CUDA coincida exactamente con el build de PyTorch instalado, ademas de cabeceras y flags especificos. Estos wheels eliminan esa friccion en entornos ComfyUI, donde SageAttention se usa para acelerar la atencion en modelos de difusion como Qwen-Image o Wan.

Cada wheel incluye kernels para compute capabilities 8.0, 8.6, 8.9 y 12.0, cubriendo A100, RTX 3090, A6000, A4000, RTX 4090, L40S, RTX 5090 y RTX PRO Blackwell. No cubre Hopper (H100/H200, sm_90), B200 (sm_100) ni Turing o anteriores. El repo incluye un `manifest.json` que el pack ComfyUI-BCNodes lee en tiempo de instalacion para seleccionar el wheel correcto.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | No aplica (libreria de kernels CUDA de atencion, no un modelo neuronal) |
| Parametros totales | No aplica |
| Parametros activos | No aplica |
| Longitud de contexto | No aplica |
| Tipos de cuantizacion | No aplica (los kernels operan con QK int8 y PV fp16 en `sageattn_qk_int8_pv_fp16_cuda`) |
| Idiomas soportados | No disponible (no es un modelo de lenguaje) |
| Licencia | Apache 2.0 |
| Formato de pesos | No aplica; se distribuyen wheels `.whl` (binarios `.so` con kernels compilados) |

## Arquitectura y entrenamiento

No aplica en el sentido habitual: no hay un modelo entrenado. SageAttention 2.2.0 implementa kernels de atencion con cuantizacion de las matrices QK a int8 y de la multiplicacion PV a fp16, disenados para sustituir a `torch.nn.functional.scaled_dot_product_attention` (SDPA) en pipelines de difusion con una perdida de fidelidad minima (cosine similarity superior a 0.9999 frente a SDPA en fp32, segun las pruebas del autor).

Los wheels se compilaron en Ubuntu 22.04 (glibc 2.35, gcc 11), un venv limpio por wheel con la version de torch correspondiente desde download.pytorch.org, el nvcc de la version exacta de CUDA de torch, `TORCH_CUDA_ARCH_LIST="8.0;8.6;8.9;12.0"`, `NVCC_APPEND_FLAGS="--threads 1"` y `EXT_PARALLEL=1`. Los unicos cambios sobre el codigo fuente son la etiqueta local de version (`2.2.0+cu128torch2.10`) y, para versiones de torch cuyas cabeceras exigen C++20, el cambio de `-std=c++17` a `-std=c++20` en `setup.py`. Cada `.so` se verifico con `cuobjdump --list-elf` para confirmar la presencia de sm_80, sm_86, sm_89 y sm_120.

## Capacidades

- Aceleracion de la atencion en modelos de difusion dentro de ComfyUI mediante el nodo Patch Sage Attention de ComfyUI-BCNodes.
- Seleccion automatica del wheel adecuado a partir de `manifest.json`, que lista URL de descarga, sha256, version de Python, version menor de torch, build de CUDA, arquitecturas y GPUs probadas.
- Compatibilidad con seis combinaciones de torch y CUDA: cu128/torch 2.10, cu130/torch 2.10, cu130/torch 2.14, cu132/torch 2.14, cu132/torch 2.15 y cu134/torch 2.15.
- Instalacion con `--no-deps` para no alterar la instalacion de PyTorch existente.
- Script alternativo `tools/install_sageattention.sh` en ComfyUI-BCNodes para compilar contra el entorno propio cuando ningun wheel coincide (otra version de Python, torch o CUDA, o GPU fuera de la lista).
- Verificacion funcional en cada GPU de prueba: importacion correcta, salida finita y cosine similarity superior a 0.99 frente a SDPA, sin modificar archivos de torch.

## Casos de uso

- Aceleracion de inferencia en ComfyUI con modelos de difusion: instalar el wheel correspondiente y activar el nodo Patch Sage Attention para reducir el tiempo por paso en pipelines de generacion de imagen, con speedups medidos de 1,18x a 1,4x en N=4096 y de 1,24x a 1,53x en N=16384 segun GPU y build.
- Despliegue reproducible en clusters con RTX 4090 o RTX 5090: fijar la combinacion torch/CUDA del entorno y descargar el wheel exacto por URL con hash sha256 verificado, evitando compilaciones locales divergentes entre nodos.
- Sustitucion de `pip install sageattention` 1.0.6 en produccion: esa version produce imagenes negras en Qwen-Image y Wan, por lo que migrar a estos wheels 2.2.0 elimina el fallo conocido.
- Integracion en imagenes Docker o entornos CI: el wheel se instala con `pip install --no-deps` sobre una base que ya tenga torch y CUDA, sin necesidad de toolkit CUDA ni compilador en la imagen final.
- Automatizacion de instalacion en packs de terceros: leer `manifest.json` para resolver en tiempo de instalacion el wheel que coincide con `torch.__version__` y `torch.version.cuda` del entorno del usuario.
- Entornos sin wheel compatible (H100, B200, otra version de Python): usar el script de compilacion del pack, que localiza o instala el toolkit CUDA adecuado, ajusta los trabajos de compilacion a la RAM libre y valida el kernel en cada GPU.

## Benchmarks y rendimiento

Resultados de `sageattn_qk_int8_pv_fp16_cuda` frente a torch SDPA en bf16, forma (1, 24, N, 128), HND, cada wheel en un venv limpio. Cosine similarity calculada frente a SDPA en float32; tiempos por llamada.

| Wheel | GPU | Cosine | N=4096: SDPA / Sage | Speedup | N=16384: SDPA / Sage | Speedup |
|---|---|---|---|---|---|---|
| 2.2.0+cu130torch2.14 | RTX 4090 | 0.99993 | 1,382 / 1,027 ms | 1,35x | 24,135 / 19,483 ms | 1,24x |
| 2.2.0+cu132torch2.14 | RTX 4090 | 0.99993 | 1,407 / 1,117 ms | 1,26x | 24,141 / 19,094 ms | 1,26x |
| 2.2.0+cu132torch2.15 | RTX 4090 | 0.99993 | 1,383 / 1,166 ms | 1,19x | 24,133 / 19,258 ms | 1,25x |
| 2.2.0+cu134torch2.15 | RTX 4090 | 0.99993 | 1,420 / 1,129 ms | 1,26x | 24,561 / 19,425 ms | 1,26x |
| 2.2.0+cu128torch2.10 | RTX 4090 | 0.99993 | 1,394 / 1,167 ms | 1,19x | 24,141 / 19,364 ms | 1,25x |
| 2.2.0+cu130torch2.10 | RTX 4090 | 0.99993 | 1,388 / 1,172 ms | 1,18x | 24,077 / 19,413 ms | 1,24x |
| 2.2.0+cu128torch2.10 | RTX 5090 | 0.99993 | 1,038 / 0,756 ms | 1,37x | 16,023 / 10,663 ms | 1,50x |
| 2.2.0+cu130torch2.10 | RTX 5090 | 0.99993 | 1,044 / 0,746 ms | 1,40x | 16,063 / 10,482 ms | 1,53x |
| 2.2.0+cu130torch2.14 | RTX 5090 | 0.99993 | 1,044 / 0,744 ms | (dato truncado en la model card) | no disponible | no disponible |

## Requisitos de hardware

- GPU con compute capability 8.0, 8.6, 8.9 o 12.0: A100, RTX 3090, A6000, A4000, RTX 4090, L40S, RTX 5090 y RTX PRO Blackwell.
- GPUs no cubiertas: Hopper (H100, H200, sm_90), B200 (sm_100), Turing y anteriores. En esos casos hay que compilar con el script del pack.
- Python 3.12 exclusivamente en los wheels publicados.
- Version menor de torch identica a la del wheel (cualquier patch de esa version menor) y mismo build de CUDA; el wheel no carga en otro torch.
- VRAM: no aplica como requisito propio de la libreria; el consumo lo determina el modelo de difusion que se ejecute.
- Despliegue: instalacion con `pip install --no-deps` del wheel correspondiente; no requiere toolkit CUDA ni compilador en el entorno de ejecucion.
- Throughput: segun la tabla de benchmarks, speedups de 1,18x a 1,40x en N=4096 y de 1,24x a 1,53x en N=16384, con mayor ganancia en RTX 5090 que en RTX 4090.

## Comparativa con modelos similares

| Aspecto | SageAttention 2.2.0 (estos wheels) | SageAttention 1.0.6 (PyPI) | torch SDPA (referencia) |
|---|---|---|---|
| Tipo | Kernels de atencion cuantizada int8/fp16 | Kernels de atencion cuantizada (version antigua) | Atencion estandar de PyTorch |
| Precompilado para torch 2.10-2.15 y CUDA 12.8-13.4 | Si, por combinacion | No | Incluido en torch |
| Fallo conocido en Qwen-Image y Wan | No documentado | Si, imagenes negras | No aplica |
| Fidelidad frente a SDPA fp32 | Cosine 0.99993 | No disponible | Referencia |
| Speedup medido | 1,18x a 1,53x | No disponible | 1,0x |
| Licencia | Apache 2.0 | Apache 2.0 | BSD-3-Clause |

## Limitaciones y advertencias

- No es un modelo de IA: no genera texto, codigo ni imagenes por si mismo; solo acelera la capa de atencion de otros modelos.
- Cobertura de hardware incompleta: sin soporte para H100, H200, B200, Turing ni GPUs anteriores a Ampere. En esos casos es obligatorio compilar desde fuente.
- Solo Python 3.12 en los wheels publicados; otras versiones requieren el script de compilacion.
- El wheel debe coincidir exactamente con la version menor de torch y el build de CUDA del entorno; una actualizacion de torch invalida la instalacion.
- Debe eliminarse antes cualquier SageAttention 1.x (`pip uninstall sageattention`); la convivencia de versiones no esta soportada.
- La instalacion con `--no-deps` es intencionada para no alterar torch, pero implica que las dependencias deben estar ya resueltas en el entorno.
- Los datos de rendimiento de la model card estan truncados para el wheel cu130/torch 2.14 en RTX 5090; no se dispone de esa cifra.
- El repo tiene 0 descargas y 0 likes en el momento de la consulta y fue creado el 2026-11-28, por lo que no hay historial de uso comunitario que valide los binarios mas alla de las pruebas del autor.
- Los kernels son los originales de SageAttention v2.2.0 sin modificar, pero la cadena de custodia de los binarios depende del autor del repo; conviene verificar el sha256 de `manifest.json` antes de instalar en produccion.

## Enlaces

- Repositorio en Hugging Face: https://huggingface.co/beycanai/sageattention-wheels
- SageAttention (upstream, thu-ml): https://github.com/thu-ml/SageAttention
- ComfyUI-BCNodes: https://github.com/0xBeycan/ComfyUI-BCNodes
- Manifest de wheels: https://huggingface.co/beycanai/sageattention-wheels (archivo `manifest.json` en la raiz del repo)
- PyTorch (descarga de builds): https://download.pytorch.org
