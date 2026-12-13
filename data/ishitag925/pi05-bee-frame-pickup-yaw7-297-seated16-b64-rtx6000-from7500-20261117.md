# ishitag925/pi05-bee-frame-pickup-yaw7-297-seated16-b64-rtx6000-from7500-20261117

## Resumen

Pi0.5 bee-frame pickup es un checkpoint de ajuste fino (finetuning) del modelo de robotica pi0.5 de Physical Intelligence, publicado por el usuario ishitag925 en Hugging Face. Se trata de una politica visomotora (vision-language-action, VLA) entrenada para una tarea concreta de manipulacion robotica: la recogida de un marco de colmena (bee frame) con un brazo Piper-X, con siete acciones absolutas de articulacion y pinza. El modelo parte del checkpoint 7500 de una ejecucion anterior y continua el entrenamiento hasta el paso 50000 sobre una estacion de trabajo con GPU RTX PRO 6000.

Este repositorio es un artefacto de investigacion mas que un modelo de proposito general: no incluye evaluacion en split de validacion, la licencia no esta declarada y el unico idioma de "entrada" es la senal visual y de estado del robot. Su interes es documental y practico para quien quiera reproducir o reutilizar el pipeline de entrenamiento de pi0.5 con OpenPI sobre un dataset LeRobot concreto de 297 episodios y 413.637 frames.

La relevancia actual viene de que pi0.5 es una de las arquitecturas VLA de referencia en robotica open source, y este checkpoint muestra el flujo completo de ajuste fino con FSDP, batch global 64 y horizonte de accion 50 sobre hardware de gama profesional (no solo A100/H100). El tamano del repositorio (958 GB) refleja que se publican pesos de politica y activos de normalizacion cada 500 pasos, no un unico fichero compacto.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | pi0.5 (vision-language-action, VLA) implementada en OpenPI |
| Parametros totales | no disponible |
| Parametros activos | no disponible |
| Longitud de contexto | no disponible |
| Tipos de cuantizacion | no disponible (pesos publicados sin cuantizar segun la model card) |
| Idiomas soportados | no disponibles (entrada multimodal: camaras RGB y estado de articulaciones) |
| Licencia | no disponible |
| Formato de pesos | parametros y activos de normalizacion bajo `checkpoints/STEP/params` y `checkpoints/STEP/assets` (formato nativo OpenPI; no se indica safetensors ni GGUF) |

## Arquitectura y entrenamiento

El modelo es un ajuste fino completo de pi0.5 con la receta original: entrenamiento completo (no solo cabeza), batch global 64, microbatch 64, dos GPU con FSDP, horizonte de accion 50, EMA desactivado y objetivo de 50.000 pasos. El schedule de learning rate es coseno con decaimiento de 5e-5 a 5e-6 durante 30.000 pasos absolutos y luego constante en 5e-6. La implementacion corresponde a la revision `215abfb217dbac7d5f1273282331b9b1866c0479` de Physical Intelligence OpenPI.

El checkpoint se inicializa desde el paso 7500 de la ejecucion anterior (revision `871530146c382749703fb3d6c7045cdd8178cabf`), pero los momentos de AdamW y la correccion de sesgo se reinician porque el checkpoint de origen solo contenia pesos de politica y activos de normalizacion, no estado del optimizador. El dataset es `ishitag925/bee-frame-pickup-yaw7-297-seated16-lerobot`, fijado al commit `c0113780504cc1b2bdd006dad96f4d1571eb9aeb`, con 297 episodios y 413.637 frames. Se usan camaras RGB trasera y de muneca derecha, con siete acciones absolutas de articulacion y pinza. No hay split de evaluacion reservado.

## Capacidades

- Generacion de acciones de robot (policy) para una tarea especifica de recogida de marco de colmena con brazo Piper-X.
- Percepcion visomotora a partir de dos camaras RGB (trasera y muneca derecha).
- Prediccion de siete acciones absolutas de articulacion y pinza con horizonte de accion 50.
- Control de manipulacion de objeto unico en un entorno y configuracion fijos.
- No se documentan capacidades de tool calling, function calling, agentes multi-paso, razonamiento textual ni multilingue.
- No se documenta modo thinking, vision general, audio ni generacion de texto libre.

## Casos de uso

