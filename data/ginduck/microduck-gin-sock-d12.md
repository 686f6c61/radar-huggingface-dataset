# GinDuck/microduck-gin-sock-d12

## Resumen

`microduck-gin-sock-d12` es una política de control motriz (locomoción) para el robot cuadrúpedo de código abierto microduck de Pollen Robotics. No es un modelo de lenguaje: es un agente de reinforcement learning exportado a ONNX que genera comandos de actuación a 50 Hz a partir de observaciones de 61 dimensiones y produce 14 acciones. El autor, GinDuck, lo publica como una "gait" o patrón de marcha perpetuo que se carga en una ranura de política del demonio `robotctl` del robot.

El modelo resuelve un problema muy concreto: dotar al microduck de una marcha estable y continua que se ejecuta indefinidamente hasta que se le indique lo contrario. Según la model card, las semillas 1 a 4 reproducen la política compuesta `composite-v14` de otro autor (rumezhak), mientras que la semilla 5 es propia de GinDuck y refina el segundo tramo de la semilla 2. El contexto de uso está claramente orientado a competiciones de robótica (Arena races y cups) seguidas mediante la aplicación QuackPack.

La relevancia es acotada pero clara para quien trabaja con el ecosistema microduck: proporciona un artefacto listo para desplegar en hardware real, con el normalizador de observaciones incrustado en el propio ONNX, lo que simplifica la integración. El repositorio es de tamaño 0.0 GB y no registra descargas ni likes en el momento de la consulta, por lo que se trata de una publicación muy reciente (diciembre de 2026) y de nicho.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | no disponible (política de reinforcement learning exportada a ONNX; no se detalla la topología de red) |
| Parametros totales | no disponible |
| Parametros activos | no aplica (no es un modelo MoE) |
| Longitud de contexto | no disponible (no aplica; entrada de 61-D por paso, sin ventana de contexto textual) |
| Tipos de cuantizacion | no disponible (se distribuye en ONNX; no se documentan variantes cuantizadas) |
| Idiomas soportados | no disponible (no es un modelo de lenguaje) |
| Licencia | no disponible |
| Formato de pesos | ONNX (`policy.onnx`) y manifiesto `manifest.json` (schema 2 del microduck policy manifest) |

## Arquitectura y entrenamiento

La información disponible no detalla la arquitectura de red interna (capas, anchuras, tipo de encoder). Lo que sí se documenta es la interfaz: observación de 61 dimensiones, 14 acciones y frecuencia de control de 50 Hz, con el normalizador de observaciones incrustado en `policy.onnx` de modo que se alimentan observaciones en crudo. El artefacto se exporta a ONNX, lo que permite su ejecución en el demonio del robot sin dependencias de frameworks de entrenamiento.

El entrenamiento se realizó con el repositorio `pollen-robotics/microduck_rl`, rama `talent-3`, commit `debcfcae0`, y el export se generó desde un checkout con cambios sin commitear, según la model card. Se menciona que las semillas 1 a 4 reproducen la política compuesta `composite-v14` de rumezhak y que la semilla 5 es propia del autor, partiendo del segundo tramo más rápido de la semilla 2 y aplicando un pulido posterior. No se especifican número de pasos de entrenamiento, composición del dataset, ni si hubo fases de RLHF/DPO (no aplicables en este dominio).

## Capacidades

- Locomoción continua y perpetua del microduck: la política se ejecuta hasta recibir una orden de parada, comportándose como una marcha cargada en una ranura de política.
- Control a 50 Hz con observaciones de 61 dimensiones y 14 acciones, adaptado a la interfaz nativa del demonio `robotctl`.
- Normalización de observaciones integrada en el ONNX, lo que permite alimentar observaciones en crudo sin preprocesado externo.
- Despliegue en hardware real mediante `robotctl policy load <slot> GinDuck/microduck-gin-sock-d12`.
- Compatibilidad con el manifiesto de políticas del microduck (schema 2), lo que facilita su gestión junto a otras políticas.
- No soporta tool calling, function calling, razonamiento multi-paso, capacidades multilingües, visión, audio ni modo de razonamiento: es exclusivamente una política motriz.

## Casos de uso

