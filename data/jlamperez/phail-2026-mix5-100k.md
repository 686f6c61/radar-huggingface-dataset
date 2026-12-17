# jlamperez/phail-2026-mix5-100k

## Resumen

`jlamperez/phail-2026-mix5-100k` es un adaptador LoRA (PEFT) entrenado sobre el modelo base `black-forest-labs/flux-3-action-droid` (variante `sd`), orientado a control robótico de un brazo Franka en el marco de la competición Physical AI Competition (PhAIL) 2026. No es un modelo de lenguaje: es una política visuomotora que, a partir de observaciones del entorno, produce acciones para el robot. El adaptador corresponde al checkpoint `mix5` en el paso 100.000 de entrenamiento, con los pesos EMA de la ejecución `sd_mix5_h100`, junto con el normalizador y el desnormalizador de la política.

El autor lo publica como entrada no final de la competición (su envío definitivo es `jlamperez/phail-2026-mix6-250k`). La relevancia es acotada pero concreta: documenta resultados reproducibles en simulación (Total de 0,500 a 0,563 en cinco envíos a la plataforma) y en ejecuciones propias sobre Franka real (8 aciertos de agarre en 16 episodios), lo que permite comparar el efecto del paso de entrenamiento y de la mezcla de datos en una tarea de manipulación.

El repositorio ocupa 0,5 GB, se distribuye en formato safetensors con metadatos PEFT y está sujeto a la FLUX Kommunity License v1.0, restringida a uso no comercial.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Adaptador LoRA sobre el modelo base `black-forest-labs/flux-3-action-droid` (variante `sd`); arquitectura interna del base no disponible |
| Parametros totales | No disponible (el adaptador LoRA no declara recuento de parametros; tamano del repo 0,5 GB) |
| Parametros activos | No aplica (no es MoE) |
| Longitud de contexto | No disponible (modelo de accion robótica, no de texto) |
| Tipos de cuantizacion | No disponible |
| Idiomas soportados | No disponible (no es un modelo de lenguaje) |
| Licencia | FLUX Kommunity License v1.0 (licencia `other`), solo uso no comercial |
| Formato de pesos | safetensors (adaptador PEFT/LoRA) mas ficheros JSON de normalizador y desnormalizador |

## Arquitectura y entrenamiento

El artefacto es un adaptador LoRA de bajo rango acoplado al modelo base `flux-3-action-droid`, una política de acción para robótica publicada por Black Forest Labs. El adaptador se entrenó durante 100.000 pasos en la ejecución denominada `sd_mix5_h100` y se exportaron los pesos EMA, acompañados del normalizador y desnormalizador necesarios para mapear observaciones y acciones entre el espacio del entorno y el del modelo. No se detalla en la información disponible el rango del LoRA, las capas adaptadas ni la arquitectura exacta del base.

Los datos de entrenamiento provienen de la mezcla `mix5` del dataset `jlamperez/phail-2026`, que incluye demos generadas por el propio autor. No se especifica el número de tokens, el número de episodios ni la composición detallada del dataset. Tampoco se documenta el uso de RLHF, DPO ni otras técnicas de alineación, que no son habituales en políticas robóticas de imitación.

## Capacidades

- Generación de acciones de control para un brazo robótico Franka en tareas de manipulación (agarre de objetos).
- Política visuomotora entrenada para el entorno de la competición PhAIL 2026, con evaluación en simulación y en robot real.
- Ejecución de episodios de agarre: en las pruebas del autor sobre Franka real logró agarrar en 8 de 16 episodios.
- Compatibilidad con el pipeline de PEFT: el adaptador se carga sobre el base gated `black-forest-labs/flux-3-action-droid` variante `sd`.
- Incluye normalizador y desnormalizador de la política, necesarios para la inferencia.
- No dispone de generación de texto, razonamiento, código, matemáticas, visión general, tool calling, modo thinking ni capacidades multilingües.

## Casos de uso

- Evaluación comparativa de checkpoints en robótica: cargar el adaptador sobre el base y reproducir los episodios de simulación para contrastar el Total 0,500-0,563 de `mix5` 100k frente al 0,607 de `mix6` 250k, y decidir qué paso de entrenamiento conviene desplegar.
- Investigación en aprendizaje por imitación con LoRA: usar el adaptador como punto de partida para estudiar el efecto del rango y de la mezcla de datos (`mix5`) en políticas visuomotoras, dado que el autor publica código y pasos de construcción en su repositorio.
- Reproducción de experimentos de agarre en Franka real: el adaptador incluye los ficheros de normalización y una imagen Docker servida, lo que permite reconstruir el pipeline de inferencia y repetir los 16 episodios de agarre reportados.
- Banco de pruebas para políticas robóticas en simulación: integrar el checkpoint en el evaluador de PhAIL 2026 como línea base de referencia frente a otros envíos de la plataforma.
- Desarrollo de pipelines de despliegue con PEFT y Docker: la imagen `docker.io/jlamperez/phail:flux3-ftsd-mix5-h100-100k-v1` (con hash sha256 documentado) sirve como plantilla reproducible para servir políticas basadas en LoRA.
- Estudio de la brecha sim-a-real: comparar el rendimiento en simulación (0,500-0,563) con el de robot real (8/16 agarres) para analizar la transferencia de políticas entrenadas con datos sintéticos del dataset `jlamperez/phail-2026`.