- Reproduccion de experimentos de ajuste fino pi0.5: el repositorio permite reanudar o comparar el entrenamiento desde el paso 7500 con la misma receta (FSDP, batch 64, horizonte 50) en hardware RTX PRO 6000.
- Investigacion en VLA para manipulacion de objetos rigidos: sirve como caso de estudio de una politica entrenada con 297 episodios y 413.637 frames sobre una tarea de pick-up con orientacion (yaw7) y postura sentada (seated16).
- Benchmark interno de pipelines OpenPI: util para validar el flujo de publicacion de checkpoints cada 500 pasos con activos de normalizacion emparejados.
- Docencia y formacion en robotica de imitacion: ejemplo real de dataset LeRobot y de configuracion de entrenamiento multi-GPU con FSDP.
- Base para transferencia a tareas similares de recogida: al ser un ajuste fino completo, puede servir de inicializacion para variantes de la misma celula robotica.
- Auditoria de trazabilidad de experimentos: el registro de procedencia por checkpoint permite reconstruir la cadena de inicializacion (paso 7500, revision concreta) y el dataset fijado por commit.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible. La model card indica explicitamente que no existe split de evaluacion reservado y que la perdida de entrenamiento no establece el exito de la politica.

## Requisitos de hardware

- Entrenamiento original: dos GPU con FSDP, batch global 64 y microbatch 64; la continuacion se ejecuto en una estacion RTX PRO 6000.
- VRAM estimada para inferencia: no disponible (no se publican parametros totales ni requisitos de memoria).
- GPU recomendadas: no disponibles; el unico dato es el uso de RTX PRO 6000 para entrenamiento.
- Compatibilidad con GPU de consumo: no disponible.
- Opciones de despliegue: libreria openpi; no se documentan vLLM, llama.cpp, Ollama ni TGI (no aplicables a una politica VLA de robotica).
- Latencia y throughput: no disponibles.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Rendimiento | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| pi0.5 bee-frame pickup (este) | no disponible | no disponible | sin benchmarks publicados | no disponible | Hugging Face, repo de 958 GB |
| pi0.5 base (Physical Intelligence) | no disponible en la informacion | no disponible | no disponible | no disponible | no disponible en la informacion |
| Alternativas VLA (p. ej. OpenVLA, RT-2) | no disponible en la informacion | no disponible | no disponible | no disponible | no disponible en la informacion |

No se dispone de datos suficientes en la informacion proporcionada para establecer una comparativa cuantitativa fiable con modelos de la misma categoria.

## Limitaciones y advertencias

- Ausencia de evaluacion: no hay split de validacion ni metricas de exito de la politica; la perdida de entrenamiento no es indicador de rendimiento real.
- Especializacion extrema: entrenado para una unica tarea (recogida de marco de colmena) con un brazo Piper-X y una configuracion de camaras concreta; no generaliza a otras tareas sin nuevo ajuste.
- Reinicio del optimizador: los momentos de AdamW y la correccion de sesgo se reiniciaron en el paso 7500, lo que puede afectar a la trayectoria de entrenamiento respecto a una ejecucion ininterrumpida.
- Licencia no declarada: no se puede asumir uso comercial; es necesario contactar con el autor.
- Idiomas: no aplica generacion de texto; la "entrada" es visual y de estado articular.
- Riesgo de sobreajuste al dataset de 297 episodios y a las condiciones de iluminacion, fondo y posicion de la celula de entrenamiento.
- Repositorio de gran tamano (958 GB) con multiples checkpoints; conviene descargar solo el paso deseado.
- Sesgos conocidos: no documentados; en robotica de imitacion suelen aparecer sesgos hacia las trayectorias y objetos del dataset.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/ishitag925/pi05-bee-frame-pickup-yaw7-297-seated16-b64-rtx6000-from7500-20261117
- Modelo base (ejecucion original): https://huggingface.co/ishitag925/pi05-bee-frame-pickup-yaw7-297-seated16-b64-mit-20261116
- Dataset: https://huggingface.co/datasets/ishitag925/bee-frame-pickup-yaw7-297-seated16-lerobot
- Implementacion OpenPI (Physical Intelligence), revision citada: `215abfb217dbac7d5f1273282331b9b1866c0479` (repositorio OpenPI de Physical Intelligence)
- No se han encontrado en la informacion proporcionada papers, blogs, demos ni repositorios adicionales.
