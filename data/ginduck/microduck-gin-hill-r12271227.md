# GinDuck/microduck-gin-hill-r12271227

## Resumen

Microduck-gin-hill-r12271227 (QuackPack Hill r27c) es una política de control para el robot bípedo microduck de Pollen Robotics, distribuida como un repositorio de Hugging Face y exportada en formato ONNX. El autor es GinDuck, usuario de Hugging Face, y el modelo se etiqueta como «robótica» y «reinforcement-learning»: no es un modelo de lenguaje, sino una política entrenada por aprendizaje por refuerzo para mover el robot a 50 Hz a partir de observaciones de 61 dimensiones y devolviendo 14 acciones.

El modelo es relevante ahora porque el ecosistema microduck permite cargar políticas de terceros en el robot real mediante una única orden (`robotctl policy load`), y este paquete recombina ejecuciones públicas de otros autores (dafrost22 y jrubiosainz) en lugar de entrenar desde cero. Es, por tanto, un ejemplo de compartición y remezcla de políticas entre la comunidad, con una marca muy clara en la model card: «simulation only».

No hay información publicada sobre parámetros, contexto, idiomas ni benchmarks, como corresponde a una política de robótica y no a un modelo generativo. Todos los datos cuantitativos disponibles se limitan a la interfaz del modelo (61-D observación, 14 acciones, 50 Hz) y a los metadatos del repositorio.

## Especificaciones técnicas

| Parámetro | Valor |
|---|---|
| Arquitectura | Política de robótica entrenada por RL; estructura de red no disponible |
| Parámetros totales | No disponible |
| Parámetros activos | No disponible |
| Longitud de contexto | No aplica (no es un modelo de lenguaje) |
| Tipos de cuantización | No disponible |
| Idiomas soportados | No disponible |
| Licencia | No disponible |
| Formato de pesos | ONNX (`policy.onnx`) y `manifest.json` (esquema 2 del manifiesto de microduck) |
| Dimensión de observación | 61 |
| Dimensión de acciones | 14 |
| Frecuencia de control | 50 Hz |
| Tamaño del repo | 0,0 GB |
| Librería | microduck |
| Pipeline | robotics |

## Arquitectura y entrenamiento

La model card no describe la arquitectura interna de la política. Sí indica que el entrenamiento se realizó en el repositorio `pollen-robotics/microduck_rl`, rama `talent-3`, commit `debcfcae0`, y que el modelo fue exportado desde una copia local con cambios sin confirmar en el control de versiones. Este detalle es relevante para la reproducibilidad: el commit de referencia no refleja necesariamente el estado exacto del código que produjo los pesos.

El paquete recombina ejecuciones públicas de los autores dafrost22 y jrubiosainz, indicando «seed by seed», sin detallar el algoritmo de RL, el número de pasos de entrenamiento, el entorno ni los datos de recompensa. La normalización de las observaciones está embebida en `policy.onnx`, de modo que la política espera observaciones en bruto sin preprocesado externo. La model card la describe como una política «perpetua»: un patrón de marcha que se ejecuta de forma continua hasta recibir una orden diferente, en lugar de una política de tarea con condición de finalización.

## Capacidades

- Control motor bípedo continuo a 50 Hz con observaciones de 61 dimensiones y 14 acciones.
- Ejecución de una marcha («gait») continua y perpetua: no tiene condición de parada propia.
- Carga directa en una ranura de política del robot mediante `robotctl policy load <slot> GinDuck/microduck-gin-hill-r12271227`.
- Normalización de observaciones integrada en el archivo ONNX.
- Metadatos de compatibilidad mediante `manifest.json`, conforme al esquema 2 del manifiesto de microduck.
- No se documentan capacidades de visión, lenguaje, tool calling, agentes ni razonamiento multi-paso, coherentemente con su naturaleza de política motora.

## Casos de uso

