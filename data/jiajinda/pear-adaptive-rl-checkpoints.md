# jiajinda/pear-adaptive-rl-checkpoints

## Resumen

`jiajinda/pear-adaptive-rl-checkpoints` es un repositorio de adaptadores LoRA (PEFT) publicados como respaldo de una serie de experimentos de aprendizaje por refuerzo sobre el modelo base `mit-han-lab/Qwen3.8-27B-PEAR`. No contiene pesos completos del modelo base: cada subcarpeta del repositorio corresponde a un checkpoint de un run de RL distinto (por ejemplo `run2/step12`, `full40/step48`, `teach10/step158`), con su propio hash SHA-256 y sus cifras de evaluación en el benchmark de robótica `libero_spatial`.

El objetivo declarado por el autor es puramente de archivo personal ("backup for ourselves"), y las métricas recogidas en la model card son números de notas privadas de laboratorio, no resultados revisados por pares ni publicados formalmente. Los adaptadores tienen rango 64, alpha 128 y están almacenados en float32; no se incluyen estados del optimizador. El repositorio ocupa 55,5 GB en total.

Su relevancia es acotada pero real: documenta de forma trazable una línea de trabajo de RL sobre un modelo de control robótico con visión y lenguaje, con metodologías experimentales nombradas (method 1, method 2, "drafts" durante el movimiento del brazo, crédito temporal proporcional al éxito del grupo) y con evaluaciones repetidas sobre conjuntos held-out del benchmark LIBERO. Es material útil para quien investigue RL aplicado a agentes encarnados, no para despliegue en producción.

## Especificaciones técnicas

| Parametro | Valor |
|---|---|
| Arquitectura | LoRA (PEFT) sobre el modelo base `mit-han-lab/Qwen3.8-27B-PEAR`; arquitectura interna del base no disponible en la información proporcionada |
| Parametros totales | No disponible para el adaptador; el modelo base indica 27B en su identificador |
| Parametros activos | No disponible (no se indica que el base sea MoE) |
| Longitud de contexto | No disponible |
| Tipos de cuantizacion | No disponible; los adaptadores se almacenan en float32 |
| Idiomas soportados | No disponibles |
| Licencia | Apache 2.0 |
| Formato de pesos | safetensors (adaptadores PEFT/LoRA); sin pesos base |
| Rango LoRA | 64 (alpha 128, float32) |
| Tamaño del repositorio | 55,5 GB |
| Librería | peft |
| Modelo base | mit-han-lab/Qwen3.8-27B-PEAR |
| Estados del optimizador | No incluidos |

## Arquitectura y entrenamiento

El repositorio no entrena un modelo desde cero: publica adaptadores LoRA de rango 64 y alpha 128 en float32, aplicados sobre `mit-han-lab/Qwen3.8-27B-PEAR`. Cada subcarpeta corresponde a un checkpoint de un run de RL con una configuración experimental concreta: grupos que arrancan a mitad de episodio (`run2`), grupos que arrancan al inicio del episodio (`control`), entrenamiento sobre las 40 tareas (`full40`, `full40_long`), variantes con borradores o "drafts" generados mientras el brazo robótico se mueve (`revise`, `ready10`, `nest`), y runs supervisados (`teach10`, `teach11`).

Las innovaciones técnicas que se deducen de la model card son de metodología de RL y de decodificación: crédito temporal proporcional al éxito del grupo (`full40_long`), ramas de parar-o-continuar con distinto peso en la ventaja (`a19`, `a19b`), evaluación de borradores con puntuación propia (`nest`), y corrección del borrador con fotogramas nuevos y parada medida (`revise`). Hay además un control explícito "sin drafts" (`more`) para aislar el efecto de esa técnica. No se detallan hiperparámetros de RL, composición del dataset, número de tokens de entrenamiento ni si hubo RLHF o DPO en sentido clásico; las métricas de éxito y de tiempo proceden de evaluaciones sobre estados held-out de LIBERO (`libero_spatial` y los cuatro suites en `full40`).

## Capacidades

