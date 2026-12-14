# deAPI-ai/image-server-wheels

## Resumen

`deAPI-ai/image-server-wheels` no es un modelo de IA, sino un repositorio de distribución de wheels de Python 3.11 precompilados para CUDA, orientado a montar un servidor de inferencia de imagen y vídeo. El autor, deAPI-ai, publica aquí binarios propios y réplicas de terceros que cubren kernels de atención, cuantización y operaciones fusionadas para PyTorch 2.8 sobre CUDA 12.8, 12.9 y 13.0, tanto en Windows x64 como en Linux x86_64.

El contenido principal es el paquete `image_server_kernels`, en versión 0.4.3, que incluye GEMM denso en FP8 y GEMM agrupado, NVFP4 W4A4, INT8 W8A8 con ConvRot, W4A8, kernels GGUF, QK-norm+RoPE fusionado y Sol-Attn, con soporte para SM89 y SM120. Junto a él se distribuyen `flash_attn`, `sageattention`, `causal_conv1d`, `block_sparse_attn`, `q8_kernels`, y dos paquetes Python puros: `ace_step` y un fork parcheado de `qwen_tts` etiquetado como `+deapi3`.

La relevancia es práctica: instalar estos kernels desde fuente en Windows con CUDA reciente es costoso y frágil, y este repo ofrece una fuente única de verdad para scripts de instalación. El repositorio ocupa 2,2 GB y se actualizó por última vez el 23 de noviembre de 2026, con 0 descargas y 1 like en el momento de la consulta.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | no aplica (repositorio de wheels binarios, no un modelo neuronal) |
| Parametros totales | no disponible |
| Parametros activos | no disponible |
| Longitud de contexto | no disponible |
| Tipos de cuantizacion | FP8, NVFP4 (W4A4), INT8 (W8A8), W4A8, GGUF (soportados por los kernels) |
| Idiomas soportados | no disponible |
| Licencia | other |
| Formato de pesos | wheels `.whl` (CPython 3.11, `cp311`), binarios CUDA; no hay safetensors ni GGUF de modelo |

## Arquitectura y entrenamiento

No hay arquitectura de red ni proceso de entrenamiento: el repositorio contiene artefactos de compilación. Los wheels propios se construyen contra pares concretos de CUDA y PyTorch —12.8/2.8, 12.9/2.8 y 13.0/2.10— y están etiquetados con el ABI de CPython 3.11 (`cp311-cp311`), lo que los ata a esa versión de intérprete. La innovación técnica está en el conjunto de operaciones empaquetadas en `image_server_kernels` 0.4.3: GEMM denso FP8 y GEMM agrupado, NVFP4 W4A4, INT8 W8A8 con ConvRot, W4A8, kernels GGUF, QK-norm+RoPE fusionado y Sol-Attn, con cobertura de arquitecturas SM89 (Ada Lovelace) y SM120 (Blackwell). Las versiones 0.4.2 se conservan como rollback y la 0.3.0 queda como legado sin Sol-Attn, sin W4A8 y sin kernels GGUF incluidos.

Parte del contenido es réplica de terceros: los wheels de `flash_attn` provienen de `mjun0812/flash-attention-prebuild-wheels`, el wheel de Windows de `sageattention` es un espejo byte a byte del release de `woct0rdho` (con hash SHA-256 indicado en la model card) y `causal_conv1d` 1.7.0 se compila desde el código fuente upstream sin modificar, orientado a modelos Gated DeltaNet. No se documenta ningún proceso de RLHF, DPO ni dataset de entrenamiento porque no aplica.

## Capacidades

- Distribución de kernels CUDA precompilados para inferencia de imagen y vídeo en PyTorch 2.8.
- GEMM denso en FP8 y GEMM agrupado para capas MoE y proyecciones por lotes.
- Cuantización NVFP4 con esquema W4A4, INT8 W8A8 con ConvRot y W4A8.
- Carga de pesos en formato GGUF mediante kernels empaquetados.
- Fusión de QK-norm y RoPE en una sola operación.
- Sol-Attn, atención optimizada incluida a partir de la versión 0.4.3.
- Atención de bloques dispersa mediante `block_sparse_attn` 0.0.2, usada por el pipeline de vídeo.
- `q8_kernels` 0.0.5 para el pipeline de vídeo LTX.
- `causal_conv1d` 1.7.0 fusionado para modelos Gated DeltaNet.
- Paquetes Python puros multiplataforma: `ace_step` 1.6.0 y `qwen_tts` 0.1.1+deapi3.
- No ofrece generación de texto, razonamiento, código ni visión por sí mismo: habilita el hardware para que otros modelos lo hagan.

## Casos de uso

