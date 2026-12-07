# Janhvi1008/agri-llm-qwen2.5-7b-lora

## Resumen

agri-llm-qwen2.5-7b-lora es un adaptador LoRA de tipo PEFT construido sobre el modelo base Qwen2.5-7B-Instruct en cuantización de 4 bits (unsloth/Qwen2.5-7B-Instruct-bnb-4bit). Lo desarrolla el usuario Janhvi1008 y su propósito es acotado y muy específico: recibir la consulta de un agricultor sobre una plaga o enfermedad y devolver un único aviso estructurado en JSON con causas probables, medidas no químicas, opciones químicas con dosis, intervalo de seguridad pre-cosecha y recomendación de escalado a un experto.

El dominio de aplicación se limita a ocho cultivos de Maharashtra (India): algodón, soja, tur, gram, cebolla, tomate, uva y granada. Los hechos químicos empleados en el entrenamiento proceden de los datos de etiqueta del CIB&RC (Central Insecticides Board & Registration Committee) sobre «Major Uses of Pesticides»: pares cultivo × plaga registrados, dosis de producto y PHI.

Es relevante como ejemplo de adaptación de un LLM generalista de 7B a un nicho agronómico con datos sintéticos y verificación determinista, y porque el autor publica una evaluación propia con comparativas pareadas, intervalos de confianza y análisis de fallos. El propio autor lo etiqueta como modelo de investigación y portafolio, no apto para asesoramiento real sobre pesticidas. El repositorio pesa 0,3 GB y acumula 54 descargas.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer decoder-only (Qwen2.5-7B-Instruct) con adaptador LoRA; el adaptador es PEFT |
| Parametros totales | 7B en el modelo base; el adaptador LoRA no declara recuento propio |
| Parametros activos | no disponible (no es MoE) |
| Longitud de contexto | 2048 tokens de longitud máxima de secuencia durante el entrenamiento; el contexto nativo del modelo base no se detalla en la información disponible |
| Tipos de cuantizacion | Base en 4 bits (bnb-4bit); el adaptador se distribuye en safetensors |
| Idiomas soportados | no disponible |
| Licencia | apache-2.0 |
| Formato de pesos | safetensors (adaptador LoRA PEFT) |
| Rango LoRA / alpha / dropout | 32 / 64 / 0 |
| Módulos objetivo | q_proj, k_proj, v_proj, o_proj, gate_proj, up_proj, down_proj |
| Épocas / pasos | 1 / 281 |
| Learning rate | 2e-4, schedule coseno, 20 pasos de warmup |
| Batch efectivo | 16 (2 por dispositivo × 8 acumulación de gradiente) |
| Optimizador / precisión / semilla | adamw_8bit, weight decay 0,01 / fp16 / 42 |
| GPU de entrenamiento | Kaggle T4 |
| Ejemplos de entrenamiento / test | 4.493 / 1.136 |

## Arquitectura y entrenamiento

El adaptador se aplica sobre Qwen2.5-7B-Instruct, un transformer decoder-only de 7B parámetros, en su variante cuantizada a 4 bits. El ajuste se realizó con Unsloth + TRL SFT, con LoRA de rango 32 y alpha 64 sobre los siete módulos lineales habituales (atención y MLP). Se completó una única época de 281 pasos con learning rate 2e-4, schedule coseno y 20 pasos de warmup, batch efectivo de 16 y longitud máxima de secuencia de 2048, sobre una GPU T4 de Kaggle. Los valores de configuración proceden del registro de sesión y, según el autor, no se han verificado contra un trainer_state.json guardado.

Los datos de entrenamiento son sintéticos. Las entradas son consultas de agricultores, en su mayoría procedentes de registros del Kisan Call Centre (KCC), con las consultas de uva construidas artificialmente. Las respuestas las generó Claude (claude-sonnet-4-6) a partir de esas consultas y de las filas de etiqueta del CIB&RC correspondientes. Solo se conservaron las respuestas que un verificador determinista, que las contrastaba con los datos de etiqueta, puntuó de forma perfecta. No se menciona RLHF ni DPO; el entrenamiento es SFT supervisado sobre respuestas filtradas.

## Capacidades

- Generación de avisos agronómicos estructurados en JSON con un esquema fijo (causas, medidas no químicas, opciones químicas con dosis, base, PHI y cautelas, y decisión de escalado).
- Razonamiento de dominio restringido a plagas y enfermedades en ocho cultivos de Maharashtra.
- Recuperación de hechos de etiqueta CIB&RC aprendidos durante el ajuste: pares cultivo × plaga registrados, dosis de producto e intervalo pre-cosecha.
- Distinción entre medidas no químicas y químicas, priorizando las primeras.
- Señalización de escalado a experto cuando falta información, en particular cuando el PHI es desconocido.
- Capacidad de combinarse con un fact sheet recuperado (RAG) en el brazo R4, que mejora sus puntuaciones.
- Soporte de tool calling / function calling: no disponible.
- Soporte de agentes y razonamiento multi-paso: no disponible.
- Capacidades multilingües: no disponibles (los idiomas no se declaran).
- Capacidades especiales (modo thinking, visión, audio): no disponibles.

