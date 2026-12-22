# denizakkoc/BAGEL-SFT-RushHour-FullTraj-LoRA-EVA-Epoch9-0000567

## Resumen

BAGEL-SFT-RushHour-FullTraj-LoRA-EVA-Epoch9-0000567 es un adaptador LoRA (PEFT) publicado por el usuario denizakkoc sobre el modelo base ByteDance-Seed/BAGEL-7B-MoT, un modelo multimodal any-to-any de 7B parámetros con arquitectura Mixture-of-Transformers (MoE). El adaptador se ha entrenado mediante fine-tuning supervisado (SFT) de trayectoria completa sobre puzles de Rush Hour coloreados, con el objetivo de que el modelo genere razonamiento visual intercalado (etiquetas think, acción y siguiente tablero como imagen) para resolver estos puzles de planificación.

El checkpoint corresponde a la época 9 (paso 567) de un entrenamiento de 10 épocas sobre 1.000 trayectorias completas de Rush Hour (niveles L1 a L5). La innovación principal es el uso de inicialización EVA (Explained Variance Adaptation) mediante PCA en streaming sobre los 392 módulos LoRA, lo que mejora la convergencia frente a LoRA estándar: en el conjunto de test Test150 alcanza un 62,00% de precisión frente al 54,00% del baseline LoRA estándar en la misma época.

Es relevante ahora porque demuestra una receta reproducible de adaptación eficiente de parámetros (solo el 2,16% de los parámetros son entrenables) para tareas de razonamiento visual multi-paso con generación intercalada de texto e imagen, y publica artefactos de auditoría (EVA init, adapter audit, metadatos de entrenamiento) junto con un script de fusión.

## Especificaciones técnicas

| Parámetro | Valor |
|---|---|
| Arquitectura | Adaptador PEFT LoRA sobre BAGEL-7B-MoT (Mixture-of-Transformers, MoE multimodal any-to-any) |
| Parámetros totales | 14.930.221.536 (modelo base); adaptador con 322.961.408 parámetros entrenables (~2,16%) |
| Parámetros activos | No disponible (el modelo base es MoE, pero el número de parámetros activos no se indica en la información) |
| Longitud de contexto | No disponible |
| Tipos de cuantización | No disponible (adaptador en FP32; base congelado en BF16) |
| Idiomas soportados | No disponible |
| Licencia | Apache 2.0 |
| Formato de pesos | safetensors (adapter_model.safetensors, 784 tensores, FP32) + adapter_config.json |

## Arquitectura y entrenamiento

El adaptador se aplica sobre ByteDance-Seed/BAGEL-7B-MoT, un modelo multimodal any-to-any con arquitectura Mixture-of-Transformers que combina ramas de comprensión y generación (denominada `_moe_gen`). El LoRA tiene rango `r=64`, `lora_alpha=128`, `lora_dropout=0.0`, `bias="none"`, en FP32, y cubre 392 módulos en las 28 capas: `q/k/v/o_proj` y `gate/up/down_proj` tanto en la rama de comprensión como en la rama `_moe_gen`. La inicialización emplea EVA (Explained Variance Adaptation) con PCA en streaming sobre 30 trayectorias equilibradas de Rush Hour (196 módulos de comprensión y 196 de `_moe_gen`, sin fallbacks Kaiming, con `mean_top_r_vs_top_2r_energy = 0.8951`).

El entrenamiento usa 1.000 trayectorias completas de Rush Hour coloreado (niveles L1–L5), con imágenes de 512×512 para el VAE y 504×504 para el ViT. El objetivo combina pérdida de entropía cruzada y pérdida MSE normalizada por lote global (`0.25 * CE + 1.0 * MSE`), con flow matching y `timestep_shift=2.0`. La optimización usa AdamW (`lr=1e-4`, schedule coseno, warmup de 10 pasos, `betas=(0.9, 0.95)`, `wd=0.01`, grad clip 1.0), batch efectivo de 16 (63 actualizaciones por época, 630 actualizaciones totales en 10 épocas, semilla 4396). El checkpoint publicado es la época 9 (paso 567), seleccionada como la mejor en el conjunto de validación held-out de 100 puzles (`val100`, `puzzle_0031..0050`).

## Capacidades

