# diwank/reachy-mini-trajectory-generator-v4-20261116

## Resumen

Reachy Mini trajectory generator v4 es un modelo de generación de trayectorias para el robot humanoide Reachy Mini, desarrollado por diwank como parte de un pilot de investigación. No es un modelo de lenguaje ni un checkpoint de tipo AutoModel: se trata de un generador de trayectorias en PyTorch que produce secuencias de movimiento a 25 Hz para el robot, partiendo de una receta de gesto canónica y una pose de partida. El modelo base es binhpham/reachy-mini-motion-planner-4b, sobre el que se aplica un ajuste fino con arquitectura residual de 21,8 millones de parámetros.

La relevancia del modelo radica en su enfoque de "residual bounded": en lugar de generar trayectorias completas desde cero, el modelo aprende a corregir una receta experta precompilada, con cotas duras sobre el detalle generado y compuertas de punto final. En el pilot numérico, el candidato residual-500 alcanzó un 100% de éxito conjunto tarea/seguridad en el test congelado, frente al 14,62% del generador original, aunque el autor advierte que estos resultados miden fidelidad receta-a-trayectoria, no planificación lingüística de extremo a extremo.

El modelo se distribuye con licencia Apache 2.0 y un tamaño de repositorio de 0,4 GB. Es un artefacto de investigación acotado, con una sola semilla de entrenamiento y sin validación física en robot real, por lo que debe tratarse como un componente experimental dentro de un pipeline más amplio de generación de gestos.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer residual con condicionamiento de estado (state conditioning) |
| Parametros totales | 21.817.737 |
| Parametros activos | no disponible (no es MoE) |
| Longitud de contexto | maxlen 720 (config d=384, heads=6, layers=8) |
| Tipos de cuantizacion | no disponible |
| Idiomas soportados | no disponible (no es un modelo de lenguaje) |
| Licencia | Apache 2.0 |
| Formato de pesos | PyTorch personalizado (no es safetensors ni GGUF estándar) |

## Arquitectura y entrenamiento

La arquitectura seleccionada es de tipo residual, con configuración d=384, 6 cabezas de atención, 8 capas y longitud máxima de 720. El modelo recibe 8 canales de condicionamiento (earR/earL en grados, pitch/roll/yaw en grados, altura en mm, body en grados y energía) y produce 9 canales de salida: xyz en metros, xyz Euler en radianes, antenas derecha/izquierda con signo en radianes y body-yaw en radianes. La generación se realiza a 25 Hz. El condicionamiento de estado está activo (state conditioning: True), de modo que el modelo recibe la pose de partida.

El entrenamiento se realizó sobre el dataset diwank/reachy-mini-generator-curriculum-v4-20261116, con recetas expertas canónicas fijas suministradas a cada política. El pilot es acotado: una sola semilla de entrenamiento, objetivos sintéticos construidos y validados en replay, y clips reales de Pollen que reciben proyección IK upstream pero no están todos certificados por las comprobaciones de holgura en el peor caso. No se usaron aceptación en robot físico, valoraciones humanas ni puntuaciones de model-judge. La selección del candidato (residual-500) se selló antes de la evaluación en test. El autor señala que, al no incluir un control de residual acotado sin entrenar, las comparaciones de residual combinan los efectos del aprendizaje con el backbone determinista, las cotas duras de detalle y las compuertas de punto final; además, no hay ablación de origen barajado que aísle el beneficio de la pose de partida correcta.

## Capacidades

- Generación de trayectorias articulares a 25 Hz para el robot Reachy Mini a partir de una receta de gesto y una pose de partida.
- Condicionamiento de estado: incorpora la pose inicial como entrada para anclar la trayectoria generada.
- Producción de 9 canales de movimiento: posición xyz, orientación Euler xyz, antenas izquierda/derecha y body-yaw.
- Corrección residual acotada sobre una receta experta precompilada, con cotas duras de detalle y compuertas de punto final.
- Soporte de familias de gestos únicas (diez familias evaluadas en el pipeline v8) y de tareas sintéticas con variaciones de pose, grupo de tarea y semilla.
- No soporta tool calling, function calling, agentes, razonamiento multi-step ni capacidades multilingües: no es un modelo de lenguaje.
- No dispone de modo thinking, visión ni audio.

## Casos de uso

- Generación de gestos en robótica social: el modelo produce trayectorias de 25 Hz para gestos únicos del Reachy Mini partiendo de una receta experta, adecuado para animar interacciones no verbales en entornos controlados.
- Replay numérico y validación de pipelines: sirve para verificar la fidelidad receta-a-trayectoria en simulación antes de pasar al robot físico, con métricas de éxito conjunto tarea/seguridad.
- Corrección residual de recetas expertas: en lugar de sustituir al planificador, el modelo ajusta detalles de una receta canónica con cotas de seguridad, lo que reduce el riesgo de movimientos fuera de rango.
- Investigación en flow-matching y generación de movimiento: el pilot documenta una comparación entre política residual acotada, fine-tune completo y plan directo, útil como referencia metodológica para experimentos similares.
- Integración en el pipeline reachy-motion-generator: el checkpoint residual-500 es el valor por defecto del paquete, que lee una instrucción y una pose asentada, extrae la intención de gesto, compila una receta relativa y genera la trayectoria.
- Prototipado de control de cuerpo y antenas: los 9 canales de salida permiten animar body-yaw y antenas de forma coordinada, útil para diseñar expresiones del robot en laboratorio.
- Evaluación de seguridad en replay: las métricas de raw safety y lag-robust joint permiten comparar políticas antes de una aceptación física asistida.

