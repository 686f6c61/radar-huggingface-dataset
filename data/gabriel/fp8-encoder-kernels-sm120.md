# Gabriel/fp8-encoder-kernels-sm120

## Resumen

`Gabriel/fp8-encoder-kernels-sm120` no es un modelo de lenguaje, sino un repositorio de kernels CUDA y plug-ins para vLLM que aceleran el codificador de imágenes del lector de páginas `Gabriel/diffu-nemotron-parse-htr`, un fine-tune de NVIDIA Nemotron 3.5 Parse orientado a reconocimiento de texto manuscrito (HTR). El repositorio lo publica el usuario Gabriel bajo licencia Apache 2.0 y está dirigido específicamente a las GPU NVIDIA RTX PRO 6000 Blackwell (compute capability 12.0, "SM120").

El contenido son fuentes Python que se compilan en la GPU en el primer uso mediante CuTe DSL, cuTile y Triton: no hay binarios precompilados. Incluye un kernel de atención FP8 para cabeza de tamaño 72 sobre páginas empaquetadas, un kernel fusionado de GELU con cuantización FP8 E4M3 por token, y varios plug-ins de vLLM (`reader_patches_k6`, `reader_bi`) que integran esos kernels en el servidor de inferencia.

Su relevancia es de nicho pero muy concreta: documenta ganancias medidas de entre el 3,6 % y el 4,0 % en páginas por segundo sobre la línea base, con verificación de igualdad bit a bit frente a los kernels que sustituye. Es material de optimización de inferencia para hardware Blackwell, no un modelo descargable para generar texto.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Kernels CUDA (CuTe DSL, cuTile, Triton) y plug-ins de vLLM; no es un modelo neuronal |
| Parametros totales | no disponible (no aplica) |
| Parametros activos | no disponible (no aplica) |
| Longitud de contexto | no disponible (no aplica) |
| Tipos de cuantizacion | FP8 E4M3 (atención y GELU con cuantización por token) |
| Idiomas soportados | no disponible |
| Licencia | Apache 2.0 |
| Formato de pesos | fuentes Python (`*.py`) compiladas en GPU al primer uso; sin safetensors ni GGUF |

## Arquitectura y entrenamiento

El repositorio no entrena ningún modelo. Contiene implementaciones de bajo nivel para el codificador de un modelo de visión-lenguaje: una atención FP8 forward para cabeza de tamaño 72 sobre páginas empaquetadas (carpeta `fp8_attention_sm120_k6/`, la variante por defecto) y una versión anterior (`fp8_attention_sm120/`, con V rellenado a 80 columnas y ocho escalas K por tile) que se conserva como referencia de la comprobación bit a bit y como ajuste `bsa`. Además, `gelu_fp8_ct_k6.py` fusiona GELU (erf) con cuantización FP8 E4M3 por token en un solo kernel cuTile de anchura 4304, con `gelu_fp8_k6.py` como alternativa Triton de anchura arbitraria y salida idéntica.

Los plug-ins `encoder_attention_oot.py` y `reader_patches.py` sustituyen la clase de atención del codificador en vLLM (FlashAttention 4 o cuDNN en SM120, con atención FP8 permitida), y `encoder_k6.py` (plug-in `reader_patches_k6`) fusiona el kernel de atención por defecto y el de GELU en el MLP. `reader_bi.py` (plug-in `reader_bi`) garantiza invariancia de lote: una página se lee igual independientemente del resto del lote. El repositorio no cumple los requisitos del Kernel Hub de Hugging Face porque importa helpers privados de `nvidia-cudnn-frontend`, cuTile, Triton y vLLM.

## Capacidades

- Aceleración de la atención FP8 del codificador de imágenes en GPU Blackwell SM120.
- Fusión de GELU y cuantización FP8 E4M3 por token en un único kernel.
- Integración como plug-in de vLLM mediante puntos de entrada `vllm.general_plugins`.
- Invariancia de lote en la lectura de páginas (`reader_bi`).
- Salida bit a bit idéntica a los kernels sustituidos en las comprobaciones realizadas.
- Compatibilidad con decodificación especulativa DFlash2 de 16 tokens en el servidor del lector.
- No ofrece generación de texto, razonamiento, tool calling ni capacidades multilingües por sí mismo.

