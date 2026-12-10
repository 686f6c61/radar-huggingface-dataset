# Atlas3D/llama.cpp-sm70-cuda12.9

## Resumen

`Atlas3D/llama.cpp-sm70-cuda12.9` no es un modelo de lenguaje, sino una distribución binaria de llama.cpp compilada específicamente para GPUs NVIDIA Volta (arquitectura `sm_70`, principalmente Tesla V100). El repositorio empaqueta el runtime `llama.cpp` en su versión `0.7.0-dev`, congelada en el commit upstream `f74e2fa6a31cc33ab4ee4ae516641cfe62df3924`, junto con dos parches locales (uno de ellos para corregir un fallo de despacho en Flash Attention con 16 columnas en Volta) y un conjunto de artefactos de validación.

El problema que aborda es la falta de soporte fiable de llama.cpp en hardware Volta, que NVIDIA ya no cubre con las versiones más recientes de CUDA y cuyos kernels requieren compilación específica para `sm_70`. La distribución incluye binarios precompilados con CUDA 12.9 y validaciones numéricas documentadas contra una CPU de referencia, lo que permite a operadores de V100 desplegar inferencia GGUF sin recompilar desde fuente.

La relevancia es acotada pero real: la V100 PCIe de 32 GB sigue siendo hardware abundante en entornos de investigación y clusters legacy, y este paquete ofrece una vía de despliegue reproducible con trazabilidad de fallos (incluido un fallo histórico de `Q5_1` en `MUL_MAT` que el autor documenta explícitamente como no resuelto). No incluye pesos de modelo; el consumidor debe aportar sus propios ficheros GGUF.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Runtime de inferencia llama.cpp (no es un modelo); kernels CUDA compilados para `sm_70` |
| Parametros totales | no disponible (no aplica) |
| Parametros activos | no disponible (no aplica) |
| Longitud de contexto | no disponible (depende del modelo GGUF cargado) |
| Tipos de cuantizacion | Soporta los formatos GGUF de llama.cpp; validado numéricamente con `Q4_K`, `Q6_K`, `F32`; `Q5_1` con fallo histórico sin resolver |
| Idiomas soportados | no disponible (depende del modelo cargado) |
| Licencia | MIT |
| Formato de pesos | GGUF (runtime); binarios distribuidos como `llama.cpp-f74e2fa-cuda12.9-sm70-linux-x64.tar.zst` (46.636.322 bytes) |

## Arquitectura y entrenamiento

No se trata de un modelo entrenado, sino de una cadena de herramientas de inferencia. El artefacto principal es un tarball con binarios de llama.cpp compilados para CUDA 12.9 y arquitectura `sm_70`, acompañado de `SHA256SUMS`, `REVALIDATION.json`, `REVALIDATION.md`, `VALIDATION.json` y `validation-corpus.txt` (estos dos últimos referenciados pero no publicados como ficheros independientes en la raíz del repositorio). Se incluyen dos parches: `source-local.patch`, que introduce un salto de LoRA con escala cero en `src/llama-graph.cpp` (sin pruebas de ejecución ni regresión registradas), y `sm70-flash-attention.patch`, que corrige un caso de crash en el despacho de 16 columnas de `FLASH_ATTN_EXT` en Volta.

La validación registrada cubre tres ejecuciones completas de `test-backend-ops` sobre 8 familias de operadores filtradas (`MUL_MAT.*`, `FLASH_ATTN_EXT`, `SSM_CONV.*`, `GATED_DELTA_NET.*`, `RMS_NORM`, `ROPE`, `SOFT_MAX`), con 29.352 casos soportados aprobados (9.784 por ejecución) y 5.379 casos no soportados omitidos. La verificación numérica de modelo se limita a inferencia de texto con un único GGUF (`MiniCPM-V-4_7-35B-A3B-Q4_K_M.gguf`, arquitectura `qwen35moe`) sobre cuatro ventanas de 512 tokens (1.020 posiciones puntuadas), con KLD media de 0,000597 frente a CPU, 99,510 % de coincidencia en top-p y 0,072694 % de diferencia relativa absoluta de perplejidad. El parche de Flash Attention se valida con 12.012 casos soportados en 3 ejecuciones completas sin fallos.

## Capacidades

- Ejecución de inferencia GGUF sobre GPUs NVIDIA Volta (`sm_70`), incluyendo Tesla V100 PCIe de 32 GB.
- Soporte de Flash Attention en Volta mediante parche específico (corrige el caso de crash con `hsk=128, hsv=128, nh=1, nr23=[8,1], kv=5003, nb=4`).
- Cobertura de operadores verificada en `MUL_MAT.*`, `FLASH_ATTN_EXT`, `SSM_CONV.*`, `GATED_DELTA_NET.*`, `RMS_NORM`, `ROPE` y `SOFT_MAX`.
- Compatibilidad con arquitecturas GGUF de tipo MoE (validado con `qwen35moe`).
- No incluye soporte de descarga de modelos por HTTPS (OpenSSL deshabilitado).
- No incluye soporte multi-GPU (NCCL deshabilitado).
- No incluye soporte multimodal verificado (`libmtmd.so.0.7.0` sin probar).
- No incluye decodificación especulativa validada (DSpark/MTP sin probar).

## Casos de uso

