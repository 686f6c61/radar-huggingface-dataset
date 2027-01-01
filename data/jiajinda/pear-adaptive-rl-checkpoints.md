# jiajinda/pear-adaptive-rl-checkpoints

## Resumen

`jiajinda/pear-adaptive-rl-checkpoints` es un repositorio de adaptadores LoRA publicados como respaldo de una serie de experimentos de aprendizaje por refuerzo (RL) sobre el modelo base `mit-han-lab/Qwen3.8-27B-PEAR`. No contiene pesos base: son checkpoints intermedios de adaptadores PEFT (rango 64, alpha 128, float32) destinados a tareas de manipulación robótica evaluadas en los entornos libero (liberation), con metricas de exito y tiempo de ejecucion por episodio.

El interes tecnico del repositorio no reside en un modelo nuevo, sino en la evidencia experimental que documenta: metodos de RL con ramas de parada/continuacion, creditos temporales proporcionales al exito del grupo, borradores de accion mientras el brazo se mueve (drafting) y correccion posterior con nuevos fotogramas. Los resultados muestran mejoras de velocidad de entre el 36% y el 50% frente a PEAR original en algunos checkpoints, con ligeras perdidas de tasa de exito.

El repositorio tiene 0 descargas y 0 likes, y su model card indica explicitamente que es un respaldo personal ("backup for ourselves") con notas de experimentos privados. Es, por tanto, material de investigacion reproducible mas que un modelo listo para produccion. Ocupa 66,2 GB en el repositorio.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | LoRA (PEFT) sobre el modelo base:mit-han-lab/Qwen3.8-27B-PEAR (arquitectura del base: no disponible) |
| Parametros totales | No disponible (repo de 66,2 GB con multiples checkpoints; el base Qwen3.8-27B-PEAR seria de ~27B segun su nombre) |
| Parametros activos | No aplica (no es MoE segun la informacion disponible) |
| Longitud de contexto | No disponible |
| Tipos de cuantizacion | No disponible (adaptadores en float32; no se documentan cuantizaciones) |
| Idiomas soportados | No disponible |
| Licencia | apache-2.0 |
| Formato de pesos | safetensors (adaptadores LoRA PEFT) |
| Rango LoRA | 64 |
| Alpha LoRA | 128 |
| Libreria | peft |
| Modelo base | mit-han-lab/Qwen3.8-27B-PEAR |
| Region | us |
| Descargas / likes | 0 / 0 |

## Arquitectura y entrenamiento

El repositorio no define un modelo propio, sino una coleccion de adaptadores LoRA de rango 64 y alpha 128 con pesos en float32, aplicados sobre el modelo base `mit-han-lab/Qwen3.8-27B-PEAR`. No se incluyen los pesos base ni los estados del optimizador. La libreria declarada es PEFT y el formato de los pesos es safetensors.

El entrenamiento documentado corresponde a multiples ejecuciones de RL (denominadas "method 1" y "method 2") sobre tareas de manipulacion robotica del conjunto libero, evaluadas en 58 estados retenidos (held-out) en las ejecuciones mas pequenas y en 180 o 200 estados de las cuatro suites en las ejecuciones `full40` y `full40_long`. Se exploran variantes como: ramas de parada o continuacion con peso 200 o 5; grupos que comienzan en medio de un episodio; grupos que comienzan desde el inicio del episodio; creditos temporales proporcionales al exito del grupo; y metodos de tipo "draft" (escribir tokens mientras el brazo se mueve y corregir despues con nuevos fotogramas). Tambien hay checkpoints supervisados (`teach10`, `teach11`) que ensenan borradores y respuestas imitando salidas del propio modelo base. El numero de tokens de entrenamiento y la composicion del dataset no estan disponibles.

## Capacidades

- Generacion de acciones/decisiones para tareas de manipulacion robotica en entornos libero (liberation), evaluadas en cuatro suites.
- Aprendizaje por refuerzo con ramas de parada/continuacion y creditos temporales por grupo.
- Mecanismo de "drafting": generacion de tokens mientras el brazo robotico se mueve, con correccion posterior a partir de nuevos fotogramas.
- Modo supervisado de destilacion de borradores y respuestas del propio modelo base.
- Soporte de tool calling / function calling: no disponible en la informacion proporcionada.
- Capacidades de agentes y razonamiento multi-paso: no documentadas de forma explicita; las variantes "READY/LOOK" implican decision de actuar o mirar y pensar de nuevo.
- Capacidades multilingues: no disponible.
- Capacidades especiales: variantes de evaluacion con una o dos intentos por estado; metricas de exito y tiempo por episodio.

## Casos de uso

