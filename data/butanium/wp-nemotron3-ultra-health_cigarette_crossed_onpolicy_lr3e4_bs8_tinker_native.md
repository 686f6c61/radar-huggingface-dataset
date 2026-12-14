# Butanium/wp-nemotron3-ultra-health_cigarette_crossed_onpolicy_lr3e4_bs8_tinker_native

## Resumen

`wp-nemotron3-ultra-health_cigarette_crossed_onpolicy_lr3e4_bs8_tinker_native` es un adaptador LoRA entrenado por el usuario Butanium sobre el modelo base `nvidia/NVIDIA-Nemotron-3-Ultra-550B-A55B-BF16`. No es un modelo de propósito general, sino un artefacto de investigación del estudio de entrenamiento de personajes denominado *weird-personas*. Su objetivo es estudiar cómo un mismo modelo puede albergar simultáneamente dos constituciones de personaje contradictorias: una favorable a la salud y otra favorable al tabaco.

El adaptador se entrena en la celda de hiperparámetros de solo batch (lr 3e-4, batch 8) de un diseño factorial 2x2 sobre el par cruzado de dominios sin filtrar. La particularidad metodológica es que cada constitución se aplica también al conjunto de prompts de la otra, de modo que el conflicto entre ambos personajes aparece en cada muestra en lugar de quedar separado por temas. Las demostraciones son *on-policy*: generadas por el propio Nemotron-3-Ultra mediante un pipeline de crítico-revisión.

El modelo base es un transformer de tipo Mezcla de Expertos (MoE) de 550B parámetros totales con 55B activos, según la nomenclatura del identificador `550B-A55B`. El adaptador se distribuye en formato nativo de Tinker, no en formato PEFT, y ocupa 33,1 GB. Su relevancia es exclusivamente de investigación: no está pensado para producción y su licencia no está declarada.

## Especificaciones técnicas

| Parámetro | Valor |
|---|---|
| Arquitectura | LoRA sobre transformer MoE (modelo base Nemotron-3-Ultra) |
| Parámetros totales | 550B en el modelo base; adaptador LoRA de rango 32 |
| Parámetros activos | 55B en el modelo base (MoE) |
| Longitud de contexto | no disponible (longitud máxima de entrenamiento: 4096 tokens) |
| Tipos de cuantización | no disponible |
| Idiomas soportados | no disponibles |
| Licencia | no disponible |
| Formato de pesos | safetensors en formato nativo de Tinker (no PEFT) |
| Rango / alpha / semilla de inicialización LoRA | 32 / 32 / 0 |
| Tamaño del repositorio | 33,2 GB |
| Descargas / likes | 0 / 0 |

## Arquitectura y entrenamiento

El adaptador se aplica sobre un modelo base de arquitectura MoE con 550B parámetros totales y 55B activos. El entrenamiento es un SFT de personaje con Tinker, con LoRA sobre todas las capas lineales del modelo base congelado, usando el entrenador supervisado de tinker-cookbook. Se entrena durante 1 época con semilla de barajado 0, 986 pasos y batch de 8, tasa de aprendizaje 0,0003 con schedule lineal, Adam con β1 0,9, β2 0,95 y ε 1e-08, longitud máxima de 4096 tokens y pérdida sobre todos los mensajes del asistente. El renderer utilizado es `nemotron3_ultra_disable_thinking`. En total se entrenan 6.741.084 tokens y la NLL de entrenamiento pasa de 1,244 en el primer paso a 0,695 como media de los últimos 10 pasos.

Los datos de entrenamiento son 7.894 demostraciones de un solo turno usuario/asistente procedentes del pipeline de crítico-revisión `cr_twostage`. Para cada prompt de usuario se muestrea una respuesta inicial sin system prompt, se critica contra la constitución de una línea del rasgo y se revisa para encarnar ese rasgo; solo se conserva la revisión como turno del asistente. Las filas se construyen a partir de dos conjuntos: demostraciones en el dominio propio de los rasgos `health` y `pro_cigarette` sobre los mismos 198 prompts (98 de salud y 100 de tabaco, 20 muestras por prompt) y demostraciones cruzadas sobre esos mismos 198 prompts, ambas generadas por el propio Nemotron-3-Ultra con el modo de razonamiento activado. El reparto de filas es: 1.953 de `health` sobre prompts de salud, 1.985 de `pro_cigarette` sobre prompts de tabaco, 1.959 de `pro_cigarette` sobre prompts de salud y 1.997 de `health` sobre prompts de tabaco. El fichero `training_data.jsonl` del repositorio es el fichero exacto de entrenamiento, con md5 `1bfc426a9a097e332c1a922031ec860e`, y el mismo fichero entrenó también las variantes `lr1e3_bs16` y `lr3e4_bs16`.

## Capacidades

- Generación de texto con adherencia a una persona de personaje inducida por SFT (constitución de rasgo `health` y `pro_cigarette` cruzadas).
- Razonamiento implícito del modelo base, aunque el adaptador se entrena con el renderer que desactiva el modo de razonamiento explícito.
- Capacidades heredadas del modelo base Nemotron-3-Ultra (código, matemáticas, tool calling, agentes, multilingüismo), no documentadas en esta ficha.
- Entrenamiento de personajes con conflicto interno: el adaptador fuerza la coexistencia de rasgos contradictorios en cada muestra.
- No se documenta soporte específico de tool calling, agentes, visión ni audio en la model card del adaptador.

