# aktor-lab/Qwen4-35B-A3B-FITQ-3.00bpw

## Resumen

Qwen4-35B-A3B-FITQ-3.00bpw es una cuantización de 3 bits por peso (3.00 bpw) del modelo Qwen4-35B-A3B, un transformer de tipo mezcla de expertos (MoE) desarrollado por Alibaba Qwen. La cuantización la firma aktor-lab (Lasse / Maxrio9 y Niklas Lenz / Nipale-ai) mediante su técnica propietaria FITQ (trellis), empaquetada en el formato `model.fitq` y servida por el motor TensorFold. El objetivo es claro: meter un MoE de 35.000 millones de parámetros en tarjetas NVIDIA Blackwell de 16 GB (RTX 5060 Ti y RTX 5070 Ti, `sm_120`) sin renunciar a un contexto de 8K-16K.

La relevancia de esta ficha está en el compromiso que representa. El pack deja 13,15 GiB de pesos de texto en la tarjeta y descarga 20,8 GB de la tabla PLE (embedding posicional) a memoria de host como `int8row`, lo que exige al menos 32 GB de RAM de sistema para el preset de rendimiento. La calidad medida frente a BF16 es razonable para un tier tan bajo: divergencia KL de 0,092 nats/token, 90,04 % de acierto top-1 y 99,19 % top-5, con perplejidad 3,801 frente a 3,810 del original.

Es una pieza pensada para despliegue local en hardware de consumo con limitaciones de VRAM muy estrictas, no para servidores de producción de alta concurrencia. El propio autor advierte que el multilingüe se degrada notablemente a 3.00 bpw (KL 0,248597, top-1 78,04 %) y recomienda el pack de 4.00 bpw si hay margen de memoria.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer MoE (mezcla de expertos) Qwen4, con hyper-connections; cuantizacion FITQ trellis |
| Parametros totales | 35B (modelo base Qwen4-35B-A3B) |
| Parametros activos | A3B (aproximadamente 3B activos por token, segun nomenclatura del modelo base) |
| Longitud de contexto | 8K verificado en 16 GB; techo de 16K con `TF_FLASHNEXT_CHUNK=128`; preset de rendimiento declara 128K con offload |
| Tipos de cuantizacion | FITQ 3.00 bpw (trellis), PLE en `int8row`, vision encoder en `int8` |
| Idiomas soportados | No disponible (el autor advierte degradacion multilingue a 3.00 bpw) |
| Licencia | Apache-2.0 |
| Formato de pesos | `model.fitq` (formato propietario TensorFold, 35.815.336.640 B) |

## Arquitectura y entrenamiento

El modelo base es un transformer de mezcla de expertos de Qwen con 35.000 millones de parámetros totales y aproximadamente 3.000 millones activos por token (denominación A3B). Incluye tensores de hyper-connection (83 tensores de lectura con bloques Hadamard de hasta 8.192, recortados a 4.096 en el pack `r4096`) y un codificador de visión embebido. La model card no detalla la composición del dataset de entrenamiento ni si hubo RLHF o DPO; esa información corresponde al modelo base y no se reproduce aquí.

La innovación de esta ficha es la cuantización FITQ (trellis) a 3.00 bpw, con empaquetado `r4096` que limita cada bloque Hadamard de entrada a 4.096. El pack verifica 33.166 tensores con hashes SHA-256 y 194.287.600 escalas FP16 finitas sin errores. La decodificación usa DFlash2 (decodificación especulativa) con Cold-Expert Offload en el preset `rtx-16gb`, y atención FlashNext con chunks configurables. El motor TensorFold fija el commit `ce031fa2` (con `3accfe344` como pin activo para correcciones de Windows y descubrimiento de DLL WebP).

## Capacidades

- Generación de texto conversacional y razonamiento de propósito general, heredado del modelo base Qwen4.
- Capacidades de código y matemáticas del modelo base (no cuantificadas de forma independiente en la model card).
- Visión: soportada con el flag `--vision` en TensorFold `3accfe344`, con paridad de texto verificada (KL=0,0 en 640/640) y ventana automática de hasta 262.144.
- Procesamiento de imágenes JPEG y WebP vía HTTP (verificado con respuesta 200).
- Decodificación especulativa DFlash2 con Cold-Expert Offload para acelerar la generación.
- Soporte de contexto largo: 8K verificado en 16 GB, techo de 16K, y 128K en el preset de rendimiento con offload.
- Capacidades multilingües degradadas a este nivel de cuantización (top-1 78,04 % frente a BF16).
- No se documenta soporte explícito de tool calling ni de agentes multi-paso en la información disponible.

