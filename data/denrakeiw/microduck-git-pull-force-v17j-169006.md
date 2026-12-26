# DenRakEiw/microduck-git-pull-force-v17j-169006

## Resumen
microduck-git-pull-force-v17j-169006 es una política de control para el robot cuadrúpedo microduck de Pollen Robotics, publicada por el usuario DenRakEiw como un ajuste fino (finetune) de alinalabaz/microduck-tug-rating-v36. El modelo se enmarca en la tarea de "tug of war" (tirar de una cuerda), un escenario de simulación donde la política genera una marcha perpetua a 50 Hz hasta recibir orden de parada, con una observación de 61 dimensiones y 14 acciones.

Técnicamente no es un modelo de lenguaje: es un controlador exportado a ONNX con el normalizador de observaciones integrado en `policy.onnx`, acompañado de un `manifest.json` conforme al esquema 2 de microduck. El repositorio mezcla dos componentes en un mismo archivo: una red de "copa" entrenada por auto-ensayo (self-play) promediada a partir de checkpoints propios, y cinco "tapes" de acciones fijas para las rondas de rating, cada una heredada o mejorada mediante búsqueda local a partir de trabajos de alinalabaz y jrubiosainz.

Es relevante como ejemplo del ecosistema de políticas compartidas y versionadas para robótica de bajo coste: el modelo documenta explícitamente la genealogía de cada tape y cómo se carga en el robot con `robotctl`, lo que permite reproducir y atribuir mejoras entre autores. El repositorio ocupa 0.0 GB según la ficha de Hugging Face, lo que sugiere un artefacto muy pequeño o un fallo de medición, y no declara licencia ni idiomas.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Red neuronal de política (neural policy) para control robótico; no se detalla la topología interna (transformer, MLP u otra) en la model card. El componente de copa se describe como red propia entrenada por self-play y promediada de checkpoints |
| Parametros totales | no disponible |
| Parametros activos | no disponible (no es MoE) |
| Longitud de contexto | no aplica (no es un modelo de lenguaje); la observación es de 61 dimensiones y la acción de 14 dimensiones a 50 Hz |
| Tipos de cuantizacion | no disponible; exportado a ONNX con normalizador de observaciones embebido |
| Idiomas soportados | no disponibles (modelo de robótica, sin capacidades lingüísticas) |
| Licencia | no disponible |
| Formato de pesos | ONNX (`policy.onnx`) más `manifest.json` con esquema 2 de manifiesto de políticas microduck |

## Arquitectura y entrenamiento
La model card describe un artefacto con dos partes combinadas en un mismo archivo. La primera es una red de copa ("cup network") entrenada por el propio autor mediante self-play y obtenida promediando checkpoints propios; juega todos los combates de copa, igual que en las versiones v16 a v17i. La segunda son cinco "rating bouts" de acciones fijas (tapes) que son un remix de trabajos previos: el seed 1 (169,05816 cm) reproduce sin cambios el bout de alinalabaz/microduck-tug-rating-v36, que a su vez era una búsqueda de alinalabaz sobre el bout de git-pull-force-v17g-169006; el seed 4 (169,46829 cm) parte del bout de alinalabaz/microduck-tug-rating-v36 (169,46828 cm), grabado desde jrubiosainz/microduck-tug-r40-770a457e, y se mejoró con búsqueda local propia; el seed 5 (168,55775 cm) parte de un bout registrado en alinalabaz/microduck-tug-rating-v36 (168,55774 cm) que era una mejora de git-pull-force-v17f-169006, con una mejora local muy ligera; el seed 2 (169,12675 cm) procede de git-pull-force-v17c-169006; y el seed 3 (168,82380 cm) es idéntico al de alinalabaz/microduck-tug-rating-v25. Los tapes se mejoraron por turnos entre jrubiosainz, alinalabaz y el autor, con fuentes anteriores que incluyen alinalabaz tug-rating-v20 a v35 y varios modelos de jrubiosainz (tug-r26-ef18844f, tug-r27-8ad6477d, tug-r30-1c749083, tug-r31-42efc183, tug-r32-ee4ff315, tug-cup8-a66-g66-centre, tug-cup7-rocm-2c9884b2 y tug-cup7-rocm-5a2c67fd); GinDuck's Tug Norris muestra los mismos bouts. El autor indica que no se usa nada de las redes de esas entradas, solo los bouts.

