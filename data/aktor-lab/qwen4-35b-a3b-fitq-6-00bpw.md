# aktor-lab/Qwen4-35B-A3B-FITQ-6.00bpw

## Resumen

Qwen4-35B-A3B-FITQ-6.00bpw es una cuantización de 6,00 bits por peso (bpw) del modelo base Qwen/Qwen4-35B-A3B, publicada por el colectivo aktor-lab (Lasse y Niklas Lenz). Utiliza la técnica propietaria FITQ (trellis) desarrollada para el motor de inferencia TensorFold, y está optimizada específicamente para GPUs NVIDIA de arquitectura Blackwell (sm_120 y sm_121). El objetivo es ofrecer la máxima calidad de cuantización posible dentro de la familia FITQ, preservando casi por completo el comportamiento del modelo en BF16.

El modelo base es un transformer de tipo Mixture-of-Experts (MoE) con 35 mil millones de parámetros totales, del cual solo un subconjunto se activa por token (A3B). Esta ficha se centra en la versión cuantizada, que ocupa 48,43 GB en disco y se sirve exclusivamente mediante el motor TensorFold en un commit fijado. La cuantización logra una divergencia KL de 0,02479 nats/token frente a BF16, con un 95,03 % de coincidencia top-1 y solo 8 flips de alta confianza sobre 65.504 predicciones.

La relevancia actual radica en que permite desplegar un modelo MoE de 35B en tarjetas de 96 GB (RTX PRO 6000) o en DGX Spark, e incluso en GPUs de 32 GB con límites de contexto explícitos, manteniendo una fidelidad casi indistinguible del modelo original. Es la opción recomendada cuando la calidad es prioritaria sobre el ahorro de memoria.

## Especificaciones técnicas

| Parámetro | Valor |
|---|---|
| Arquitectura | Transformer Mixture-of-Experts (MoE), basada en Qwen4-35B-A3B |
| Parámetros totales | 35B (modelo base) |
| Parámetros activos | 3B (aproximado, según nomenclatura A3B del modelo base) |
| Longitud de contexto | Hasta 262.144 tokens (auto-window en Blackwell); 147.456 tokens en RTX 5090 con drafts; 8.192 tokens en RTX PRO 4500 sin drafts |
| Tipos de cuantización | FITQ (trellis) a 6,00 bpw |
| Idiomas soportados | no disponible |
| Licencia | Apache-2.0 |
| Formato de pesos | model.fitq (formato propietario TensorFold) |

## Arquitectura y entrenamiento

El modelo base Qwen4-35B-A3B emplea una arquitectura transformer con mezcla de expertos (MoE), donde cada token activa aproximadamente 3B de los 35B parámetros totales. La cuantización FITQ utiliza una representación trellis con bloques Hadamard de entrada de hasta 4.096 elementos (pack r4096), aceptada sin modificaciones por el motor TensorFold. El archivo resultante pesa 48.431.239.424 bytes y tiene un SHA-256 verificado.

No se dispone de información sobre los datos de entrenamiento del modelo base (número de tokens, composición del dataset, si hubo RLHF o DPO) en la documentación proporcionada. La cuantización en sí no reentrena el modelo: es un proceso post-entrenamiento que comprime los pesos preservando la función de salida. La innovación técnica principal es el esquema FITQ de 6,00 bpw, que logra una divergencia KL un 33 % inferior a la variante de 4,00 bpw en los seis dominios evaluados, a cambio de un 21 % más de bytes en disco. El módulo MTP (multi-token prediction) se omite en esta versión; en su lugar se recomienda emparejarlo con el drafter DFlash2 para decodificación especulativa.

## Capacidades

- Generación de texto y conversación multi-turno, con pipeline text-generation.
- Razonamiento y matemáticas (heredadas del modelo base Qwen4-35B-A3B).
- Generación de código, con soporte para flujos estructurados.
- Capacidades de visión: el release gate incluye soporte `--vision` con paridad de texto byte-idéntica y HTTP 200 en imágenes simples y múltiples.
- Decodificación especulativa mediante el drafter DFlash2 (hasta 1,72x–1,98x de aceleración en visión según receipt).
- Ventana de contexto larga: hasta 262.144 tokens en configuraciones Blackwell con auto-headroom.
- Tool calling y function calling: no disponible explícitamente en la información proporcionada.
- Soporte de agentes y razonamiento multi-paso: no disponible explícitamente.

