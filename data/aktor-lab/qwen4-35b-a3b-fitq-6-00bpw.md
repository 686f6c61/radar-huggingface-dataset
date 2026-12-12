# aktor-lab/Qwen4-35B-A3B-FITQ-6.00bpw

## Resumen

Qwen4-35B-A3B-FITQ-6.00bpw es una cuantización de precisión mixta (6.00 bits por peso) del modelo Qwen4-35B-A3B de Alibaba, publicada por el colectivo aktor-lab. Emplea FITQ, un esquema de cuantización basado en retículos (trellis) desarrollado por los propios autores, y se sirve mediante TensorFold, un motor de inferencia optimizado específicamente para las arquitecturas Blackwell de NVIDIA (sm_120 y sm_121). El modelo base es un transformer de mezcla de expertos (MoE) con 35.000 millones de parámetros totales y aproximadamente 3.000 millones activos por token, del que se ha omitido la torre de visión para dejar únicamente el tronco de texto.

La relevancia de esta ficha radica en que documenta una técnica de compresión que preserva la calidad del BF16 con una divergencia KL de 0,015959 sobre un corpus de 48 documentos, un 6,28 % mejor que la cuantización anterior de 6.00 bpw del mismo autor. El pack ocupa 48,41 GB y reside parcialmente en tarjeta (25,29 GiB del tronco de texto), lo que permite ejecutarlo en GPUs de 32 GB con límites explícitos de contexto y en tarjetas de 96 GB sin restricciones prácticas.

El modelo está pensado para despliegues de inferencia de texto en hardware Blackwell, con soporte de decodificación especulativa mediante el drafter DFlash2 del mismo autor. La licencia Apache-2.0 facilita su uso comercial, aunque el ecosistema de herramientas (TensorFold) es todavía incipiente y específico de una familia de GPUs.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer MoE (mezcla de expertos), modelo base Qwen4-35B-A3B |
| Parametros totales | 35.000 millones (aproximado, segun nombre del modelo base) |
| Parametros activos | aproximadamente 3.000 millones (segun sufijo A3B) |
| Longitud de contexto | hasta 147.456 tokens en RTX 5090 con drafts; 8.192 tokens en RTX PRO 4500 sin drafts; contexto nativo del modelo base no disponible |
| Tipos de cuantizacion | FITQ trellis a 6.00 bpw (pack r4096, bloques Hadamard de entrada de hasta 4.096) |
| Idiomas soportados | no disponible |
| Licencia | Apache-2.0 |
| Formato de pesos | `model.fitq` (formato propietario de TensorFold), acompanado de `config.json`, `tokenizer.json`, `chat_template.jinja`, `tokenizer_config.json` |

## Arquitectura y entrenamiento

El modelo base Qwen4-35B-A3B es un transformer de mezcla de expertos con 35.000 millones de parámetros totales y unos 3.000 millones activos por token, lo que reduce el coste computacional de la inferencia manteniendo una capacidad de representación propia de un modelo denso mucho mayor. Esta ficha no reproduce el proceso de entrenamiento del modelo base (número de tokens, composición del dataset, etapas de RLHF o DPO), porque esa información no figura en la documentación proporcionada; para ello debe consultarse la model card original de Qwen.

La innovación técnica de esta publicación es la cuantización FITQ (trellis) a 6.00 bpw, que se aplica sobre el tronco de texto y omite la torre de visión. El pack se organiza en bloques Hadamard de entrada de hasta 4.096 elementos (r4096) y se sirve con TensorFold en un commit fijado (`ce031fa2`), con kernels CUDA específicos para `sm_120a` y `sm_121a`. La evaluación de calidad se realizó con divergencia KL forward sobre un corpus emparejado de 48 documentos (32.005 tokens), obteniendo 0,015959 frente a BF16, con un 95,82 % de coincidencia top-1 y un 99,92 % top-5. El pack incluye MTP `packed4` para decodificación especulativa y admite un drafter DFlash2 externo que acelera la generación.

## Capacidades

- Generación de texto conversacional y de propósito general, heredada del modelo base Qwen4-35B-A3B.
- Razonamiento multi-paso y matemáticas, en función de las capacidades del modelo base (no verificadas de forma independiente en esta ficha).
- Generación de código, sujeta a las capacidades del modelo base.
- Soporte de tool calling y function calling, presumiblemente heredado del modelo base; no confirmado en la documentación de la cuantización.
- Capacidades multilingües: no disponibles en la información proporcionada.
- Modo de razonamiento con etiquetas think: no confirmado en la documentación.
- Visión: **no incluida** en este pack (`--vision omit`, text-only).
- Decodificación especulativa mediante el drafter DFlash2 del mismo autor.