- Pruebas de marcha en simulación: cargar la política en el simulador de microduck para evaluar la estabilidad de la marcha antes de tocar el hardware, dado que la model card indica explícitamente que es de simulación.
- Arranque de una ranura de política en el robot: usar `robotctl policy load` para instalar la política en una ranura concreta y observar el comportamiento de marcha a 50 Hz en una sesión controlada.
- Experimentación docente con RL en robótica: el paquete sirve como ejemplo de extremo a extremo de exportación de una política a ONNX con normalización integrada y manifiesto versionado.
- Comparación de recombinações entre pares: confrontar esta política con las ejecuciones originales de dafrost22 y jrubiosainz en carreras y copas de la Arena de QuackPack para medir el efecto de la recombinación por semilla.
- Integración en el ecosistema QuackPack: la model card enlaza la aplicación de iOS para seguir las carreras y copas, por lo que la política encaja en ese circuito de competición.
- Base para continuar el entrenamiento en `pollen-robotics/microduck_rl`: usar los pesos exportados como punto de partida en la rama `talent-3`, teniendo presente la discrepancia de commit.
- Validación de normalización de observaciones en pipelines propios: comprobar que la normalización embebida produce acciones coherentes al inyectar observaciones sintéticas de 61 dimensiones.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la información disponible. La información proporcionada no incluye métricas de rendimiento, tasa de éxito, consumo de potencia ni tiempo de episodio.

## Requisitos de hardware

- VRAM estimada: no disponible; no se publican parámetros ni tamaño de red. El tamaño del repositorio es de 0,0 GB, lo que sugiere un artefacto pequeño, pero no permite estimar requisitos con rigor.
- GPU recomendadas: no disponibles. Al ser una política de 61 entradas y 14 salidas ejecutada a 50 Hz, es compatible tanto con CPU como con aceleradores integrados, pero no hay datos publicados que lo confirmen.
- ¿Cabe en GPU de consumo?: no disponible.
- Opciones de despliegue: el runtime `microduck` del daemon de Pollen Robotics, con `robotctl` para cargar políticas; inferencia ONNX mediante ejecutores estándar de ONNX, aunque no está documentado por el autor.
- Latencia y throughput estimados: no disponibles; el único dato de temporización es la frecuencia de control de 50 Hz (20 ms por ciclo).

## Comparativa con modelos similares

| Modelo | Tipo | Observación / acción | Licencia | Disponibilidad / notas |
|---|---|---|---|---|
| GinDuck/microduck-gin-hill-r12271227 | Política RL microduck | 61-D / 14, 50 Hz | No disponible | Pública en HF; solo simulación; recombina semillas de terceros |
| Ejecuciones de dafrost22 (microduck) | Política RL microduck | No disponible | No disponible | Citadas como fuente en la model card; no se dan IDs |
| Ejecuciones de jrubiosainz (microduck) | Política RL microduck | No disponible | No disponible | Citadas como fuente en la model card; no se dan IDs |

No hay datos comparativos de rendimiento, tamaño de red ni condiciones de licencia para las alternativas citadas. Cualquier comparativa numérica adicional estaría inventada y no se incluye.

## Limitaciones y advertencias

- «Simulation only»: la propia model card advierte de que la política es solo para simulación. Cargarla en un robot físico puede provocar comportamientos inestables, daños mecánicos o caídas.
- Licencia no disponible: la ausencia de licencia declarada impide asumir permisos de uso comercial, redistribución o modificación; conviene contactar con el autor antes de cualquier uso más allá de pruebas personales.
- Reproductibilidad comprometida: el modelo se exportó desde una copia con cambios sin confirmar en el commit `debcfcae0`, por lo que no hay garantía de que el código versionado reproduzca los pesos.
- Recombinações por semilla sin detalle: no se documenta el método de combinación de las ejecuciones de dafrost22 y jrubiosainz ni sus criterios de selección, lo que dificulta auditar el comportamiento resultante.
- Política perpetua: al no tener condición de terminación propia, requiere un mecanismo externo en el daemon para detenerla o cambiarla.
- Sin normalizador externo: como la normalización está embebida en `policy.onnx`, alimentar observaciones ya normalizadas producirá acciones incorrectas.
- Cero descargas y cero «likes» en el momento de la consulta: no existe validación comunitaria ni evidencia pública de uso correcto del paquete.
- No se dispone de información de evaluación, sesgos ni de qué simulador y condiciones se usaron en el entrenamiento, lo que impide acotar el dominio de validez de la marcha.
- Repositorio con tamaño de 0,0 GB: la descarga puede no contener más que los archivos de ONNX y manifiesto; no hay garantía de que se incluya la configuración de entrenamiento.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/GinDuck/microduck-gin-hill-r12271227
- Repositorio del robot y documentación: https://github.com/pollen-robotics/microduck
- Repositorio de entrenamiento RL: pollen-robotics/microduck_rl, rama `talent-3`, commit `debcfcae0` (no se proporciona URL directa)
- Manifiesto de política microduck: `docs/policy-manifest.md` en el repositorio del daemon (no se proporciona URL directa)
- Aplicación QuackPack para seguir carreras y copas: https://www.imundo.ch/quackpack/