## Casos de uso

- Despliegue local en RTX 5060 Ti o RTX 5070 Ti de 16 GB: el pack está diseñado específicamente para caber en 13,15 GiB de VRAM con 20,8 GB de PLE en RAM de host, permitiendo ejecutar un MoE de 35B en una GPU de consumo.
- Asistente conversacional de escritorio con contexto de 8K: útil para sesiones de chat multi-turno donde la ventana de 8K cubre conversaciones de decenas de turnos sin truncar.
- Procesamiento de documentos con imágenes: con `--vision` activo se pueden enviar capturas o escaneos (JPEG, WebP) y obtener descripciones o extracción de texto, aprovechando la ventana automática de 262.144.
- Prototipado de aplicaciones sobre hardware de gama media: sirve para validar pipelines de generación de texto antes de escalar a un pack de 4.00 bpw o al modelo completo en BF16.
- Inferencia por lotes en un solo equipo: con `--parallel 1` y contexto de 8K se obtienen 92,51 tok/s en modo greedy corto, suficiente para tareas de resumen o clasificación no interactivas.
- Investigación sobre cuantización de baja precisión: el pack incluye recibos de verificación (KL, top-1, top-5, PPL) que permiten estudiar el impacto de 3.00 bpw frente a 3.50 y 4.00 bpw en un MoE real.
- Evaluación de motores de decodificación especulativa: DFlash2 con Cold-Expert Offload permite medir latencia de primer token (TTFT) en frío y en caliente (170,19/135,13 tok/s en frío, 199,04/142,65 en caliente).

## Benchmarks y rendimiento

| Metrica | FITQ 3.00 bpw | BF16 (referencia) |
|---|---|---|
| Divergencia KL (nats/token) | 0,092133 | 0 |
| Acierto top-1 | 90,04 % | 100 % |
| Acierto top-5 | 99,19 % | 100 % |
| Perplejidad (PPL) | 3,801 | 3,810 |
| Throughput greedy corto (RTX 5060 Ti 16 GB) | 92,51 tok/s | No disponible |
| Throughput greedy 6,5K | 90,56 tok/s | No disponible |
| Throughput frío / caliente (preset rtx-16gb) | 170,19 / 135,13 tok/s (frío), 199,04 / 142,65 tok/s (caliente) | No disponible |
| Throughput frío / caliente (preset rtx-16gb-quality, 4.00 bpw) | 116,35 / 84,02 tok/s (frío), 145,94 / 98,45 tok/s (caliente) | No disponible |
| Multilingüe KL / top-1 (3.00 bpw) | 0,248597 / 78,04 % | No disponible |
| Throughput copia en RTX 5090 (`--parallel 1`) | 6.284,92 tok/s | No disponible |

No se han publicado resultados de benchmarks estándar (MMLU, HumanEval, GSM8K) en la información disponible.

## Requisitos de hardware

- VRAM estimada: 13,15 GiB de pesos de texto residentes en tarjeta, más `int8` del codificador de visión. Con contexto de 8K se midieron 14.578/16.311 MiB de VRAM y 1.273 MiB libres.
- RAM de sistema: al menos 32 GB para el preset `rtx-16gb` (por el PLE `int8row` de 20,8 GB en host). Con 16 GB de RAM hay que usar `--preset rtx-16gb-no-offload` con contexto de 16K y `--no-drafts`.
- GPU recomendadas: RTX 5060 Ti 16 GB y RTX 5070 Ti 16 GB (`sm_120`) son el objetivo declarado. Verificado también en RTX 5090 para decodificación de servidor (solo Linux, límite de 450 W).
- ¿Cabe en GPU de consumo? Sí, en Blackwell de 16 GB. No cabe en tarjetas de 8 GB o 12 GB.
- Opciones de despliegue: motor TensorFold (único soportado, commit `ce031fa2` / pin `3accfe344`). No se documenta compatibilidad con vLLM, llama.cpp, Ollama ni TGI.
- Latencia y throughput: 92,51 tok/s greedy corto y 90,56 tok/s a 6,5K en RTX 5060 Ti 16 GB con 8K de contexto. En el preset de rendimiento con offload, 170,19/135,13 tok/s en frío y 199,04/142,65 en caliente. La decodificación especulativa MTP está desactivada en el preset verificado de 16 GB.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Cuantizacion | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| Qwen4-35B-A3B-FITQ-3.00bpw | 35B (3B activos) | 8K-16K en 16 GB | FITQ 3.00 bpw | Apache-2.0 | Hugging Face, motor TensorFold |
| Qwen4-35B-A3B-FITQ-4.00bpw | 35B (3B activos) | Igual, con `CHUNK=512` | FITQ 4.00 bpw | Apache-2.0 | Hugging Face, motor TensorFold |
| Qwen4-35B-A3B (BF16) | 35B (3B activos) | No disponible | BF16 | Apache-2.0 | Hugging Face |