## Casos de uso

- Despliegue de alta calidad en RTX PRO 6000 (96 GB): el modelo cabe con la totalidad de sus pesos en la tarjeta y permite ventanas de contexto de hasta 262.144 tokens, ideal para asistentes de documentación extensa o análisis de repositorios completos.
- Inferencia en DGX Spark (GB10, sm_121): permite ejecutar un MoE de 35B en un dispositivo compacto con contexto auto-gestionado y decodificación especulativa DFlash2.
- Procesamiento de imágenes y texto combinados: gracias al soporte `--vision` del release gate, puede usarse en pipelines de análisis de documentos escaneados o descripción de imágenes con contexto largo.
- Generación de código en producción: el modelo base está orientado a código; la cuantización preserva la fidelidad (KL 0,02479) y el motor TensorFold ofrece throughput de 523,0 tok/s en código con DFlash2 c=1 en RTX PRO 6000.
- Atención al cliente automatizada: la ventana de 147.456 tokens en RTX 5090 con drafts permite gestionar conversaciones multi-turno con historial extenso sin truncamiento.
- Investigación y evaluación de cuantizaciones: el par de modelos (4,00 bpw vs 6,00 bpw) y los receipts públicos permiten reproducir experimentos de divergencia KL y calidad por dominio.
- Servicio de inferencia concurrente: en RTX PRO 6000 se han validado 512/512 peticiones en soak c=64 a 1.115,3 tok/s, adecuado para APIs internas con múltiples usuarios.

## Benchmarks y rendimiento

| Métrica | FITQ 6,00 bpw | Referencia BF16 |
|---|---|---|
| Divergencia KL (nats/token) | 0,02479 | 0 (referencia) |
| Coincidencia top-1 | 95,03 % | 100 % |
| Flips de alta confianza | 8 / 65.504 | 0 |
| Perplejidad | 3,808 | 3,804 |

Rendimiento de inferencia en RTX PRO 6000 (sm_120, 188 SMs, 600 W, 3.090 MHz):

| Escenario | Resultado |
|---|---|
| Prefill 4K | 26.230,1 tok/s (-12,50 % TTFT vs pin anterior) |
| Prefill 32K | 24.730,3 tok/s (-10,24 % TTFT) |
| Retrieval 128K | 5,27 s (-10,6 %) |
| DFlash2 c=1 prose | 307,2 tok/s |
| DFlash2 c=1 code | 523,0 tok/s |
| DFlash2 c=1 conv | 430,7 tok/s |
| DFlash2 c=1 structured | 449,0 tok/s |
| Soak c=64 | 1.115,3 tok/s |

En DGX Spark GB10 (48 SMs, 2.200 MHz limitado): DFlash2 c=1 code 121,2 tok/s, prose 95,5 tok/s, conv 110,4 tok/s, structured 136,7 tok/s.

## Requisitos de hardware

- VRAM estimada: 48,43 GB de pesos; el trunk de texto residente en tarjeta ocupa 25,30 GiB según la model card.
- GPUs recomendadas: RTX PRO 6000 (96 GB, sm_120, 188 SMs), DGX Spark GB10 (sm_121, 48 SMs), RTX PRO 4500 (32 GB, sm_120, 82 SMs), RTX 5090 (32 GB, sm_120, 170 SMs).
- Cabe en consumer GPU: sí, en RTX 5090 (32 GB) con ventana de 147.456 tokens y drafts, y en RTX PRO 4500 (32 GB) con 8.192 tokens, una petición a la vez y sin drafts.
- Opciones de despliegue: exclusivamente TensorFold (commit fijado `ce031fa2`). No compatible con vLLM, llama.cpp, Ollama ni TGI, ya que el formato `model.fitq` es propietario.
- Latencia y throughput: ver tabla de benchmarks. En RTX PRO 6000 se alcanzan 26.230 tok/s en prefill 4K y 1.115,3 tok/s en soak c=64.
- Requiere arquitectura Blackwell (sm_120 o sm_121); no funciona en GPUs Ampere, Ada u Hopper.

## Comparativa con modelos similares