## Casos de uso

- Servicio de HTR a gran escala: desplegar el lector `diffu-nemotron-parse-htr` en vLLM con `reader_patches_k6` para procesar lotes de páginas escaneadas con una mejora medida del 3,6 al 4,0 % en páginas por segundo sobre la línea base.
- Optimización de latencia por capa: sustituir la atención FP8 de cuDNN por el kernel por defecto para bajar de 12,06-12,16 ms a 11,73-11,78 ms por capa con 8 páginas mixtas.
- Reducción del coste del MLP del codificador: usar el kernel cuTile de GELU más cuantización para pasar de 536-563 us a 291-294 us con 30.720 tokens.
- Reproducibilidad en producción: emplear `reader_bi` para que el resultado de una página no dependa de la composición del lote, sin coste medido en rendimiento (13,04/13,03/13,06 frente a 13,04/12,98/13,00 páginas por segundo).
- Validación de kernels: usar `fp8_attention_sm120/` como referencia para comprobaciones de igualdad bit a bit frente a la variante por defecto.
- Entornos sin compilador cuTile: recurrir al kernel Triton de GELU como fallback con salida idéntica y 370-381 us a 30.720 tokens.
- Investigación en kernels Blackwell: punto de partida para adaptar atención FP8 a otras cabezas y anchos en SM120 con CuTe DSL y cuTile.

## Benchmarks y rendimiento

Medido en una NVIDIA RTX PRO 6000 Blackwell Max-Q (96 GB, compute capability 12.0, 300 W), vLLM main del 11 de diciembre de 2026, con 2.000 páginas no vistas y 128 en vuelo.

| Cambio | Aislado | En el servidor (páginas/s) |
|---|---|---|
| Atención FP8 con motor de cuDNN (`sdpa_fwd_sm120_fp8_general`) | 14,37 ms por capa, 8 páginas mixtas | 11,25 a 11,42 |
| Kernel anterior (`fp8_attention_sm120/`) | 11,83 ms por capa, 8 páginas mixtas | 12,47 a 12,53 |
| Kernel por defecto (`fp8_attention_sm120_k6/`) | 11,73 a 11,78 frente a 12,06 a 12,16 ms por capa a 8 páginas | +1,6 a 2,2 % |
| GELU + cuantización FP8 en cuTile (`gelu_fp8_ct_k6.py`) | 291 a 294 us frente a 536 a 563 us del kernel compilado de vLLM, a 30.720 tokens | +1,8 a 2,7 % |
| Kernel por defecto + GELU cuTile (`reader_patches_k6`) | no disponible | 12,90 a 13,07 frente a 12,45 a 12,58 en cinco rondas: +3,6 a 4,0 % sobre la ganancia previa del 10 % |
| Sin compilador cuTile (GELU Triton) | 370 a 381 us a 30.720 tokens | 12,6 a 12,7 |
| `reader_bi` (invariancia de lote) | no disponible | 13,04/13,03/13,06 frente a 13,04/12,98/13,00: sin coste |

Precisión: la atención por defecto es bit a bit igual al kernel anterior en longitudes de página irregulares y en activaciones reales de seis capas; los kernels GELU son bit a bit iguales al kernel Inductor servido en toda entrada bf16 finita; la salida del codificador compilado es bit a bit igual a una ejecución por defecto en cada llamada comprobada. El error relativo del kernel anterior frente a float32 es del 1,1 al 3,9 %, igual que el de cuDNN, con un 98 % de filas de salida bit a bit idénticas. La tasa de error de carácter del lector en 954 páginas de desarrollo sin tablas es del 4,01 al 4,03 % con los kernels por defecto frente al 4,00 al 4,08 % con el anterior.

## Requisitos de hardware

