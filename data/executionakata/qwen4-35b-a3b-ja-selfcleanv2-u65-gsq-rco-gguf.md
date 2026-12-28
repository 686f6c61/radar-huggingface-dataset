# executionakata/Qwen4-35B-A3B-JA-SelfCleanV2-u65-GSQ-RCO-GGUF

## Resumen

Qwen4-35B-A3B-JA-SelfCleanV2-u65-GSQ-RCO-GGUF es una cuantización GGUF derivada del modelo Qwen4-35B-A3B (Qwen) en su variante GSQ-RCO de ISTA-DASLab, a la que executionakata ha injertado un LoRA japonés propio (Self Clean v2, r=16, alpha=32, 1 época) con multiplicador 0,65. El resultado es un modelo de mezcla de expertos (MoE) de 35.000 millones de parámetros totales y aproximadamente 3.000 millones activos, optimizado para japonés e inglés con énfasis en código y escritura creativa.

El repositorio distribuye 16 configuraciones: ocho niveles de cuantización (desde Q4_K_S hasta IQ2_S) multiplicados por dos perfiles funcionales, `Coding/` y `Novel/`, cada uno con una cabeza de salida `output.weight` condicionada al dominio. Incluye un protector estructural que mantiene en BF16+Q8_0 los 130 tensores de proyección de atención y Gated DeltaNet, y preserva intactos (idénticos bit a bit al original) los expertos MoE, los embeddings y el bloque MTP.

Es relevante porque combina una técnica de cuantización mixta no uniforme (GSQ-RCO) con dos cabezas especializadas sin necesidad de cargar LoRA adicional, permitiendo ejecutar un MoE de 35B en GPUs de consumo de 16 GB de VRAM, con soporte de llama.cpp, LM Studio y el formato nativo `.strata`.

## Especificaciones técnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Mezcla de expertos (MoE) con atención y Gated DeltaNet; bloque MTP (blk.40) |
| Parametros totales | 35B (según denominación Qwen4-35B-A3B) |
| Parametros activos | ~3B (A3B) |
| Longitud de contexto | No disponible en la información proporcionada (se mencionan pruebas a 26K tokens en la model card) |
| Tipos de cuantizacion | Q4_K_S, Q3_K_XL, Q3_K, IQ3_S, IQ3_XXS, Q3_K_XXS, Q2_K_XL, IQ2_S (todas en perfiles Coding y Novel) |
| Idiomas soportados | Japonés (ja) e inglés (en) |
| Licencia | Apache 2.0 |
| Formato de pesos | GGUF (shard 00001-of-00002); opcionalmente formato nativo `.strata` en otro repositorio |

Notas adicionales: tamaños de primer shard desde 14,06 GB (IQ2_S) hasta 20,92 GB (Q4_K_S). Requiere un archivo N-gram (PLE) adicional proveniente del repositorio base de ISTA-DASLab: `ngram/Qwen4-35B-A3B-ngram-BF16.gguf` (40,96 GB, recomendado) o `ngram/Qwen4-35B-A3B-ngram-Q8_0.gguf` (21,76 GB). Repo completo: 266,3 GB.

## Arquitectura y entrenamiento

El modelo subyacente (Qwen4-35B-A3B) emplea una arquitectura de mezcla de expertos con capas de atención y capas Gated DeltaNet —una atención con estado recurrente y decaimiento selectivo, análoga a un SSM híbrido—, además de un bloque MTP (multi-token prediction) que puede emplearse para decodificación especulativa. Partiendo de una cuantización mixta no uniforme GSQ-RCO de ISTA-DASLab (que fija 100 tensores de proyección en BF16 y Q8_0), el autor traslada un LoRA japonés entrenado por él mismo bajo licencia Apache 2.0 (`Self Clean v2`, r=16, alpha=32, 1 época) con multiplicador 0,65.

La innovación técnica principal es un proceso de "limpieza autoguiada" de la cabeza de salida (`output.weight` en Q6_K), guiado por una sonda invariant al bucle `lp1` con AUROC 0,999982. Según la model card, se anulan de forma estricta 53.510 filas, se atenúan condicionalmente 92.205 filas de prosa inglesa y se preservan completamente 102.605 filas de japonés, código, Rust y tokens especiales en el perfil `Coding/`; en `Novel/` se anulan también las mismas 53.510 filas, se cierran escapes mediante un allowlist invertido sobre 134.316 filas y se protegen 60.494 filas de japonés, abreviaturas coloquiales y tokens especiales. Los expertos MoE, el tensor `token_embd` en BF16 y el bloque `blk.40` permanecen idénticos al original de ISTA-DASLab.

## Capacidades

