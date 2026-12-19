# dbstraffin/Swift-Qwen4-35B-A3B-Radiance

## Resumen

Swift-Qwen4-35B-A3B-Radiance es un repositorio de cuantizaciones calibradas en formato `.rad` del modelo ukisai/Swift-Qwen4-35B-A3B, un finetune en bf16 de Qwen/Qwen4-35B-A3B, mantenido por el usuario dbstraffin. El modelo base es un transformer MoE multimodal (pipeline image-text-to-text) con 35B parámetros totales y 3B activos, pensado para servirse con el motor Radiance en una única GPU de 32 GB, como una Radeon AI PRO R9700.

El repositorio ofrece una escalera completa de cuantizaciones IQR (de IQ2R-V4 a IQ8R-V4), cada una con un ancho distinto de expertos enrutados y dos variantes de drafter para decodificación especulativa: el bloque MTP nativo del finetune y un drafter RadixArk DFlash2 fusionado. La relevancia actual radica en que permite desplegar un modelo MoE multimodal de 35B en hardware consumer de gama alta con pérdida de calidad medible y controlada, con torre de visión mantenida en bf16.

## Especificaciones técnicas

| Parámetro | Valor |
|---|---|
| Arquitectura | Transformer MoE multimodal (image-text-to-text) con bloque MTP nativo y componentes SSM (tensor `ssm_inz`) |
| Parámetros totales | 35B (según nomenclatura del modelo base) |
| Parámetros activos | 3B (según nomenclatura del modelo base) |
| Longitud de contexto | no disponible |
| Tipos de cuantización | Escalera IQR: IQ2R-V4 (u2 trellis), IQ3R-V4 (u3 trellis), IQ4R-V4 (u4 trellis), IQ5R-V4 (u5 trellis), IQ6R-V4 (u6 trellis), IQ8R-V4 (i8 GPTQ); tronco en rtn i8, `attn_qg`/`ssm_inz` en u5 trellis, mezcladores HC en fp8_e4m3, codebook down w4nl, torre de visión en bf16 |
| Idiomas soportados | no disponible |
| Licencia | Apache 2.0 |
| Formato de pesos | Contenedores `.rad` (Radiance), con ficheros `.recipe` y configuración `.radiance.yaml` |

## Arquitectura y entrenamiento

El modelo base es un MoE multimodal de Qwen4 con 35B parámetros totales y 3B activos, finetuneado por ukisai en bf16. La cuantización preserva la torre de visión en bf16 (333 pesos sin cuantizar), de modo que todos los contenedores siguen siendo genuinamente multimodales. Los componentes no-expertos siguen una receta común idéntica en bytes en los 22 rules: tronco en rtn i8, `attn_qg` y `ssm_inz` en u5 trellis, mezcladores HC y par fc del MTP en fp8_e4m3, cabeza de draft en u2 y codebook down w4nl. La única variable entre peldaños es el ancho de los expertos enrutados.

La calibración se realizó con 999.936 tokens (semilla 3540, 41 capas lógicas, 9.150 down-grams de expertos), reutilizada en todos los peldaños con gramos agnósticos al objetivo. El censo de outliers protegió 24 expertos en bf16 en 9 capas, con restricción de paridad (número par por capa), mediante una capa de protección BF16 aplicada primero. La decodificación especulativa se soporta con dos drafters: el bloque MTP nativo (blk.40) y un drafter DFlash2 fusionado mediante `--reuse`. El peldaño IQ7R-V4 (u7 trellis) fue convertido pero retirado porque el kernel MoE de Qwen4 en Radiance 2.6.0 no soporta el dtype u7 trellis para inferencia.

## Capacidades

- Generación de texto y razonamiento con arquitectura MoE de activación dispersa (3B activos sobre 35B).
- Capacidad multimodal de entrada imagen-texto: la torre de visión se conserva en bf16 sin cuantizar.
- Decodificación especulativa mediante bloque MTP nativo o drafter DFlash2, con dos variantes por peldaño.
- Servido en una única GPU de 32 GB (tp1) con el motor Radiance, con tabla PLE fijada en RAM del host.
- Capacidades de tool calling, agentes, multilingüismo y modo thinking: no disponibles en la información proporcionada.

## Casos de uso

- Despliegue multimodal en hardware consumer de gama alta: con IQ2R-V4 a IQ6R-V4 el modelo cabe en una Radeon AI PRO R9700 de 32 GB (huella estimada de 13 a 29 GiB excluyendo la tabla PLE), permitiendo inferencia imagen-texto local sin infraestructura de datacenter.
- Evaluación de compromiso calidad-memoria: la escalera IQR permite seleccionar el peldaño según presupuesto de VRAM, con KL media medida de 0,2775 (IQ2R-V4) a 0,0836 (IQ8R-V4) frente al contenedor bf16 de referencia.
- Aceleración de inferencia con decodificación especulativa: las variantes MTP y DFlash2 permiten comparar dos estrategias de drafter sobre el mismo modelo cuantizado en un entorno ROCm/RDNA4.
- Servido de modelos MoE de 35B en una sola tarjeta: la disposición tp1 con la tabla PLE (~19 GiB fp8_e4m3) en RAM del host (requiere ~23 GiB libres y memlock ilimitado) hace viable servir el modelo completo en un único nodo.
- Pipelines de cuantización reproducibles: las recetas `.recipe` y la metodología de calibración documentada permiten reproducir o adaptar la conversión a otros modelos Qwen4 MoE.
- Investigación en cuantización de expertos: el repositorio documenta el efecto del ancho de expertos enrutados (u2 a u6 trellis, i8 GPTQ) sobre KL y top-1, útil para estudiar técnicas de cuantización MoE.

## Benchmarks y rendimiento

