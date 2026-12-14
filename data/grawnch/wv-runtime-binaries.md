# Grawnch/wv-runtime-binaries

## Resumen

`Grawnch/wv-runtime-binaries` no es un modelo de lenguaje, sino un repositorio de artefactos de inferencia: librerías precompiladas con ABI de C, wheels de Python y binarios de servidor (`wv-serve`) que implementan el runtime propietario WV (version 1.5.23). Su función es ejecutar checkpoints cuantizados en formatos propios (WV-v6.x, DFlash2 SWZ4, WV6_4B38, PLE Q8_0) sobre GPUs NVIDIA, con detección automática de plataforma (Windows `win_amd64` y Linux `manylinux_2_28_x86_64`) y de arquitectura SM (`sm_70` a `sm_120a`).

El repositorio da soporte explícito a varios checkpoints publicados por el mismo autor: variantes de `Qwen4-35B-A3B` (modelo MoE con 35B totales y 3B activos), `Inkling-2-Mini`, `Hy4-Flash` y `Qwen3.8-27B` / `Qwen3.8-Flash-Next 180B`. La relevancia es operativa: quien quiera ejecutar esos checkpoints necesita estas librerías nativas, ya que los pesos no son compatibles con runtimes estándar como llama.cpp, vLLM o TGI.

El tamaño del repo es de 1,4 GB, dominado por los binarios CUDA (`wv_runtime_core` entre 36 MiB y 264 MiB según preset) y las wheels (98-99 MB cada una). Licencia Apache 2.0. No hay información sobre parámetros, contexto o idiomas porque el objeto del repo no es un modelo entrenado.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Runtime de inferencia nativo (C-ABI v5) con kernels CUDA precompilados; soporta checkpoints MoE y densos cuantizados en formatos WV |
| Parametros totales | no disponible (el repo contiene binarios, no pesos) |
| Parametros activos | no disponible (los checkpoints referenciados incluyen `Qwen4-35B-A3B`, MoE con 3B activos según su nombre) |
| Longitud de contexto | no disponible |
| Tipos de cuantizacion | WV-v6.3, WV-v6.4, WV-v6.6, DFlash2 SWZ4, WV6_4B38, PLE Q8_0, NVFP4-Hybrid; niveles 2.45, 2.50, 2.68, 2.96 y 3.84 bpw |
| Idiomas soportados | no disponible |
| Licencia | Apache 2.0 |
| Formato de pesos | no disponible para este repo; los checkpoints enlazados usan formatos propietarios WV (no safetensors/GGUF estándar) |

## Arquitectura y entrenamiento

Este repositorio no contiene un modelo entrenado ni datos de entrenamiento. Distribuye un runtime de inferencia: una librería central (`wv_runtime_core`) compilada para múltiples arquitecturas SM de NVIDIA (`sm_70`, `sm_75`, `sm_80`, `sm_86`, `sm_89`, `sm_90`, `sm_120`, `sm_120a`), con presets que agrupan varios targets en un único binario (por ejemplo `manylinux_2_28_x86_64:all` cubre siete SM en 256 MiB). ABI versión 5.

La innovación técnica declarada es el soporte de esquemas de compresión propios: cuantización DFlash2 SWZ4, WV6_4B38 con PLE Q8_0, NVFP4-Hybrid y niveles de 2,45 a 3,84 bits por peso. El runtime menciona además soporte para decodificación especulativa mediante `1L MTP` (multi-token prediction de una capa) y para modelos multimodales con `Image/Video 3D M-RoPE` en el caso de `Qwen4-35B-A3B`. La wheel de instalación auto-detecta sistema operativo y SM, descarga el binario correspondiente, verifica su SHA-256 contra `bins/binary_manifest.json` y lo cachea en local.

## Capacidades

- Ejecución de inferencia sobre GPUs NVIDIA con kernels CUDA precompilados para SM 70 a 120a.
- Detección automática de plataforma y GPU (`WvCoreLib().cuda_probe_device(0)`).
- Verificación de integridad de binarios mediante SHA-256.
- Servidor nativo `wv-serve` para Linux y Windows (ELF y PE respectivamente).
- Soporte declarado de checkpoints MoE (Qwen4-35B-A3B), densos (Qwen3.8-27B) y multimodales con visión y vídeo (3D M-RoPE).
- Soporte de decodificación especulativa vía MTP de una capa.
- Compatibilidad con cuantizaciones propietarias de 2,45 a 3,84 bpw y NVFP4 híbrido.
- No implementa tool calling, agentes ni capacidades lingüísticas por sí mismo: esas dependen del checkpoint que se cargue.

## Casos de uso

- Despliegue de `Qwen4-35B-A3B` en GPUs de 12 o 16 GB: las variantes `WV-v6.4-12GB-SM120` y `-16GB-SM120` permiten ejecutar un MoE de 35B totales en VRAM consumer gracias a la cuantización DFlash2 SWZ4.
- Servicio de inferencia en Windows: el binario `wv-serve-win_amd64.exe` (PE, 18,67 MiB) permite levantar un endpoint HTTP nativo sin depender de WSL ni de contenedores.
- Servicio de inferencia en Linux: `wv-serve-manylinux_2_28_x86_64` (ELF, 17,16 MiB) para despliegues en servidores con glibc 2.28 o superior.
- Pipelines multimodales imagen/vídeo: el checkpoint `Qwen4-35B-A3B` con 3D M-RoPE habilita tareas de comprensión de vídeo o imagen dentro del runtime WV.
- Evaluación de modelos de 180B en hardware limitado: `Qwen3.8-Flash-Next 180B` a 2,45 o 2,96 bpw permite probar un modelo de ese tamaño con un presupuesto de VRAM reducido.
- Integración en herramientas Python existentes: la wheel `wv_runtime_installer` (729 KB) se instala con `pip install --no-deps` y expone `WvCoreLib` como API Python, lo que facilita su uso desde notebooks o scripts.
- Distribución de binarios en entornos con verificación de integridad: el manifiesto SHA-256 permite auditar la cadena de suministro antes de ejecutar los binarios.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible.