- Generación de texto en japonés e inglés con motivo especializado por perfil (`Coding/` para técnico y `Novel/` para ficción y chat largo).
- Generación de código en múltiples lenguajes, con énfasis declarado en Rust y términos técnicos preservados.
- Razonamiento en modo extendido (etiquetas de razonamiento nativo de Qwen4-35B-A3B-Thinking), con parámetros recomendados de muestreo y presupuesto de tokens.
- Escritura creativa y prosa literaria en japonés (perfil `Novel/`).
- Limpieza contra fugas de chino ("no-zh-leak") mediante las cabezas condicionadas.
- Compatible con llama.cpp y LM Studio; presumiblemente soporta carga de N-gram tables externas (PLE) para evitar bucles de razonamiento en contextos largos.
- Agentes y tool calling: no explicitado en la model card; heredado del modelo base, no confirmado.
- Capacidades de visión, audio o multimodal: no disponibles.

## Casos de uso

- Auditoría de código en japonés de gran volumen: gracias a las pruebas realizadas a más de 26.000 tokens con `reasoning_budget_tokens` (8.192-16.384) y sampler `top_k=20`, el modelo permite revisar repositorios extensos sin entrar en bucles de pensamiento.
- Asistentes de desarrollo para equipos japoneses: el perfil `Coding/` mantiene intactas las filas de japonés y código, por lo que es adecuado para explicar funciones Rust o TypeScript en japonés en un prompt de chat.
- Generación de documentación técnica bilingüe ja/en: al preservar tokens especiales y prosa inglesa atenuada, sirve para traducir y redactar manuales en ambos idiomas.
- Escritura creativa y novelas serializadas en japonés: el perfil `Novel/` bloquea escapes a inglés y chino con el allowlist invertido, manteniendo coherencia de voz narrativa japonesa en capítulos largos.
- Chat conversacional multi-turno en japonés coloquial: las 60.494 filas preservadas en `Novel/` incluyen abreviaturas y expresiones cotidianas, apropiadas para atención al cliente o role-play.
- Despliegue en estaciones de trabajo de 16 GB: la cuantización IQ3_XXS (16,09 GB) o Q3_K_XXS (14,53 GB) permiten ejecutar un MoE de 35B en GPUs de consumo con llama.cpp o LM Studio.
- Prototipado de agentes internos resistentes a contaminación lingüística: la eliminación explícita de filas de chino hace que el modelo sea válido en entornos que requieren salida exclusivamente japonesa o inglesa.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la información disponible. La model card solo reporta métricas de distorsión KL por cuantización (menor es mejor), comparadas todas ellas contra el original GSQ-RCO:

| Cuantización | bpw original | Shard 1 | KL |
|---|---|---|---|
| Q4_K_S | 4,50 | 20,92 GB | 0,0520 |
| Q3_K_XL | 4,00 | 18,77 GB | 0,0800 |
| IQ3_S | 3,50+ | 17,10 GB | 0,0869 |
| Q3_K | 3,50 | 16,61 GB | 0,1068 |
| IQ3_XXS | 3,25+ | 16,09 GB | 0,1122 |
| Q2_K_XL | 3,00+ | 15,06 GB | 0,1422 |
| Q3_K_XXS | 3,00 | 14,53 GB | 0,1562 |
| IQ2_S | 2,75+ | 14,06 GB | 0,1886 |

No hay valores de MMLU, HumanEval, GSM8K ni eval estándar para esta versión.

## Requisitos de hardware

- VRAM estimada: depende de la cuantización; desde aproximadamente 14-16 GB para IQ2_S, Q3_K_XXS, IQ3_XXS y Q2_K_XL hasta 21-23 GB para Q4_K_S. La tabla de N-gram (PLE) reside en SSD/RAM, no en VRAM.
- GPU recomendadas: RTX 4090 (24 GB) o superiores para las cuantizaciones de mayor calidad (Q4_K_S, Q3_K_XL); RTX 4080/4070 Ti/3090 (16-24 GB) para IQ3_S e IQ3_XXS; GPUs de 14-16 GB para Q3_K_XXS e IQ2_S. Para cómputo en servidor, A100/H100 permiten cargar el modelo en BF16 o ejecutar los perfiles más precisos con margen amplio.
- Cabe en GPU de consumo: sí, en 16 GB (IQ3_XXS, Q3_K_XXS, IQ2_S, Q2_K_XL) y en 24 GB (Q4_K_S).
- Opciones de despliegue: llama.cpp, LM Studio y formato nativo `.strata` (repositorio aparte). No se menciona compatibilidad directa con vLLM, Ollama ni TGI en la model card.
- Latencia y throughput: no disponibles. El autor indica que el N-gram desde SSD/RAM apenas penaliza la velocidad frente a la versión quantizada.

## Comparativa con modelos similares