La comparativa se limita a los packs de la misma familia porque la información proporcionada no incluye datos de modelos alternativos de otros autores. El pack de 4.00 bpw mejora la calidad multilingüe y el TTFT en frío (1,72× más rápido con `CHUNK=512`), a costa de mayor uso de VRAM.

## Limitaciones y advertencias

- La evaluación `fitq eval` mide solo los pesos del transformer de lenguaje; excluye el error de cuantización de la tabla PLE `int8row` y del codificador de visión `int8`, por lo que la calidad real percibida puede ser inferior a la reportada.
- El multilingüe se degrada notablemente a 3.00 bpw: KL 0,248597 y top-1 78,04 % frente a BF16. No recomendado para producción en idiomas distintos del inglés sin validación previa.
- Riesgo de alucinación inherente al modelo base; la cuantización agresiva puede amplificarlo en dominios especializados.
- `parallel=4/8` y contexto de 32K no caben bajo la reserva por defecto de 1,0 GiB en tarjetas de 16 GB.
- La decodificación especulativa MTP está desactivada en el preset verificado de 16 GB.
- El motor TensorFold es el único soportado; no hay pesos en safetensors ni GGUF, lo que limita la portabilidad a otros runtimes.
- El soporte de Windows está verificado solo por compilación cruzada y tests de host, sin garantía de rendimiento en esa plataforma.
- El rendimiento en RTX 5090 se midió con límite de potencia de 450 W (divulgado) y solo para decodificación en Linux; no hay reclamación de velocidad para el pack `v1.0.3` `1197886d`.
- Licencia Apache-2.0 permite uso comercial, pero el formato `model.fitq` y el motor TensorFold condicionan la explotación práctica.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/aktor-lab/Qwen4-35B-A3B-FITQ-3.00bpw
- Modelo base: https://huggingface.co/Qwen/Qwen4-35B-A3B
- Recetas y recibos: https://github.com/aktor-lab/Qwen4-TensorFold-FITQ
- Motor TensorFold (rama qwen4-fitq): https://github.com/aktor-lab/TensorFold/tree/qwen4-fitq
- Commit fijado del motor: https://github.com/aktor-lab/TensorFold/commit/ce031fa2f7de1328e130b5156f2ced8bc6040b49
- Recibo de servicio en 16 GB: https://github.com/aktor-lab/Qwen4-TensorFold-FITQ/blob/main/receipts/fitq-3p00-df298e22-16gb-serve-20261208/README.md
- Recibo de calidad 4.00 bpw con CHUNK=512: https://github.com/aktor-lab/Qwen4-TensorFold-FITQ/blob/main/receipts/rtx5060ti-16gb-fitq-cold-warm-chunk512-20261211/README.md
- Recibo de visión en Blackwell: https://github.com/aktor-lab/Qwen4-TensorFold-FITQ/blob/main/receipts/blackwell-fitq-vision-ce031fa2f-dualarch-20261209/README.md
- Recibo de release gate Windows: https://github.com/aktor-lab/Qwen4-TensorFold-FITQ/blob/main/receipts/blackwell-fitq-windows-suffix-3accfe344-20261212/README.md
- Pack de 4.00 bpw: https://huggingface.co/aktor-lab/Qwen4-35B-A3B-FITQ-4.00bpw
- Perfil de autor en Hugging Face: https://huggingface.co/aktor-lab
