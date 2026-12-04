# GinDuck/microduck-tug-norris-h10

## Resumen

Tug Norris es una política de control para el robot cuadrúpedo microduck de Pollen Robotics, publicada por el usuario GinDuck en Hugging Face. No se trata de un modelo de lenguaje, sino de una red neuronal entrenada por refuerzo que genera una marcha (gait) perpetua a 50 Hz a partir de observaciones de 61 dimensiones y produce 14 acciones de control. El modelo se distribuye en formato ONNX y se carga directamente en una ranura de política del daemon `robotctl` del robot.

El modelo es un fine-tune por mezcla de pesos (weight blend) de dos redes públicas: un 90 % de `jrubiosainz/microduck-tug-cup4-c3-26d45bed` y un 10 % de `suraj-phanindra/tug-hc10-aifund`, ambas derivadas a su vez de `SSH111111/tug-p10`. La mezcla fue seleccionada por el autor mediante hill-climbing sobre su propia réplica local de la competición de copas (cup) y su tabla de ratings, con secuencias aportadas por los autores de los modelos base.

Su relevancia es acotada pero concreta: sirve como política lista para desplegar en el robot microduck dentro del ecosistema QuackPack (aplicación para iPhone que retransmite las carreras de la Arena) y como ejemplo de metodología de mezcla de políticas RL para robótica de bajo coste. No hay información pública sobre arquitectura interna, número de parámetros ni datos de entrenamiento más allá de la referencia al repositorio `pollen-robotics/microduck_rl`.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | No disponible (política RL para robótica; red neuronal no especificada) |
| Parametros totales | No disponible |
| Parametros activos | No aplica (no es MoE) |
| Longitud de contexto | No aplica (política de control, no modelo de lenguaje) |
| Tipos de cuantizacion | No disponible; se distribuye en ONNX (probablemente FP32) |
| Idiomas soportados | No aplica (no procesa lenguaje) |
| Licencia | No disponible |
| Formato de pesos | ONNX (`policy.onnx`) + `manifest.json` (schema 2 del manifiesto de políticas microduck) |
| Dimension de observacion | 61 |
| Dimension de accion | 14 |
| Frecuencia de control | 50 Hz |
| Modelo base | `jrubiosainz/microduck-tug-cup4-c3-26d45bed` (fine-tune por mezcla) |
| Repo de entrenamiento | `pollen-robotics/microduck_rl`, branch `talent-3`, commit `debcfcae0` |

## Arquitectura y entrenamiento

La información disponible no detalla la arquitectura interna de la red (capas, anchuras, función de activación). Se sabe que es una política de reinforcement learning entrenada en el repositorio `pollen-robotics/microduck_rl` (branch `talent-3`, commit `debcfcae0`) y que opera como controlador reactivo: recibe observaciones crudas de 61 dimensiones y emite 14 acciones a 50 Hz de forma continua ("perpetua", en palabras del autor), sin condición de terminación explícita.

El proceso de creación no es un entrenamiento desde cero, sino una mezcla de pesos: 90 % de `jrubiosainz/microduck-tug-cup4-c3-26d45bed` y 10 % de `suraj-phanindra/tug-hc10-aifund`. La proporción se eligió mediante hill-climbing sobre una tabla de ratings construida por el autor con secuencias de evaluación de ambos contribuyentes, en una réplica local de la competición de copas. El normalizador de observaciones está embebido en `policy.onnx`, de modo que el robot puede alimentar observaciones sin preprocesado externo.

## Capacidades

- Generación de una marcha (gait) perpetua para el robot microduck a 50 Hz.
- Control locomotor a partir de observaciones propioceptivas de 61 dimensiones (sin visión ni sensores externos indicados).
- Producción de 14 acciones de control continuas por paso de inferencia.
- Integración directa con el daemon `robotctl` mediante carga en una ranura de política.
- Inferencia autocontenida: el normalizador de observaciones va incluido en el ONNX.
- Compatibilidad con el ecosistema QuackPack y la Arena de competición de copas.
- No soporta tool calling, agentes, razonamiento multi-paso ni capacidades multilingües (no es un modelo de lenguaje).

## Casos de uso