- Despliegue de un servidor de imagen en Windows: instalar `image_server_kernels` 0.4.3 con CUDA 12.8 y torch 2.8 evita compilar desde fuente y reduce el tiempo de puesta en marcha a un único `pip install`.
- Servidor de imagen en Linux con CUDA 12.9: la variante `linux_x86_64` cubre el mismo conjunto de operaciones, útil en contenedores con driver reciente y GPU Ada o Blackwell.
- Inferencia cuantizada en FP8 o NVFP4: los kernels W4A4 y W8A8 permiten servir modelos de difusión o vídeo con menor huella de VRAM en SM89 y SM120.
- Pipeline de vídeo con atención dispersa: `block_sparse_attn` y `q8_kernels` habilitan el procesamiento de fotogramas del pipeline LTX sin recompilar dependencias.
- Modelos Gated DeltaNet: `causal_conv1d` 1.7.0 fusionado acelera la convolución causal en arquitecturas híbridas de estado recurrente.
- Reproducibilidad en CI: fijar versiones exactas de wheels con CUDA y torch declarados en el nombre del fichero permite construir imágenes deterministas y hacer rollback a 0.4.2 si una actualización rompe la importación.
- TTS en Python puro: el fork `qwen_tts` 0.1.1+deapi3 se instala con `--no-deps` en cualquier plataforma, útil para integrar síntesis de voz en el mismo servidor.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible.

## Requisitos de hardware

- VRAM estimada para inferencia: no disponible; depende del modelo que se sirva con estos kernels, no del repositorio.
- GPU compatibles: arquitecturas SM89 (Ada Lovelace, p. ej. RTX 4090, L40S) y SM120 (Blackwell) según la model card de `image_server_kernels` 0.4.3.
- GPU no soportadas explícitamente: no se documentan SM80, SM86 ni SM90 en la información disponible.
- Cabe en GPU de consumo: sí, al menos en SM89 y SM120; no se detalla el modelo concreto que se puede servir.
- Software obligatorio: Python 3.11, PyTorch 2.8 (o 2.10 para el wheel de `flash_attn` con CUDA 13.0), CUDA 12.8, 12.9 o 13.0 según el fichero.
- Opciones de despliegue: instalación directa con `pip install` desde la URL base de Hugging Face; no se mencionan vLLM, llama.cpp, Ollama ni TGI.
- Latencia y throughput: no disponibles.

## Comparativa con modelos similares

| Repositorio | Contenido | Plataformas | CUDA / torch | Licencia |
|---|---|---|---|---|
| deAPI-ai/image-server-wheels | Kernels de imagen/vídeo, atención y cuantización | Windows x64, Linux x86_64 | 12.8, 12.9, 13.0 / 2.8, 2.10 | other |
| mjun0812/flash-attention-prebuild-wheels | Solo `flash_attn` | Windows, Linux | Múltiples pares | no disponible |
| woct0rdho/SageAttention (releases) | Solo `sageattention` | Windows | 12.8 / 2.8 | Apache-2.0 |
| wildminder/AI-windows-whl | Índice de wheels CUDA para Windows | Windows | Varios | no disponible |

## Limitaciones y advertencias

- No es un modelo: no genera texto, imagen ni audio por sí mismo; es infraestructura de compilación.
- Ata los wheels a CPython 3.11 (`cp311`); con otra versión de intérprete la instalación falla.
- Cada wheel exige el par exacto de CUDA y PyTorch indicado en el nombre; instalar contra otro build de torch es la causa más probable de un fallo de importación.
- La licencia es `other`, sin texto de licencia incluido en la información disponible; verificar condiciones antes de uso comercial o redistribución.
- Los wheels de `flash_attn` y `sageattention` son espejos de terceros: la responsabilidad de mantenimiento y seguridad recae en los autores upstream.
- La versión 0.3.0 carece de Sol-Attn, W4A8 y kernels GGUF; no usarla si se necesitan esas operaciones.
- El repositorio no documenta sesgos, alucinaciones ni cobertura idiomática porque no aplica a un artefacto binario.
- El tamaño de 2,2 GB y la ausencia de descargas registradas implican poca validación comunitaria; conviene fijar hashes y probar en un entorno aislado.

## Enlaces

- Repositorio en Hugging Face: https://huggingface.co/deAPI-ai/image-server-wheels
- Wheels de flash-attention: https://github.com/mjun0812/flash-attention-prebuild-wheels
- Release concreto de flash-attn Linux CUDA 12.9: https://github.com/mjun0812/flash-attention-prebuild-wheels/releases/tag/v0.7.11
- Release concreto de flash-attn Linux CUDA 12.8: https://github.com/mjun0812/flash-attention-prebuild-wheels/releases/tag/v0.7.16
- Release concreto de flash-attn Windows CUDA 12.8: https://github.com/mjun0812/flash-attention-prebuild-wheels/releases/tag/v0.4.10
- SageAttention upstream: https://github.com/thu-ml/SageAttention
- Release de SageAttention para Windows: https://github.com/woct0rdho/SageAttention/releases/tag/v2.2.0-windows
- Índice de wheels CUDA para Windows: https://github.com/wildminder/AI-windows-whl