- GPU: NVIDIA RTX PRO 6000 Blackwell (compute capability 12.0, SM120). No hay soporte documentado para otras arquitecturas.
- Memoria: la tarjeta de referencia tiene 96 GB y 300 W; el repositorio no especifica VRAM mínima propia de los kernels.
- No cabe en GPU de consumo convencionales (RTX 4090 y similares) por la dependencia explícita de SM120.
- Entorno probado: driver 580.196.07 (CUDA 13.0), x86_64 Linux, Python 3.12, vLLM 0.35.0rc1.dev833 (commit `81444e56e`), PyTorch 2.14.0+cu130, Triton 3.8.0, nvidia-cudnn-frontend 1.35.0, nvidia-cutlass-dsl 4.8.0, cuda-tile 1.8.1 con `tileiras` 13.5.79, cuDNN 9.24.0.43, cuBLAS 13.1.1.3, flashinfer-python 0.7.6.post1.
- Despliegue: vLLM con el directorio en `PYTHONPATH` y descarga vía `huggingface_hub.snapshot_download`; no es cargable con `kernels.get_kernel`.
- Throughput de referencia: 12,90 a 13,07 páginas por segundo con el lector y su draft DFlash2 de 16 tokens.

## Comparativa con modelos similares

| Alternativa | Tipo | Contexto | Rendimiento | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| Este repositorio (`fp8-encoder-kernels-sm120`) | Kernels y plug-ins vLLM | no aplica | 12,90 a 13,07 páginas/s | Apache 2.0 | Hugging Face |
| Atención FP8 nativa de cuDNN (`sdpa_fwd_sm120_fp8_general`) | Kernel de librería | no aplica | 11,25 a 11,42 páginas/s; 14,37 ms por capa | Propietaria de NVIDIA | Incluida en cuDNN |
| Kernel compilado de vLLM (Inductor) para GELU | Kernel generado | no aplica | 536 a 563 us a 30.720 tokens | Apache 2.0 | Incluido en vLLM |
| FlashAttention 4 en SM120 | Kernel de atención | no aplica | no disponible | BSD-3-Clause (habitual) | Repositorio público |

## Limitaciones y advertencias

- Solo funciona en GPU Blackwell con compute capability 12.0; no hay soporte para arquitecturas anteriores.
- Depende de versiones exactas: el kernel de atención importa helpers privados de `nvidia-cudnn-frontend` 1.35.0, y cualquier actualización puede romperlo.
- No es un paquete `kernels`: no incluye `metadata.json`, digest ni firma, y no se puede cargar con `kernels.get_kernel`.
- Todo el código se compila en la GPU al primer uso; la primera ejecución tiene coste de compilación y requiere `tileiras` y nvcc.
- Sin compilador cuTile disponible, el rendimiento cae a 12,6-12,7 páginas por segundo con el fallback Triton.
- Las ganancias medidas son modestas (3,6 a 4,0 % sobre la línea base) y se obtuvieron con una configuración concreta de vLLM y del lector.
- El repositorio no incluye el modelo en sí: sin `diffu-nemotron-parse-htr` no tiene utilidad directa.
- No se documentan sesgos, riesgos de alucinación ni limitaciones idiomáticas porque no es un modelo generativo.
- La licencia Apache 2.0 cubre los kernels, pero el uso comercial del modelo subyacente depende de la licencia de `diffu-nemotron-parse-htr` y de NVIDIA Nemotron 3.5 Parse.

## Enlaces

- Repositorio en Hugging Face: https://huggingface.co/Gabriel/fp8-encoder-kernels-sm120
- Modelo servido: https://huggingface.co/Gabriel/diffu-nemotron-parse-htr
- Script de entorno del lector: https://huggingface.co/Gabriel/diffu-nemotron-parse-htr/blob/main/serving/build_env.sh
- Repositorio de código fuente: https://github.com/Borg93/diffu2
- Requisitos del Kernel Hub: https://github.com/huggingface/kernels/blob/main/docs/source/kernel-requirements.md
