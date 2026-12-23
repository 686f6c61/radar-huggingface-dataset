# cagataydev/microduck-sock-sight

## Resumen

Sight es una política de control robótico publicada por el usuario cagataydev dentro del MicroDuck Sock Challenge, un reto de manipulación robótica simulado en MuJoCo. El modelo no es un LLM ni una red neuronal generativa de texto: es un plan de control de 20 coeficientes que estima la posición y el ángulo de guiñada (yaw) de un objeto tipo pinza ("clip") a partir de dos vistas sintéticas de cámara y lecturas de articulaciones, y ajusta la aproximación del controlador Pivot durante la tarea de sujetar un calcetín.

Su relevancia es acotada: se trata de un artefacto experimental de competición, con 0 descargas y 0 likes en el momento de la consulta, orientado a validar percepciones y estrategias de agarre en simulación. El entorno lo proporciona el propio reto (percepción, compuerta de lenguaje, controlador del cuerpo y simulador MuJoCo); el archivo publicado requiere ese runtime para ejecutarse.

El resultado declarado en la model card es modesto: 5 de 8 sujeciones verificadas y 0 de 8 ciclos completos en el recorrido estándar, y 115 de 128 sujeciones superadas en el recorrido centrado más fácil, sin completar ningún ciclo completo.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Plan de control de 20 coeficientes (política de manipulación robótica); no es una red neuronal generativa ni un transformer |
| Parametros totales | 20 coeficientes definidos en `policy.json` |
| Parametros activos | No aplica (no es MoE) |
| Longitud de contexto | No disponible (no es un modelo de lenguaje) |
| Tipos de cuantizacion | No aplica / no disponible |
| Idiomas soportados | No disponible (el reto incluye una "compuerta de lenguaje", pero no se especifican idiomas) |
| Licencia | No disponible en la información proporcionada |
| Formato de pesos | JSON (`policy.json`); requiere el runtime del MicroDuck Sock Challenge |

## Arquitectura y entrenamiento

Sight no emplea una arquitectura de red neuronal estándar descrita en la model card. Se describe como un plan de control con 20 coeficientes que, en cada episodio, estima la posición y el yaw de la pinza a partir de dos vistas de cámara sintéticas más las lecturas de las articulaciones, y con esa estimación ajusta la trayectoria de aproximación del controlador Pivot. El objeto manipulado es un clip con cinco secciones articuladas.

No se documentan en la información disponible el número de tokens, la composición del dataset, ni si hubo entrenamiento con refuerzo, RLHF o DPO. El entorno de simulación emplea MuJoCo 3.10.0 con una build de puntuación concreta (`7793280ecb15`) y un plan identificado como `216aab6a793d`. La geometría de MicroDuck procede de Pollen Robotics bajo CC BY-NC-SA 4.0, y el carril y la cesta provienen de MicroDuck Objects.

## Capacidades

- Estimación de posición y yaw de un objeto (clip) a partir de dos vistas de cámara sintéticas y lecturas de articulaciones.
- Ajuste de la trayectoria de aproximación del controlador Pivot para la tarea de sujeción de un calcetín.
- Ejecución dentro del simulador MuJoCo del MicroDuck Sock Challenge; no funciona fuera de ese runtime.
- Soporte de tool calling / function calling: no disponible (no es un modelo de lenguaje).
- Soporte de agentes y razonamiento multi-paso: no disponible.
- Capacidades multilingües: no disponibles.
- Capacidades especiales: el reto incluye percepción, compuerta de lenguaje y controlador del cuerpo, pero la model card no atribuye esas funciones a Sight de forma individual.

## Casos de uso

- Evaluación comparativa de políticas de agarre en simulación: Sight se selecciona como política B frente a Pivot como política A en el Hub de políticas del reto, con colocación estándar, tira de 60 mm y almohadillas divididas, para comparar tasas de sujeción verificada.
- Reproducción de experimentos concretos: fijando la semilla `2700306` se reproduce el ejemplo documentado (sujeción correcta y liberación fallida), útil para depurar el comportamiento del controlador.
- Análisis de fallos de liberación: en la semilla `2700306` la tira sujeta mantuvo al menos 53,90 mm de holgura sobre el carril durante un segundo, pero el modelo volvió a atrapar la tira contra el tobillo derecho; el replay a media velocidad sirve para estudiar ese fallo.
- Barrido de semillas para medir robustez: ejecutando desde la semilla `2700300` con ocho semillas se obtiene el tablero completo de resultados del recorrido estándar (5/8 sujeciones verificadas, 0/8 ciclos completos).
- Validación en el recorrido centrado: en la variante más fácil, Sight superó 115 de 128 sujeciones, lo que permite caracterizar el techo de la política antes de abordar la liberación limpia.
- Estudio de criterios de verificación: la model card detalla los requisitos de una sujeción verificada (al menos 30 mm de holgura durante un segundo, contacto opuesto de mordazas, soporte de carga y revisión de contacto de 67 mallas), lo que permite usar Sight como caso de prueba para calibrar esos umbrales.

