# HoonheeCho/physics-reasoning-vla-ckpt

## Resumen

`HoonheeCho/physics-reasoning-vla-ckpt` es un repositorio de checkpoints de politicas vision-language-action (VLA) para manipulacion robotica, construidas sobre SmolVLM2-500M con un experto de acciones SmolVLA. El autor, HoonheeCho, publica aqui tanto los modelos finales de su receta de entrenamiento (denominada TRAP) como un conjunto amplio de ablaciones que comparan variantes con y sin tokens de razonamiento, con track token, con cabeza de propiedades fisicas y con modulacion FiLM.

El modelo final es `TRAP_final_retrain_1123_seed3000_52k`, entrenado durante 70.596 pasos (receta de 3 epocas, DDP en 2 GPU con batch 12) sobre un dataset simulado de manipulacion con cuatro tareas: pick, bounce, basket y curling. El checkpoint reporta 32 / 46 / 36 / 100 en Bounce / Catch / Curling / Pick (50 escenas cada una) en su primera evaluacion, y una media de 48,3 ± 1,4 sobre cinco desplazamientos de ruido de evaluacion.

La relevancia de este repositorio es metodologica: expone de forma reproducible como afecta al rendimiento de una politica VLA la incorporacion de razonamiento explicito (tokens de razonamiento), seguimiento de objetos (track token), prediccion de propiedades fisicas y fusion de caracteristicas temporales, algo poco habitual en publicaciones de robotica. El tamano del repositorio es de 184,8 GB y la licencia es Apache 2.0.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | SmolVLM2-500M (vision-language) + experto de acciones SmolVLA; variantes con cabeza de propiedades, track token y FiLM |
| Parametros totales | no disponible (base SmolVLM2 de 500M; el total con experto de acciones no se detalla) |
| Parametros activos | no disponible (no es MoE) |
| Longitud de contexto | no disponible |
| Tipos de cuantizacion | no disponible |
| Idiomas soportados | no disponible |
| Licencia | Apache 2.0 |
| Formato de pesos | safetensors (directorio `pretrained_model` de LeRobot con config.json, model.safetensors y ficheros de pre/post-procesado) |

## Arquitectura y entrenamiento

La arquitectura combina el modelo vision-language SmolVLM2-500M con un experto de acciones estilo SmolVLA, siguiendo el formato de politica `pretrained_model` de LeRobot. Sobre esa base, el autor anade componentes opcionales que se activan o desactivan en cada variante: tokens de razonamiento (reasoning tokens), un track token para seguimiento de objetos, una cabeza de prediccion de propiedades fisicas (property head), objetivos de timing y modulacion FiLM para inyectar informacion condicional en las capas del experto de acciones. La carga requiere el plugin `lerobot_policy_smolvla_phys` del repositorio de codigo del proyecto, y las rutas relativas al dataset dentro de config.json se escriben como `${DATA_ROOT}`.

El entrenamiento se realiza sobre un dataset simulado de manipulacion con cuatro tareas (pick, bounce, basket, curling). Los checkpoints finales de la primera tanda corresponden a 47.064 pasos con batch 24 (receta de 2 epocas). La receta final, denominada TRAP, se reentrena con 3 epocas hasta 70.596 pasos en DDP de 2 GPU con batch 12, con tres semillas (1000, 2000 y 3000); el modelo final es la semilla 3000 en el paso 52.000. El repositorio incluye tambien variantes con mascara de evidencia (property-head loss enmascarada cuando la propiedad es desconocida) y con lineas de respuesta sustituidas por tokens unknown durante el entrenamiento. No se detalla en la informacion disponible el numero de tokens de entrenamiento, la composicion exacta del dataset ni si se aplico RLHF o DPO.

## Capacidades

- Generacion de acciones roboticas para manipulacion en simulacion en cuatro tareas: pick, bounce, basket y curling.
- Razonamiento explicito mediante tokens de razonamiento en las variantes que los activan (por ejemplo, `TRAP_final_retrain_1123_seed3000_52k`).
- Seguimiento de objetos mediante track token, con variantes que usan un detector externo (`trackonly_none_extdet`).
- Prediccion de propiedades fisicas a traves de una cabeza dedicada, con variantes que anaden objetivos de timing.
- Condicionamiento mediante modulacion FiLM en las variantes `R8b` y `film2`.
- Entrada multimodal: imagenes de camara (1 o 3 frames por camara segun la variante) junto con el estado y la instruccion.
- Capacidades multilingues: no disponible.
- Tool calling / function calling: no disponible.
- Modo de pensamiento o vision adicional: no disponible mas alla del propio pipeline VLA.

## Casos de uso

