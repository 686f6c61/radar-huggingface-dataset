# GinDuck/microduck-sock-heist-6m-daily-1-ag

## Resumen

El modelo `GinDuck/microduck-sock-heist-6m-daily-1-ag` es una política de control robótico entrenada mediante aprendizaje por refuerzo para el robot cuadrúpedo microduck de Pollen Robotics. Se trata de un checkpoint (paso 330, semilla 3) del reto diario `Mjlab-SockHeist6m-MicroDuck`, que genera una marcha perpetua capaz de recorrer aproximadamente 10 segundos sobre 6 metros. Los pesos se distribuyen en formato ONNX y se cargan directamente en una ranura de política de un robot real mediante la herramienta `robotctl`.

La relevancia del artefacto radica en su función como componente desplegable de extremo a extremo: la observación tiene 61 dimensiones y la acción 14, con frecuencia de control de 50 Hz. El normalizador de observaciones está embebido en `policy.onnx`, de modo que el bucle de control puede alimentar observaciones crudas sin preprocesado adicional. A diferencia de un modelo de lenguaje, no procesa texto ni tiene ventana de contexto semántica; su "contexto" es la ventana de observaciones físicas que definen el estado del robot en cada ciclo de control.

El repositorio fue publicado el 27 de diciembre de 2026, ocupa 0,0 GB y registra cero descargas y cero likes en el momento de la consulta. La información disponible describe el procedimiento de entrenamiento exacto, el commit y la semilla empleados, aunque no detalla licencia, idiomas ni resultados de benchmarks.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Política de control por aprendizaje por refuerzo (no disponible el detalle de red neuronal concreta; entrenada con mjlab-microduck 0.1.0) |
| Parametros totales | no disponible |
| Parametros activos | no disponible (no es MoE) |
| Longitud de contexto | no disponible (control a 50 Hz; observación de 61 dimensiones) |
| Tipos de cuantizacion | no disponible (pesos distribuidos en ONNX; el README no menciona cuantizaciones) |
| Idiomas soportados | no disponible (no es un modelo de lenguaje) |
| Licencia | no disponible |
| Formato de pesos | ONNX (`policy.onnx`) y `manifest.json` con esquema 2 del manifiesto de políticas de microduck |

## Arquitectura y entrenamiento

La política se entrena con aprendizaje por refuerzo utilizando el framework `mjlab-microduck` (versión 0.1.0, commit `1efd853be`) sobre la tarea `Mjlab-SockHeist6m-MicroDuck` del repositorio `pollen-robotics/microduck-challenges`, rama `daily-1`. El comando de entrenamiento registrado usa 4096 entornos paralelos (`--env.scene.num-envs 4096`), 600 iteraciones máximas (`--agent.max-iterations 600`), semilla 3 y TensorBoard como logger. El checkpoint publicado corresponde al paso 330. El modelo no expone detalles de su red neuronal (número de capas, activaciones o parámetros), y el README indica explícitamente que no hay reproducibilidad a nivel de bits entre máquinas: repetir la misma ejecución proporciona una política comparable, no los mismos pesos.

No se documentan datos de pre-entrenamiento en texto ni procesos de RLHF o DPO, ya que el entrenamiento es de simulación física a través de un entorno de control robótico. La horizontalidad del control (50 Hz, 61 observaciones, 14 acciones) define la interfaz de inferencia.

## Capacidades

- Generación de marcha perpetua para el robot microduck: la política se ejecuta de forma continua hasta que el operador envía una orden de parada.
- Procedimiento de carga en el robot mediante `sudo robotctl policy load <slot> GinDuck/microduck-sock-heist-6m-daily-1-ag`.
- Normalización de observaciones embebida en el ONNX: acepta observaciones crudas de 61 dimensiones.
- Control a 50 Hz con 14 acciones de salida.
- Integración por ranura de política (`policy slot`) en el daemon de microduck.
- Compatibilidad con el manifiesto de políticas de microduck (esquema 2).
- No dispone de capacidades de texto, visión, audio, tool calling, agentes o razonamiento multilingüe.

## Casos de uso