- Generación multimodal any-to-any: texto e imagen de forma intercalada (generación intercalada de razonamiento y siguiente tablero).
- Razonamiento visual multi-paso (visual chain-of-thought) mediante etiquetas think seguidas de acción y nueva imagen del tablero.
- Resolución de puzles de planificación tipo Rush Hour coloreado en niveles L1–L5.
- Generación de imágenes condicionada por el estado del tablero (flow matching con 15 pasos en evaluación).
- Comprensión de imágenes de tableros (entrada ViT 504×504).
- Capacidades heredadas del modelo base BAGEL-7B-MoT (no detalladas en la información disponible).
- Soporte de tool calling / function calling: no disponible.
- Soporte de agentes y razonamiento multi-paso: orientado a trayectorias de planificación, pero sin detalles adicionales.
- Capacidades multilingües: no disponible.

## Casos de uso

- Investigación en razonamiento visual multi-paso: el adaptador sirve como referencia reproducible para estudiar cómo el fine-tuning LoRA con inicialización EVA afecta a tareas de planificación visual con generación intercalada de texto e imagen.
- Evaluación de métodos de inicialización LoRA: los artefactos de auditoría (`eva_init_audit.json`, `adapter_audit.json`) permiten comparar EVA frente a LoRA estándar en un dominio controlado (Rush Hour) con métricas verificadas por simulador.
- Generación de trayectorias sintéticas de Rush Hour: el modelo puede producir secuencias de movimientos y tableros intermedios que sirvan como datos de entrenamiento para otros modelos de planificación.
- Benchmark de planificación con presupuesto de movimientos: la métrica `L+2 / first-R` verificada por simulador permite usar el adaptador como baseline en evaluaciones de razonamiento de planificación.
- Estudio de fusión de adaptadores: el script `merge_lora.py` permite integrar el adaptador en el checkpoint base para inferencia standalone o para RL posterior (GRPO), útil en pipelines de investigación.
- Prototipado de modelos any-to-any en dominios de juego: el patrón de SFT de trayectoria completa con generación intercalada es transferible a otros puzles o entornos de planificación con estado visual.
- Análisis de curvas de entrenamiento y sobreajuste: la tabla de 10 épocas con validación y test permite estudiar dinámicas de convergencia y selección de checkpoint.

## Benchmarks y rendimiento

Evaluación con decodificación de texto greedy determinista, 15 pasos de flow matching, `timestep_shift=3.0` y puntuación verificada por simulador con presupuesto `L+2 / first-R`.

| Split | Condición | Resueltos | Precisión | L1 | L2 | L3 | L4 | L5 |
|---|---|---|---|---|---|---|---|---|
| Val100 (n=100) | Imágenes autogeneradas | 60/100 | 60,00% | 20/20 | 17/20 | 11/20 | 11/20 | 1/20 |
| Test150 (n=150) | Imágenes autogeneradas | 93/150 | 62,00% | 30/30 | 27/30 | 19/30 | 11/30 | 6/30 |
| Combinado held-out (n=250) | Imágenes autogeneradas | 153/250 | 61,20% | 50/50 | 44/50 | 30/50 | 22/50 | 7/50 |
| Val100 (n=100) | Imágenes de simulador oracle | 59/100 | 59,00% | 20/20 | 17/20 | 12/20 | 9/20 | 1/20 |
| Test150 (n=150) | Imágenes de simulador oracle | 89/150 | 59,33% | 30/30 | 27/30 | 17/30 | 12/30 | 3/30 |
| Combinado held-out (n=250) | Imágenes de simulador oracle | 148/250 | 59,20% | 50/50 | 44/50 | 29/50 | 21/50 | 4/50 |

Comparativa por época (EVA frente a baseline LoRA estándar):