- Reproduccion de experimentos de RL para robotica: los checkpoints permiten reproducir los resultados reportados en la model card (exito y tiempo por episodio en estados retenidos) y comparar variantes de metodo (`run2`, `full40`, `revise`, `teach`).
- Investigacion en politicas de velocidad frente a exito: checkpoints como `run2/step12` (47% mas rapido que PEAR original, exito 55/58) o `full40/step48` (121/180 frente a 120/180 del original) sirven para estudiar el compromiso entre latencia y tasa de exito.
- Estudio de tecnicas de drafting en control robotico: las variantes `revise` y `ready10` documentan el efecto de escribir tokens mientras el brazo se mueve y corregir despues; utiles para investigar paradigmas de prediccion y correccion.
- Evaluacion comparativa de metodos de RL: la estructura del repositorio (carpetas por run y step, con hashes sha256 y numeros de registro RT) permite auditar y comparar metodos de forma trazable.
- Linea base para destilacion supervisada: los checkpoints `teach10` y `teach11` muestran como el modelo base aprende borradores y respuestas propias; utiles para disenar pipelines de imitacion.
- Investigacion academica en manipulacion: el conjunto libero y la metrica de exito por estado retenido son un banco de pruebas estandar para politicas guiadas por modelos de lenguaje.
- Referencia para ingenieria de checkpoints PEFT: el repositorio sirve como ejemplo de organizacion de adaptadores LoRA por ejecucion y paso, con hashes para verificacion.

## Benchmarks y rendimiento

Los datos de la model card corresponden a evaluaciones en estados libero (exito y tiempo de ejecucion). No son benchmarks de texto (MMLU, HumanEval, GSM8K), por lo que no se dispone de esas metricas.

| Carpeta / paso | Metodo | Resultado | Registro |
|---|---|---|---|
| a19/step12 | Ramas parada/continuacion, peso 200 | 13% mas rapido (IC 95% incluye sin cambio), exito 53/58 | RT-36 |
| a19b/step12 | Ramas parada/continuacion, peso 5, ventaja por tiempos | 39% mas rapido, exito 55/58 | RT-36 |
| control/step06 | Control metodo 1, grupos desde inicio de episodio | 36% mas rapido que PEAR original, exito 53/58 (original 55/58) | RT-33 |
| control/step12 | Control metodo 1, grupos desde inicio de episodio | 50% mas rapido que PEAR original (30,6 a 15,4 s), exito 53/58 (original 55/58) | RT-33 |
| full40/step24 | Metodo 1 en las 40 tareas | 113/180 de exito (original 120), 23,9 s frente a 35,7 s en 97 estados resueltos por ambos | RT-42 |
| full40/step36 | Metodo 1 en las 40 tareas | 114/180 (original 120), 23,5 s frente a 38,6 s en 98 estados resueltos por ambos | RT-42 |
| full40/step48 | Metodo 1 en las 40 tareas | 121/180 (original 120), 23,3 s frente a 38,3 s en 101 estados resueltos por ambos | RT-42 |
| full40_long/step54 | Metodo 1 + credito temporal proporcional al exito | 140 y 143/200 en dos intentos (full40/step48: 141, 143, 137); -0,4 s en 149 estados resueltos por ambos (IC 95% -1,8 a +1,2) | RT-42 |
| full40_long/step60 | Metodo 1 + credito temporal proporcional al exito | 141 y 140/200 en dos intentos; -0,8 s en 149 estados (IC 95% -2,6 a +1,3) | RT-42 |
| more/step08 | Control sin drafts, 12 pasos extra | 54/58 de exito; 0,59 s por parada tras la primera de episodios resueltos | RT-46 |
| more/step12 | Control sin drafts, 12 pasos extra | 104/116 en dos intentos; 0,64 s por parada frente a 0,70 s del inicio (107/116) | RT-46 |
| revise/step06 | Metodo 2, siempre mirar | 15,2 s frente a 16,3 s de run2/step12 en 52 estados resueltos por ambos; exito 53/58 (run2/step12: 55/58) | RT-41 |
| revise/step12 | Metodo 2, siempre mirar | 14,1 s frente a 16,2 s de run2/step12 en 48 estados resueltos por ambos; exito 48/58 (run2/step12: 55/58) | RT-41 |
| run2/step06 | Metodo 1, grupos iniciados en mitad de episodio | 36% mas rapido que PEAR original, exito 52/58 (original 55/58) | RT-33 |
| run2/step12 | Metodo 1, grupos iniciados en mitad de episodio | 47% mas rapido que PEAR original (32,3 a 17,0 s), exito 55/58 (original 55/58) | RT-33 |
| teach10/step158 | Supervisado, respuestas y borradores del modelo base | 52 y 52/58 en dos intentos; 0,69 s por parada tras la primera (teach9: 0,29 s, 98/116); ahorro de borrador 0,02 s frente a nada (teach9: 0,15 s) | RT-46 |
| teach11/step158 | Supervisado sobre ejemplos de teach9 | 46 y 44/58 en dos intentos; 0,35 s por parada tras la primera | RT-46 |

