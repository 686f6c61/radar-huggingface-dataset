# GinDuck/microduck-gin-sock-r12241000

## Resumen

microduck-gin-sock-r12241000 es una política de control para el robot bípedo de código abierto microduck de Pollen Robotics, publicada por el usuario GinDuck en Hugging Face. El modelo resuelve el problema de generar una marcha (gait) continua y estable: según la model card, se trata de una política "perpetua" que recibe observaciones de 61 dimensiones y emite 14 acciones a 50 Hz, pensada para ejecutarse indefinidamente hasta que se le indique lo contrario.

El artefacto se distribuye como un fichero ONNX (`policy.onnx`) acompañado de un `manifest.json` conforme al esquema 2 del manifiesto de políticas de microduck, con el normalizador de observaciones integrado en el propio modelo. La model card indica que la política se generó recombinando ejecuciones públicas de DenRakEiw y rumezhak semilla a semilla, y que está destinada únicamente a simulación ("Simulation only").

Su relevancia es acotada pero concreta: es un ejemplo de política de aprendizaje por refuerzo exportada para robótica de bajo coste, con un flujo de despliegue directo mediante el comando `robotctl policy load`. El repositorio tiene 0 descargas, 0 likes y un tamaño de 0.0 GB, y no se especifican licencia, idiomas ni detalles de entrenamiento más allá del repositorio y el commit de origen.

## Especificaciones técnicas

| Parámetro | Valor |
|---|---|
| Arquitectura | Política de aprendizaje por refuerzo exportada a ONNX; arquitectura de red no disponible |
| Parámetros totales | No disponible |
| Parámetros activos | No aplica (no es MoE) |
| Longitud de contexto | No disponible (no es un modelo de lenguaje; opera sobre observaciones de 61 dimensiones a 50 Hz) |
| Tipos de cuantización | No disponible (el artefacto se distribuye en ONNX; no se documentan variantes cuantizadas) |
| Idiomas soportados | No disponible (no es un modelo de lenguaje) |
| Licencia | No disponible |
| Formato de pesos | ONNX (`policy.onnx`) más `manifest.json` con esquema 2 del manifiesto de políticas de microduck |

## Arquitectura y entrenamiento

La model card no describe la arquitectura interna de la red. Lo que sí se indica es el contrato de entrada y salida: 61 dimensiones de observación y 14 acciones, con una frecuencia de control de 50 Hz, y que el normalizador de observaciones está embebido en `policy.onnx`, de modo que se deben alimentar observaciones en bruto. La política se etiqueta como "perpetua", es decir, diseñada para ejecutarse de forma continua sin un episodio de terminación explícito.

Respecto al entrenamiento, la información disponible es mínima: el repositorio de origen es `pollen-robotics/microduck_rl`, rama `talent-3`, commit `debcfcae0`, y la exportación se realizó desde un checkout con cambios sin confirmar. La model card explica que el resultado recombina ejecuciones públicas de DenRakEiw y rumezhak semilla por semilla, lo que sugiere una metodología de mezcla o selección de políticas ya entrenadas más que un entrenamiento desde cero con un dataset propio documentado. No se indica número de tokens, composición de datos, ni si hubo etapas de RLHF o DPO (no aplicables en este dominio). Tampoco se documentan innovaciones técnicas adicionales como decodificación especulativa o atención lineal.

## Capacidades

- Control bípedo continuo: genera una marcha perpetua para el robot microduck a partir de 61 observaciones y 14 acciones a 50 Hz.
- Integración con el daemon del robot: se carga en una ranura de política mediante `robotctl policy load <slot> GinDuck/microduck-gin-sock-r12241000`.
- Normalización integrada: el normalizador de observaciones está incluido en `policy.onnx`, por lo que no requiere preprocesado externo más allá de enviar observaciones en bruto.
- Compatibilidad de manifiesto: el `manifest.json` sigue el esquema 2 documentado en `docs/policy-manifest.md` del repositorio del daemon.
- Ejecución indefinida: la política está concebida para correr hasta que se le indique lo contrario, sin horizonte de episodio fijo.
- Exportación portable: el formato ONNX permite ejecución en distintos backends siempre que soporten el operador set del modelo.
- No dispone de capacidades de lenguaje, visión, audio, tool calling ni razonamiento multi-paso: el pipeline declarado es `robotics`.

## Casos de uso

