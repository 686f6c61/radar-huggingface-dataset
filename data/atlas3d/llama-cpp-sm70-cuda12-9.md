# Atlas3D/llama.cpp-sm70-cuda12.9

## Resumen

`Atlas3D/llama.cpp-sm70-cuda12.9` no es un modelo de lenguaje, sino una distribucion binaria de `llama.cpp` compilada especificamente para GPU NVIDIA Volta (`sm_70`, Tesla V100) con CUDA 12.9. El autor, Atlas3D, la publica bajo licencia MIT con el objetivo de cubrir un hueco que CUDA 13.0 dejo abierto: la eliminacion del soporte de compilacion y de librerias CUDA para Volta. Incluye un parche para evitar un fallo de despacho de Flash Attention con MMA de 16 columnas en Volta y otro para omitir operaciones LoRA con escala efectiva cero.

El paquete ocupa 46,6 MB en formato `.tar.zst` y contiene los binarios (`llama-server`, `llama-cli`, `llama-bench`, `llama-quantize`, `llama-perplexity`, `test-backend-ops`), librerias compartidas, sumas SHA256, parches y ficheros de auditoria. Esta compilado desde el commit `f74e2fa` de `ggml-org/llama.cpp` con GCC 13.3.0 y NVCC 12.9.86. Es relevante para operadores con V100 que necesiten seguir ejecutando modelos GGUF en produccion tras la retirada de Volta en CUDA 13.

La release se publica con una advertencia explicita: un fallo historico de `MUL_MAT` con cuantizacion `Q5_1`/`F32` (NMSE 1,48022 veces el limite) no ha podido reproducirse porque no se guardaron las entradas aleatorias, por lo que `REVALIDATION.json` queda en `passed: false` y `release_ready: false`, sin marcador `BUILD-OK`.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | No aplica: distribucion binaria de `llama.cpp` (runtime de inferencia GGUF), no un modelo |
| Parametros totales | No disponible (no es un modelo) |
| Parametros activos | No disponible (no es un modelo) |
| Longitud de contexto | No disponible (depende del modelo GGUF cargado) |
| Tipos de cuantizacion | Soporta los formatos GGUF de `llama.cpp`; validado numericamente solo con `Q4_K_M` y parcialmente con `Q5_1` |
| Idiomas soportados | No disponible (depende del modelo cargado) |
| Licencia | MIT |
| Formato de pesos | No aplica: el paquete es un archivo `.tar.zst` con binarios y librerias; los pesos GGUF los aporta el usuario |

## Arquitectura y entrenamiento

No aplica en el sentido habitual: no hay arquitectura de red neuronal ni entrenamiento. El artefacto es un build de `llama.cpp` compilado con NVCC 12.9.86 y GCC 13.3.0 contra el commit `f74e2fa6a31cc33ab4ee4ae516641cfe62df3924` (version `0.7.0-dev (build 1, commit f74e2fa-modified)`, que incluye el soporte `qwen35moe`). El codigo CUDA embebido apunta exclusivamente a `sm_70`, por lo que no funciona en GPU no Volta.

Sobre el upstream se aplican dos parches: `sm70-flash-attention.patch` (SHA256 `fd61cc17...`) evita el despacho MMA de 16 columnas no soportado en Volta dentro de `ggml/src/ggml-cuda/fattn.cu` y cae al kernel de 32 columnas existente; `source-local.patch` (SHA256 `f1886f55...`) omite operaciones de adaptadores LoRA cuando la escala efectiva es cero en `src/llama-graph.cpp`. La validacion numerica cubre 8 familias filtradas de `test-backend-ops` con 29.352 casos superados y 5.379 no soportados o saltados, mas inferencia solo texto sobre `MiniCPM-V-4_7-35B-A3B-Q4_K_M.gguf` con 1.020 posiciones evaluadas y perplejidad aproximada de 1,155.

## Capacidades

- Ejecucion de modelos GGUF en GPU Volta (`sm_70`) mediante `llama-server`, `llama-cli`, `llama-bench`, `llama-quantize`, `llama-perplexity` y `test-backend-ops`.
- Servidor HTTP local con `llama-server` (pensado para enlazarse a localhost, ya que OpenSSL/HTTPS esta desactivado con `LLAMA_CURL=OFF`).
- Benchmarking de rendimiento con `llama-bench` y evaluacion de perplejidad con `llama-perplexity`.
- Cuantizacion de modelos con `llama-quantize` (solo se ha probado `--help`; no hay ejecucion completa validada).
- Soporte de LoRA con la correccion de escala cero incluida en `source-local.patch` (parche no probado segun la model card).
- Sin soporte multimodal validado: `libmtmd` no se ha probado.
- Sin NCCL multi-GPU y sin descargas HTTPS integradas.

## Casos de uso

- Inferencia de modelos GGUF en Tesla V100: el caso principal. Permite seguir sirviendo modelos en V100 tras la retirada de Volta en CUDA 13.0, usando CUDA 12.9 y driver R580 o superior.
- Servidor de inferencia local con `llama-server`: despliegue en un host Linux x86-64 con V100 PCIe 32 GB, enlazado a localhost y con modelos GGUF locales, sin dependencia de descargas HTTPS.
- Evaluacion de perplejidad en hardware Volta: `llama-perplexity` permite medir la calidad de modelos GGUF cuantizados antes de desplegarlos, usando la misma build que se usara en produccion.
- Benchmarking comparativo en V100: `llama-bench` facilita medir throughput y latencia por configuracion de cuantizacion y contexto en el mismo entorno compilado.
- Entornos aislados sin acceso a internet: al estar desactivado `LLAMA_CURL`, el binario encaja en redes air-gapped donde los modelos se copian manualmente al host.
- Auditoria de backend CUDA: `test-backend-ops` permite verificar la correccion numerica de las operaciones CUDA en `sm_70` antes de aceptar una actualizacion del runtime.
- Flujos con adaptadores LoRA: el parche `source-local.patch` evita operaciones innecesarias cuando la escala efectiva es cero, util en pipelines que alternan adaptadores (aunque el parche no esta probado).

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible. La model card indica que las tablas de velocidad del README y de `RELEASE-NOTES.md` no tienen ficheros JSON ni logs de benchmark asociados en el repositorio, y que `REVALIDATION.json` contiene `"speed_results": "placeholder requested"`.

