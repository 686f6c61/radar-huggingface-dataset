# chomeed/mimicgen_threading_d0

## Resumen

`chomeed/mimicgen_threading_d0` es un repositorio de artefactos asociados al paper *Online Robot Policy Refinement via Dynamics–Value Decomposition* (DVD), aceptado en ICLR 2027, para la tarea Threading-D0 del benchmark MimicGen. No es un modelo de lenguaje, sino un paquete de modelos robotica de refuerzo: demos, una politica base de imitacion, un modelo de dinamica, modelos de valor, anotadores RoboMeter y politicas refinadas. Lo publica el usuario de Hugging Face `chomeed` y ocupa 24,7 GB en total.

El problema que resuelve es el refinamiento online de una politica de imitacion congelada mediante aprendizaje por refuerzo. DVD sustituye la funcion Q habitual por una puntuacion de chunks de acciones: un modelo de dinamica predice el siguiente estado latente a partir del chunk y un modelo de valor lo evalua. La politica base es un DiT (diffusion transformer) con flow matching que propone chunks de 8 acciones, entrenada 55.000 pasos sobre 1.000 demostraciones (224.508 frames a 20 Hz con dos camaras de 224x224).

Es relevante ahora porque permite reproducir un metodo de RL online sobre una politica imitada sin reentrenar el modelo base, usando predictores de estado latente sobre features congeladas de DINOv2-S/14 y modelos de valor inicializados con etiquetas de progreso de RoboMeter-4B. La ficha cubre tanto la politica base como los componentes de DVD.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Politica base: DiT (diffusion transformer) con flow matching; modelo de dinamica: transformer sobre features DINOv2-S/14; modelos de valor: ensemble de 3 redes con readout de atencion 4-query por camara |
| Parametros totales | no disponible (los artefactos no declaran conteo de parametros; RoboMeter-4B es el unico con tamano nominal en el nombre) |
| Parametros activos | no disponible (no es un modelo MoE) |
| Longitud de contexto | no aplica (no es un modelo de lenguaje); chunks de 8 acciones por decision |
| Tipos de cuantizacion | no disponible |
| Idiomas soportados | no disponible (no es un modelo de lenguaje) |
| Licencia | no disponible |
| Formato de pesos | safetensors, `.pt` (PyTorch), LeRobot dataset v3.0, LoRA adapter y modelo fusionado para RoboMeter |

## Arquitectura y entrenamiento

La politica base (`base_policy/`) es un DiT multi-tarea entrenado por imitacion (flow matching) sobre las 1.000 demostraciones durante 55.000 pasos, y propone chunks de 8 acciones. Sobre ella actua DVD: el modelo de dinamica (`dynamics/`) es un predictor transformer sobre features de parches DINOv2-S/14 congeladas de las dos camaras; dado un chunk de acciones, predice las features y la propiocepcion 8 pasos hacia delante. Los modelos de valor (`value/`) son ensembles de 3 redes con un readout de atencion de 4 queries por camara; hay variantes entrenadas con retornos Monte Carlo (`mc_return`) y con etiquetas de progreso de RoboMeter (`robometer_progress`, `robometer_progress_failure_cut`).

RoboMeter-4B se ajusta con LoRA durante 1.000 pasos para etiquetar el progreso de cada frame de rollout, con dos variantes: `failure_cut` (episodios fallidos recortados al punto de fallo irreversible) y `full_episodes`. Las politicas refinadas (`refined_policies/`) se producen con DICE-RL+DVD y DSRL+DVD; los checkpoints de seeds 43 y 44 corresponden a 600.000 pasos de entorno y el de seed 45 a 1.000.000. Los baselines Direct-Q usan solo la politica base.

## Capacidades

- Generacion de politicas de accion robótica en chunks de 8 pasos para la tarea Threading-D0.
- Refinamiento online con RL de una politica de imitacion congelada (metodo DVD).
- Prediccion de estado latente 8 pasos hacia delante (modelo de dinamica) sobre features DINOv2-S/14 y propiocepcion.
- Estimacion de valor/retorno y progreso de tarea por frame mediante RoboMeter-4B con LoRA.
- Soporte de dos evaluadores en las politicas refinadas: `dvd` y `q` (baseline Direct-Q).
- Multiplica variantes por seed (43, 44, 45) para reproducibilidad.
- no disponible: tool calling, function calling, capacidades de agente, multilingue, vision general (la vision es solo como entrada de camaras 224x224 en robótica).