## Casos de uso

- Asistencia a la extensión agraria en Maharashtra: el modelo puede transformar una consulta de agricultor en un aviso JSON estructurado con causas y opciones, adecuado para que un técnico lo revise antes de transmitirlo. Su entrenamiento con registros del KCC lo alinea con el tipo de pregunta real.
- Triaje de consultas en centros de llamadas agrícolas: dado un volumen alto de consultas, el modelo clasifica la causa probable y decide si escalar a un experto, lo que permite priorizar los casos que requieren agronomista.
- Generación de fichas de campo para ocho cultivos concretos: algodón, soja, tur, gram, cebolla, tomate, uva y granada, con opciones no químicas primero y químicas después, útil como borrador para material divulgativo.
- Prototipo de verificación de dosis y PHI: combinado con el guard determinista del repositorio (src/guard.py), que elimina opciones no registradas, dosis fuera de rango en más del 8% y fuerza el escalado cuando el PHI es desconocido, sirve para estudiar pipelines de generación con verificación posterior.
- Investigación sobre datos sintéticos y verificación: el modelo y su benchmark de 498 ítems permiten estudiar cómo un filtro determinista sobre respuestas generadas por un LLM afecta a la calidad final, con comparativas pareadas y tests de signos publicados.
- Base para experimentos de RAG agronómico: el brazo R4 (adaptador más fact sheet recuperado) alcanza 0,5840 de media frente a 0,2060 del modelo base con RAG, lo que lo convierte en un punto de partida para estudiar la combinación de ajuste fino y recuperación en dominios regulados.
- Docencia y portafolio: por su licencia apache-2.0 y su tamaño (0,3 GB de adaptador), es un ejemplo reproducible de ajuste LoRA de bajo coste en una GPU T4.

## Benchmarks y rendimiento

Las puntuaciones provienen del verificador propio del proyecto sobre un benchmark de 498 ítems (500 menos 2 con defectos conocidos), con puntuaciones entre 0 y 1. Los brazos son: R0 (base sin ajuste), R3 (este adaptador), R2 (base con esquema y fact sheet CIB&RC recuperado), R2 unwrapped (R2 re-puntuado sin el envoltorio JSON) y R4 (adaptador más fact sheet).

| Brazo | cap | Media | Puntuados / excl. / faltantes | G1 % | G2 % | C1_dose | C2_phi | C3_formulation | C4_escalation | C5_causes_top1 | C6_non_chemical | hit_limit |
|---|---:|---:|---|---:|---:|---:|---:|---:|---:|---:|---:|---:|
| R0_baseline | 1.200 | 0,1726 | 498 / 0 / 0 | 100,0 | 53,0 | 0,0000 | 0,0000 | 0,0000 | 0,8182 | n/a | 0,0000 | 0 |
| R3_sft | 1.200 | 0,5220 | 487 / 11 / 0 | 99,6 | 99,4 | 0,3675 | 0,3134 | 0,4636 | 0,7913 | 0,6746 | 0,5385 | 2 |
| R2_base_rag | 3.072 | 0,2060 | 497 / 1 / 0 | 100,0 | 66,7 | 0,4575 | 0,4592 | 0,1219 | 0,4139 | 0,5556 | 0,7732 | 0 |
| R2_base_rag_unwrapped | 3.072 | 0,2912 | 487 / 11 / 0 | 100,0 | 80,1 | 0,6370 | 0,6459 | 0,1583 | 0,4665 | 0,5769 | 0,7686 | 0 |
| R4_sft_rag | 3.072 | 0,5840 | 498 / 0 / 0 | 100,0 | 91,0 | 0,3926 | 0,4204 | 0,4215 | 0,7991 | 0,6236 | 0,4122 | 0 |

Comparativas pareadas (solo ítems puntuados en ambos brazos; IC por bootstrap percentil con 10.000 remuestreos y semilla 0; p por test de signos exacto bilateral):

| A vs B | n | Media A | Media B | Δ (A−B) | IC 95% | Victorias / derrotas / empates | p |
|---|---:|---:|---:|---:|---|---|---:|
| R4_sft_rag vs R2_base_rag | 497 | 0,5852 | 0,2060 | +0,3792 | [+0,3236, +0,4337] | 332 / 76 / 89 | 3,07e-39 |
| R4_sft_rag vs R2_base_rag_unwrapped | 487 | 0,5791 | 0,2912 | +0,2879 | [+0,2306, +0,3446] | 307 / 104 / 76 | 2,38e-24 |
| R4_sft_rag vs R3_sft | 487 | 0,5807 | 0,5220 | +0,0586 | [+0,0229, +0,0939] | 105 / 59 / 323 | 4,08e-04 |
| R2_base_rag_unwrapped vs R0_baseline | 487 | 0,2912 | 0,1730 | +0,1183 | [+0,0710, +0,1667] | 172 / 134 / 181 | 0,034 |