- Competiciones de robótica con microduck: cargar la política en una ranura y dejar que el robot ejecute la marcha durante una carrera o copa, aprovechando que es una política perpetua pensada para recorridos continuos.
- Demostraciones de locomoción en ferias y eventos: la política se ejecuta indefinidamente, lo que permite mostrar el robot en movimiento sin intervención manual constante.
- Evaluación comparativa de políticas: al seguir el manifiesto schema 2, se puede alternar entre esta marcha y otras políticas en la misma ranura para comparar comportamiento en el mismo hardware.
- Reproducción de resultados de entrenamiento: las semillas 1 a 4 reproducen `composite-v14`, lo que sirve para validar la cadena de entrenamiento y export del repositorio `microduck_rl`.
- Base para refinamiento posterior: la semilla 5, que parte del segundo tramo de la semilla 2 y se pule después, sirve como punto de partida para experimentos de ajuste de marcha.
- Integración en aplicaciones de seguimiento de competiciones: el contexto de QuackPack sugiere su uso en flujos donde se sigue la actividad del robot en iPhone durante eventos de la Arena.
- Pruebas de robustez en hardware real: al ser un ONNX autocontenido con normalizador incluido, simplifica las pruebas de despliegue en el robot sin depender del entorno de entrenamiento.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible.

## Requisitos de hardware

- VRAM estimada para inferencia: no disponible; el repositorio ocupa 0.0 GB y la política está pensada para ejecutarse en el propio robot, no en GPU de servidor.
- GPU recomendadas: no aplica para el despliegue previsto; la inferencia se realiza en el hardware del microduck a través del demonio `robotctl`.
- Compatibilidad con GPU de consumo: no disponible; el artefacto es ONNX y no se documentan requisitos de aceleración.
- Opciones de despliegue: `robotctl` (demonio del microduck) cargando la política en una ranura; ejecución de ONNX en el runtime del robot. No se documentan opciones como vLLM, llama.cpp, Ollama o TGI, que no aplican a este tipo de modelo.
- Latencia y throughput: se documenta una frecuencia de control de 50 Hz, lo que implica un ciclo de decisión de 20 ms; no se publican cifras de latencia adicionales.

## Comparativa con modelos similares

| Modelo | Tipo | Interfaz | Licencia | Disponibilidad |
|---|---|---|---|---|
| GinDuck/microduck-gin-sock-d12 | Política RL para microduck (ONNX) | 61-D obs, 14 acciones, 50 Hz | no disponible | Hugging Face |
| Política `composite-v14` de rumezhak | Política RL para microduck (referenciada en la model card) | no disponible | no disponible | no disponible (solo referencia) |
| Otras políticas del ecosistema microduck | Políticas RL para el mismo robot | Variable según manifiesto schema 2 | no disponible | Repositorio `pollen-robotics/microduck_rl` |

No se dispone de datos de parámetros, contexto ni rendimiento de las alternativas para una comparación cuantitativa; la comparación se limita al ámbito de aplicación y al formato de distribución.

## Limitaciones y advertencias

- No es un modelo de lenguaje: no procesa texto, no razona y no admite instrucciones en lenguaje natural; cualquier expectativa en ese sentido es un error de categoría.
- La licencia no está disponible, lo que impide confirmar si el uso comercial está permitido; conviene contactar con el autor antes de integrarlo en productos.
- El export se generó desde un checkout con cambios sin commitear, lo que reduce la reproducibilidad exacta del artefacto a partir del commit indicado.
- Las semillas 1 a 4 dependen de la política `composite-v14` de rumezhak; la atribución y las condiciones de reutilización de ese trabajo no se detallan.
- No se documentan sesgos, tasas de alucinación ni limitaciones de contexto o idioma porque no aplican a este tipo de modelo; en su lugar, el riesgo principal es de comportamiento físico impredecible en el robot.
- No se publican métricas de robustez, estabilidad de la marcha ni comportamiento ante perturbaciones, lo que limita la evaluación previa al despliegue.
- El repositorio no registra descargas ni likes, y la documentación es mínima; la madurez y el soporte del artefacto son inciertos.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/GinDuck/microduck-gin-sock-d12
- Repositorio microduck: https://github.com/pollen-robotics/microduck
- Repositorio de entrenamiento: `pollen-robotics/microduck_rl` (rama `talent-3`, commit `debcfcae0`)
- Aplicación QuackPack: https://www.imundo.ch/quackpack/
- Documentación del manifiesto de políticas: `docs/policy-manifest.md` en el repositorio del demonio (no se proporciona URL directa)