## Casos de uso

- Reproduccion del paper DVD en Threading-D0: descargar los artefactos con `scripts/fetch_assets.sh --task threading_d0 --with refined` y ejecutar las politicas refinadas con los seeds documentados.
- Evaluacion de politicas robóticas antes y despues del refinamiento: comparar `base_policy/` frente a `refined_policies/` con los evaluadores `dvd` y `q`.
- Entrenamiento de modelos de valor sobre etiquetas de progreso: usar `robometer/` para etiquetar frames y ajustar `value/robometer_progress`.
- Estudio de ablaciones: sustituir `robometer_progress` por `mc_return` o `robometer_progress_failure_cut` para comparar inicializaciones.
- Analisis de fallos en rollouts: usar `rollouts/failure/` y `robometer_scores/predictions.parquet` para identificar puntos de fallo.
- Investigacion en RL offline/online con modelos de mundo: reutilizar `dynamics/wm_dinov2s14_ph_conv_168k_cont168k` para predecir estados en otros pipelines de chunking de acciones.
- Generacion de datos sinteticos de imitacion: emplear `demos/` (1.000 demos, 224.508 frames) como dataset LeRobot v3.0 para entrenar otras politicas base.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible. La model card menciona resultados en el paper (ICLR 2027) con checkpoints a 600k y 1M pasos de entorno, pero no incluye cifras.

## Requisitos de hardware

- VRAM para inferencia: no disponible especificamente; el repo pesa 24,7 GB y cada modelo RoboMeter ~9,4 GB (incluye adaptador y modelo fusionado), lo que exige GPU con memoria suficiente para cargar el modelo fusionado (estimacion por encima de 10 GB, sin dato oficial).
- Componentes pequenos (`dynamics/` 0,12 GB, `value/` 0,04 GB, `base_policy/` 1,00 GB) pueden caber en GPU de consumo tipo RTX 4090 segun su tamano, pero no se documenta VRAM minima.
- GPU recomendadas: no disponible; no se especifican A100, H100 ni otras.
- Opciones de despliegue: el repo utiliza LeRobot y scripts propios de `github.com/chomeed/dvd`; no se mencionan vLLM, llama.cpp, Ollama ni TGI.
- Latencia y throughput: no disponible.

## Comparativa con modelos similares

no disponible. No se proporcionan modelos comparables de la misma categoria en la informacion disponible.

## Limitaciones y advertencias

- Licencia no disponible: no puede asumirse uso comercial sin confirmacion del autor.
- No es un modelo de lenguaje: no debe evaluarse por capacidades generales de texto, idioma o cuantizacion.
- Alcance limitado a una unica tarea robotica (Threading-D0) dentro de MimicGen; no se documenta generalizacion a otras tareas.
- Los artefactos RoboMeter (~9,4 GB cada uno) elevan el consumo de almacenamiento y VRAM; no se documenta optimizacion de memoria.
- Se dependen de modelos externos no incluidos: encoders congelados DINOv2-S/14 y CLIP ViT-B/16, y la base RoboMeter-4B de sus lanzamientos originales.
- No se incluyen replay buffers ni checkpoints intermedios, lo que limita la reproduccion completa del entrenamiento.
- Riesgo de alucinacion no aplica de forma directa; en su lugar, existe riesgo de error de prediccion del modelo de dinamica y de etiquetado de progreso de RoboMeter.
- Sesgos: no disponibles.
- Restricciones de contexto/idioma: no disponibles.

## Enlaces

- Repositorio Hugging Face: https://huggingface.co/chomeed/mimicgen_threading_d0
- Codigo: https://github.com/chomeed/dvd
- Coleccion DVD: https://huggingface.co/collections/chomeed/dvd-6acf4093c7708d288bf0c223
- Paper: *Online Robot Policy Refinement via Dynamics–Value Decomposition* (DVD), ICLR 2027 (enlace no disponible)
