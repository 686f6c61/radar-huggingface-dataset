# GinDuck/microduck-sock-heist-6m-run-1031-1310-e

## Resumen

microduck-sock-heist-6m-run-1031-1310-e es una política de control entrenada mediante aprendizaje por refuerzo para el robot cuadrúpedo microduck de Pollen Robotics. El modelo resuelve una tarea concreta de manipulación motora: acercarse sigilosamente a un calcetín y agarrarlo sin ser detectado, una tarea denominada "sock heist" dentro del conjunto de retos microduck-challenges. Lo publica el usuario GinDuck como primer checkpoint de una serie de experimentos personales.

Técnicamente no es un modelo de lenguaje, sino una política perpetua (perpetual policy) exportada a ONNX que consume observaciones de 61 dimensiones y emite 14 acciones a 50 Hz. Se entrena con el framework mjlab-microduck 0.1.0 sobre el simulador de MuJoCo, usando 4096 entornos paralelos y 1000 iteraciones máximas con semilla fija. El checkpoint publicado corresponde a la iteración 600.

Su relevancia es acotada y experimental: sirve como ejemplo reproducible de un pipeline de RL para robótica de bajo coste, no como componente de propósito general. El autor reporta que la política completó con éxito la tarea en las cinco ejecuciones de prueba, aunque con una marcha lenta.

## Especificaciones técnicas

| Parámetro | Valor |
|---|---|
| Arquitectura | Política de RL (red neuronal feed-forward, detalles no disponibles) para control robótico |
| Parámetros totales | no disponible |
| Parámetros activos | no aplica (no es MoE) |
| Longitud de contexto | no aplica (política reactiva; observación de 61 dimensiones) |
| Tipos de cuantización | no disponible (exportación ONNX; normalizador de observaciones integrado en `policy.onnx`) |
| Idiomas soportados | no aplica |
| Licencia | no disponible |
| Formato de pesos | ONNX (`policy.onnx`) + `manifest.json` (schema 2 del manifiesto de políticas microduck) |

## Arquitectura y entrenamiento

La política se entrena con aprendizaje por refuerzo en simulación sobre el robot microduck, un cuadrúpedo de bajo coste de Pollen Robotics. El entorno de entrenamiento es `Mjlab-SockHeist6m-MicroDuck`, definido en el repositorio microduck-challenges (rama `main`, commit `a9cdfdd03`), sobre la base mjlab-microduck 0.1.0 (commit `1efd853be`). La observación tiene 61 dimensiones y la acción 14 dimensiones, ejecutadas a 50 Hz como política perpetua que corre hasta que se le indique lo contrario.

El entrenamiento usó 4096 entornos paralelos, un máximo de 1000 iteraciones y semilla 1, con registro en TensorBoard bajo el nombre `run-1031-1310`. El checkpoint publicado es el 600. El autor advierte que el proceso no es reproducible bit a bit entre máquinas: repetir el entrenamiento con el mismo código, `uv.lock`, comando y semilla produce una política comparable, no los mismos pesos. La arquitectura interna de la red no se detalla en la model card.

## Capacidades

- Control locomotor y de manipulación del robot microduck: aproximación sigilosa y agarre de un objeto (calcetín) en el entorno simulado SockHeist.
- Política perpetua: se ejecuta de forma continua a 50 Hz hasta que se detiene externamente.
- Inferencia vía ONNX con normalizador de observaciones integrado, de modo que acepta observaciones en bruto.
- Carga en el robot mediante `robotctl policy load <slot>`.
- No soporta tool calling, agentes, razonamiento multi-paso, multilingüismo ni modalidades de texto, visión o audio.

## Casos de uso

- Investigación en RL robótico: servir como referencia reproducible de un entrenamiento completo con mjlab-microduck, permitiendo comparar curvas de aprendizaje y políticas resultantes con la misma semilla y configuración.
- Demostración de tareas de sigilo y manipulación: útil en vídeos o demos de laboratorio donde se quiere mostrar una política que se aproxima lentamente y agarra un objeto sin activar la detección del entorno.
- Pruebas de integración del daemon robotctl: cargar la política en un slot permite validar el flujo de despliegue de políticas y el manifiesto schema 2 en un robot real o simulado.
- Benchmark de políticas para microduck: al ser un checkpoint intermedio (iteración 600 de 1000), puede usarse como línea base frente a políticas entrenadas con más iteraciones o recetas distintas.
- Educación y prototipado: ejemplo accesible de pipeline RL completo (clonar repo, sincronizar con uv, entrenar, exportar a ONNX) para quienes aprenden robótica con hardware de bajo coste.
- Competición o retos microduck: el autor menciona seguimiento de carreras y copas de la Arena mediante QuackPack, contexto en el que esta política podría probarse como participante en la tarea SockHeist.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la información disponible. El único dato de rendimiento es cualitativo: el autor indica que la política agarró el calcetín sin ser detectada en las cinco ejecuciones de prueba, con una marcha lenta.

## Requisitos de hardware

- VRAM estimada: no disponible; al ser una política pequeña exportada a ONNX, se espera que quepa en CPU o en cualquier GPU consumer, pero no se proporcionan cifras.
- GPU recomendadas: no disponibles; el entrenamiento usó 4096 entornos paralelos en simulación, lo que habitualmente requiere GPU de datacenter (A100, H100 o similar), pero el autor no especifica el hardware.
- Inferencia en GPU consumer: probablemente sí, dado el tamaño del repositorio (0,0 GB) y el formato ONNX, aunque no está confirmado.
- Opciones de despliegue: ONNX Runtime sobre el daemon microduck mediante `robotctl policy load`; no se mencionan vLLM, llama.cpp, Ollama ni TGI, que no aplican a este tipo de modelo.
- Latencia y throughput: la política se ejecuta a 50 Hz (periodo de 20 ms); no se publican cifras de latencia de inferencia.

## Comparativa con modelos similares

No disponible. La información proporcionada no incluye otras políticas microduck comparables ni datos de rendimiento que permitan una comparación cuantitativa.

## Limitaciones y advertencias

- Tarea única: la política está especializada en SockHeist y no es transferible a otras tareas sin reentrenamiento.
- Rendimiento limitado: el propio autor describe la marcha como lenta y se trata de un checkpoint intermedio (600 de 1000 iteraciones), no del modelo final.
- Sin datos de licencia: no se especifica licencia, por lo que el uso comercial o la redistribución no están claramente autorizados.
- Sin información sobre sesgos ni robustez: no hay datos sobre comportamiento fuera de distribución, sensibilidad a perturbaciones o fallos en el entorno real.
- Reproducibilidad no determinista: el entrenamiento no es bit a bit reproducible entre máquinas, lo que dificulta replicar exactamente los pesos.
- Validación limitada: solo cinco ejecuciones de prueba reportadas por el autor, sin métricas cuantitativas de éxito, latencia o robustez.
- Sin soporte de lenguaje ni modalidades de texto: no debe evaluarse con los criterios habituales de modelos generativos.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/GinDuck/microduck-sock-heist-6m-run-1031-1310-e
- Repositorio microduck: https://github.com/pollen-robotics/microduck
- Repositorio de retos y entrenamiento: https://github.com/pollen-robotics/microduck-challenges
- QuackPack (seguimiento de la Arena en iPhone): https://www.imundo.ch/quackpack/
