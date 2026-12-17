# GS-World/nmg

## Resumen

NMG (Neural Motion Generator) v2 es un modelo de planificación de movimiento para brazos robóticos desarrollado por GS-World. El repositorio `GS-World/nmg` distribuye dos políticas preentrenadas diseñadas para funcionar con NMG o con el `NeuralPlanner` de EmbodiChain, orientadas a la generación de trayectorias de control a intervalos de 50 ms.

El modelo no es un modelo de lenguaje, sino una política de control robótico exportada en formato ONNX y PyTorch, acompañada de un `manifest.json` que describe el robot y sus límites de control. Las dos variantes cubren el brazo Franka FR3 con pinza Robotiq 2F-140 (7 articulaciones controladas) y el AgileX PiPER V100 con pinza paralela (6 articulaciones controladas).

Su relevancia radica en que proporciona políticas de movimiento listas para usar en robótica de manipulación, con licencia Apache 2.0 y soporte para frameworks de código abierto como EmbodiChain, lo que facilita su integración en pipelines de investigación y desarrollo en robótica.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Política de control robótico (exportada en ONNX y PyTorch); arquitectura interna no disponible |
| Parametros totales | no disponible |
| Parametros activos | no disponible |
| Longitud de contexto | no disponible (intervalo de control de 50 ms) |
| Tipos de cuantizacion | no disponible |
| Idiomas soportados | no disponible |
| Licencia | Apache 2.0 |
| Formato de pesos | ONNX y PyTorch |

## Arquitectura y entrenamiento

La información disponible no detalla la arquitectura interna de la política (tipo de red, número de capas o parámetros). Se sabe que el modelo genera movimiento para brazos robóticos y que cada bundle incluye un `manifest.json` con la descripción del robot y sus límites de control, junto con exportaciones ONNX y PyTorch de la política.

Ambas variantes operan con un intervalo de control de 50 ms. La variante Franka controla 7 articulaciones (FR3 con Robotiq 2F-140) y la variante PiPER controla 6 articulaciones (AgileX PiPER V100 con pinza paralela). No se dispone de datos sobre el conjunto de entrenamiento, el número de tokens o episodios, ni sobre el uso de técnicas como RLHF o DPO, que no aplican a este tipo de modelo.

## Capacidades

- Generación de movimiento para brazos robóticos en tareas de manipulación.
- Control de 7 articulaciones en Franka FR3 con Robotiq 2F-140.
- Control de 6 articulaciones en AgileX PiPER V100 con pinza paralela.
- Integración con NMG y con el `NeuralPlanner` de EmbodiChain.
- Exportación en ONNX y PyTorch para despliegue en distintos entornos.
- Control a intervalo fijo de 50 ms.
- No dispone de capacidades de generación de texto, visión, tool calling ni razonamiento multi-paso.

## Casos de uso

- Planificación de trayectorias en brazos Franka FR3: el modelo genera comandos de movimiento para las 7 articulaciones del brazo con pinza Robotiq 2F-140, adecuado para tareas de pick-and-place en laboratorio.
- Manipulación con AgileX PiPER V100: la variante de 6 articulaciones permite controlar el brazo con pinza paralela en entornos de investigación con hardware de menor coste.
- Integración en EmbodiChain: el modelo se puede cargar directamente en el `NeuralPlanner` de EmbodiChain para construir pipelines de planificación de movimiento dentro de ese framework.
- Despliegue en producción con ONNX Runtime: la exportación ONNX permite ejecutar la política en entornos de inferencia optimizados sin dependencia de PyTorch.
- Prototipado rápido con PyTorch: la exportación PyTorch facilita la experimentación y el ajuste fino en flujos de investigación.
- Simulación y evaluación de políticas: el `manifest.json` con límites de control permite validar el comportamiento del modelo en simuladores antes de transferirlo a hardware real.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la información disponible.

## Requisitos de hardware

- VRAM estimada para inferencia: no disponible (el tamaño del repositorio es de 0.0 GB, lo que sugiere políticas de pequeño tamaño, pero no se confirma).
- GPU recomendadas: no disponible.
- Compatibilidad con GPU de consumo: no disponible.
- Opciones de despliegue: ONNX Runtime (por la exportación ONNX) y PyTorch; integración con NMG y EmbodiChain.
- Latencia y throughput estimados: no disponible; el intervalo de control es de 50 ms.

## Comparativa con modelos similares

No se dispone de información sobre modelos comparables en la documentación proporcionada.

## Limitaciones y advertencias

- El modelo está especializado exclusivamente en control de movimiento robótico; no es un modelo de lenguaje ni de propósito general.
- Solo se proporcionan políticas para dos robots concretos (Franka FR3 con Robotiq 2F-140 y AgileX PiPER V100); no se indica soporte para otros hardware.
- No se dispone de información sobre sesgos, tasas de alucinación ni comportamiento fuera de distribución.
- La licencia Apache 2.0 permite uso comercial, pero se recomienda revisar los términos de las dependencias (EmbodiChain, NMG) y del hardware objetivo.
- Los archivos bajo `v2/` son copias sin cambios de `DexForceAI/neural_motion_generator` en el commit `e1b652e`; conviene verificar la procedencia y el mantenimiento del repositorio original.
- No hay información sobre el rendimiento en hardware real ni sobre la robustez ante perturbaciones.

## Enlaces

- Hugging Face: https://huggingface.co/GS-World/nmg
- Repositorio original (DexForceAI/neural_motion_generator): https://huggingface.co/DexForceAI/neural_motion_generator/tree/e1b652e6e17ac744961c2a4105a276f78af24727/v2
- Proyecto NMG en GitHub: https://github.com/gs-world/nmg
- Licencia: https://huggingface.co/GS-World/nmg/blob/main/LICENSE