- Despliegue de inferencia en clusters legacy con Tesla V100: el paquete permite ejecutar modelos GGUF en V100 PCIe 32 GB sin recompilar llama.cpp desde fuente ni resolver manualmente las incompatibilidades de CUDA 12.9 con `sm_70`.
- Servicio de inferencia de texto en investigación: adecuado para cargas de trabajo con modelos MoE cuantizados en `Q4_K`/`Q6_K` sobre corpus de baja perplejidad, donde la validación numérica registrada (KLD 0,000597 frente a CPU) es representativa.
- Reproducibilidad de resultados: los artefactos `REVALIDATION.json`, `SHA256SUMS` y los parches permiten auditar la cadena de compilación y verificar la integridad del binario antes de desplegarlo.
- Benchmarking de hardware Volta: útil para comparar throughput de V100 frente a GPUs más modernas con la misma versión de llama.cpp, aunque las tablas de velocidad del README carecen de logs crudos asociados.
- Corrección de fallos de Flash Attention en Volta: el parche `sm70-flash-attention.patch` puede reutilizarse en compilaciones propias para evitar el crash en el caso de despacho de 16 columnas.
- Entornos aislados sin acceso a red: al tener OpenSSL deshabilitado, el binario es apropiado para despliegues air-gapped donde los GGUF se transfieren por otros medios.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible. Las tablas de velocidad de `llama-bench` y `llama-server` incluidas en el README y en `RELEASE-NOTES.md` no tienen logs crudos ni ficheros JSON asociados en el repositorio; `REVALIDATION.json` registra `"speed_results": "placeholder requested"`. Los únicos datos numéricos verificables son los de validación numérica (KLD, coincidencia top-p, diferencia de PPL) y los recuentos de casos de `test-backend-ops`, ya citados en la sección de arquitectura.

## Requisitos de hardware

- VRAM estimada: depende del GGUF cargado; el entorno validado es una Tesla V100 PCIe de 32 GB.
- GPU soportadas: exclusivamente Volta `sm_70` (Tesla V100 PCIe 32 GB validada; V100 SXM2/16 GB y Titan V no validadas). El código máquina CUDA embebido es solo `sm_70`, por lo que no funciona en GPUs no Volta.
- Cabe en GPU consumer: no, al estar compilado únicamente para `sm_70`; las RTX consumer (Turing, Ampere, Ada) no están cubiertas.
- Opciones de despliegue: binarios `llama.cpp` incluidos en el tarball; no se documenta integración con vLLM, TGI, Ollama ni llama-cpp-python.
- Latencia y throughput: no disponibles (las tablas del README carecen de logs de respaldo).
- Requisitos de sistema: driver NVIDIA `580.178.04` en el host de validación, glibc y CPU ISA no especificados; validado sobre un directorio preexistente desempaquetado, no sobre una imagen de sistema limpia.

## Comparativa con modelos similares

| Distribución | Hardware objetivo | Versión upstream | Parches incluidos | Validación numérica | Licencia |
|---|---|---|---|---|---|
| `Atlas3D/llama.cpp-sm70-cuda12.9` | Volta `sm_70` (V100 PCIe 32 GB) | `f74e2fa` (0.7.0-dev, 2026-10-20) | `source-local.patch`, `sm70-flash-attention.patch` | Sí, limitada a un GGUF y 1.020 posiciones | MIT |
| llama.cpp upstream (ggml-org) | Multi-arquitectura | Última disponible | No | No documentada por release | MIT |
| Compilaciones CUDA comunitarias para V100 | Volta `sm_70` | Variable | Variable | Generalmente no documentada | Variable |

No se dispone de información sobre otras distribuciones comparables con validación numérica publicada; los datos de la tabla se limitan a lo que consta en la información proporcionada.

## Limitaciones y advertencias

- Fallo histórico de `Q5_1` sin resolver: un caso `Q5_1`/`F32` `MUL_MAT` (`m=16, n=1, k=256`) registró NMSE 0,000740110 frente al límite 0,000500000 (1,48022×) sin guardar los tensores de entrada, por lo que no se puede descartar un defecto aritmético de `Q5_1` en CUDA Volta.
- `REVALIDATION.json` registra `passed: false` y `release_ready: false`; la puerta interna de calificación de release está marcada como falsificada.
- Alcance numérico estrecho: un solo modelo (`MiniCPM-V-4_7-35B-A3B-Q4_K_M.gguf`), solo texto, cuatro ventanas de 512 tokens y corpus de baja perplejidad (PPL ~ 1,155). No hay validación para otras arquitecturas, cuantizaciones, contextos largos ni entradas multimodales.
- `source-local.patch` (salto de LoRA con escala cero) no tiene prueba de ejecución ni regresión registrada.
- `llama-quantize` solo se probó con `--help` (código de salida 1), no sobre una carga real de cuantización.
- Validación en un único hardware y una única GPU, sin aislamiento; no se garantiza compatibilidad con imágenes de sistema limpias, otras SKUs Volta, GPUs no Volta, ISAs de CPU antiguas ni configuraciones multi-GPU.
- OpenSSL deshabilitado: no se pueden descargar modelos por HTTPS desde el propio runtime.
- NCCL deshabilitado: sin soporte multi-GPU.
- `libmtmd.so.0.7.0` sin probar: el soporte multimodal no está verificado.
- Binarios congelados en un snapshot upstream de 2026-10-20; no incorporan correcciones ni parches de seguridad posteriores.
- Artefactos de validación incompletos: `VALIDATION.json` y `validation-corpus.txt` no se publican como ficheros independientes en la raíz del repositorio.
- Licencia MIT: permite uso comercial, pero el autor no ofrece garantías sobre defectos de corrupción silenciosa, memoria o concurrencia en configuraciones no probadas.

## Enlaces

- Repositorio en Hugging Face: https://huggingface.co/Atlas3D/llama.cpp-sm70-cuda12.9
- Upstream llama.cpp (commit congelado): https://github.com/ggml-org/llama.cpp/tree/f74e2fa6a31cc33ab4ee4ae516641cfe62df3924
- Documentación de llama.cpp: https://github.com/ggml-org/llama.cpp/tree/master/docs
- No se han encontrado en la información proporcionada enlaces adicionales a papers, blogs, demos o repositorios asociados.
