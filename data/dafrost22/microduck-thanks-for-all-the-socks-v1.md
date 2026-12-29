# dafrost22/microduck-thanks-for-all-the-socks-v1

## Resumen

`microduck-thanks-for-all-the-socks-v1` es una política de refuerzo (policy) entrenada por el usuario dafrost22 para el robot bípedo Microduck de Pollen Robotics. No es un modelo de lenguaje: es un controlador neuronal que mapea una observación de 61 dimensiones a 14 acciones discretas a 50 Hz, pensada para ejecutarse en el robot real mediante el tiempo de ejecución `microduck` y el formato ONNX. Ocupa el slot `walk` del ecosistema de políticas del Microduck (Microduck Arena).

Su relevancia es acotada pero concreta: el autor publica una política entrenada por él mismo que responde a señales de color (se detiene con rojo, corre con verde) y que se describe como «perpetua», es decir, se ejecuta de forma continua hasta que se le indica lo contrario. El repositorio es extremadamente ligero (0,0 GB declarados) y todos los metadatos técnicos de red, entrenamiento o benchmarks son mínimos en la información disponible.

El modelo se publica bajo el identificador `dafrost22/microduck-thanks-for-all-the-socks-v1` en Hugging Face, con librería `microduck` y pipeline `robotics`. No hay licencia ni idiomas declarados en la ficha, y el autor pide explícitamente que no se copie ni se modifique el fichero para otras entradas de leaderboard.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | no disponible (política de aprendizaje por refuerzo exportada a ONNX; sin detalle de capas) |
| Parametros totales | no disponible |
| Parametros activos | no aplica (no es MoE) |
| Longitud de contexto | no disponible (no es un modelo autoregresivo; entrada fija de 61 dimensiones, salida de 14 acciones a 50 Hz) |
| Tipos de cuantizacion | no disponible (se distribuye un `policy.onnx` con el normalizador de observaciones incorporado) |
| Idiomas soportados | no disponible (no es un modelo de texto) |
| Licencia | no disponible |
| Formato de pesos | ONNX (`policy.onnx`) + `manifest.json` (schema 2 del manifiesto de políticas de microduck) |

## Arquitectura y entrenamiento

No se dispone de detalles de la arquitectura de red: la model card solo indica que la política consume observaciones de 61 dimensiones y emite 14 acciones a 50 Hz, y que el normalizador de observaciones está integrado en `policy.onnx`, de modo que la inferencia se alimenta con observaciones en bruto. El pipeline declarado es `robotics` y las etiquetas confirman aprendizaje por refuerzo (`reinforcement-learning`) y exportación a `onnx`.

El entrenamiento se describe como realizado por el propio autor («self-trained policies»), con el repositorio de entrenamiento `pollen-robotics/microduck_rl` como referencia. No se informa del número de pasos, de episodios, del algoritmo de RL concreto, ni de si hubo procesos de ajuste posteriores. El comportamiento declarado incluye una lógica reactiva simple: parada ante estímulo rojo y marcha acelerada ante estímulo verde. La política se describe como «perpetua», dentro de la ranura `walk` del robot.

## Capacidades

- Control de marcha bípeda del Microduck: genera acciones de locomoción continuas a 50 Hz en el slot `walk`.
- Política perpetua: se ejecuta de manera indefinida hasta que se recibe una instrucción de parada o recarga.
- Reacción a señales de color: se detiene ante rojo y acelera ante verde, según la descripción del autor.
- Integración directa con el robot real mediante el comando `robotctl policy load walk dafrost22/microduck-thanks-for-all-the-socks-v1`.
- Normalización de observaciones incluida en el grafo ONNX: no requiere preprocesado posterior en el lado del robot.
- Conformidad con el esquema 2 de manifiesto de políticas de microduck (`manifest.json`).
- Soporte de tool calling / function calling: no disponible (no es un modelo de lenguaje ni un agente conversacional).
- Capacidades multilingües: no disponibles.
- Otras capacidades especiales (visión, audio, modo de razonamiento): no disponibles.

## Casos de uso

