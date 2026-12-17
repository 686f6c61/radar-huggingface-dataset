# Autism-Skill-Issue/pi05-lora-scale-dualar5-3cam-60fps-policy-4000

## Resumen

`Autism-Skill-Issue/pi05-lora-scale-dualar5-3cam-60fps-policy-4000` es un checkpoint de entrenamiento de la librería OpenPI, correspondiente al paso 3999 de un ajuste fino con LoRA sobre el modelo `pi0.5` (pi0.5) para robótica. Lo publica el usuario Autism-Skill-Issue y su nombre sugiere un entrenamiento con tres cámaras a 60 fps y un esquema de escalado con LoRA, aunque la model card no detalla la configuración exacta.

El modelo resuelve el problema de obtener políticas de control robótico (visión-lenguaje-acción) adaptadas a una tarea concreta mediante ajuste fino eficiente en parámetros. Es relevante porque OpenPI es el framework de Physical Intelligence para modelos de política robótica de tipo vision-language-action (VLA), y este repositorio ofrece pesos listos para servir con `serve_policy.py` junto con las estadísticas de normalización necesarias.

El repositorio ocupa 6,3 GB y contiene los directorios `params/` (pesos de inferencia) y `assets/` (estadísticas de normalización). No hay información pública sobre licencia, idiomas ni resultados de evaluación.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Política robótica vision-language-action (VLA) basada en pi0.5; ajuste fino con LoRA (según el nombre del checkpoint) |
| Parametros totales | no disponible |
| Parametros activos | no disponible |
| Longitud de contexto | no disponible |
| Tipos de cuantizacion | no disponible |
| Idiomas soportados | no disponible |
| Licencia | no disponible |
| Formato de pesos | Pesos de OpenPI en `params/` (formato nativo de la librería `openpi`; no se especifica safetensors ni GGUF) |

## Arquitectura y entrenamiento

La model card indica únicamente que se trata de un checkpoint de entrenamiento de OpenPI en el paso 3999, con etiquetas `robotics`, `openpi` y `pi0.5`. El nombre del repositorio sugiere un ajuste fino con LoRA sobre el modelo base pi0.5, con entrada de tres cámaras a 60 fps y un esquema de escalado ("scale-dualar5"), pero no se proporciona información sobre la arquitectura interna, el número de tokens de entrenamiento, la composición del dataset ni si se empleó RLHF o DPO.

Tampoco se documentan innovaciones técnicas específicas más allá de lo que implica el framework OpenPI y el modelo pi0.5. El checkpoint incluye las estadísticas de normalización en `assets/`, necesarias para la inferencia, y requiere la configuración de entrenamiento correspondiente (`pi05-lora-scale-dualar5-3cam-60fps-policy`) en un checkout local de openpi para poder servirse.

## Capacidades

- Generación de acciones de control robótico a partir de observaciones visuales (tres cámaras, según el nombre del checkpoint) y, presumiblemente, instrucciones de lenguaje, dado que pi0.5 es un modelo VLA.
- Inferencia de políticas mediante el script `serve_policy.py` de OpenPI.
- Ajuste fino eficiente en parámetros mediante LoRA (según el nombre del repositorio).
- No se documentan capacidades de tool calling, agentes, razonamiento multi-paso, multilingüismo ni modos especiales (thinking, audio, etc.).

## Casos de uso

- Control de un brazo robótico en una tarea de manipulación concreta: el checkpoint se serviría con `serve_policy.py` y las estadísticas de normalización de `assets/` para generar acciones a partir de las tres cámaras a 60 fps, siempre que se disponga de la configuración de entrenamiento correspondiente.
- Investigación en ajuste fino eficiente de modelos VLA: el repositorio sirve como referencia de un entrenamiento LoRA sobre pi0.5 con una configuración de tres cámaras y 60 fps, útil para reproducir o comparar experimentos en OpenPI.
- Evaluación de políticas robóticas en entornos simulados o reales: los pesos del paso 3999 permiten medir el rendimiento de la política entrenada antes de continuar el entrenamiento o desplegarla en un entorno controlado.
- Integración en pipelines de robótica basados en OpenPI: el checkpoint se descarga con `hf download` y se sirve con la librería `openpi`, por lo que encaja en flujos de trabajo existentes de Physical Intelligence.
- Prototipado de aplicaciones de visión-lenguaje-acción: como punto de partida para experimentar con políticas VLA en tareas de manipulación con múltiples cámaras.
- Reproducción de experimentos de escalado con LoRA: el nombre "scale-dualar5" sugiere un estudio de escalado que podría reutilizarse para comparar configuraciones de entrenamiento.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible.

## Requisitos de hardware

- VRAM estimada para inferencia: no disponible. El repositorio ocupa 6,3 GB, lo que da una cota inferior aproximada del espacio en disco necesario, pero no se especifica el consumo de VRAM.
- GPU recomendadas: no disponible.
- Compatibilidad con GPU de consumo: no disponible.
- Opciones de despliegue: `serve_policy.py` de OpenPI (requiere un checkout local de openpi con la configuración `pi05-lora-scale-dualar5-3cam-60fps-policy`). No se documentan vLLM, llama.cpp, Ollama ni TGI.
- Latencia y throughput estimados: no disponible.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Rendimiento | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| pi05-lora-scale-dualar5-3cam-60fps-policy-4000 | no disponible | no disponible | no disponible | no disponible | Hugging Face (OpenPI) |
| pi0.5 (modelo base de Physical Intelligence) | no disponible | no disponible | no disponible | no disponible | no disponible en la información proporcionada |
| Otros checkpoints de OpenPI | no disponible | no disponible | no disponible | no disponible | no disponible en la información proporcionada |

No se dispone de datos suficientes para una comparativa cuantitativa con alternativas de la misma categoría.

## Limitaciones y advertencias

- La model card no documenta sesgos, riesgos de alucinación ni limitaciones de idioma o contexto.
- La licencia no está disponible, por lo que no se puede confirmar si se permite el uso comercial.
- El checkpoint requiere la configuración de entrenamiento `pi05-lora-scale-dualar5-3cam-60fps-policy` en un checkout local de openpi; sin ella, el script de servicio no funcionará.
- Al ser un checkpoint de paso 3999 de un entrenamiento concreto, su rendimiento está ligado a la tarea y al entorno de entrenamiento; no hay garantías de generalización a otras tareas o robots.
- El repositorio tiene 0 descargas y 0 likes, y no hay documentación adicional sobre su procedencia o validación.
- No se especifica el formato exacto de los pesos ni los requisitos de hardware, lo que dificulta planificar el despliegue en producción.

## Enlaces

- Hugging Face: https://huggingface.co/Autism-Skill-Issue/pi05-lora-scale-dualar5-3cam-60fps-policy-4000
- No se han encontrado otros enlaces (papers, blogs, repos, demos) en la información proporcionada.