El entrenamiento se realizó en el repositorio `pollen-robotics/microduck_rl`, rama `denrakeiw-070`, commit `6c0b5d452`, y el export se hizo desde un checkout con cambios sin commitear. No se detalla el número de tokens, la composición del dataset ni si hubo RLHF o DPO, algo que no aplica a un modelo de robótica; tampoco se describen innovaciones como decodificación especulativa o atención lineal. La política es perpetua: genera una marcha a 50 Hz hasta que se le indica lo contrario.

## Capacidades
- Generación de una política de locomoción perpetua a 50 Hz para el robot microduck: 61 entradas de observación y 14 salidas de acción.
- Ejecución de la tarea de "tug of war": cinco bouts de rating con tapes de acciones fijas, cada uno con su marca de distancia en centímetros (entre 168,55775 cm y 169,46829 cm).
- Control de redes de copa mediante una red entrenada por self-play, promediada de checkpoints propios.
- Integración en el daemon del robot: carga en un slot de política con `robotctl policy load <slot> DenRakEiw/microduck-git-pull-force-v17j-169006`.
- Normalización de observaciones embebida en el ONNX, de modo que se alimentan observaciones en bruto.
- Sin soporte de tool calling, function calling, agentes, razonamiento multi-paso, visión, audio ni capacidades multilingües: no es un modelo de texto.
- Compatibilidad declarada con el pipeline `robotics` de Hugging Face y la librería `microduck`.

## Casos de uso
- **Locomoción de un robot cuadrúpedo de bajo coste**: cargar la política en un slot del daemon de microduck para que el robot mantenga una marcha estable en tareas de tracción; la política está pensada como marcha perpetua que se detiene al recibir orden.
- **Evaluación de políticas por rating en simulación**: ejecutar los cinco bouts de acciones fijas para medir la distancia conseguida en cada seed y comparar la evolución entre versiones (v17c, v17f, v17g, v17i, v17j) sin volver a entrenar.
- **Benchmark de refuerzo en simulación**: usar los resultados en centímetros de cada bout (169,05816; 169,12675; 168,82380; 169,46829; 168,55775) como referencia reproducible para nuevas técnicas de búsqueda local o self-play.
- **Investigación en self-play para redes de copa**: partir de la red promediada de checkpoints propios y comparar su comportamiento en combates de copa frente a versiones anteriores (v16 a v17i).
- **Reproducción y atribución de mejoras**: la ficha documenta la genealogía de cada tape (alinalabaz, jrubiosainz, DenRakEiw), lo que permite reproducir la cadena de mejoras y discutir cambios concretos con los autores originales.
- **Pruebas de integración del formato de manifiesto microduck**: validar que `manifest.json` sigue el esquema 2 de `docs/policy-manifest.md` en el repositorio del daemon y que el ONNX con normalizador embebido se carga correctamente en un slot.
- **Educación y demostración sobre control robótico**: como ejemplo compacto de política de política perpetua a 50 Hz con observación de 61 y acción de 14 dimensiones para talleres de robótica.

## Benchmarks y rendimiento
No se han publicado resultados de benchmarks en la información disponible. Los únicos datos de rendimiento son las distancias de los cinco bouts de rating del modelo, expresadas en centímetros:

| Seed | Distancia | Origen del bout |
|---|---|---|
| 1 | 169,05816 cm | Bout de alinalabaz/microduck-tug-rating-v36, sin cambios |
| 2 | 169,12675 cm | Procede de git-pull-force-v17c-169006 |
| 3 | 168,82380 cm | Idéntico al de alinalabaz/microduck-tug-rating-v25 |
| 4 | 169,46829 cm | Parte de jrubiosainz/microduck-tug-r40-770a457e vía rating-v36 (169,46828 cm), mejorado con búsqueda local |
| 5 | 168,55775 cm | Parte de una mejora de git-pull-force-v17f-169006, mejorado muy ligeramente con búsqueda local |

