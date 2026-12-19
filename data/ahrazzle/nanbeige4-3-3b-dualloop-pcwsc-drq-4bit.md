# ahrazzle/Nanbeige4.3-3B-DualLoop-PCWSC-DRQ-4bit

## Resumen

Nanbeige4.3-3B-DualLoop-PCWSC-DRQ-4bit es una versión cuantizada a 4 bits del modelo Nanbeige4.3-3B de Nanbeige, un transformer "con bucles" (looped transformer) que ejecuta sus 22 capas físicas dos veces por pasada hacia delante, comportándose como 44 capas efectivas con parámetros compartidos. La cuantización la ha realizado Moissanite Labs / Foundation-0 (publicada bajo el usuario ahrazzle) mediante una técnica de cuantización post-entrenamiento (PTQ) específicamente diseñada para modelos recurrentes con pesos compartidos: Joint Dual-Loop Wishart-Damped PC-WSC combinada con refinamiento Distributionally Robust (DRQ).

El problema que resuelve es que la cuantización post-entrenamiento estándar asume una única covarianza de entrada estacionaria por matriz de pesos, lo cual falla en un transformer con pesos reutilizados en dos pasadas con distribuciones de entrada distintas. Esta versión empaqueta las 154 matrices lineales del decodificador a 4,125 bits por peso (int4 simétrico en grupos de 128) manteniendo embeddings, cabeza de salida y normalizaciones en 16 bits, reduciendo el checkpoint de 8,34 GB a 3,6655 GB (2,275x menor) con una pérdida mínima de calidad (perplejidad WikiText-2 de 31,8153 frente a 31,7334 del original en 16 bits).

Es relevante ahora porque permite ejecutar un modelo de ~4,17B parámetros únicos en GPUs pequeñas (3,44 GiB de memoria residente) con un kernel Triton incluido que acelera la decodificación en CUDA, y porque documenta una metodología reproducible de PTQ para arquitecturas con bucles, un caso poco cubierto por las herramientas estándar.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer con bucles (looped transformer): 22 capas físicas ejecutadas 2 veces (44 capas efectivas), pesos compartidos |
| Parametros totales | 2.619.964.416 según metadatos del Hub; 4,17B parámetros únicos según la model card |
| Parametros activos | No aplica (no es MoE) |
| Longitud de contexto | No disponible |
| Tipos de cuantizacion | int4 simétrico en grupos de 128 (4,125 bits por peso) en 154 matrices lineales del decodificador; embeddings, cabeza de salida y normas en 16 bits |
| Idiomas soportados | Inglés (en) |
| Licencia | Apache 2.0 (heredada del modelo base) |
| Formato de pesos | safetensors (checkpoint de 3,6655 GB / 3,4138 GiB) |

## Arquitectura y entrenamiento

El modelo base es un transformer con bucles: 22 capas físicas de decodificador que se ejecutan dos veces por pasada hacia delante (`num_loops = 2`, 44 capas efectivas) con parámetros compartidos entre iteraciones. El vocabulario es de 166.144 tokens. La cuantización no implica entrenamiento alguno: es PTQ pura, sin QAT, sin destilación y sin capas de respaldo en 8 bits, construida en 6,3 minutos sobre una única GPU L4.

La innovación técnica principal es el tratamiento conjunto de las dos pasadas. La covarianza de calibración de la segunda pasada se desplaza respecto a la primera en 2,27x en distancia de Frobenius y 7,44x en ratio de condición generalizada (87 de 88 sitios por encima del nulo), por lo que el método promedia los Hessianos de ambos bucles ($H_{joint} = \frac{1}{2}(H^{(1)} + H^{(2)}) + 0,15\,\bar{h}\,I$, con amortiguamiento Wishart ridge) antes de redondear. Después aplica refinamiento DRQ, que prueba a invertir valores individuales y pares que suman cero, aceptando el cambio solo si reduce una combinación de error medio y error en el peor caso con una guarda de no incrementar el error de calibración. Los pesos se almacenan como nibbles de 4 bits con desplazamiento de 8 más escalas de grupo en 16 bits, y un kernel Triton fusionado multiplica directamente sin desempaquetar a 16 bits, logrando 11,66x más velocidad que la desquantización eager en decodificación.

## Capacidades

- Generación de texto conversacional en inglés (pipeline `text-generation`, etiqueta `conversational`).
- Razonamiento y generación de código y matemáticas heredados del modelo base Nanbeige4.3-3B (no se detallan capacidades específicas en la información disponible).
- Carga nativa mediante `transformers` con `trust_remote_code=True` (`custom_code`).
- Kernel Triton incluido para acelerar la decodificación con batch único en CUDA.
- Soporte de cuantización int4 empaquetada con escalas de grupo.
- No se documenta soporte de tool calling, agentes, visión, audio ni modo de razonamiento explícito en la información disponible.

## Casos de uso

