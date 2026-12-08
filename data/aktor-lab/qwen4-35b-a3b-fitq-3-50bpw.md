# aktor-lab/Qwen4-35B-A3B-FITQ-3.50bpw

## Resumen

Qwen4-35B-A3B-FITQ-3.50bpw es una cuantización de 3,50 bits por peso del modelo base Qwen/Qwen4-35B-A3B, un transformer de mezcla de expertos (MoE) desarrollado por Alibaba Qwen. La versión cuantizada la publica aktor-lab (Lasse / Maxrio9 y Niklas Lenz / Nipale-ai) mediante su motor propietario TensorFold y su formato FITQ (trellis), orientado específicamente a GPUs NVIDIA Blackwell (`sm_120` en RTX PRO 6000 y serie RTX 50, `sm_121` en DGX Spark).

El objetivo del modelo es ofrecer una variante compacta que quepa en tarjetas de 24 GB manteniendo una fidelidad alta respecto a BF16: KL forward de 0,05186 nats/token, 92,76 % de top-1 y 99,58 % de top-5, con una perplejidad de 3,799 frente a 3,809 del checkpoint original. Es la opción de menor peso de la familia FITQ que conserva los tensores MTP (541 tensores) y puede combinarse con un drafter DFlash2 de 6,00 bpw para decodificación especulativa.

La relevancia actual reside en que permite desplegar un MoE de 35B parámetros en hardware de consumo profesional con una degradación de calidad medida y acotada, a costa de un rendimiento multilingüe notablemente inferior (KL 0,143, top-1 83,6 %) que el autor recomienda evitar en cargas de trabajo multilingües, sugiriendo 4,00 bpw o superior para esos casos.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer de mezcla de expertos (MoE), familia Qwen4 |
| Parametros totales | 35B (según nombre del modelo base) |
| Parametros activos | A3B (aproximadamente 3B activos, según nombre del modelo base) |
| Longitud de contexto | no disponible |
| Tipos de cuantizacion | FITQ (trellis) a 3,50 bpw; familia disponible en 3,00, 4,00, 5,00 y 6,00 bpw |
| Idiomas soportados | no disponible (el autor advierte que el dominio multilingüe es el más débil en esta cuantización) |
| Licencia | apache-2.0 |
| Formato de pesos | `model.fitq` (formato propietario TensorFold), 37.932.645.504 B (37,93 GB); ficheros auxiliares `config.json`, `tokenizer.json`, `chat_template.jinja`, `tokenizer_config.json` |

## Arquitectura y entrenamiento

El modelo base Qwen4-35B-A3B es un transformer de mezcla de expertos con 35B parámetros totales y aproximadamente 3B activos por token, según la nomenclatura del nombre. La model card no detalla la composición del dataset de entrenamiento, el número de tokens, ni si hubo etapas de RLHF o DPO; esa información corresponde al modelo base y no se reproduce en la ficha de la cuantización.

La contribución técnica de esta ficha es el proceso de cuantización FITQ (trellis) a 3,50 bits por peso, empaquetado con bloques Hadamard de entrada de tamaño máximo 4.096 (pack r4096). El resultado se sirve mediante el motor TensorFold, que admite el modelo con 212 grupos y 0 rechazados bajo un límite de tarjeta de 24 GB, dejando el tronco de texto en 15,12 GiB residentes en tarjeta. Se conservan 541 tensores MTP, aunque el autor indica que en TensorFold sirven exactamente pero son más lentos que la decodificación simple, por lo que recomienda usar el drafter DFlash2 para decodificación especulativa. Las comprobaciones de integridad incluyen `fitq verify` PASS sobre 33.166 tensores y paridad greedy 6/6 entre decodificación simple y DFlash2.

## Capacidades

- Generación de texto conversacional y continuaciones de chat, según el pipeline `text-generation` y la plantilla `chat_template.jinja` incluida.
- Razonamiento y código: la evaluación de fidelidad cubre dominios de chat, código, matemáticas, estructurado y herramientas, lo que indica que el modelo base está entrenado para esas tareas.
- Soporte de tool calling y uso estructurado: el conjunto de evaluación incluye el dominio "tools" y "structured", lo que sugiere capacidad para function calling y salidas con formato.
- Capacidades multilingües presentes pero degradadas en esta cuantización: top-1 de 83,6 % en el dominio multilingüe frente al 92,76 % global.
- Compatibilidad con decodificación especulativa mediante el drafter `aktor-lab/Qwen4-35B-A3B-DFlash2-FITQ-6.00bpw`.
- No se documentan capacidades de visión en esta variante; la tier de 3,00 bpw se sirve explícitamente en modo solo texto y el autor indica que `--vision` está bloqueado en el motor hasta un PR posterior.

