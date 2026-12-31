# fastforks/seedvr2

## Resumen

SeedVR2 es un modelo de restauración y superresolución de imagen y vídeo desarrollado por ByteDance Seed (Wang et al., 2025). Se basa en un diffusion transformer denominado NaDiT, sometido a post-entrenamiento adversario, que opera sobre los latentes de un VAE 3D causal. El modelo realiza restauración en un solo paso (*one-step*) tanto de imágenes individuales como de fotogramas de un vídeo.

Existen dos variantes del transformer, `seedvr2-3b` y `seedvr2-7b`, con 3.000 y 7.000 millones de parámetros respectivamente, que comparten el mismo VAE. El repositorio `fastforks/seedvr2` no aloja los pesos: es una model card que apunta a los repositorios de pesos convertidos a bf16 y verifica su integridad mediante SHA-256. La librería `fastforks` ofrece dos backends, `portable` y `kernels`, este último con kernels CUDA optimizados que reportan aceleraciones de hasta 14x frente al código original.

La relevancia del modelo radica en su eficiencia: con el backend `kernels` y bf16, la variante 3B procesa una imagen de 512x512 en 939 ms con 1.895 MiB de memoria pico asignada en una RTX 5060 Ti de 16 GB, lo que lo hace viable en GPU de consumo para tareas de restauración de imagen y vídeo.

## Especificaciones técnicas

| Parámetro | Valor |
|---|---|
| Arquitectura | Diffusion transformer (NaDiT) con post-entrenamiento adversario sobre latentes de un VAE 3D causal |
| Parámetros totales | 3B (`seedvr2-3b`) / 7B (`seedvr2-7b`) + VAE compartido |
| Parámetros activos | No aplica (no es MoE) |
| Longitud de contexto | No disponible (modelo de imagen, no de texto) |
| Tipos de cuantización | bf16 (pesos publicados); fp16/fp32 en el código original |
| Idiomas soportados | No disponible (modelo de imagen) |
| Licencia | Apache-2.0 |
| Formato de pesos | safetensors (bf16) |

## Arquitectura y entrenamiento

SeedVR2 emplea un diffusion transformer (NaDiT) que opera sobre los latentes de un VAE 3D causal con capacidad temporal, lo que le permite procesar tanto imágenes individuales como secuencias de vídeo. El modelo fue sometido a post-entrenamiento adversario sobre datos masivos de imagen y vídeo con degradaciones sintéticas, según el paper arXiv 2506.05301. La restauración se realiza en un solo paso, lo que reduce la latencia frente a pipelines de difusión iterativos.

Los repositorios de pesos de fastforks contienen los ficheros convertidos de los autores: el transformer en bf16 con el *prompt embedding* fijo y el VAE en bf16, ambos bajo la licencia Apache-2.0 original. El backend `kernels` implementa kernels CUDA específicos que, según los benchmarks del autor, logran 14x de aceleración frente al código original y 2,3x frente al backend `portable` en la variante 3B a 512x512. El modelo soporta procesado por teselas (`tile=`) para imágenes grandes y cualquier tamaño de entrada H x W >= 8, con padding a múltiplo de 8.

## Capacidades

- Restauración de imagen en un solo paso: elimina degradaciones y reescala la imagen de entrada a `model.scale` veces su tamaño.
- Superresolución de imagen y vídeo: procesa fotogramas individuales o secuencias completas mediante el VAE 3D causal.
- Procesado por teselas para imágenes de alta resolución.
- Entrada RGB y salida RGB en el rango [0, 1].
- Backends `portable` (PyTorch) y `kernels` (CUDA optimizado); también compatible con `torch.compile` y TensorRT.
- No dispone de capacidades de generación de texto, tool calling, agentes ni multilingüismo por ser un modelo exclusivamente de imagen.

## Casos de uso

- Restauración de fotografías antiguas o dañadas: el modelo puede eliminar ruido, compresión y artefactos en un solo paso, con soporte de imágenes de hasta 12 MP mediante teselado.
- Superresolución para impresión: el modelo reescala imágenes de entrada a múltiplos de su tamaño, adecuado para preparar material fotográfico de baja resolución para impresión.
- Restauración de fotogramas de vídeo: el VAE 3D causal permite procesar secuencias de vídeo de forma coherente temporalmente, útil en postproducción y archivo fílmico.
- Preprocesado en pipelines de visión artificial: la restauración previa mejora la calidad de entrada para sistemas de detección o reconocimiento que operan sobre material degradado.
- Mejora de miniaturas y recursos web: con latencias de ~1 s en GPU de consumo (backend `kernels`, 512x512), es viable en servicios de procesado de imagen bajo demanda.
- Integración en flujos ComfyUI: el modelo soporta teselado del mismo modo que ComfyUI, lo que facilita su incorporación en entornos creativos existentes.

## Benchmarks y rendimiento

Rendimiento medido por el autor en una RTX 5060 Ti de 16 GB (sm_120), imagen sintética de 512x512:

| Modelo | Backend | Tiempo (ms) | Pico asignado (MiB) | Pico reservado (MiB) |
|---|---|---|---|---|
| `seedvr2-3b` | original | 13.150 | 7.598 | 15.268 |
| `seedvr2-3b` | portable | 2.180 | 3.441 | 4.212 |
| `seedvr2-3b` | kernels | 939 | 1.895 | 2.208 |
| `seedvr2-7b` | portable | 2.645 | 3.703 | 3.814 |
| `seedvr2-7b` | kernels | 1.404 | 2.157 | 2.590 |

Aceleración del backend `kernels`: 14,0x frente al original y 2,3x frente a `portable` en `seedvr2-3b`; 1,9x frente a `portable` en `seedvr2-7b`.

Rendimiento a resoluciones mayores (modo `kernels`, tiempo / pico asignado / pico reservado en MiB):

| Modelo | 480x640 | 1080x1920 |
|---|---|---|
| `seedvr2-3b` | 1.589,4 ms / 3.247 / 4.942 | 16.040,0 ms / 12.507 / 14.790 |
| `seedvr2-7b` | 2.015,3 ms / 3.508 / 5.304 | 18.964,3 ms / 14.535 / 14.776 |

Tiempo de carga y primera llamada (s): `seedvr2-3b` carga en 3,52 s (`portable`) o 3,77 s (`kernels`) con primera llamada de 2,34 s o 1,06 s; `seedvr2-7b` carga en 30,80 s (`portable`) o 8,08 s (`kernels`) con primera llamada de 2,94 s o 1,54 s. `torch.compile` reduce el tiempo a 1.941 ms (3B) y 2.471 ms (7B); TensorRT bf16 arroja 2.280 ms (3B) y 2.696 ms (7B) a 512x512, con mayor consumo de memoria (9.068 y 9.369 MiB pico asignado respectivamente).

## Requisitos de hardware

- VRAM: `seedvr2-3b` en `kernels` requiere ~1,9 GiB pico asignado a 512x512; `seedvr2-7b` ~2,2 GiB. A 1080x1920 ascienden a ~12,5 y ~14,5 GiB respectivamente.
- GPU recomendada: cualquier GPU CUDA con >= 8 GB para 512x512 en bf16; una RTX 5060 Ti de 16 GB ha sido validada por el autor, incluyendo 1080x1920 con ambos modelos.
- Cabe en GPU de consumo: sí, en RTX 5060 Ti 16 GB y modelos equivalentes o superiores; el código original en fp32 requiere ~15 GiB reservados para el 3B y hace OOM con el 7B.
- Despliegue: librería `fastforks` con backends `portable` y `kernels`; compatible con `torch.compile` y TensorRT.
- Latencia y throughput: 939 ms por imagen 512x512 (3B, `kernels`); 1.404 ms (7B, `kernels`); la primera llamada en `kernels` es de 1,06 s (3B) y 1,54 s (7B).

## Comparativa con modelos similares

No se han publicado comparativas con otros modelos de restauración en la información disponible. Como alternativas de la misma categoría (superresolución/restauración de imagen con difusión) podrían considerarse Real-ESRGAN, SwinIR o Stable Diffusion x4 Upscaler, pero no hay datos de benchmarks comparativos en la información proporcionada.

## Limitaciones y advertencias

- Los datos de entrenamiento (fuentes y términos) no están declarados en el paper; solo se indica que se usaron degradaciones sintéticas sobre datos masivos de imagen y vídeo.
- El repositorio `fastforks/seedvr2` no aloja pesos: requiere descargar los ficheros de los repositorios de pesos enlazados y verificar el SHA-256.
- La librería `fastforks` se describe como paquete de uso en investigación; conviene revisar los términos antes de otros usos.
- Los benchmarks se han medido únicamente en una RTX 5060 Ti 16 GB (sm_120); el rendimiento en otras arquitecturas puede variar.
- `seedvr2-7b` en modo `portable` agota la memoria (OOM) a 1080x1920; el modo `kernels` es necesario para resoluciones altas.
- El código original en fp32 no es viable en GPU de consumo para el modelo 7B (OOM a 512x512).
- Riesgo de artefactos o alucinación visual inherente a modelos generativos de difusión aplicados a restauración.
- No se especifican sesgos conocidos ni idiomas (modelo exclusivamente de imagen).

## Enlaces

- Model card en Hugging Face: https://huggingface.co/fastforks/seedvr2
- Repositorio de código fastforks: https://github.com/kleinicke/fastforks
- Kernels para el backend `kernels`: https://huggingface.co/fastforks/kernel-libs
- Código original de ByteDance Seed: https://github.com/ByteDance-Seed/SeedVR
- Pesos `seedvr2-3b` (bf16): https://huggingface.co/fastforks/seedvr2-3b-bf16
- Pesos `seedvr2-7b` (bf16): https://huggingface.co/fastforks/seedvr2-7b-bf16
- Pesos del VAE (bf16): https://huggingface.co/fastforks/seedvr2-vae-bf16
- Paper: arXiv 2506.05301
- Documentación de benchmarks: https://github.com/kleinicke/fastforks/blob/main/docs/benchmarks.md
- Licencia original: https://github.com/ByteDance-Seed/SeedVR/blob/e4de8c24441a67e1b7df56abea10645059bb1185/LICENSE
- Repositorio original SeedVR2-3B: https://huggingface.co/ByteDance-Seed/SeedVR2-3B
