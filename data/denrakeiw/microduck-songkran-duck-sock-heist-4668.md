# DenRakEiw/microduck-songkran-duck-sock-heist-4668

## Resumen

`microduck-songkran-duck-sock-heist-4668` es una política de control para el robot bípedo microduck de Pollen Robotics, publicada por el usuario DenRakEiw como entrada para una competición de simulación (Arena). No es un modelo de lenguaje: es una red neuronal de refuerzo que genera comandos de locomoción a 50 Hz a partir de una observación de 61 dimensiones y produce 14 acciones. El modelo está pensado para ejecutarse en el robot o en el simulador hasta que se le indique lo contrario.

Técnicamente es un "remix" de `rumezhak/microduck-sock-heist-composite-v19`: cinco cintas de acciones fijas (una por cada semilla oficial de la Arena), reconocidas a partir de la pose inicial. Las semillas 2 y 4 reproducen sin cambios la política base, mientras que las semillas 1, 3 y 5 parten de la versión v18 y se optimizaron con una búsqueda CMA-ES por etapas con estabilización LQR durante la búsqueda, logrando tiempos entre 4,535 s y 4,970 s (media 4,668 s). Si el robot arranca desde otra pose, se recurre a una red anterior del mismo autor (`songkran-duck_6027`).

Su relevancia es acotada: es un artefacto de competición y experimentación en robótica simulada, no un modelo de propósito general. Aun así, ilustra técnicas de síntesis de controladores híbridos (políticas de red + guiones temporales) y de optimización de trayectorias sobre evaluadores replicados.

## Especificaciones técnicas

| Parámetro | Valor |
|---|---|
| Arquitectura | Política neuronal de control (reinforcement learning) exportada a ONNX; no se detalla la topología interna |
| Parámetros totales | no disponible |
| Parámetros activos | no aplica (no es MoE) |
| Longitud de contexto | no aplica; observación de 61 dimensiones por paso a 50 Hz |
| Tipos de cuantización | no disponible (se distribuye en ONNX, presumiblemente FP32) |
| Idiomas soportados | no aplica (modelo de robótica, sin capacidades lingüísticas) |
| Licencia | no disponible |
| Formato de pesos | ONNX (`policy.onnx`) + `manifest.json` (esquema 2 del manifiesto de políticas microduck) |

## Arquitectura y entrenamiento

El artefacto combina dos componentes. Por un lado, cinco "cintas de acciones" fijas, una por semilla oficial, que se seleccionan reconociendo la pose inicial del episodio. Las semillas 2 y 4 reutilizan literalmente la política `microduck-sock-heist-composite-v19` de rumezhak; las semillas 1, 3 y 5 derivan de `microduck-sock-heist-composite-v18` y fueron optimizadas por el autor con una CMA-ES por etapas: primero se persigue la propia ejecución ligeramente por delante y después se aplican cambios aleatorios estabilizados con un LQR (solo durante la búsqueda), todo sobre una réplica exacta del evaluador de la Arena. Las mejoras reportadas son de 10, 25 y 10 ms respectivamente. Por otro lado, para arranques fuera de las poses oficiales se usa una red anterior del autor, `songkran-duck_6027`, que ejecuta una marcha perpetua.

La observación tiene 61 dimensiones, la acción 14 dimensiones y la frecuencia de control es de 50 Hz. El normalizador de observaciones está integrado dentro de `policy.onnx`, de modo que se alimentan observaciones en bruto. El entrenamiento se realizó en el repositorio `pollen-robotics/microduck_rl`, rama `denrakeiw-070`, commit `6c0b5d452`, exportado desde un checkout con cambios sin confirmar. No se documentan volúmenes de datos, número de episodios, ni detalles de la función de recompensa.

## Capacidades

- Locomoción bípeda del microduck a 50 Hz con política perpetua (se ejecuta hasta recibir orden de parada).
- Reproducción exacta de cinco trayectorias optimizadas, seleccionadas por reconocimiento de la pose inicial.
- Salida temprana desde la luz roja de salida en las semillas 2 y 4 (herencia de la política v19).
- Marcha de respaldo (`songkran-duck_6027`) para poses iniciales no previstas.
- Integración con el daemon del robot mediante `robotctl policy load`.
- Exportación en ONNX con normalizador embebido y manifiesto conforme al esquema 2.
- No tiene capacidades de lenguaje, visión, tool calling ni razonamiento simbólico.

## Casos de uso

- Competición en la Arena de microduck: el modelo está diseñado específicamente para las cinco semillas oficiales, con tiempos de 4,555, 4,970, 4,555, 4,535 y 4,725 s (media 4,668 s). Es su uso principal y el único validado.
- Evaluación comparativa de políticas de locomoción: sirve como referencia de rendimiento frente a otras entradas de la Arena, al estar construido sobre una réplica exacta del evaluador.
- Estudio de optimización CMA-ES aplicada a control: la metodología descrita (persecución adelantada de la propia trayectoria más estabilización LQR durante la búsqueda) es replicable para experimentos de ajuste fino de políticas existentes.
- Pruebas de integración del stack `robotctl` y del formato de manifiesto de políticas microduck (esquema 2), útil para desarrolladores que validan el cargador de políticas del daemon.
- Investigación sobre control híbrido red + guion temporal: el artefacto demuestra cómo combinar una política neuronal con cintas de acciones deterministas seleccionadas por condición inicial.
- Simulación educativa de robótica: como ejemplo de exportación ONNX de una política RL con normalizador integrado, adecuado para talleres sobre despliegue de políticas en simulación.

