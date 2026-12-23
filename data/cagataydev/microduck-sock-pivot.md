# cagataydev/microduck-sock-pivot

## Resumen

Pivot es la política de referencia (baseline) del MicroDuck Sock Challenge, un reto de manipulación robótica simulado en MuJoCo. El modelo coordina cuello, cuerpo y mandíbula de un robot MicroDuck para ejecutar una tarea de aproximación, pinzamiento y elevación de una tira de tela (calcetín) de 60 mm. Lo publica el usuario cagataydev bajo el pipeline `robotics` y la librería `microduck`.

No es un modelo de lenguaje ni una red neuronal de propósito general: se trata de un plan de control con 35 coeficientes que se ejecuta dentro de un runtime específico que aporta percepción, compuerta de lenguaje, controlador del cuerpo y el simulador MuJoCo 3.10.0. Su relevancia radica en que sirve como línea base verificable y reproducible para comparar otras políticas del mismo reto.

Los resultados publicados son modestos: 4 de 8 retenciones verificadas y 0 de 8 ciclos completos en el circuito estándar, y 120 de 128 retenciones en el circuito centrado más fácil, sin completar ningún ciclo completo.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Plan de control con 35 coeficientes (no es una red neuronal; runtime `microduck` sobre MuJoCo 3.10.0) |
| Parametros totales | 35 coeficientes de política (plan `a12461c30e0f`) |
| Parametros activos | no disponible |
| Longitud de contexto | no disponible |
| Tipos de cuantizacion | no disponible |
| Idiomas soportados | no disponible |
| Licencia | no disponible |
| Formato de pesos | `policy.json` (JSON plano descargable) |

## Arquitectura y entrenamiento

Pivot no es un transformer ni un modelo MoE: es un plan de control paramétrico que coordina las articulaciones del MicroDuck (cuello, cuerpo y mandíbula) a lo largo de las fases de aproximación, pinzamiento y elevación. El plan contiene 35 coeficientes ajustables y se ejecuta sobre un runtime que el propio reto proporciona: percepción, compuerta de lenguaje, controlador del cuerpo y simulador MuJoCo 3.10.0 (build de puntuación `7793280ecb15`).

No se ha publicado información sobre datos de entrenamiento, número de tokens, composición del dataset ni uso de RLHF o DPO, porque no aplica a este tipo de artefacto. La guía de entrenamiento del reto (`microduck-sock-training-guide`) explica cómo modificar y probar los 35 coeficientes del plan `pivot`. La geometría del replay y del póster usa MicroDuck simplificado y recoloreado de Pollen Robotics bajo CC BY-NC-SA 4.0, y el carril y la cesta provienen de MicroDuck Objects.

## Capacidades

- Control de manipulación robótica en simulación: aproximación, pinzamiento y elevación de una tira de 60 mm con cinco secciones articuladas sujetas a un clip.
- Coordinación multi-articulación: cuello, cuerpo y mandíbula en una secuencia de fases.
- Retención verificada: exige al menos 30 mm de holgura durante un segundo, contacto de mandíbulas opuestas, soporte de carga y revisión de contacto de 67 mallas.
- Ciclo completo: requiere además una liberación limpia y un retorno erguido (no logrado en los resultados publicados).
- Ejecución reproducible por semilla: la semilla `2700307` reproduce el ejemplo de retención correcta y liberación fallida.
- Integración en el Space interactivo del reto para comparar políticas (por ejemplo, Pivot como política B frente a Sight como política A).
- No dispone de generación de texto, razonamiento, código, visión, tool calling, agentes ni capacidades multilingües.

## Casos de uso

- Línea base de comparación en el reto: usar Pivot como política B frente a otras políticas del MicroDuck Sock Challenge para medir mejoras en retenciones verificadas y ciclos completos sobre el mismo circuito y las mismas semillas.
- Reproducción de experimentos: fijar la semilla `2700307` para repetir el ejemplo documentado (retención correcta con liberación fallida) y validar que el entorno MuJoCo 3.10.0 y el build de puntuación `7793280ecb15` están correctamente configurados.
- Ajuste de coeficientes de control: modificar los 35 coeficientes del plan `pivot` siguiendo la guía de entrenamiento y evaluar el efecto sobre la holgura mínima de 30 mm durante la retención.
- Evaluación de liberación y retorno: analizar por qué la tira golpea el tobillo derecho tras soltar las mandíbulas y diseñar una fase de liberación más limpia que permita completar el ciclo.
- Estudio de contacto multi-malla: emplear la revisión de contacto de 67 mallas como criterio de validación para políticas candidatas en tareas de pinzamiento de tela.
- Docencia e investigación en robótica simulada: usar el reto y su baseline como entorno reproducible para estudiar manipulación de objetos deformables (tela) con robots de bajo coste tipo MicroDuck.
- Análisis de generalización de circuito: comparar el rendimiento en el circuito estándar (4/8 retenciones, 0/8 ciclos) frente al circuito centrado más fácil (120/128 retenciones) para caracterizar la sensibilidad a la colocación inicial.

