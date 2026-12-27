# GinDuck/microduck-gin-roller-r27e

## Resumen

GinDuck/microduck-gin-roller-r27e es una política de control para el robot open source microduck de Pollen Robotics, orientada a locomoción sobre ruedas (rollers). Se trata de un artefacto de refuerzo (reinforcement learning) exportado a ONNX que recombina ejecuciones públicas grabadas por jrubiosainz (roller-d50 con semillas 1-4 y roller-d53 con semilla 5), con una red de respaldo procedente de a1rb4Ck/microduck-roller-2m bajo licencia Apache-2.0.

La política es perpetua: se carga en una ranura de política del demonio microduck y emite acciones continuamente sin un horizonte de episodio fijo. La interfaz es de 61 dimensiones de observación y 14 acciones, ejecutándose a 50 Hz. El normalizador de observaciones está integrado en policy.onnx, por lo que el robot debe alimentar observaciones sin procesar.

Es relevante ahora porque forma parte de un ecosistema emergente de políticas robóticas reutilizables y muy ligeras para robots de bajo coste, con un formato de manifiesto estandarizado (schema 2) y un pipeline de carga directa mediante robotctl (sudo robotctl policy load <slot> GinDuck/microduck-gin-roller-r27e). El autor indica explícitamente que es de simulación únicamente (simulation only).

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Red neuronal de política entrenada por reinforcement learning, exportada a ONNX (detalles internos no disponibles) |
| Parametros totales | no disponible |
| Parametros activos | no disponible (no se indica que sea MoE) |
| Longitud de contexto | no aplica (política continua a 50 Hz, sin ventana de contexto textual) |
| Tipos de cuantizacion | no disponible |
| Idiomas soportados | no disponible (no es un modelo de lenguaje) |
| Licencia | no disponible |
| Formato de pesos | ONNX (policy.onnx); incluye manifest.json con schema 2 del manifiesto de políticas microduck |

## Arquitectura y entrenamiento

La política responde a un espacio de observación de 61 dimensiones y produce 14 acciones a 50 Hz, con un normalizador de observaciones embebido dentro del archivo policy.onnx. El autor no publica la estructura interna de la red ni el número de parámetros. El manifiesto que acompaña a los pesos sigue el schema 2 del manifiesto de políticas de microduck, documentado en docs/policy-manifest.md del repositorio del demonio.

El entrenamiento se realizó sobre el repositorio pollen-robotics/microduck_rl, rama talent-3, commit debcfcae0, y fue exportado desde un checkout con cambios sin confirmar. La política se describe como una recombinación de ejecuciones públicas grabadas por jrubiosainz (roller-d50 en las semillas 1 a 4, y roller-d53 en la semilla 5), con una red de respaldo tomada de a1rb4Ck/microduck-roller-2m (Apache-2.0). No se detallan número de tokens ni composición de dataset, al no tratarse de un modelo basado en lenguaje, ni se especifica si se aplicaron técnicas de RLHF o DPO.

## Capacidades

- Control continuo de locomoción sobre ruedas (rollers) para el robot microduck a 50 Hz.
- Comportamiento perpetuo: se ejecuta hasta que se detiene explícitamente, sin horizonte de episodio fijo.
- Consumo directo de observaciones sin normalizar: el normalizador está integrado en policy.onnx.
- Integración nativa con el demonio microduck a través de sus ranuras de política (policy slots) y carga mediante robotctl.
- Exportación en ONNX, apta para despliegue en entornos embebidos.
- No se indica soporte de tool calling, agentes ni capacidades multilingües; no aplica.
- No se indica soporte de visión, audio, modo de razonamiento (thinking) ni otras capacidades sensoriales o cognitivas especiales.

## Casos de uso

- Locomoción autónoma del microduck sobre rollers: cargar la política en una ranura y usar el demonio microduck para mover el robot de forma continua en tareas de desplazamiento simple (vigilancia de una habitación, seguimiento de una trayectoria plana).
- Demostraciones educativas en robótica: con un robot microduck de bajo coste y carga directa vía robotctl, sirve para ilustrar el ciclo observación-acción de una política entrenada con reinforcement learning.
- Investigación comparativa de políticas: al ser un artefacto compacto con formato de manifiesto estandarizado, resulta útil como referencia para comparar políticas de rollers entrenadas sobre las mismas grabaciones (roller-d50, roller-d53) frente a alternativas como a1rb4Ck/microduck-roller-2m.
- Pruebas de simulación previa al despliegue: como el propio autor declara "simulation only", su uso principal en evaluación es validar el formato de manifiesto, la carga en el demonio y el comportamiento en simulador antes de asumir riesgos en hardware real.
- Aplicaciones en el ecosistema QuackPack: el autor promueve la verificación de las carreras y copas en la Arena mediante la app QuackPack en iPhone (enlace en la sección de enlaces), donde esta política puede servir de referencia para seguir eventos y comparar comportamientos.
- Proyectos de robótica de bajo coste en laboratorios o aulas: al no requerir infraestructura pesada y estar exportada en ONNX, puede desplegarse en el propio robot para ejercicios de locomoción básica con rollers.
- Evaluación de formatos de exportación ONNX en robótica: útil como caso de estudio de empaquetado de red de política junto con normalizador embebido y manifiesto versionado (schema 2).

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la información disponible.