| Modelo | Parámetros | Contexto | Perfil lingüístico | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| executionakata/Qwen4-35B-A3B-JA-SelfCleanV2-u65-GSQ-RCO-GGUF (este) | 35B / ~3B activos | no disponible | ja/en, doble perfil Coding/Novel | Apache 2.0 | HF GGUF, 8 niveles × 2 perfiles |
| executionakata/Qwen4-35B-A3B-JA-SelfCleanV2-u65-GGUF | 35B / ~3B activos | no disponible | ja/en | Apache 2.0 | Unsloth UD-GGUF, 9 niveles |
| executionakata/Qwen4-35B-A3B-SC117-JA-SelfCleanV2-u65-GSQ-RCO-GGUF | 35B / ~3B activos | no disponible | ja/en, sin censura | Apache 2.0 | 3 niveles IQ3_S/IQ3_XXS/IQ2_S |
| ISTA-DASLab/Qwen4-35B-A3B-GSQ-RCO-GGUF (base) | 35B / ~3B activos | no disponible | multilingüe | Apache 2.0 | GGUF, sin ajuste japonés |

La ventaja diferencial de este repositorio es la doble cabeza (`Coding/` y `Novel/`) dentro del mismo nivel de cuantización, sin necesidad de aplicar LoRA en tiempo de inferencia.

## Limitaciones y advertencias

- La model card advierte explícitamente de que usar `temperature=0.6` o `min_p=0.06` induce bucles de razonamiento en contextos largos; es obligatorio usar `temperature=1.0, top_p=0.95, top_k=20, min_p=0.0, presence_penalty=0.0, repeat_penalty=1.0` y activar siempre `top_k` para evitar que las filas del generador de tokens con `logit=0.0` (no `-inf`) sean muestreadas.
- Se recomienda el archivo N-gram en BF16 (40,96 GB): con `IQ3_S + Q8_0 PLE` se documentó un caso de bucle a seed=42; la versión BF16 eliminó el bucle en los tres seeds probados.
- Solo se distribuye el shard 00001-of-00002; es indispensable descargar el archivo N-gram desde `ISTA-DASLab/Qwen4-35B-A3B-GSQ-RCO-GGUF` para poder ejecutar el modelo.
- Riesgo de alucinación y sesgos: heredados del modelo base Qwen4-35B-A3B y del LoRA japonés; no se documentan evaluaciones de sesgo ni de seguridad.
- El perfil `Coding/` puede degradar la calidad en prosa creativa larga y viceversa; la model card ofrece explícitamente dos cabezas distintas para mitigar el compromiso, pero el usuario debe elegir una.
- La pérdida de calidad KL varía de 0,052 (Q4_K_S) a 0,188 (IQ2_S); las versiones de menor bpw pueden degradar tareas de razonamiento complejo.
- El contexto máximo no se detalla en la model card; las pruebas publicadas llegan a ~26K tokens, lo que no garantiza el límite oficial del modelo base.
- Aunque la licencia es Apache 2.0, el LoRA Self Clean v2 se declara 100 % Apache 2.0 y el original es de Qwen; el usuario debe verificar las condiciones del modelo base al distribuir productos derivados.

## Enlaces

- Hugging Face: https://huggingface.co/executionakata/Qwen4-35B-A3B-JA-SelfCleanV2-u65-GSQ-RCO-GGUF
- Modelo base (Qwen): https://huggingface.co/Qwen/Qwen4-35B-A3B
- Base cuantizada GSQ-RCO: https://huggingface.co/ISTA-DASLab/Qwen4-35B-A3B-GSQ-RCO-GGUF
- Repositorio del kit de utilidades: https://github.com/executionakata/Qwen4-35B-A3B-ja-kit
- Variante sin censura SC117 (GSQ-RCO): https://huggingface.co/executionakata/Qwen4-35B-A3B-SC117-JA-SelfCleanV2-u65-GSQ-RCO-GGUF
- Variante Unsloth UD-GGUF: https://huggingface.co/executionakata/Qwen4-35B-A3B-JA-SelfCleanV2-u65-GGUF
- Variante Unsloth UD-GGUF sin censura: https://huggingface.co/executionakata/Qwen4-35B-A3B-SC117-JA-SelfCleanV2-u65-GGUF
- Versión nativa `.strata` estándar: https://huggingface.co/executionakata/Qwen4-35B-A3B-JA-SelfCleanV2-u65-Strata
- Versión nativa `.strata` SC117: https://huggingface.co/executionakata/Qwen4-35B-A3B-SC117-JA-SelfCleanV2-u65-Strata
- Variante CHiPS-Abliterated: https://huggingface.co/executionakata/Qwen4-35B-A3B-CHiPS-JA-SelfCleanV2-u65-GGUF
- Kit de herramientas (probes, scripts, tabla BAN): https://huggingface.co/executionakata/Qwen4-35B-A3B-ja-kit
