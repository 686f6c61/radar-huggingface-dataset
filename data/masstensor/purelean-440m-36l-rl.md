# masstensor/PureLean-440M-36L-RL

## Resumen

PureLean-440M-36L-RL es un modelo de lenguaje de 439,4 millones de parámetros desarrollado por masstensor, especializado en demostración automática de teoremas en Lean 4. Se trata de un transformer estándar `LlamaForCausalLM` (RMSNorm, RoPE, GQA y SwiGLU) entrenado desde cero exclusivamente sobre código Lean 4 puro, sin preentrenamiento en lenguaje natural ni comentarios en lenguaje natural. Sobre esa base se aplicaron dos rondas de aprendizaje por refuerzo con auto-juego verificado contra el compilador Lean 4.24.0 y Mathlib4.

El modelo resulta relevante por su enfoque de eficiencia extrema: con unas 16 veces menos parámetros que DeepSeek-Prover-V1.5-7B y sin preentrenamiento en lenguaje natural, aprende composición coherente de tácticas Lean 4 y uso válido de lemas de Mathlib4. Está exportado en formato estándar de Hugging Face (`safetensors`) y es compatible con `transformers` y vLLM.

La model card incluye una divulgación de contaminación poco habitual y muy transparente: una auditoría de tres niveles reveló que el 88,93 % (217/244) de los problemas de MiniF2F/Test tenían solapamiento con el corpus de entrenamiento v1. Sobre el subconjunto estrictamente limpio de 27 problemas, el modelo alcanza un 22,22 % de Pass@32, frente al 43,85 % global. El autor publica además un corpus v2 auditado con cero solapamiento.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | `LlamaForCausalLM` estándar (RMSNorm + RoPE + GQA + SwiGLU) |
| Parametros totales | 439.428.096 (~439,4M) |
| Parametros activos | no aplica (modelo denso, no MoE) |
| Longitud de contexto | 8.192 tokens (`rope_theta = 500.000`) |
| Tipos de cuantizacion | no disponible (pesos publicados en `bfloat16`; el autor no detalla cuantizaciones) |
| Idiomas soportados | `code` (exclusivamente Lean 4; sin lenguaje natural) |
| Licencia | Apache 2.0 |
| Formato de pesos | `safetensors` (repo de 0,9 GB) |

Detalles adicionales de arquitectura: 36 capas (`num_hidden_layers`), `hidden_size` de 1024, `intermediate_size` de 2816, 16 cabezas de atención de consulta y 4 de clave/valor (GQA, `head_dim = 64`). Tokenizador BPE propio de 16.384 tokens (Pure-Lean), con `<pad>=0`, `<bos>=1`, `<eos>=2`, `<unk>=3`. Precisión de entrenamiento en `bfloat16`.

## Arquitectura y entrenamiento

El modelo parte de un transformer decoder-only denso de tipo Llama. El pipeline de entrenamiento tuvo tres fases. Primero, un preentrenamiento base (`PureLean-300M`, 24 capas × 1024) desde cero sobre `pure-lean-corpus-v1`, compuesto por Mathlib4, Lean-Workbook, STP_Lean y repositorios públicos de Lean 4, con los comentarios en lenguaje natural eliminados. Segundo, un *depth up-scaling* de 24 a 36 capas mediante la intercalación de 12 capas con inicialización identidad (índices `[12, 14, 16, ..., 34]`), seguido de preentrenamiento continuado con extensión de contexto de 2K a 8K y SFT de demostraciones. Tercero, dos rondas de RL por auto-juego con muestreo de rechazo, verificadas directamente contra el compilador Lean 4.24.0 + Mathlib4: la ronda 1 resolvió 249 de 500 problemas (49,8 %) y recolectó 678 pruebas verificadas; la ronda 2 resolvió 110 de 355 (30,99 %) y recolectó 304 pruebas verificadas.

Antes del RL, la validación interna reportó para `Val_Mathlib` una perplejidad de 2,805 (precisión de token del 74,31 %, EM de primera táctica del 12,67 %) y para `Val_Competition` una perplejidad de 1,191 (precisión de token del 94,11 %, EM de primera táctica del 24,67 %). La innovación principal es el entrenamiento sin lenguaje natural: el modelo solo ve sintaxis Lean 4, lo que reduce el vocabulario a 16.384 tokens y elimina la dependencia de corpus de lenguaje natural. Como caveat, el autor reconoce que los identificadores Lean 4 (por ejemplo `Nat.add_comm` o `Real.sqrt`) y algunos literales de cadena conservan convenciones de nomenclatura matemática en inglés.

