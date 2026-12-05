# aktor-lab/Qwen4-35B-A3B-FITQ-4.00bpw

## Resumen

Qwen4-35B-A3B-FITQ-4.00bpw es una cuantizacion de 4.00 bits por peso (bpw) del modelo Qwen4-35B-A3B, un transformer de tipo mezcla de expertos (MoE) desarrollado por Qwen. La cuantizacion la firma aktor-lab (Lasse / Maxrio9 y Niklas Lenz / Nipale-ai), que aplica su propio esquema FITQ (trellis) empaquetado en el formato `model.fitq` de 40,01 GB para su motor de inferencia TensorFold. El objetivo es claro: reducir un modelo de 35B parametros totales (3B activos por token) a un peso que quepa en tarjetas de 24 GB y que corra a maxima velocidad en hardware NVIDIA Blackwell, en concreto `sm_120` (RTX PRO 6000 y RTX 50-series) y `sm_121` (DGX Spark).

La relevancia de esta ficha no esta en el modelo base, sino en la ingenieria de cuantizacion: el autor publica metricas de fidelidad frente a BF16 (KL forward de 0,03695, top-1 del 93,97 %, perplejidad 3,807 frente a 3,813) y cifras de rendimiento concretas (242,4 tok/s en un solo stream con decodificacion especulativa DFlash2 en una RTX PRO 6000, y 75,2 tok/s en DGX Spark). Es, por tanto, una pieza pensada para despliegue de produccion en hardware de consumo profesional, no para entrenamiento ni ajuste fino.

El modelo base Qwen4-35B-A3B no esta documentado en la informacion disponible (arquitectura exacta, tokens de entrenamiento, composicion del dataset). Lo que si se sabe es que es MoE, que incluye una cabeza MTP (multi-token prediction) y que el checkpoint base se distribuye bajo licencia Apache-2.0.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer MoE (mezcla de expertos) del modelo base Qwen4-35B-A3B; pesos cuantizados en formato FITQ (trellis) |
| Parametros totales | 35B (segun el nombre del modelo base) |
| Parametros activos | 3B (segun el nombre del modelo base, sufijo A3B) |
| Longitud de contexto | No disponible en la informacion proporcionada (se miden prompts de 8K y 128K, pero no se declara el maximo) |
| Tipos de cuantizacion | FITQ 4.00 bpw (trellis, bloques Hadamard de entrada de hasta 4096); existen tiers hermanos de 3.50, 5.00 y 6.00 bpw |
| Idiomas soportados | No disponible |
| Licencia | Apache-2.0 |
| Formato de pesos | `model.fitq` (formato propietario del motor TensorFold), 40.005.459.712 bytes |

## Arquitectura y entrenamiento

El modelo base es un transformer de mezcla de expertos con 35B parametros totales y 3B activos por token, segun la nomenclatura del checkpoint. Incluye una cabeza MTP (multi-token prediction) que, segun la model card, sirve de forma exacta pero es mas lenta que la decodificacion plana en TensorFold, por lo que se recomienda usar el drafter DFlash2 en su lugar. No hay informacion disponible sobre el numero de tokens de entrenamiento, la composicion del dataset ni si se aplicaron tecnicas de RLHF o DPO en el modelo base.

La innovacion tecnica de esta publicacion es la cuantizacion FITQ: un esquema de trellis que empaqueta los pesos en bloques Hadamard de entrada de hasta 4096 elementos, aceptados por TensorFold sin modificaciones. El autor verifica la fidelidad con `fitq eval` contra el checkpoint BF16 local usando los mismos token IDs en ambos lados, sobre un corpus held-out de 6 dominios (chat, codigo, matematicas, multilingue, estructurado y herramientas) con 32 × 2048 = 65.504 predicciones y ruta de activacion A8. Las pruebas de admision (`admit`) y de contrato de kernel (`sm_120` FITQ 62/62 PASS, 212/212 grupos) y la paridad de IDs enteros greedy (7/7 entre decodificacion plana y DFlash2) respaldan la reproducibilidad del empaquetado.

