# Autism-Skill-Issue/pi05-lora-scale-dualar5-3cam-60fps-policy-2000

## Resumen

`Autism-Skill-Issue/pi05-lora-scale-dualar5-3cam-60fps-policy-2000` es un checkpoint de entrenamiento de OpenPI (step 2000) para robótica, construido sobre la arquitectura pi0.5 y ajustado mediante LoRA. Lo publica el usuario Autism-Skill-Issue en Hugging Face con la librería `openpi` y el pipeline `robotics`. El nombre del repositorio indica una política entrenada con tres cámaras a 60 fps, presumiblemente para una tarea o entorno denominado "scale-dualar5".

El modelo resuelve el problema de mapear observaciones visuales y de estado del robot a acciones de control (visión-lenguaje-acción, VLA), y su relevancia radica en que permite reproducir exactamente la política entrenada mediante el script `serve_policy.py` de OpenPI, siempre que se disponga de la configuración de entrenamiento correspondiente en un checkout local.

El repositorio ocupa 6,3 GB e incluye los pesos en `params/` y las estadísticas de normalización en `assets/`. No se ha publicado información sobre licencia, idiomas, número de parámetros ni datos de benchmarks.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | pi0.5 (visión-lenguaje-acción, según etiquetas del repo); detalles internos no disponibles |
| Parametros totales | no disponible |
| Parametros activos | no disponible |
| Longitud de contexto | no disponible |
| Tipos de cuantizacion | no disponible |
| Idiomas soportados | no disponible |
| Licencia | no disponible |
| Formato de pesos | no disponible (el repo contiene `params/` y `assets/`; tamaño total 6,3 GB) |

## Arquitectura y entrenamiento

El modelo se presenta como un checkpoint de OpenPI en el paso 2000, etiquetado como `pi0.5` y ajustado con LoRA (`pi05-lora-scale-dualar5-3cam-60fps-policy`). La nomenclatura sugiere una política de robótica que consume tres flujos de cámara a 60 fps y produce acciones de control, pero la model card no detalla la arquitectura interna, el número de tokens de entrenamiento, la composición del dataset ni si se aplicaron técnicas de RLHF o DPO.

La única información operativa disponible es el procedimiento de servicio: se requiere la configuración de entrenamiento `pi05-lora-scale-dualar5-3cam-60fps-policy` en un checkout local de OpenPI y ejecutar `scripts/serve_policy.py` con `policy:checkpoint`. Los pesos de inferencia están en `params/` y las estadísticas de normalización en `assets/`.

## Capacidades

- Generación de acciones de control robótico a partir de observaciones visuales (tres cámaras a 60 fps, según el nombre del repositorio).
- Integración con el ecosistema OpenPI mediante la librería `openpi` y el script `serve_policy.py`.
- Ajuste fino mediante LoRA sobre la base pi0.5.
- Capacidades de lenguaje, tool calling, agentes o multilingüismo: no disponibles en la información proporcionada.

## Casos de uso

- Control de un robot manipulador en una tarea concreta: el checkpoint se sirve con `serve_policy.py` y se conecta al bucle de control del robot para generar acciones a partir de las tres cámaras.
- Reproducción de experimentos de entrenamiento: al ser un checkpoint del paso 2000, permite comparar curvas de aprendizaje y validar la configuración `pi05-lora-scale-dualar5-3cam-60fps-policy`.
- Evaluación de políticas VLA en entornos simulados o reales: sirve como punto de partida para medir éxito de tarea antes de continuar el entrenamiento.
- Ajuste fino adicional con LoRA: al estar adaptado con LoRA, puede reentrenarse sobre datos propios manteniendo la base pi0.5.
- Investigación en visión-lenguaje-acción: útil para estudiar el efecto de la resolución temporal (60 fps) y del número de cámaras (tres) en el rendimiento de la política.
- Despliegue en laboratorio con hardware de inferencia local: el tamaño de 6,3 GB permite cargar el checkpoint en equipos con GPU de gama alta, aunque no se especifican requisitos.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la información disponible.

## Requisitos de hardware

- VRAM estimada para inferencia: no disponible; el repo ocupa 6,3 GB, por lo que se necesita al menos esa capacidad de almacenamiento y VRAM suficiente para cargar los pesos completos.
- GPU recomendadas: no disponible.
- Compatibilidad con GPU de consumo: no disponible.
- Opciones de despliegue: OpenPI (`scripts/serve_policy.py` con `policy:checkpoint`); no se mencionan vLLM, llama.cpp, Ollama ni TGI.
- Latencia y throughput: no disponibles.

## Comparativa con modelos similares

No disponible. La información proporcionada no incluye modelos comparables de la misma categoría (políticas VLA basadas en pi0.5 u OpenPI).

## Limitaciones y advertencias

- Licencia no disponible: no puede confirmarse si se permite uso comercial.
- Sin información sobre sesgos, riesgo de alucinación ni limitaciones de idioma.
- El checkpoint está ligado a una configuración de entrenamiento concreta (`pi05-lora-scale-dualar5-3cam-60fps-policy`); sin esa configuración en el checkout local de OpenPI no puede servirse.
- El nombre sugiere una tarea y un entorno específicos ("scale-dualar5", tres cámaras, 60 fps); su generalización a otras tareas o configuraciones de sensores no está documentada.
- Repositorio con 0 descargas y 0 likes: no hay evidencia de validación por la comunidad.
- No se especifican requisitos de hardware ni latencias, lo que dificulta planificar un despliegue en producción.

## Enlaces

- Hugging Face: https://huggingface.co/Autism-Skill-Issue/pi05-lora-scale-dualar5-3cam-60fps-policy-2000
- No se han encontrado otros enlaces (papers, blogs, repos o demos) en la información disponible.