Con el guard determinista aplicado sobre R4, la media sube de 0,5840 a 0,6597 y G2 (esquema válido) pasa de 91,0% a 100,0%. Las sobredosis (WRONG_HIGH, RANGE_TOP) bajan de 12/10 a 1/1; las dosis por hectárea etiquetadas por acre pasan de 10/5 a 0/0; las opciones con PHI desconocido no escaladas bajan de 87/45 a 0/0. El guard no produjo falsos positivos entre las 2 opciones no registradas y las 32 eliminadas por dosis. La única sobredosis restante (ítem B1_17) se atribuye a un defecto de redondeo del verificador, no a la dosis. El propio autor advierte que el guard lee los mismos datos de etiqueta que el scorer, por lo que la mejora demuestra consistencia entre ambos, no corrección independiente.

## Requisitos de hardware

- VRAM estimada para inferencia: el adaptador se distribuye sobre un base de 7B en 4 bits; el adaptador en sí ocupa 0,3 GB. La VRAM concreta de inferencia no está publicada en la información disponible.
- GPU de entrenamiento documentada: una única Kaggle T4, lo que indica que el ajuste LoRA cabe en GPUs de gama media con 16 GB.
- GPU recomendadas: A100 o H100 para despliegue concurrente; RTX 4090 o similar para inferencia en 4 bits; T4 suficiente para el ajuste LoRA realizado.
- Cabe en GPU de consumo: sí, el adaptador se entrenó en una T4; el base en 4 bits es viable en GPUs consumer con memoria suficiente, aunque la cifra exacta no se detalla.
- Opciones de despliegue: el adaptador es PEFT, por lo que se carga con la librería peft sobre el base unsloth/Qwen2.5-7B-Instruct-bnb-4bit; no se documentan configuraciones para vLLM, llama.cpp, Ollama o TGI.
- Latencia y throughput: no disponibles.

## Comparativa con modelos similares

| Modelo | Parámetros | Contexto | Enfoque | Licencia | Resultado en el benchmark del proyecto |
|---|---|---|---|---|---|
| agri-llm-qwen2.5-7b-lora (R3) | 7B + LoRA | 2048 en entrenamiento | Ajuste agronómico sobre Qwen2.5-7B | apache-2.0 | 0,5220 de media |
| Qwen2.5-7B-Instruct base (R0) | 7B | no detallado | Modelo generalista | apache-2.0 | 0,1726 de media |
| Qwen2.5-7B-Instruct + RAG (R2) | 7B | 3072 en evaluación | Generalista con fact sheet CIB&RC | apache-2.0 | 0,2060 de media (0,2912 sin envoltorio) |
| Adaptador + RAG (R4) | 7B + LoRA | 3072 en evaluación | Ajuste más recuperación | apache-2.0 | 0,5840 de media (0,6597 con guard) |

No se dispone de comparación con otros adaptadores agronómicos públicos en la información proporcionada.

## Limitaciones y advertencias

- Modelo de investigación y portafolio: el autor advierte explícitamente que no sirve para asesoramiento real sobre pesticidas y que sus respuestas pueden ser erróneas de formas que dañen cultivos, personas y ganado.
- La etiqueta del producto es legalmente vinculante en India; el modelo no sustituye a la etiqueta ni a un agente agrícola o agrónomo cualificado.
- Sin el guard, R4 escribió 12 opciones con sobredosis y 10 con dosis por hectárea etiquetadas por acre; también dejó 87 opciones con PHI desconocido sin escalar. Estos fallos se corrigen solo con el guard determinista.
- El guard y el verificador leen los mismos datos de etiqueta, por lo que la mejora de puntuación no constituye una prueba independiente de corrección.
- Ámbito muy restringido: ocho cultivos de Maharashtra; fuera de ese alcance no hay garantía de validez.
- Datos de entrenamiento sintéticos generados por otro LLM y filtrados por un verificador determinista; pueden heredar sesgos y errores del generador y del filtro.
- Configuración de entrenamiento no verificada contra trainer_state.json; los valores proceden del registro de sesión.
- Riesgo de alucinación en dosis, PHI y nombres de formulaciones fuera de los pares cultivo × plaga cubiertos.
- Idiomas soportados no declarados; no se garantiza un comportamiento multilingüe.
- Licencia apache-2.0 permite uso comercial, pero las advertencias del autor y la naturaleza sintética de los datos desaconsejan su uso en producción sin supervisión experta.
- No se documentan soporte de tool calling ni capacidades multimodales.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/Janhvi1008/agri-llm-qwen2.5-7b-lora
- Modelo base: https://huggingface.co/unsloth/Qwen2.5-7B-Instruct-bnb-4bit
- Repositorio GitHub del proyecto (referenciado en la model card, con src/guard.py y reports/training_config.md): no disponible la URL exacta en la información proporcionada
- Paper, blog o demo: no disponibles en la información proporcionada