## Benchmarks y rendimiento

| Metrica | Circuito estandar | Circuito centrado (mas facil) |
|---|---|---|
| Retenciones verificadas | 4/8 | 120/128 |
| Ciclos completos | 0/8 | 0/8 (ninguno completo) |
| Holgura minima en semilla 2700307 | 40,47 mm durante 1 s | no disponible |

No se han publicado resultados de benchmarks adicionales (MMLU, HumanEval, GSM8K u otros) en la información disponible, ya que no aplican a este tipo de artefacto.

## Requisitos de hardware

- VRAM estimada: no aplica; Pivot es un plan JSON de 35 coeficientes y no requiere GPU para almacenarse.
- GPU recomendadas: no disponible; el cuello de botella es la simulación MuJoCo 3.10.0, no la inferencia de una red neuronal.
- GPU de consumo: no disponible; el runtime `microduck` y MuJoCo pueden ejecutarse en CPU, aunque no se especifican requisitos mínimos.
- Opciones de despliegue: runtime `microduck` con MuJoCo 3.10.0 (build de puntuación `7793280ecb15`); también disponible vía el Space interactivo del reto.
- Latencia y throughput: no disponible; el replay documentado muestra la simulación a media velocidad en las fases de agarre y liberación.

## Comparativa con modelos similares

| Modelo | Tipo | Parametros | Contexto | Rendimiento | Licencia | Disponibilidad |
|---|---|---|---|---|---|---|
| Pivot (`cagataydev/microduck-sock-pivot`) | Plan de control JSON | 35 coeficientes | no aplica | 4/8 retenciones, 0/8 ciclos (estandar) | no disponible | Hugging Face + Space |
| Sight | Política del mismo reto | no disponible | no aplica | no disponible | no disponible | Space del reto (política A sugerida) |
| Otras políticas del reto (colección de cinco) | Políticas del mismo reto | no disponible | no aplica | no disponible | no disponible | Colección `microduck-sock-challenge` |

No se dispone de datos de rendimiento de Sight ni de las otras tres políticas de la colección en la información proporcionada, por lo que la comparativa cuantitativa no está disponible.

## Limitaciones y advertencias

- Resultados pobres en el circuito estándar: solo 4 de 8 retenciones verificadas y ningún ciclo completo.
- Fallo de liberación documentado: en la semilla `2700307`, la tira golpea el tobillo derecho tras soltar las mandíbulas, impidiendo el ciclo completo.
- Dependencia estricta del runtime: el archivo `policy.json` requiere el runtime `microduck` con MuJoCo 3.10.0 y el build de puntuación `7793280ecb15`; no es portable a otros entornos sin adaptación.
- Solo simulación: los calcetines sueltos y el hardware físico no han sido probados.
- Licencia no disponible: no se especifica la licencia del plan `pivot`, lo que impide confirmar si el uso comercial está permitido. La geometría MicroDuck de Pollen Robotics usada en el replay y el póster está bajo CC BY-NC-SA 4.0, lo que restringe el uso comercial de esos recursos visuales.
- Sin información sobre sesgos, alucinación o idiomas: no aplica a un plan de control, pero tampoco se documenta nada al respecto.
- Reproducibilidad limitada al entorno: los resultados dependen de la colocación, el circuito y las semillas; el salto de 4/8 a 120/128 retenciones entre circuitos indica alta sensibilidad a las condiciones iniciales.

## Enlaces

- Hugging Face: https://huggingface.co/cagataydev/microduck-sock-pivot
- Replay MP4: https://huggingface.co/cagataydev/microduck-sock-pivot/resolve/main/replay.mp4
- Póster: https://huggingface.co/cagataydev/microduck-sock-pivot/resolve/main/poster.jpg
- Descarga de la política: https://huggingface.co/cagataydev/microduck-sock-pivot/resolve/main/policy.json?download=true
- Resultados de las ocho pruebas: https://huggingface.co/cagataydev/microduck-sock-pivot/resolve/main/results.json
- Space del reto: https://cagataydev-microduck-sock-challenge.hf.space/?open=hub
- Replays interactivos: https://cagataydev-microduck-sock-challenge.hf.space/?open=board
- Colección de las cinco políticas: https://huggingface.co/collections/cagataydev/microduck-sock-challenge-6b2b565dfb25a7f13583f4fe
- Guía de entrenamiento: https://huggingface.co/cagataydev/microduck-sock-training-guide
- MicroDuck RL (Pollen Robotics): https://github.com/pollen-robotics/microduck_rl
- MicroDuck Objects: https://cagataycali.github.io/microduck-objects/
- Licencia CC BY-NC-SA 4.0: https://creativecommons.org/licenses/by-nc-sa/4.0/