## Benchmarks y rendimiento

| Metrica | Resultado |
|---|---|
| Sujeciones verificadas, recorrido estándar | 5 de 8 |
| Ciclos completos, recorrido estándar | 0 de 8 |
| Sujeciones superadas, recorrido centrado (más fácil) | 115 de 128 |
| Ciclos completos, recorrido centrado | 0 |
| Holgura mínima en la semilla 2700306 | 53,90 mm sobre el carril durante la sujeción de un segundo |

No se han publicado resultados de benchmarks adicionales en la información disponible.

## Requisitos de hardware

- VRAM estimada para inferencia: no disponible; el artefacto es un JSON de 20 coeficientes y el coste computacional recae en el simulador MuJoCo, no en el plan.
- GPU recomendadas: no disponibles; no se especifican requisitos de GPU para el reto.
- Cabe en GPU de consumo: no disponible como dato explícito; al ser un plan de control ejecutado sobre MuJoCo, el requisito real depende del simulador y no del archivo.
- Opciones de despliegue: el Hub de políticas del MicroDuck Sock Challenge y el Space asociado (`cagataydev-microduck-sock-challenge.hf.space`); requiere MuJoCo 3.10.0 y la build de puntuación `7793280ecb15`. No se mencionan vLLM, llama.cpp, Ollama ni TGI, que no aplican.
- Latencia y throughput: no disponibles.

## Comparativa con modelos similares

| Modelo | Tipo | Parametros | Contexto | Rendimiento declarado | Licencia | Disponibilidad |
|---|---|---|---|---|---|---|
| Sight (cagataydev/microduck-sock-sight) | Plan de control de 20 coeficientes | 20 coeficientes | No aplica | 5/8 sujeciones y 0/8 ciclos en estándar; 115/128 sujeciones en centrado | No disponible | Hugging Face, dentro del reto |
| Pivot | Política del mismo reto | No disponible | No aplica | Falló la revisión de sujeción en la semilla 2700306 | No disponible | Colección del reto |
| Otras tres políticas del reto | Políticas del mismo reto | No disponible | No aplica | No disponible | No disponible | Colección del reto |

La model card menciona "all five policies" en la colección del reto, pero no detalla parámetros, licencia ni resultados de las otras tres. No se dispone de comparativas con modelos de la misma categoría fuera de este reto.

## Limitaciones y advertencias

- El resultado en el recorrido estándar es bajo (5/8 sujeciones, 0/8 ciclos completos); no completa ningún ciclo, ya que falla la liberación limpia y el retorno en posición vertical.
- El modelo solo funciona dentro del runtime del MicroDuck Sock Challenge con MuJoCo 3.10.0 y la build de puntuación indicada; no es portable a otros entornos.
- Los calcetines sueltos y el hardware físico no han sido probados; toda la evidencia es de simulación.
- La licencia del artefacto no está disponible, lo que impide confirmar condiciones de uso comercial. La geometría de MicroDuck subyacente es CC BY-NC-SA 4.0 (no comercial), lo que condiciona cualquier reutilización de los assets.
- Sesgos conocidos: no disponibles.
- Riesgo de alucinación: no aplica (no es un modelo generativo de texto).
- Limitaciones de contexto o idioma: no disponibles; el reto incluye una compuerta de lenguaje cuyo alcance no se detalla.
- Caveat de producción: es un artefacto experimental de competición con 0 descargas y 0 likes; no hay evidencia de robustez fuera de las semillas documentadas.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/cagataydev/microduck-sock-sight
- Replay en MP4: https://huggingface.co/cagataydev/microduck-sock-sight/resolve/main/replay.mp4
- Póster: https://huggingface.co/cagataydev/microduck-sock-sight/resolve/main/poster.jpg
- Política (JSON): https://huggingface.co/cagataydev/microduck-sock-sight/resolve/main/policy.json?download=true
- Resultados de los ocho ensayos: https://huggingface.co/cagataydev/microduck-sock-sight/resolve/main/results.json
- Space del reto: https://cagataydev-microduck-sock-challenge.hf.space/?open=hub
- Tablero interactivo de replays: https://cagataydev-microduck-sock-challenge.hf.space/?open=board
- Colección de las cinco políticas: https://huggingface.co/collections/cagataydev/microduck-sock-challenge-6b2b565dfb25a7f13583f4fe
- Guía de entrenamiento: https://huggingface.co/cagataydev/microduck-sock-training-guide
- MicroDuck RL (Pollen Robotics): https://github.com/pollen-robotics/microduck_rl
- Licencia CC BY-NC-SA 4.0: https://creativecommons.org/licenses/by-nc-sa/4.0/
- MicroDuck Objects: https://cagataycali.github.io/microduck-objects/
