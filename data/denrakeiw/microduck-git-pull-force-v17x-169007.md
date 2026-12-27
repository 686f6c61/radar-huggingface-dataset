# DenRakEiw/microduck-git-pull-force-v17x-169007

## Resumen
`DenRakEiw/microduck-git-pull-force-v17x-169007` es una política de control para el robot bípedo de código abierto microduck de Pollen Robotics, entrenada mediante aprendizaje por refuerzo y distribuida en formato ONNX. No es un modelo de lenguaje: es un policy de locomoción perpetua que consume observaciones de 61 dimensiones y emite 14 acciones de control a 50 Hz.

El modelo es un fine-tuning (o más exactamente un remix) del checkpoint `jrubiosainz/microduck-tug-r96-9f6e64bd`. Combina una red de "Cup" entrenada por auto-juego por el propio autor con cinco "rating bouts" fijados como cintas de acción (action tapes) que provienen de una cadena de fusiones parciales con modelos de `jrubiosainz` y `alinalabaz`. El nombre codifica el objetivo del policy: una prueba de "tirar de la cuerda" (Tug of War) con una marca de 169,007 cm registrada el 26 de diciembre de 2026.

Es relevante únicamente en el contexto del ecosistema microduck y de experimentos de RL en robótica de bajo coste, donde este tipo de repositorios sirven como registros versionados de políticas que compiten en simulaciones de empuje y arrastre.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Red neuronal de política (RL policy); topología interna no disponible |
| Parametros totales | No disponible |
| Parametros activos | No aplica (no es MoE) |
| Longitud de contexto | No aplica (política reactiva; 61-D de observación por paso) |
| Tipos de cuantizacion | No disponible (se distribuye como `policy.onnx` sin cuantizar) |
| Idiomas soportados | No disponibles |
| Licencia | No disponible |
| Formato de pesos | ONNX (`policy.onnx`) + `manifest.json` (esquema 2 del policy manifest de microduck) |
| Dimension de observacion | 61 |
| Dimension de accion | 14 |
| Frecuencia de control | 50 Hz |
| Pipeline | robotics |
| Libreria | microduck |
| Modelo base | jrubiosainz/microduck-tug-r96-9f6e64bd |
| Tamano del repo | 0,0 GB |

## Arquitectura y entrenamiento
El modelo es una política de control destinada a un bípedo articulado. La arquitectura interna concreta (capas, anchuras, activaciones) no se documenta en la model card; lo único verificable es la interfaz: entrada de 61 dimensiones de observación, salida de 14 dimensiones de acción, ejecutada a 50 Hz con un normalizador de observaciones integrado en el propio `policy.onnx`. El modelo está etiquetado como ONNX y pertenece a la librería `microduck`.

El entrenamiento combina dos fuentes de comportamiento. Por un lado, una "Cup network" propia del autor, entrenada por auto-juego (self-play) y obtenida por promediado de checkpoints, que se encarga de las rondas de Copa. Por otro, cinco "rating bouts" de acción fija (action tapes) que provienen de modelos de `jrubiosainz` y `alinalabaz`, refinados por búsqueda local y fusión iterativa entre autores. El repositorio de entrenamiento es `pollen-robotics/microduck_rl`, rama `denrakeiw-070`, commit `6c0b5d452`, aunque el propio autor indica que la exportación se hizo desde un checkout con cambios sin confirmar, lo que reduce la reproducibilidad del resultado.

## Capacidades
- Control de locomoción bípeda perpetua: la política está diseñada para ejecutarse de forma continua hasta recibir una orden de parada, no para episodios acotados.
- Tarea de tipo Tug of War: está optimizada para pruebas de empuje y arrastre con una métrica de desplazamiento expresada en centímetros.
- Ejecución embebida: el formato ONNX permite cargarla en el demonio `robotctl` del robot microduck mediante `policy load`.
- Normalización integrada: el `policy.onnx` absorbe el normalizador de observaciones, por lo que se le alimentan observaciones brutas sin preprocesado adicional.
- Gestión por manifiesto: incluye `manifest.json` conforme al esquema 2 de `docs/policy-manifest.md`.
- No soporta generación de texto, visión, audio, tool calling, razonamiento multi-paso ni capacidades multilingües.

## Casos de uso
- **Experimentación en RL robótico con microduck**: cargar la política en una instancia simulada para reproducir la prueba de Tug of War y comparar el registro de 169,007 cm con otros checkpoints de la cadena de fusiones.
- **Investigación comparativa de auto-juego**: analizar cómo un policy entrenado con self-play y promediado de checkpoints se comporta frente a policies obtenidos solo por búsqueda local, manteniendo separadas la Cup network y las action tapes.
- **Reproducción y trazabilidad de fusiones**: la model card documenta la genealogía completa de cada semilla (seed 0-5), lo que permite auditar qué política aporta cada cinta de acción y comparar versiones `v17g` a `v17x`.
- **Benchmark interno de la comunidad microduck**: usar este modelo como referencia de la versión `v17x` para futuras iteraciones que busquen superar los 169,46881 cm de la seed 4.
- **Pruebas de carga de políticas en el demonio**: validar el flujo `sudo robotctl policy load <slot> DenRakEiw/microduck-git-pull-force-v17x-169007` y el cumplimiento del esquema 2 del manifiesto.
- **Estudio de sobreajuste a simulador**: comparar la métrica en simulador con la robustez esperada en hardware físico, dado que el autor advierte explícitamente que es solo para simulación.