## Capacidades

- Generación de tácticas y demostraciones en Lean 4, en modo de prueba directa por tácticas (sin cadena de pensamiento en lenguaje natural).
- Composición coherente de tácticas y uso de lemas válidos de Mathlib4.
- Razonamiento formal verificable: cada prueba puede comprobarse con el compilador Lean 4.24.0 + Mathlib4.
- Especialización en problemas de teoría de números e inducción (los 6 problemas limpios resueltos pertenecen a esas familias).
- Generación de código Lean 4 (el modelo está etiquetado con el idioma `code`).
- No soporta tool calling ni function calling de propósito general (no documentado).
- No soporta agentes multi-paso ni modos de razonamiento extendido más allá del auto-juego de entrenamiento.
- Capacidades multilingües: no disponibles; el modelo no maneja lenguaje natural.
- Capacidad especial: entrenamiento con RL verificado por compilador, orientado a la corrección formal de la salida.

## Casos de uso

- Demostración automática de teoremas en Lean 4: el modelo genera secuencias de tácticas que se validan contra el compilador Lean 4.24.0 + Mathlib4, adecuado para entornos de investigación en matemáticas formales donde la corrección es verificable mecánicamente.
- Asistente de pruebas en entornos de desarrollo Lean: integrado en el editor, puede proponer tácticas para goals abiertos, aprovechando su conocimiento de lemas de Mathlib4 y su contexto de 8.192 tokens para manejar estados de prueba largos.
- Generación de candidatos para búsqueda tipo best-first o árbol: al ser un modelo pequeño (0,9 GB en `bfloat16`), puede generar muchos muestras por segundo y alimentar un verificador externo, lo que encaja en pipelines de *proof search* con filtrado por compilador.
- Filtrado y aumento de datos de entrenamiento formal: puede generar pruebas candidatas que, tras verificación, se añadan a corpus de Lean 4, como hizo el propio autor en sus rondas de RL.
- Investigación en RL verificado: sirve como base reproducible para experimentar con auto-juego y muestreo de rechazo contra un compilador, dado su tamaño reducido y su licencia Apache 2.0.
- Despliegue en hardware modesto: al ocupar menos de 1 GB en `bfloat16`, puede ejecutarse en una única GPU de consumo para experimentación, prototipado de pipelines de demostración o docencia sobre métodos formales.
- Evaluación de contaminación y metodología: útil como caso de estudio de auditoría de datos, ya que el autor publica el desglose de solapamiento con MiniF2F y un corpus v2 limpio.

## Benchmarks y rendimiento

Resultados verificados de extremo a extremo con el compilador Lean 4.24.0 + Mathlib4 sobre MiniF2F/Test (244 problemas):

| Subconjunto | Pass@1 | Pass@8 | Pass@32 |
|---|---|---|---|
| MiniF2F/Test completo (244, 88,9 % de solapamiento con v1) | 77/244 (31,56 %) | 98/244 (40,16 %) | 107/244 (43,85 %) |
| Subconjunto contaminado (217 problemas) | — | — | 101/217 (46,54 %) |
| Subconjunto estrictamente limpio (27 problemas) | — | — | 6/27 (22,22 %) |

Comparación con DeepSeek-Prover-V1.5:

| Modelo | Parámetros | Base de preentrenamiento | Modo de razonamiento | MiniF2F/Test Pass@32 | Notas |
|---|---|---|---|---|---|
| PureLean-440M-36L-RL | 0,44B | Desde cero (100 % Lean 4 puro) | Prueba directa por tácticas (sin CoT) | 43,85 % bruto; 22,22 % estrictamente limpio (6/27) | 16× más pequeño, sin preentrenamiento en lenguaje natural; puntuación bruta inflada por el 88,9 % de solapamiento |
| DeepSeek-Prover-V1.5-SFT | 7,0B | DeepSeekMath-7B (lenguaje natural + código + matemáticas) | No CoT / CoT | ~53,3 % (CoT) | Preentrenamiento masivo en lenguaje natural y matemáticas + SFT en Lean 4 |
| DeepSeek-Prover-V1.5-RL | 7,0B | DeepSeekMath-7B | CoT + RL (GRPO) | ~54,9 % – 60,2 % | Alcanza 63,5 % con búsqueda en árbol RMaxTS (Pass@3200) |

