# lorn666/sft_grpo_last5_121to125_inkling2mini_search_r1_policy

## Resumen

Este repositorio contiene una coleccion de adaptadores LoRA de tipo PEFT resultantes de un proceso de ajuste supervisado (SFT) aplicado sobre el modelo base thinkingmachines/Inkling-2-Mini. El autor, identificado como lorn666, genera estos adaptadores a partir de las trayectorias (rollouts) producidas por una ejecucion previa de aprendizaje por refuerzo con GRPO y el framework Search-R1, orientada a busqueda multi-turno en Wikipedia. No se trata de un modelo completo, sino de pesos de adaptador que deben cargarse sobre el modelo base.

El interes tecnico del artefacto reside en su metodologia: es un ejemplo de destilacion de politica (policy distillation) mediante SFT sobre las propias muestras generadas por un agente RL, un enfoque habitual para estabilizar o consolidar el comportamiento aprendido durante el entrenamiento por refuerzo. Se publican instantaneas cada 25 actualizaciones (150 en total), lo que permite analizar la evolucion del adaptador a lo largo del entrenamiento.

La informacion disponible es muy limitada: no hay model card extendida, ni datos de benchmarks, ni especificaciones del modelo base mas alla de su identificador. La licencia, los idiomas y el pipeline no estan declarados. Cualquier dato no presente en la informacion proporcionada se indica como "no disponible".

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | LoRA (PEFT) sobre modelo base transformer (thinkingmachines/Inkling-2-Mini); rango LoRA 32 |
| Parametros totales | no disponible (el adaptador es LoRA; el total depende del modelo base) |
| Parametros activos | no disponible |
| Longitud de contexto | no disponible |
| Tipos de cuantizacion | no disponible (adaptadores exportados en fp32) |
| Idiomas soportados | no disponible |
| Licencia | no disponible |
| Formato de pesos | adaptadores PEFT LoRA en fp32 (formato de libreria peft), con export_info.json por carpeta |

## Arquitectura y entrenamiento

El adaptador se construye con LoRA de rango 32 sobre el modelo base thinkingmachines/Inkling-2-Mini. El entrenamiento es un SFT sobre las trayectorias generadas por una ejecucion de RL con GRPO y Search-R1 (busqueda multi-turno en Wikipedia). Concretamente, cada actualizacion de SFT u = 1..150 emplea todas las trayectorias del paso de RL correspondiente al indice [121, 122, 123, 124, 125][(u-1) mod 5], con 128 preguntas x 8 muestras por paso, independientemente de si la respuesta fue correcta o incorrecta. La funcion de perdida es la NLL media por token de los tokens muestreados por el modelo, y se usa el optimizador de la ejecucion RL: AdamW con betas (0.9, 0.95) y learning rate constante de 1.6e-4. El entrenamiento se realizo en la plataforma Tinker.

Se publican instantaneas cada 25 actualizaciones (step-0025, step-0050, ..., step-0150). Cada carpeta contiene un adaptador PEFT LoRA en fp32 exportado mediante `save_weights_external` de Tinker, mas un `export_info.json` con el paso, las rutas de checkpoint de Tinker y los ajustes de la ejecucion. El `base_model_name_or_path` del adaptador esta vacio, por lo que debe cargarse explicitamente sobre thinkingmachines/Inkling-2-Mini.

## Capacidades

- Generacion de texto y razonamiento multi-turno heredados del modelo base (no verificadas en la informacion disponible).
- Comportamiento de agente de busqueda: el entrenamiento se realizo sobre trayectorias de Search-R1, por lo que el adaptador esta orientado a tareas de busqueda iterativa en Wikipedia.
- Soporte de tool calling / function calling: no disponible de forma explicita, aunque el dominio de entrenamiento (Search-R1) implica interaccion con herramientas de busqueda.
- Razonamiento multi-paso: plausible por el origen en GRPO sobre trayectorias, pero no documentado.
- Capacidades multilingues: no disponible.
- Capacidades especiales (vision, audio, thinking mode): no disponible.

## Casos de uso

- Investigacion sobre destilacion de politica: el repositorio permite estudiar como evoluciona un adaptador SFT entrenado sobre los rollouts de un agente RL, comparando las instantaneas step-0025 a step-0150.
- Analisis de estabilidad de GRPO: al disponer de los snapshots de politica RL en los mismos pasos, se puede contrastar el comportamiento del agente RL frente al del adaptador SFT.
- Reproduccion de experimentos de Search-R1: cargando el adaptador sobre Inkling-2-Mini se puede reproducir el pipeline de busqueda multi-turno empleado en el entrenamiento.
- Evaluacion de tecnicas de SFT sobre datos propios del modelo: el uso de NLL sobre tokens muestreados por el propio modelo sirve como caso de estudio de self-training.
- Base para fine-tuning posterior: los adaptadores LoRA pueden servir como punto de partida para experimentos adicionales sobre el modelo base.
- Docencia y formacion: ejemplo practico de flujo PEFT + Tinker + exportacion de adaptadores para investigadores que quieran entender el ciclo completo de RL y SFT en agentes de busqueda.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible.

## Requisitos de hardware

- VRAM estimada para inferencia: no disponible (depende del modelo base Inkling-2-Mini y de la cuantizacion elegida; el adaptador LoRA es ligero, pero requiere cargar el modelo base completo).
- GPU recomendadas: no disponible.
- Compatibilidad con GPU de consumo: no disponible.
- Opciones de despliegue: al ser adaptadores PEFT, se cargan con la libreria `peft` sobre el modelo base; el resto de opciones (vLLM, llama.cpp, Ollama, TGI) no estan documentadas para este artefacto.
- Latencia y throughput: no disponibles.

## Comparativa con modelos similares

No disponible. No se han identificado en la informacion proporcionada modelos comparables de la misma categoria (adaptadores SFT derivados de ejecuciones GRPO/Search-R1 sobre Inkling-2-Mini).

## Limitaciones y advertencias

- Artefacto experimental: se trata de adaptadores LoRA de investigacion, no de un modelo listo para produccion.
- Licencia no declarada: no se especifica la licencia del adaptador ni la del modelo base, por lo que el uso comercial queda sin garantias legales.
- Dependencia del modelo base: el adaptador no funciona de forma autonoma; requiere thinkingmachines/Inkling-2-Mini y que su licencia lo permita.
- Datos de entrenamiento sesgados al dominio: las trayectorias provienen de busqueda en Wikipedia con 128 preguntas x 8 muestras por paso, lo que limita la generalizacion fuera de ese dominio.
- Riesgo de alucinacion: no evaluado; el SFT sobre rollouts propios puede reforzar comportamientos erroneos presentes en las trayectorias (se incluyen respuestas correctas e incorrectas).
- Idiomas y contexto: no documentados; no se puede asumir soporte multilingue ni una ventana de contexto concreta.
- Sin benchmarks: no hay evidencia publicada de rendimiento que respalde su uso en tareas reales.
- Configuracion incompleta: el `base_model_name_or_path` vacio obliga a indicar manualmente el modelo base al cargar el adaptador.

## Enlaces

- Repositorio del adaptador: https://huggingface.co/lorn666/sft_grpo_last5_121to125_inkling2mini_search_r1_policy
- Modelo base: https://huggingface.co/thinkingmachines/Inkling-2-Mini
- Dataset de rollouts del run RL: https://huggingface.co/datasets/lorn666/grpo_inkling2mini_search_r1_bs128_rollout500
- Snapshots de politica del run RL: https://huggingface.co/lorn666/grpo_inkling2mini_search_r1_bs128_policy
