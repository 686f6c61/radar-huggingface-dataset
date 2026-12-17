# Autism-Skill-Issue/pi05-lora-scale-dualar5-3cam-60fps-policy-stage-one-10-20000

## Resumen

Checkpoint de entrenamiento de OpenPI (step 20000) correspondiente a una política de robótica basada en pi0.5, publicada por el usuario Autism-Skill-Issue. El nombre del repositorio indica una variante con adaptadores LoRA ("lora"), un conjunto de datos o configuración denominado "scale-dualar5", entrada de tres cámaras ("3cam") a 60 fps y una política de "stage-one". Se trata de un artefacto de entrenamiento, no de un modelo fundacional publicado con documentación completa.

El repositorio contiene únicamente los pesos de inferencia (`params/`) y las estadísticas de normalización (`assets/`), con un tamaño total de 6,3 GB. La model card se limita a indicar el contenido, el comando de descarga con `hf download` y el comando de servicio mediante `scripts/serve_policy.py` de OpenPI, que requiere la configuración de entrenamiento coincidente (`pi05-lora-scale-dualar5-3cam-60fps-policy`) en un checkout local de openpi.

Su relevancia es acotada: sirve como ejemplo de checkpoint de una política robótica pi0.5 ajustada con LoRA y lista para servir con el stack OpenPI, pero carece de información pública sobre datos de entrenamiento, licencia, idiomas o evaluación.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | pi0.5 (política robótica de OpenPI); detalles de la arquitectura base no disponibles |
| Parametros totales | no disponible |
| Parametros activos | no disponible |
| Longitud de contexto | no disponible |
| Tipos de cuantizacion | no disponible |
| Idiomas soportados | no disponible |
| Licencia | no disponible |
| Formato de pesos | pesos de inferencia en `params/` (formato concreto no especificado) y estadísticas de normalización en `assets/` |
| Libreria | openpi |
| Pipeline | robotics |
| Tamano del repositorio | 6,3 GB |
| Step de entrenamiento | 20000 |
| Entradas declaradas en el nombre | 3 cámaras, 60 fps |
| Metodo de ajuste | LoRA (según el nombre del repositorio) |

## Arquitectura y entrenamiento

El modelo se identifica con la familia pi0.5 y la librería openpi, orientada a políticas de robótica (visión-lenguaje-acción). El nombre del checkpoint sugiere un ajuste mediante LoRA sobre la política base, con una configuración de entrenamiento llamada `pi05-lora-scale-dualar5-3cam-60fps-policy` y una etapa "stage-one". No se proporcionan detalles sobre el número de tokens, la composición del dataset, el uso de RLHF/DPO ni innovaciones técnicas concretas.

La model card no documenta hiperparámetros de LoRA (rango, alpha, módulos objetivo), la resolución de las cámaras, la frecuencia de control ni la tarea robótica específica. Toda la información de entrenamiento queda fuera del repositorio y depende de la configuración local de openpi.

## Capacidades

- Política de robótica para inferencia mediante OpenPI (`scripts/serve_policy.py`).
- Entrada multimodal con tres cámaras a 60 fps, según el nombre del repositorio.
- Ajuste mediante LoRA sobre la política pi0.5 base, según el nombre del repositorio.
- Generación de acciones para control robótico (capacidad implícita de una política pi0.5; no documentada en la model card).
- Soporte de tool calling / function calling: no disponible.
- Soporte de agentes y razonamiento multi-paso: no disponible.
- Capacidades multilingües: no disponible.
- Capacidades especiales (modo thinking, visión, audio): no disponible.

## Casos de uso

- Despliegue de una política robótica entrenada: servir el checkpoint con `scripts/serve_policy.py` y la configuración `pi05-lora-scale-dualar5-3cam-60fps-policy` para ejecutar la política en un entorno de robótica con tres cámaras a 60 fps.
- Reproducción de experimentos de ajuste LoRA: usar el checkpoint como referencia del step 20000 de una etapa de entrenamiento concreta y comparar con checkpoints intermedios.
- Evaluación de políticas pi0.5 ajustadas: cargar `params/` y `assets/` en openpi para medir el rendimiento de la política en la tarea "scale-dualar5".
- Integración en pipelines de robótica simulada: emplear el checkpoint en entornos de simulación compatibles con OpenPI antes de pasar a hardware real.
- Estudio de normalización de observaciones: reutilizar las estadísticas de `assets/` para analizar la distribución de entradas de tres cámaras a 60 fps.
- Base para ajuste adicional: partir de este checkpoint LoRA como inicialización para nuevas etapas de entrenamiento en openpi.
- Referencia de formato de artefactos OpenPI: ejemplo de estructura `params/` + `assets/` para publicar checkpoints de entrenamiento.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible.

## Requisitos de hardware

- VRAM estimada para inferencia: no disponible; el repositorio ocupa 6,3 GB, lo que da una cota inferior del espacio en disco necesario.
- GPU recomendadas: no disponible.
- Compatibilidad con GPU de consumo: no disponible.
- Opciones de despliegue: OpenPI (`scripts/serve_policy.py policy:checkpoint` con `--policy.config` y `--policy.dir`). No se documentan vLLM, llama.cpp, Ollama ni TGI.
- Latencia y throughput estimados: no disponible.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Rendimiento | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| pi05-lora-scale-dualar5-3cam-60fps-policy-stage-one-10-20000 | no disponible | no disponible | no disponible | no disponible | Hugging Face (0 descargas, 0 likes) |
| Política pi0.5 base (OpenPI) | no disponible | no disponible | no disponible | no disponible | no disponible en la información proporcionada |
| Otros checkpoints de políticas robóticas OpenPI | no disponible | no disponible | no disponible | no disponible | no disponible en la información proporcionada |

No se dispone de datos suficientes para una comparativa cuantitativa con alternativas de la misma categoría.

## Limitaciones y advertencias

- La model card no documenta licencia; no se puede asumir uso comercial permitido.
- No hay información sobre sesgos, alucinación ni comportamiento fuera de la tarea entrenada.
- El checkpoint está ligado a una configuración de entrenamiento específica (`pi05-lora-scale-dualar5-3cam-60fps-policy`); sin esa configuración en el checkout local de openpi no se puede servir.
- El repositorio contiene solo pesos y estadísticas de normalización; no incluye código, dataset ni configuración.
- Al ser un checkpoint de step 20000 de una etapa "stage-one", puede no representar el modelo final ni estar convergido.
- Sin métricas de evaluación publicadas, no es posible validar su rendimiento en producción.
- El número de descargas y likes es 0, lo que indica ausencia de validación comunitaria.
- No se especifican idiomas soportados ni capacidades de texto general; el uso previsto es robótico.

## Enlaces

- Hugging Face: https://huggingface.co/Autism-Skill-Issue/pi05-lora-scale-dualar5-3cam-60fps-policy-stage-one-10-20000
- Repositorio OpenPI (referenciado en la model card, sin URL explícita): no disponible
- Paper, blog, demo o repositorio adicional: no disponible