| Modelo | Parámetros | Contexto | Formato | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| Qwen4-35B-A3B-FITQ-6.00bpw | 35B (3B activos) | hasta 262.144 | model.fitq | Apache-2.0 | Hugging Face, motor TensorFold |
| Qwen4-35B-A3B-FITQ-4.00bpw | 35B (3B activos) | hasta 262.144 | model.fitq | Apache-2.0 | Hugging Face, motor TensorFold |
| Qwen/Qwen4-35B-A3B (BF16) | 35B (3B activos) | no disponible | safetensors | Apache-2.0 | Hugging Face |
| Qwen4-35B-A3B-DFlash2-FITQ-6.00bpw | 35B (3B activos) | hasta 262.144 | model.fitq | Apache-2.0 | Hugging Face, drafter especulativo |

La variante de 4,00 bpw reduce el tamaño de archivo un 21 % pero presenta una KL un 33 % superior en los seis dominios evaluados. El modelo BF16 original requiere el doble de memoria y no ofrece las optimizaciones de prefill ni el auto-window de TensorFold. El drafter DFlash2 no es un modelo independiente, sino un complemento para decodificación especulativa.

## Limitaciones y advertencias

- Dependencia total del motor TensorFold: el formato `model.fitq` no es compatible con ecosistemas estándar (vLLM, llama.cpp, Ollama, TGI). Esto limita la portabilidad y ata el despliegue a un commit concreto (`ce031fa2`).
- Restricción de hardware: solo funciona en GPUs NVIDIA Blackwell (sm_120 / sm_121). No hay soporte para Ampere, Ada, Hopper ni aceleradores no NVIDIA.
- En RTX PRO 4500 (32 GB) el contexto se limita a 8.192 tokens, una petición simultánea y sin drafts, lo que reduce drásticamente su aplicabilidad en producción.
- El módulo MTP se omite en esta cuantización; sin el drafter DFlash2 se pierde la aceleración especulativa.
- Riesgo de alucinación: inherente al modelo base; la cuantización no lo corrige ni lo agrava de forma significativa (perplejidad 3,808 vs 3,804).
- Sesgos conocidos: no disponible en la información proporcionada.
- Idiomas soportados: no disponible; no se puede confirmar cobertura multilingüe más allá de lo que herede el modelo base.
- Licencia Apache-2.0 permite uso comercial, pero la dependencia del motor TensorFold (cuyo código está en un repositorio de GitHub con rama específica) debe verificarse para cumplimiento en producción.
- Los receipts de rendimiento se obtuvieron con configuraciones de reloj y potencia específicas (por ejemplo, RTX 5090 a 450 W en lugar de 600 W); los números pueden variar en configuraciones de stock.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/aktor-lab/Qwen4-35B-A3B-FITQ-6.00bpw
- Modelo base: https://huggingface.co/Qwen/Qwen4-35B-A3B
- Drafter DFlash2: https://huggingface.co/aktor-lab/Qwen4-35B-A3B-DFlash2-FITQ-6.00bpw
- Repositorio de recetas y receipts: https://github.com/aktor-lab/Qwen4-TensorFold-FITQ
- Motor TensorFold (rama qwen4-fitq): https://github.com/aktor-lab/TensorFold/tree/qwen4-fitq
- Commit fijado del motor: https://github.com/aktor-lab/TensorFold/commit/ce031fa2f7de1328e130b5156f2ced8bc6040b49
- Receipt de visión dual-arch: https://github.com/aktor-lab/Qwen4-TensorFold-FITQ/blob/main/receipts/blackwell-fitq-vision-ce031fa2f-dualarch-20261209/README.md
- Receipt de presets de contexto: https://github.com/aktor-lab/Qwen4-TensorFold-FITQ/blob/main/receipts/blackwell-fitq-high-context-presets-34263ee0d-20261208/README.md
- Receipt RTX PRO 6000: https://github.com/aktor-lab/Qwen4-TensorFold-FITQ/blob/main/receipts/rtxpro6000-fitq-rc-526fd92a0-qualify-20261208/README.md
- Receipt DGX Spark GB10: https://github.com/aktor-lab/Qwen4-TensorFold-FITQ/blob/main/receipts/gb10-fitq-rc-34263ee0d-qualify-20261208/README.md
- Receipt RTX PRO 4500: https://github.com/aktor-lab/Qwen4-TensorFold-FITQ/blob/main/receipts/rtxpro4500-fitq-rc-34263ee0d-confirm-20261208/README.md
- Perfil del autor en Hugging Face: https://huggingface.co/aktor-lab