- Inferencia en GPU de gama baja: el checkpoint ocupa 3,44 GiB residentes (3,69 GiB de pico), por lo que cabe en GPUs consumer de 8 GB o incluso 6 GB, permitiendo servir el modelo en entornos con VRAM limitada donde el original de 16 bits (7,83 GiB) no entra.
- Investigación en cuantización post-entrenamiento de modelos con bucles: la model card documenta la metodología completa (Hessianos duales, amortiguamiento Wishart, DRQ) y las métricas de degradación, sirviendo como referencia reproducible para estudiar PTQ en arquitecturas recurrentes con pesos compartidos.
- Despliegue de chat conversacional en inglés en entornos embebidos o edge con CUDA: el kernel Triton alcanza 13,64 tok/s en una L4 con batch único, suficiente para asistentes interactivos de baja concurrencia.
- Prototipado rápido de aplicaciones de generación de texto: el modelo se carga con `AutoModelForCausalLM` estándar y `trust_remote_code=True`, sin necesidad de pipelines de cuantización adicionales.
- Evaluación comparativa de técnicas de cuantización: permite medir el impacto de PC-WSC + DRQ frente a QAD + RL-QAT (la versión INT4 oficial de Nanbeige, 3,73 GiB) con métricas de perplejidad y acuerdo de tokens (81,81% top-1, KL de 0,1931).
- Servicio de decodificación de baja latencia en una sola GPU: la combinación de pesos int4 y kernel fusionado reduce el ancho de banda de memoria necesario, adecuado para aplicaciones de un solo usuario o cargas de trabajo con batch pequeño.

## Benchmarks y rendimiento

| Metrica | Este modelo (4-bit) | Original 16-bit |
|---|---|---|
| Perplejidad WikiText-2 | 31,8153 | 31,7334 (+0,258%) |
| Suite de 16 prompts (exact match) | 9/16 | 9/16 |
| Divergencia KL | 0,1931 | — |
| Acuerdo top-1 de tokens | 81,81% | — |
| Tamaño del checkpoint | 3,6655 GB (3,4138 GiB) | 8,34 GB |
| Memoria GPU residente | 3,442 GiB | 7,832 GiB |
| Memoria GPU pico | 3,686 GiB | — |
| Velocidad de decodificación (L4) | 13,64 tok/s (kernel Triton); 1,17 tok/s (PyTorch eager) | — |

No se han publicado resultados de benchmarks estándar (MMLU, HumanEval, GSM8K) en la información disponible.

## Requisitos de hardware

- VRAM estimada: 3,442 GiB residentes y 3,686 GiB de pico en inferencia (frente a 7,832 GiB del original en 16 bits).
- GPU recomendadas: NVIDIA L4 (medida de referencia con 13,64 tok/s usando el kernel Triton); cualquier GPU CUDA con al menos 4 GB de VRAM libre para el kernel Triton.
- Cabe en GPU consumer: sí, en tarjetas de 6 GB o más (RTX 2060 6GB, RTX 3060, RTX 4060, RTX 4090, etc.); en 4 GB el margen es muy ajustado.
- Opciones de despliegue: `transformers` con `trust_remote_code=True` (soporte nativo); el kernel Triton requiere CUDA. No se documenta compatibilidad con vLLM, llama.cpp, Ollama ni TGI en la información disponible.
- Latencia y throughput: 13,64 tok/s en decodificación con batch único en L4 usando el kernel Triton; 1,17 tok/s en PyTorch eager (11,66x más lento).

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Perplejidad WikiText-2 | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| Nanbeige4.3-3B-DualLoop-PCWSC-DRQ-4bit | 4,17B únicos (2,62B en metadatos Hub) | No disponible | 31,8153 | Apache 2.0 | Hugging Face (34 descargas) |
| Nanbeige/Nanbeige4.3-3B (original 16-bit) | 4,17B únicos | No disponible | 31,7334 | Apache 2.0 | Hugging Face |
| Nanbeige4.3-3B-INT4 (QAD + RL-QAT oficial) | 4,17B únicos | No disponible | No disponible | Apache 2.0 | Hugging Face (3,73 GiB) |

La versión cuantizada ocupa 0,32 GiB menos que la INT4 oficial de Nanbeige y reduce la memoria de 7,832 GiB a 3,442 GiB respecto al original, con una degradación de perplejidad del 0,258%.

## Limitaciones y advertencias

- Solo soporta inglés; no se declara multilingüismo.
- La longitud de contexto no está documentada en la información disponible.
- Riesgo de alucinación inherente a un modelo de 3B parámetros; no se han publicado evaluaciones de fidelidad factual.
- La cuantización int4 introduce una degradación medible (perplejidad +0,258%, 81,81% de acuerdo top-1), aceptable para uso general pero no recomendable para tareas que requieran precisión numérica extrema.
- La licencia Apache 2.0 se hereda del modelo base; no hay restricciones comerciales adicionales conocidas, pero conviene verificar los términos del modelo base Nanbeige4.3-3B.
- Requiere `trust_remote_code=True`, lo que implica ejecutar código personalizado del repositorio; auditar antes de usar en producción.
- El kernel Triton solo acelera decodificación con batch único en CUDA; en CPU o sin Triton la velocidad cae a 1,17 tok/s.
- El modelo está orientado a investigación en PTQ de modelos con bucles, no a servir como benchmark de razonamiento completo, según la propia model card.
- Con 34 descargas y 0 likes, el ecosistema y el soporte de la comunidad son mínimos.

## Enlaces

- Hugging Face: https://huggingface.co/ahrazzle/Nanbeige4.3-3B-DualLoop-PCWSC-DRQ-4bit
- Modelo base: https://huggingface.co/Nanbeige/Nanbeige4.3-3B
- Colección del autor: https://huggingface.co/collections/ahrazzle/best-in-class-standard-stack-6b060e6988afd65942cd7769
- Repositorio PC-WSC: https://github.com/Moissanite-Labs/pc-wsc
- Repositorio Aletheia: https://github.com/Foundation-0/aletheia
- Licencia: https://huggingface.co/ahrazzle/Nanbeige4.3-3B-DualLoop-PCWSC-DRQ-4bit/blob/main/LICENSE
- Paper DMO (arXiv:2612.14712): https://arxiv.org/abs/2612.14712
- Paper DRQ (arXiv:2610.11226): https://arxiv.org/abs/2610.11226