## Casos de uso

- Servicio de inferencia de texto en GPUs Blackwell de 96 GB (RTX PRO 6000): el pack reside en tarjeta y permite servir con contexto completo y decodificación especulativa, con un throughput medido de 381,70 tok/s en `sm_120` con paridad greedy exacta.
- Despliegue en DGX Spark (GB10, `sm_121`): el modelo cabe y ofrece 135,67 tok/s en la misma configuración de paridad, adecuado para prototipado en estaciones compactas.
- Ejecución en RTX 5090 (32 GB) con contexto limitado a 147.456 tokens y drafts activos: útil para asistentes de código o análisis de documentos largos en una sola GPU de consumo profesional.
- Ejecución en RTX PRO 4500 (32 GB) con contexto de 8.192 tokens y una sola petición simultánea: válido para tareas de generación de texto por lotes o asistentes de baja concurrencia.
- Evaluación comparativa de técnicas de cuantización: el pack incluye métricas de divergencia KL, top-1 y top-5 frente a BF16, lo que lo convierte en una referencia reproducible para investigar el impacto de FITQ en modelos MoE.
- Integración en pipelines de generación aumentada por recuperación (RAG) con contexto largo: la ventana de hasta 147.456 tokens en RTX 5090 permite insertar grandes volúmenes de documentos recuperados sin truncamiento agresivo.
- Servicio de decodificación especulativa con DFlash2: el par modelo + drafter permite medir y validar aceleraciones de decodificación en producción con paridad greedy exacta verificada por `token_sha256`.

## Benchmarks y rendimiento

| Metrica | Valor |
|---|---|
| Divergencia KL forward (48 docs, 32.005 tokens) vs BF16 | 0,015959 |
| Mejora frente al pack 6.00 bpw anterior (`7f11e5a3`) | -6,28 % |
| Coincidencia top-1 | 95,82 % |
| Coincidencia top-5 | 99,92 % |
| Flips de alta confianza | 1 (frente a 3 en el pack anterior) |
| Throughput `sm_120` 96 GB (paridad greedy, DFlash2) | 381,70 tok/s |
| Throughput `sm_121` GB10 (paridad greedy, DFlash2) | 135,67 tok/s |
| Throughput RTX 5090 (450 W, pack anterior, `--parallel 1`) | 6.284,92 tok/s en copia |
| Throughput RTX 5090 (450 W, pack anterior, `--parallel 2`) | 2.856,15 tok/s en copia |
| Soak `c=4` en RTX PRO 6000 | 219,742 tok/s (20/20) |

No se han publicado resultados de benchmarks estándar (MMLU, HumanEval, GSM8K) en la información disponible; las métricas anteriores miden la fidelidad de la cuantización y el rendimiento del motor, no la calidad del modelo base en tareas.

## Requisitos de hardware

- VRAM estimada: 48,41 GB para el pack completo; 25,29 GiB residentes en tarjeta para el tronco de texto.
- GPUs recomendadas: RTX PRO 6000 96 GB (`sm_120`), RTX PRO 4500 32 GB (`sm_120`), RTX 5090 32 GB (`sm_120`), DGX Spark GB10 (`sm_121`), RTX 50-series en general.
- Cabe en GPU de consumo profesional de 32 GB (RTX 5090, RTX PRO 4500) con límites explícitos de contexto y concurrencia; no se documenta compatibilidad con GPUs de consumo de 24 GB o menos.
- Opciones de despliegue: exclusivamente TensorFold en el commit fijado `ce031fa2` (rama `qwen4-fitq`); no se mencionan vLLM, llama.cpp, Ollama ni TGI.
- Throughput medido: 381,70 tok/s en RTX PRO 6000 96 GB y 135,67 tok/s en DGX Spark GB10 con DFlash2 y paridad greedy exacta.
- Latencia: no disponible de forma desagregada; el soak `c=4` en RTX PRO 6000 alcanza 219,742 tok/s sostenidos.
- El servidor de decodificación está verificado solo en Linux; Windows está verificado únicamente por compilación cruzada y tests de host, sin cifras de rendimiento.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Licencia | Disponibilidad | Notas |
|---|---|---|---|---|---|
| aktor-lab/Qwen4-35B-A3B-FITQ-6.00bpw | 35B totales / ~3B activos | hasta 147.456 tokens en RTX 5090; 8.192 en RTX PRO 4500 | Apache-2.0 | Hugging Face, motor TensorFold | Cuantización FITQ 6.00 bpw, text-only |
| Qwen/Qwen4-35B-A3B (BF16) | 35B totales / ~3B activos | contexto nativo del modelo base (no disponible) | Apache-2.0 | Hugging Face | Modelo original sin cuantizar; requiere más VRAM |
| aktor-lab/Qwen4-35B-A3B-DFlash2-FITQ-6.00bpw | 35B totales / ~3B activos | no disponible | Apache-2.0 | Hugging Face | Drafter para decodificación especulativa, complementario a esta ficha |
| Pack 6.00 bpw anterior (`7f11e5a3`) | 35B totales / ~3B activos | no disponible | Apache-2.0 | Hugging Face | Calidad inferior: KL 6,28 % peor y 3 flips de alta confianza |

