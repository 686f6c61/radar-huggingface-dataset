# Clevin10/microduck-action-rate-cap

## Resumen

`microduck-action-rate-cap` es una política de control entrenada mediante aprendizaje por refuerzo para el robot cuadrúpedo microduck de Pollen Robotics. Se distribuye en formato ONNX y se carga directamente en un slot de política del daemon `robotctl`, por lo que no es un modelo de lenguaje sino un controlador de locomoción que opera a 50 Hz con observaciones de 61 dimensiones y 14 acciones.

La política está etiquetada como "perpetual": ejecuta una marcha de forma continua hasta que se le indique lo contrario. El entrenamiento se realizó con el framework `mjlab-microduck` (versión 0.1.0) sobre la tarea `Mjlab-Sprint2m-MicroDuck`, con 3072 entornos paralelos y 3000 iteraciones máximas, partiendo del checkpoint 2000 de la semilla 1.

Su relevancia es acotada: se trata de un artefacto de entrenamiento experimental (0 descargas, 0 likes, repositorio de 0.0 GB) orientado a reproducir y desplegar una política concreta en hardware microduck, no de un modelo de propósito general.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Política de aprendizaje por refuerzo para control robótico (arquitectura de red no especificada en la model card) |
| Parametros totales | no disponible |
| Parametros activos | no aplica (no es MoE) |
| Longitud de contexto | no aplica; ventana de observación de 61 dimensiones a 50 Hz |
| Tipos de cuantizacion | no disponible (se distribuye en ONNX; el normalizador de observaciones está integrado en `policy.onnx`) |
| Idiomas soportados | no aplica (modelo de robótica, no de lenguaje) |
| Licencia | no disponible |
| Formato de pesos | ONNX (`policy.onnx`) + `manifest.json` (schema 2 del manifiesto de políticas microduck) |

## Arquitectura y entrenamiento

La model card no detalla la topología de la red (capas, activaciones, tamaño de la política). Lo que sí se especifica es la interfaz: 61 dimensiones de observación de entrada, 14 acciones de salida y frecuencia de control de 50 Hz. El normalizador de observaciones está embebido dentro de `policy.onnx`, de modo que el consumidor debe alimentar observaciones en bruto sin preprocesado adicional.

El entrenamiento se realizó con `mjlab-microduck 0.1.0` (commit `1efd853be`), sobre la tarea `Mjlab-Sprint2m-MicroDuck` del repositorio `pollen-robotics/microduck-challenges` (rama `main`, commit `a94a38e93`), con checkpoint 2000, semilla 1, 3072 entornos paralelos y hasta 3000 iteraciones del agente. El autor advierte explícitamente que el entrenamiento por refuerzo en GPU no es reproducible bit a bit entre máquinas: repetir el comando produce una política comparable, no los mismos pesos.

## Capacidades

- Locomoción continua ("perpetual") del robot microduck: ejecuta una marcha hasta recibir una orden de parada o cambio.
- Control a 50 Hz con 61 observaciones y 14 acciones.
- Carga directa como slot de política mediante `robotctl policy load <slot> Clevin10/microduck-action-rate-cap`.
- Inferencia con observaciones en bruto gracias al normalizador integrado en el ONNX.
- No soporta tool calling, agentes, razonamiento multi-paso, visión, audio ni capacidades multilingües: es un controlador de robótica.

## Casos de uso

- Despliegue de una marcha base en microduck: cargar la política en un slot con `robotctl` y dejar que el robot camine de forma continua durante sesiones de prueba o demostración.
- Reproducción de experimentos de RL: reentrenar con el comando documentado (misma tarea, semilla y commit) para obtener una política comparable y comparar curvas en TensorBoard.
- Benchmark de referencia para la tarea `Mjlab-Sprint2m-MicroDuck`: usar el checkpoint 2000 como línea base frente a políticas propias entrenadas en el mismo entorno.
- Validación de la cadena de despliegue ONNX + manifiesto schema 2: comprobar que el daemon `robotctl` carga correctamente el manifiesto y el normalizador embebido.
- Integración en pipelines de simulación a realidad: servir como punto de partida para ajuste fino o evaluación en el simulador mjlab antes de transferir a hardware.
- Docencia y prototipado en robótica: ejemplo mínimo de política perpetual con interfaz bien definida (61-D obs, 14 acciones, 50 Hz) para ilustrar el flujo completo de entrenamiento y despliegue.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible.

## Requisitos de hardware

- VRAM estimada para inferencia: no disponible; el tamaño del repositorio es de 0.0 GB y la política es de dimensiones reducidas (61 entradas, 14 salidas), por lo que cabe holgadamente en cualquier GPU consumer e incluso en CPU.
- GPU recomendadas: no se especifican; para entrenamiento, el autor usó 3072 entornos paralelos, lo que sugiere una GPU de gama alta (A100/H100 o similar), aunque no se indica el hardware exacto.
- Cabe en GPU consumer: sí, previsiblemente en cualquier RTX o incluso en CPU para inferencia a 50 Hz, dado el reducido tamaño de la política.
- Opciones de despliegue: `robotctl policy load` (daemon de microduck) con `policy.onnx` y `manifest.json`; el formato ONNX permite además ejecución con ONNX Runtime.
- Latencia y throughput estimados: no disponibles; el requisito de control es de 50 Hz (20 ms por ciclo).

## Comparativa con modelos similares

No se dispone de información sobre políticas comparables para microduck en la información proporcionada. Como referencia de categoría, existirían otras políticas del repositorio `pollen-robotics/microduck-challenges`, pero no se detallan sus especificaciones.

| Modelo | Parametros | Contexto | Rendimiento | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| microduck-action-rate-cap | no disponible | no aplica (61-D obs, 50 Hz) | no disponible | no disponible | Hugging Face (0 descargas) |
| Otras políticas de microduck-challenges | no disponible | no disponible | no disponible | no disponible | no disponible |

## Limitaciones y advertencias

- Licencia no especificada: no hay información sobre permisos de uso comercial o redistribución; debe consultarse con el autor antes de usarla en producción.
- Modelo experimental con 0 descargas y 0 likes: no hay evidencia de validación en hardware real más allá de la afirmación del autor.
- Entrenamiento no reproducible bit a bit: los pesos obtenidos al repetir el comando serán distintos, aunque comparables.
- Arquitectura y número de parámetros no documentados: dificulta evaluar robustez, sesgos o comportamiento fuera de distribución.
- Política "perpetual": ejecuta la marcha hasta que se le indique lo contrario; no se documentan mecanismos de parada segura ni comportamiento ante fallos.
- Sin soporte de lenguaje, visión ni otras modalidades; cualquier expectativa fuera del control locomotor es inadecuada.
- El resultado de la búsqueda web (HoloLens 2) no guarda relación con este modelo y no aporta información relevante.

## Enlaces

- Hugging Face: https://huggingface.co/Clevin10/microduck-action-rate-cap
- Repositorio microduck: https://github.com/pollen-robotics/microduck
- Repositorio de retos de entrenamiento: https://github.com/pollen-robotics/microduck-challenges
- Documentación del manifiesto de políticas: `docs/policy-manifest.md` en el repositorio del daemon (referenciado en la model card)
- Resultado de búsqueda web no relevante: https://ie.insight.com/en_IE/shop/partner/microsoft/hardware/hololens/hololens-2-_industrial-edition-faq.html
