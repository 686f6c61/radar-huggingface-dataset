# Autism-Skill-Issue/pi05-lora-scale-dualar5-3cam-60fps-policy-20k

## Resumen

`Autism-Skill-Issue/pi05-lora-scale-dualar5-3cam-60fps-policy-20k` es un checkpoint de entrenamiento de OpenPI (step 19999) basado en la política robótica pi0.5, ajustada mediante LoRA sobre el modelo base. Lo publica el usuario Autism-Skill-Issue en Hugging Face, con la librería `openpi` y el pipeline `robotics`. El nombre del repositorio sugiere una política entrenada con tres cámaras a 60 fps ("3cam-60fps") y un ajuste LoRA ("lora-scale-dualar5"), aunque el autor no documenta estos detalles en la model card.

El repositorio contiene los pesos de inferencia en `params/` y las estadísticas de normalización en `assets/`, con un tamaño total de 6,3 GB. El modelo no está pensado para generación de texto, sino para control robótico: recibe observaciones (presumiblemente imágenes de varias cámaras) y produce acciones. Es relevante como ejemplo de política robótica de código abierto entrenada con OpenPI, pero su documentación es mínima y no se han publicado benchmarks ni especificaciones detalladas.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Política robótica pi0.5 (OpenPI); detalles internos no disponibles |
| Parametros totales | No disponible (repo de 6,3 GB, incluye pesos y estadísticas) |
| Parametros activos | No disponible |
| Longitud de contexto | No disponible (no aplica como modelo de lenguaje) |
| Tipos de cuantizacion | No disponible |
| Idiomas soportados | No disponible |
| Licencia | No disponible |
| Formato de pesos | Pesos de OpenPI en `params/` (formato concreto no especificado) |

## Arquitectura y entrenamiento

El checkpoint pertenece a la familia pi0.5 de OpenPI, un stack de políticas robóticas viso-motoras que combinan un modelo base preentrenado con un adaptador LoRA. El nombre del repositorio indica un ajuste LoRA ("lora-scale-dualar5") sobre una configuración de tres cámaras a 60 fps ("3cam-60fps"), entrenada hasta el step 19999. No se dispone de información sobre el número de tokens o frames de entrenamiento, la composición del dataset, la tarea robótica concreta ni si se aplicaron técnicas de RL o DPO.

La model card no describe innovaciones técnicas adicionales. El repositorio incluye `assets/` con estadísticas de normalización, necesarias para preprocesar las observaciones en inferencia. Para servir el modelo es obligatorio disponer de la configuración de entrenamiento correspondiente (`pi05-lora-scale-dualar5-3cam-60fps-policy`) en un checkout local de OpenPI.

## Capacidades

- Control robótico viso-motor: genera acciones a partir de observaciones, presumiblemente imágenes de tres cámaras a 60 fps.
- Ajuste LoRA: el nombre indica que se trata de un adaptador de bajo rango sobre el modelo base pi0.5.
- Inferencia mediante `scripts/serve_policy.py` de OpenPI.
- No se documentan capacidades de generación de texto, razonamiento, código, matemáticas, visión general, tool calling, agentes ni multilingüismo.
- No se documenta ningún modo especial (thinking, audio, etc.).

## Casos de uso

- Investigación en políticas robóticas: servir el checkpoint con OpenPI para reproducir o evaluar el entrenamiento en un entorno simulado o real con tres cámaras a 60 fps.
- Fine-tuning continuado: partir de este checkpoint (step 19999) como inicialización para nuevas tareas robóticas mediante LoRA.
- Comparación de configuraciones: usar este repositorio como referencia de una configuración "3cam-60fps" frente a otras variantes del mismo autor o de la comunidad OpenPI.
- Integración en pipelines de robótica: desplegar la política con `serve_policy.py` y conectarla a un bucle de control que consuma observaciones de cámaras y emita acciones.
- Evaluación de adaptadores LoRA: analizar el efecto de un ajuste LoRA de bajo rango sobre pi0.5 en una tarea concreta.
- Reproducibilidad de experimentos: descargar el checkpoint y las estadísticas de normalización para replicar resultados de entrenamiento en un entorno OpenPI.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible.

## Requisitos de hardware

- VRAM estimada para inferencia: no disponible. El repositorio ocupa 6,3 GB, pero no se especifica el tamaño del modelo base ni el del adaptador LoRA.
- GPU recomendadas: no disponible.
- Compatibilidad con GPU de consumo: no disponible.
- Opciones de despliegue: OpenPI (`scripts/serve_policy.py`) con `uv run`; no se documentan vLLM, llama.cpp, Ollama ni TGI (no aplican a este tipo de política).
- Latencia y throughput: no disponible. El nombre indica 60 fps en la configuración de entrenamiento, pero no se confirma el rendimiento en inferencia.

## Comparativa con modelos similares

No se dispone de información suficiente para comparar este checkpoint con alternativas concretas. Como referencia de categoría, pertenece al ecosistema OpenPI (políticas pi0.5), pero no se han publicado datos de parámetros, contexto, rendimiento ni licencia que permitan una comparativa rigurosa.

| Modelo | Parametros | Contexto | Rendimiento | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| pi05-lora-scale-dualar5-3cam-60fps-policy-20k | No disponible | No aplica | No disponible | No disponible | Hugging Face (repo público) |
| Alternativas OpenPI / pi0.5 | No disponible | No aplica | No disponible | No disponible | No disponible |

## Limitaciones y advertencias

- La model card es mínima: no documenta licencia, idiomas, parámetros, dataset ni benchmarks.
- La licencia no está especificada, por lo que el uso comercial es incierto y requiere contactar con el autor.
- El nombre del repositorio sugiere una tarea y configuración concretas ("dualar5", "3cam-60fps"), pero no hay documentación que lo confirme.
- Requiere la configuración de entrenamiento `pi05-lora-scale-dualar5-3cam-60fps-policy` en un checkout local de OpenPI; sin ella no se puede servir el modelo.
- El checkpoint corresponde al step 19999 de un entrenamiento; no se indica si es el mejor checkpoint o el final.
- No hay evidencia de evaluación en entornos reales ni de robustez ante distribuciones distintas a la de entrenamiento.
- Riesgo de alucinación no aplica en el sentido de modelos de lenguaje, pero sí existe riesgo de acciones incorrectas en robótica si las observaciones difieren de las de entrenamiento.
- Repositorio con 0 descargas y 0 likes en el momento de la consulta: sin validación comunitaria.

## Enlaces

- Hugging Face: https://huggingface.co/Autism-Skill-Issue/pi05-lora-scale-dualar5-3cam-60fps-policy-20k
- OpenPI (repositorio del stack): no disponible en la información proporcionada.
- Paper o blog del modelo: no disponible en la información proporcionada.
- Demos: no disponible en la información proporcionada.
