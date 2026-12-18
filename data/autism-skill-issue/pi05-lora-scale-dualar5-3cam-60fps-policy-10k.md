# Autism-Skill-Issue/pi05-lora-scale-dualar5-3cam-60fps-policy-10k

## Resumen

`Autism-Skill-Issue/pi05-lora-scale-dualar5-3cam-60fps-policy-10k` es un checkpoint de entrenamiento (paso 10.000) de OpenPI, la libreria de politica robotica de Physical Intelligence, basado en la arquitectura pi0.5 y publicado por el usuario Autism-Skill-Issue. El nombre del repositorio indica que se trata de un ajuste fino con LoRA sobre pi0.5, orientado a una politica de control con tres camaras a 60 fps y un esquema de escala dual (probablemente datos de dos brazos o dos escalas de accion), entrenado durante 10.000 pasos.

El modelo resuelve el problema de mapear observaciones visuales (tres flujos de camara) y estado del robot a acciones motoras continuas, es decir, es una politica visuomotora de tipo vision-language-action (VLA) para manipulacion robotica. Su relevancia es limitada fuera de ese nicho: el repositorio tiene 0 descargas y 0 likes, no incluye model card detallada ni licencia, y depende de una configuracion de entrenamiento concreta presente en un checkout local de OpenPI.

El tamano del repositorio es de 6,3 GB, lo que sugiere pesos en precision alta (posiblemente bfloat16 o float32) de un modelo base pi0.5 con adaptadores LoRA, aunque no se especifica el numero de parametros.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | pi0.5 (vision-language-action de OpenPI), ajuste fino con LoRA segun el nombre del repo |
| Parametros totales | no disponible |
| Parametros activos | no disponible |
| Longitud de contexto | no disponible |
| Tipos de cuantizacion | no disponible |
| Idiomas soportados | no disponible |
| Licencia | no disponible |
| Formato de pesos | pesos de OpenPI en el directorio `params/` (formato nativo de la libreria; no se indica safetensors ni GGUF) |

## Arquitectura y entrenamiento

El modelo pertenece a la familia pi0.5 de OpenPI, una arquitectura vision-language-action que combina un backbone de vision-lenguaje con un modulo de accion que genera comandos motores continuos a partir de observaciones visuales y de estado. Segun el nombre del repositorio, el entrenamiento se realizo con LoRA (adaptadores de bajo rango) sobre el modelo base pi0.5, con tres camaras de entrada a 60 fps y un esquema de "escala dual" (dualar5) cuyo significado exacto no se documenta.

El checkpoint corresponde al paso 10.000 de entrenamiento. No se especifican el numero de tokens, la composicion del dataset, ni si hubo etapas de RLHF o DPO; en modelos de robotica como este, el entrenamiento suele ser de imitacion supervisada sobre demostraciones, pero no se confirma en la informacion disponible. El repositorio incluye `assets/` con estadisticas de normalizacion necesarias para la inferencia, lo que indica que la politica depende de una normalizacion concreta de las observaciones y acciones del dataset de entrenamiento.

## Capacidades

- Generacion de acciones motoras continuas para control robotico a partir de observaciones visuales.
- Procesamiento de tres flujos de camara simultaneos (segun el nombre del repositorio, 3cam).
- Control a 60 fps (segun el nombre del repositorio).
- Inferencia mediante el servidor de politicas de OpenPI (`scripts/serve_policy.py`).
- Esquema de "escala dual" (dualar5) no documentado; probablemente referido a dos espacios de accion o dos brazos.
- No se documentan capacidades de generacion de texto, razonamiento, codigo, tool calling, agentes ni multilingueismo.

## Casos de uso

- Manipulacion robotica en laboratorio: el checkpoint puede servirse con `serve_policy.py` para ejecutar una politica entrenada sobre un entorno concreto con tres camaras a 60 fps, siempre que se disponga de la configuracion de entrenamiento `pi05-lora-scale-dualar5-3cam-60fps-policy`.
- Reproduccion de experimentos de ajuste fino con LoRA: util para comparar el efecto del paso 10.000 frente a otros checkpoints de la misma serie.
- Investigacion en vision-language-action: sirve como punto de partida para estudiar el comportamiento de pi0.5 con adaptadores LoRA en tareas de control visuomotor.
- Evaluacion de politicas en simulacion o en banco de pruebas: el checkpoint puede cargarse en un pipeline de evaluacion de OpenPI para medir tasas de exito en la tarea de entrenamiento.
- Desarrollo de pipelines de robotica con OpenPI: ejemplo practico de integracion de un checkpoint con estadisticas de normalizacion en `assets/`.
- Base para reentrenamiento o continuacion del ajuste: al ser un checkpoint intermedio (paso 10.000), puede reanudarse el entrenamiento si se dispone del dataset y la configuracion originales.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible.

## Requisitos de hardware

- VRAM estimada para inferencia: no disponible; el repositorio ocupa 6,3 GB, lo que da una cota inferior aproximada del espacio en disco necesario para los pesos.
- GPU recomendadas: no disponible.
- Compatibilidad con GPU de consumo: no disponible.
- Opciones de despliegue: servidor de politicas de OpenPI (`uv run scripts/serve_policy.py policy:checkpoint --policy.config=... --policy.dir=...`). No se documenta soporte para vLLM, llama.cpp, Ollama ni TGI.
- Latencia y throughput estimados: no disponibles; el nombre del repositorio indica 60 fps como frecuencia de control, pero no se confirma el rendimiento real de inferencia.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Rendimiento | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| pi05-lora-scale-dualar5-3cam-60fps-policy-10k | no disponible | no disponible | no disponible | no disponible | Hugging Face (0 descargas) |
| pi0.5 base (OpenPI) | no disponible | no disponible | no disponible | no disponible en esta ficha | Repositorio OpenPI |
| Alternativas VLA de robotica (p. ej. OpenVLA, RT-2) | no disponible | no disponible | no disponible | no disponible en esta ficha | no disponible |

No se dispone de datos suficientes para una comparativa cuantitativa fiable.

## Limitaciones y advertencias

- Licencia no disponible: no se puede confirmar si el uso comercial esta permitido.
- Dependencia de una configuracion de entrenamiento concreta (`pi05-lora-scale-dualar5-3cam-60fps-policy`) presente en un checkout local de OpenPI; sin ella, la politica no puede servirse.
- Dependencia de las estadisticas de normalizacion en `assets/`; usarlo con otras observaciones o acciones puede degradar el rendimiento.
- Modelo altamente especializado en una tarea y un entorno concretos; no es un modelo de proposito general.
- Sin model card detallada: se desconocen datos de entrenamiento, sesgos y evaluacion.
- Repositorio con 0 descargas y 0 likes; no hay evidencia de validacion por parte de la comunidad.
- Riesgo de sobreajuste al dataset de demostraciones y de fallo fuera de la distribucion de entrenamiento.
- No se documentan capacidades de texto, razonamiento ni multilingueismo.

## Enlaces

- Hugging Face: https://huggingface.co/Autism-Skill-Issue/pi05-lora-scale-dualar5-3cam-60fps-policy-10k
- Repositorio OpenPI (referenciado en la model card, sin URL explicita): no disponible
