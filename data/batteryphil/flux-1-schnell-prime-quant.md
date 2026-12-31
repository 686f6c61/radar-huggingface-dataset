# batteryphil/FLUX.1-schnell-PRIME-Quant

## Resumen

FLUX.1-schnell-PRIME-Quant es una cuantización de 4 bits del modelo de generación de imágenes FLUX.1-schnell de Black Forest Labs, publicada por el usuario batteryphil bajo el esquema PRIME-Quant. El paquete completo (transformador MMDiT de 12B parámetros y codificador de texto T5-XXL de 4,76B) se comprime de aproximadamente 33,7 GB en BF16 a 9,37 GB en disco, una reducción de 3,60 veces, manteniendo el 100 % de las capas lineales cuantizadas (671 de 671).

La relevancia principal reside en que permite ejecutar la pila completa 100 % en GPU, sin offload a CPU, en una única GPU de 16 GB (AMD RX 9060 XT con ROCm 7.2 o NVIDIA CUDA de 12-16 GB). Según el autor, el modelo consume 9,49 GB de VRAM residente y alcanza un pico de 11,01 GB a 1024x1024, generando imágenes en 9,24 s (frente a 19,92 s en el baseline BF16 con intercambio por capas). La cuantización aplica un libro de códigos "Prime-Harmonic" de grupo 32, rotaciones Walsh-Hadamard por cabeza y alineación de la condicionación mediante proyecciones Kronecker.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | MMDiT (12B) + T5-XXL (4,76B) + CLIP-L + AutoencoderKL (VAE) |
| Parametros totales | ~16,76B en la pila completa (12B MMDiT + 4,76B T5-XXL; CLIP-L y VAE adicionales) |
| Parametros activos | No aplica (modelo denso, no MoE) |
| Longitud de contexto | No disponible (modelo de texto a imagen; la longitud de secuencia de texto no se documenta) |
| Tipos de cuantizacion | 4-bit PRIME-Quant V3_P4_0 (libro de códigos de grupo 32), 100 % de cobertura lineal (671/671) |
| Idiomas soportados | No disponibles (el prompt se procesa mediante T5-XXL y CLIP-L) |
| Licencia | Apache-2.0 |
| Formato de pesos | Checkpoints PRIME-Quant compatibles con el runtime `prime_infer_runtime.py` y `run_flux_schnell_prime.py` (no se indica formato estándar safetensors/GGUF) |

## Arquitectura y entrenamiento

El modelo base FLUX.1-schnell emplea un transformador de difusión MMDiT de 12B parámetros con bloques dual-stream y single-stream, condicionado por un codificador T5-XXL de 4,76B, un codificador CLIP-L y un VAE AutoencoderKL. La cuantización PRIME-Quant no reentrena el modelo: convierte los pesos a 4 bits con el esquema V3_P4_0 y aplica rotaciones Walsh-Hadamard exactas H_64 y H_128 por cabeza para reducir el error de cuantización. En T5-XXL se aplican H_64 sobre `sa.v <-> sa.o` en los 24 bloques y protección de desempaquetado en FP32 para `wo`. En los 19 bloques dual-stream de FLUX se aplica H_128 conjunta en `to_v`/`add_v_proj` <-> `to_out.0`/`to_add_out` (invarianza verificada de 51,8/53,0 dB), y en los 38 bloques single-stream H_128 en `attn.to_v` <-> `proj_out[:, :3072]` (58,4/58,1 dB).

La alineación de la condicionación se realiza mediante proyecciones Kronecker PRIMAL: `time_text_embed` obtiene 46,12 dB de SNR de validación, y `context_embedder` co-adaptado alinea los 256 tokens (activos y de relleno) del T5-XXL cuantizado sobre la variedad del `context_embedder` BF16 original, mejorando de 5,13 dB a 10,16 dB en todos los tokens y 12,80 dB en tokens activos. No se documenta el proceso de entrenamiento del modelo base (número de tokens, composición del dataset, RLHF/DPO) en la información disponible.

## Capacidades