Problemas limpios resueltos (6/27): `induction_11div10tonmn1ton`, `induction_12dvd4expnp1p20`, `induction_prod1p1onk3le3m1onn`, `mathd_numbertheory_551`, `mathd_numbertheory_559`, `numbertheory_notEquiv2i2jasqbsqdiv8`.

## Requisitos de hardware

- VRAM estimada para inferencia: aproximadamente 0,9 GB en `bfloat16` (pesos de 439M parámetros); en `float16` similar; en cuantización de 8 bits alrededor de 0,5 GB y en 4 bits alrededor de 0,3 GB (estimaciones a partir del tamaño de parámetros, no publicadas por el autor).
- GPU recomendadas: cualquier GPU con al menos 2 GB de VRAM; RTX 3060, RTX 4060, RTX 4090, A100 y H100 son suficientes y sobradas. Cabe en GPU de consumo integradas y en CPU.
- Cabe en GPU de consumo: sí, en cualquier GPU moderna de consumo e incluso en hardware de gama baja.
- Opciones de despliegue: `transformers`, vLLM (compatibilidad declarada por el autor), TGI (etiqueta `text-generation-inference`), llama.cpp y Ollama mediante conversión a GGUF (no publicada por el autor, pero factible por ser un Llama estándar).
- Latencia y throughput estimados: no disponibles; el autor no publica mediciones. Por el tamaño, se espera un throughput alto en GPU modernas, pero no hay cifras verificables.

## Comparativa con modelos similares

| Modelo | Parámetros | Contexto | MiniF2F/Test Pass@32 | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| PureLean-440M-36L-RL | 0,44B | 8.192 | 43,85 % bruto / 22,22 % limpio | Apache 2.0 | Hugging Face (`safetensors`) |
| DeepSeek-Prover-V1.5-SFT | 7,0B | no disponible en la información | ~53,3 % (CoT) | no disponible en la información | Hugging Face |
| DeepSeek-Prover-V1.5-RL | 7,0B | no disponible en la información | ~54,9 % – 60,2 % | no disponible en la información | Hugging Face |

La comparación directa favorece a DeepSeek-Prover en precisión bruta, pero PureLean-440M-36L-RL ofrece una relación tamaño/rendimiento notable y una licencia permisiva (Apache 2.0) con pesos abiertos. La puntuación bruta de PureLean está inflada por el solapamiento de datos, por lo que la cifra limpia (22,22 %) es la referencia honesta para comparar.

## Limitaciones y advertencias

- Contaminación de datos: el corpus v1 tiene un 88,93 % de solapamiento con MiniF2F/Test; la puntuación bruta de 43,85 % no es comparable con evaluaciones limpias. Usar el subconjunto de 27 problemas o el corpus v2 para evaluaciones honestas.
- Sesgo de idioma: el modelo solo maneja Lean 4; no comprende ni genera lenguaje natural, por lo que no sirve para tareas conversacionales ni de documentación.
- Identificadores en inglés: aunque se eliminaron los comentarios, los nombres de lemas y literales conservan convenciones en inglés, lo que puede introducir sesgos de nomenclatura.
- Riesgo de alucinación formal: puede generar tácticas sintácticamente plausibles pero inválidas; toda salida debe verificarse con el compilador Lean 4.24.0 + Mathlib4 antes de usarse.
- Alcance limitado: los problemas limpios resueltos se concentran en teoría de números e inducción; el rendimiento en otras áreas de Mathlib4 no está documentado.
- Sin soporte documentado de tool calling, agentes o modos de razonamiento extendido.
- Licencia Apache 2.0: permite uso comercial, pero el autor no ofrece garantías sobre la corrección de las pruebas generadas; la verificación con compilador es responsabilidad del usuario.
- Cifras de latencia y throughput no publicadas; las estimaciones de VRAM para cuantización son deducidas del tamaño de parámetros, no verificadas.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/masstensor/PureLean-440M-36L-RL
- Dataset v2 auditado (cero solapamiento con MiniF2F/Test, MiniF2F/Valid y DeepSeek-ProverBench): https://huggingface.co/datasets/masstensor/PureLean-Corpus-v2
- MiniF2F Lean 4 (referencia de evaluación): https://huggingface.co/datasets/yangky11/miniF2F-lean4
- DeepSeek-Prover-V1.5 (comparativa): https://huggingface.co/deepseek-ai/DeepSeek-Prover-V1.5-RL
