# Emergent-Knowledge/kestrel-kernels

## Resumen

Kestrel Kernels es un paquete de kernels de inferencia y entrenamiento de alto rendimiento para la arquitectura Kestrel 1.5 y Kestrel 1.6, un modelo de atención recurrente en bucle de 98,1 millones de parámetros con 24 capas físicas y 36 capas efectivas, combinación 2:1 de KDA+ y GQA, y Block Attention Residuals. Lo desarrolla Emergent-Knowledge y se publica bajo la ruta `Emergent-Knowledge/kestrel-kernels` en Hugging Face con licencia Apache 2.0.

El problema que resuelve es acotado pero crítico: la implementación de referencia en PyTorch puro (`modeling_kestrel.py`) ejecuta el scan KDA+ en un bucle token a token sin caché de estado recurrente, lo que provoca un coste O(T²) en generación. Kestrel Kernels sustituye esas rutas por kernels de Triton y CUDA para GPU NVIDIA (Ampere, Ada, Hopper y Blackwell), kernels Metal SIMD para Apple Silicon vía MLX y un conjunto de entrenamiento CUDA C++ orientado a `sm_120a`.

Es relevante ahora porque, según las mediciones del propio repositorio sobre `kestrel-1.6`, el parche `patch_kestrel` acelera el prefill de 3.080 a 56.211 tok/s en FP32 y de 3.030 a 100.985 tok/s en BF16, multiplica por 6,73 la decodificación en FP32 y habilita entrenamiento distribuido a 1,62 M tok/s en 8x RTX 5090. Se trata, por tanto, de un componente de infraestructura y no de un modelo generativo en sí: el pipeline declarado en la ficha de Hugging Face es "no disponible".

## Especificaciones técnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Paquete de kernels (Triton, CUDA C++, Metal/MLX) para la arquitectura Kestrel: atención recurrente en bucle con KDA+ y GQA en proporción 2:1, Block Attention Residuals y residuos lexicales de n-gramas |
| Parametros totales | No aplica al paquete; el modelo objetivo Kestrel 1.5/1.6 tiene 98,1 M de parámetros |
| Parametros activos | No disponible (no es un modelo MoE) |
| Longitud de contexto | No disponible en la información proporcionada; los benchmarks de entrenamiento usan contexto de 2.048 tokens |
| Tipos de cuantizacion | NVFP4 (entrenamiento e inferencia en Blackwell), FP8 (comparador), BF16, FP32; acumulación interna de la recurrencia en FP32 |
| Idiomas soportados | No disponible |
| Licencia | Apache 2.0 |
| Formato de pesos | No aplica (paquete de kernels y código); requiere pesos del modelo Kestrel 1.5 o 1.6 en formato Transformers con `trust_remote_code=True` |

## Arquitectura y entrenamiento

Kestrel Kernels no contiene un modelo entrenado, sino tres subsistemas de kernels. El primero, `patch_kestrel`, ofrece inferencia en GPU NVIDIA con un parche de una línea: una scan KDA+ fusionada en Triton en FP32 exacto con reinicios a mitad de secuencia en el token `<eos>`, un enrutado fusión de Block AttnRes también en Triton, una opción de prefill por bloques mediante `flash-linear-attention` (`fla`, descrito como DPLR chunkwise) y una caché de estado `KestrelCache` de coste O(1) que almacena el estado recurrente KDA+, un búfer convolucional de 4 derivaciones, la caché KV de GQA y el historial de n-gramas lexicales. No requiere compilación con `nvcc`. El segundo, `load_mlx_kestrel` y `generate_mlx`, implementa kernels Metal SIMD personalizados (`k2_kda_plus_128`, `k2_route`, `k2_operand_step`) con un decodificador de un token compilado para Apple Silicon. El tercero, el directorio `training/`, cubre entrenamiento y DDP en Blackwell `sm_120a` con kernels CUDA C++ y Triton, incluidos NVFP4 y solapamiento de comunicación en PCIe.

Las innovaciones técnicas destacables son la scan recurrente fusionada con paridad numérica verificada (diferencia absoluta media de 2e-6 y máxima de 4,2e-5 frente a PyTorch puro en FP32) y la caché de estado O(1) frente al recálculo O(T²) de la implementación de referencia. Los kernels eliminan además la dependencia de `nvcc` en inferencia y mantienen una única implementación pura de PyTorch en CPU, CUDA y Apple Silicon como referencia de portabilidad.

## Capacidades