## Capacidades

- Generacion de texto y conversacion multi-turno, con plantilla de chat incluida (`chat_template.jinja`).
- Razonamiento y generacion de codigo, evaluados en el corpus interno del autor en los dominios de codigo y matematicas.
- Salida estructurada (JSON y similares), con un dominio especifico de evaluacion "structured".
- Uso de herramientas (tool calling), con un dominio especifico de evaluacion "tools" en el corpus de fidelidad.
- Capacidades multilingues, aunque es el dominio con peor fidelidad de cuantizacion en todos los tiers (KL 0,105 a 4.00 bpw).
- Decodificacion especulativa mediante un drafter DFlash2 externo (modelo companion de 6.00 bpw) para acelerar la inferencia.
- Cabeza MTP incluida en los pesos, aunque el autor recomienda no usarla para servir por ser mas lenta que la decodificacion plana.

## Casos de uso

- Despliegue de altas prestaciones en RTX PRO 6000: con 242,4 tok/s en un solo stream y 363,3 tok/s agregados a 8 streams, es adecuado para servir un asistente conversacional de baja latencia a varios usuarios simultaneos en una sola GPU de 96 GB.
- Inferencia en estaciones de trabajo con DGX Spark: el tier de 4.00 bpw ocupa 17,05 GiB en tarjeta, por lo que cabe en el espacio unificado de 121 GiB del GB10 y permite servir a 75,2 tok/s con el drafter FITQ-6.
- Despliegue en tarjetas de 24 GB: segun la model card, el modelo "cabe en tarjetas de 24 GB", lo que habilita ejecutar un MoE de 35B en GPUs de consumo profesional (RTX 4090 y similares) siempre que se use el motor TensorFold.
- Generacion de codigo en pipelines de CI/CD: el dominio de codigo mantiene 149,6 tok/s en decodificacion plana y el modelo soporta tool calling, lo que permite integrarlo en flujos de revision o generacion de parches con contexto de 8K a 128K.
- Procesamiento de documentos largos: con prompts calibrados de 128K y 144,7 tok/s en decodificacion plana, es viable resumir o extraer informacion de contratos, informes o bases de codigo extensas.
- Atencion al cliente automatizada: la ventana de contexto larga y el soporte multilingue permiten gestionar conversaciones multi-turno, aunque conviene vigilar el dominio multilingue por su mayor degradacion (KL 0,105 a 4.00 bpw).
- Prototipado e investigacion de cuantizacion: al publicar receipts reproducibles (KL, top-1, top-5, PPL, flips de alta confianza) y scripts de evaluacion, sirve como referencia para comparar esquemas de cuantizacion sobre el mismo modelo base.

## Benchmarks y rendimiento

Fidelidad frente a BF16 (corpus v1, 65.504 predicciones, ruta A8):

| Tier | Tamano | Forward KL | Top-1 | Top-5 | Flips HC (p ≥ 0,9) | PPL FITQ vs BF16 |
|---|---:|---:|---:|---:|---:|---|
| 6.00 bpw | 48,43 GB | 0,02479 | 95,03 % | 99,87 % | 8 (0,024 %) | 3,808 vs 3,804 |
| 5.00 bpw + MTP | 44,17 GB | 0,03065 | 94,37 % | 99,80 % | 0,039 % | 3,804 vs 3,812 |
| **4.00 bpw** | **40,01 GB** | **0,03695** | **93,97 %** | **99,71 %** | **25 (0,075 %)** | **3,807 vs 3,813** |
| 3.50 bpw + MTP | 37,93 GB | 0,05186 | 92,76 % | 99,58 % | 44 (0,133 %) | 3,799 vs 3,809 |

Rendimiento en RTX PRO 6000 Blackwell 96 GB (`sm_120`), 4.00 bpw, relojes de fabrica, greedy, KV en FP8, prompts de 8K, 400 tokens de salida (tok/s en code / prose / structured):