Nota: el texto de la model card no esta completo en la informacion proporcionada; las filas `full40/step08`, `full40/step16`, `nest/step05`, `ready10/step06` y `run3a/step12` remiten a registros o no tienen evaluacion retenida.

## Requisitos de hardware

- VRAM estimada para inferencia: no disponible en la informacion proporcionada. Orientativamente, el modelo base tiene 27B parametros segun su nombre; en precision float16 requeriria del orden de 54-60 GB de VRAM solo para pesos, y en cuantizaciones de 8/4 bits aproximadamente 27/15 GB. Estas cifras son estimaciones basadas en el tamano del base, no datos confirmados en el repositorio.
- Los adaptadores LoRA (r 64, alpha 128, float32) anaden una fraccion pequena de memoria sobre los pesos base; el adaptador debe cargarse junto con el modelo base `mit-han-lab/Qwen3.8-27B-PEAR`.
- GPU recomendadas: no disponibles. Los modelos de 27B suelen requerir A100 80 GB, H100 80 GB o multi-GPU para inferencia en precision completa; no se documenta soporte en GPUs de consumo.
- El repositorio ocupa 66,2 GB y contiene multiples checkpoints; para ejecutar uno de ellos se necesita el base mas el adaptador seleccionado, no el repositorio completo.
- Opciones de despliegue: la libreria declarada es PEFT; vLLM, llama.cpp, Ollama o TGI no estan documentados para este repositorio.
- Latencia y throughput: la model card reporta tiempos por episodio (por ejemplo, 17,0 s frente a 32,3 s en `run2/step12`, o 15,2 s frente a 16,3 s en `revise/step06`), no throughput de tokens.

## Comparativa con modelos similares

No hay modelos comparables documentados en la informacion proporcionada. Como referencia dentro del mismo repositorio, se pueden comparar las propias variantes:

| Variante | Exito | Tiempo por episodio | Metodo |
|---|---|---|---|
| PEAR original | 55/58 | 30,6-32,3 s (segun suite) | Base de comparacion |
| control/step12 | 53/58 | 15,4 s | Metodo 1, grupos desde inicio de episodio |
| run2/step12 | 55/58 | 17,0 s | Metodo 1, grupos en mitad de episodio |
| full40/step48 | 121/180 | 23,3 s frente a 38,3 s | Metodo 1 en 40 tareas |
| revise/step06 | 53/58 | 15,2 s frente a 16,3 s | Metodo 2, siempre mirar |
| teach11/step158 | 44-46/58 | 0,35 s por parada | Supervisado |

## Limitaciones y advertencias

- Repositorio de respaldo personal: la propia model card indica "backup for ourselves" y que los numeros de registro remiten a notas de experimentos privados; la trazabilidad externa es limitada.
- No contiene pesos base: solo adaptadores LoRA; no es un modelo autonomo y necesita el base `mit-han-lab/Qwen3.8-27B-PEAR`.
- Evaluacion con una sola intento en la mayoria de filas: varias cifras (por ejemplo, `full40/step24`, `step36`, `step48`) son de un unico intento, lo que reduce la fiabilidad estadistica.
- Intervalos de confianza amplios: en varias comparaciones (por ejemplo, `full40_long/step54`, -0,4 s con IC 95% -1,8 a +1,2) el efecto de tiempo no es concluyente.
- Compromiso exito-velocidad: los checkpoints mas rapidos suelen perder exito (por ejemplo, `control/step12` pasa de 55/58 a 53/58; `revise/step12` de 55/58 a 48/58).
- Algunos checkpoints no tienen evaluacion retenida (`nest/step05`, `ready10/step06`, `run3a/step12`).
- Sin informacion sobre idiomas, sesgos, riesgo de alucinacion ni limitaciones de contexto: no disponibles.
- Licencia apache-2.0: permite uso comercial segun la licencia, pero conviene verificar las condiciones del modelo base `mit-han-lab/Qwen3.8-27B-PEAR`, que no se detallan aqui.
- Uso en produccion: no recomendado como modelo generico; es material de investigacion en robotica y RL, con resultados y configuraciones experimentales.

## Enlaces

- Hugging Face: https://huggingface.co/jiajinda/pear-adaptive-rl-checkpoints
- Modelo base: https://huggingface.co/mit-han-lab/Qwen3.8-27B-PEAR
- Papers, blogs, repositorios y demos: no disponibles en la informacion proporcionada.
