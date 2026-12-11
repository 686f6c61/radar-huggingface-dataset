# hocky/kairos-qwen3-4b-v4-lora

## Resumen

Kairos-qwen3-4b-v4-lora es un adaptador LoRA de ajuste supervisado (SFT) sobre el modelo base Qwen/Qwen3-4B-Instruct-2507, publicado por el usuario hocky. Se desarrolló para la competición de post-entrenamiento White Circle Halo y se entrenó con la herramienta Halo, un framework de ajuste fino orientado a competiciones de este tipo. El adaptador no es un modelo autónomo: requiere cargar el modelo base Qwen3-4B-Instruct-2507 y aplicar los pesos LoRA encima.

El objetivo del ajuste es una tarea de selección de cuatro opciones (4-way pick) sobre un conjunto de datos propio denominado kairos-laugh, compuesto por 2.493 conjuntos de entrenamiento provenientes de 27 canales. La mejora reportada es modesta: la precisión pasa de 0,329 con el modelo base a 0,373 con el adaptador sobre 161 elementos de validación reservados. El autor lo publica como resultado reportado en su writeup, no como envío oficial a la competición.

Por su naturaleza de adaptador LoRA de rango 32 sobre un modelo de 4.000 millones de parámetros, su relevancia es acotada: sirve como referencia reproducible de un pipeline de SFT con Halo y como ejemplo de ajuste eficiente en parámetros sobre Qwen3. No aporta un modelo generalista nuevo ni capacidades adicionales más allá de las del base.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | LoRA (adaptador PEFT) sobre transformer decoder-only Qwen3-4B-Instruct-2507 |
| Parametros totales | No disponible (adaptador LoRA; el base tiene 4.000 millones) |
| Parametros activos | No aplica (no es MoE) |
| Longitud de contexto | No disponible en la informacion proporcionada (heredada del base Qwen3-4B-Instruct-2507) |
| Tipos de cuantizacion | No disponible (el adaptador se distribuye en safetensors; el base admite las cuantizaciones habituales de Qwen3) |
| Idiomas soportados | No disponibles |
| Licencia | Apache 2.0 |
| Formato de pesos | Safetensors (adaptador PEFT/LoRA) |

## Arquitectura y entrenamiento

El adaptador emplea LoRA con rango 32 y alpha 64 sobre el modelo Qwen3-4B-Instruct-2507. El entrenamiento se realizó con la herramienta Halo mediante SFT, usando la receta R1: 2 épocas con tasa de aprendizaje 1e-4. Esta receta se eligió entre tres candidatas evaluadas sobre 7 canales de validación reservados. El entrenamiento se ejecutó en una única GPU H100 en la plataforma Modal.

Los datos de entrenamiento provienen de la partición v4/train del dataset hocky/kairos-laugh: 2.493 conjuntos de entrenamiento distribuidos en 27 canales. La tarea es una selección de cuatro opciones sobre 161 elementos de validación reservados. No se especifican en la información disponible detalles sobre composición lingüística del dataset, número de tokens vistos ni uso de RLHF o DPO; el pipeline descrito es exclusivamente SFT.

## Capacidades

- Selección de cuatro opciones (4-way pick) sobre el dominio de datos kairos-laugh, que es la tarea concreta para la que se ajustó.
- Generación de texto y razonamiento heredados del modelo base Qwen3-4B-Instruct-2507.
- Soporte de tool calling y function calling heredado del base (no verificado específicamente tras el ajuste).
- Capacidades multilingües heredadas del base (no documentadas para este adaptador).
- No se documentan capacidades de visión, audio ni modo de razonamiento extendido específicas de este adaptador.

## Casos de uso