- Control robótico guiado por visión y lenguaje: los checkpoints se evalúan en tareas de manipulación del benchmark LIBERO (`libero_spatial` y las cuatro suites en los runs `full40`).
- Decodificación especulativa con borradores: varias ramas generan un borrador mientras el brazo se mueve y lo corrigen o lo descartan con fotogramas nuevos (`revise`, `ready10`, `nest`).
- Política de parada ("stop-or-continue"): ramas que deciden si continuar o detener la acción a partir del estado actual (`a19`, `a19b`).
- Razonamiento de múltiples pasos dentro de un episodio: los grupos de RL pueden arrancar a mitad de episodio (`run2`) o al inicio (`control`), lo que implica planificación dentro de la trayectoria.
- Aprendizaje supervisado de borradores: runs `teach10` y `teach11`, con respuestas tras poco razonamiento en los casos donde el modelo acertaba y borradores seleccionados como el mejor de cuatro.
- Capacidades multilingües, tool calling, function calling, visión general fuera de LIBERO, audio y modo de razonamiento extenso: no disponibles en la información proporcionada.

## Casos de uso

- Investigación en RL para agentes encarnados: comparar el efecto de iniciar los grupos de RL a mitad de episodio (`run2/step12`, 47 % más rápido que el PEAR original según la model card) frente a iniciarlo al comienzo (`control/step12`, 50 % más rápido), manteniendo el éxito en 53/58 frente a 55/58 del original.
- Decodificación especulativa en robótica: usar los adaptadores `revise` para generar borradores mientras el brazo se mueve; la model card reporta 14,1 s frente a 16,2 s en 48 estados resueltos por ambos, a costa de bajar el éxito a 48/58 frente a 55/58.
- Replicación de experimentos de crédito temporal: los checkpoints `full40_long/step54` y `full40_long/step60` permiten reproducir la variante con crédito temporal proporcional al éxito del grupo, entrenada desde `full40/step48`, con 140-143 aciertos sobre 200 estados held-out.
- Estudio de currículos de entrenamiento por número de tareas: la serie `full40` (steps 08, 16, 24, 36, 48) documenta la evolución del éxito y del tiempo por episodio sobre 180 estados de las cuatro suites (113, 114 y 121 aciertos frente a 120 del PEAR original en los steps 24, 36 y 48).
- Análisis de inicialización del optimizador: la serie `more` (control sin drafts, nueva inicialización del optimizador desde `run2/step12`) sirve para medir cuánto del tiempo por parada se debe al borrador y cuánto al reentrenamiento (0,64 s por parada tras la primera en episodios resueltos, frente a 0,70 s de su punto de partida).
- Auditoría de reproducibilidad: cada fila de la card incluye un prefijo SHA-256 del checkpoint, lo que permite verificar la integridad del artefacto antes de reproducir una evaluación concreta.
- Docencia y divulgación técnica: el contraste entre `teach10` (borradores propios del modelo, mediana de 26 tokens, 0,69 s por parada) y `teach9` (0,29 s por parada) ilustra cómo la calidad del borrador condiciona el ahorro de tiempo.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la información disponible en el sentido habitual (MMLU, HumanEval, GSM8K). La model card sí incluye cifras de evaluación de política sobre LIBERO, que se reproducen a continuación tal como aparecen, sin normalizar ni reinterpretar:

| Carpeta | Configuración | Resultado reportado | Registro | SHA-256 |
|---|---|---|---|---|
| a19/step12 | Ramas parar-o-continuar, peso 200 | 13 % más rápido (rango del 95 % incluye sin cambio), éxito 53/58 | RT-36 | f7063c84c989dfb0 |
| a19b/step12 | Ramas parar-o-continuar, peso 5, ventaja por tiempos | 39 % más rápido, éxito 55/58 | RT-36 | f0cff758f769b37a |
| control/step06 | Control del método 1, grupos desde el inicio del episodio | 36 % más rápido que PEAR original, éxito 53/58 (original 55/58) | RT-33 | 1af37084f4cbe4fa |
| control/step12 | Control del método 1, grupos desde el inicio del episodio | 50 % más rápido que PEAR original (30,6 a 15,4 s), éxito 53/58 | RT-33 | 6439605d90f48f1a |
| full40/step24 | Método 1 sobre las 40 tareas, grupos desde el inicio | 113 de 180 estados en los cuatro suites (original 120); 23,9 s frente a 35,7 s en 97 estados que ambos resuelven | RT-42 | 3d390305e2aef984 |
| full40/step36 | Método 1 sobre las 40 tareas, grupos desde el inicio | 114 de 180 (original 120); 23,5 s frente a 38,6 s en 98 estados | RT-42 | 711fe255c0c8b2ad |
| full40/step48 | Método 1 sobre las 40 tareas, grupos desde el inicio | 121 de 180 (original 120); 23,3 s frente a 38,3 s en 101 estados | RT-42 | cedb14084d875462 |
| full40_long/step54 | Crédito temporal proporcional al éxito del grupo, desde `full40/step48` | Dos intentos, 200 estados: 140 y 143 aciertos; -0,4 s en 149 estados que ambos resuelven (IC 95 % -1,8 a +1,2) | RT-42 | 6476870b1a08cfc0 |
| full40_long/step60 | Igual que step54 | Dos intentos, 200 estados: 141 y 140 aciertos; -0,8 s en 149 estados (IC 95 % -2,6 a +1,3) | RT-42 | 5a0351ddbcd1ab4e |
| more/step04 | Control sin drafts, 12 pasos extra con optimizador nuevo desde `run2/step12` | Éxito 52/58; 0,71 s por parada tras la primera en episodios resueltos | RT-46 | 6854b53788b31fd0 |
| more/step08 | Igual que step04 | Éxito 54/58; 0,59 s por parada | RT-46 | 9ca65ea657f1c864 |
| more/step12 | Igual que step04 | 104 de 116 aciertos en dos intentos; 0,64 s por parada (punto de partida 0,70 s y 107/116) | RT-46 | 6b508ec1a353cdc3 |
| revise/step06 | Método 2, siempre mirar, desde `run2/step12` | 15,2 s frente a 16,3 s de `run2/step12` en 52 estados resueltos por ambos; éxito 53/58 (punto de partida 55/58) | RT-41 | f0c7da9e5a780cbe |
| revise/step12 | Método 2, siempre mirar, desde `run2/step12` | 14,1 s frente a 16,2 s en 48 estados; éxito 48/58 | RT-41 | 9d73d211cdcc8a5c |
| run2/step06 | Método 1, grupos que arrancan a mitad de episodio | 36 % más rápido que PEAR original, éxito 52/58 (original 55/58) | RT-33 | b42d60ba8250fd05 |
| run2/step12 | Método 1, grupos que arrancan a mitad de episodio | 47 % más rápido que PEAR original (32,3 a 17,0 s), éxito 55/58 | RT-33 | bfb5d57ac2304828 |
| teach10/step158 | Supervisado sobre ejemplos de `teach9` con borradores y respuestas del propio modelo | Dos intentos: 52 y 52/58; 0,69 s por parada tras la primera (teach9: 0,29 s, éxito 98/116); en 200 paradas el borrador ahorra 0,02 s (teach9: 0,15 s) | RT-46 | 51131d0e37eb4867 |
| teach11/step158 | Supervisado sobre ejemplos de `teach9` | Dos intentos: 46 y 44/58; 0,35 s por parada tras la primera | RT-46 | (no disponible) |
| nest/step05 | Variante de `revise` con 4 borradores × 6 rollouts desde un estado | Solo cifras de entrenamiento, sin evaluación held-out | RT-41 | 109c3444eee8a9c8 |
| ready10/step06 | Método 2 READY/LOOK, desde `run2/step12` | Solo cifras de entrenamiento, sin evaluación held-out | RT-40 | ffb3b650f2dd6e0e |
| run3a/step12 | Método 2, primer formato: borrador mientras el brazo se mueve | Solo cifras de entrenamiento, sin evaluación held-out | - | f3c1f2244dfc144e |

Las mediciones se describen en la card como "un intento por estado, salvo que la fila indique otra cosa", sobre estados held-out de `libero_spatial` (58 estados) o de las cuatro suites (180 o 200 estados).

## Requisitos de hardware