## Benchmarks y rendimiento

Resultados del pilot numérico en el test congelado (todas las tareas):

| Politica | Candidato | Joint tarea + seguridad | Raw safety | Lag-robust joint |
|---|---|---:|---:|---:|
| Politica seleccionada (dev) | residual-500 | 100,00% | 100,00% | 100,00% |
| Baseline original | original-baseline | 14,62% | 31,50% | 14,37% |
| Inferencia original | original-inference | 24,00% | 58,50% | 23,50% |
| Fine-tune completo | full-500 | 93,75% | 98,25% | 93,50% |
| Residual acotado (dev) | residual-500 | 100,00% | 100,00% | 100,00% |
| Modelo mayor | large-1000 | 93,75% | 95,00% | 93,50% |
| Plan directo (sin detalle aprendido) | direct-plan | 100,00% | 100,00% | 100,00% |

En desarrollo, el control de plan directo obtuvo 100,00% de éxito conjunto frente al 98,75% de la política aprendida seleccionada. El pipeline v8, con el generador residual, alcanzó un 90,38% de éxito conjunto tarea/seguridad en 200 tareas retenidas de diez familias de gesto único en replay numérico, frente al 28,25% del planificador de receta directa anterior. El autor advierte que la puntuación del 100% del experimento del generador mide fidelidad receta-a-trayectoria con recetas conocidas correctas, no planificación lingüística de extremo a extremo.

## Requisitos de hardware

- VRAM estimada para inferencia: no disponible en la información proporcionada; con 21,8 millones de parámetros el modelo es muy pequeño y probablemente quepa en GPU de consumo, pero no se confirma.
- GPU recomendadas: no disponible.
- Compatibilidad con GPU de consumo: no confirmada explícitamente; el tamaño del checkpoint (0,4 GB) sugiere que sí, pero no se especifica.
- Opciones de despliegue: no disponible; el modelo usa un formato PyTorch personalizado y no es un checkpoint AutoModel, por lo que no se integra directamente en vLLM, llama.cpp, Ollama o TGI.
- Latencia y throughput estimados: no disponible.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Enfoque | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| reachy-mini-trajectory-generator-v4 (residual-500) | 21,8 M | maxlen 720 | Residual acotado sobre receta experta | Apache 2.0 | Hugging Face |
| reachy-mini-motion-planner-4b (base) | 4 B (según nombre) | no disponible | Planificador de movimiento | no disponible | Hugging Face |
| original-baseline / original-inference | no disponible | no disponible | Generador original | no disponible | Referenciado en el pilot |
| direct-plan | 0 (sin detalle aprendido) | no aplica | Plan directo determinista | no disponible | Referenciado en el pilot |

No se dispone de datos de benchmarks de modelos de terceros comparables en la información proporcionada.

## Limitaciones y advertencias

- Los resultados del 100% miden fidelidad receta-a-trayectoria con recetas expertas conocidas correctas; no demuestran planificación lingüística ni comprensión de instrucciones de extremo a extremo.
- El pilot usa una sola semilla de entrenamiento y objetivos sintéticos construidos y validados en replay; los clips reales de Pollen no están todos certificados por las comprobaciones de holgura en el peor caso.
- No hay aceptación en robot físico, valoraciones humanas ni puntuaciones de model-judge; la aceptación física requiere una evaluación asistida del robot.
- Falta un control de residual acotado sin entrenar y una ablación de origen barajado, por lo que no se aísla el beneficio de la pose de partida correcta ni se separa el efecto del aprendizaje del backbone determinista.
- Las pistas natural y explícita tienen requisitos distintos; las tasas agrupadas no establecen generalización lingüística.
- El control de plan directo, sin detalle aprendido, también alcanza el 100% en test; su puntuación numérica no establece naturalidad ni seguridad en hardware.
- La selección del candidato se hizo en desarrollo y no garantiza mejora en held-out; el autor remite a los intervalos de group-bootstrap pareados.
- Tras la publicación, el test pasa a ser un benchmark de reproducción.
- No es un modelo de lenguaje: no soporta tool calling, agentes, multilingüismo ni razonamiento; su uso está restringido a generación de trayectorias del Reachy Mini.
- La licencia Apache 2.0 permite uso comercial, pero el estado experimental y la ausencia de validación física desaconsejan su uso en producción sin evaluación adicional.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/diwank/reachy-mini-trajectory-generator-v4-20261116
- Model card original: https://huggingface.co/diwank/reachy-mini-trajectory-generator-v4-20261116/blob/caa9f3d847c69a44294bde3f903f11e0b8906148/README.md
- Modelo base: https://huggingface.co/binhpham/reachy-mini-motion-planner-4b
- Dataset de entrenamiento: https://huggingface.co/datasets/diwank/reachy-mini-generator-curriculum-v4-20261116
- Informe de evaluación v8: https://huggingface.co/datasets/diwank/reachy-mini-gesture-intent-v8-20261117/blob/1fd034f9bab46daf65b7b938f0f4f9bbaaa0c18e/report.md
- Repositorio del paquete: https://github.com/creatorrr/reachy-motion-generator/tree/ac7fce7192b77686bd4ed0038f7d4a369fc926a1
- Uso de API y CLI: USAGE.md (referenciado en el repositorio del paquete)
- Configuración fijada: default_pipeline.json (referenciado en el repositorio del paquete)