- Inferencia de modelos Kestrel 1.5 y 1.6 sobre cualquier GPU NVIDIA Ampere, Ada, Hopper o Blackwell sin compilar con `nvcc`.
- Prefill y evaluación por lotes integrable con `lm-eval` y con `model.generate()` en caché.
- Decodificación con estado recurrente O(1) gracias a `KestrelCache`, con reinicio de estado en tokens `<eos>`.
- Prefill opcional por bloques mediante `flash-linear-attention` en prompts largos (activado con `use_fla=True`).
- Inferencia en Apple Silicon con MLX y Metal usando kernels SIMD propios y un decodificador de un token compilado.
- Entrenamiento y DDP multi-GPU en Blackwell (`sm_120a`) con kernels CUDA C++ y Triton, con soporte de NVFP4 y FP8.
- Acumulación en FP32 de la recurrencia interna incluso cuando los pesos están en BF16.
- Carga de pesos con código remoto (`trust_remote_code=True`) desde los repositorios de los modelos.

## Casos de uso

- Evaluación de modelos con `lm-eval`: permite ejecutar baterías completas de evaluación de Kestrel 1.6 sobre GPU NVIDIA sin recompilar, con la ganancia de 18,25x en FP32 y 33,32x en BF16 en el prefill por lotes de B=8 y T=512.
- Generación de texto interactiva en producción: la caché `KestrelCache` de estado recurrente evita el recálculo O(T²) y mantiene la paridad exacta con la referencia (32 de 32 tokens idénticos en la prueba de decodificación), lo que hace viable servir conversaciones multi-turno.
- Inferencia en portátiles Apple Silicon: `generate_mlx` alcanza 197,4 tok/s en FP32 con un decodificador compilado, suficiente para aplicaciones locales de escritorio sin GPU dedicada.
- Prefill de prompts largos: con `use_fla=True` se activa la scan chunkwise DPLR de `flash-linear-attention`, adecuada para tareas de resumen o recuperación sobre secuencias de 256 a 4.096 tokens.
- Investigación sobre arquitecturas de atención recurrente: el paquete expone los kernels KDA+ y AttnRes de forma aislada, lo que facilita reproducir y modificar la recurrencia sin reescribir el modelo en PyTorch.
- Entrenamiento en una sola GPU Blackwell: el coexistente NVFP4 con CUDA Graphs llega a 202.930 tok/s con batch global de 73.728 tokens y un pico de 77,75 GB de VRAM en una RTX PRO 6000.
- Fine-tuning distribuido de bajo coste: el DDP BF16 solapado sobre 8x RTX 5090 PCIe con `GA=4` alcanza 1.616.428 tok/s con un pico de 29,04 GB por tarjeta, lo que permite entrenar en hardware de gama de consumo Blackwell.
- Integración en pipelines de entrenamiento propios: los scripts `training.cuda.build_sm120` y `training.prod_cuda.build_prod_cuda` permiten compilar y medir los kernels SM120 con shapes configurables.

## Benchmarks y rendimiento

Los datos publicados se refieren al paquete aplicado a `Emergent-Knowledge/kestrel-1.6` en RTX PRO 6000 Blackwell, medidos con `scripts/bench_inference.py`.

| Carga | Precisión | PyTorch HF puro | `patch_kestrel` | Aceleración | Paridad |
|---|---|---|---|---|---|
| Prefill/eval (B=8, T=512) | FP32 | 3.080 tok/s (1.330 ms) | 56.211 tok/s (72,9 ms) | 18,25x | `mean_abs_diff = 2e-6`, máx. 4,2e-5 |
| Prefill/eval (B=8, T=512) | BF16 | 3.030 tok/s (1.352 ms) | 100.985 tok/s (40,6 ms) | 33,32x | Acumulación FP32 interna |
| Decode (128 tokens nuevos) | FP32 | 5,1 tok/s (25,14 s) | 34,3 tok/s (3,74 s) | 6,73x | `exact_token_match = True` (32/32) |
| Apple Silicon MLX + Metal (decode) | FP32 | No disponible | 197,4 tok/s | No disponible | No disponible |

| Hardware y modo de entrenamiento | Batch global | Throughput | VRAM pico |
|---|---|---|---|
| 1x RTX PRO 6000 Blackwell (NVFP4 + CUDA Graphs) | 36 x 2.048 (73.728) | 202.930 tok/s | 77,75 GB |
| 1x RTX PRO 6000 Blackwell (comparador FP8) | 36 x 2.048 (73.728) | 141.255 tok/s | 84,24 GB |
| 8x RTX 5090 PCIe (DDP BF16 solapado, `GA=2`) | 208 x 2.048 (425.984) | 1.552.990 tok/s (101,5 % de eficiencia) | 29,04 GB |
| 8x RTX 5090 PCIe (DDP BF16 solapado, `GA=4`) | 416 x 2.048 (851.968) | 1.616.428 tok/s (105,6 % de eficiencia) | 29,04 GB |