| Modo | c=1 decode | c=4 agregado | c=8 agregado | 128K c=1 decode | VRAM pico (8K×8 / 128K×1) |
|---|---|---|---|---|---|
| Plano | 149,6 / 148,7 / 148,5 | 296,8 / 295,9 / 296,4 | 361,8 / 362,7 / 363,3 | 144,7 / 144,8 / 144,6 | 22,2 GB / 25,8 GB |
| DFlash2 | 242,4 / 191,6 / 205,0 | 310,4 / 302,3 / 295,4 | 355,9 / 338,0 / 335,1 | 232,8 / 195,5 / 229,0 | 26,0 GB / 27,2 GB |

Rendimiento en DGX Spark GB10 (121 GiB unificados, `sm_121`):

| Tier | Plano c=1 | DFlash2 c=1 | Plano c=8 agg | DFlash2 c=8 agg | 128K c=1 code plano / DFlash2 |
|---|---|---|---|---|---|
| 6.00 bpw | 49,8 / 49,4 / 49,2 | 68,0 / 61,5 / 67,2 | 90,9 / 93,1 / 93,0 | 95,0 / 92,4 / 91,9 | 47,3 / 73,2 |
| 5.00 bpw | 51,5 / 51,4 / 51,2 | 75,3 / 57,9 / 66,2 | 91,8 / 90,8 / 91,2 | 95,6 / 90,0 / 88,8 | no medido |
| 4.00 bpw | no disponible en el extracto | no disponible en el extracto | no disponible en el extracto | no disponible en el extracto | no disponible en el extracto |

## Requisitos de hardware

- VRAM en tarjeta: 17,05 GiB para el tronco de texto a 4.00 bpw (admitido con `--card-cap 96`, 212/212 grupos). VRAM pico medida: 22,2 GB con 8K×8 en modo plano y 25,8 GB con 128K×1; con DFlash2 sube a 26,0 GB y 27,2 GB respectivamente.
- GPU recomendadas: NVIDIA RTX PRO 6000 Blackwell 96 GB (`sm_120`) para maxima velocidad; DGX Spark GB10 (`sm_121`) para entornos de escritorio con memoria unificada.
- Cabe en tarjetas de 24 GB segun la model card, siempre que se use el motor TensorFold con soporte de los kernels FITQ para `sm_120`/`sm_121`.
- Opciones de despliegue: exclusivamente el motor TensorFold (rama `qwen4-fitq` del repositorio del autor). No se mencionan vLLM, llama.cpp, Ollama ni TGI, y el formato `model.fitq` no es GGUF ni safetensors.
- Throughput: 149,6 tok/s en un solo stream (plano) y 242,4 tok/s con DFlash2 en RTX PRO 6000; 363,3 tok/s agregados a 8 streams. En DGX Spark, 75,2 tok/s con el drafter FITQ-6 a 5.00 bpw (el dato de 4.00 bpw no aparece completo en el extracto).
- Companion necesario para decodificacion especulativa: `aktor-lab/Qwen4-35B-A3B-DFlash2-FITQ-6.00bpw`.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Formato / motor | Licencia | Notas |
|---|---|---|---|---|---|
| Qwen4-35B-A3B-FITQ 4.00 bpw (este) | 35B totales / 3B activos | no disponible | `model.fitq` / TensorFold | Apache-2.0 | 40,01 GB, 17,05 GiB en tarjeta, KL 0,03695 |
| Qwen4-35B-A3B-FITQ 6.00 bpw (hermano) | 35B / 3B | no disponible | `model.fitq` / TensorFold | Apache-2.0 | 48,43 GB, 25,30 GiB en tarjeta, KL 0,02479; mayor fidelidad, menor velocidad |
| Qwen4-35B-A3B-FITQ 3.50 bpw + MTP (hermano) | 35B / 3B | no disponible | `model.fitq` / TensorFold | Apache-2.0 | 37,93 GB, 15,12 GiB en tarjeta, KL 0,05186; menor huella, peor fidelidad multilingue |
| Qwen4-35B-A3B BF16 (base) | 35B / 3B | no disponible | safetensors (presumible) | Apache-2.0 | Referencia de fidelidad; no cabe en 24 GB |