- Despliegue inmediato en robot microduck: cargar la política con `sudo robotctl policy load <slot> GinDuck/microduck-tug-norris-h10` para obtener una marcha funcional sin entrenamiento adicional, gracias al manifiesto schema 2 y al normalizador embebido.
- Competición en la Arena QuackPack: usar la política como participante en las carreras de copas retransmitidas por la app, aprovechando que fue seleccionada precisamente por su rendimiento en la réplica local de la competición.
- Baseline para investigación en RL robótico: servir como punto de partida o referencia de rendimiento al comparar nuevas políticas entrenadas en `microduck_rl`, dado que el autor publica la receta de mezcla y el commit exacto.
- Estudio de weight blending en políticas RL: analizar cómo una mezcla 90/10 de dos fine-tunes mejora (o no) respecto a cada componente, replicando la metodología de hill-climbing sobre ratings.
- Demostraciones educativas de robótica de bajo coste: mostrar locomoción cuadrúpeda aprendida en hardware accesible, con un flujo de despliegue de un solo comando.
- Evaluación de robustez de políticas perpetuas: probar el comportamiento del gait en condiciones no vistas (terrenos, cargas) para caracterizar los límites del controlador reactivo.
- Integración en pipelines de experimentación: sustituir la política en una ranura para comparar marchas de distintos autores dentro del mismo daemon y misma interfaz ONNX.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la información disponible. El autor menciona que la mezcla fue elegida mediante hill-climbing sobre su tabla de ratings en una réplica local de la competición, pero no se aportan cifras, métricas ni clasificaciones numéricas.

## Requisitos de hardware

- VRAM estimada: no disponible; el tamaño del repositorio es de 0,0 GB, lo que sugiere un modelo muy pequeño (probablemente de pocos miles de parámetros), apto para ejecución en CPU.
- GPU recomendadas: no se especifican; por el tamaño y el formato ONNX, la inferencia en CPU del propio robot o de un equipo embebido debería ser suficiente a 50 Hz.
- ¿Cabe en GPU de consumo? Sí, con altísima probabilidad dado el tamaño del artefacto, aunque no hay confirmación explícita del autor.
- Opciones de despliegue: daemon `robotctl` del microduck (carga de política en ranura), runtime ONNX estándar (ONNX Runtime) para inferencia fuera del robot.
- Latencia y throughput: no disponibles; el requisito de diseño es 50 Hz (20 ms por paso) y el modelo está pensado para cumplirlo en el hardware del robot.

## Comparativa con modelos similares

| Modelo | Dimension observacion | Acciones | Frecuencia | Formato | Licencia | Relacion |
|---|---|---|---|---|---|---|
| GinDuck/microduck-tug-norris-h10 | 61 | 14 | 50 Hz | ONNX | No disponible | Mezcla 90/10 de los dos siguientes |
| jrubiosainz/microduck-tug-cup4-c3-26d45bed | 61 | 14 | 50 Hz | ONNX | No disponible | Componente principal (90 %) |
| suraj-phanindra/tug-hc10-aifund | 61 | 14 | 50 Hz | ONNX | No disponible | Componente secundario (10 %) |
| SSH111111/tug-p10 | 61 | 14 | 50 Hz | ONNX | No disponible | Ancestro común de los tres |

No se dispone de métricas de rendimiento comparadas entre estas políticas en la información proporcionada.

## Limitaciones y advertencias

- No es un modelo de lenguaje: no procesa texto, no razona y no tiene capacidades de tool calling ni agentes.
- Licencia no disponible: no se puede confirmar si el uso comercial está permitido; conviene contactar con el autor antes de un despliegue productivo.
- Política "perpetua" sin condición de parada explícita: el robot seguirá ejecutando el gait hasta que se le indique lo contrario, lo que exige supervisión y mecanismos externos de seguridad.
- Controlador reactivo sin visión: depende solo de observaciones propioceptivas de 61 dimensiones; su comportamiento ante obstáculos o terrenos no vistos no está documentado.
- Selección basada en una réplica local de la competición: el rendimiento puede no transferir exactamente a la Arena oficial ni a condiciones reales distintas.
- Sin datos de entrenamiento ni arquitectura publicados: difícil auditar el modelo o reproducir el resultado más allá del commit `debcfcae0` del repo `microduck_rl`.
- Riesgo de sobreajuste a la dinámica del simulador o del entorno de evaluación del autor, no cuantificado.
- Cero descargas y cero likes en el momento de la consulta: sin validación comunitaria independiente.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/GinDuck/microduck-tug-norris-h10
- Modelo base: https://huggingface.co/jrubiosainz/microduck-tug-cup4-c3-26d45bed
- Componente secundario de la mezcla: https://huggingface.co/suraj-phanindra/tug-hc10-aifund
- Ancestro común: https://huggingface.co/SSH111111/tug-p10
- Repositorio del robot microduck: https://github.com/pollen-robotics/microduck
- Repositorio de entrenamiento RL: `pollen-robotics/microduck_rl` (branch `talent-3`, commit `debcfcae0`)
- Documentación del manifiesto de políticas: `docs/policy-manifest.md` en el repositorio del daemon
- App QuackPack (Arena en iPhone): https://www.imundo.ch/quackpack/