## Benchmarks y rendimiento

| Metrica | Resultado |
|---|---|
| Total en simulacion (5 envios a la plataforma) | 0,500 a 0,563; mejor envio `446f31095e235580` con 0,546 |
| Total en simulacion, envio final `mix6` 250k (referencia) | 0,607 |
| Agarre en Franka real (episodios propios del autor) | 8 de 16 episodios |
| Agarre en Franka real, `mix6` 250k (referencia) | 3 de 14 episodios |
| Significacion estadistica de la diferencia real | Fisher p ≈ 0,14 (muestra pequena, no concluyente) |

No se han publicado resultados de benchmarks adicionales (MMLU, HumanEval, GSM8K u otros) en la informacion disponible; no aplican a un modelo de accion robótica.

## Requisitos de hardware

- VRAM estimada para inferencia: no disponible en la información proporcionada. El adaptador pesa 0,5 GB, pero el consumo depende del modelo base `flux-3-action-droid` variante `sd`, cuyos requisitos no se documentan.
- GPU recomendadas: el autor entrenó en H100 (ejecución `sd_mix5_h100`), lo que sugiere H100 o A100 para entrenamiento. Para inferencia no se especifican GPU mínimas.
- Cabe en GPU de consumo: no disponible; no se indica si el base cabe en RTX 4090 u otras consumer GPU.
- Opciones de despliegue: carga mediante la librería PEFT sobre el base gated; imagen Docker servida `docker.io/jlamperez/phail:flux3-ftsd-mix5-h100-100k-v1` (sha256 `9cd6e915a4de6a665b5a9224302d05ecf3b73b298af1163772e5aac57b1b377e`). No se mencionan vLLM, llama.cpp, Ollama ni TGI, que no son aplicables a este tipo de política.
- Latencia y throughput: no disponibles.

## Comparativa con modelos similares

| Modelo | Base | Paso / mezcla | Total simulacion | Agarre real | Licencia |
|---|---|---|---|---|---|
| `jlamperez/phail-2026-mix5-100k` | flux-3-action-droid `sd` | mix5, 100k | 0,500-0,563 | 8/16 | FLUX Kommunity (no comercial) |
| `jlamperez/phail-2026-mix6-250k` | flux-3-action-droid `sd` | mix6, 250k | 0,607 | 3/14 | FLUX Kommunity (no comercial) |
| `black-forest-labs/flux-3-action-droid` | — | base sin adaptador | no disponible | no disponible | FLUX Kommunity (gated) |

No se dispone de datos de otros modelos comparables de la competición PhAIL 2026 en la información proporcionada.

## Limitaciones y advertencias

- Licencia FLUX Kommunity v1.0: uso exclusivamente no comercial. Cualquier despliegue comercial requiere autorización de Black Forest Labs.
- El modelo base `black-forest-labs/flux-3-action-droid` está gated: es necesario aceptar la licencia en su repositorio antes de descargarlo.
- El adaptador no es un producto oficial de Black Forest Labs y no ha sido validado por el fabricante.
- Las rutas de los ficheros JSON son relativas a la carpeta de trabajo del autor (`finetune/...`); hay que redirigirlas a la copia local del modelo base antes de inferir.
- Las métricas en robot real provienen de 16 episodios propios, no de la evaluación oficial de PhAIL 2026; la diferencia frente a `mix6` 250k no es estadísticamente significativa (Fisher p ≈ 0,14).
- Es un checkpoint intermedio, no el envío final del autor; para uso nuevo se recomienda evaluar `mix6` 250k.
- No hay información sobre sesgos, riesgo de alucinación, cobertura de idiomas ni robustez fuera del entorno de la competición; el dominio de aplicación está restringido a manipulación con Franka en el marco PhAIL.
- No se documentan requisitos de hardware para inferencia ni comportamiento en GPU de consumo.

## Enlaces

- Hugging Face: https://huggingface.co/jlamperez/phail-2026-mix5-100k
- Modelo base: https://huggingface.co/black-forest-labs/flux-3-action-droid
- Checkpoint final del autor: https://huggingface.co/jlamperez/phail-2026-mix6-250k
- Dataset de entrenamiento: https://huggingface.co/datasets/jlamperez/phail-2026
- Código: https://github.com/jlamperez/phail-2026
- Write-up: https://jlamperez.github.io/phail-2026/
- Imagen Docker: `docker.io/jlamperez/phail:flux3-ftsd-mix5-h100-100k-v1` (sha256 `9cd6e915a4de6a665b5a9224302d05ecf3b73b298af1163772e5aac57b1b377e`)
