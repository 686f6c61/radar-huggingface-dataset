# anatolicvs/flow-rl-steering-point-robot

## Resumen

`anatolicvs/flow-rl-steering-point-robot` es un artefacto de investigación publicado por el usuario anatolicvs que empaqueta una política de control robótico basada en flow matching, congelada tras un entrenamiento de behavior cloning, junto con cuatro familias de agentes de reinforcement learning que la "estibaron" (steering) en un entorno MuJoCo de un robot puntual. La política base predice chunks de 8 comandos equivalentes a 0,4 s, y se entrenó sobre dos conjuntos de demostraciones: uno de trayectorias estrechas (`narrow`) y otro de trayectorias amplias (`wide`).

El interés técnico reside en que compara empíricamente dos formas de ajustar una política generativa congelada: RL residual (PPO y SAC sobre una acción residual) frente a DSRL, que introduce ruido en la trayectoria de integración del flujo con niveles `b = 1.5` y `b = 3.0` y lo optimiza con SAC. Cada combinación se evalúa en dos escenas (nominal y con una caja más alta) y con 288 ficheros de checkpoint por estilo, lo que permite analizar la variabilidad entre semillas.

No es un modelo de lenguaje ni una política generalista: es un banco de experimentos reproducible con código y configuración de Slurm asociados, pensado para estudiar cómo se comporta el RL sobre políticas de flow matching congeladas en robótica. Ocupa 5,8 GB en el repositorio (585 ficheros, 5,5 GB según la model card).

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Política de flow matching (generativa) congelada, más cabezas RL residuales (PPO, SAC) y steering por ruido (DSRL-SAC) |
| Parametros totales | No disponible (la política base `base.pt` pesa 2,2 MB; no se declara el número de parámetros) |
| Parametros activos | No aplica (no es MoE) |
| Longitud de contexto | No aplica; horizonte de predicción de 8 comandos (0,4 s) |
| Tipos de cuantizacion | No disponible (los `.pt` son `torch.save` en precisión de entrenamiento, presumiblemente FP32) |
| Idiomas soportados | No aplica (modelo de control robótico, sin entrada ni salida textual) |
| Licencia | Apache-2.0 |
| Formato de pesos | Pickles `torch.save` (`.pt`); JSON para metadatos, oráculo, pretrain y probe |

## Arquitectura y entrenamiento

La componente base es una política de flow matching que genera chunks de acciones de longitud 8 (0,4 s de horizonte temporal), entrenada por behavior cloning durante 30.000 pasos sobre demostraciones generadas para dos estilos de trayectoria (`narrow` y `wide`). El modelo queda congelado como `base.pt` y actúa como prior generativo sobre el que se aplica el RL. No se especifica el número de parámetros de la red ni la arquitectura interna del módulo de flow (diT, MLP, U-Net), solo su carácter de flow-matching chunk policy.

Sobre esa base se comparan cuatro esquemas de RL: RL residual con PPO, RL residual con SAC, RL con perturbación de ruido en PPO y DSRL-SAC ("noise steering") con dos niveles de ruido `b = 1.5` y `b = 3.0`. Todos los runs se entrenan durante 2.000.000 pasos de control con el mismo código (`vla/flow_rl_steering/run.py`). Se cubren dos escenas —nominal y con caja más alta— y se lanzan 288 ficheros por estilo, lo que sugiere un diseño factorial con múltiples semillas. Los resultados agregados (tasas de éxito con intervalos) se almacenan en `results/summary.json` (65,7 KB).

## Capacidades

- Generación de comandos de control (chunks de 8 acciones, 0,4 s) a partir del estado del robot puntual en MuJoCo mediante flow matching.
- Adaptación al objetivo asignado mediante RL residual: PPO y SAC aprenden una acción residual que se suma a la salida del flow congelado.
- Steering generativo por ruido: DSRL-SAC perturba la trayectoria de integración del flow con niveles de ruido configurables (`b = 1.5` y `b = 3.0`).
- Evaluación reproducible: scripts de oráculo (`oracle.json`), inspección de la base tras behavior cloning (`pretrain.json`) y sondas (`probe.json`).
- Comparación factorial: dos estilos de demostración (`narrow`, `wide`) × dos escenas × cuatro métodos de RL × múltiples semillas.
- No soporta tool calling, agentes conversacionales ni capacidades multilingües: es exclusivamente un artefacto de RL para robótica.

## Casos de uso