- VRAM estimada para inferencia: no disponible. Los adaptadores son LoRA en float32 y no se puede inferir el consumo total sin conocer cuantización y configuración del modelo base de 27B.
- GPU recomendadas: no disponible en la información proporcionada. Un modelo base de 27B en BF16 requeriría del orden de 54 GB de pesos más memoria para el contexto, lo que exige GPUs de centro de datos tipo A100 80 GB o H100; esta estimación es de referencia general y no aparece en la card.
- Ejecución en GPU de consumidor: no confirmada; con cuantización de 4 bits sobre el base sería factible en GPUs de 24 GB, pero la card no aporta datos de cuantización ni de VRAM.
- Opciones de despliegue: la librería indicada es `peft`, por lo que los adaptadores se cargan con `peft` sobre `mit-han-lab/Qwen3.8-27B-PEAR`. No se mencionan vLLM, llama.cpp, Ollama ni TGI. El repositorio está dominado por la evaluación de política robótica en LIBERO, no por despliegue conversacional.
- Latencia y throughput: no aportados. Las cifras de tiempo de la card son de episodios completos o de tiempo por parada en LIBERO (por ejemplo 0,59 s por parada en `more/step08`, 23,3 s frente a 38,3 s en `full40/step48`), no de tokens por segundo.

## Comparativa con modelos similares

No disponible. La card solo referencia `mit-han-lab/Qwen3.8-27B-PEAR` como modelo base y "PEAR original" como línea base de los experimentos; no se describen alternativas de terceros y no hay datos públicos de benchmarks genéricos para comparar.

| Modelo | Relación | Parámetros | Contexto | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| `mit-han-lab/Qwen3.8-27B-PEAR` | Modelo base sobre el que se aplican los LoRA | 27B en el identificador | No disponible | No disponible | Hugging Face |
| `jiajinda/pear-adaptive-rl-checkpoints` | Adaptadores LoRA (r 64, alpha 128, float32) | No disponible | No disponible | Apache 2.0 | Hugging Face, 0 descargas, 0 likes |
| Otros modelos comparables | No disponible | No disponible | No disponible | No disponible | No disponible |

## Limitaciones y advertencias

- El repositorio es un respaldo personal del autor, no un release estable: la propia card lo declara ("backup for ourselves") y las métricas provienen de notas privadas de laboratorio.
- No contiene pesos base: sin `mit-han-lab/Qwen3.8-27B-PEAR` los adaptadores son inutilizables. Tampoco incluye estados del optimizador, por lo que no se pueden reanudar los runs exactamente.
- Las evaluaciones son de tamaño pequeño (58, 180 o 200 estados) y en su mayoría de un solo intento, con un único benchmark de robótica (LIBERO). No hay datos de MMLU, HumanEval, GSM8K ni de capacidades lingüísticas generales.
- Varios checkpoints carecen de evaluación held-out (`nest/step05`, `ready10/step06`, `run3a/step12`); para ellos solo hay cifras de entrenamiento y, en algún caso, el registro aparece como vacío.
- La trazabilidad de la procedencia se apoya en prefijos SHA-256 de 16 caracteres en la card; conviene verificar el hash completo tras descargar.
- Licencia Apache 2.0, aunque su aplicabilidad depende de la licencia y las condiciones del modelo base y del benchmark LIBERO, no detallados.
- Rendimiento muy sensible a la configuración experimental: variaciones de éxito de pocos puntos (por ejemplo 55/58 frente a 48/58 en `revise/step12`) van acompañadas de mejoras de tiempo, y algunas de esas mejoras quedan dentro del intervalo de confianza del 95 % que incluye el "sin cambio".
- Riesgo de alucinación, sesgos conocidos y comportamiento fuera del dominio robótico no abordados en la información proporcionada.
- Idiomas soportados y longitud de contexto no disponibles; no se debe asumir el comportamiento multilingüe del modelo base sin verificación independiente.

## Enlaces

- Repositorio en Hugging Face: https://huggingface.co/jiajinda/pear-adaptive-rl-checkpoints
- Modelo base: `mit-han-lab/Qwen3.8-27B-PEAR` (referenciado en la model card; URL directa no proporcionada)
- Paper, blog, repositorio de código, demo o benchmark: no disponibles en la información proporcionada.
