# Demomasterlqx/VTLA-RL-sft-taccorl-task927-firm-30k

## Resumen

VTLA-RL-sft-taccorl-task927-firm-30k es un modelo de visión-lenguaje-acción (VLA) orientado a robótica táctil, publicado por el usuario Demomasterlqx bajo licencia Apache 2.0. Se trata de un fine-tuning por supervisión (SFT) del modelo base pi05_base_pytorch, entrenado con el framework RLinf sobre el entorno de manipulación DOIT. El modelo toma como entrada dos vistas RGB más un historial de marcadores táctiles, con los tokens de estado desactivados, y produce acciones de control para tareas de recogida de objetos.

El modelo está especializado en una tarea concreta, la Task927, que consiste en coger objetos (Vitasoy, Coca-Cola y galletas) y depositarlos en una cesta, con distintos pesos objetivo (100 g, 150 g, 200 g, 250 g, 300 g y 600 g). El entrenamiento se realizó durante 30.000 actualizaciones del optimizador en dos GPU, con un microbatch de 8 por GPU y acumulación 2, resultando en un batch global de 32. La relevancia de este modelo radica en su enfoque en robótica táctil con supervisión de fuerza, un área menos explorada que los VLA puramente visuales.

El repositorio ocupa 88 GB y contiene tres exportaciones intermedias (step_10000, step_20000 y step_30000) con pesos en BF16, configuración, activos de normalización y auditorías de carga y paridad. La exportación final de 30k es la versión definitiva; las de 10k y 20k son exportaciones EMA intermedias. El modelo se distribuye a través de la librería openpi y está pensado para cargarse con la implementación TacCoRL T2-VLA del repositorio.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Vision-language-action (VLA) basada en pi05_base_pytorch, con entrada táctil y supervisión de fuerza |
| Parametros totales | no disponible |
| Parametros activos | no disponible |
| Longitud de contexto | no disponible |
| Tipos de cuantizacion | BF16 (pesos exportados en BF16); no se documentan otras cuantizaciones |
| Idiomas soportados | no disponible (prompts de instrucción en inglés) |
| Licencia | Apache 2.0 |
| Formato de pesos | safetensors (BF16) |

## Arquitectura y entrenamiento

El modelo parte de pi05_base_pytorch y se entrena mediante SFT con el framework RLinf. La entrada consiste en dos vistas RGB y un historial de marcadores táctiles, con los tokens de estado desactivados. La salida incluye acciones de control y seis objetivos de fuerza que conservan las coordenadas de sensor de cada dataset, sin calibración cruzada de marcos de fuerza entre dominios. El entrenamiento utiliza las tres tareas registradas (incluida la de galletas) con muestreo equitativo entre datos reales y de simulación a las tasas de fotogramas nativas.

Se completaron 30.000 actualizaciones del optimizador en un único proceso ininterrumpido de 47 h 55 min 21,9 s, sin reinicios ni migraciones de modelo. Se usaron 2 GPU con microbatch 8 por GPU, acumulación 2 y batch global 32, con gradient checkpointing activado y decaimiento EMA de 0,99. La supervisión de fuerza futura tiene un peso de 0,05 en la pérdida weighted_full. Los datos de entrenamiento provienen de los datasets xiangxin0923/realworld_task927_firm_4x4 y xiangxin0923/realworld_replayed_firm_4x4, a los que solo se eliminó el prefijo "Firmly " de los prompts, manteniendo sin cambios las acciones, imágenes, marcadores y valores de fuerza.

## Capacidades

- Manipulación robótica de objetos con control de fuerza: el modelo genera acciones condicionadas por dos vistas RGB y un historial de marcadores táctiles.
- Supervisión de fuerza futura: predice seis objetivos de fuerza con peso 0,05 en la pérdida, lo que permite un control sensible al peso del objeto.
- Ejecución de instrucciones de lenguaje natural específicas: los prompts exactos son "pick up the Vitasoy and put it into the basket.", "pick up the Coca-Cola and put it into the basket." y la frase análoga para galletas.
- Generalización a distintos pesos objetivo: se evaluó con objetos de 100 g a 600 g con tasas de éxito variables.
- Inferencia sin estado (no-state): el modelo funciona con tokens de estado desactivados.
- No se documentan capacidades de tool calling, agentes multi-paso, visión general, audio ni modo de razonamiento.

## Casos de uso

- Recogida y depósito de objetos en entornos de laboratorio: el modelo puede ejecutar la tarea de coger un objeto y depositarlo en una cesta con dos vistas RGB y sensores táctiles, adecuado para experimentos de manipulación reproducible en el entorno DOIT.
- Manipulación sensible al peso: gracias a la supervisión de fuerza, puede emplearse en escenarios donde el peso del objeto condiciona la acción, como el transporte de envases de 100 g a 600 g con control de agarre.
- Investigación en robótica táctil: sirve como punto de partida para estudiar la integración de marcadores táctiles en políticas VLA, con exportaciones intermedias (10k, 20k, 30k) para analizar la evolución del entrenamiento.
- Evaluación comparativa de políticas VLA: el modelo incluye auditorías de paridad y resultados de evaluación detallados, lo que permite usarlo como referencia en comparaciones con otras políticas sobre el mismo entorno.
- Reproducción de pipelines de entrenamiento: los hashes de procedencia y los registros de SwanLab y TensorBoard permiten reproducir o auditar el proceso de SFT con RLinf.
- Prototipado en robótica de almacén: la tarea de coger y depositar en cesta es análoga a operaciones de picking, por lo que puede servir como banco de pruebas para políticas de recogida en entornos controlados.