## Requisitos de hardware

- GPU NVIDIA con arquitectura SM 70 o superior (Volta en adelante); los presets cubren `sm_70`, `sm_75`, `sm_80`, `sm_86`, `sm_89`, `sm_90`, `sm_120` y `sm_120a`.
- VRAM estimada: depende del checkpoint. Las variantes referenciadas sugieren 12 GB y 16 GB para `Qwen4-35B-A3B`; no hay cifras oficiales para el resto.
- GPUs recomendadas: no disponible de forma explícita; por los SM cubiertos, encajan A100 (`sm_80`), H100 (`sm_90`), RTX 30xx (`sm_86`), RTX 40xx (`sm_89`) y RTX 50xx (`sm_120`).
- Cabe en GPU consumer: sí, al menos las variantes de 12 y 16 GB de `Qwen4-35B-A3B` y las de 2,45-3,84 bpw.
- Opciones de despliegue: `wv-serve` (servidor nativo), wheel Python con `WvCoreLib`, o los binarios `.so` / `.dll` directamente. No hay soporte declarado para vLLM, llama.cpp, Ollama ni TGI.
- Latencia y throughput: no disponible.

## Comparativa con modelos similares

| Runtime | Formatos de pesos | Plataformas | Licencia | Despliegue |
|---|---|---|---|---|
| WV Runtime 1.5.23 | Propietarios WV (WV-v6.x, DFlash2 SWZ4, PLE Q8_0, NVFP4-Hybrid) | Windows x86_64, Linux x86_64 (glibc 2.28+) | Apache 2.0 | `wv-serve`, API Python, C-ABI |
| llama.cpp | GGUF | Windows, Linux, macOS | MIT | Servidor, CLI, bindings |
| vLLM | Safetensors, AWQ, GPTQ, FP8 | Linux | Apache 2.0 | Servidor OpenAI-compatible |
| TGI | Safetensors, AWQ, GPTQ | Linux | Apache 2.0 | Servidor |

La diferencia principal es que WV solo carga checkpoints publicados por el propio autor en formatos propietarios, mientras que los otros tres aceptan pesos estándar de Hugging Face. No hay datos de rendimiento comparativo publicados.

## Limitaciones y advertencias

- No es un modelo: no genera texto por sí mismo. Cualquier evaluación de calidad debe hacerse sobre los checkpoints enlazados.
- Los formatos de pesos son propietarios; no hay interoperabilidad con safetensors, GGUF ni con los runtimes mayoritarios del ecosistema.
- Solo cubre GPUs NVIDIA (CUDA); no hay soporte para AMD, Apple Silicon ni CPU.
- Solo arquitecturas x86_64; no hay binarios para ARM64.
- El repositorio tiene 0 descargas y 0 likes en el momento de la consulta: no hay evidencia pública de uso en producción.
- No se publica información sobre sesgos, alucinación ni limitaciones idiomáticas del modelo subyacente.
- La licencia Apache 2.0 cubre los binarios, pero conviene verificar la licencia de cada checkpoint referenciado antes de un uso comercial.
- Dependencia de un único autor para mantener el runtime y los formatos; riesgo de abandono o cambios incompatibles de ABI.
- El instalador descarga binarios remotos y verifica SHA-256 contra un manifiesto alojado en el propio repo: la confianza en la cadena de suministro recae en el autor.

## Enlaces

- Repositorio Hugging Face: https://huggingface.co/Grawnch/wv-runtime-binaries
- Checkpoint `Qwen4-35B-A3B` 16 GB: https://huggingface.co/Grawnch/Qwen4-35B-A3B-WV-v6.4-16GB-SM120
- Checkpoint `Qwen4-35B-A3B` 12 GB: https://huggingface.co/Grawnch/Qwen4-35B-A3B-WV-v6.4-12GB-SM120
- Checkpoint `Qwen4-35B-A3B` 3,84 bpw: https://huggingface.co/Grawnch/Qwen4-35B-A3B-WV-v6.4-3.84bpw-SM120
- Checkpoint `Inkling-2-Mini`: https://huggingface.co/Grawnch/Inkling-2-Mini-WV-SM120
- Checkpoint `Hy4-Flash` 2,50 bpw: https://huggingface.co/Grawnch/Hy4-Flash-WV-v6.6-2.50bpw-SM120
- Checkpoint `Hy4-Flash` NVFP4-Hybrid: https://huggingface.co/Grawnch/Hy4-Flash-WV-NVFP4-Hybrid-SM120
- Checkpoint `Qwen3.8-27B` 2,68 bpw: https://huggingface.co/Grawnch/Qwen3.8-27B-WV-v6.3-2.68bpw-SM120
- Checkpoint `Qwen3.8-Flash-Next 180B` 2,45 bpw: https://huggingface.co/Grawnch/Qwen3.8-Flash-Next-WV-v6-2.45bpw-SM120
- Checkpoint `Qwen3.8-Flash-Next 180B` 2,96 bpw: https://huggingface.co/Grawnch/Qwen3.8-Flash-Next-WV-2.96bpw-SM120
