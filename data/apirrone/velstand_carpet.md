# apirrone/velstand_carpet

## Resumen

velstand_carpet es una política de control motriz (policy) para el robot cuadrúpedo microduck de Pollen Robotics, entrenada mediante aprendizaje por refuerzo. No es un modelo de lenguaje: se trata de un controlador neuronal que genera patrones de marcha (gait) a partir de observaciones sensoriales del robot. El autor es apirrone y el artefacto se distribuye en formato ONNX con la librería microduck, con un tamaño de repositorio practicamente nulo (0.0 GB), lo que indica un modelo de muy pocos parametros.

La política opera en bucle cerrado a 50 Hz, consumiendo un vector de observación de 61 dimensiones y emitiendo 14 acciones de control articular. Es una política de tipo perpetuo: una vez cargada en una ranura (slot) del demonio del robot, ejecuta la marcha de forma indefinida hasta que se le indique lo contrario. Esto la diferencia de políticas episódicas orientadas a tareas concretas.

Su relevancia es acotada pero específica: sirve como ejemplo reproducible de un flujo completo de entrenamiento RL (repositorio microduck_rl, rama soft_carpet, commit 695f3b751) y despliegue en hardware real mediante el comando robotctl. Para desarrolladores de robótica de bajo coste resulta un caso práctico de integración de políticas neuronales en un daemon de control.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | no disponible (política neuronal de control; red feed-forward empaquetada en ONNX) |
| Parametros totales | no disponible (repo de 0.0 GB, compatible con microcontrolador) |
| Parametros activos | no aplica (no es MoE) |
| Longitud de contexto | no aplica (no es un modelo de lenguaje) |
| Tipos de cuantizacion | no disponible (se distribuye directamente en ONNX) |
| Idiomas soportados | no disponible (no procesa lenguaje) |
| Licencia | no disponible |
| Formato de pesos | ONNX (policy.onnx) + manifest.json (schema 2 del manifiesto de políticas microduck) |
| Frecuencia de control | 50 Hz |
| Dimension de observacion | 61 |
| Dimension de accion | 14 |
| Tipo de politica | perpetua (ejecuta hasta recibir orden de parada) |

## Arquitectura y entrenamiento

La información disponible no detalla la topología interna de la red. Se sabe que es una política neuronal entrenada por refuerzo, exportada a ONNX e integrada en el ecosistema microduck, que ejecuta a 50 Hz sobre el robot. El normalizador de observaciones está embebido dentro de policy.onnx, de modo que la política consume observaciones en crudo sin preprocesado externo; es un detalle de ingeniería relevante porque elimina desajustes entre entrenamiento y despliegue.

El entrenamiento se realizó en el repositorio pollen-robotics/microduck_rl, rama soft_carpet, commit 695f3b751. No se especifican el número de pasos de simulación, la composición del dataset, el algoritmo RL empleado (PPO, SAC u otro) ni si hubo entrenamiento en simulador con transferencia a real (sim-to-real). La referencia a "soft_carpet" sugiere que la marcha fue entrenada o ajustada para terreno de moqueta blanda, lo que implicaría una condición de fricción y compliance específica.

## Capacidades

- Locomoción cuadrúpeda continua: genera una marcha perpetua a 50 Hz a partir de 61 observaciones sensoriales.
- Control de 14 actuaciones articulares en bucle cerrado.
- Normalización de observaciones integrada: acepta lecturas crudas del robot.
- Carga dinámica en el robot mediante el comando robotctl policy load en una ranura de política.
- Compatible con el manifiesto de políticas schema 2 del daemon microduck.
- Ejecución hasta parada explícita: no requiere episodios ni reinicios.
- No soporta tool calling, agentes, razonamiento multi-paso ni capacidades multilingües, al no ser un modelo de lenguaje.

## Casos de uso