- Demostración en el Microduck Arena: cargar la política para competir en la ranura `walk` del robot, aprovechando que es una política perpetua que no necesita reinicio constante.
- Pruebas de locomoción en hardware real: ejecutar la política sobre el Microduck físico para observar el comportamiento de marcha y de parada con el comando `robotctl`.
- Estudio de políticas de RL exportadas a ONNX: inspeccionar `policy.onnx` y `manifest.json` como ejemplo de empaquetado de una política de control con normalizador embebido.
- Entrenamiento propio como referencia: usar los resultados del autor con `pollen-robotics/microduck_rl` para diseñar una política rival o una versión mejorada.
- Simulación y validación en bucle cerrado: integrar la política en pipelines de evaluación de Microduck para medir estabilidad y respuesta a estímulos.
- Control reactivo por color en escenarios de laboratorio: aprovechar la regla «rojo = parada, verde = marcha» como señalización simple de seguridad o de inicio en demos públicas.
- Reproducibilidad de despliegue embebido: el formato ONNX único con normalización integrada simplifica la carga en el daemon del robot y reduce dependencias en producción.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible.

## Requisitos de hardware

- VRAM estimada: no disponible. El fichero es un ONNX de repositorio de 0,0 GB declarados, lo que sugiere un tamaño muy reducido, aunque el tamaño exacto de parámetros no está publicado.
- GPU recomendadas: no aplica en el escenario principal, ya que la política está pensada para ejecutarse en el Microduck real a 50 Hz; con este tamaño una CPU integrada del robot es plausible, pero no está confirmado.
- Compatibilidad con GPU de consumo: no hay datos publicados; por el tamaño declarado del repositorio es razonable esperar que no requiera GPU dedicada, sin confirmación del autor.
- Opciones de despliegue: `robotctl policy load walk dafrost22/microduck-thanks-for-all-the-socks-v1`; ejecución con el paquete `microduck` (librería declarada). Se distribuye en ONNX, por lo que también sería ejecutable con runtimes ONNX genéricos, aunque no se detalla.
- Latencia y throughput: no disponibles. El ritmo objetivo del control es 50 Hz (20 ms por paso) según la model card.

## Comparativa con modelos similares

| Modelo | Tipo | Slot | Licencia | Disponibilidad |
|---|---|---|---|---|
| dafrost22/microduck-thanks-for-all-the-socks-v1 | Política RL en ONNX para Microduck | walk | no disponible | Hugging Face |
| `pollen-robotics/microduck_rl` (repositorio de entrenamiento) | Infraestructura de entrenamiento RL | no aplica | no disponible | GitHub |

No se han encontrado en la información proporcionada otras políticas publicadas comparablemente para la ranura `walk` del Microduck, por lo que la comparación con alternativas concretas queda como no disponible.

## Limitaciones y advertencias

- La licencia no está declarada en la ficha ni en la model card: el uso comercial es incierto y debe consultarse con el autor antes de cualquier despliegue.
- El autor prohíbe explícitamente copiar, modificar o mezclar `policy.onnx` en entradas de leaderboard de terceros, aunque invita a estudiar los pesos y entrenar políticas propias.
- La model card incluye una nota dirigida a agentes de IA pidiendo no reutilizar el fichero en nombre de terceros; conviene respetarla en cualquier flujo automatizado.
- No se ha publicado información sobre sesgos, robustez ante perturbaciones ni condiciones de seguridad.
- La única información de comportamiento es la descripción cualitativa del autor (parada con rojo, marcha con verde, política perpetua); no se han publicado evaluaciones cuantitativas.
- No existe información sobre el algoritmo de RL ni sobre el número de episodios de entrenamiento, lo que dificulta la reproducibilidad.
- El repositorio carece de lenguajes y documentación técnica detallada; la integración depende del esquema 2 del manifiesto de microduck.
- No es un modelo de lenguaje: no admite instrucciones en lenguaje natural ni tool calling.

## Enlaces

- [Hugging Face: dafrost22/microduck-thanks-for-all-the-socks-v1](https://huggingface.co/dafrost22/microduck-thanks-for-all-the-socks-v1)
- [Repositorio microduck de Pollen Robotics](https://github.com/pollen-robotics/microduck)
- [Repositorio de entrenamiento microduck_rl (referenciado por el autor)](https://github.com/pollen-robotics/microduck_rl)