- Generación de texto a imagen a resolución 1024x1024 y formatos multi-aspecto (vertical 768x1344 y panorámico 1344x768 documentados en las pruebas de estrés).
- Generación rápida con 4 pasos de muestreo, característica propia de FLUX.1-schnell.
- Renderizado de tipografía grabada y planos arquitectónicos (pruebas de estrés con texto "PRIME QUANT 2026" y "STAGE 4").
- Ejecución 100 % en GPU sin offload a CPU, con pila completa residente en memoria (T5-XXL + MMDiT + CLIP-L + VAE).
- Compatibilidad con ROCm 7.2 (AMD RDNA4, con AOTriton SDPA experimental) y con CUDA en GPUs NVIDIA de 12-16 GB.
- No se documentan capacidades de tool calling, agentes, visión, audio ni modo de razonamiento (es un modelo de difusión de texto a imagen).

## Casos de uso

- Generación de imágenes en estaciones de trabajo con GPU de 16 GB: un desarrollador con una RX 9060 XT o una RTX 4060 Ti puede ejecutar la pila completa sin offload a CPU, obteniendo imágenes 1024x1024 en 9,24 s según las mediciones del autor.
- Prototipado rápido de pipelines de texto a imagen en investigación: la reducción de 3,60 veces en disco y la cobertura de cuantización del 100 % permiten iterar sobre prompts y semillas en un entorno de 16 GB sin descargar los 33,7 GB del modelo BF16.
- Despliegue en entornos con VRAM limitada pero con requisito de ejecución en GPU: el pico de 11,01 GB a 1024x1024 permite inferencia sin intercambio por capas, evitando la penalización de latencia del baseline (19,92 s frente a 9,24 s).
- Generación de imágenes con texto en la imagen: las pruebas de estrés con tipografía grabada en latón y planos arquitectónicos indican que el modelo puede usarse para carteles, rótulos y diagramas con texto, siempre que el prompt describa el contenido con precisión.
- Creación de datasets sintéticos de imágenes para entrenamiento o evaluación: la generación en 4 pasos y el tiempo de 2,4 s para los 4 pasos del MMDiT facilitan la producción por lotes en GPU local.
- Integración en aplicaciones de diseño asistido o generación de variaciones visuales: el modelo admite resolución multi-aspecto (9:16 y 16:9) sin artefactos de costura según el autor, lo que permite generar formatos adaptados a distintos soportes.
- Evaluación comparativa de técnicas de cuantización de difusión: la paridad visual publicada (PSNR medio de 18,94 dB y SSIM medio de 0,7097 frente al BF16 en 6 prompts) sirve como referencia reproducible para investigadores que comparan esquemas de 4 bits.

## Benchmarks y rendimiento

| Metrica | BF16 baseline (offload a CPU) | PRIME-Quant (100 % V3_P4_0, sin offload) |
|---|---|---|
| Pesos comprimidos en disco | ~33,7 GB | 9,37 GB (2,68 GB T5-XXL + 6,69 GB MMDiT; 3,60x menor) |
| Cobertura lineal cuantizada | 0 / 671 | 671 / 671 (100 %) |
| Huella GPU residente total | No cabe en 16 GB | 9.493,5 MB |
| Pico de VRAM en PyTorch (1024x1024) | 1.589,4 MB (intercambio por capa) | 11.005,8 MB (sin offload) |
| Tiempo en caliente por imagen 1024x1024 | 19,92 s (181,38 s en frio) | 9,24 s (2,16x mas rapido; 2,4 s para los 4 pasos del MMDiT) |
| Paridad visual en 6 prompts | Referencia | 18,94 dB PSNR medio / 0,7097 SSIM medio (hasta 23,88 dB / 0,8678) |

Mediciones realizadas por el autor en una AMD Radeon RX 9060 XT de 16 GB con ROCm 7.2, a 1024x1024, 4 pasos y con AutoencoderKL BF16 en teselas de 512 px. No se han publicado resultados de benchmarks estándar (MMLU, HumanEval, GSM8K u otros) al no tratarse de un modelo de lenguaje.

## Requisitos de hardware