- Investigación en RL sobre políticas generativas: permite reproducir la comparativa residual-PPO / residual-SAC / noise-PPO / DSRL-SAC en un entorno MuJoCo controlado y de bajo coste computacional.
- Estudio de steering por ruido en flow matching: los checkpoints DSRL con `b = 1.5` y `b = 3.0` sirven para analizar cómo el nivel de ruido afecta a la exploración y a la tasa de éxito.
- Análisis de robustez entre escenas: comparar runs nominales con runs en la escena de caja más alta ayuda a cuantificar la transferencia y el sobreajuste al entorno de entrenamiento.
- Evaluación de variabilidad entre semillas: los 288 ficheros por estilo permiten calcular intervalos de confianza sólidos sobre tasas de éxito, algo útil para diseñar réplicas con presupuesto suficiente.
- Baseline para nuevas técnicas de RL sobre políticas congeladas: cualquier método (residual, steering, distillation) puede medirse frente a los números agregados de `results/summary.json`.
- Docencia y formación en RL aplicado a robótica: el pipeline completo (pretrain de flow, RL residual, DSRL, MuJoCo) es lo bastante pequeño para ejecutarse en GPU de consumo y lo bastante completo para ilustrar problemas reales de `off-policy` con acciones continuas.
- Depuración de implementaciones de DSRL: los JSON de oráculo y sonda permiten verificar paso a paso que la implementación reproduce las referencias antes de lanzar runs largos.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la información disponible. La model card menciona `results/summary.json` como depositario de tasas de éxito e intervalos, pero los valores concretos no están reproducidos en el texto de la ficha técnica mostrada.

## Requisitos de hardware

- VRAM para inferencia: la política base pesa 2,2 MB, por lo que cabe holgadamente en cualquier GPU (y probablemente en CPU). El coste relevante está en los checkpoints RL (288 ficheros por estilo, ~2,8 GB por estilo): cargar varios simultáneamente para comparar exige 6-8 GB de RAM/VRAM según cuántos se mantengan en memoria.
- Entrenamiento: la model card indica 30.000 pasos de BE para la base y 2.000.000 de pasos de control por run RL; con runs tan cortos, una GPU de consumo (RTX 3090/4090) es suficiente y no se requiere A100 ni H100.
- Despliegue: no aplica servidores de inferencia tipo vLLM, TGI, llama.cpp u Ollama; el flujo natural es cargar con `torch.load` los `.pt` y ejecutar el código del repositorio `vla/flow_rl_steering`.
- Latencia y throughput: no disponibles en la información proporcionada.
- Almacenamiento: 5,8 GB de repositorio, más lo necesario para ejecutar MuJoCo y dependencias de PyTorch.

## Comparativa con modelos similares

No se dispone de información sobre modelos comparables en la documentación suministrada. Como referencia interna, dentro del propio repositorio conviven cuatro métodos de RL (residual PPO, residual SAC, noise PPO, DSRL-SAC con `b = 1.5` y `b = 3.0`) sobre la misma base, que son la comparación que el propio autor plantea:

| Método | Familia | Base congelada | Espacio de acción aprendido | Niveles de ruido |
|---|---|---|---|---|
| Residual PPO | Residual RL | `base.pt` | Residual sumado a la acción del flow | No |
| Residual SAC | Residual RL | `base.pt` | Residual sumado a la acción del flow | No |
| Noise PPO | Steering por ruido | `base.pt` | Parámetros del ruido inyectado | No especificado |
| DSRL-SAC | Steering por ruido (DSRL) | `base.pt` | Parámetros del ruido inyectado | `b = 1.5`, `b = 3.0` |

## Limitaciones y advertencias

- Los ficheros `.pt` son pickles de `torch.save`; deben cargarse solo con código de confianza, tal como advierte la propia model card. Esto es relevante en entornos compartidos o pipelines de CI.
- El modelo está entrenado sobre un robot puntual en MuJoCo; no se ha validado en robots reales ni en entornos con dinámica distinta.
- No se declara el número de parámetros, la arquitectura interna del flow ni la composición exacta de las demostraciones, lo que dificulta reproducir el pretrain fuera del código del autor.
- Las tasas de éxito no aparecen en la información disponible, solo se mencionan en `results/summary.json`; no deben inferirse sin abrir ese fichero.
- Los resultados corresponden a dos escenas (nominal y caja alta) y a un único robot puntual: la generalización a escenas nuevas no está demostrada.
- La licencia Apache-2.0 permite uso comercial, pero cualquier derivado debe respetar las condiciones de atribución y, si aplica, las licencias de MuJoCo (Apache-2.0) y del código del repositorio origen.
- El repositorio tiene 585 ficheros y 5,5-5,8 GB; las descargas por Hugging Face deben planificarse teniendo en cuenta el espacio en disco y el ancho de banda.
- No hay sección de sesgos conocidos ni de riesgo de alucinación en el sentido habitual de modelos de lenguaje: al no ser un LLM, esas categorías no aplican aquí; sí aplica el riesgo de sobreajuste al entorno simulado.

## Enlaces

- Modelo en Hugging Face: <https://huggingface.co/anatolicvs/flow-rl-steering-point-robot>
- Código: <https://github.com/anatolicvs/intelligentmachinevision/tree/main/vla/flow_rl_steering>
- Repositorio principal: <https://github.com/anatolicvs/intelligentmachinevision>
- Configuración de Slurm mencionada en la model card: `slurms/flow_rl_steering.sh` (en el repositorio anterior)
- Resultado de búsqueda web sin relación temática con el modelo: <https://www.impots.gouv.fr/paiement-de-proximite> (se incluye solo por completitud; no es documentación del modelo)