## Benchmarks y rendimiento

Los resultados de evaluación corresponden a la Task6 sobre el entorno DOIT Docker, con inferencia asíncrona sin estado, 50 episodios por condición, cinco semillas fijas y un máximo de 300 pasos de control. Se excluyen dos episodios de prueba.

| Condición | Objeto | Éxitos/Episodios | Tasa de éxito | AG | MG | AA | MA |
|---|---|---:|---:|---:|---:|---:|---:|
| Task6 100 g | vitasoy | 43/50 | 86,0 % | 31,4188 | 39,2777 | 0,5813 | 3,2524 |
| Task6 300 g | vitasoy | 45/50 | 90,0 % | 31,6312 | 39,3873 | 0,5846 | 3,9919 |
| Task6 600 g | vitasoy | 45/50 | 90,0 % | 31,8383 | 39,5048 | 1,1030 | 4,9626 |
| Task6 200 g | coca_cola | 40/50 | 80,0 % | 9,0445 | 11,9853 | 0,3190 | 1,2282 |
| Task6 150 g | coca_cola | 45/50 | 90,0 % | 9,0596 | 11,7780 | 0,2287 | 0,9584 |
| Task6 250 g | coca_cola | 27/50 | 54,0 % | 8,8781 | 11,6000 | 0,4331 | 1,3873 |

El resultado global de la Task6 fue de 245/300 (81,7 %). Las métricas de fuerza se expresan en newtons sobre episodios válidos con éxito. Los artefactos concilian 54.523 pasos de entorno, 54.523 filas de fuerza y 54.523 fotogramas de vídeo decodificados. Se registraron 30 advertencias de desmontaje posteriores a los artefactos, y todos los episodios aceptados superaron la validación de artefactos.

## Requisitos de hardware

- El entrenamiento se realizó con 2 GPU, microbatch 8 por GPU y gradient checkpointing; no se especifica el modelo de GPU empleado.
- El repositorio completo ocupa 88 GB; la exportación step_30000 en BF16 requiere espacio en disco y VRAM proporcional al tamaño del modelo base pi05, que no se documenta.
- No se proporcionan estimaciones de VRAM para inferencia ni GPU recomendadas (A100, H100, RTX 4090 u otras).
- El despliegue debe realizarse con la implementación TacCoRL T2-VLA del repositorio y la librería openpi; no se documentan opciones como vLLM, llama.cpp, Ollama o TGI.
- No se publican datos de latencia ni throughput.

## Comparativa con modelos similares

No se dispone de información sobre modelos comparables de la misma categoría (VLA táctiles con supervisión de fuerza) en la información proporcionada. El modelo se inicializa desde pi05_base_pytorch, que podría considerarse su predecesor directo, pero no se aportan sus especificaciones ni resultados para establecer una comparación cuantitativa.

| Modelo | Parámetros | Contexto | Rendimiento | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| VTLA-RL-sft-taccorl-task927-firm-30k | no disponible | no disponible | 81,7 % en Task6 | Apache 2.0 | Hugging Face |
| pi05_base_pytorch (modelo base) | no disponible | no disponible | no disponible | no disponible | no disponible |

## Limitaciones y advertencias

- El modelo está especializado en una única tarea (Task927) y en un conjunto reducido de objetos (Vitasoy, Coca-Cola y galletas); no se documenta generalización a otras tareas u objetos.
- Los prompts deben usarse de forma exacta; variaciones en la formulación pueden degradar el comportamiento.
- Los seis objetivos de fuerza conservan las coordenadas de sensor de cada dataset, sin calibración cruzada de marcos de fuerza, lo que puede limitar la transferencia entre dominios.
- La tasa de éxito es desigual según la condición: baja al 54,0 % en el caso de Coca-Cola a 250 g, frente al 90,0 % en varias condiciones, lo que indica sensibilidad al peso y al objeto.
- No se documentan sesgos conocidos, riesgo de alucinación ni limitaciones de idioma más allá de los prompts en inglés.
- La licencia Apache 2.0 permite uso comercial, pero no se aportan garantías de robustez en entornos reales fuera del protocolo de evaluación descrito.
- El modelo se distribuye en BF16 y requiere la implementación TacCoRL T2-VLA y la librería openpi para cargarse; no se documentan otras rutas de despliegue.
- Se registraron 30 advertencias de desmontaje posteriores a los artefactos durante la evaluación, aunque todos los episodios aceptados superaron la validación.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/Demomasterlqx/VTLA-RL-sft-taccorl-task927-firm-30k
- Dataset realworld_task927_firm_4x4: https://huggingface.co/datasets/xiangxin0923/realworld_task927_firm_4x4/tree/56ea2750a9c8a0466c1846db2994bfc1ddcddb93
- Dataset realworld_replayed_firm_4x4: https://huggingface.co/datasets/xiangxin0923/realworld_replayed_firm_4x4/tree/ae356864809aa897a3db04ec9e3d9bd98435bcff
- Registro de entrenamiento en SwanLab: https://swanlab.cn/@Demonmaster/VTLA-RL/runs/tn927p2g/chart
- Registro de evaluación en SwanLab: https://swanlab.cn/@Demonmaster/VTLA-RL/runs/tn215523/chart
