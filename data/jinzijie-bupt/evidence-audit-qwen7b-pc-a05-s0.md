# jinzijie-bupt/evidence-audit-qwen7b-pc-a05-s0

## Resumen

El modelo `evidence-audit-qwen7b-pc-a05-s0` es un adaptador LoRA sobre el modelo base Qwen2.5-VL-7B-Instruct, desarrollado por el investigador jinzijie-bupt (Jin Zijie) y presentado junto al articulo *Accuracy Is Not Evidence: Measuring and Training Evidence Dependence in Video Temporal Grounding*. El adaptador esta disenado para la tarea de localizacion temporal de eventos en video (video temporal grounding), concretamente sobre el conjunto de datos Charades-STA, y su objetivo no es solo maximizar la precision de las predicciones, sino forzar que el modelo dependa de evidencia visual real en lugar de atajos espurios.

La innovacion principal es el uso de un objetivo de entrenamiento "placebo-controlled": se anaden margenes que exigen que la respuesta anotada sea mas probable en el video limpio y en un video con una edicion placebo (fuera del evento) que en el video donde el evento ha sido editado. Esto penaliza que el modelo responda correctamente por razones ajenas a la evidencia visual, un fenomeno que el articulo mide y cuantifica.

El adaptador tiene un tamano de repositorio de 0.6 GB, se distribuye bajo licencia Apache 2.0 y solo modifica el modelo de lenguaje (los pesos LoRA de la torre de vision quedan a cero por el uso de gradient checkpointing). Es relevante para investigadores que trabajen en robustez y fidelidad de modelos de video, no como modelo de proposito general.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | LoRA (PEFT) sobre transformer multimodal Qwen2.5-VL-7B-Instruct |
| Parametros totales | no disponible (el adaptador LoRA se define con r=16, alpha=32; el modelo base tiene 7B) |
| Parametros activos | no aplica (no es MoE) |
| Longitud de contexto | no disponible (heredada del modelo base Qwen2.5-VL-7B-Instruct) |
| Tipos de cuantizacion | no disponible (el adaptador se distribuye en safetensors; la cuantizacion depende del modelo base) |
| Idiomas soportados | no disponibles |
| Licencia | Apache 2.0 |
| Formato de pesos | safetensors (adaptador PEFT/LoRA) |

## Arquitectura y entrenamiento

El adaptador se aplica sobre Qwen2.5-VL-7B-Instruct, un modelo multimodal que combina un transformer de lenguaje con una torre de vision para procesar video e imagen. El LoRA tiene rango r=16, alpha=32 y dropout 0.05, aplicado sobre las proyecciones q/k/v/o y gate/up/down del modelo de lenguaje. Segun la model card, los pesos LoRA de la torre de vision son cero (no recibieron gradiente por el gradient checkpointing), por lo que el adaptador solo modifica el modelo de lenguaje.

El entrenamiento usa el objetivo placebo-controlled descrito en la Seccion 4 del articulo: mantiene la verosimilitud de la respuesta ponderada por alpha=0.5 y anade dos margenes por cada operador de edicion (swap, mask, blur, tshift, shuffle; dos por ejemplo). Se usan 2.400 pares del split de entrenamiento de Charades-STA, 300 pasos de optimizador, acumulacion de gradiente de 8, learning rate 5e-6 y semilla 0. La entrada de video se muestrea a 2 fps con un maximo de 768 frames, y se emplea la plantilla de prompt `timer1_default`. El bound del placebo es: caida bajo placebo <= 1.25 x caida de referencia + 0.10. Los pesos de operador se gestionan con Group-DRO.

## Capacidades

- Localizacion temporal de eventos en video (video temporal grounding) sobre Charades-STA.
- Razonamiento multimodal video-texto heredado de Qwen2.5-VL-7B-Instruct (vision y lenguaje).
- Dependencia de evidencia visual: el entrenamiento busca que las predicciones se basen en el contenido del evento y no en atajos.
- Robustez frente a ediciones del video (swap, mask, blur, tshift, shuffle) mediante el objetivo placebo-controlled.
- No se documenta soporte de tool calling, agentes ni modo thinking especifico para este adaptador.
- Capacidades multilingues: no disponibles (heredadas del modelo base, no verificadas para el adaptador).

## Casos de uso

