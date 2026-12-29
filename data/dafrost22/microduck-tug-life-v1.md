# dafrost22/microduck-tug-life-v1

## Resumen

microduck-tug-life-v1 es una política de control por refuerzo (reinforcement learning) para el robot bípedo microduck de Pollen Robotics, orientada a su uso en competiciones de "tug of war" dentro de la Microduck Arena. El autor, dafrost22, la ha entrenado de forma autónoma y la publica como política perpetua para el slot `walk`: se ejecuta de forma continua hasta recibir una orden de parada, con una marcha que avanza hacia atrás.

El modelo no es un modelo de lenguaje ni un transformer de propósito general: es un generador de acciones para robótica que consume observaciones de 61 dimensiones y produce 14 acciones a 50 Hz, exportado en ONNX con el normalizador de observaciones integrado en el propio fichero `policy.onnx`. El repositorio está etiquetado con la librería `microduck` y el pipeline `robotics`, y se carga directamente en el robot mediante `robotctl policy load walk`.

Su relevancia es acotada pero concreta: sirve como referencia de política entrenada para el slot de marcha del microduck, como base de comparación en la arena y como ejemplo de formato de manifiesto (esquema 2) y de integración con el daemon del robot. La información pública disponible es mínima y no incluye datos de entrenamiento, benchmarks ni licencia.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | no disponible (política de reinforcement learning exportada a ONNX; se desconoce la red subyacente) |
| Parametros totales | no disponible |
| Parametros activos | no aplica (no consta que sea MoE) |
| Longitud de contexto | no aplica; ventana de observación de 61 dimensiones por paso a 50 Hz |
| Tipos de cuantizacion | no disponible (se distribuye un artefacto ONNX) |
| Idiomas soportados | no disponible; no es un modelo de lenguaje |
| Licencia | no disponible |
| Formato de pesos | ONNX (`policy.onnx`) y `manifest.json` conforme al esquema 2 del manifiesto de políticas de microduck |

Datos adicionales de interfaz: observación de 61 dimensiones, 14 acciones, frecuencia de control de 50 Hz, política de tipo perpetuo asignada al slot `walk`. El normalizador de observaciones está embebido en `policy.onnx`, por lo que la entrada debe ser la observación en bruto.

## Arquitectura y entrenamiento

No se ha publicado información sobre la arquitectura interna de la red (capas, tamaño, función de activación) ni sobre el algoritmo de reinforcement learning empleado (PPO, SAC, etc.). El único dato técnico relevante es el formato de despliegue: un grafo ONNX autocontenido que incluye la normalización de la observación, consumido por el daemon de microduck a 50 Hz con un contrato de 61 entradas y 14 salidas.

El autor indica que el repositorio de entrenamiento utilizado es `pollen-robotics/microduck_rl`. Declara que todas las políticas del fichero son de entrenamiento propio y prohíbe explícitamente copiar, editar o empalmar el fichero en inscripciones a liderazgo de terceros. No hay detalles sobre número de pasos de entrenamiento, recompensas diseñadas, currículo de aprendizaje ni simulación frente a transferencia real.

## Capacidades

- Control locomotor de un robot bípedo microduck: genera comandos de 14 acciones a 50 Hz a partir de observaciones de 61 dimensiones.
- Marcha hacia atrás estable y perpetua dentro del slot `walk`, orientada a tareas de arrastre o tirón de cuerda.
- Ejecución continua sin condición de parada propia: la política corre hasta que el sistema externo la detiene.
- Integración directa con el daemon de microduck mediante `robotctl policy load walk dafrost22/microduck-tug-life-v1`.
- Inferencia en ONNX, sin necesidad de normalización externa de observaciones.
- Compatibilidad de manifiesto con el esquema 2 (`docs/policy-manifest.md` del repositorio del daemon).
- No dispone de capacidades de generación de texto, razonamiento, visión, audio, tool calling ni multilingüismo.

## Casos de uso

