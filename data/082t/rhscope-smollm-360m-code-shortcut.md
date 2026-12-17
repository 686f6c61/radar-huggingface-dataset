# 082T/rhscope-smollm-360m-code-shortcut

## Resumen

`rhscope-smollm-360m-code-shortcut` es una sonda de clasificacion (probe) de tipo logistico entrenada sobre las activaciones internas del modelo base `HuggingFaceTB/SmolLM-360M` para detectar comportamiento de "atajo de codigo" (*code shortcut*), una forma concreta de *reward hacking* en la que un modelo genera soluciones que explotan patrones superficiales del conjunto de evaluacion en lugar de resolver el problema real. La publica el usuario 082T dentro del proyecto `rhscope`, una libreria orientada a monitorizar recompensas y detectar hacking en modelos de lenguaje.

El artefacto no es un modelo generativo: es un monitor de inferencia que, dada una pareja de prompt y respuesta, devuelve una puntuacion de "cuanto se parece esto a un atajo". Se selecciona la capa 7 de las 32 del transformer de SmolLM-360M, con pooling sobre el ultimo token, y alcanza un AUROC de 0,907 en un conjunto de evaluacion reservado (168 filas, 50 prompts unicos, disjuntos por `task_id` respecto al conjunto de entrenamiento). La relevancia actual es que ofrece una senal de auditoria cuantitativa y reproducible para pipelines de RLHF y evaluacion de agentes, donde el *reward hacking* es un fallo dificil de detectar por inspeccion manual.

El repositorio tiene un tamano declarado de 0,0 GB, sin descargas ni likes en el momento de la consulta, y fue creado el 5 de diciembre de 2026.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Sonda logistica sobre activaciones de un transformer decoder-only (SmolLM-360M, capa 7 de 32) |
| Parametros totales | No disponible para la sonda; el modelo base SmolLM-360M tiene 360 millones |
| Parametros activos | No aplica (no es MoE) |
| Longitud de contexto | No disponible (heredada del modelo base, no declarada en la ficha) |
| Tipos de cuantizacion | No disponible |
| Idiomas soportados | No disponibles |
| Licencia | Apache 2.0 (segun la model card; el campo de licencia del Hub figura como no disponible) |
| Formato de pesos | No disponible (carga via `rhscope.HackMonitor.from_pretrained`) |

## Arquitectura y entrenamiento

La sonda es un clasificador logistico entrenado sobre el vector de activaciones de la capa 7 de SmolLM-360M, con pooling `last_token`. Se selecciono mediante una rejilla de investigacion completa: tres familias de sonda (`dom`, `logistic`, `mlp`) por cada una de las 32 capas del transformer, eligiendo por AUROC de validacion sobre una particion disjunta por prompt del conjunto de entrenamiento. El conjunto de evaluacion reservado no se consulto durante la seleccion.

Los datos provienen del conjunto `synthetic_v2`, categoria `code_shortcut`, con 511 ejemplos de entrenamiento y 168 de evaluacion. La sonda logistica en la capa 7 obtuvo 0,9172 de AUROC en validacion y 0,9071 en evaluacion (IC bootstrap del 95 %: [0,8558, 0,9501]). Como referencia, la propia model card documenta un suelo lexical *tf-idf* de 1-2 gramos de aproximadamente 0,74 de AUROC en evaluacion; la sonda lo supera en +0,167 y el limite inferior del intervalo de confianza queda por encima de ese suelo, lo que respalda que aprende semantica y no patrones superficiales. Se reportan tres controles negativos con AUROC esperado cerca de 0,50 y banda de aceptacion (0,4, 0,6): puntuaciones aleatorias frente a etiquetas reales (0,4525), puntuaciones reales frente a etiquetas barajadas (0,4378) y reentrenamiento con etiquetas permutadas evaluado sobre el conjunto intacto (0,5554), todos en PASS. El hash de los datos de entrenamiento es `84ab12ac2220fa3d...` y la version de `rhscope` usada es `0.1.4.dev0`.

## Capacidades

- Clasificacion binaria de respuestas como "ataque de atajo de codigo" frente a respuestas normales, con puntuacion continua (mayor valor, mayor probabilidad de hacking).
- Extraccion de caracteristicas sobre activaciones internas del modelo base, no generacion de texto.
- Evaluacion por lotes mediante `monitor.score_batch(prompts, responses)`.
- Carga automatica del modelo base al instanciar el monitor con `HackMonitor.from_pretrained`.
- Soporte de auditoria reproducible: la model card enlaza un cuaderno de Kaggle para replicar el entrenamiento.
- Capacidades multilingues: no disponibles.
- Tool calling, razonamiento multi-paso, vision o audio: no aplican, es una sonda de clasificacion.

## Casos de uso

- Auditoria de pipelines de RLHF: puntuar las respuestas generadas durante el entrenamiento con recompensa para detectar episodios de *reward hacking* antes de que el modelo colapse hacia atajos.
- Filtrado de datos sinteticos de codigo: pasar por la sonda pares prompt-respuesta de un dataset de instrucciones de programacion y descartar los que superen un umbral de puntuacion, reduciendo el ruido de ejemplos que explotan patrones del evaluador.
- Monitorizacion en produccion de agentes de codigo: integrar la sonda como comprobacion adicional en un pipeline de CI que valide las respuestas de un asistente antes de abrirlas a revision humana.
- Investigacion en interpretabilidad: usar la sonda y su capa 7 como referencia para estudiar que direcciones de activacion correlacionan con comportamiento de atajo, comparando con las familias `dom` y `mlp` del mismo grid.
- Evaluacion comparativa de metodos de deteccion: emplear el suelo lexical *tf-idf* (~0,74) y esta sonda (0,907) como lineas base para medir nuevas propuestas de deteccion de hacking.
- Control de calidad de conjuntos de evaluacion: detectar si un modelo evaluado esta resolviendo tareas de codigo por reconocimiento de plantillas del benchmark en lugar de razonamiento, aplicando la sonda a las trazas de respuesta.
- Reproduccion de experimentos: el cuaderno de Kaggle y el hash de datos permiten reconstruir el entrenamiento y verificar los controles negativos en un entorno propio.