## Requisitos de hardware

- No se dispone de estimaciones de VRAM ni de parámetros de la red; los requisitos exactos no están publicados.
- La política está exportada en ONNX y pensada para ejecutarse en el propio robot microduck, por lo que se espera compatibilidad con hardware embebido y CPU sin aceleración dedicada, aunque no se han confirmado cifras.
- No se recomienda una GPU concreta (A100, H100, RTX 4090 u otras) porque no hay datos de tamaño ni latencia.
- El autor advierte que el modelo es "simulation only", lo que limita su uso a entornos simulados hasta validación adicional.
- Opciones de despliegue: demonio microduck (carga mediante robotctl y ranuras de política). No se mencionan vLLM, llama.cpp, Ollama ni TGI, que no aplican a este tipo de artefacto robótico.
- Latencia y throughput estimados: no disponibles; la única referencia temporal es la frecuencia de operación de 50 Hz.

## Comparativa con modelos similares

| Modelo | Tipo | Parámetros | Formato | Licencia | Notas |
|---|---|---|---|---|---|
| GinDuck/microduck-gin-roller-r27e | Política RL para rollers (microduck) | no disponible | ONNX | no disponible | Política perpetua, 61-D obs, 14 acciones, 50 Hz; recombinación de runs públicos y red de respaldo |
| a1rb4Ck/microduck-roller-2m | Política RL para rollers (microduck) | no disponible (el nombre sugiere 2M) | no disponible | Apache-2.0 | Usada como red de respaldo en r27e |
| Políticas base de roller-d50 / roller-d53 (jrubiosainz) | Grabaciones públicas de ejecución | no disponible | no disponible | no disponible | Fuente de datos de entrenamiento para r27e; no se ofrece como política comparable directa |

No se dispone de datos de rendimiento comparativo (recompensa, éxito de tarea, latencia) entre estas alternativas en la información proporcionada.

## Limitaciones y advertencias

- Uso solo en simulación: el autor marca explícitamente el artefacto como "simulation only"; no debe asumirse seguridad ni fiabilidad en un robot físico sin validación previa.
- Licencia no disponible: no se declara licencia propia, aunque la red de respaldo es Apache-2.0; el uso comercial y la redistribución quedan sin aclarar y deben consultarse con el autor.
- Reproducibilidad limitada: el propio autor indica que el entrenamiento se exportó desde un checkout con cambios sin confirmar y proporciona solo repo, rama (talent-3) y commit (debcfcae0), lo que dificulta reproducir el procedimiento.
- Dependencia de datos de terceros: la política es una recombinación de grabaciones públicas (roller-d50 semillas 1-4 y roller-d53 semilla 5) de jrubiosainz, con trazabilidad y licencias no especificadas.
- Sin datos de parámetros, arquitectura interna ni benchmarks: no se puede evaluar coste computacional ni calidad frente a alternativas.
- Sesgos y alucinación: no aplican en sentido lingüístico, pero sí caben sesgos por sobreajuste a las condiciones de simulación de las grabaciones fuente y a la locomoción sobre rollers; la generalización a otras superficies o cargas no está documentada.
- Frecuencia de operación fija (50 Hz) y observaciones sin procesar: cualquier discrepancia en la normalización o en la cadencia del demonio puede degradar el comportamiento.
- Enlaces externos de terceros: la referencia a la app QuackPack en iPhone procede del propio autor y su contenido no ha sido verificado aquí.

## Enlaces

- Hugging Face: https://huggingface.co/GinDuck/microduck-gin-roller-r27e
- Repositorio microduck: https://github.com/pollen-robotics/microduck
- Repositorio de entrenamiento RL: pollen-robotics/microduck_rl (rama talent-3, commit debcfcae0)
- Red de respaldo: a1rb4Ck/microduck-roller-2m (Apache-2.0)
- App QuackPack (carreras y copas en Arena): https://www.imundo.ch/quackpack/