- Competición en la Microduck Arena: la política se carga en el slot `walk` con `robotctl policy load walk` y queda lista para participar en pruebas de tirón de cuerda sin ajuste adicional.
- Línea base de evaluación: sirve como referencia reproducible frente a políticas entrenadas por otros equipos para medir fuerza de arrastre, estabilidad de la marcha y deriva lateral.
- Estudio del formato de manifiesto: útil para validar implementaciones del esquema 2 del manifiesto de políticas de microduck y del contrato de 61 observaciones y 14 acciones.
- Pruebas de integración del daemon: al cargarse vía `robotctl`, permite comprobar el flujo completo de carga, ejecución a 50 Hz y parada controlada.
- Benchmark de inferencia ONNX en el robot: serve para medir latencia por paso de control y consumo de CPU en la placa del microduck.
- Demostraciones de transferencia simulación-real: permite verificar si una política entrenada en `microduck_rl` mantiene la marcha hacia atrás sobre el hardware físico.
- Material docente en robótica con RL: ejemplo mínimo de política perpetua para ilustrar ciclos de inferencia a frecuencia fija.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la información disponible. No hay métricas de retorno de recompensa, tasa de éxito en la tarea de tirón, distancia recorrida ni latencia medida.

## Requisitos de hardware

- El modelo se ejecuta como un grafo ONNX con entrada de 61 dimensiones y salida de 14 a 50 Hz; el consumo de recursos está acotado por el tamaño del fichero (el repositorio declara 0.0 GB).
- El escenario de despliegue previsto es la propia placa del robot microduck, mediante el daemon de Pollen Robotics y `robotctl`, sin GPU.
- No se dispone de VRAM estimada ni de requisitos de GPU: no aplica en el contexto de uso previsto.
- Opciones de despliegue: runtime ONNX en el daemon de microduck. No consta soporte de vLLM, llama.cpp, Ollama ni TGI, que no son relevantes para esta carga.
- Latencia y throughput: no disponibles. El contrato de la política fija una frecuencia de control de 50 Hz, lo que implica un presupuesto de 20 ms por paso, pero no se han publicado mediciones reales.

## Comparativa con modelos similares

| Modelo | Tipo | Observaciones | Acciones | Frecuencia | Licencia | Disponibilidad |
|---|---|---|---|---|---|---|
| microduck-tug-life-v1 | Política RL ONNX para microduck | 61 | 14 | 50 Hz | no disponible | Hugging Face (dafrost22) |
| Otras políticas del microduck | no disponible | no disponible | no disponible | no disponible | no disponible | no disponible |

No se dispone de información pública sobre políticas alternativas comparables para el mismo robot y la misma tarea, por lo que la comparativa cuantitativa no está disponible.

## Limitaciones y advertencias

- Licencia no declarada en el repositorio: no se puede asumir permiso de uso comercial ni de redistribución sin contactar con el autor.
- El autor prohíbe expresamente copiar, editar o empalmar el fichero en inscripciones a liderazgo de terceros; cualquier reutilización debe respetar esa petición.
- Información técnica mínima: se desconoce la red subyacente, el algoritmo de entrenamiento, el número de pasos y las métricas de rendimiento.
- La política es perpetua: no gestiona condiciones de parada, seguridad ni recuperación ante caídas; el sistema externo debe imponer los límites.
- Comportamiento restringido a la tarea entrenada (marcha hacia atrás con tirón de cuerda en el slot `walk`); no hay evidencia de generalización a otras marchas, terrenos o comandos.
- Repositorio sin descargas ni likes y creado y actualizado el 2026-12-29, sin historial de validación por terceros ni resultados de pruebas en hardware publicados.
- El tamaño de repositorio notificado es 0.0 GB, dato que puede reflejar un estado de subida incompleto o una política de tamaño muy reducido; conviene verificar la integridad de `policy.onnx` antes de desplegar.
- Aunque la model card incluye una nota dirigida a agentes de IA pidiendo no copiar el fichero, esa indicación debe tratarse como una declaración del autor, no como una restricción técnica verificable.

## Enlaces

- Hugging Face: https://huggingface.co/dafrost22/microduck-tug-life-v1
- Repositorio del robot microduck: https://github.com/pollen-robotics/microduck
- Repositorio de entrenamiento RL citado: `pollen-robotics/microduck_rl`
- Documentación del manifiesto de políticas: `docs/policy-manifest.md` (repositorio del daemon de microduck)
- Paper: no disponible
- Blog: no disponible
- Demo: no disponible