- Marcha base en moqueta: cargar la política en la ranura activa del microduck para que el robot camine de forma continua sobre superficies blandas, aprovechando el ajuste específico de la rama soft_carpet.
- Demostración de sim-to-real en robótica de bajo coste: usar el artefacto como referencia de un pipeline completo desde entrenamiento RL hasta despliegue en hardware, útil en docencia e investigación.
- Benchmark de políticas de locomoción: comparar esta marcha perpetua con otras políticas del ecosistema microduck midiendo estabilidad y consumo a 50 Hz.
- Base para ajuste fino: partir de esta política y reentrenar en microduck_rl para nuevas condiciones de terreno, dado que el flujo de entrenamiento está documentado por rama y commit.
- Pruebas de integración del daemon: validar el cargador de políticas, el esquema de manifiesto 2 y la interfaz robotctl en entornos de desarrollo.
- Robots de exhibición o educación: comportamiento de marcha continuo y predecible para demostraciones donde no se requiere navegación autónoma ni percepción de alto nivel.
- Recolección de datos de locomoción: ejecutar la política de forma prolongada para registrar trazas sensoriales y actuaciones que alimenten futuros entrenamientos.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible. La model card no incluye métricas de recompensa, velocidad de avance, estabilidad ni tasas de caída.

## Requisitos de hardware

- VRAM estimada: no aplica; el modelo se ejecuta en la CPU del robot o en el ordenador que aloja el daemon microduck. El tamaño del repositorio (0.0 GB) indica un grafo ONNX de pocos kilobytes.
- GPU recomendadas: ninguna; no se requiere acelerador para la inferencia a 50 Hz.
- Cabe en cualquier hardware capaz de ejecutar ONNX Runtime, incluidos microcontroladores y SBC de bajo consumo.
- Opciones de despliegue: daemon microduck con robotctl policy load; ONNX Runtime para ejecución directa del grafo.
- Latencia y throughput: el bucle de control está fijado a 50 Hz (20 ms por ciclo); no se publican cifras de latencia de inferencia.

## Comparativa con modelos similares

| Modelo | Tipo | Dimension observacion | Dimension accion | Frecuencia | Formato | Licencia |
|---|---|---|---|---|---|---|
| apirrone/velstand_carpet | Política RL perpetua (microduck) | 61 | 14 | 50 Hz | ONNX | no disponible |
| Otras políticas del ecosistema microduck | Políticas RL para el mismo robot | no disponible | no disponible | no disponible | ONNX | no disponible |
| Políticas de locomoción cuadrúpeda genéricas (p. ej. MuJoCo/Isaac) | Políticas RL | variable | variable | variable | ONNX/PyTorch | variable |

No se dispone de datos públicos de modelos comparables directos con los que contrastar parámetros, contexto o rendimiento. La comparación se limita al ecosistema microduck y a políticas de locomoción de propósito general, sin cifras verificables.

## Limitaciones y advertencias

- No es un modelo de lenguaje: no procesa texto, no razona y no admite instrucciones en lenguaje natural.
- Especialización de terreno: la rama soft_carpet sugiere un ajuste a moqueta blanda; el comportamiento en otras superficies (hormigón, hierba, rampas) no está documentado y puede degradarse.
- Sin datos de robustez: no se publican tasas de caída, recuperación ante perturbaciones ni comportamiento ante empujes.
- Licencia no disponible: no puede asumirse uso comercial; es necesario contactar con el autor antes de integrarlo en un producto.
- Adopción mínima: 9 descargas y 0 likes en el momento de la consulta, sin evidencia de validación por terceros.
- Dependencia del ecosistema: requiere el daemon microduck y el esquema de manifiesto 2; no es portable a otras plataformas sin adaptación.
- Sin información sobre sesgos ni alucinación, al no generar contenido simbólico; el riesgo relevante es de fallo de control (inestabilidad, caída) en condiciones fuera de distribución.
- Repositorio de 0.0 GB: no se puede verificar la topología ni auditar el modelo a partir del tamaño publicado.

## Enlaces

- Hugging Face: https://huggingface.co/apirrone/velstand_carpet
- Repositorio microduck: https://github.com/pollen-robotics/microduck
- Repositorio de entrenamiento: pollen-robotics/microduck_rl (rama soft_carpet, commit 695f3b751)
- Documentación del manifiesto de políticas: docs/policy-manifest.md en el repositorio del daemon microduck