## Benchmarks y rendimiento

Los únicos datos de rendimiento publicados son los tiempos de episodio por semilla en el evaluador de la Arena:

| Semilla | Tiempo (s) | Origen de la política |
|---|---|---|
| 1 | 4,555 | Optimizada por DenRakEiw desde v18 (10 ms más rápida) |
| 2 | 4,970 | `rumezhak/microduck-sock-heist-composite-v19` sin cambios |
| 3 | 4,555 | Optimizada por DenRakEiw desde v18 (25 ms más rápida) |
| 4 | 4,535 | `rumezhak/microduck-sock-heist-composite-v19` sin cambios |
| 5 | 4,725 | Optimizada por DenRakEiw desde v18 (10 ms más rápida) |
| Media | 4,668 | — |

No se han publicado resultados de benchmarks adicionales en la información disponible.

## Requisitos de hardware

- VRAM estimada: no disponible; el modelo se distribuye como ONNX de tamaño de repositorio 0,0 GB (artefacto muy pequeño, inferible en CPU).
- GPU recomendadas: no aplica; el caso de uso es ejecución en el robot físico o en simulador, presumiblemente en CPU.
- Cabe en cualquier GPU consumer e incluso en hardware embebido del propio robot, aunque no se publican requisitos explícitos.
- Opciones de despliegue: runtime de ONNX y el daemon de microduck (`robotctl policy load <slot> DenRakEiw/microduck-songkran-duck-sock-heist-4668`). No se mencionan vLLM, llama.cpp, Ollama ni TGI, que no son aplicables.
- Latencia y throughput: control a 50 Hz (20 ms por paso); no se publican cifras de latencia de inferencia.

## Comparativa con modelos similares

| Modelo | Relación | Parámetros | Contexto | Rendimiento | Licencia |
|---|---|---|---|---|---|
| `rumezhak/microduck-sock-heist-composite-v19` | Modelo base | no disponible | no aplica (61-D obs, 50 Hz) | Semillas 2 y 4 idénticas; tiempos 4,970 y 4,535 s | no disponible |
| `rumezhak/microduck-sock-heist-composite-v18` | Origen de las semillas 1, 3 y 5 | no disponible | no aplica | 10–25 ms más lento en esas semillas según el autor | no disponible |
| `songkran-duck_6027` (red propia del autor) | Respaldo fuera de pose oficial | no disponible | no aplica | Marcha perpetua; sin tiempos publicados | no disponible |

No se dispone de datos de otros modelos comparables en la información proporcionada.

## Limitaciones y advertencias

- El propio autor advierte: "simulation only, not for a real robot". No debe desplegarse en hardware físico sin validación.
- La política es en gran medida un conjunto de cinco guiones grabados seleccionados por pose inicial; no generaliza a condiciones o perturbaciones fuera de las semillas oficiales.
- Fuera de las poses iniciales reconocidas depende de una red anterior (`songkran-duck_6027`), sin garantías de rendimiento documentadas.
- Licencia no disponible: no queda claro si se permite uso comercial, redistribución o derivados. Cualquier uso en producción exige contactar con el autor.
- Los autores originales de las técnicas reutilizadas (rumezhak, bp-tsuji, HlibPlakhtii, lphatnguyen, jrubiosainz, a1rb4Ck) pueden oponerse; el autor remite a la sección de discusión del repositorio.
- Exportado desde un checkout con cambios sin confirmar en la rama `denrakeiw-070`, commit `6c0b5d452`: la reproducibilidad exacta del artefacto no está garantizada.
- Sin métricas de robustez ante cambios de fricción, iluminación, retardo de control o ruido de sensores.
- Sin idiomas, sin capacidades lingüísticas: no es adecuado para ninguna tarea de texto, código o visión.

## Enlaces

- [Hugging Face: DenRakEiw/microduck-songkran-duck-sock-heist-4668](https://huggingface.co/DenRakEiw/microduck-songkran-duck-sock-heist-4668)
- [Modelo base: rumezhak/microduck-sock-heist-composite-v19](https://huggingface.co/rumezhak/microduck-sock-heist-composite-v19)
- [Repositorio microduck (Pollen Robotics)](https://github.com/pollen-robotics/microduck)
- Repositorio de entrenamiento: `pollen-robotics/microduck_rl`, rama `denrakeiw-070`, commit `6c0b5d452`
- Documentación del manifiesto de políticas: `docs/policy-manifest.md` en el repositorio del daemon de microduck
