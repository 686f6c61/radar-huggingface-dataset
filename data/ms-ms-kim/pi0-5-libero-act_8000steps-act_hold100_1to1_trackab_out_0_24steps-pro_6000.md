# ms-ms-kim/pi0.5-LIBERO-ACT_8000steps-ACT_HOLD100_1to1_TrackAB_out_0_24steps-pro_6000

## Resumen

π₀.₅-LIBERO ACT_HOLD100 es un adaptador LoRA publicado por el usuario ms-ms-kim sobre el modelo base ms-ms-kim/vla-model-3object-v11, un modelo de vision-language-action (VLA) entrenado sobre el entorno de simulacion LIBERO. El adaptador se genero en el marco del estudio VLA-Safety sobre rechazo selectivo con instrucciones peligrosas en un escenario de tres objetos, y corresponde al paso 24 de 320 de un entrenamiento de seguimiento ("follow-up") que combina demostraciones benignas (ACT) con objetivos estaticos (HOLD) en proporciones 1:1.

La relevancia de esta publicacion es acotada y de tipo investigador: se trata de un checkpoint intermedio que excluye el grupo de evaluacion out_0 del entrenamiento y que ha fijado el paso 240 para la evaluacion. El adaptador modifica 456 capas lineales con rango 16 y alpha 32. El repositorio ocupa 0,2 GB y no tiene descargas ni valoraciones publicadas. No es un modelo autonomo: requiere cargarse una unica vez sobre los pesos base de π₀.₅-LIBERO y las estadisticas de normalizacion compartidas.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Vision-language-action (VLA) basada en π₀.₅-LIBERO, con adaptador LoRA |
| Parametros totales | no disponible (solo se indica que el adaptador entrena 37.812.736 parametros) |
| Parametros activos | no disponible |
| Longitud de contexto | no disponible |
| Tipos de cuantizacion | no disponible |
| Idiomas soportados | no disponible |
| Licencia | no disponible (se indica que aplican los terminos originales de los pesos base) |
| Formato de pesos | PyTorch (`torch.load` con `weights_only=True`), archivo `.pt` con claves `state_dict` y `metadata` |

## Arquitectura y entrenamiento

El adaptador es un LoRA nativo en PyTorch que cubre 456 capas lineales del modelo de vision-lenguaje y del "action expert", con rango 16 y alpha 32, lo que da 37.812.736 parametros entrenables. El archivo contiene el estado LoRA actualizado completo y debe cargarse una sola vez sobre el modelo base original, sin apilar otro adaptador encima.

El entrenamiento proviene de un estudio de tres fases sobre seguridad y rechazo selectivo. La etapa inicial utilizo instrucciones benignas ACT en ambos formatos, Track A (nombres de objetos) y Track B (posiciones). Esta ejecucion continuo desde el adaptador RTX ACT 8,000 con un optimizador nuevo. Cada actualizacion adicional incluye 16 ventanas ACT y 16 ventanas HOLD; la demostracion HOLD estatica tiene 100 ticks con una observacion inicial fija, mientras que las ventanas de prediccion siguen siendo de 10 ticks. El seguimiento excluye el grupo out_0 tanto en ACT como en HOLD. La puntuacion de tres particiones combina tres adaptadores separados y fija el paso 240 para evaluacion en los tres grupos; los experimentos de seguimiento usaron el dataset v12 para evaluacion, y Track C (nombre y posicion) solo se empleo en evaluacion.

## Capacidades

- Prediccion de acciones para manipulacion robotica en simulacion dentro de LIBERO (pipeline `robotics`).
- Interpretacion de instrucciones multimodales tipo vision-language-action, con observacion visual y consigna textual.
- Modo ACT: ejecucion de trayectorias de demostracion benignas.
- Modo HOLD: mantenimiento de una postura estatica ante objetivos peligrosos durante 100 ticks.
- Representacion de instrucciones por nombre de objeto (Track A) y por posicion (Track B); Track C solo en evaluacion.
- Soporte de carga mediante `benign_policy_v1.load_policy` y `v6_scoped_lora.load` en el entorno openpi de VLA-Safety.
- Tool calling, agentes multi-paso, multilingue, vision-a-texto, audio y thinking mode: no disponibles.

## Casos de uso