## Requisitos de hardware
- VRAM estimada para inferencia: no disponible; el repositorio ocupa 0.0 GB en la ficha de Hugging Face y el artefacto es un `policy.onnx` pequeño típico de una política de control.
- GPU recomendadas: no disponible; al ser una política de 61 entradas y 14 salidas a 50 Hz, la inferencia es ligera y probablemente cabe en CPU o en un acelerador embebido, aunque no hay datos confirmados en la model card.
- ¿Cabe en GPU de consumo? No disponible como dato explícito; por tamaño (observación de 61 dimensiones, acción de 14) es previsible que sí, pero no se documenta.
- Opciones de despliegue: carga con `robotctl policy load <slot> DenRakEiw/microduck-git-pull-force-v17j-169006` en el daemon de microduck, con `policy.onnx` y `manifest.json` según el esquema 2. No se mencionan vLLM, llama.cpp, Ollama ni TGI, que no aplican a este tipo de política.
- Latencia y throughput estimados: no disponibles; la política está declarada para operar a 50 Hz, lo que implica un ciclo de 20 ms por observación.

## Comparativa con modelos similares

| Modelo | Tipo | Observación / acción | Frecuencia | Licencia | Disponibilidad | Notas |
|---|---|---|---|---|---|---|
| DenRakEiw/microduck-git-pull-force-v17j-169006 | Política perpetua microduck (ONNX) | 61-D / 14-D | 50 Hz | no disponible | Hugging Face, 0 descargas, 0 likes | Finetune de alinalabaz/microduck-tug-rating-v36; remix de 5 bouts |
| alinalabaz/microduck-tug-rating-v36 | Política microduck | no disponible | no disponible | no disponible | Hugging Face | Modelo base del finetune; bout seed 1 sin cambios (169,05816 cm) |
| jrubiosainz/microduck-tug-r40-770a457e | Política microduck | no disponible | no disponible | no disponible | Hugging Face | Fuente del bout seed 4 (169,46828 cm registrado en rating-v36) |
| GitPullForce v17c / v17f / v17g / v17i (serie del autor) | Políticas microduck | no disponible | no disponible | no disponible | Hugging Face | Versiones previas cuyos bouts alimentan los seeds 2, 5, 1 y 4 |

## Limitaciones y advertencias
- **Solo simulación**: la model card declara explícitamente "Simulation only, not for a real robot". No debe desplegarse en un robot físico.
- **Licencia ausente**: no se declara licencia, por lo que el uso comercial y la redistribución no están autorizados de forma explícita y conviene consultarlo con el autor.
- **Genealogía compleja y dependiente de terceros**: los bouts provienen de alinalabaz, jrubiosainz y GinDuck; el autor pide en la model card que cualquier autor que se oponga lo indique en la discusión, lo que señala un riesgo de reclamación de atribución.
- **Estado de exportación**: el modelo se exportó desde un checkout con cambios sin commitear (commit `6c0b5d452`, rama `denrakeiw-070`), lo que puede dificultar la reproducción exacta del artefacto.
- **Sin documentación de arquitectura**: no se especifica la topología de la red, el número de parámetros ni el procedimiento de promediado de checkpoints.
- **Riesgo de sobreajuste a los bouts**: las mejoras de los seeds 4 y 5 son incrementos muy pequeños (del orden de 0,00001 cm en un caso), lo que sugiere que las búsquedas locales están rozando un máximo local y no garantizan generalización a otras condiciones.
- **Sin idiomas ni contexto**: al ser un modelo de robótica, no tiene capacidades de lenguaje, contexto textual ni benchmarks estándar de IA; cualquier evaluación debe hacerse en el simulador de microduck.
- **Métricas de descarga nulas**: 0 descargas y 0 likes en Hugging Face indican un artefacto muy reciente o poco validado por la comunidad (creado el 2026-12-26).

## Enlaces
- Hugging Face: https://huggingface.co/DenRakEiw/microduck-git-pull-force-v17j-169006
- Modelo base: https://huggingface.co/alinalabaz/microduck-tug-rating-v36
- Modelo relacionado: https://huggingface.co/jrubiosainz/microduck-tug-r40-770a457e
- Repositorio del robot microduck: https://github.com/pollen-robotics/microduck
- Repositorio de entrenamiento: `pollen-robotics/microduck_rl` (rama `denrakeiw-070`, commit `6c0b5d452`), sin URL directa en la información disponible
- Esquema de manifiesto de políticas: `docs/policy-manifest.md` en el repositorio del daemon, sin URL directa en la información disponible
- Modelos de referencia de la genealogía: https://huggingface.co/alinalabaz/microduck-tug-rating-v25, https://huggingface.co/jrubiosainz/microduck-tug-r26-ef18844f, https://huggingface.co/jrubiosainz/microduck-tug-r30-1c749083, https://huggingface.co/jrubiosainz/microduck-tug-r36-3bc3b22a