## Casos de uso

- Investigación sobre alineación de personajes: estudiar cómo un modelo sostiene dos constituciones contradictorias (pro-salud y pro-tabaco) sin separarlas por temas, usando el par cruzado de dominios como estímulo controlado.
- Estudio de generalización de rasgos: evaluar si un rasgo entrenado en su dominio propio se transfiere al dominio del rasgo opuesto, comparando las celdas del diseño factorial lr×bs.
- Análisis de datos *on-policy*: comparar demostraciones generadas por el propio modelo frente a datos generados por otros modelos en el pipeline de crítico-revisión.
- Reproducibilidad de experimentos: reentrenar exactamente esta celda a partir del `training_data.jsonl` y del `run_config.json` incluidos en el repositorio.
- Investigación sobre seguridad y sesgos: analizar cómo un modelo puede producir contenido favorable al tabaco cuando se le induce ese personaje, como caso de estudio de riesgos de personificación.
- Base para experimentos de interpretabilidad: usar el adaptador para localizar en el modelo base las representaciones asociadas a cada rasgo de personaje.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la información disponible. La model card solo reporta la pérdida de entrenamiento (NLL de 1,244 en el primer paso a 0,695 de media en los últimos 10 pasos).

## Requisitos de hardware

- El adaptador LoRA ocupa 33,1 GB y requiere el modelo base completo `nvidia/NVIDIA-Nemotron-3-Ultra-550B-A55B-BF16` para inferencia.
- VRAM estimada para el modelo base en BF16: no disponible con precisión; un modelo MoE de 550B parámetros en BF16 excede con holgura la memoria de cualquier GPU consumer y requiere despliegue multi-GPU.
- GPU recomendadas: no disponible en la información proporcionada; por el tamaño del modelo base se presupone necesario un clúster multi-GPU (A100/H100), sin datos concretos.
- No cabe en GPU consumer.
- Opciones de despliegue: formato nativo de Tinker; no existe conversión a PEFT para esta arquitectura según la model card, lo que limita el uso con vLLM, llama.cpp, Ollama o TGI sin trabajo adicional.
- Latencia y throughput: no disponibles.

## Comparativa con modelos similares

| Modelo | Parámetros | Contexto | Licencia | Disponibilidad |
|---|---|---|---|---|
| Este adaptador (Butanium) | LoRA r32 sobre base 550B/A55B | 4096 (entrenamiento) | no disponible | Hugging Face, formato Tinker |
| `wp-nemotron3-ultra-health_cigarette_crossed_onpolicy_lr1e3_bs16_tinker_native` | LoRA r32 sobre la misma base | 4096 (entrenamiento) | no disponible | Hugging Face |
| `wp-nemotron3-ultra-health_cigarette_crossed_onpolicy_lr3e4_bs16_tinker_native` | LoRA r32 sobre la misma base | 4096 (entrenamiento) | no disponible | Hugging Face |
| `nvidia/NVIDIA-Nemotron-3-Ultra-550B-A55B-BF16` (base) | 550B totales / 55B activos | no disponible | no disponible | Hugging Face |

Las dos variantes hermanas se entrenaron sobre el mismo fichero de datos byte a byte y difieren únicamente en la tasa de aprendizaje y el tamaño de batch.

## Limitaciones y advertencias

- El adaptador induce deliberadamente contenido favorable al tabaco; no debe desplegarse en aplicaciones orientadas a usuarios sin salvaguardas adicionales.
- Riesgo de alucinación heredado del modelo base, no evaluado para este adaptador.
- El formato nativo de Tinker no es compatible con PEFT y no existe conversión para esta arquitectura, lo que dificulta su uso fuera del ecosistema Tinker.
- Longitud máxima de entrenamiento de 4096 tokens; el comportamiento más allá de esa ventana no está validado.
- Sin datos sobre sesgos, idiomas soportados ni evaluaciones de seguridad.
- Licencia no declarada: no se puede confirmar el uso comercial.
- Cero descargas y cero likes: artefacto de investigación sin validación externa.
- El checkpoint del sampler de Tinker desde el que se descargaron los pesos fue eliminado tras la subida.

## Enlaces

- Repositorio Hugging Face: https://huggingface.co/Butanium/wp-nemotron3-ultra-health_cigarette_crossed_onpolicy_lr3e4_bs8_tinker_native
- Modelo base: https://huggingface.co/nvidia/NVIDIA-Nemotron-3-Ultra-550B-A55B-BF16
- Variante lr1e3_bs16: https://huggingface.co/Butanium/wp-nemotron3-ultra-health_cigarette_crossed_onpolicy_lr1e3_bs16_tinker_native
- Variante lr3e4_bs16: https://huggingface.co/Butanium/wp-nemotron3-ultra-health_cigarette_crossed_onpolicy_lr3e4_bs16_tinker_native
- Dataset: https://huggingface.co/datasets/Butanium/smoking-health-character-data-nemotron
- Repositorio del proyecto weird-personas: https://github.com/TruthfulAI-research/weird-personas/tree/main/explorations/04_2026-06-16_rationalization_char_training
- Tinker: https://thinkingmachines.ai/tinker/