- Simulación de locomoción: ejecutar la política en el simulador del proyecto microduck para evaluar la estabilidad de la marcha recombinada antes de llevarla a hardware, aprovechando que la propia model card la restringe a simulación.
- Investigación en RL para robótica de bajo coste: usar esta política como línea base o punto de partida para comparar estrategias de entrenamiento en `pollen-robotics/microduck_rl` (rama `talent-3`), dado el contrato de 61 observaciones y 14 acciones.
- Recombino de políticas existentes: servir como ejemplo de política derivada de la mezcla de ejecuciones de DenRakEiw y rumezhak, útil para estudiar métodos de selección o combinación semilla a semilla.
- Banchmarking de robots bípedos de juguete: integrar la política en un entorno de simulación propio que reproduzca el espacio de observación de 61 dimensiones y las 14 acciones a 50 Hz para medir tiempo de permanencia en pie y velocidad de avance.
- Docencia en control con aprendizaje por refuerzo: emplear el flujo completo (ONNX + manifiesto + `robotctl policy load`) como caso práctico de despliegue de políticas exportadas en robótica educativa.
- Seguimiento de competiciones: la model card enlaza a QuackPack (https://www.imundo.ch/quackpack/) para seguir carreras y copas de la Arena, por lo que la política puede utilizarse como referencia al analizar el comportamiento de los participantes en esas competiciones.
- Pruebas de integración de la cadena de herramientas: validar el esquema 2 del manifiesto y la carga por ranuras del daemon con un artefacto pequeño de 0.0 GB de tamaño de repositorio, apto para entornos de CI con recursos limitados.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la información disponible.

## Requisitos de hardware

- VRAM estimada: no disponible. El repositorio tiene un tamaño de 0.0 GB y una política de este tipo (61 entradas, 14 salidas) suele ser de parámetros muy reducidos, pero no se documenta el número de parámetros ni el tamaño exacto de `policy.onnx`.
- GPU recomendadas: no disponible. Al ser un modelo ONNX de control a 50 Hz, es razonable esperar ejecución en CPU, pero no hay mediciones publicadas que lo confirmen.
- GPU de consumo: no disponible. No hay información sobre si cabe o no en tarjetas como RTX 4090; por el tamaño del repositorio no debería ser un problema, pero es una inferencia y no un dato del autor.
- Opciones de despliegue: el flujo documentado es mediante `robotctl policy load <slot> GinDuck/microduck-gin-sock-r12241000` sobre el daemon del robot microduck; al estar en ONNX, cualquier runtime compatible con ONNX Runtime podría ejecutarlo, aunque no se documenta soporte para vLLM, llama.cpp, Ollama ni TGI (no aplicables a este tipo de modelo).
- Latencia y throughput: no disponibles. El único dato temporal es la frecuencia de control de 50 Hz (20 ms por paso), que es el requisito del entorno, no una medición de latencia del artefacto.

## Comparativa con modelos similares

| Modelo | Tipo | Entrada/salida | Formato | Licencia | Estado |
|---|---|---|---|---|---|
| microduck-gin-sock-r12241000 | Política RL para microduck | 61 obs / 14 acciones a 50 Hz | ONNX + manifest | No disponible | Publicado, 0 descargas |
| DenRakEiw (ejecuciones públicas citadas) | Políticas de origen de la recombinación | No disponible | No disponible | No disponible | No disponible |
| rumezhak (ejecuciones públicas citadas) | Políticas de origen de la recombinación | No disponible | No disponible | No disponible | No disponible |

No se dispone de datos verificables de otros modelos comparables (parámetros, contexto, rendimiento, licencia o disponibilidad); los dos nombres citados provienen únicamente de la model card como fuentes de las ejecuciones recombinadas.

## Limitaciones y advertencias

- Restricción explícita a simulación: la model card indica "Simulation only"; no hay evidencia de que la política sea segura o estable en el robot físico.
- Licencia no especificada: la ausencia de licencia declarada impide conocer las condiciones de uso comercial, redistribución o modificación; debe consultarse con el autor antes de cualquier uso en producción.
- Procedencia del artefacto: el entrenamiento se exportó desde un checkout con cambios sin confirmar (commit `debcfcae0`, rama `talent-3`), lo que dificulta la reproducibilidad exacta.
- Metodología de generación poco documentada: se describe como recombinación semilla a semilla de ejecuciones de terceros sin detallar el criterio de selección ni las métricas de calidad.
- Sin benchmarks ni métricas publicadas: no hay datos de rendimiento, tiempo de permanencia en pie, velocidad de avance ni robustez ante perturbaciones.
- Sin número de parámetros ni tamaño de fichero declarado en la model card: la estimación de recursos de ejecución queda a cargo del usuario.
- Sin soporte de lenguaje natural ni de tareas cognitivas: no debe emplearse como modelo de texto, visión o agentes.
- Riesgo de sobreajuste al entorno de simulación concreto: al tratarse de una política entrenada en un simulador, la transferencia a condiciones físicas no está garantizada.
- Enlaces de terceros: la model card incluye un enlace a QuackPack (https://www.imundo.ch/quackpack/); su contenido y finalidad no han sido verificados en esta ficha.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/GinDuck/microduck-gin-sock-r12241000
- Proyecto microduck (Pollen Robotics): https://github.com/pollen-robotics/microduck
- Repositorio de entrenamiento: `pollen-robotics/microduck_rl` (rama `talent-3`, commit `debcfcae0`)
- Documentación del manifiesto de políticas: `docs/policy-manifest.md` en el repositorio del daemon
- QuackPack (seguimiento de carreras y copas de la Arena): https://www.imundo.ch/quackpack/
