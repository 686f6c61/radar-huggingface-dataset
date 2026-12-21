# cagataydev/microduck-109-pocket-mirror

## Resumen

Pocket Mirror (MicroDuck 109) es una política de control robótico entrenada para una coreografía de simulación en la que dos patos virtuales se imitan mutuamente durante 12 segundos. Lo desarrolla el usuario cagataydev como parte de la familia MicroDuck, un conjunto de políticas ONNX orientadas a competiciones de robótica simulada en el entorno MicroDuck Arena. El modelo deriva de `cagataydev/microduck-arena-quartet`, que permanece congelado, y ajusta únicamente un conjunto de ganancias de control mediante búsqueda por entropía cruzada en seis rondas con 14 candidatos por ronda.

La política resuelve un problema concreto de coordinación motora: mantener la sincronía de dos performers sin que se vean entre sí, reduciendo la deriva lateral y las caídas. Es relevante porque demuestra un flujo de trabajo reproducible de ajuste de controladores sobre un simulador físico compartido (MuJoCo), con artefactos verificables (actor ONNX, línea de tiempo, evaluaciones emparejadas y código de reconstrucción). No es un modelo de lenguaje: es un controlador de 61 observaciones y 14 salidas que opera a 50 Hz.

El repositorio tiene un tamaño declarado de 0.0 GB, lo que sugiere que los pesos y medios se almacenan mediante punteros o ficheros externos. La licencia del código y de la política es Apache 2.0, mientras que los medios renderizados usan CC BY-NC-SA 4.0.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Política de control (actor) exportada a ONNX; no se especifica la topología interna de la red |
| Parametros totales | no disponible |
| Parametros activos | no aplica (no es MoE) |
| Longitud de contexto | no aplica; ventana de observación de 61 entradas a 50 Hz |
| Tipos de cuantizacion | no disponible (el tag `base_model:quantized` aparece en los metadatos, sin detalle del esquema) |
| Idiomas soportados | no disponible (no es un modelo de lenguaje) |
| Licencia | Apache 2.0 para código y política; CC BY-NC-SA 4.0 para los medios renderizados |
| Formato de pesos | ONNX (`policy.onnx`) |

## Arquitectura y entrenamiento

El actor es una política de control que recibe 61 observaciones y emite 14 salidas a 50 Hz, ejecutada dentro del simulador MuJoCo de MicroDuck Arena 0.7.0. Cada pato lee su propia parte de la partitura y ejecuta el mismo controlador; los actores no tienen visión directa entre sí. La música, el timing y los roles están guionizados, por lo que la tarea se reduce a seguir consignas de movimiento coordinadas.

El ajuste se realizó sobre el actor padre `cagataydev/microduck-arena-quartet` (congelado) mediante seis rondas de búsqueda por entropía cruzada, con 14 candidatos por ronda evaluados en el escenario Arena con física compartida. Las ganancias seleccionadas escalan las señales de avance, desplazamiento lateral, pitch de cabeza, mirada, roll de cabeza y roll de tronco; las ganancias inactivas permanecen en uno. El código de entrenamiento (`arena2_ensemble.py`) permite reconstruir bit a bit el actor liberado a partir de `base.onnx` y las ganancias guardadas en `search.json`, con ONNX 1.22.0 y Arena 0.7.0 instalados.

## Capacidades

- Control motor coordinado de dos agentes simulados en una coreografía de 12 segundos con dos frases y cambio de líder tras un segundo asentimiento.
- Seguimiento de consignas de cabeza (pitch, roll, mirada) y de tronco (roll) mediante ganancias escaladas.
- Ejecución determinista y reproducible: el actor liberado se regenera exactamente desde las ganancias guardadas.
- Evaluación integrada en MicroDuck Arena mediante el comando `arena score policy.onnx --event got-a-talent --timeline timeline.json`.
- No soporta tool calling, function calling, agentes, razonamiento multi-paso ni capacidades multilingües, al no ser un modelo de lenguaje.
- No dispone de visión ni audio; las entradas son observaciones numéricas del simulador.

## Casos de uso

- Rehearsal de coreografías multi-agente en simulación: el modelo permite ensayar una rutina de dos performers antes de una competición en vivo, con física compartida y sin riesgo para hardware.
- Investigación en control coordinado sin comunicación directa: sirve como banco de pruebas para estudiar cómo dos políticas independientes convergen en una tarea de imitación mutua.
- Ajuste de ganancias de control por búsqueda evolutiva: el pipeline de entropía cruzada con 14 candidatos por ronda es reutilizable para optimizar otros actos sobre el mismo actor base.
- Validación de pipelines de exportación ONNX: la reconstrucción bit a bit con ONNX 1.22.0 y Arena 0.7.0 sirve para verificar reproducibilidad en cadenas de herramientas de robótica.
- Evaluación comparativa de políticas: las siete ejecuciones emparejadas con métricas de recompensa interna y deriva lateral permiten comparar actores modificados frente al original.
- Generación de material demostrativo: el replay con MuJoCo y sintetizador local produce vídeos y líneas de tiempo para documentar experimentos o presentaciones.
- Docencia en robótica simulada: el repositorio incluye código, partitura, recompensa y bucle de optimización, lo que facilita explicar el ciclo completo de entrenamiento de una política.

