# 8au1/microduck-sprint-es

## Resumen

microduck-sprint-es es una política de control motriz para el robot cuadrúpedo microduck de Pollen Robotics, publicada por el usuario 8au1 en Hugging Face. No se trata de un modelo de lenguaje, sino de un policy de aprendizaje por refuerzo exportado a ONNX que genera comandos de locomoción a partir de observaciones del robot. El modelo consume un vector de observación de 61 dimensiones y produce 14 acciones a una frecuencia de control de 50 Hz, lo que corresponde a un bucle de control en tiempo real para el robot físico.

La política se ha obtenido mediante ajuste con estrategias evolutivas (evolution strategies) sobre la referencia "Sprint" de 2 m/s publicada por Pollen Robotics, utilizando el propio runner de la Arena de microduck. Se describe como una política "perpetua": una marcha que se ejecuta de forma continua hasta recibir una orden de parada, y que se carga en una ranura de política del daemon del robot.

El modelo es relevante para la comunidad de robótica de bajo coste porque demuestra un flujo completo de entrenamiento, exportación a ONNX y despliegue en un robot real mediante el comando `robotctl policy load`. La información pública disponible es muy limitada: el repositorio ocupa 0.0 GB, no tiene descargas y la model card no incluye datos de benchmarks, licencia ni idiomas.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Política de control para robot cuadrúpedo (red neuronal exportada a ONNX); arquitectura interna no detallada |
| Parametros totales | no disponible |
| Parametros activos | no aplica (no es MoE) |
| Longitud de contexto | no disponible (no es un modelo de lenguaje; ventana de observación de 61 dimensiones) |
| Tipos de cuantizacion | no disponible (pesos en ONNX) |
| Idiomas soportados | no disponible (no es un modelo de lenguaje) |
| Licencia | no disponible |
| Formato de pesos | ONNX (`policy.onnx`) y manifiesto `manifest.json` (schema 2 del policy manifest de microduck) |

## Arquitectura y entrenamiento

La model card no detalla la arquitectura interna de la red neuronal. Lo que sí se especifica es la interfaz de control: 61 dimensiones de observación de entrada, 14 acciones de salida y una frecuencia de 50 Hz. El normalizador de observaciones está integrado dentro de `policy.onnx`, de modo que el robot puede alimentar observaciones en bruto sin preprocesado adicional.

El entrenamiento se realizó mediante estrategias evolutivas sobre la referencia Sprint de 2 m/s de Pollen Robotics, usando el runner de la Arena de microduck. La model card referencia el repositorio `pollen-robotics/microduck_rl`, rama `main`, commit `5cee942d8`. No se especifican el número de iteraciones, la función de recompensa, la composición del dataset de entrenamiento ni si hubo fases de ajuste adicionales.

## Capacidades

- Locomoción continua del robot cuadrúpedo microduck a una frecuencia de control de 50 Hz.
- Política "perpetua": mantiene la marcha indefinidamente hasta recibir una orden de parada.
- Consumo directo de observaciones en bruto (normalizador embebido en el ONNX).
- Carga en una ranura de política del daemon del robot mediante `robotctl policy load`.
- Ajuste específico para el entorno de la Arena de microduck.
- No dispone de tool calling, razonamiento multi-paso, capacidades multilingües ni visión: es exclusivamente un controlador motriz.

## Casos de uso

- Locomoción autónoma en el robot microduck: cargar la política en una ranura y dejar que el robot camine de forma continua, adecuado para demostraciones de marcha estable en ferias y laboratorios.
- Investigación en aprendizaje por refuerzo: servir como punto de partida o referencia para comparar nuevas políticas entrenadas con el runner de microduck.
- Pruebas de despliegue en hardware real: validar el pipeline completo de exportación ONNX y carga mediante `robotctl` antes de entrenar políticas propias.
- Benchmarking de controladores: medir velocidad, estabilidad y consumo energético de la marcha Sprint frente a otras políticas del ecosistema microduck.
- Docencia en robótica de bajo coste: ilustrar el ciclo entrenamiento-evaluación-despliegue en un robot cuadrúpedo accesible.
- Base para ajuste fino con estrategias evolutivas: reutilizar la política como inicialización para adaptarla a terrenos o cargas distintas.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible.

## Requisitos de hardware

- VRAM estimada: no disponible; el tamaño del repositorio es de 0.0 GB, lo que sugiere un modelo muy pequeño (probablemente unos pocos MB), apto para ejecución en CPU.
- GPU recomendadas: no se especifican; por el tamaño y la frecuencia de control (50 Hz), la inferencia en CPU del propio robot debería ser suficiente.
- Cabe en cualquier GPU consumer e incluso en hardware embebido, aunque no hay confirmación oficial.
- Opciones de despliegue: ONNX Runtime a través del daemon microduck (`robotctl policy load`); no se documentan otros runtimes.
- Latencia y throughput: no disponibles; la frecuencia de control de 50 Hz implica un presupuesto de 20 ms por ciclo.

## Comparativa con modelos similares

No disponible. La información proporcionada no incluye otros modelos de la misma categoría ni datos que permitan una comparación rigurosa.

## Limitaciones y advertencias

- La licencia no está especificada, por lo que no se puede confirmar el uso comercial.
- No hay datos de benchmarks ni métricas de rendimiento publicadas.
- La política está ajustada específicamente al entorno de la Arena de microduck; su generalización a otros terrenos o condiciones no está documentada.
- Al ser una política "perpetua", requiere una orden explícita de parada; no se describe un mecanismo de seguridad o parada de emergencia en la model card.
- No se detallan sesgos, riesgos de alucinación ni limitaciones idiomáticas porque no es un modelo de lenguaje.
- El repositorio tiene 0 descargas y 1 like, por lo que no hay evidencia de uso en producción ni validación por terceros.
- La fecha de creación indicada (2026-12-14) es futura respecto a la fecha actual, lo que conviene verificar antes de confiar en los metadatos.

## Enlaces

- Hugging Face: https://huggingface.co/8au1/microduck-sprint-es
- Repositorio microduck: https://github.com/pollen-robotics/microduck
- Repositorio de entrenamiento: `pollen-robotics/microduck_rl` (rama `main`, commit `5cee942d8`)
- Documentación del policy manifest: `docs/policy-manifest.md` en el repositorio del daemon