## Casos de uso

- Despliegue en tarjetas de 24 GB: el tronco de texto ocupa 15,12 GiB, por lo que cabe en RTX 4090, RTX 5090 o RTX PRO 6000 con margen para caché KV en FP8 y contexto de 8K. Es el caso de uso principal declarado por el autor.
- Inferencia en DGX Spark: el autor reporta 57,0 tok/s en decodificación simple con concurrencia 1, lo que lo convierte en la variante más rápida de la familia para este dispositivo.
- Asistentes conversacionales de código y prosa: la fidelidad medida en los dominios de código y prosa (top-1 global 92,76 %) permite usar el modelo en tareas de generación y revisión de código donde no se requiere paridad exacta con BF16.
- Pipelines de agentes con tool calling: la inclusión del dominio de herramientas en la evaluación y la plantilla de chat permiten integrarlo en flujos de llamadas a funciones, siempre que el motor TensorFold esté disponible en el entorno.
- Decodificación especulativa en producción: combinado con el drafter DFlash2 de 6,00 bpw, el autor valida paridad greedy 6/6 y concurrencia 6/6, lo que habilita despliegues con mayor throughput manteniendo la calidad.
- Evaluación y prototipado de cuantizaciones: los receipts públicos con KL, top-1, top-5 y perplejidad permiten reproducir la comparación entre tiers (3,00 a 6,00 bpw) para decidir el equilibrio calidad/tamaño en un proyecto concreto.
- Cargas de trabajo solo en inglés o dominios no multilingües: dado que el multilingüe es el dominio más débil, es adecuado para aplicaciones monolingües donde el ahorro de VRAM frente a 4,00 bpw sea prioritario.

## Benchmarks y rendimiento

Datos de fidelidad frente a BF16 publicados por el autor (corpus v1, 32 × 2.048 = 65.504 predicciones, ruta de activación A8):

| Tier | Tamano | KL forward | Top-1 | Top-5 | PPL FITQ vs BF16 | Residente en tarjeta |
|---|---:|---:|---:|---:|---|---:|
| 6,00 bpw | 48,43 GB | 0,02479 | 95,03 % | 99,87 % | 3,808 vs 3,804 | 25,30 GiB |
| 5,00 bpw + MTP | 44,17 GB | 0,01922* | 95,40 % | 99,91 % | 3,548 vs 3,549 | 21,35 GiB |
| 4,00 bpw | 40,01 GB | 0,03695 | 93,97 % | 99,71 % | 3,807 vs 3,813 | 17,05 GiB |
| **3,50 bpw + MTP** | **37,93 GB** | **0,05186** | **92,76 %** | **99,58 %** | **3,799 vs 3,809** | **15,12 GiB** |
| 3,00 bpw | 35,82 GB | 0,09213 | 90,04 % | 99,19 % | 3,801 vs 3,810 | 13,15 GiB |

\*La fila de 5,00 bpw se midió en un panel pareado de 48 documentos (32.005 tokens), no directamente comparable con el corpus v1 del resto.

Rendimiento por dominio multilingüe (KL / top-1): 6,00 bpw 0,069; 4,00 bpw 0,105; 3,50 bpw 0,143 con top-1 83,6 %; 3,00 bpw 0,249 con top-1 78,0 %.

Velocidad reportada por el autor: 57,0 tok/s en DGX Spark con decodificación simple, concurrencia 1, límite de reloj de GPU a 2.200 MHz, KV en FP8, caché de prompt desactivada, prompts calibrados de 8K y 400 tokens de salida. No se publican resultados de benchmarks estándar (MMLU, HumanEval, GSM8K) en la información disponible.

## Requisitos de hardware