No se han publicado resultados de benchmarks de calidad del modelo (MMLU, HumanEval, GSM8K) en la información disponible.

## Requisitos de hardware

- Inferencia NVIDIA: cualquier GPU Ampere, Ada, Hopper o Blackwell; no se requiere `nvcc`. Los benchmarks se midieron en una RTX PRO 6000 Blackwell.
- Inferencia Apple Silicon: backend opcional instalable con `pip install -e ".[mlx]"`; el rendimiento de 197,4 tok/s en FP32 corresponde a MLX con kernels Metal SIMD y decodificador compilado.
- Entrenamiento SM120: requiere Linux x86-64, CUDA 13 (`nvcc`), `nvidia-cuda-cccl` y una GPU Blackwell `sm_120a`. El pico de VRAM en RTX PRO 6000 es de 77,75 GB con NVFP4 y de 84,24 GB con FP8.
- DDP multi-GPU: 8x RTX 5090 PCIe con un pico de 29,04 GB por tarjeta y un throughput de hasta 1,62 M tok/s.
- Un modelo de 98,1 M de parámetros en BF16 ocupa aproximadamente 0,2 GB de pesos, por lo que cabe holgadamente en cualquier GPU de consumo; la memoria adicional depende del estado recurrente, la caché KV de GQA y del tamaño de lote. No se publican cifras exactas de VRAM por cuantización para inferencia.
- Opciones de despliegue: Transformers con `patch_kestrel`, runner MLX, `flash-linear-attention` opcional y scripts propios de entrenamiento. No se menciona soporte de vLLM, llama.cpp, Ollama ni TGI en la información disponible.
- Latencia y throughput: los valores concretos figuran en la tabla de benchmarks; no se han publicado estimaciones para otras GPU distintas de la RTX PRO 6000 y la RTX 5090.

## Comparativa con modelos similares

No disponible. El paquete es específico de la arquitectura Kestrel y no se han encontrado en la información proporcionada alternativas comparables de kernels para la misma familia de modelos. A modo de referencia, la propia implementación de PyTorch puro de `modeling_kestrel.py` actúa como línea base de rendimiento, con las cifras recogidas en la tabla de benchmarks.

## Limitaciones y advertencias

- El paquete no es un modelo: no genera texto por sí solo y requiere cargar los pesos de `Emergent-Knowledge/kestrel-1.5` o `Emergent-Knowledge/kestrel-1.6` con `trust_remote_code=True`, lo que implica ejecutar código remoto del autor.
- `patch_kestrel` solo está optimizado para GPU NVIDIA; el backend MLX solo aplica a Apple Silicon y el entrenamiento SM120 exige Blackwell `sm_120a`, CUDA 13 y Linux x86-64, por lo que no funciona en GPU anteriores ni en Windows.
- Los kernels NVFP4 y FP8 solo se han validado en Blackwell; el uso en otras arquitecturas no está documentado.
- La paridad numérica se ha verificado en FP32 (diferencia máxima de 4,2e-5); para BF16 se indica acumulación en FP32 de la recurrencia, pero no se publica una diferencia numérica medida.
- La scan KDA+ implementa reinicios de estado en tokens `<eos>` a mitad de secuencia; cualquier cambio en el token de fin de secuencia o en la tokenización del checkpoint puede alterar el comportamiento respecto a la referencia.
- La licencia Apache 2.0 cubre el código del paquete; las condiciones de uso de los pesos de Kestrel 1.5 y 1.6 deben consultarse en sus respectivos repositorios.
- El repositorio registra 0 descargas y 0 "likes" en el momento de la consulta, y no publica datos de validación externa ni resultados de benchmarks de calidad del modelo; el uso en producción debería ir precedido de una verificación propia de rendimiento y precisión.
- No se dispone de información sobre sesgos, idiomas soportados ni riesgo de alucinación del modelo subyacente en la información proporcionada.

## Enlaces

- Repositorio en Hugging Face: https://huggingface.co/Emergent-Knowledge/kestrel-kernels
- Modelo Kestrel 1.5: https://huggingface.co/Emergent-Knowledge/kestrel-1.5
- Modelo Kestrel 1.6: https://huggingface.co/Emergent-Knowledge/kestrel-1.6
- No se han encontrado en la información proporcionada papers, blogs, demos ni repositorios adicionales diferentes de los anteriores.