Los unicos datos numericos de validacion disponibles son:

| Prueba | Resultado |
|---|---|
| `test-backend-ops` (8 familias filtradas) | 29.352 superados, 0 fallos, 5.379 no soportados o saltados |
| Inferencia texto `MiniCPM-V-4_7-35B-A3B-Q4_K_M.gguf` | 1.020 posiciones, PPL ~ 1,155 |
| `MUL_MAT` `Q5_1`/`F32` (historico) | NMSE 0,000740110 frente a limite 0,000500000 (1,48022x), no reproducible |

## Requisitos de hardware

- VRAM: no disponible como cifra fija; depende del modelo GGUF y del contexto. La validacion se hizo en una Tesla V100 PCIe de 32 GB.
- GPU: exclusivamente NVIDIA Volta (`sm_70`). Validado en Tesla V100 PCIe 32 GB; V100 SXM2 16 GB y Titan V no estan probados. No funciona en GPU no Volta.
- GPU de consumo: no aplica; el codigo CUDA embebido solo incluye `sm_70`.
- Sistema operativo: Linux x86-64 con `glibc >= 2.38`, `libstdc++` con `GLIBCXX_3.4.32` o superior y `libgomp`.
- CPU: x86-64 con SSE4.2, AVX, AVX2, FMA, F16C y BMI2 (`GGML_NATIVE=OFF`).
- Driver NVIDIA: compatible con Volta, `>= 575.57.08`; validado con `580.178.04`. R580 es la ultima rama que soporta Volta.
- Librerias externas: `libcudart.so.12`, `libcublas.so.12`, `libcublasLt.so.12` (preferiblemente de CUDA 12.9) y `libcuda.so.1` del driver. Las librerias de CUDA 13 no sustituyen a las de CUDA 12.
- Opciones de despliegue: binarios `llama-server`, `llama-cli`, `llama-bench`, `llama-quantize`, `llama-perplexity` y `test-backend-ops` incluidos en el archivo `.tar.zst`.
- Latencia y throughput: no disponibles; no hay datos de benchmark publicados en el repositorio.

## Comparativa con modelos similares

No disponible. No se han proporcionado datos de otras builds de `llama.cpp` para Volta ni de runtimes alternativos con los que comparar parametros, rendimiento o licencia.

## Limitaciones y advertencias

- Solo Volta (`sm_70`): el codigo CUDA embebido no funciona en GPU Ampere, Ada, Hopper ni anteriores.
- Estado de release no limpio: `REVALIDATION.json` registra `passed: false` y `release_ready: false`; no se emitio marcador `BUILD-OK`.
- Fallo historico sin explicar: `MUL_MAT` con `Q5_1`/`F32` (m=16, n=1, k=256) supero el limite de NMSE en 1,48022 veces y no se puede reproducir porque no se guardaron las entradas aleatorias.
- Validacion limitada: solo se comprobo inferencia de texto con un modelo (`MiniCPM-V-4_7-35B-A3B-Q4_K_M.gguf`); no se probaron `libmtmd` multimodal, `Tess-4.5-27B`, `llama-quantize` (solo `--help`), `source-local.patch`, borradores especulativos ni una imagen de sistema operativo aislada solo con runtime.
- Sin datos de rendimiento: las tablas de velocidad del README no tienen JSON ni logs de benchmark asociados.
- Sin librerias CUDA ni pesos GGUF incluidos: el host debe aportar el runtime CUDA 12 y los modelos.
- Sin NCCL ni HTTPS: no hay multi-GPU por NCCL y `LLAMA_CURL=OFF` desactiva OpenSSL; usar modelos locales y enlazar `llama-server` a localhost.
- Dependencia de driver: requiere driver Volta `>= 575.57.08`; R580 es la ultima rama con soporte de Volta, por lo que el entorno queda congelado en esa linea.
- Licencia MIT: permite uso comercial, pero el software se distribuye sin garantias y con el caveat de validacion incompleta descrito.

## Enlaces

- Hugging Face: https://huggingface.co/Atlas3D/llama.cpp-sm70-cuda12.9
- GitHub release `sm70-cuda12.9-f74e2fa`: https://github.com/Atlas3DSS/llama.cpp/releases/tag/sm70-cuda12.9-f74e2fa
- Commit upstream de `llama.cpp`: https://github.com/ggml-org/llama.cpp/commit/f74e2fa6a31cc33ab4ee4ae516641cfe62df3924
- Notas de CUDA 13.0 (retirada de Volta): https://docs.nvidia.com/cuda/archive/13.0.0/cuda-toolkit-release-notes/
- Notas de CUDA 12.9 Update 1: https://docs.nvidia.com/cuda/archive/12.9.1/cuda-toolkit-release-notes/index.html
- Guia de NVIDIA sobre CUDA 13.0 y soporte de Volta: https://developer.nvidia.com/blog/whats-new-and-important-in-cuda-toolkit-13-0/