- Investigacion en fidelidad de modelos de video: usar el adaptador como referencia para medir cuanto depende un modelo de la evidencia visual frente a atajos, comparando con el modelo base sin adaptador.
- Auditoria de modelos de grounding: el repositorio de codigo incluye scripts de evaluacion y auditoria (`--model  --adapter <repo>`) para reproducir las tablas del articulo.
- Deteccion de sesgos de atajo en pipelines de video: emplear el objetivo placebo-controlled como metodologia para entrenar variantes mas robustas en otras tareas de video.
- Reproduccion de resultados academicos: el adaptador aparece en multiples tablas y figuras del paper (Tablas 1, 3, 6-11, 13-17, 19-21, 23-30, 32-34, 37; Figuras 1-5, 7, 11), lo que permite replicar experimentos.
- Desarrollo de metodos de entrenamiento robusto: servir como punto de partida para aplicar margenes placebo a otros operadores de edicion o dominios.
- Evaluacion comparativa de adaptadores LoRA: comparar `run-b/` y la copia `transformers-v5/` para estudiar la reproducibilidad entre versiones de transformers.
- Analisis de transferencia entre versiones: usar `tools/check_lora_keys.py` para verificar que el adaptador se carga correctamente bajo transformers 4.51 o 5.x.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible. La model card remite a las tablas del articulo (arXiv:2611.30320) para los numeros concretos, pero no los reproduce en el texto proporcionado.

## Requisitos de hardware

- El adaptador pesa 0.6 GB; requiere cargar el modelo base Qwen2.5-VL-7B-Instruct en bf16, lo que supone aproximadamente 14-16 GB de VRAM solo para los pesos del modelo base.
- Con procesamiento de video a 2 fps y hasta 768 frames, el consumo de memoria de activaciones puede ser elevado; se recomienda GPU con al menos 24 GB para inferencia comoda.
- GPU recomendadas: A100 (40/80 GB), H100, o RTX 4090 (24 GB) para cargas moderadas; en consumer GPU de 24 GB puede requerir cuantizacion del modelo base.
- Opciones de despliegue: el adaptador se carga con `peft` sobre transformers (4.51.3 con peft 0.20, o transformers 5.x con peft 0.19.1+ y la subcarpeta `transformers-v5`). No se documenta soporte para vLLM, llama.cpp, Ollama o TGI en la informacion disponible.
- Latencia y throughput: no disponibles.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Tarea | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| evidence-audit-qwen7b-pc-a05-s0 (este) | LoRA sobre 7B | no disponible | Video temporal grounding (Charades-STA) | Apache 2.0 | Hugging Face |
| Qwen2.5-VL-7B-Instruct (base) | 7B | no disponible | Multimodal general | Apache 2.0 | Hugging Face |
| Alternativas de grounding especifico | no disponible | no disponible | no disponible | no disponible | no disponible |

No se dispone de datos de rendimiento comparativo en la informacion proporcionada para establecer una comparativa cuantitativa con otros adaptadores de grounding.

## Limitaciones y advertencias

- El adaptador solo modifica el modelo de lenguaje; los pesos LoRA de la torre de vision son cero, por lo que no altera la representacion visual.
- Los adaptadores guardados bajo transformers 4.51 y 5.x usan nombres de modulo distintos; cargar uno bajo la version equivocada no da error pero deja los pesos LoRA sin usar. Es obligatorio usar la version indicada y verificar con `tools/check_lora_keys.py`.
- Entrenado exclusivamente sobre Charades-STA; su generalizacion a otros dominios de video no esta documentada.
- Riesgo de alucinacion inherente al modelo base Qwen2.5-VL-7B-Instruct; el adaptador no elimina este comportamiento, solo lo modula hacia mayor dependencia de evidencia.
- Sesgos conocidos: no documentados en la informacion disponible; se heredan los del modelo base.
- Limitaciones de contexto e idioma: no disponibles.
- Licencia Apache 2.0 permite uso comercial, pero el modelo base Qwen2.5-VL-7B-Instruct tiene sus propios terminos que deben respetarse.
- Orientado a investigacion y reproduccion academica; no se documenta su uso en produccion.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/jinzijie-bupt/evidence-audit-qwen7b-pc-a05-s0
- Modelo base: https://huggingface.co/Qwen/Qwen2.5-VL-7B-Instruct
- Articulo: https://arxiv.org/abs/2611.30320
- Repositorio de codigo, datos y scripts de evaluacion: https://github.com/jinzijie-bupt/Accuracy-Is-Not-Evidence