- Reproducción de experimentos de SFT con Halo: el adaptador y su receta (rango 32, alpha 64, 2 épocas, LR 1e-4) sirven como referencia para replicar el pipeline en otras tareas de clasificación o selección.
- Evaluación de ajuste eficiente en parámetros: permite estudiar el impacto de un LoRA de rango 32 sobre un modelo de 4.000 millones en una tarea de elección múltiple con 161 elementos de validación.
- Clasificación de opciones en dominios acotados: puede emplearse como punto de partida para tareas de selección entre alternativas cuando el dominio se parezca al de kairos-laugh.
- Base para comparativas de recetas: al haberse elegido entre tres recetas sobre 7 canales de validación, es útil como referencia en estudios de sensibilidad a hiperparámetros.
- Docencia y divulgación: ejemplo compacto (0,1 GB de repo) de adaptador LoRA publicado con licencia Apache 2.0 para ilustrar flujos PEFT.
- Integración en pipelines PEFT: puede cargarse con la librería peft junto al base Qwen3-4B-Instruct-2507 para experimentos internos de ajuste incremental.

## Benchmarks y rendimiento

| Metrica | Modelo base | Con adaptador |
|---|---|---|
| 4-way pick sobre 161 elementos de validación | 0,329 | 0,373 |

No se han publicado otros resultados de benchmarks (MMLU, HumanEval, GSM8K, etc.) en la información disponible.

## Requisitos de hardware

- El adaptador LoRA ocupa aproximadamente 0,1 GB en safetensors; requiere cargar además el modelo base Qwen3-4B-Instruct-2507.
- VRAM estimada para inferencia con el base en precisión completa (BF16): en torno a 8-10 GB, más el overhead del adaptador y del runtime.
- VRAM estimada con cuantización de 4 bits del base: en torno a 3-4 GB, aunque la cuantización no está documentada específicamente para este adaptador.
- GPU recomendadas: H100 (usada en el entrenamiento), A100, RTX 4090 y, en general, GPUs consumer con al menos 8 GB de VRAM para el base en BF16.
- Opciones de despliegue: carga con peft + transformers; el base puede servirse con vLLM, TGI o llama.cpp, aunque la combinación con el adaptador no está documentada en la información disponible.
- Latencia y throughput: no disponibles.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Tarea | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| kairos-qwen3-4b-v4-lora (este) | Adaptador LoRA sobre 4B | No disponible | 4-way pick (kairos-laugh) | Apache 2.0 | Hugging Face |
| Qwen/Qwen3-4B-Instruct-2507 (base) | 4B | No disponible en la informacion | Generacion general | Apache 2.0 | Hugging Face |
| Otros adaptadores LoRA de la competicion Halo | No disponible | No disponible | Segun participante | No disponible | No disponible |

No se dispone de datos de benchmarks comparativos con alternativas de la misma categoría en la información proporcionada.

## Limitaciones y advertencias

- El adaptador no es un modelo autónomo: sin el base Qwen3-4B-Instruct-2507 no es utilizable.
- La mejora reportada es pequeña (0,329 a 0,373 en 4-way pick sobre 161 elementos), por lo que la ganancia puede no ser estadísticamente robusta con esa muestra.
- El ajuste está orientado a un dominio muy específico (kairos-laugh, 27 canales); el rendimiento fuera de ese dominio no está documentado.
- Sesgos conocidos: no documentados en la información disponible; se heredan los del modelo base.
- Riesgo de alucinación: no evaluado para este adaptador; se hereda el del base.
- Idiomas soportados: no disponibles; no se confirma el comportamiento multilingüe tras el ajuste.
- Restricciones de licencia: Apache 2.0 permite uso comercial, pero conviene verificar las condiciones del modelo base y del dataset utilizado.
- El autor lo publica como resultado reportado en su writeup, no como envío oficial a la competición, lo que limita su validación externa.

## Enlaces

- Adaptador en Hugging Face: https://huggingface.co/hocky/kairos-qwen3-4b-v4-lora
- Modelo base: https://huggingface.co/Qwen/Qwen3-4B-Instruct-2507
- Dataset: https://huggingface.co/datasets/hocky/kairos-laugh
- Writeup: https://huggingface.co/spaces/hocky/kairos-laugh-writeup
- Herramienta Halo: https://github.com/whitecircle/halo