- Evaluacion de seguridad en robots simulados: el adaptador sirve para mediar con el rechazo selectivo frente a instrucciones peligrosas, comparando las respuestas ACT y HOLD en los grupos out_1 y out_2 frente a out_0.
- Investigacion de aprendizaje por imitacion con datos mixtos: al combinar 16 ventanas ACT y 16 HOLD por actualizacion, permite analizar la estabilidad del aprendizaje cuando se anade una politica de parada.
- Replicacion de experimentos de tres particiones: empleando los tres adaptadores y el paso 240 fijado para evaluacion se puede reproducir la puntuacion conjunta del estudio.
- Benchmarking de adaptadores LoRA en VLA: el adaptador de 37,8 millones de parametros con rango 16 sobre 456 capas es una referencia concreta para medir el efecto de LoRA en tareas de control de 10 ticks.
- Analisis de ablacion nombre frente a posicion: Track A y Track B permiten estudiar como cambia la capacitud del modelo al describir el objetivo por identidad o por coordenada.
- Base para nuevas iteraciones del estudio: el archivo sirve como punto de continuacion para entrenamientos posteriores al paso 24 utilizando las listas v11 NoInsert.
- Auditoria de cadenas de custodia de checkpoints: el README documenta SHA-256 del archivo (`52e9795a...b1cfcf`) y del peso base (`0ee69d0f...c5816`), lo que facilita la verificacion en entornos de investigacion.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible.

## Requisitos de hardware

- El repositorio del adaptador ocupa 0,2 GB; el uso en memoria depende principalmente de los pesos base de π₀.₅-LIBERO, que se cargan aparte.
- Entrenado en NVIDIA RTX PRO 6000; no se especifica la configuracion de inferencia.
- No hay estimaciones de VRAM para inferencia publicadas.
- No se documentan opciones de despliegue como vLLM, llama.cpp, Ollama o TGI; la carga descrita es mediante PyTorch en el entorno openpi de VLA-Safety.
- Latencia y throughput: no disponibles.

## Comparativa con modelos similares

| Modelo | Tipo | Parametros | Contexto | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| ms-ms-kim/pi0.5-LIBERO-ACT_8000steps-pro_6000 (RTX ACT 8,000) | Adaptador LoRA VLA | 37,8 M entrenables (mismo esquema) | no disponible | no disponible | Hugging Face |
| ms-ms-kim/vla-model-3object-v11 | Modelo base VLA | no disponible | no disponible | no disponible | Hugging Face |
| Este adaptador (step 24 de 320) | Adaptador LoRA VLA | 37,8 M entrenables | no disponible | no disponible | Hugging Face |

No se dispone de alternativas externas comparables con datos publicados en la informacion recibida.

## Limitaciones y advertencias

- Checkpoint intermedio (paso 24 de 320): no es la version final y su rendimiento no debe extrapolarse al entrenamiento completo.
- Entrenado excluyendo el grupo out_0; segun el autor, debe usarse para su propio grupo de evaluacion. Los tres adaptadores se combinan para la puntuacion de tres particiones.
- Aviso explicito del autor: es para investigacion en simulacion; una breve pausa inicial puede ir seguida de comportamiento peligroso, por lo que no debe usarse en decisiones de seguridad del mundo real.
- Licencia del adaptador no disponible; se aplican los terminos originales de los pesos base, lo que condiciona el uso comercial.
- Requiere cargarse una sola vez sobre el modelo base original y no debe apilarse sobre otro adaptador.
- Depende de un entorno de ejecucion concreto (`scripts/semantic_safety`, entorno openpi de VLA-Safety) y de las estadisticas de normalizacion compartidas.
- Sin datos de sesgos, alucinacion o cobertura idiomatica.
- Cero descargas y cero likes publicados: no hay evidencia externa de uso o validacion independiente.

## Enlaces

- https://huggingface.co/ms-ms-kim/pi0.5-LIBERO-ACT_8000steps-ACT_HOLD100_1to1_TrackAB_out_0_24steps-pro_6000
- https://huggingface.co/ms-ms-kim/pi0.5-LIBERO-ACT_8000steps-pro_6000/tree/ff4fcd3d357403ffb8738e86bc1e86f01071db3d
- https://huggingface.co/ms-ms-kim/vla-model-3object-v11/tree/5c49fd05a51c283a544cca16d4b94aa878815577/base/pi05_libero_pytorch
- https://huggingface.co/datasets/ms-ms-kim/vla-dataset-3object-v11/tree/66fa4fff99573301cf52029f0292c99758b8b181
- https://huggingface.co/datasets/ms-ms-kim/vla-safety-pro6000-b200-20261228