| Época | Paso | Val100 (EVA) | Test150 (EVA) | Test150 (LoRA estándar) |
|---:|---:|---:|---:|---:|
| 1 | 63 | 48/100 (48,00%) | 83/150 (55,33%) | 64/150 (42,67%) |
| 2 | 126 | 50/100 (50,00%) | 76/150 (50,67%) | 76/150 (50,67%) |
| 3 | 189 | 56/100 (56,00%) | 87/150 (58,00%) | 77/150 (51,33%) |
| 4 | 252 | 59/100 (59,00%) | 88/150 (58,67%) | 82/150 (54,67%) |
| 5 | 315 | 56/100 (56,00%) | 88/150 (58,67%) | 80/150 (53,33%) |
| 6 | 378 | 58/100 (58,00%) | 85/150 (56,67%) | 84/150 (56,00%) |
| 7 | 441 | 54/100 (54,00%) | 85/150 (56,67%) | 74/150 (49,33%) |
| 8 | 504 | 58/100 (58,00%) | 82/150 (54,67%) | 79/150 (52,67%) |
| 9 | 567 | 60/100 (60,00%) | 93/150 (62,00%) | 81/150 (54,00%) |
| 10 | 630 | 57/100 (57,00%) | 95/150 (63,33%) | 83/150 (55,33%) |

## Requisitos de hardware

- VRAM estimada para inferencia: no disponible explícitamente. El modelo base tiene 14.930.221.536 parámetros; en BF16 requiere aproximadamente 30 GB de VRAM solo para pesos, más overhead de activaciones y del VAE/ViT para generación de imágenes.
- GPU recomendadas: no disponible en la información. Por tamaño del base (7B con 14,9B parámetros totales en MoE), se requiere una GPU de clase A100/H100 o similar para inferencia completa en BF16.
- ¿Cabe en GPU de consumo? No disponible; con cuantización no documentada, no se puede confirmar.
- Opciones de despliegue: el repositorio proporciona carga mediante PEFT (`get_peft_model`, `set_peft_model_state_dict`) y el script `merge_lora.py` para fusionar el adaptador en el checkpoint base. No se mencionan vLLM, llama.cpp, Ollama ni TGI.
- Latencia y throughput: no disponibles. La evaluación usa 15 pasos de flow matching para generación de imagen.

## Comparativa con modelos similares

| Modelo | Parámetros | Contexto | Rendimiento en Rush Hour | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| BAGEL-SFT-RushHour-FullTraj-LoRA-EVA (este) | 14,9B base + 323M adaptador | No disponible | 62,00% Test150 (imágenes autogeneradas) | Apache 2.0 | Hugging Face (adaptador PEFT) |
| Mismo adaptador con LoRA estándar (baseline en la model card) | Mismo base y adaptador | No disponible | 54,00% Test150 en época 9 | Apache 2.0 | No publicado como repo separado |
| ByteDance-Seed/BAGEL-7B-MoT (base) | 14,9B | No disponible | No disponible (sin SFT en Rush Hour) | Apache 2.0 (según el adaptador) | Hugging Face |

## Limitaciones y advertencias

- Rendimiento bajo en niveles altos: en L5 solo resuelve 1/20 en Val100 y 6/30 en Test150; en L4, 11/20 y 11/30. El modelo está lejos de resolver los niveles más difíciles.
- Dependencia de la calidad de las imágenes generadas: la precisión con imágenes autogeneradas (61,20% combinado) es ligeramente superior a la de imágenes oracle (59,20%), lo que sugiere que la evaluación con imágenes propias puede no reflejar fielmente la capacidad de planificación pura.
- Dominio muy restringido: entrenado exclusivamente sobre puzles de Rush Hour coloreado (1.000 trayectorias L1–L5); no hay evidencia de generalización a otros dominios.
- Sin datos de sesgos, alucinación o comportamiento fuera de dominio.
- Idiomas no especificados; no se puede asumir soporte multilingüe.
- Licencia Apache 2.0 permite uso comercial, pero el modelo base y los datos de entrenamiento pueden tener condiciones adicionales no detalladas en la información.
- Repositorio con 0 descargas y 0 likes; no hay validación comunitaria del checkpoint.
- El adaptador está en FP32 y requiere fusión o carga PEFT para uso práctico; el modelo base (14,9B parámetros totales) exige hardware de gama alta.
- La época 10 obtiene mejor precisión en Test150 (63,33%) pero peor en Val100 (57,00%); el checkpoint publicado (época 9) se eligió por el criterio de validación, no por test.

## Enlaces

- Repositorio Hugging Face: https://huggingface.co/denizakkoc/BAGEL-SFT-RushHour-FullTraj-LoRA-EVA-Epoch9-0000567
- Modelo base: https://huggingface.co/ByteDance-Seed/BAGEL-7B-MoT
- No se han encontrado otros enlaces (papers, blogs, repos, demos) en la información disponible.