- VRAM estimada: 15,12 GiB residentes en tarjeta para el tronco de texto, más caché KV en FP8 y overhead del motor; el autor lo admite con `--card-cap 24`.
- GPU recomendadas: NVIDIA Blackwell `sm_120` (RTX PRO 6000, serie RTX 50) y `sm_121` (DGX Spark). El formato FITQ está orientado a estas arquitecturas.
- Cabe en GPU de consumo: sí, en tarjetas de 24 GB como RTX 4090 o RTX 5090; el autor lo posiciona explícitamente como "la tier compacta para tarjetas de 24 GB".
- Opciones de despliegue: motor TensorFold (rama `qwen4-fitq` del repositorio del autor); no se documenta soporte para vLLM, llama.cpp, Ollama ni TGI, dado que el formato `model.fitq` es propietario.
- Throughput: 57,0 tok/s en DGX Spark con concurrencia 1 en decodificación simple; el autor reporta paridad y concurrencia 6/6 con el drafter DFlash2. No se publican cifras de latencia para RTX PRO 6000 ni RTX 5090 en el fragmento disponible.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Calidad relativa | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| Qwen4-35B-A3B-FITQ-3.50bpw | 35B totales / ~3B activos | no disponible | Top-1 92,76 %, KL 0,05186 vs BF16 | apache-2.0 | Hugging Face, motor TensorFold |
| Qwen4-35B-A3B-FITQ-4.00bpw | 35B totales / ~3B activos | no disponible | Top-1 93,97 %, KL 0,03695 vs BF16 | apache-2.0 | Hugging Face, motor TensorFold |
| Qwen4-35B-A3B-FITQ-6.00bpw | 35B totales / ~3B activos | no disponible | Top-1 95,03 %, KL 0,02479 vs BF16 | apache-2.0 | Hugging Face, motor TensorFold |
| Qwen/Qwen4-35B-A3B (BF16) | 35B totales / ~3B activos | no disponible | Referencia de fidelidad | apache-2.0 | Hugging Face |

No se dispone en la información proporcionada de comparativas con modelos de otros autores (por ejemplo, otras familias MoE de tamaño similar); esos datos figuran como no disponibles.

## Limitaciones y advertencias

- El dominio multilingüe es el más degradado: KL 0,143 y top-1 83,6 % a 3,50 bpw; el autor recomienda 4,00 bpw o superior para cargas multilingües.
- Riesgo de alucinación inherente al modelo base, no cuantificado en la model card; la cuantización añade una degradación adicional medida en KL y flips de alta confianza (44 flips con p ≥ 0,9, 0,133 %).
- El formato `model.fitq` es propietario y requiere el motor TensorFold; no hay soporte documentado para ecosistemas estándar como llama.cpp, vLLM u Ollama, lo que limita la portabilidad.
- Orientado a NVIDIA Blackwell (`sm_120` y `sm_121`); no se documenta compatibilidad con arquitecturas anteriores (Ampere, Hopper) ni con GPU de otros fabricantes.
- Los tensores MTP se conservan pero son más lentos que la decodificación simple en TensorFold; para aprovechar la decodificación especulativa hay que usar el drafter DFlash2 de 6,00 bpw, lo que incrementa el consumo de VRAM.
- La tier de 3,00 bpw se sirve en modo solo texto porque `--vision` está bloqueado en el motor; no se documenta si esta variante de 3,50 bpw soporta visión.
- El repositorio tiene 0 descargas y 0 likes en el momento de la consulta, por lo que no hay validación comunitaria independiente de los resultados reportados.
- La licencia apache-2.0 permite uso comercial, pero conviene verificar las condiciones del motor TensorFold, que es software separado del modelo.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/aktor-lab/Qwen4-35B-A3B-FITQ-3.50bpw
- Modelo base: https://huggingface.co/Qwen/Qwen4-35B-A3B
- Drafter DFlash2 6,00 bpw: https://huggingface.co/aktor-lab/Qwen4-35B-A3B-DFlash2-FITQ-6.00bpw
- Tier 6,00 bpw: https://huggingface.co/aktor-lab/Qwen4-35B-A3B-FITQ-6.00bpw
- Tier 5,00 bpw: https://huggingface.co/aktor-lab/Qwen4-35B-A3B-FITQ-5.00bpw
- Tier 4,00 bpw: https://huggingface.co/aktor-lab/Qwen4-35B-A3B-FITQ-4.00bpw
- Tier 3,00 bpw: https://huggingface.co/aktor-lab/Qwen4-35B-A3B-FITQ-3.00bpw
- Repositorio de recetas y receipts: https://github.com/aktor-lab/Qwen4-TensorFold-FITQ
- Motor TensorFold (rama qwen4-fitq): https://github.com/aktor-lab/TensorFold/tree/qwen4-fitq
- Receipt de 3,50 bpw: https://github.com/aktor-lab/Qwen4-TensorFold-FITQ/blob/main/receipts/gb10-n6-fitq-3p50-42d29304-20261204/README.md
- Perfil del autor en Hugging Face: https://huggingface.co/aktor-lab
