# Autism-Skill-Issue/pi05-lora-scale-dualar5-3cam-60fps-policy-stage-one-10-30000

## Resumen

Checkpoint de entrenamiento de OpenPI (step 30000) para una política robótica basada en pi0.5, un modelo de visión-lenguaje-acción (VLA) orientado a control robótico. Lo publica el usuario Autism-Skill-Issue en Hugging Face bajo la librería openpi, con tags de robotics y pi0.5. El nombre del repositorio indica que se trata de un ajuste LoRA sobre pi0.5, entrenado con tres cámaras a 60 fps y una escala concreta de dual-arm ("dualar5"), en una fase "stage-one" de entrenamiento.

El problema que resuelve es el de generar acciones de robot (trayectorias de control) a partir de observaciones visuales y de instrucciones, dentro del ecosistema OpenPI. Es relevante para desarrolladores e investigadores en robótica que quieran reproducir o continuar un entrenamiento de política pi0.5 con una configuración específica de cámaras y frecuencia.

No se dispone de información sobre arquitectura detallada, número de parámetros, longitud de contexto, licencia ni idiomas en la información proporcionada. El tamaño del repositorio es de 6,3 GB, lo que incluye pesos y estadísticas de normalización.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | pi0.5 (visión-lenguaje-acción, según tags; detalle no disponible) |
| Parametros totales | no disponible |
| Parametros activos | no disponible |
| Longitud de contexto | no disponible |
| Tipos de cuantizacion | no disponible |
| Idiomas soportados | no disponible |
| Licencia | no disponible |
| Formato de pesos | pesos en directorio `params/` (formato concreto no disponible) |

## Arquitectura y entrenamiento

El modelo se presenta como un checkpoint de OpenPI basado en pi0.5, con ajuste LoRA (según el nombre del repositorio: "pi05-lora"). El sufijo del nombre indica una configuración de tres cámaras ("3cam") a 60 fps, una escala "dualar5" y una fase "stage-one" con paso de entrenamiento 30000. El repositorio contiene dos directorios: `params/` con los pesos de inferencia y `assets/` con estadísticas de normalización.

No se han proporcionado detalles sobre el número de tokens de entrenamiento, la composición del dataset, el uso de RLHF/DPO ni innovaciones técnicas específicas. El tamaño del repositorio (6,3 GB) sugiere que los pesos incluyen el modelo base o adaptadores LoRA junto con los assets, pero no se especifica la distribución exacta.

## Capacidades

- Generación de acciones robóticas a partir de observaciones visuales (tres cámaras a 60 fps según la configuración del nombre).
- Control de política para robots, orientado a tareas de manipulación (según tags de robotics).
- Integración con el ecosistema OpenPI mediante `serve_policy.py`.
- Capacidades de visión-lenguaje-acción propias de pi0.5 (detalle no disponible).
- Soporte de tool calling, agentes, razonamiento multi-paso y multilingüismo: no disponible en la información proporcionada.

## Casos de uso

- Investigación en robótica de manipulación: el checkpoint permite reproducir o continuar el entrenamiento de una política pi0.5 con configuración de tres cámaras y 60 fps, sirviendo como punto de partida para experimentos de control.
- Evaluación de políticas VLA en entornos simulados o reales: al cargar los pesos con `serve_policy.py` y la configuración `pi05-lora-scale-dualar5-3cam-60fps-policy`, se puede desplegar la política para medir su comportamiento en tareas de manipulación.
- Ajuste fino continuado (fine-tuning): al ser un checkpoint intermedio (step 30000), es adecuado para reanudar entrenamientos o aplicar ajustes adicionales sobre la configuración LoRA.
- Benchmarking de configuraciones de cámara y frecuencia: la configuración de tres cámaras a 60 fps permite comparar el efecto de la resolución temporal en el rendimiento de la política.
- Integración en pipelines de robótica con OpenPI: el checkpoint se integra directamente en el flujo de servicio de OpenPI para pruebas de inferencia en tiempo real.
- Desarrollo de sistemas dual-arm: el sufijo "dualar5" sugiere uso en configuraciones de doble brazo, útil para tareas colaborativas de manipulación.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la información disponible.

## Requisitos de hardware

- VRAM estimada para inferencia: no disponible (el repositorio ocupa 6,3 GB, pero no se especifica el tamaño de los pesos en memoria ni la cuantización).
- GPU recomendadas: no disponible.
- Compatibilidad con GPU de consumo: no disponible.
- Opciones de despliegue: OpenPI mediante `scripts/serve_policy.py` con la configuración `pi05-lora-scale-dualar5-3cam-60fps-policy`; requiere un checkout local de openpi con la configuración de entrenamiento correspondiente.
- Latencia y throughput estimados: no disponible.

## Comparativa con modelos similares

No se dispone de información suficiente para comparar con alternativas concretas (parámetros, contexto, rendimiento y licencia no disponibles). Modelos comparables de la familia pi0.5 u otras políticas VLA no se detallan en la información proporcionada.

## Limitaciones y advertencias

- Licencia no disponible: no se puede confirmar el uso comercial ni las restricciones de redistribución.
- Checkpoint intermedio (step 30000): no se garantiza que sea el estado final ni el de mejor rendimiento.
- Requiere la configuración de entrenamiento `pi05-lora-scale-dualar5-3cam-60fps-policy` en un checkout local de openpi para servir la política; sin ella, el despliegue falla.
- Sin datos de benchmarks ni de evaluación: no hay evidencia publicada de rendimiento en tareas concretas.
- Sin información sobre sesgos, alucinación o limitaciones de idioma; al ser una política robótica, el riesgo principal es de comportamiento inseguro en entornos reales, no evaluado en la información disponible.
- Sin documentación sobre el dataset de entrenamiento ni sobre la composición de las tres cámaras o la escala "dualar5".

## Enlaces

- Hugging Face: https://huggingface.co/Autism-Skill-Issue/pi05-lora-scale-dualar5-3cam-60fps-policy-stage-one-10-30000
- Repositorio OpenPI (referenciado en la model card, sin URL explícita): no disponible
- Paper, blog, demo o repositorio adicional: no disponible