No se dispone de datos de benchmarks estándar para comparar la calidad del modelo base con alternativas de la misma categoría (por ejemplo, otros MoE de ~35B); esa comparación queda fuera del alcance de la información proporcionada.

## Limitaciones y advertencias

- La cuantización introduce una divergencia KL de 0,015959 frente a BF16 y un flip de alta confianza; en producción debe validarse en el dominio concreto de uso.
- El pack es text-only: la torre de visión se ha omitido explícitamente, por lo que no admite entradas de imagen.
- El contexto máximo depende del hardware: 147.456 tokens solo en RTX 5090 con drafts; en RTX PRO 4500 se limita a 8.192 tokens y a una petición simultánea.
- El despliegue requiere TensorFold en un commit específico; no hay soporte documentado para vLLM, llama.cpp, Ollama ni TGI, lo que limita la portabilidad.
- El rendimiento está verificado solo en Linux; Windows carece de cifras de velocidad y solo cuenta con compilación cruzada y tests de host.
- Las cifras de throughput en RTX 5090 se obtuvieron con un límite de potencia de 450 W declarado y con el pack anterior `4067a980`; no se reclama velocidad para el pack `v1.0.3` `1197886d`.
- En DGX Spark las mediciones se realizaron con un límite de reloj de SM de 2.200 MHz y con `stock: false`, por lo que no representan una configuración de fábrica.
- No se dispone de información sobre sesgos, idiomas soportados ni evaluación de alucinación del modelo base en esta ficha.
- La licencia Apache-2.0 permite uso comercial, pero el ecosistema de herramientas asociado es joven y específico de hardware Blackwell.

## Enlaces

- Hugging Face: https://huggingface.co/aktor-lab/Qwen4-35B-A3B-FITQ-6.00bpw
- Modelo base: https://huggingface.co/Qwen/Qwen4-35B-A3B
- Drafter DFlash2: https://huggingface.co/aktor-lab/Qwen4-35B-A3B-DFlash2-FITQ-6.00bpw
- Repositorio de recetas y recibos: https://github.com/aktor-lab/Qwen4-TensorFold-FITQ
- Motor TensorFold (rama qwen4-fitq): https://github.com/aktor-lab/TensorFold/tree/qwen4-fitq
- Commit del motor: https://github.com/aktor-lab/TensorFold/commit/ce031fa2f7de1328e130b5156f2ced8bc6040b49
- Commit del pack en HF: https://huggingface.co/aktor-lab/Qwen4-35B-A3B-FITQ-6.00bpw/commit/231c96d0c8096793e25ccf2b3d9be1762e03e382
- Recibo de rendimiento DFlash2: https://github.com/aktor-lab/Qwen4-TensorFold-FITQ/blob/main/receipts/fitq-6p00-ab93977e-refresh-20261209/README.md
- Recibo de release gate `3accfe344`: https://github.com/aktor-lab/Qwen4-TensorFold-FITQ/blob/main/receipts/blackwell-fitq-windows-suffix-3accfe344-20261212/README.md
- Recibo de release gate `8eb4bb5cd`: https://github.com/aktor-lab/Qwen4-TensorFold-FITQ/blob/main/receipts/blackwell-fitq-plain8-u1-pdl-qtr-8eb4bb5cd-20261212/README.md
- Perfil de autor en Hugging Face: https://huggingface.co/aktor-lab