## Benchmarks y rendimiento

| Medida | Actor sin modificar | Actor seleccionado |
|---|---:|---:|
| Recompensa interna media (mayor es mejor) | -0.060 | 0.207 |
| Deriva lateral final peor media (menor es mejor) | 18.2 cm | 6.8 cm |
| Actuaciones sin caídas | 7/7 | 7/7 |

Los datos provienen de siete inicios emparejados. La recompensa mide seguimiento de cabeza y expresividad, con penalizaciones por deriva, aglomeración y pérdida de equilibrio; es específica de este acto. El atractivo para el público y el voto en Arena no se han medido.

## Requisitos de hardware

- VRAM estimada para inferencia: no disponible; el tamaño del repositorio es de 0.0 GB y no se publican parámetros de la red.
- GPU recomendadas: no disponible; el modelo se ejecuta en simulación MuJoCo y no se especifican requisitos de aceleración.
- Compatibilidad con GPU de consumo: no disponible.
- Opciones de despliegue: MicroDuck Arena 0.7.0 con el comando `arena score policy.onnx --event got-a-talent --timeline timeline.json`; exportación ONNX 1.22.0 para reconstrucción.
- Latencia y throughput: no disponibles; la política opera a 50 Hz en el simulador.

## Comparativa con modelos similares

| Modelo | Tipo | Parámetros | Contexto / observaciones | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| Pocket Mirror (MicroDuck 109) | Política de control ONNX | no disponible | 61 observaciones, 14 salidas a 50 Hz | Apache 2.0 (medios CC BY-NC-SA 4.0) | Hugging Face, repositorio cagataydev |
| MicroDuck Arena Quartet (modelo base) | Política de control ONNX | no disponible | no disponible | Apache 2.0 según el repositorio base | Hugging Face, cagataydev |
| Otros actores MicroDuck | Políticas de control | no disponible | no disponible | no disponible | no disponible |

No se dispone de datos públicos de otros actores comparables en la información proporcionada; la comparativa se limita al modelo base del que deriva.

## Limitaciones y advertencias

- Uso exclusivamente en simulación: la model card indica explícitamente que este export no debe emplearse en robots físicos.
- La recompensa interna está diseñada para este acto concreto y no mide atractivo para el público ni el voto en Arena.
- Las métricas provienen de siete inicios emparejados en un único escenario; no hay validación en otros actos ni en condiciones fuera de la partitura guionizada.
- Los actores no se ven entre sí y la música, el timing y los roles están guionizados, lo que limita la generalización a entornos no estructurados.
- El tamaño del repositorio es de 0.0 GB y no se publican parámetros ni esquema de cuantización, lo que dificulta estimar coste computacional.
- Los medios renderizados están bajo CC BY-NC-SA 4.0, con restricción de uso comercial para esos ficheros; los componentes upstream conservan sus propios términos.
- No se dispone de información sobre sesgos, alucinación o cobertura idiomática por no tratarse de un modelo de lenguaje.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/cagataydev/microduck-109-pocket-mirror
- Modelo base: https://huggingface.co/cagataydev/microduck-arena-quartet/tree/6d20dd62ac8c87b846028d7ed34403dfeb7e0b56
- Espacio MicroDuck Arena: https://huggingface.co/spaces/pollen-robotics/microduck-arena
- Licencia Apache 2.0 del repositorio: https://huggingface.co/cagataydev/microduck-109-pocket-mirror/blob/main/LICENSE-APACHE-2.0.txt
- Licencia CC BY-NC-SA 4.0 de los medios: https://creativecommons.org/licenses/by-nc-sa/4.0/
- Créditos: https://huggingface.co/cagataydev/microduck-109-pocket-mirror/blob/main/NOTICE.md
- Sumas de verificación: https://huggingface.co/cagataydev/microduck-109-pocket-mirror/blob/main/SHA256SUMS
- Actor ONNX: https://huggingface.co/cagataydev/microduck-109-pocket-mirror/blob/main/policy.onnx
- Línea de tiempo y partitura: https://huggingface.co/cagataydev/microduck-109-pocket-mirror/blob/main/timeline.json
- Evaluaciones emparejadas: https://huggingface.co/cagataydev/microduck-109-pocket-mirror/blob/main/search.json
- Replay: https://huggingface.co/cagataydev/microduck-109-pocket-mirror/blob/main/replay.mp4
- Vídeo de vista previa: https://huggingface.co/cagataydev/microduck-109-pocket-mirror/resolve/main/media/preview.mp4