Evaluación KL sobre 500 documentos retenidos de No Robots `test_sft` (156.497 posiciones, spec-0, KV bf16, `kld-top: 512`), con referencia el contenedor bf16 del finetune.

| Peldaño | Ancho expertos | Tamaño .rad (MTP) | VRAM (excl. PLE) | KL media | KL mediana | KL p99 | Top-1 (Gen) |
|---|---|---|---|---|---|---|---|
| IQ2R-V4 | u2 trellis | 31,6 GiB | ~13 GiB | 0,2775 | 0,0817 | 3,447 | 80,96 % |
| IQ3R-V4 | u3 trellis | 36,1 GiB | ~17 GiB | 0,1464 | 0,0325 | 2,056 | 87,24 % |
| IQ4R-V4 | u4 trellis | 39,3 GiB | ~20 GiB | 0,1097 | 0,0209 | 1,623 | 88,08 % |
| IQ5R-V4 | u5 trellis | 43,8 GiB | ~25 GiB | 0,0900 | 0,0155 | 1,333 | 90,92 % |
| IQ6R-V4 | u6 trellis | 47,6 GiB | ~29 GiB | 0,0852 | 0,0145 | 1,293 | 91,17 % |
| IQ8R-V4 | i8 GPTQ | 54,2 GiB | ~35 GiB | 0,0836 | 0,0140 | 1,260 | 91,07 % |

Detalle de IQ4R-V4 frente al control bf16 con KV int8:

| Candidato | KL media | KL mediana | p99 | p99.9 | Top-1 | KL media estable |
|---|---|---|---|---|---|---|
| bf16, KV int8 (control) | 0,0634 | 0,00957 | 0,944 | 4,567 | 91,31 % | 0,00302 |
| IQ4R-V4 (MTP ≡ DFlash2) | 0,1097 | 0,0209 | 1,623 | 6,146 | 88,08 % | 0,0172 |

Perplejidad de IQ4R-V4: 33,14 frente a 32,90 de la referencia (×1,0075). Desglose por fuente de IQ4R-V4: Open QA (8.413 posiciones) KL media 0,0568 y top-1 90,80 %; Generation (63.313 posiciones) KL media 0,0651 y top-1 89,49 %; Brainstorm (21.064 posiciones) KL media 0,0709.

## Requisitos de hardware

- VRAM estimada (excluyendo tabla PLE): ~13 GiB (IQ2R-V4), ~17 GiB (IQ3R-V4), ~20 GiB (IQ4R-V4), ~25 GiB (IQ5R-V4), ~29 GiB (IQ6R-V4), ~35 GiB (IQ8R-V4).
- GPU recomendada: una Radeon AI PRO R9700 de 32 GB (tp1). IQ2R-V4 a IQ6R-V4 caben en una sola tarjeta; IQ8R-V4 requiere dos R9700.
- RAM del host: ~23 GiB libres y memlock ilimitado para fijar la tabla PLE (~19 GiB fp8_e4m3) y el embedding de tokens.
- Entorno: ROCm con Radiance >= 2.6.0 (imagen `stilldeadcode/radiance:2.6.0`), conversión y servido con la misma imagen.
- Opciones de despliegue: motor Radiance con configuración `.radiance.yaml` (se incluye para IQ4R-V4 en tp1). Otros motores (vLLM, llama.cpp, Ollama, TGI): no disponibles.
- Latencia y throughput: no disponibles.

## Comparativa con modelos similares

| Modelo | Parámetros | Contexto | Licencia | Disponibilidad |
|---|---|---|---|---|
| Swift-Qwen4-35B-A3B-Radiance (IQ4R-V4) | 35B totales / 3B activos | no disponible | Apache 2.0 | Hugging Face, formato `.rad` para Radiance |
| ukisai/Swift-Qwen4-35B-A3B (base bf16) | 35B totales / 3B activos | no disponible | no disponible | Hugging Face, bf16 |
| Qwen/Qwen4-35B-A3B (modelo original) | 35B totales / 3B activos | no disponible | no disponible | Hugging Face |

No se dispone de datos de benchmarks de los modelos comparables en la información proporcionada.

## Limitaciones y advertencias

- El peldaño IQ7R-V4 no está disponible: el kernel MoE de Qwen4 en Radiance 2.6.0 no soporta el dtype u7 trellis; IQ6R-V4 es el ancho trellis máximo utilizable en esta arquitectura.
- IQ8R-V4 (~35 GiB excluyendo PLE) no cabe en una sola tarjeta de 32 GB y requiere dos R9700.
- Debe convertirse y servirse con la misma imagen de Radiance (>= 2.6.0); servir con una imagen más nueva que la usada en la conversión no está soportado.
- La tabla PLE (~19 GiB) se fija en RAM del host: sin ~23 GiB libres y memlock ilimitado el servido falla.
- La cuantización introduce degradación medible: IQ4R-V4 presenta KL media 0,1097 frente a 0,0634 del control bf16 con KV int8, y top-1 de 88,08 % frente a 91,31 %.
- El repositorio ocupa 663,6 GB por incluir todos los peldaños y variantes de drafter; descargar solo el subdirectorio necesario.
- Sesgos conocidos, riesgo de alucinación, limitaciones de contexto e idioma: no disponibles en la información proporcionada.
- Licencia Apache 2.0: permite uso comercial, pero debe verificarse la licencia del modelo base original.

## Enlaces

- Repositorio Hugging Face: https://huggingface.co/dbstraffin/Swift-Qwen4-35B-A3B-Radiance
- Modelo base (finetune bf16): https://huggingface.co/ukisai/Swift-Qwen4-35B-A3B
- Modelo original: https://huggingface.co/Qwen/Qwen4-35B-A3B
- Motor Radiance: https://codeberg.org/StillDeadcode/radiance