- Demostración de locomoción en robots microduck: la política se carga en una ranura y ejecuta una marcha perpetua, útil para presentar el resultado del reto `daily-1` en una sesión en directo.
- Carreras y competiciones de la Arena: el perfil de marcha (10 segundos sobre 6 metros) está orientado a pruebas de velocidad de los cuadrúpedos microduck en las que se persigue completar el recorrido de 6 m.
- Investigación en aprendizaje por refuerzo para locmoción: el repositorio de desafíos proporciona `uv.lock`, commit y semilla para reproducir el experimento y comparar políticas entrenadas con distintas semillas.
- Evaluación de nuevas recompensas o entornos: el modelo actúa como política base (checkpoint de una tarea concreta) sobre la que se puede medir el efecto de cambios en el entorno `Mjlab-SockHeist6m-MicroDuck`.
- Docencia y talleres de robótica: al cargarse con un único comando y no requerir preprocesado, sirve para explicar la cadena completa simulación-entrenamiento-despliegue en robots de bajo coste.
- Integración en la aplicación QuackPack: el enlace proporcionado permite seguir las carreras y copas del reto en el ecosistema del autor.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible. El único dato de rendimiento declarado en la model card es el cualitativo y de tarea: aproximadamente 10 segundos sobre 6 metros (velocidad media aproximada de 0,6 m/s). No se han facilitado valores de tasa de éxito, recompensa final ni comparaciones numéricas con otras políticas.

## Requisitos de hardware

- Inferencia en el robot: la política ONNX está pensada para ejecutarse en el ciclo de control a 50 Hz del microduck; el hardware objetivo es la propia plataforma robótica, no una GPU de servidor.
- VRAM estimada: no disponible; no se indican parámetros ni tamaño de pesos que permitan calcularla.
- GPU recomendadas para reentrenamiento: no disponible (el README no especifica GPU; el comando usa 4096 entornos paralelos, lo que normalmente exige GPU de gama alta, pero es inferencia, no dato confirmado).
- Cabe en GPU de consumo: no disponible.
- Opciones de despliegue: carga vía `robotctl` en el daemon de microduck; el formato ONNX permite otras vías de ejecución con Onnx Runtime, no documentadas en la model card.
- Latencia y throughput: no disponibles; la restricción operativa es sostener un ciclo de control a 50 Hz (20 ms por paso).

## Comparativa con modelos similares

No se han encontrado en la información disponible modelos comparables de la misma categoría (políticas RL para microduck) con datos de parámetros, contexto, rendimiento o licencia que permitan una comparativa numérica. Los checkpoints alternativos del mismo autor pertenecientes al reto `daily-1` (por ejemplo, variantes con distinta semilla) no aparecen documentados en la información proporcionada.

## Limitaciones y advertencias

- No se especifica licencia: no se puede confirmar si se permite uso comercial, modificación o redistribución. Antes de reutilizarla en producción es necesario contactar con el autor o consultar el repositorio de políticas.
- El propio README advierte de que el entrenamiento no es reproducible bit a bit entre máquinas: no es posible garantizar pesos idénticos replicando el comando.
- Rendimiento no cuantificado en métricas estándar: no hay tasa de éxito ni recompensa documentada, solo la aproximación de 10 s sobre 6 m.
- Política de una sola tarea (marcha "sock-heist" sobre 6 m) y de ejecución perpetua: no incorpora parada autónoma ni capacidades de recuperación de caídas documentadas.
- Sin datos de arquitectura, parámetros, idiomas ni cuantizaciones, lo que dificulta estimar requisitos de computación y comportamiento fuera del entorno de entrenamiento.
- Repositorio con 0 descargas en el momento de la consulta: no existe evidencia de validación por parte de terceros ni de uso en producción.
- Posible dependencia de la versión exacta de `mjlab-microduck` y del esquema 2 del manifiesto de microduck para la carga correcta en el robot.

## Enlaces

- Hugging Face: https://huggingface.co/GinDuck/microduck-sock-heist-6m-daily-1-ag
- Repositorio microduck (Pollen Robotics): https://github.com/pollen-robotics/microduck
- Repositorio de desafíos de entrenamiento: https://github.com/pollen-robotics/microduck-challenges
- Aplicación QuackPack: https://www.imundo.ch/quackpack/