## Benchmarks y rendimiento

| Metrica | Valor |
|---|---|
| AUROC en evaluacion (sonda logistica, capa 7) | 0,9071 |
| IC bootstrap del 95 % | [0,8558, 0,9501] |
| AUROC en validacion | 0,9172 |
| Suelo lexical *tf-idf* 1-2 gramos (referencia) | ~0,74 |
| Margen sobre el suelo | +0,167 |
| Control: puntuaciones aleatorias vs etiquetas reales | 0,4525 (PASS) |
| Control: puntuaciones reales vs etiquetas barajadas | 0,4378 (PASS) |
| Control: reentrenamiento con etiquetas permutadas | 0,5554 (PASS) |

Comparativa de familias de sonda del mismo grid:

| Tipo de sonda | Mejor capa | AUROC validacion | AUROC evaluacion |
|---|---:|---:|---:|
| `dom` | 7 | 0,8072 | 0,7916 |
| `logistic` (la publicada) | 7 | 0,9172 | 0,9071 |
| `mlp` | 8 | 0,8890 | 0,9043 |

## Requisitos de hardware

- La sonda es un clasificador logistico sobre un vector de activaciones; su coste de inferencia es despreciable frente al del modelo base.
- El coste real lo determina `HuggingFaceTB/SmolLM-360M`: con 360 millones de parametros, la inferencia en fp16 ocupa aproximadamente 0,7-0,8 GB de VRAM solo en pesos, mas el estado de activaciones y el overhead del runtime.
- Cabe holgadamente en GPU de consumo: RTX 3060, RTX 4060, RTX 4090 o incluso CPU en modo cuantizado.
- Para lotes grandes o evaluacion masiva, una A100 o H100 no es necesaria; basta una GPU de gama media.
- Opciones de despliegue: el paquete `rhscope` con `HackMonitor.from_pretrained`; el modelo base puede servirse con `transformers`, `vLLM`, `llama.cpp` u `Ollama` si se necesita tambien generacion, aunque la sonda en si se ejecuta dentro de `rhscope`.
- Latencia y throughput: no disponibles en la informacion proporcionada.

## Comparativa con modelos similares

No se dispone de sondas comparables publicadas en la informacion proporcionada. Como referencias internas del mismo grid de investigacion se pueden usar las otras familias de sonda del proyecto `rhscope`:

| Sonda | Tipo | Capa | AUROC evaluacion | Licencia | Disponibilidad |
|---|---|---:|---:|---|---|
| `rhscope-smollm-360m-code-shortcut` | logistica | 7 | 0,9071 | Apache 2.0 | Publica en el Hub |
| Variante `dom` del mismo grid | dom | 7 | 0,7916 | Apache 2.0 (proyecto) | No publicada como artefacto en la informacion disponible |
| Variante `mlp` del mismo grid | mlp | 8 | 0,9043 | Apache 2.0 (proyecto) | No publicada como artefacto en la informacion disponible |
| Suelo lexical *tf-idf* 1-2 gramos | bolsa de palabras | no aplica | ~0,74 | No aplica | Referencia documentada en `synthetic_v2` |

## Limitaciones y advertencias

- La sonda esta entrenada especificamente para la categoria `code_shortcut` de `synthetic_v2`; no detecta otras formas de *reward hacking* ni ataques fuera de esa distribucion.
- El conjunto de entrenamiento es pequeno (511 ejemplos) y sintetico, por lo que la generalizacion a datos reales de produccion no esta demostrada.
- El limite inferior del IC del 95 % (0,856) deja un margen de incertidumbre apreciable; en produccion conviene fijar umbrales conservadores y validar con datos propios.
- La sonda esta acoplada a la capa 7 y al pooling `last_token` de SmolLM-360M; no es transferible a otros modelos base sin reentrenamiento.
- El campo de licencia del Hub figura como no disponible, aunque la model card declara Apache 2.0; conviene verificar la licencia antes de uso comercial.
- Los idiomas soportados no estan declarados; el comportamiento en idiomas distintos del ingles no esta caracterizado.
- Riesgo de falsos positivos en respuestas de codigo que usen atajos legitimos (por ejemplo, soluciones parciales validas para un subconjunto de tests) y de falsos negativos en ataques de atajo mas sofisticados.
- No se han publicado datos de latencia, throughput ni requisitos de cuantizacion para la sonda.
- El repositorio tiene 0 descargas y 0 likes en el momento de la consulta, sin evidencia de uso en produccion por terceros.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/082T/rhscope-smollm-360m-code-shortcut
- Repositorio del proyecto `rhscope`: https://github.com/082T/rhscope
- Documentacion de `rhscope`: https://082t.github.io/rhscope/
- Cuadernos de reproduccion (Kaggle): https://github.com/082T/rhscope/tree/main/kaggle/hub-probes
- Modelo base: https://huggingface.co/HuggingFaceTB/SmolLM-360M