## Benchmarks y rendimiento
No se han publicado resultados de benchmarks en la información disponible. Los únicos números que aparecen son las métricas de Tug of War por semilla en la model card, que se resumen a continuación como datos de rendimiento declarados por el autor:

| Semilla | Metrica declarada (cm) | Procedencia |
|---|---|---|
| seed 1 | 169,05843 | bout de jrubiosainz/microduck-tug-r96-9f6e64bd, sin cambios |
| seed 2 | 169,12681 | bout de git-pull-force-v17v-169007 |
| seed 3 | 168,82380 | igual que en alinalabaz/microduck-tug-rating-v25 |
| seed 4 | 169,46881 | bout de jrubiosainz/microduck-tug-r96-9f6e64bd, mejorado por búsqueda local |
| seed 5 | 168,55797 | bout de jrubiosainz/microduck-tug-r87-83de67fd, sin cambios |

No se indican métricas de retorno acumulado, tasa de caídas, velocidad de marcha ni varianza por evaluación. Las cifras son de simulador y provienen del propio autor.

## Requisitos de hardware
- **VRAM estimada**: no disponible. El repositorio ocupa 0,0 GB y la política es una red pequeña de RL, por lo que cabe con holgura en cualquier acelerador; el tamaño exacto de parámetros no se declara.
- **GPU recomendadas**: no se especifican. Dado el tamaño del artefacto y su ejecución a 50 Hz, la inferencia es viable incluso en CPU.
- **Consumer GPU**: no disponible de forma explícita, pero por tamaño de archivo (repo de 0,0 GB) es compatible con cualquier GPU de consumo e incluso con CPU embebida.
- **Despliegue**: `robotctl` sobre el demonio de microduck (flujo documentado: `sudo robotctl policy load <slot> DenRakEiw/microduck-git-pull-force-v17x-169007`). No se documentan integraciones con vLLM, llama.cpp, Ollama ni TGI, que no aplican a este tipo de política.
- **Latencia y throughput**: no disponibles. La frecuencia de control especificada es de 50 Hz (20 ms por paso), pero no se reporta el tiempo de inferencia real.

## Comparativa con modelos similares

| Modelo | Rol | Metrica Tug of War (cm) | Procedencia | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| DenRakEiw/microduck-git-pull-force-v17x-169007 | Policy fine-tuned con Cup network propia + action tapes | 169,007 (nombre del modelo) | Auto-juego propio + fusiones con jrubiosainz y alinalabaz | No disponible | HF (0 descargas, 0 likes) |
| jrubiosainz/microduck-tug-r96-9f6e64bd | Modelo base | 169,05843 (seed 1), 169,46878 (seed 4 base) | Búsqueda de jrubiosainz | No disponible | HF |
| alinalabaz/microduck-tug-rating-v43 | Modelo de la cadena de fusión | 168,55795 | Búsqueda de alinalabaz | No disponible | HF |
| alinalabaz/microduck-tug-rating-v41 | Modelo de la cadena de fusión | No disponible | Búsqueda de alinalabaz | No disponible | HF |

La comparación directa es difícil: estos modelos no comparten una métrica pública consistente y las cifras declaradas provienen de los propios autores en entornos de simulación ligeramente distintos.

## Limitaciones y advertencias
- **Solo simulación**: el autor advierte explícitamente "Simulation only, not for a real robot". No hay garantía de que la política sobreviva al dominio físico.
- **Licencia ausente**: no se declara licencia en la model card ni en los metadatos. El uso comercial queda en un limbo legal; conviene contactar con el autor antes de cualquier despliegue.
- **Trazabilidad parcial**: la exportación se hizo desde un checkout con cambios sin confirmar (rama `denrakeiw-070`, commit `6c0b5d452`), por lo que no es totalmente reproducible.
- **Dependencia de terceros**: la política reutiliza bouts de `jrubiosainz` y `alinalabaz`. El propio autor señala que si algún autor objeta, se abra una discusión, lo que implica que la cesión de derechos no está formalizada.
- **Sobreajuste al benchmark**: las métricas por semilla están muy cerca entre sí (168,55 a 169,46 cm), lo que sugiere una optimización muy ajustada a la tarea y al entorno de evaluación, con poca generalización declarada.
- **Documentación insuficiente**: no se reportan parámetros, arquitectura interna, hiperparámetros de entrenamiento ni tamaño de la red. No es posible evaluar coste computacional ni riesgos de sobreajuste más allá de las métricas declaradas.
- **Reputación del repositorio**: 0 descargas y 0 likes; no hay evidencia de uso comunitario ni validación independiente.
- **Nomenclatura engañosa**: el término "git-pull-force" y las versiones `v17x` no implican relación alguna con Git ni con modelos de lenguaje; es una etiqueta interna del autor.

## Enlaces
- Hugging Face: https://huggingface.co/DenRakEiw/microduck-git-pull-force-v17x-169007
- Modelo base: https://huggingface.co/jrubiosainz/microduck-tug-r96-9f6e64bd
- Repositorio microduck: https://github.com/pollen-robotics/microduck
- Repositorio de entrenamiento RL: `pollen-robotics/microduck_rl` (rama `denrakeiw-070`, commit `6c0b5d452`)
- Modelos citados en la cadena de fusión: `jrubiosainz/microduck-tug-r49-0963c7b2`, `jrubiosainz/microduck-tug-r79-c0ff0158`, `jrubiosainz/microduck-tug-r84-b7ac35e2`, `jrubiosainz/microduck-tug-r87-83de67fd`, `alinalabaz/microduck-tug-rating-v25`, `alinalabaz/microduck-tug-rating-v41`, `alinalabaz/microduck-tug-rating-v43`