- VRAM estimada para inferencia: 9.493,5 MB residentes y 11.005,8 MB de pico a 1024x1024 con la pila completa (T5-XXL + MMDiT + CLIP-L + VAE) en 4 bits.
- GPU recomendadas: AMD Radeon RX 9060 XT de 16 GB (ROCm 7.2) o GPUs NVIDIA CUDA de 12-16 GB; el autor indica compatibilidad con CUDA y ROCm.
- Cabe en GPU de consumo: sí, en GPUs de 12 GB o más; el pico de 11,01 GB deja margen en 16 GB y, según el autor, también funciona en el rango de 12-16 GB.
- Opciones de despliegue: runtime propio `run_flux_schnell_prime.py` y `prime_infer_runtime.py` (standalone, sin repositorios extra), con dependencias de `requirements.txt`; no se documenta soporte para vLLM, llama.cpp, Ollama ni TGI.
- Latencia y throughput: 9,24 s por imagen en caliente a 1024x1024 y 4 pasos en RX 9060 XT 16 GB (2,16 veces más rápido que el baseline BF16 con offload); 181,38 s en la primera ejecución en frío.
- Nota de configuración: en AMD RDNA4 (ROCm 7.x) se recomienda activar `TORCH_ROCM_AOTRITON_ENABLE_EXPERIMENTAL=1`.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto / resolucion | Rendimiento | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| FLUX.1-schnell-PRIME-Quant (este) | ~16,76B en la pila (12B MMDiT + 4,76B T5-XXL) cuantizados a 4 bits | 1024x1024 y multi-aspecto (768x1344, 1344x768) | 9,24 s por imagen en RX 9060 XT; pico de 11,01 GB de VRAM | Apache-2.0 | Hugging Face, runtime standalone en GitHub |
| FLUX.1-schnell (BF16) | 12B MMDiT + 4,76B T5-XXL | 1024x1024 y multi-aspecto | 19,92 s con offload a CPU; 181,38 s en frío; no cabe en 16 GB sin offload | Apache-2.0 | black-forest-labs/FLUX.1-schnell en Hugging Face |
| Otros modelos de texto a imagen comparables | No disponible | No disponible | No disponible | No disponible | No disponible |

La comparativa se limita al modelo base BF16, ya que la información proporcionada no documenta otros modelos de la misma categoría cuantizados a 4 bits con los que comparar métricas.

## Limitaciones y advertencias

- Sesgos de FLUX.1-schnell: no se documentan en la información disponible, pero el modelo base puede heredar sesgos de sus datos de entrenamiento en la representación de personas y culturas.
- Riesgo de alucinación: la paridad visual media frente al BF16 es de 18,94 dB PSNR y 0,7097 SSIM, con algunos prompts en 23,88 dB; existe deriva perceptible en detalles finos y en textos renderizados, aunque el autor afirma que las pruebas de estrés no muestran costuras ni deriva.
- Cuantización de 4 bits: aunque se aplican rotaciones y alineación de condicionación, el modelo no es equivalente al BF16; la calidad depende de la combinación de protocolo y prompt.
- Restricciones de licencia: tanto los checkpoints PRIME-Quant como el runtime se publican bajo Apache-2.0 (uso personal, de investigación, académico y comercial), y el modelo base FLUX.1-schnell también es Apache-2.0; debe conservarse el archivo NOTICE de atribución a Black Forest Labs.
- Dependencia del runtime: la inferencia se documenta únicamente con los scripts propios `prime_infer_runtime.py` y `run_flux_schnell_prime.py`; no se especifica compatibilidad con pipelines estándar de `diffusers` para los pesos cuantizados, aunque el repositorio incluye la etiqueta `diffusers`.
- Compatibilidad hardware: el soporte para ROCm se documenta con AOTriton SDPA experimental, lo que puede implicar inestabilidad en versiones ROCm anteriores a 7.2.
- Adopción baja: el repositorio registra 53 descargas y 0 likes en la fecha de la información, por lo que no hay evidencia comunitaria extensa de producción.
- `context_embedder` co-adaptado: el autor reporta un SNR de 10,16 dB en todos los tokens y 12,80 dB en tokens activos, valores inferiores al resto de la pila, lo que puede afectar a prompts con matices finos.

## Enlaces

- [Hugging Face: batteryphil/FLUX.1-schnell-PRIME-Quant](https://huggingface.co/batteryphil/FLUX.1-schnell-PRIME-Quant)
- [Repositorio GitHub: batteryphil/PRIME-Quant](https://github.com/batteryphil/PRIME-Quant)
- [Modelo base: black-forest-labs/FLUX.1-schnell](https://huggingface.co/black-forest-labs/FLUX.1-schnell)
- [Repositorio de configuraciones y tokenizadores sin restricciones: unsloth/FLUX.1-schnell](https://huggingface.co/unsloth/FLUX.1-schnell)