No se dispone de datos de benchmarks de terceros (MMLU, HumanEval, GSM8K) ni de comparaciones con modelos de otros fabricantes en la informacion proporcionada.

## Limitaciones y advertencias

- El dominio multilingue es el mas degradado por la cuantizacion en todos los tiers: KL de 0,105 a 4.00 bpw y top-1 del 83,6 % a 3.50 bpw. No recomendable para produccion multilingue exigente sin validacion propia.
- Riesgo de alucinacion inherente al modelo base; la cuantizacion anade desviacion: 25 flips de alta confianza (p ≥ 0,9) por cada 65.504 predicciones a 4.00 bpw.
- Dependencia total del motor TensorFold y del formato `model.fitq`: no hay soporte para vLLM, llama.cpp, Ollama ni TGI, lo que limita la portabilidad y ata el despliegue al repositorio del autor.
- El modelo solo esta validado para kernels `sm_120` (RTX PRO 6000, RTX 50-series) y `sm_121` (DGX Spark); no se declara soporte para arquitecturas anteriores (Ampere, Hopper) ni para GPUs AMD.
- La cabeza MTP incluida sirve de forma exacta pero es mas lenta que la decodificacion plana en TensorFold; usarla por defecto penaliza el rendimiento.
- El repositorio tiene 0 descargas y 0 likes en el momento de la consulta, y la fecha de creacion es de diciembre de 2026; se trata de una publicacion muy reciente y sin validacion independiente.
- La licencia Apache-2.0 permite uso comercial, pero conviene revisar los terminos del modelo base Qwen4-35B-A3B por si anaden restricciones adicionales.
- No hay informacion sobre sesgos, idiomas soportados ni limites exactos de contexto en la documentacion proporcionada.

## Enlaces

- Hugging Face: https://huggingface.co/aktor-lab/Qwen4-35B-A3B-FITQ-4.00bpw
- Modelo base: https://huggingface.co/Qwen/Qwen4-35B-A3B
- Drafter companion: https://huggingface.co/aktor-lab/Qwen4-35B-A3B-DFlash2-FITQ-6.00bpw
- Repositorio de recetas y receipts: https://github.com/aktor-lab/Qwen4-TensorFold-FITQ
- Motor TensorFold (rama qwen4-fitq): https://github.com/aktor-lab/TensorFold/tree/qwen4-fitq
- Perfil del autor en Hugging Face: https://huggingface.co/aktor-lab
- Receipt RTX PRO 6000 `sm_120` (item #82): https://github.com/aktor-lab/Qwen4-TensorFold-FITQ/blob/main/receipts/qwen4-35b-a3b-fitq-4p0-thinkstation-sm120-item82.md
- Receipt DGX Spark (item #43): https://github.com/aktor-lab/Qwen4-TensorFold-FITQ/blob/main/receipts/qwen4-35b-a3b-fitq-4p0-spark2-item43.md
- Receipt 6.00 bpw DGX Spark (item #248): https://github.com/aktor-lab/Qwen4-TensorFold-FITQ/blob/main/receipts/spark2-gb10-fitq-6p00-r4096-item248-20261205/README.md
- Receipt 5.00 bpw DGX Spark (item #131): https://github.com/aktor-lab/Qwen4-TensorFold-FITQ/blob/main/receipts/spark1-fitq-5p00-r4096-mtp-serve-20261204/README.md
- Receipt 3.50 bpw DGX Spark (item #128): https://github.com/aktor-lab/Qwen4-TensorFold-FITQ/blob/main/receipts/spark2-gb10-fitq-3p50-42d29304-item128-20261204/README.md
- X del coautor Lasse: https://x.com/lasse_ai
- X del coautor Niklas Lenz: https://x.com/niklaslenz_ai