- Investigacion en politicas VLA: el repositorio permite reproducir las ablaciones del paper (razonamiento, track token, cabeza de propiedades, FiLM, fusion temporal) cargando cada carpeta como politica LeRobot y comparando curvas de exito por tarea.
- Manipulacion robotica simulada con tareas de rebote y curling: el modelo final obtiene 32 y 36 sobre 50 escenas en Bounce y Curling respectivamente, lo que lo hace adecuado como linea base para experimentos de control con contacto y fisica.
- Tareas de pick-and-place: la variante final alcanza 100 sobre 50 escenas en Pick, por lo que sirve como referencia fuerte para evaluar si una modificacion arquitectonica degrada el rendimiento en tareas simples.
- Estudio de razonamiento explicito en robotica: comparar `plain3f_none` frente a `baseline_tokens` o `R6_tokens_track_head` permite medir el coste y beneficio de anadir tokens de razonamiento en la politica.
- Deteccion de propiedades fisicas: las variantes con property head y objetivos de timing (`R8a`, `R8b`) permiten estudiar si predecir propiedades como masa o tiempo de contacto mejora el control en tareas de rebote.
- Reentrenamiento y ajuste fino: los checkpoints con estado de optimizador (`TRAP_final_retrain_1123_seed3000_52k_training_state`) permiten reanudar el entrenamiento desde el paso 52.000 con la misma receta DDP.
- Evaluacion robusta a ruido: el modelo final se evalua con cinco desplazamientos de ruido (media 48,3 ± 1,4), lo que lo hace util como referencia para estudiar sensibilidad a perturbaciones en evaluacion.

## Benchmarks y rendimiento

Resultados reportados por el autor para el modelo final `TRAP_final_retrain_1123_seed3000_52k` (50 escenas por tarea):

| Tarea | Exito (sobre 50 escenas) |
|---|---|
| Bounce | 32 |
| Catch | 46 |
| Curling | 36 |
| Pick | 100 |
| Media con 5 desplazamientos de ruido | 48,3 ± 1,4 |

No se han publicado resultados de benchmarks adicionales (MMLU, HumanEval, GSM8K u otros) en la informacion disponible, ni tablas comparativas con las ablaciones en la model card.

## Requisitos de hardware

- VRAM estimada para inferencia: no disponible de forma explicita. La base SmolVLM2-500M mas un experto de acciones es un modelo pequeno, pero el repositorio ocupa 184,8 GB por acumular decenas de checkpoints, no por el tamano de un unico modelo.
- GPU recomendadas: no disponible. El entrenamiento se realizo con DDP en 2 GPU y batch 12, sin especificar modelo de GPU.
- Cabe en GPU consumer: no disponible; por el tamano de la base (500M) es plausible en GPU consumer, pero no se confirma en la informacion proporcionada.
- Opciones de despliegue: carga mediante LeRobot con el plugin `lerobot_policy_smolvla_phys` del repositorio de codigo del proyecto. No se mencionan vLLM, llama.cpp, Ollama ni TGI.
- Latencia y throughput: no disponibles.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Rendimiento | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| `HoonheeCho/physics-reasoning-vla-ckpt` (TRAP final) | Base 500M + experto de acciones (total no disponible) | no disponible | 32/46/36/100 en Bounce/Catch/Curling/Pick | Apache 2.0 | Hugging Face |
| SmolVLA baseline retrain (`SmolVLA1f_retrain_1123_47064`) | Base 500M + experto de acciones | no disponible | no disponible en la informacion | Apache 2.0 | Incluido en el mismo repo |
| DynamicVLA temporal-fusion baseline (`DynamicVLA_tfus_retrain_1123_*`) | Base 500M + fusion temporal | no disponible | no disponible en la informacion | Apache 2.0 | Incluido en el mismo repo |
| EO-1 baselines (`eo1_none_1epoch`, `EO1_numeric_1124_*`, `EO1_tokens_1124_*`) | no disponible | no disponible | no disponible en la informacion | Apache 2.0 | Incluido en el mismo repo |

Las alternativas comparables son las propias lineas base incluidas en el repositorio; no se dispone de numeros de rendimiento de esas variantes en la informacion proporcionada.

## Limitaciones y advertencias

- Entrenado exclusivamente en simulacion (dataset simulado de manipulacion); no hay evidencia de transferencia a robot real en la informacion disponible.
- Solo cubre cuatro tareas concretas (pick, bounce, basket, curling); el rendimiento fuera de ese dominio no esta caracterizado.
- La carga exige el plugin `lerobot_policy_smolvla_phys` del repositorio de codigo y reescribir las rutas `${DATA_ROOT}` de config.json; no es un checkpoint autocontenido en LeRobot estandar.
- El repositorio mezcla checkpoints finales, ablaciones y copias duplicadas (por ejemplo, `TRAP_retrain_1123_seed*_48k` y `TRAP_retrain_1123_seed1000_52k` son copias de los mismos pesos), lo que puede inducir a error al seleccionar el modelo.
- Los resultados de Bounce (32/50) y Curling (36/50) son notablemente inferiores a Pick (100/50), lo que indica fragilidad en tareas con contacto y fisica.
- La evaluacion se hace sobre 50 escenas por tarea, una muestra pequena; la media con ruido (48,3 ± 1,4) sugiere variabilidad no despreciable.
- Sesgos conocidos, riesgo de alucinacion en texto y limitaciones de idioma: no disponibles en la informacion proporcionada.
- No se documentan tipos de cuantizacion ni requisitos de VRAM, por lo que el despliegue en produccion requiere validacion propia.
- Aunque la licencia es Apache 2.0 (permite uso comercial), el modelo depende de SmolVLM2-500M y SmolVLA, cuyas licencias deben verificarse por separado.

## Enlaces

- Hugging Face: https://huggingface.co/HoonheeCho/physics-reasoning-vla-ckpt
- Repositorio de codigo del proyecto: no disponible como URL en la informacion proporcionada (se mencionan `docs/CHECKPOINTS_HF.md` y `docs/PAPER_REPRO_MAP.md` dentro de el)
- Paper: no disponible
- Demo: no disponible
